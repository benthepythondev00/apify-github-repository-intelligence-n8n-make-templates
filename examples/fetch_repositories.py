#!/usr/bin/env python3
"""Quickstart script to query GitHub Repository Intelligence on Apify.

Usage:
    APIFY_TOKEN=... python3 examples/fetch_repositories.py "language:python stars:>1000" 5
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request

ENDPOINT = (
    "https://api.apify.com/v2/acts/benthepythondev~github-repository-intelligence/"
    "run-sync-get-dataset-items?clean=true&format=json"
)


def main() -> int:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        print("Set APIFY_TOKEN from https://console.apify.com/settings/integrations", file=sys.stderr)
        return 1
    query = sys.argv[1] if len(sys.argv) > 1 else "language:python stars:>1000"
    max_results = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    payload: dict[str, object] = {
        "mode": "search",
        "searchQuery": query,
        "sortBy": "stars",
        "maxResults": max_results,
        "includeReadme": True,
        "includeTopics": True,
        "includeLanguages": True,
    }
    gh_token = os.environ.get("GITHUB_TOKEN", "").strip()
    if gh_token:
        payload["githubToken"] = gh_token

    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        rows = json.loads(resp.read().decode("utf-8"))
    for row in rows:
        if not row.get("full_name"):
            continue
        readme_chars = len((row.get("readme") or {}).get("content") or "")
        print(
            f"{row['full_name']} | stars={row.get('stars')} | lang={row.get('language')} "
            f"| license={row.get('license')} | readme_chars={readme_chars}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
