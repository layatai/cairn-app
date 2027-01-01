#!/usr/bin/env python3
"""Open or update a GitHub issue when the scheduled download check fails."""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

TITLE = "Scheduled download check failed"
LABEL = "download-check"


def api(method: str, url: str, payload: dict | None = None) -> dict | list:
    token = os.environ["GITHUB_TOKEN"]
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "User-Agent": "cairn-app-download-check",
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            body = response.read().decode("utf-8")
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"GitHub API {method} {url} failed: {exc.code} {detail}") from exc


def main() -> int:
    repo = os.environ["GITHUB_REPOSITORY"]
    run_url = os.environ.get("CHECK_RUN_URL", "")
    summary = os.environ.get("CHECK_SUMMARY", "The scheduled advertised-download check failed.")
    owner, name = repo.split("/", 1)
    search = (
        f"https://api.github.com/search/issues?q=repo:{owner}/{name}"
        f"+is:issue+is:open+in:title:{TITLE.replace(' ', '+')}"
    )
    found = api("GET", search)
    items = found.get("items") if isinstance(found, dict) else []
    body = (
        f"{summary}\n\n"
        f"Workflow run: {run_url}\n\n"
        "GitHub also notifies the maintainer when a scheduled Actions run fails, "
        "if Actions notifications are enabled for this repository.\n\n"
        "This issue is updated by `.github/workflows/download-check.yml`."
    )
    if items:
        number = items[0]["number"]
        api(
            "POST",
            f"https://api.github.com/repos/{repo}/issues/{number}/comments",
            {"body": body},
        )
        print(f"Updated issue #{number}")
        return 0
    created = api(
        "POST",
        f"https://api.github.com/repos/{repo}/issues",
        {"title": TITLE, "body": body},
    )
    print(f"Opened issue #{created.get('number')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
