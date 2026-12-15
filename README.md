<p align="center">
  <img src="assets/banner.png" alt="Dashcam Viewer" width="100%">
</p>

<h1 align="center">Dashcam Viewer</h1>

<p align="center">
  <b>A Better Way to View Your Dashcam Footage.</b><br>
  A macOS viewer for dual-channel dash-cam recordings — the front and rear cameras in one file.
</p>

<p align="center">
  <a href="https://github.com/Qibowen-png/mb-dashcam-companion/releases/latest"><img src="https://img.shields.io/github/v/release/Qibowen-png/mb-dashcam-companion?style=flat-square" alt="Release"></a>
  <img src="https://img.shields.io/badge/macOS-11.0%2B-black?style=flat-square" alt="macOS 11+">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="MIT License">
</p>

> **Independent, unofficial project.** Dashcam Viewer is not affiliated with,
> endorsed by or authorised by Mercedes-Benz. It has only been tested with
> recordings exported from a Mercedes-Benz factory dash cam; other brands and models
> have not been verified. See [Requirements and compatibility](#requirements-and-compatibility)
> and [Disclaimer](#disclaimer).

---

## Project origin

This project exists because of one concrete problem with one concrete device.

1. **The device.** The dash cam fitted to my car is a **Mercedes-Benz factory unit**.
   It has a screen of its own and it ships with a separate camera module. What this
   particular unit does *not* have is wireless transfer: there is no Bluetooth and no
   Wi-Fi export, so recordings have to be taken off the device and opened on a computer.
2. **The files.** Once exported, a clip is a single MP4 carrying **two video tracks** —
   the front camera on track 0, the rear camera on track 1.
3. **The dead end.** Opened in an ordinary player — QuickTime, IINA, VLC — the file
   shows the front camera only. Viewers bundled with other dash cams behaved the same
   way. The rear camera was either ignored outright or buried in a track menu that most
   people never find, and no player would show both cameras at the same moment.
4. **The missing tool.** I went looking for the official Mercedes-Benz desktop viewer
   that was published for these cameras, but at the time no working download could be
   obtained, and the material that was available did not solve watching the front and
   rear footage on a computer.
5. **The decision.** The footage was sitting on my disk, complete, and there was no tool
   that would show it properly. So I decided to write one myself, for macOS.
6. **The build.** Dashcam Viewer was developed with **AI assistance**, over many rounds
   of requirement discussion, code development, adjustment and hands-on testing against
   my own recordings.
7. **The release.** It began as a fix for my own problem. Once it worked, I published it
   under the MIT license in the hope that other owners with the same need can use it, and
   that people who know more than I do can improve it.

The device in question is the one below. Dash cams differ between models and model
years, so nothing here should be read as a statement about every Mercedes-Benz dash cam.

---

## What it solves

| The situation with these recordings | What Dashcam Viewer does about it |
|---|---|
| Ordinary players show only the front camera of a two-track file | Reads every video track in the file and lets you switch between them |
| Switching cameras normally means a track menu or a second application | One joined **Front / Rear** control — same file, same playback position |
| Front and rear cannot be compared at the same instant | **Front + Rear** view plays both, side by side, driven by one play button |
| Getting a still out of the video is awkward | **Save frame** writes the current frame as a PNG |
| Nothing on macOS is designed for these files | A native macOS window built with Qt (PySide6), not a web page in a wrapper |

---

## Features

| | |
|---|---|
| **Recursive folder scan** | Point it at a card dump; every video below that folder is listed. |
| **Single view** | Watch one file with a joined `Front` / `Rear` control for the two camera tracks. |
| **Front + Rear view** | Two viewports, front track left and rear track right, playing in lockstep. |
| **Frame export** | Save the current frame as a PNG at the video's full resolution. |
| **Precise seeking** | Draggable timeline with time readout; scrubbing stays smooth. |
| **Volume control** | Per-viewport volume and mute. The rear viewport is muted by default so the two audio streams do not echo. |
| **Hardware decoding** | `QVideoWidget` playback through AVFoundation — no OpenCV or NumPy in the dependency chain. |
| **Bilingual UI** | English and Simplified Chinese, chosen automatically from the system language. |
| **Keyboard & menu** | `⌘O` to open a folder, `⌘Q` to quit, standard About panel. |

---

## Screenshots

<p align="center">
  <img src="assets/dashcam-hardware.jpg" alt="Mercedes-Benz factory dash cam: display unit and separate camera module" width="720">
</p>

<p align="center">
  <sub>The hardware this project was built for: display unit (right) and separate camera module (left).</sub>
</p>

**Application screenshots are not included yet.** This repository does not contain a
captured window of the app, and mock-ups are not published here — anything shown in this
README should be something that actually ran. If you use Dashcam Viewer, a screenshot of
your own window is a welcome pull request.

---

## Requirements and compatibility

| | |
|---|---|
| **OS** | macOS 11 (Big Sur) or newer |
| **Runtime (source install)** | Python 3.10+ and `PySide6>=6.5` |
| **Formats** | `.mp4` `.mov` `.m4v` `.avi` `.mkv` `.ts` `.m2ts` `.3gp` |
| **Codecs** | Whatever the system's AVFoundation stack decodes — H.264 and HEVC playback is hardware-accelerated |
| **Developed and tested with** | Recordings exported from a Mercedes-Benz factory dash cam — one MP4, front on track 0, rear on track 1 |
| **Not verified** | Other brands, other dash-cam models and other recording layouts. Compatibility with them has not been verified and is not claimed |
| **Separate-file layouts** | Cameras that write `_F` / `_R`, `Front` / `Rear` or `1` / `2` as two files: the dual view will show the same picture twice. Known limitation, not a supported feature |
| **Mercedes-Benz material** | None. No manufacturer software, firmware, logo or asset is included in or derived from this repository |

**Front / rear switching works when the two cameras live in one file as two video
tracks.** That is the common layout for dual-channel dash cams, but not universal — some
units write two separate files instead. Details and workarounds:
[docs/COMPATIBILITY.md](docs/COMPATIBILITY.md).

The only device this project has been verified against is the Mercedes-Benz factory dash
cam described above. Everything else is unverified: reports are welcome, claims are not
made. `docs/COMPATIBILITY.md` shows how to inspect a clip with `ffprobe` before opening an
issue.

---

## Install

### Option 1 — DMG (recommended)

1. Download `DashcamViewer-x.y.dmg` from [Releases](https://github.com/Qibowen-png/mb-dashcam-companion/releases).
2. Double-click the DMG to mount it.
3. Double-click **Install.command** in the window. It copies `Dashcam Viewer.app`
   into `/Applications` (replacing an older copy if one is there), clears the
   quarantine flag with `xattr -cr`, and opens the app.
4. Eject the disk image yourself when the app has opened — the installer does not
   eject it.

Doing it by hand works too: drag `Dashcam Viewer.app` into `/Applications`, then
right-click the app → **Open** → **Open** on first launch, or run
`xattr -cr "/Applications/Dashcam Viewer.app"`.

**First launch.** The app builds a private Python environment with PySide6 in
`~/Library/Application Support/Dashcam Viewer`. This needs internet once and takes
one to two minutes; later launches start instantly. Progress is logged to
`launcher.log` in that folder.

> The app is not signed with a paid Apple Developer certificate, so Gatekeeper blocks
> the very first open. `Install.command` clears that flag for you. If macOS reports the
> app as damaged, see
> [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md#if-macos-says-the-app-is-damaged).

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

## Download

| | |
|---|---|
| **Latest release** | <https://github.com/Qibowen-png/mb-dashcam-companion/releases/latest> |
| **`DashcamViewer-4.0.dmg`** | Installer disk image — drag-free install via `Install.command` |
| **`DashcamViewer-4.0-app.zip`** | The bare `.app` bundle, if you prefer to place it yourself |
| **Source** | `git clone`, or the automatically generated source archives on the release page |

Downloads are hosted on GitHub Releases only. There is no account, no telemetry and no
bundled installer beyond the DMG.

---

## Contributing

The first version of this tool was written for one reason: to watch my own recordings. It
was never meant to be published. Once it worked, it seemed likely that other owners had
run into the same wall, so the project is public under the MIT license — free to use, free
to fork, no registration and no telemetry.

It is a small codebase and it improves through use. Bug reports, questions and pull
requests are welcome, especially from people whose recordings behave differently from
mine:

- recordings from other dash-cam brands or models,
- devices that split front and rear into two separate files,
- unusual codecs, frame rates or timestamp layouts,
- packaging and UI fixes on macOS versions I have not run,
- a real screenshot of the app on your machine.

Opening an issue with the output of `ffprobe` on a sample clip is the fastest way to make
a compatibility problem solvable. Code changes should keep the single-file structure of
`src/dashcam_viewer.py` and avoid new heavyweight dependencies.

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

## Building

```bash
./packaging/build_app.sh     # -> dist/Dashcam Viewer.app
./packaging/make_dmg.sh 4.0  # -> dist/DashcamViewer-4.0.dmg
```

CI builds both on tag pushes and on manual runs, and attaches the DMG to tagged
releases (`.github/workflows/build-macos.yml`). See [docs/BUILDING.md](docs/BUILDING.md).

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
│   ├── mkdmg.py                # UDIF packaging without a Mac
│   └── make_icns.py            # regenerate the .icns from a PNG
├── docs/                       # documentation
├── assets/                     # banner, icon and hardware photo
└── .github/workflows/          # CI: build app + DMG, attach to releases
```

---

## Disclaimer

Dashcam Viewer is **independently developed third-party software**. It has no
official partnership, authorisation, sponsorship or affiliation with
**Mercedes-Benz**, Mercedes-Benz Group AG, or any of their subsidiaries, affiliates,
dealers or suppliers.

The Mercedes-Benz name is used only to describe the background of the project and
the situation it was built for. No Mercedes-Benz software, firmware, logo, asset or
confidential material is included in, derived from, or redistributed by this
repository. The hardware photo in `assets/` shows a device owned by the author and is
used only to illustrate that background. Product names and trademarks belong to their
respective owners.

This project has been developed and tested mainly against video exported from a
Mercedes-Benz factory dash cam. Other brands, other models and other recording layouts
have not been fully verified, and nothing in this repository should be read as a claim
that they are supported.

The software is provided "as is", without warranty of any kind, under the terms of
the MIT license below. You are responsible for how you use it and for any recording
you choose to open with it.

---

## License

[MIT](LICENSE) © 2026 Dashcam Viewer contributors

Qt and PySide6 are © The Qt Company, distributed under the LGPLv3 / GPLv3.
This project ships no Qt binaries of its own.
