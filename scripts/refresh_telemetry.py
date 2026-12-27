#!/usr/bin/env python3
"""Generate public GitHub telemetry as a self-contained SVG. No dependencies."""
import argparse
import collections
import html
import json
import os
import pathlib
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "telemetry.svg"


def api(path):
    request = urllib.request.Request(
        "https://api.github.com" + path,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "almostcoderr-cosmic-profile",
            "X-GitHub-Api-Version": "2022-11-28",
            **({"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"]}
               if os.environ.get("GITHUB_TOKEN") else {}),
        },
    )
    with urllib.request.urlopen(request, timeout=25) as response:
        return json.load(response)


def summarize(repositories, username):
    public = [r for r in repositories if not r.get("private")
              and (r.get("owner") or {}).get("login", "").lower() == username.lower()]
    original = [r for r in public if not r.get("fork")]
    project_repos = [r for r in original if r.get("name", "").lower() != username.lower()]
    languages = collections.Counter(r["language"] for r in project_repos if r.get("language"))
    return len(public), len(project_repos), sum(r.get("stargazers_count", 0) for r in project_repos), languages


def fetch_repositories(username):
    safe = urllib.parse.quote(username, safe="")
    result = []
    page = 1
    while True:
        batch = api(f"/users/{safe}/repos?type=owner&per_page=100&page={page}")
        if not isinstance(batch, list):
            raise ValueError("Unexpected repository response")
        result.extend(batch)
        if len(batch) < 100:
            return result
        page += 1


def escape(text):
    return html.escape(str(text), quote=True)


def render(data=None, updated=None):
    title = "Public GitHub telemetry"
    descr = "Repository counts and stars from public GitHub API data."
    fields = ("PUBLIC REPOS", "ORIGINAL PROJECT REPOS", "PROJECT STARS")
    values = ("—", "—", "—") if data is None else data[:3]
    lang = "Waiting for the first workflow run" if data is None else (
        "Primary languages: " + "  ·  ".join(f"{name} ({count})" for name, count in data[3].most_common(4))
        if data[3] else "No primary languages reported for original projects"
    )
    # Keep the language line inside the frame.
    if len(lang) > 82:
        lang = lang[:79] + "…"
    footer = "Run Refresh cosmic profile to activate" if data is None else f"Updated {updated} UTC  •  Original projects exclude forks and the profile repo"
    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="226" viewBox="0 0 920 226" role="img" aria-labelledby="title desc">
<title id="title">{title}</title><desc id="desc">{descr}</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0B1326"/><stop offset="1" stop-color="#1A1337"/></linearGradient>
  <linearGradient id="num"><stop stop-color="#B8D9FF"/><stop offset="1" stop-color="#CAB6FF"/></linearGradient>
</defs>
<rect x=".5" y=".5" width="919" height="225" rx="18" fill="url(#bg)" stroke="#51438A"/>
<circle cx="32" cy="31" r="4" fill="#97BFFF"/>
<text x="48" y="35" font-family="monospace" font-size="12" letter-spacing="2" fill="#A9C4F5">PUBLIC GITHUB TELEMETRY</text>
<path d="M781 21h100M833 11v20M859 16v10" stroke="#60529B" stroke-width="1"/>
"""]
    for index, (label, value) in enumerate(zip(fields, values)):
        x = 20 + index * 294
        parts.append(f"""<rect x="{x}" y="53" width="286" height="101" rx="12" fill="#161B35" stroke="#3D3766"/>
<text x="{x+15}" y="77" font-family="monospace" font-size="12" letter-spacing=".65" fill="#C4C8E8">{escape(label)}</text>
<text x="{x+15}" y="133" font-family="system-ui,Arial,sans-serif" font-size="46" font-weight="750" fill="url(#num)">{escape(value)}</text>""")
    parts.append(f"""<text x="23" y="178" font-family="system-ui,Arial,sans-serif" font-size="14" fill="#B8CCF5">{escape(lang)}</text>
<text x="23" y="204" font-family="system-ui,Arial,sans-serif" font-size="12" fill="#939DBD">{escape(footer)}</text>
</svg>""")
    return "\n".join(parts) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--placeholder", action="store_true", help="Render without any account data")
    args = parser.parse_args()
    if args.placeholder:
        svg = render()
    else:
        username = os.environ.get("PROFILE_USER", "almostcoderr")
        data = summarize(fetch_repositories(username), username)
        svg = render(data, datetime.now(timezone.utc).strftime("%Y-%m-%d"))
    OUT.write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
