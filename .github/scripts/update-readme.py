#!/usr/bin/env python3
"""Keep the profile README project list in sync with GitHub."""

import json
import os
import re
import urllib.request

MAIN_PROJECTS = [
    "erp-medical-dms",
    "HarnessXGate",
    "gesture-control",
    "hearth-pos",
]

START = "<!-- projects:start -->"
END = "<!-- projects:end -->"
CR = chr(13)
LF = chr(10)


def build_lines(repos):
    lines = []
    for name in MAIN_PROJECTS:
        repo = next((item for item in repos if item.get("name") == name), None)
        if repo is None:
            continue
        description = (repo.get("description") or "").replace(chr(8212), ",")
        url = "https://github.com/Eli-Mira/" + name
        lines.append("- [" + name + "](" + url + "): " + description)
    return lines


def replace_section(content, lines):
    if not lines or START not in content or END not in content:
        return content
    pattern = re.compile(
        re.escape(START) + CR + "?" + LF + ".*?" + CR + "?" + LF + re.escape(END),
        re.DOTALL,
    )
    existing = pattern.search(content)
    if existing and all(
        "https://github.com/Eli-Mira/" + name in existing.group(0)
        for name in MAIN_PROJECTS
    ):
        return content
    block = LF.join(lines)
    return pattern.sub(START + LF + block + LF + END, content, count=1)


def main():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("No GITHUB_TOKEN provided")
        return

    url = "https://api.github.com/user/repos?per_page=100&sort=updated"
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": "token " + token,
            "Accept": "application/vnd.github.v3+json",
        },
    )
    with urllib.request.urlopen(req) as resp:
        repos = json.loads(resp.read())

    with open("README.md", encoding="utf-8") as handle:
        content = handle.read()

    new_content = replace_section(content, build_lines(repos))
    if new_content == content:
        print("No changes needed")
        return

    with open("README.md", "w", encoding="utf-8") as handle:
        handle.write(new_content)
    print("Updated project list")


if __name__ == "__main__":
    main()
