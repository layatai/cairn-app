<h1 align="center">Cairn</h1>

<p align="center"><strong>A fast, cross-platform Git client with integrated terminals and AI coding-agent workflows.</strong></p>

<p align="center">
  <a href="https://layatai.github.io/cairn-app/#downloads"><strong>Download</strong></a>
  · <a href="https://layatai.github.io/cairn-app/">Interactive tour</a>
  · <a href="https://github.com/layatai/cairn-app/releases">All releases</a>
</p>

Cairn combines a native desktop Git client, detachable terminal sessions, and
AI coding-agent workflows. It is built with Tauri 2, Rust/libgit2, React, and
TypeScript.

This repository publishes the desktop installers, standalone TUI packages,
Cairn Server packages, and the [Cairn website](https://layatai.github.io/cairn-app/).
A separate Linux AMD64 Docker image is published for the web UI; see below.

## Screenshots

### Desktop app — macOS

![Cairn desktop app with terminal sessions, repository history, working tree, and diff preview](site/screenshot.png)

### Desktop app — Linux (Omarchy)

![Cairn desktop app on Omarchy Linux showing repository history, commit details, and diff review](site/screenshots/linux-omarchy.jpg)

### Standalone TUI

![Cairn TUI repository workspace with branches, diff, history, changes, terminal sessions, and AI agents](site/screenshots/tui-workspace.png)

| Attached diff review | Attached AI-agent session |
|---|---|
| ![Cairn TUI reviewing an attached agent diff](site/screenshots/tui-diff-review.png) | ![Cairn TUI with an attached Codex session and working-tree changes](site/screenshots/tui-agent-session.png) |

## Downloads

The [latest stable release](https://github.com/layatai/cairn-app/releases/latest)
is [v0.6.90](https://github.com/layatai/cairn-app/releases/tag/v0.6.90). That
release currently ships Apple Silicon macOS desktop builds and the macOS TUI
only. Each platform below uses the newest **stable** release that actually
includes a package for that platform. Preview builds, including
[v0.6.95](https://github.com/layatai/cairn-app/releases/tag/v0.6.95) with
`Cairn_0.6.95_universal.dmg`, stay off this default download path.

The [website](https://layatai.github.io/cairn-app/#downloads) resolves the same
mapping from the GitHub releases API. If the API is unavailable, it uses the
documented fallbacks in this table. When a visitor is offered an older version
than latest, the site says so.

| Product | Platform | Available version | Release asset | Notes |
|---|---|---|---|---|
| Desktop app | macOS Apple Silicon | [v0.6.90](https://github.com/layatai/cairn-app/releases/tag/v0.6.90) | [`Cairn_0.6.90_aarch64.dmg`](https://github.com/layatai/cairn-app/releases/download/v0.6.90/Cairn_0.6.90_aarch64.dmg) | Signed, notarized, and stapled. A later stable release may ship `Cairn_<version>_universal.dmg` instead |
| Desktop app | macOS Intel | [v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85) | [`Cairn_0.6.85_x64.dmg`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/Cairn_0.6.85_x64.dmg) | Signed, notarized, and stapled. Also accepts a universal DMG when that is the newest stable Mac package |
| Desktop app | Linux x64 | [v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85) | [`Cairn_0.6.85_amd64.AppImage`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/Cairn_0.6.85_amd64.AppImage), [`Cairn_0.6.85_amd64.deb`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/Cairn_0.6.85_amd64.deb), or [`Cairn-0.6.85-1.x86_64.rpm`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/Cairn-0.6.85-1.x86_64.rpm) | Older than latest |
| Desktop app | Linux ARM64 | [v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85) | [`Cairn_0.6.85_aarch64.AppImage`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/Cairn_0.6.85_aarch64.AppImage), [`Cairn_0.6.85_arm64.deb`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/Cairn_0.6.85_arm64.deb), or [`Cairn-0.6.85-1.aarch64.rpm`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/Cairn-0.6.85-1.aarch64.rpm) | Older than latest |
| Desktop app | Windows x64 | [v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85) | [`Cairn_0.6.85_x64-setup.exe`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/Cairn_0.6.85_x64-setup.exe) or [`Cairn_0.6.85_x64_en-US.msi`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/Cairn_0.6.85_x64_en-US.msi) | Unsigned. SmartScreen may warn. Older than latest |
| Desktop app | Windows ARM64 | [v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85) | [`Cairn_0.6.85_arm64-setup.exe`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/Cairn_0.6.85_arm64-setup.exe) or [`Cairn_0.6.85_arm64_en-US.msi`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/Cairn_0.6.85_arm64_en-US.msi) | Unsigned. SmartScreen may warn. Older than latest |
| Standalone TUI | macOS | [v0.6.90](https://github.com/layatai/cairn-app/releases/tag/v0.6.90) | [`cairn-tui-darwin-universal.tar.gz`](https://github.com/layatai/cairn-app/releases/download/v0.6.90/cairn-tui-darwin-universal.tar.gz) | Universal binary |
| Standalone TUI | Linux | [v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85) | [`cairn-tui-linux-x64.tar.gz`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/cairn-tui-linux-x64.tar.gz) or [`cairn-tui-linux-arm64.tar.gz`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/cairn-tui-linux-arm64.tar.gz) | Also supported in WSL2. Older than latest |
| Standalone TUI | Windows | [v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85) | [`cairn-tui-windows-x64.zip`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/cairn-tui-windows-x64.zip) or [`cairn-tui-windows-arm64.zip`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/cairn-tui-windows-arm64.zip) | Native terminal host included. Older than latest |
| Cairn Server | macOS | [v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85) | [`cairn-server-darwin-universal.tar.gz`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/cairn-server-darwin-universal.tar.gz) | Self-hosted web UI. Checksums in [`cairn-server-checksums.txt`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/cairn-server-checksums.txt) |
| Cairn Server | Linux x64 | [v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85) | [`cairn-server-linux-x64.tar.gz`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/cairn-server-linux-x64.tar.gz) | Checksums in `cairn-server-checksums.txt` |
| Cairn Server | Linux ARM64 | [v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85) | [`cairn-server-linux-arm64.tar.gz`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/cairn-server-linux-arm64.tar.gz) | Checksums in `cairn-server-checksums.txt` |

## Install the desktop app

### macOS

1. Download the DMG for your Mac from the table above: Apple Silicon currently uses `Cairn_0.6.90_aarch64.dmg`, and Intel currently uses `Cairn_0.6.85_x64.dmg`. A stable release may also ship `Cairn_<version>_universal.dmg`, which runs on both.
2. Open it and drag **Cairn** into **Applications**.
3. Launch Cairn normally. These builds are signed and notarized by Apple.

Intel Mac users are currently offered v0.6.85, which is older than latest
v0.6.90.

### Linux

Download the AppImage, Debian package, or RPM for x64 or ARM64 from
[v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85). That is
the newest stable release with Linux desktop packages. It is older than latest
v0.6.90.

### Windows

Download the x64 or ARM64 setup executable or MSI from
[v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85). That is
the newest stable release with Windows desktop packages. It is older than
latest v0.6.90. The Windows installers are not code-signed. If SmartScreen
appears, choose **More info → Run anyway**.

## Install the standalone TUI

The standalone TUI supports macOS, Linux, Windows, and WSL2 on x64 and ARM64.
The installers select the correct architecture, install a managed Node.js
runtime and Git when needed, verify release checksums, and are safe to rerun.

The published installers still default to the latest GitHub release. That
default currently works on macOS. Linux, WSL2, and Windows need
`CAIRN_VERSION=v0.6.85` until the installer defaults can select a release that
includes those packages.

### macOS

```bash
curl -fsSL --proto '=https' --tlsv1.2 https://layatai.github.io/cairn-app/install.sh | bash
```

### Linux or WSL2

```bash
curl -fsSL --proto '=https' --tlsv1.2 https://layatai.github.io/cairn-app/install.sh | CAIRN_VERSION=v0.6.85 bash
```

### Windows PowerShell

```powershell
$env:CAIRN_VERSION = "v0.6.85"; iwr -useb https://layatai.github.io/cairn-app/install.ps1 | iex
```

Standalone package hashes are published in
[`cairn-tui-checksums.txt`](https://github.com/layatai/cairn-app/releases/download/v0.6.90/cairn-tui-checksums.txt)
on macOS v0.6.90, and in
[`cairn-tui-checksums.txt`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/cairn-tui-checksums.txt)
on Linux and Windows v0.6.85.

Run `cairn` inside any Git repository. `Ctrl+]` detaches from a live session;
running `cairn` again reconnects to it.

## Cairn Server

The release includes self-hosted server tarballs with the web UI:

- macOS: `cairn-server-darwin-universal.tar.gz`
- Linux x64: `cairn-server-linux-x64.tar.gz`
- Linux ARM64: `cairn-server-linux-arm64.tar.gz`

These packages are on
[v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85). Checksums
are in
[`cairn-server-checksums.txt`](https://github.com/layatai/cairn-app/releases/download/v0.6.85/cairn-server-checksums.txt).
The [guide](https://layatai.github.io/cairn-app/guide.html#remote) describes
deploying Cairn Server over SSH to a Docker host.

## Run Cairn with Docker

Docker Hub publishes `layatai/cairn-web` for Linux AMD64. This page pins
`0.6.66`, the newest tag there at the time of the v0.6.85 site update. Docker
Hub has no `0.6.85` image. The image keeps repositories and user configuration
in named volumes and binds to localhost by default. The first start installs
the common agent CLI toolset and can take one or two minutes.

```bash
CAIRN_DOCKER_PASSWORD="$(openssl rand -hex 12)"
docker run -d \
  --name cairn \
  --restart unless-stopped \
  -p 127.0.0.1:8080:8080 \
  -e CAIRN_USER=cairn \
  -e CAIRN_PASS="$CAIRN_DOCKER_PASSWORD" \
  -v cairn-workspace:/workspace \
  -v cairn-home:/home/cairn \
  docker.io/layatai/cairn-web:0.6.66
printf 'Open http://127.0.0.1:8080 and sign in as cairn with password: %s\n' "$CAIRN_DOCKER_PASSWORD"
```

Use a TLS reverse proxy before exposing Cairn beyond localhost.

## Features

- Integrated terminal tabs for shells and AI coding agents such as Claude Code,
  Codex, Gemini, and OpenCode
- Resizable terminal session rail that automatically switches between compact
  and expanded layouts
- Standalone TUI with detachable sessions and native reconnect support
- AI-generated Conventional Commit messages from staged changes
- Commit graph with lane coloring, virtualized history, and message, author, and
  path filters
- Complete working-tree workflow: stage, unstage, discard, commit, and amend
- Branch, remote, tag, and stash management
- Fetch, pull, push, and clone through system Git authentication
- Diff viewer, blame, file history, interactive rebase, cherry-pick, revert,
  reset, merge, split, and reword
- History Rewrite Studio and stack-aware `.gitignore` generation
- Command palette, configurable themes and density, and English/Vietnamese UI

## Integrity

Verify a desktop download before you open it. Windows installers are unsigned,
so a hash check is the practical integrity check on that platform.

1. Download the installer for the release you intend to install.
2. Compute its SHA-256 hash with the command for your platform.
3. Compare that hash with the expected value:
   - If the release includes [`SHA256SUMS.txt`](https://github.com/layatai/cairn-app/releases/download/v0.6.90/SHA256SUMS.txt),
     use the matching line in that file. Current Apple Silicon stable
     [v0.6.90](https://github.com/layatai/cairn-app/releases/tag/v0.6.90)
     publishes this manifest.
   - If the release has no `SHA256SUMS.txt`, use GitHub's per-asset SHA-256
     digest on the release page. Open the release, expand **Assets**, and
     compare the digest shown for that file. Current Windows, Linux, and Intel
     Mac packages on [v0.6.85](https://github.com/layatai/cairn-app/releases/tag/v0.6.85)
     use this path.

### macOS

```bash
shasum -a 256 Cairn_0.6.90_aarch64.dmg
# When the release includes SHA256SUMS.txt, compare the hash with that file's
# matching line, or check only the file you downloaded:
grep ' Cairn_0.6.90_aarch64.dmg$' SHA256SUMS.txt | shasum -a 256 -c
```

### Linux

```bash
sha256sum Cairn_0.6.85_amd64.AppImage
# When the release includes SHA256SUMS.txt:
grep ' Cairn_0.6.85_amd64.AppImage$' SHA256SUMS.txt | sha256sum -c
```

### Windows PowerShell

```powershell
Get-FileHash -Algorithm SHA256 .\Cairn_0.6.85_x64-setup.exe
```

`Get-FileHash` prints the hash. Compare it with `SHA256SUMS.txt` when that
file is present, or with the digest on the GitHub release page.

- Standalone TUI checksums ship in `cairn-tui-checksums.txt` and are verified
  by the installation scripts.
- Cairn Server checksums ship in `cairn-server-checksums.txt`.

---

© Cairn. macOS builds are signed and notarized.
