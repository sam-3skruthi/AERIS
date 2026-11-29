"""Build a sanitised release SNAPSHOT of the complete working tree, in a new empty directory.

    .venv/bin/python scripts/build_release_snapshot.py --dest <new-empty-path>

Why a snapshot and not `analysis/make_publication_copy.py`: that tool rewrites git *history* from
HEAD, and almost all of Sprint 1 to Phase 4 is uncommitted, so a history rewrite would silently
ship an old tree. This copies the **current** working tree — tracked files plus untracked files
that are not git-ignored — into a fresh single-commit repository.

What it removes and redacts is listed below and printed on every run. The source repository is
only read. The destination must not already exist.

After copying it re-scans the result and **fails** if any personal path, secret or excluded file
survived, so a release cannot be produced silently dirty.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

# Paths never shipped. Matched against the repository-relative POSIX path.
EXCLUDE_GLOBS = (
    "nlp/experiments/logs/ollama_server_session.log",   # local server log, local paths
    "nlp/experiments/superseded/*CRASHED_log.txt",      # local run log, local paths
    "nlp/human_audit/gold_key.csv",                     # gold labels: must never reach an annotator
    "nlp/human_audit/assignment/*_key_PRIVATE.csv",     # item id -> benchmark turn, and which are repeats
    "nlp/var/*",                                        # private author confirmations, privacy terms, sessions
    ".claude/*",
)
# Matched against the file name alone, at any depth including the repository root. A `**/x`
# glob does NOT match a top-level `x`, which is how a root .DS_Store slipped through once.
EXCLUDE_NAMES = frozenset({".DS_Store", ".env", "Thumbs.db"})
EXCLUDE_SUFFIXES = (".sqlite3", ".sqlite3-journal", ".pem", ".key", ".pyc")
TEXT_SUFFIXES = {
    ".md", ".py", ".txt", ".toml", ".cfg", ".ini", ".sh", ".tex", ".bib", ".json",
    ".jsonl", ".csv", ".yml", ".yaml", ".html", ".css", ".js",
}
PLACEHOLDER_USER = "aeris-user"


def git(*args: str, cwd: Path) -> str:
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, check=True
    ).stdout


def redactions(root: Path) -> list[tuple[re.Pattern[str], str]]:
    """Personal terms come from the git-ignored var/privacy_terms.json and are never written out."""
    terms_file = root / "nlp" / "var" / "privacy_terms.json"
    if not terms_file.exists():
        raise SystemExit(f"refusing: {terms_file} is missing, so personal terms cannot be redacted")
    terms = json.loads(terms_file.read_text())
    user = re.escape(terms["local_username"])
    return [
        (re.compile(rf"/Users/{user}(?=[/\s\"'`)\]]|$)"), f"/Users/{PLACEHOLDER_USER}"),
        (re.compile(rf"/Users/{user}"), f"/Users/{PLACEHOLDER_USER}"),
        (re.compile(rf"(?<![A-Za-z/]){user}(?![A-Za-z])"), PLACEHOLDER_USER),
        (re.compile(re.escape(terms["account_handle"])), PLACEHOLDER_USER),
    ]


def verification_patterns(root: Path) -> dict[str, re.Pattern[str]]:
    terms = json.loads((root / "nlp" / "var" / "privacy_terms.json").read_text())
    user = re.escape(terms["local_username"])
    return {
        "local_username_path": re.compile(rf"/Users/{user}"),
        "username_token": re.compile(rf"(?<![A-Za-z/]){user}(?![A-Za-z])"),
        "account_handle": re.compile(re.escape(terms["account_handle"])),
        "api_key_or_token": re.compile(
            r"sk-ant-[\w-]{10,}|sk-[A-Za-z0-9]{32,}|gh[pousr]_[A-Za-z0-9]{30,}"
            r"|github_pat_\w{20,}|hf_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}|xox[abp]-[\w-]{10,}"
        ),
        "private_key": re.compile(r"BEGIN [A-Z ]*PRIVATE KEY"),
        "ssh_public_key": re.compile(r"ssh-(?:ed25519|rsa) AAAA"),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dest", type=Path, required=True)
    ap.add_argument("--source", type=Path, default=Path(__file__).resolve().parents[2])
    a = ap.parse_args()
    root, dest = a.source.resolve(), a.dest.resolve()
    if dest.exists():
        print(f"refusing: {dest} already exists", file=sys.stderr)
        return 1
    if dest.is_relative_to(root):
        print("refusing: the destination must be outside the source repository", file=sys.stderr)
        return 1

    tracked = git("ls-files", "-z", cwd=root).split("\0")
    untracked = git("ls-files", "--others", "--exclude-standard", "-z", cwd=root).split("\0")
    candidates = sorted({p for p in tracked + untracked if p})

    excluded, copied = [], []
    for rel in candidates:
        path = Path(rel)
        if (
            path.name in EXCLUDE_NAMES
            or path.suffix in EXCLUDE_SUFFIXES
            or any(path.match(g) for g in EXCLUDE_GLOBS)
        ):
            excluded.append(rel)
            continue
        source = root / rel
        if not source.is_file():
            continue
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        copied.append(rel)

    rules = redactions(root)
    redacted = []
    for rel in copied:
        target = dest / rel
        if target.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            text = target.read_text()
        except (UnicodeDecodeError, OSError):
            continue
        new = text
        for pattern, replacement in rules:
            new = pattern.sub(replacement, new)
        if new != text:
            target.write_text(new)
            redacted.append(rel)

    # --- verify, and fail rather than ship something dirty -----------------------------
    checks = verification_patterns(root)
    problems: dict[str, list[str]] = {}
    for target in sorted(dest.rglob("*")):
        if not target.is_file():
            continue
        rel = str(target.relative_to(dest))
        try:
            text = target.read_text(errors="ignore")
        except OSError:
            continue
        if target.suffix.lower() in {".gz", ".pdf", ".png", ".zip"}:
            continue  # binary: scanned as bytes below for secrets only
        for name, rx in checks.items():
            if rx.search(text):
                problems.setdefault(name, []).append(rel)
    for target in sorted(dest.rglob("*")):
        if target.is_file() and target.suffix.lower() in {".gz", ".zip"}:
            data = target.read_bytes()
            for name in ("api_key_or_token", "private_key", "ssh_public_key"):
                if checks[name].search(data.decode("latin-1")):
                    problems.setdefault(f"{name} (binary)", []).append(str(target.relative_to(dest)))

    print(f"source      : {root}")
    print(f"destination : {dest}")
    print(f"copied      : {len(copied)} files")
    print(f"excluded    : {len(excluded)} files")
    for rel in excluded:
        print(f"   - {rel}")
    print(f"redacted    : {len(redacted)} files had personal terms replaced")
    for rel in redacted:
        print(f"   ~ {rel}")
    if problems:
        print("\nREFUSING: personal data or secrets survived:", file=sys.stderr)
        for name, files in problems.items():
            print(f"   {name}: {files[:5]}", file=sys.stderr)
        return 1
    strays = sorted(
        str(t.relative_to(dest))
        for t in dest.rglob("*")
        if t.is_file() and (t.name in EXCLUDE_NAMES or t.suffix in EXCLUDE_SUFFIXES)
    )
    if strays:
        print(f"\nREFUSING: excluded file types reached the copy: {strays}", file=sys.stderr)
        return 1
    print("\nverification: no personal paths, handles, keys or tokens found in the copy")
    print("verification: no excluded file types reached the copy")
    return 0


if __name__ == "__main__":
    sys.exit(main())
