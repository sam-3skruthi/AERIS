# ruff: noqa: E501  (one-off audit script; long report strings)
"""Read-only privacy/secret scan of committed logs and of every blob in git history. Prints counts and
locations only; matched sensitive VALUES are never written to the report.
    .venv/bin/python analysis/privacy_scan.py logs|history
"""

import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

# Personal terms are NOT hard-coded: they are read from the git-ignored var/privacy_terms.json.
TERMS = json.loads((Path(__file__).resolve().parents[1] / "var" / "privacy_terms.json").read_text())
U, H, N = (re.escape(TERMS[k]) for k in ("local_username", "account_handle", "co_author_name"))
PATTERNS = {
    "local_username_path": rf"/Users/{U}",
    "other_home_path": rf"/(?:Users|home)/(?!{U})[A-Za-z0-9._-]+/",
    "username_token": rf"(?<![A-Za-z/]){U}",
    "account_handle": H,
    "co_author_name": N,
    "student_id": r"ENG\d{2}[A-Z]{2}\d{4}",
    "email": r"[A-Za-z0-9._%+-]+@(?!anthropic\.com|local\b|pytest|st\.)[A-Za-z0-9-]+\.[A-Za-z]{2,}",
    "api_key_or_token": r"sk-ant-[\w-]{10,}|sk-[A-Za-z0-9]{32,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{20,}|hf_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}|AIza[\w-]{30,}|xox[abp]-[\w-]{10,}",
    "private_key": r"BEGIN [A-Z ]*PRIVATE KEY",
    "ssh_public_key": r"ssh-(?:ed25519|rsa) AAAA",
    "bearer_or_password": r"(?i)authorization:\s*bearer\s+\S{8,}|(?<![_\w])password\s*[=:]\s*['\"][^'\"]{4,}",
    "non_loopback_ipv4": r"(?<![\d.])(?!127\.|0\.0\.0\.0)(?:10|192\.168|172\.(?:1[6-9]|2\d|3[01]))(?:\.\d{1,3}){2,3}(?![\d.])",
    "mac_address": r"(?<![0-9A-Fa-f:])(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}(?![0-9A-Fa-f:])",
    "hardware_serial_or_uuid": r"(?i)serial number|hardware uuid|IOPlatformUUID",
}
RX = {k: re.compile(v) for k, v in PATTERNS.items()}


def git(*a: str) -> str:
    return subprocess.run(["git", *a], capture_output=True, text=True, errors="replace", check=True).stdout


def logs() -> None:
    files = [f for f in git("ls-files").splitlines() if re.search(r"\.log$|_log\.txt$|/logs/", f)]
    for f in files:
        text = Path(f).read_text(errors="replace")
        lines = text.splitlines()
        hits = {k: sum(1 for ln in lines if r.search(ln)) for k, r in RX.items()}
        print(f"{f}: {len(lines)} lines, {len(text.encode())} bytes; lines matching: {({k: v for k, v in hits.items() if v} or 'none')}")


def history() -> None:
    commits = git("rev-list", "--reverse", "HEAD").split()
    first: dict[tuple[str, str], str] = {}
    per_commit: dict[str, dict[str, set[str]]] = defaultdict(lambda: defaultdict(set))
    cache: dict[str, set[str]] = {}
    for c in commits:
        for line in git("ls-tree", "-r", c).splitlines():
            meta, path = line.split("\t", 1)
            blob = meta.split()[2]
            if blob not in cache:
                raw = subprocess.run(["git", "cat-file", "blob", blob], capture_output=True, check=True).stdout
                text = raw.decode("utf-8", errors="replace")
                cache[blob] = {k for k, r in RX.items() if r.search(text)}
            for k in cache[blob]:
                per_commit[c][k].add(path)
                first.setdefault((k, path), c)
    head = commits[-1]
    print("COMMITS", len(commits))
    kinds = sorted({k for k, _ in first})
    print("KINDS FOUND", kinds)
    for k in kinds:
        paths = sorted(p for kk, p in first if kk == k)
        print(f"\n## {k}: {len(paths)} paths")
        for p in paths:
            cs = [c[:7] for c in commits if p in per_commit[c].get(k, set())]
            print(f"- {p} | first {first[(k, p)][:7]} | present in {len(cs)} commit trees: {cs[0]}..{cs[-1]} | at HEAD: {'yes' if p in per_commit[head].get(k, set()) else 'no'}")
    print("\n## per commit (number of paths holding each kind in that commit's tree)")
    for c in commits:
        print(c[:7], dict(Counter({k: len(v) for k, v in per_commit[c].items()})))
    print("\n## commit messages")
    msgs = git("log", "--format=%H%x00%an <%ae>%x00%B%x01")
    for rec in msgs.split("\x01"):
        if "\x00" in rec:
            h, who, body = rec.strip("\n").split("\x00", 2)
            found = [k for k, r in RX.items() if r.search(body) or r.search(who)]
            if found:
                print(h[:7], found)


if __name__ == "__main__":
    {"logs": logs, "history": history}[sys.argv[1]]()
