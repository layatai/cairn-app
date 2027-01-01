#!/usr/bin/env python3
"""HEAD every advertised download and checksum listed in advertised-downloads.json."""

from __future__ import annotations

import argparse
import fnmatch
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

LIST_PATH = Path(__file__).resolve().parent / "advertised-downloads.json"
USER_AGENT = "cairn-app-download-check"


def load_list() -> dict:
    with LIST_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)


def request(url: str, method: str = "HEAD") -> tuple[int, str]:
    headers = {"User-Agent": USER_AGENT, "Accept": "*/*"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token and "api.github.com" in url:
        headers["Authorization"] = f"Bearer {token}"
        headers["Accept"] = "application/vnd.github+json"
    req = urllib.request.Request(url, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            return response.getcode() or 0, response.geturl()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.geturl() if hasattr(exc, "geturl") else url


def head_ok(url: str) -> tuple[bool, str]:
    status, final = request(url, "HEAD")
    if status in {405, 403, 400}:
        status, final = request(url, "GET")
    if status == 200:
        return True, f"200 {final}"
    return False, f"{status} {final}"


def latest_assets(repository: str) -> tuple[str, list[dict]]:
    api = f"https://api.github.com/repos/{repository}/releases/latest"
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(api, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as response:
        payload = json.load(response)
    return payload.get("tag_name") or "latest", payload.get("assets") or []


def resolve_entry(entry: dict, assets: list[dict]) -> tuple[str | None, str]:
    if entry.get("url"):
        return entry["url"], entry["url"]
    pattern = entry.get("latest_asset")
    if not pattern:
        return None, "entry has neither url nor latest_asset"
    matches = [asset for asset in assets if fnmatch.fnmatch(asset.get("name") or "", pattern)]
    if not matches:
        return None, f"latest release has no asset matching {pattern}"
    asset = matches[0]
    url = asset.get("browser_download_url")
    if not url:
        return None, f"asset {asset.get('name')} has no download URL"
    return url, f"{asset.get('name')} ({url})"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode",
        choices=("deploy", "schedule", "report"),
        default="schedule",
        help="deploy fails only required_for_deploy misses; schedule fails any miss; report never fails",
    )
    args = parser.parse_args()

    data = load_list()
    repository = data["repository"]
    tag, assets = latest_assets(repository)
    print(f"Latest release: {tag}")
    print(f"Mode: {args.mode}")

    required_failures: list[str] = []
    advisory_failures: list[str] = []

    for entry in data["downloads"]:
        ident = entry["id"]
        platform = entry.get("platform", "")
        kind = entry.get("kind", "")
        required = bool(entry.get("required_for_deploy"))
        url, resolved = resolve_entry(entry, assets)
        label = f"{ident} [{platform} {kind}]"
        if not url:
            message = f"{label}: {resolved}"
            print(f"MISS {message}")
            (required_failures if required else advisory_failures).append(message)
            continue
        ok, detail = head_ok(url)
        if ok:
            gate = "required" if required else "advisory"
            print(f"OK   {label} ({gate}): {detail}")
        else:
            message = f"{label}: HEAD {url} -> {detail}"
            print(f"MISS {message}")
            (required_failures if required else advisory_failures).append(message)

    print()
    print(f"Required misses: {len(required_failures)}")
    print(f"Advisory misses: {len(advisory_failures)}")
    for item in required_failures + advisory_failures:
        print(f"  - {item}")

    if args.mode == "report":
        return 0
    if args.mode == "deploy":
        return 1 if required_failures else 0
    return 1 if (required_failures or advisory_failures) else 0


if __name__ == "__main__":
    sys.exit(main())
