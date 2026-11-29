"""parsing/ may import schema/ only; context/ stays downstream (DEC-030).

Complements ``test_architecture_boundaries.py`` (which forbids specific
packages) with the positive statement: every intra-project import in
``parsing/`` resolves inside ``missionstate.schema`` or ``missionstate.parsing``.
"""

import ast
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "src" / "missionstate"


def _project_imports(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(a.name for a in node.names if a.name.startswith("missionstate"))
        elif (
            isinstance(node, ast.ImportFrom)
            and node.module
            and node.module.startswith("missionstate")
        ):
            names.add(node.module)
    return names


def test_parsing_imports_only_schema_and_itself() -> None:
    for path in (SRC / "parsing").rglob("*.py"):
        for name in _project_imports(path):
            assert name.startswith(("missionstate.schema", "missionstate.parsing")), (
                f"{path.name} imports {name}"
            )


def test_schema_does_not_import_parsing() -> None:
    for path in (SRC / "schema").rglob("*.py"):
        assert not any(n.startswith("missionstate.parsing") for n in _project_imports(path))


def test_context_does_not_import_parsing_and_parsing_does_not_import_context() -> None:
    for path in (SRC / "context").rglob("*.py"):
        assert not any(n.startswith("missionstate.parsing") for n in _project_imports(path))
    for path in (SRC / "parsing").rglob("*.py"):
        assert not any(n.startswith("missionstate.context") for n in _project_imports(path))


def test_parsing_never_names_session_or_engine_symbols() -> None:
    """Belt and braces: no *code* reference to grounding/state machinery (docstrings excluded)."""
    forbidden = {"SessionContext", "ContextResolver", "apply", "RuleValidator", "MissionState"}
    for path in (SRC / "parsing").rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
        attrs = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
        assert not (names | attrs) & forbidden, (
            f"{path.name} references {(names | attrs) & forbidden}"
        )
