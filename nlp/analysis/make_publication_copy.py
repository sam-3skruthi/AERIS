# ruff: noqa: E501  (one-off release tool; long report strings)
"""Build a SANITIZED publication copy of the history in a NEW directory. The source repository is only read.

    .venv/bin/python analysis/make_publication_copy.py --dest <new-empty-path>

Method: `git init` + `git fetch <source path>` (no remote is configured), then `git filter-branch` in the new
repository only: remove excluded files from every commit, redact personal terms in text files and commit
messages, replace author/committer identity, purge the unfiltered objects, add one commit of publication
notes with an old->new commit map, and verify every remaining object. Personal terms are read from the
git-ignored var/privacy_terms.json and are never written into the copy.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

UI = "nlp/src/missionstate/ui/"
EXCLUDE = ["nlp/experiments/logs/ollama_server_session.log",
           # local run log of a crashed run: carries local filesystem paths and no evidence value
           "nlp/experiments/superseded/prefix_llm_nocontext_CRASHED_log.txt",
           *[UI + f for f in ("backend.py", "components.py", "theme.py", "evaldata.py", "views/__init__.py",
                              "views/explorer.py", "views/mission_control.py", "views/nlp.py", "views/validation.py")]]  # fmt: skip
OLD_CONFIG = "nlp/.streamlit/config.toml"
PLACEHOLDER = ("AERIS authors", "noreply@local")
STUDENT = re.compile(r"ENG\d{2}[A-Z]{2}\d{4}")


def rules(terms: dict[str, str]) -> list[tuple[re.Pattern[str], str]]:
    u = re.escape(terms["local_username"])
    return [(re.compile(f"/Users/{u}"), "/Users/<user>"),
            (re.compile(re.escape(terms["co_author_full"])), "[co-author]"),
            (re.compile(re.escape(terms["co_author_name"])), "[co-author]"),
            (re.compile(re.escape(terms["account_handle"])), "<account>"),
            (re.compile(rf"(?<![A-Za-z]){u}"), "<user>"),
            (STUDENT, "[identifier withheld]")]  # fmt: skip


def redact(text: str, rx: list[tuple[re.Pattern[str], str]]) -> str:
    for pattern, new in rx:
        text = pattern.sub(new, text)
    return text


def tree_filter(terms_file: str, old_config_blob: str) -> None:
    """Runs inside filter-branch's temporary checkout of one commit."""
    rx = rules(json.loads(Path(terms_file).read_text()))
    for path in EXCLUDE:
        Path(path).unlink(missing_ok=True)
    cfg = Path(OLD_CONFIG)
    if cfg.exists():
        blob = subprocess.run(["git", "hash-object", str(cfg)], capture_output=True, text=True, check=True).stdout.strip()
        if blob == old_config_blob:
            cfg.unlink()
    for p in Path(".").rglob("*"):
        if p.is_file() and not p.is_symlink():
            try:
                text = p.read_bytes().decode("utf-8")
            except UnicodeDecodeError:
                continue
            new = redact(text, rx)
            if new != text:
                p.write_bytes(new.encode("utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dest", type=Path, required=True)
    a = ap.parse_args()
    me = Path(__file__).resolve()
    source = me.parents[2]
    terms_file = me.parents[1] / "var" / "privacy_terms.json"
    terms = json.loads(terms_file.read_text())
    dest = a.dest.resolve()
    if dest.exists() or source == dest or source in dest.parents:
        print("refusing: destination must be a new path outside the source repository")
        return 2

    def src(*args: str) -> str:
        return subprocess.run(["git", "-C", str(source), *args], capture_output=True, text=True, check=True).stdout

    def dst(*args: str, env: dict[str, str] | None = None) -> str:
        r = subprocess.run(["git", "-C", str(dest), *args], capture_output=True, text=True, env=env, errors="replace")
        if r.returncode:
            raise SystemExit(f"git {' '.join(args)} failed: {r.stderr[-800:]}")
        return r.stdout

    before = src("rev-parse", "HEAD").strip()
    old_commits = src("rev-list", "--reverse", "main").split()
    old_config_blob = src("rev-parse", f"{old_commits[0]}:{OLD_CONFIG}").strip()
    dest.mkdir(parents=True)
    dst("init", "-q", "-b", "publication")
    dst("fetch", "-q", "--no-tags", str(source), "main")
    dst("reset", "-q", "--hard", "FETCH_HEAD")
    env = os.environ | {"FILTER_BRANCH_SQUELCH_WARNING": "1"}
    quoted = f"'{sys.executable}' -I '{me}'"
    env_filter = "".join(f"export GIT_{who}_{k}='{v}'; " for who in ("AUTHOR", "COMMITTER") for k, v in zip(("NAME", "EMAIL"), PLACEHOLDER, strict=True))
    dst("filter-branch", "-f", "--tree-filter", f"{quoted} --tree-filter '{terms_file}' {old_config_blob}",
        "--msg-filter", f"{quoted} --msg-filter '{terms_file}'", "--env-filter", env_filter, "--", "publication", env=env)  # fmt: skip
    new_commits = dst("rev-list", "--reverse", "publication").split()
    assert len(new_commits) == len(old_commits), "commit count changed"

    notes = ["# Publication notes (sanitized history)\n",
             "This history was derived from the original project repository. The original is retained, unmodified, by the authors.\n",
             "## Changes applied to every commit",
             "- removed: " + ", ".join(f"`{p}`" for p in EXCLUDE),
             f"- removed: the baseline version of `{OLD_CONFIG}` (unknown authorship); the current AERIS version is kept",
             "- redacted in text files and commit messages: local home-directory user name, account handle, one personal name, student identifiers",
             f"- author and committer replaced by `{PLACEHOLDER[0]}`; dates unchanged",
             "\n## Consequences",
             "- **Commit hashes differ.** Run configurations, reports and the paper's reproducibility records cite ORIGINAL hashes; use the map below.",
             "- The timing evidence for the pre-declared context endpoint rests on the original repository; this copy keeps commit order and dates but is not that record.",
             "- Recorded source-tree hashes cannot be recomputed here because excluded Python files were part of them. All other source files are unchanged.",
             "- Some documents still mention excluded files.",
             "- **No licence is granted.**",
             "\n## Commit map (original -> publication)", "| original | publication |", "|---|---|",
             *[f"| `{o[:10]}` | `{n[:10]}` |" for o, n in zip(old_commits, new_commits, strict=True)]]  # fmt: skip
    (dest / "PUBLICATION_NOTES.md").write_text("\n".join(notes) + "\n")
    dst("add", "PUBLICATION_NOTES.md")
    dst("-c", f"user.name={PLACEHOLDER[0]}", "-c", f"user.email={PLACEHOLDER[1]}", "commit", "-q", "-m",
        "Publication notes for the sanitized history\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>")  # fmt: skip

    # purge every unfiltered object
    for ref in dst("for-each-ref", "--format=%(refname)", "refs/original").split():
        dst("update-ref", "-d", ref)
    (dest / ".git" / "FETCH_HEAD").unlink(missing_ok=True)
    (dest / ".git" / "ORIG_HEAD").unlink(missing_ok=True)
    dst("reflog", "expire", "--expire=now", "--all")
    dst("gc", "-q", "--prune=now")

    # verify EVERY object left in the new repository, reachable or not
    rx = [p for p, _ in rules(terms)]
    listing = dst("cat-file", "--batch-all-objects", "--batch-check=%(objectname) %(objecttype)").split("\n")
    hits, n = [], 0
    for line in filter(None, listing):
        sha, kind = line.split()
        if kind == "tree":
            continue
        n += 1
        raw = subprocess.run(["git", "-C", str(dest), "cat-file", kind, sha], capture_output=True, check=True).stdout.decode("utf-8", "replace")
        if any(p.search(raw) for p in rx):
            hits.append((kind, sha[:10]))
    survivors = [p for p in EXCLUDE if dst("log", "--all", "--format=%h", "--", p).strip()]
    old_objects = [c for c in old_commits if subprocess.run(["git", "-C", str(dest), "cat-file", "-e", c], capture_output=True).returncode == 0]

    # which files differ from the original HEAD, and is the evidence untouched?
    def tree(run, rev: str) -> dict[str, str]:  # noqa: ANN001
        return {ln.split("\t", 1)[1]: ln.split()[2] for ln in run("ls-tree", "-r", rev).splitlines()}

    o, p = tree(src, "main"), tree(dst, "publication")
    changed = sorted(k for k in o.keys() & p.keys() if o[k] != p[k])
    removed = sorted(o.keys() - p.keys())
    evidence = [k for k in changed + removed if re.match(r"nlp/(data/|experiments/.*\.(json|jsonl)$|src/|tests/|scripts/|paper/|analysis/out/)|submission/", k) and k not in EXCLUDE]
    result = {"source_head_unchanged": src("rev-parse", "HEAD").strip() == before, "commits_original": len(old_commits),
              "commits_publication": len(new_commits) + 1, "publication_head": dst("rev-parse", "HEAD").strip(),
              "remotes_in_copy": dst("remote").split(), "objects_scanned": n, "objects_with_personal_terms": hits,
              "excluded_paths_still_in_history": survivors, "original_commit_objects_present": len(old_objects),
              "files_changed_vs_original_head": changed, "files_removed_vs_original_head": removed,
              "unexpected_changes_to_evidence_or_code": evidence}  # fmt: skip
    print(json.dumps(result, indent=2))
    ok = result["source_head_unchanged"] and not (hits or survivors or old_objects or evidence or result["remotes_in_copy"])
    print("VERIFICATION:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--tree-filter":
        tree_filter(sys.argv[2], sys.argv[3])
    elif len(sys.argv) > 1 and sys.argv[1] == "--msg-filter":
        sys.stdout.write(redact(sys.stdin.read(), rules(json.loads(Path(sys.argv[2]).read_text()))))
    else:
        raise SystemExit(main())
