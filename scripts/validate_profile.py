#!/usr/bin/env python3
"""Validate the profile repository without third-party dependencies."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"

REQUIRED = [
    Path("README.md"),
    Path("SECURITY.md"),
    Path("assets/profile-banner.svg"),
    Path("assets/architecture.svg"),
    Path("assets/ai-stack.svg"),
    Path("generated/github-stats.svg"),
    Path("scripts/generate_assets.py"),
    Path("scripts/update_profile.py"),
    Path("scripts/validate_profile.py"),
    Path(".github/workflows/validate-profile.yml"),
    Path(".github/workflows/update-profile.yml"),
]


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def check_files() -> None:
    for path in REQUIRED:
        if not (ROOT / path).is_file():
            fail(f"missing required file: {path}")


def check_code_fences(text: str) -> None:
    fences = re.findall(r"^\s*```", text, flags=re.MULTILINE)
    if len(fences) % 2:
        fail("unbalanced Markdown code fences")


def check_relative_images(text: str) -> None:
    patterns = re.findall(r"!\[[^\]]*\]\((\./[^)]+)\)", text)
    for target in patterns:
        if target.startswith("./assets/") or target.startswith("./generated/"):
            if not (ROOT / target[2:]).exists():
                fail(f"broken local image path: {target}")


def check_local_links(text: str) -> None:
    for target in re.findall(r"\[[^\]]+\]\((\./[^)]+)\)", text):
        if target.startswith("./") and not target.startswith("./assets/"):
            clean = target.split("#", 1)[0]
            if clean and not (ROOT / clean[2:]).exists():
                fail(f"broken local link: {target}")


def check_html_pairs(text: str) -> None:
    for tag in ("details", "summary"):
        opens = len(re.findall(fr"<{tag}(?:\s[^>]*)?>", text))
        closes = len(re.findall(fr"</{tag}>", text))
        if opens != closes:
            fail(f"unbalanced HTML tag: {tag}")


def check_secrets(text: str) -> None:
    bad = [
        r"BEGIN (?:RSA|OPENSSH|EC|DSA) PRIVATE KEY",
        r"gh[pousr]_[A-Za-z0-9_]{20,}",
        r"AKIA[0-9A-Z]{16}",
        r"AIza[0-9A-Za-z_-]{20,}",
        r"sk-[A-Za-z0-9]{20,}",
    ]
    for pattern in bad:
        if re.search(pattern, text):
            fail(f"possible credential pattern detected: {pattern}")


def main() -> int:
    check_files()
    text = README.read_text(encoding="utf-8")
    check_code_fences(text)
    check_relative_images(text)
    check_local_links(text)
    check_html_pairs(text)
    check_secrets(text)
    print("PASS: profile files, Markdown fences, local links, HTML pairs and secret-pattern checks are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
