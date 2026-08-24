#!/usr/bin/env python3
"""Refresh a small SVG snapshot from GitHub's public REST API.

No third-party dependencies are required. GITHUB_TOKEN is optional but supported.
"""
from __future__ import annotations

import json
import os
import ssl
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "generated" / "github-stats.svg"
USERNAME = "JS-code7"
API = f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated"


def get_repositories() -> list[dict]:
    req = urllib.request.Request(
        API,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "JS-code7-profile-updater",
        },
    )
    token = os.getenv("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    context = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=20, context=context) as response:
        return json.load(response)


def escape(value: object) -> str:
    text = str(value)
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def build_svg(repos: list[dict]) -> str:
    public_repos = len(repos)
    stars = sum(int(r.get("stargazers_count", 0) or 0) for r in repos)
    forks = sum(int(r.get("forks_count", 0) or 0) for r in repos)
    languages = sorted({r.get("language") for r in repos if r.get("language")})
    language_text = ", ".join(languages[:5]) if languages else "Not reported"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 170" role="img" aria-labelledby="title desc">
<title id="title">GitHub snapshot for {USERNAME}</title>
<desc id="desc">Public repository count, stars, forks and top reported languages.</desc>
<rect width="980" height="170" rx="22" fill="#0D1117"/>
<rect x="20" y="20" width="940" height="130" rx="16" fill="#161B22" stroke="#30363D"/>
<text x="50" y="55" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="18" font-weight="700" fill="#F0F6FC">Public repository snapshot</text>
<text x="50" y="96" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="28" font-weight="700" fill="#58A6FF">{public_repos}</text>
<text x="50" y="120" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="13" fill="#8B949E">repositories</text>
<text x="210" y="96" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="28" font-weight="700" fill="#A371F7">{stars}</text>
<text x="210" y="120" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="13" fill="#8B949E">stars</text>
<text x="350" y="96" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="28" font-weight="700" fill="#3FB950">{forks}</text>
<text x="350" y="120" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="13" fill="#8B949E">forks</text>
<text x="490" y="92" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="15" font-weight="700" fill="#F0F6FC">Reported languages</text>
<text x="490" y="118" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="14" fill="#8B949E">{escape(language_text)}</text>
<text x="50" y="145" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="11" fill="#8B949E">Generated from GitHub public repository metadata for {USERNAME}.</text>
</svg>'''


def main() -> int:
    try:
        repos = get_repositories()
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        print(f"GitHub metadata refresh unavailable: {exc}")
        # Keep local/offline development usable. GitHub Actions is the
        # authoritative runtime for scheduled refreshes and fails loudly if
        # the API is unavailable there.
        if os.getenv("GITHUB_ACTIONS", "").lower() == "true":
            return 1
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(build_svg([]), encoding="utf-8")
        return 0
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build_svg(repos), encoding="utf-8")
    print(f"Updated {OUT} from {len(repos)} public repositories.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
