#!/usr/bin/env python3
"""Local pre-commit secret scan (no network, no secret printing).

Scans staged changes (default) or explicit files for common credential
patterns. Exits 1 on findings. Never prints matched secret values — only a
redacted fingerprint (first 4 characters + length) and the rule name.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

RULES: list[tuple[str, re.Pattern[str]]] = [
    ("private-key-block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})")),
    ("openai-style-key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("bearer-token", re.compile(r"(?i)\bauthorization\s*[:=]\s*['\"]?bearer\s+[A-Za-z0-9._-]{16,}")),
    (
        "assigned-secret",
        re.compile(
            r"(?i)\b(?:api[_-]?key|secret|token|password|passwd|access[_-]?key|client[_-]?secret)"
            r"\s*[:=]\s*['\"]?([A-Za-z0-9_./+=-]{12,})['\"]?"
        ),
    ),
]

PLACEHOLDER_HINTS = (
    "example", "placeholder", "changeme", "your_", "your-", "xxxx", "dummy",
    "test", "sample", "redacted", "none", "null", "false", "true",
)

BLOCKED_FILES = {".env", ".env.local", ".env.production"}
BLOCKED_SUFFIXES = (".pem", ".key", ".p12", ".pfx")


def _redact(value: str) -> str:
    if not value:
        return ""
    return f"{value[:4]}…(len={len(value)})"


def _is_placeholder(value: str) -> bool:
    low = value.strip().strip("'\"").lower()
    if low in {"", "none", "null", "false", "true"}:
        return True
    if low.startswith(("$", "<", "{", "%")):
        return True
    if any(h in low for h in PLACEHOLDER_HINTS):
        return True
    if set(low) <= {"*", "x", "-", "_", "."}:
        return True
    return False


def scan_text(path: str, text: str) -> list[str]:
    findings: list[str] = []
    base = Path(path).name
    if base in BLOCKED_FILES or path.endswith(BLOCKED_SUFFIXES):
        findings.append(f"{path}: blocked secret-bearing file type")
    for lineno, line in enumerate(text.splitlines(), start=1):
        # Skip obvious documentation lines that only name env vars without a value.
        for name, rx in RULES:
            for match in rx.finditer(line):
                value = match.group(1) if match.groups() else match.group(0)
                if _is_placeholder(value):
                    continue
                findings.append(f"{path}:{lineno}: {name} {_redact(value)}")
    return findings


def _staged_files() -> list[str]:
    proc = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        capture_output=True, text=True, check=True,
    )
    return [p for p in proc.stdout.splitlines() if p.strip()]


def _staged_content(path: str) -> str:
    proc = subprocess.run(
        ["git", "show", f":{path}"], capture_output=True, text=True, errors="replace"
    )
    return proc.stdout if proc.returncode == 0 else ""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scan staged changes for secrets.")
    parser.add_argument("paths", nargs="*", help="Optional explicit files instead of staged diff")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)

    paths = args.paths or _staged_files()
    findings: list[str] = []
    for path in paths:
        target = Path(path)
        if not target.is_file():
            continue
        try:
            raw = target.read_bytes()
        except OSError:
            continue
        if b"\x00" in raw:
            continue
        text = raw.decode("utf-8", errors="replace")
        findings.extend(scan_text(path, text))

    if findings:
        print("SECRET SCAN FAILED — do not commit:", file=sys.stderr)
        for item in findings:
            print(f"  - {item}", file=sys.stderr)
        return 1
    if not args.quiet:
        print(f"secret scan OK ({len(paths)} file(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
