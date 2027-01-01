#!/usr/bin/env python3
"""Check internal links, referenced images, and JS/shell syntax for the site."""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "site"
README = ROOT / "README.md"
PAGES_PREFIXES = (
    "https://layatai.github.io/cairn-app/",
    "http://layatai.github.io/cairn-app/",
    "https://layatai.github.io/cairn-app",
    "http://layatai.github.io/cairn-app",
)
SKIP_SCHEMES = {"mailto", "tel", "javascript", "data"}
MD_LINK = re.compile(r"!?\[([^\]]*)\]\(([^)]+)\)")
HTML_ATTR = re.compile(
    r"""(?is)<(?:a|img|link|script|source)\b[^>]*?\b(?:href|src)\s*=\s*['"]([^'"]+)['"]"""
)
MD_BARE_PAGES = re.compile(r"https://layatai\.github\.io/cairn-app/[^\s)>\"]+")
JS_SUFFIXES = {".js", ".mjs"}
SH_SUFFIXES = {".sh"}
PS_SUFFIXES = {".ps1"}


class RefParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.refs: list[tuple[str, str]] = []
        self.ids: set[str] = set()
        self.scripts: list[tuple[dict[str, str], str]] = []
        self._in_script = False
        self._script_attrs: dict[str, str] = {}
        self._script_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: (value or "") for key, value in attrs}
        if "id" in data and data["id"]:
            self.ids.add(data["id"])
        if "name" in data and data["name"] and tag == "a":
            self.ids.add(data["name"])
        for attr in ("href", "src", "poster"):
            if attr in data and data[attr]:
                self.refs.append((attr, data[attr]))
        if "srcset" in data and data["srcset"]:
            for part in data["srcset"].split(","):
                url = part.strip().split(" ")[0]
                if url:
                    self.refs.append(("srcset", url))
        if tag == "meta":
            key = (data.get("property") or data.get("name") or "").lower()
            if key in {"og:image", "twitter:image"} and data.get("content"):
                self.refs.append(("src", data["content"]))
        if tag == "script":
            self._in_script = True
            self._script_attrs = data
            self._script_buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "script" and self._in_script:
            self.scripts.append((self._script_attrs, "".join(self._script_buf)))
            self._in_script = False

    def handle_data(self, data: str) -> None:
        if self._in_script:
            self._script_buf.append(data)


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def map_pages_url(url: str) -> str | None:
    for prefix in PAGES_PREFIXES:
        if url == prefix.rstrip("/"):
            return ""
        if url.startswith(prefix if prefix.endswith("/") else prefix + "/"):
            return url[len(prefix if prefix.endswith("/") else prefix + "/") :]
        if prefix.endswith("/") and url.startswith(prefix):
            return url[len(prefix) :]
    return None


def split_fragment(url: str) -> tuple[str, str]:
    if "#" not in url:
        return url, ""
    path, fragment = url.split("#", 1)
    return path, fragment


def resolve_local(base: Path, raw: str) -> Path | None:
    path = unquote(raw.split("?", 1)[0])
    if path in {"", ".", "./"}:
        candidate = base if base.is_dir() else base.parent
        index = candidate / "index.html"
        return index if index.exists() else candidate
    if path.startswith("/"):
        mapped = path.lstrip("/")
        if mapped.startswith("cairn-app/"):
            mapped = mapped[len("cairn-app/") :]
        return SITE / mapped
    return (base.parent / path).resolve()


def collect_ids(path: Path) -> set[str]:
    if not path.is_file() or path.suffix.lower() not in {".html", ".htm"}:
        return set()
    parser = RefParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser.ids


def check_target(
    errors: list[str],
    source: Path,
    raw: str,
    kind: str,
    html_ids: dict[Path, set[str]],
) -> None:
    url = raw.strip()
    if not url or url.startswith("#"):
        fragment = url[1:] if url.startswith("#") else ""
        if fragment and source.suffix.lower() in {".html", ".htm"}:
            ids = html_ids.setdefault(source, collect_ids(source))
            if fragment not in ids:
                fail(errors, f"{source.relative_to(ROOT)}: missing #{fragment} for {kind} {raw}")
        return

    parsed = urlparse(url)
    if parsed.scheme in SKIP_SCHEMES:
        return
    mapped_pages = False
    if parsed.scheme in {"http", "https"}:
        mapped = map_pages_url(url)
        if mapped is None:
            return
        url = mapped or "./"
        mapped_pages = True

    path_part, fragment = split_fragment(url)
    if mapped_pages:
        target = resolve_local(SITE / "index.html", path_part or "./")
    else:
        target = resolve_local(source, path_part)
    if target is None:
        return
    try:
        target.relative_to(ROOT)
    except ValueError:
        fail(errors, f"{source.relative_to(ROOT)}: {kind} escapes the repo: {raw}")
        return
    if not target.exists():
        fail(errors, f"{source.relative_to(ROOT)}: missing {kind} {raw} -> {target.relative_to(ROOT)}")
        return
    if kind in {"src", "srcset", "poster", "image"} and target.is_dir():
        fail(errors, f"{source.relative_to(ROOT)}: {kind} {raw} is a directory")
        return
    if fragment:
        html_target = target
        if html_target.is_dir():
            html_target = html_target / "index.html"
        ids = html_ids.setdefault(html_target, collect_ids(html_target))
        if fragment not in ids:
            fail(
                errors,
                f"{source.relative_to(ROOT)}: missing #{fragment} in {html_target.relative_to(ROOT)}",
            )


