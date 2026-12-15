# Installation

## Requirements

| | |
|---|---|
| OS | macOS 11 (Big Sur) or newer |
| Arch | Apple silicon or Intel |
| Disk | ~40 MB for the DMG, ~200 MB after the first launch |
| Python | 3.10+ — bundled runtime route needs `python3` once; source route needs it always |

## Install from the DMG

The image contains three items:

| Item | Purpose |
|---|---|
| `Dashcam Viewer.app` | The application |
| `Install.command` | Copies the app to **Applications**, clears the quarantine flag, launches it |
| `Read Me First.txt` | The same instructions in plain text |

1. Download `DashcamViewer-<version>.dmg` from the Releases page.
2. Double-click it. A volume named **Dashcam Viewer** mounts.
3. Double-click **Install.command**.
4. Eject the volume when it finishes.

Prefer the manual route? Drag `Dashcam Viewer.app` into `/Applications` yourself
and read the next section.

### First launch

Two one-time things happen:

1. **Gatekeeper.** The build is not notarized by Apple, so macOS blocks the first
   open. `Install.command` already runs `xattr -cr` for you. If you installed by
   hand, right-click (Control-click) the app → **Open** → **Open**, or run:

   ```bash
   xattr -cr "/Applications/Dashcam Viewer.app"
   ```

2. **Runtime.** The app builds a private Python environment with PySide6 in
   `~/Library/Application Support/Dashcam Viewer`. This needs internet once and
   takes one to two minutes; a notification shows while it runs. Every later
   launch is instant. The log lives in the same folder as `launcher.log`.

If `python3` is missing, macOS offers to install the Command Line Tools; the app
shows a dialog telling you to run `xcode-select --install`.

## Install from source

```bash
git clone https://github.com/Qibowen-png/mb-dashcam-companion.git
cd mb-dashcam-companion

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install "PySide6>=6.5"

python src/dashcam_viewer.py
```

To make a double-clickable app out of the checkout, see
[BUILDING.md](BUILDING.md).

## Build your own DMG

```bash
./packaging/build_app.sh
./packaging/make_dmg.sh 4.0
```

The result is `dist/DashcamViewer-4.0.dmg`, a standard compressed disk image that
mounts anywhere.

## Uninstall

Drag **Dashcam Viewer.app** from Applications to the Trash.

The app writes nothing outside its bundle except the frame PNGs you export
yourself. There are no preferences to clean up.

## Updating

Download the newer DMG and replace the app in Applications. Video files are never
touched, so nothing needs migrating.

## Opening files from Finder

Once installed, you can right-click a video file → **Open With** → **Dashcam Viewer**,
or drag a file onto the app icon. A file passed on the command line opens straight
into Single view.
