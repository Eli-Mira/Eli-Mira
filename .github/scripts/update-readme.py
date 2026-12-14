#!/usr/bin/env python3
"""Update the project highlights section in the GitHub profile README."""

import json
import os
import re
import sys
import urllib.error
import urllib.request

MAIN_PROJECTS = [
    "novara-platform",
    "erp-medical-dms",
    "HarnessXGate",
    "hearth-pos",
    "upgradeatlas",
    "EliLain-Intel-Public",
]


def fetch_repos(token: str) -> list[dict]:
    url = "https://api.github.com/user/repos?per_page=100&sort=updated"
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "Eli-Mira-Profile-Sync",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data if isinstance(data, list) else []
    except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError, OSError) as exc:
        print(f"Skipping README update due to GitHub API error: {exc}", file=sys.stderr)
        return []


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        print("No GITHUB_TOKEN provided; skipping update.")
        return 0

    repos = fetch_repos(token)
    if not repos:
        return 0

    by_name = {r.get("name"): r for r in repos if isinstance(r, dict) and not r.get("private")}
    project_lines = []
    for name in MAIN_PROJECTS:
        repo = by_name.get(name)
        if not repo:
            continue
        desc = (repo.get("description") or "Software project").strip()
        project_lines.append(f"- [{name}](https://github.com/Eli-Mira/{name}) — {desc}")

    if not project_lines:
        print("No matching public showcase repos returned; leaving README untouched.")
        return 0

    try:
        with open("README.md", "r", encoding="utf-8") as f:
            content = f.read()
    except OSError as exc:
        print(f"Failed to read README.md: {exc}", file=sys.stderr)
        return 1

    pattern = r"(## Projects\n\n)(.*?)(\n## |\Z)"
    replacement = r"\1" + "\n".join(project_lines) + r"\3"
    new_content, count = re.subn(pattern, replacement, content, count=1, flags=re.DOTALL)

    if count == 0 or new_content == content:
        print("No README changes needed.")
        return 0

    with open("README.md", "w", encoding="utf-8", newline="\n") as f:
        f.write(new_content)

    print(f"Updated {len(project_lines)} projects in README.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
