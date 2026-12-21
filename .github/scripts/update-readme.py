#!/usr/bin/env python3
"""Update the project highlights section in the GitHub profile README."""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from typing import Any

OWNER = "Eli-Mira"
API_URL = f"https://api.github.com/users/{OWNER}/repos"
USER_AGENT = "Eli-Mira-Profile-Sync"
MAX_PAGES = 50

MAIN_PROJECTS = [
    "novara-platform",
    "erp-medical-dms",
    "HarnessXGate",
    "hearth-pos",
    "upgradeatlas",
    "EliLain-Intel-Public",
]


def fetch_repos(token: str) -> list[dict[str, Any]]:
    """Return every public repo for OWNER, following GitHub pagination."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": USER_AGENT,
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    repos: list[dict[str, Any]] = []
    for page in range(1, MAX_PAGES + 1):
        req = urllib.request.Request(f"{API_URL}?per_page=100&page={page}", headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except (OSError, ValueError) as exc:
            # URLError/HTTPError are OSError; JSON and UTF-8 errors are ValueError.
            raise RuntimeError(f"GitHub API request failed: {exc}") from exc

        if not isinstance(data, list):
            raise RuntimeError("GitHub API returned an unexpected response")

        if not data:
            return repos

        repos.extend(item for item in data if isinstance(item, dict))

    raise RuntimeError(f"GitHub API pagination did not finish within {MAX_PAGES} pages")


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN", "").strip()

    try:
        repos = fetch_repos(token)
    except RuntimeError as exc:
        print(exc, file=sys.stderr)
        return 1

    by_name = {
        repo["name"]: repo
        for repo in repos
        if isinstance(repo.get("name"), str) and not repo.get("private")
    }
    project_lines = []
    for name in MAIN_PROJECTS:
        repo = by_name.get(name)
        if not repo:
            continue
        desc = " ".join((repo.get("description") or "Software project").split())
        project_lines.append(f"- [{name}](https://github.com/{OWNER}/{name}) — {desc}")

    if not project_lines:
        print("No matching public showcase repos returned; leaving README untouched.")
        return 0

    try:
        with open("README.md", "r", encoding="utf-8") as f:
            content = f.read()
    except OSError as exc:
        print(f"Failed to read README.md: {exc}", file=sys.stderr)
        return 1

    pattern = r"(## Projects\n\n)(.*?)(\n## |\n?\Z)"

    def render(match: re.Match[str]) -> str:
        # Function replacement keeps backslashes in repo descriptions literal.
        return match.group(1) + "\n".join(project_lines) + match.group(3)

    new_content, count = re.subn(pattern, render, content, count=1, flags=re.DOTALL)

    if count == 0:
        print("README.md has no '## Projects' section to update.", file=sys.stderr)
        return 1

    if new_content == content:
        print("No README changes needed.")
        return 0

    try:
        with open("README.md", "w", encoding="utf-8", newline="\n") as f:
            f.write(new_content)
    except OSError as exc:
        print(f"Failed to write README.md: {exc}", file=sys.stderr)
        return 1

    print(f"Updated {len(project_lines)} projects in README.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
