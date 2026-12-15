<p align="center">
  <img src="assets/icon-1024.png" width="140" alt="Dashcam Viewer icon">
</p>

<h1 align="center">Dashcam Viewer</h1>

<p align="center">
  A fast, native-feeling viewer for dash-cam recordings on macOS.<br>
  Front / rear track switching, synchronized dual view, frame export, hardware decoding.
</p>

<p align="center">
  <a href="https://github.com/Qibowen-png/mb-dashcam-companion/releases/latest"><img src="https://img.shields.io/github/v/release/Qibowen-png/mb-dashcam-companion?style=flat-square" alt="Release"></a>
  <img src="https://img.shields.io/badge/macOS-11.0%2B-black?style=flat-square" alt="macOS 11+">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="MIT License">
</p>

---

## Why this exists

Dash-cam files are awkward to review. Many units record **both cameras into one
MP4 as two separate video tracks** — QuickTime plays only the first one, VLC makes
you dig through a track menu, and nothing lets you watch the front and rear
picture side by side at the same moment.

Dashcam Viewer is a small, focused tool that does exactly that:

- **Front / rear switching** with one click, on the same file
- **Synchronized dual view** — both cameras playing at once, one play button
- **Frame export** — grab the exact frame you need as a PNG
- **Hardware decoding** through VideoToolbox, so 4K clips play smoothly
- **Zero setup** — download the DMG, drag, run

It is a native macOS window built with Qt (PySide6), not a web page in a wrapper.

---

## Features

| | |
|---|---|
| **Recursive folder scan** | Point it at a card dump; every video below that folder is listed. |
| **Single view** | Watch one file with `Front` / `Rear` toggle for the two camera tracks. |
| **Front + Rear view** | Two viewports, front track left and rear track right, playing in lockstep. |
| **Frame export** | Save the current frame as PNG at full resolution. |
| **Precise seeking** | Draggable timeline with time readout; scrubbing stays smooth. |
| **Volume control** | Per-viewport volume and mute. The rear viewport is muted by default so the two audio streams do not echo. |
| **Bilingual UI** | English and Simplified Chinese, chosen automatically from the system language. |
| **Keyboard & menu** | `⌘O` to open a folder, `⌘Q` to quit, standard About panel. |

<p align="center">
  <img src="assets/icon-1024.png" width="96" alt="App icon">
</p>

---

## Install

### Option 1 — DMG (recommended)

1. Download `DashcamViewer-x.y.dmg` from [Releases](https://github.com/Qibowen-png/mb-dashcam-companion/releases).
2. Double-click the DMG to mount it.
3. Double-click **Install.command** — it copies the app into **Applications**,
   clears the quarantine flag and launches it. (Or drag the app there yourself.)

The first launch builds a small private runtime with PySide6 in
`~/Library/Application Support/Dashcam Viewer`. It needs internet once and takes
a minute or two; later launches start instantly.

> The app is not signed with a paid Apple Developer certificate, so Gatekeeper
> blocks the very first open. `Install.command` clears that flag for you; if you
> install by hand, right-click the app → **Open** → **Open**, or run
> `xattr -cr "/Applications/Dashcam Viewer.app"`.
> See [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md#if-macos-says-the-app-is-damaged).

### Option 2 — Run from source

```bash
git clone https://github.com/Qibowen-png/mb-dashcam-companion.git
cd mb-dashcam-companion
python3 -m venv .venv
source .venv/bin/activate
pip install "PySide6>=6.5"
python src/dashcam_viewer.py
```

Requires macOS 11 or newer and Python 3.10+.

---

## Quick start

1. Click **Import folder** and pick the folder that holds your recordings
   (subfolders are scanned too).
2. Double-click a clip in the list — it starts playing in **Single view**.
3. Use the joined **Front / Rear** buttons to switch camera tracks.
4. Switch to the **Front + Rear** tab, double-click the same clip, and the two
   tracks appear side by side. The green button starts and stops both.
5. Pause on an interesting moment and hit **Save frame** to export a PNG.

Full walkthrough: [docs/USAGE.md](docs/USAGE.md).

---

## Compatibility

**Formats:** `.mp4` `.mov` `.m4v` `.avi` `.mkv` `.ts` `.m2ts` `.3gp`
**Codecs:** whatever the system's AVFoundation stack can decode — H.264 and HEVC
playback is hardware-accelerated.

**Front / rear switching works when the two cameras live in one file as two video
tracks.** That is the common layout for dual-channel dash cams, but not universal —
some units write two separate files instead. Details and workarounds:
[docs/COMPATIBILITY.md](docs/COMPATIBILITY.md).

---

## Building

```bash
./packaging/build_app.sh     # -> dist/Dashcam Viewer.app
./packaging/make_dmg.sh 4.0  # -> dist/DashcamViewer-4.0.dmg
```

CI builds both on every push and attaches the DMG to tagged releases
(`.github/workflows/build-macos.yml`). See [docs/BUILDING.md](docs/BUILDING.md).

---

## Documentation

| Document | Contents |
|---|---|
| [docs/INSTALL.md](docs/INSTALL.md) | Installation, first launch, uninstall |
| [docs/USAGE.md](docs/USAGE.md) | Every control, step by step |
| [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md) | Formats, codecs, dual-track explained |
| [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) | Gatekeeper, no audio, black screen, stutter |
| [docs/BUILDING.md](docs/BUILDING.md) | Building from source, packaging, CI |
| [CHANGELOG.md](CHANGELOG.md) | Version history |

中文说明：[README.zh-CN.md](README.zh-CN.md)

---

## Project layout

```
dashcam-viewer/
├── src/dashcam_viewer.py        # the whole application, single file
├── packaging/
│   ├── Info.plist              # bundle metadata
│   ├── AppIcon.icns            # app icon
│   ├── build_app.sh            # PyInstaller build
│   ├── make_dmg.sh             # hdiutil packaging
│   └── make_icns.py            # regenerate the .icns from a PNG
├── docs/                       # documentation
├── assets/                     # icon sources
└── .github/workflows/          # CI: build app + DMG, attach to releases
```

---

## License

[MIT](LICENSE) © 2026 Dashcam Viewer contributors

Qt and PySide6 are © The Qt Company, distributed under the LGPLv3 / GPLv3.
This project ships no Qt binaries of its own.