def check_html(errors: list[str], path: Path, html_ids: dict[Path, set[str]]) -> list[tuple[str, str]]:
    parser = RefParser()
    text = path.read_text(encoding="utf-8")
    parser.feed(text)
    html_ids[path] = parser.ids
    for attr, value in parser.refs:
        kind = "image" if attr in {"src", "srcset", "poster"} and path.suffix else attr
        if attr == "href":
            kind = "link"
        elif attr in {"src", "srcset", "poster"}:
            kind = "image" if re.search(r"\.(png|jpe?g|gif|webp|svg|ico)(?:$|\?)", value, re.I) or attr != "src" else attr
        check_target(errors, path, value, kind, html_ids)

    inline: list[tuple[str, str]] = []
    for index, (attrs, body) in enumerate(parser.scripts):
        script_type = (attrs.get("type") or "text/javascript").lower()
        if attrs.get("src"):
            continue
        if script_type in {"application/ld+json", "application/json"}:
            continue
        if not body.strip():
            continue
        suffix = ".mjs" if script_type == "module" else ".js"
        inline.append((f"{path.relative_to(ROOT)} inline script {index}", body, suffix))
    return inline


def check_readme(errors: list[str], html_ids: dict[Path, set[str]]) -> None:
    text = README.read_text(encoding="utf-8")
    for match in MD_LINK.finditer(text):
        raw = match.group(2).strip().strip("<>")
        kind = "image" if match.group(0).startswith("!") else "link"
        check_target(errors, README, raw, kind, html_ids)
    for match in HTML_ATTR.finditer(text):
        raw = match.group(1)
        kind = "image" if "<img" in match.group(0).lower() else "link"
        check_target(errors, README, raw, kind, html_ids)
    for match in MD_BARE_PAGES.finditer(text):
        check_target(errors, README, match.group(0).rstrip(".,;"), "link", html_ids)


def run_checked(errors: list[str], label: str, command: list[str], stdin: str | None = None) -> None:
    result = subprocess.run(command, input=stdin, text=True, capture_output=True)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip() or f"exit {result.returncode}"
        fail(errors, f"{label}: {detail}")


def check_js_file(errors: list[str], path: Path) -> None:
    run_checked(errors, str(path.relative_to(ROOT)), ["node", "--check", str(path)])


def check_inline_js(errors: list[str], label: str, body: str, suffix: str) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False, encoding="utf-8") as handle:
        handle.write(body)
        temp_name = handle.name
    try:
        run_checked(errors, label, ["node", "--check", temp_name])
    finally:
        os.unlink(temp_name)


def check_shell(errors: list[str], path: Path) -> None:
    run_checked(errors, str(path.relative_to(ROOT)), ["bash", "-n", str(path)])


def check_powershell(errors: list[str], path: Path) -> None:
    pwsh = shutil.which("pwsh")
    if not pwsh:
        print(f"skip PowerShell parse for {path.relative_to(ROOT)}: pwsh is not available")
        return
    script = (
        "$errs = $null; "
        "$null = [System.Management.Automation.Language.Parser]::ParseFile("
        f"'{path}', [ref]$null, [ref]$errs); "
        "if ($errs) { $errs | ForEach-Object { $_.ToString() }; exit 1 }"
    )
    run_checked(errors, str(path.relative_to(ROOT)), [pwsh, "-NoProfile", "-Command", script])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    errors: list[str] = []
    html_ids: dict[Path, set[str]] = {}
    inline_scripts: list[tuple[str, str, str]] = []

    html_files = sorted(SITE.rglob("*.html"))
    if not html_files:
        fail(errors, "no HTML files found under site/")
    for path in html_files:
        inline_scripts.extend(check_html(errors, path, html_ids))
    if README.exists():
        check_readme(errors, html_ids)
    else:
        fail(errors, "README.md is missing")

    for path in sorted(SITE.rglob("*")):
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix in JS_SUFFIXES:
            check_js_file(errors, path)
        elif suffix in SH_SUFFIXES:
            check_shell(errors, path)
        elif suffix in PS_SUFFIXES:
            check_powershell(errors, path)

    for label, body, suffix in inline_scripts:
        check_inline_js(errors, label, body, suffix)

    if errors:
        print("Site check failed:")
        for item in errors:
            print(f"  - {item}")
        return 1
    print("Site check passed: internal links, images, JavaScript, and shell syntax.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
