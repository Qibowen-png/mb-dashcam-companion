<p align="center">
  <img src="assets/icon-1024.png" width="140" alt="Dashcam Viewer icon">
</p>

<h1 align="center">Dashcam Viewer</h1>

<p align="center">
  A macOS viewer for dual-channel dash-cam recordings.<br>
  Front / rear track switching, synchronized dual view, frame export, hardware decoding.
</p>

<p align="center">
  <a href="https://github.com/Qibowen-png/mb-dashcam-companion/releases/latest"><img src="https://img.shields.io/github/v/release/Qibowen-png/mb-dashcam-companion?style=flat-square" alt="Release"></a>
  <img src="https://img.shields.io/badge/macOS-11.0%2B-black?style=flat-square" alt="macOS 11+">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="MIT License">
</p>

> **Independent, unofficial project.** Dashcam Viewer is not affiliated with,
> endorsed by or authorised by Mercedes-Benz. It was built for recordings exported
> from a Mercedes-Benz factory dash cam and has only been verified against that
> device; other brands and models have not been tested. Details in
> [Scope](#scope-what-is-and-is-not-covered) and [Disclaimer](#disclaimer).

---

## Why this exists

**The device.** My car came with a **Mercedes-Benz factory dash cam**. It has no
screen of its own. It cannot export clips over Wi-Fi. The companion app it shipped
with did not give me what I needed either. What it does produce is a file on a memory
card: a single MP4 carrying **two video tracks** — front camera on track 0, rear
camera on track 1.

**The dead end.** Copy that file to a Mac and open it in an ordinary player, and you
get the front camera only. QuickTime, IINA and VLC all show track 0; the rear camera
is either ignored or hidden behind a track menu that most people never find. Players
bundled with other dash cams made the same assumption. I then tried to get the
manufacturer's own desktop viewer — at the time it could not be downloaded from the
official site. So the footage was sitting on my disk, complete, and there was no
working way to watch the rear camera, let alone watch both cameras at once.

**What I did.** I wrote the viewer I needed, for macOS. The project was built with
**AI assistance**: several rounds of requirement discussion, code revisions, bug
fixing, and repeated hands-on testing against my own recordings. Each fix came out of
something that actually failed on real footage — playback that stuttered, a rear track
that refused to switch, a save-frame button that produced nothing, a video with no
sound. That iteration is what turned a throwaway script into the application in this
repository.

**Why it is public.** Initially this existed only to solve my own problem. It seemed
likely that other Mercedes-Benz owners had hit exactly the same wall: recording
exported, rear camera unreadable, official software out of reach. Rather than leave
the fix on my own disk, the project is published here under the MIT license so anyone
in that situation can use it — and so people who know more than I do can improve it.

---

## Scope: what is and is not covered

| | |
|---|---|
| **Affiliation** | Independent. No cooperation, authorisation, sponsorship or affiliation with Mercedes-Benz or its affiliates. |
| **Developed and tested with** | Recordings exported from a Mercedes-Benz factory dash cam — one MP4, front on track 0, rear on track 1. |
| **Not verified** | Other brands, other dash-cam models, other recording layouts. Compatibility is not claimed for them. |
| **Separate-file layouts** | Cameras that write `_F` / `_R`, `Front` / `Rear` or `1` / `2` as two files: the dual view will show the same picture twice. Known limitation, not a supported feature. |
| **Mercedes-Benz material** | None. No manufacturer software, firmware, logo or asset is included in or derived from this repository. |

The Mercedes-Benz name appears here only to describe the background of the project
and the situation it was built for. See [Disclaimer](#disclaimer).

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

## Compatibility

**Formats:** `.mp4` `.mov` `.m4v` `.avi` `.mkv` `.ts` `.m2ts` `.3gp`
**Codecs:** whatever the system's AVFoundation stack can decode — H.264 and HEVC
playback is hardware-accelerated.

**Front / rear switching works when the two cameras live in one file as two video
tracks.** That is the common layout for dual-channel dash cams, but not universal —
some units write two separate files instead. Details and workarounds:
[docs/COMPATIBILITY.md](docs/COMPATIBILITY.md).

The only device this project has been verified against is the Mercedes-Benz factory
dash cam described above. Everything else is unverified: reports are welcome, claims
are not made. `docs/COMPATIBILITY.md` shows how to inspect a clip with `ffprobe`
before opening an issue.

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

## Building

```bash
./packaging/build_app.sh     # -> dist/Dashcam Viewer.app
./packaging/make_dmg.sh 4.0  # -> dist/DashcamViewer-4.0.dmg
```

CI builds both on tag pushes and on manual runs, and attaches the DMG to tagged
releases (`.github/workflows/build-macos.yml`). See [docs/BUILDING.md](docs/BUILDING.md).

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
│   ├── mkdmg.py                # UDIF packaging without a Mac
│   └── make_icns.py            # regenerate the .icns from a PNG
├── docs/                       # documentation
├── assets/                     # icon sources
└── .github/workflows/          # CI: build app + DMG, attach to releases
```

---

## Open source

The first version of this tool was written for one reason: to watch my own
recordings. It was never meant to be published.

Once it worked, it seemed likely that other Mercedes-Benz owners had run into the
same wall. Publishing the code costs nothing and might save someone else the
detour, so the project is public under the MIT license — free to use, free to fork,
no registration and no telemetry.

It is a small codebase and it improves through use. Bug reports, questions and pull
requests are welcome, especially from people whose recordings behave differently
from mine:

- recordings from other dash-cam brands or models,
- devices that split front and rear into two separate files,
- unusual codecs, frame rates or timestamp layouts,
- packaging and UI fixes on macOS versions I have not run.

Opening an issue with the output of `ffprobe` on a sample clip is the fastest way to
make a compatibility problem solvable.

---

## Disclaimer

Dashcam Viewer is **independently developed third-party software**. It has no
official partnership, authorisation, sponsorship or affiliation with
**Mercedes-Benz**, Mercedes-Benz Group AG, or any of their subsidiaries, affiliates,
dealers or suppliers.

The Mercedes-Benz name is used only to describe the background of the project and
the situation it was built for. No Mercedes-Benz software, firmware, logo, asset or
confidential material is included in, derived from, or redistributed by this
repository. Product names and trademarks belong to their respective owners.

The software is provided "as is", without warranty of any kind, under the terms of
the MIT license below. You are responsible for how you use it and for any recording
you choose to open with it.

---

## License

[MIT](LICENSE) © 2026 Dashcam Viewer contributors

Qt and PySide6 are © The Qt Company, distributed under the LGPLv3 / GPLv3.
This project ships no Qt binaries of its own.
