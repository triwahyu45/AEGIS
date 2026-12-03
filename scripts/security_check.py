#!/usr/bin/env python3
"""
security_check.py — Zero-dependency static security & hygiene scanner for Python/JS/YAML repos.

Usage:
  python -B scripts/security_check.py <target_dir>
  python -B scripts/security_check.py --self-test
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

RULES = [
    ("subprocess_shell_true", re.compile(r"subprocess\.[a-zA-Z_]+\([^)]*shell\s*=\s*True")),
    ("hardcoded_gh_token", re.compile(r"\b(?:ghp|gho|github_pat)_[A-Za-z0-9_]{20,}\b")),
    ("hardcoded_aws_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private_key_block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]

EXTS = {".py", ".js", ".ts", ".sh", ".ps1", ".yml", ".yaml", ".json"}


def scan_text(text: str) -> list[str]:
    hits = []
    for name, rx in RULES:
        if rx.search(text):
            hits.append(name)
    return hits


def scan_dir(root: Path) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    self_path = Path(__file__).resolve()
    for p in root.rglob("*"):
        if not p.is_file() or "__pycache__" in p.parts or ".git" in p.parts:
            continue
        if p.suffix.lower() not in EXTS or p.resolve() == self_path:
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        hits = scan_text(txt)
        if hits:
            findings.append({"file": str(p.relative_to(root)), "rules": hits})
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Zero-dependency static security scanner")
    parser.add_argument("target", nargs="?", type=Path, default=None)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        clean = scan_text("print('hello world')")
        synthetic = "subprocess." + "run('ls', " + "shell=True)"
        flagged = scan_text(synthetic)
        ok = (clean == []) and ("subprocess_shell_true" in flagged)
        print(json.dumps({"clean": clean, "flagged": flagged, "pass": ok}, indent=2))
        return 0 if ok else 1

    if not args.target or not args.target.is_dir():
        parser.print_help()
        return 1

    res = scan_dir(args.target)
    print(json.dumps({"target": str(args.target), "findings": res, "pass": len(res) == 0}, indent=2))
    return 0 if not res else 1


if __name__ == "__main__":
    raise SystemExit(main())
