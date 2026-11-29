"""Mechanical enforcement of the pipeline boundary (nlp/CLAUDE.md §2, AGENTS.md).

    parsing/    semantic interpretation only          (model inference)
    context/    reference resolution + normalization
    state/      deterministic state transition
    validation/ conflict and validity assessment

No parsing/baseline component may import the engine or construct/mutate
``MissionState``. Checked statically over the package source so it holds even
before those packages contain code.
"""

import ast
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parents[2] / "src" / "missionstate"

# package -> modules it must never import
FORBIDDEN_IMPORTS: dict[str, tuple[str, ...]] = {
    "parsing": ("missionstate.state", "missionstate.validation", "missionstate.context"),
    "baselines": ("missionstate.state", "missionstate.validation"),
    "context": ("missionstate.state", "missionstate.parsing", "missionstate.baselines"),
    "validation": ("missionstate.parsing", "missionstate.baselines", "missionstate.state.engine"),
    "state": ("missionstate.parsing", "missionstate.baselines", "missionstate.context",
              "missionstate.validation"),
    "schema": ("missionstate.state", "missionstate.validation", "missionstate.context",
               "missionstate.parsing", "missionstate.baselines"),
}  # fmt: skip

# packages that may never construct a MissionState (only the engine may)
NO_STATE_CONSTRUCTION = ("parsing", "baselines", "context", "validation")


def _modules(pkg: str) -> list[Path]:
    return sorted((SRC / pkg).rglob("*.py"))


def _imports(tree: ast.AST) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module)
    return names


@pytest.mark.parametrize("pkg", sorted(FORBIDDEN_IMPORTS))
def test_no_forbidden_imports(pkg: str) -> None:
    for path in _modules(pkg):
        imported = _imports(ast.parse(path.read_text(encoding="utf-8")))
        for forbidden in FORBIDDEN_IMPORTS[pkg]:
            hits = {m for m in imported if m == forbidden or m.startswith(forbidden + ".")}
            assert not hits, f"{path.relative_to(SRC)} imports {hits} (forbidden for {pkg}/)"


@pytest.mark.parametrize("pkg", NO_STATE_CONSTRUCTION)
def test_only_the_engine_constructs_mission_state(pkg: str) -> None:
    for path in _modules(pkg):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                fn = node.func
                name = (
                    fn.id
                    if isinstance(fn, ast.Name)
                    else fn.attr
                    if isinstance(fn, ast.Attribute)
                    else ""
                )
                assert name not in {"MissionState", "model_copy"} or not _is_state_call(node), (
                    f"{path.relative_to(SRC)}:{node.lineno} constructs/copies MissionState"
                )


def _is_state_call(node: ast.Call) -> bool:
    """``MissionState(...)``, ``MissionState.empty(...)``, ``MissionState.model_validate(...)``
    or ``<x>.model_copy(...)`` — anything that yields a new state value."""
    fn = node.func
    if isinstance(fn, ast.Name):
        return fn.id == "MissionState"
    if isinstance(fn, ast.Attribute):
        if fn.attr == "model_copy":
            return True
        return isinstance(fn.value, ast.Name) and fn.value.id == "MissionState"
    return False
