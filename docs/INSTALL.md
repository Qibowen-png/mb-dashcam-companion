# Installation

## Requirements

| | |
|---|---|
| OS | macOS 11 (Big Sur) or newer |
| Arch | Apple silicon or Intel |
| Disk | ~150 MB for the app |
| Python | 3.10+ — only for the source route |

## Install from the DMG

1. Download `DashcamViewer-<version>.dmg` from the Releases page.
2. Double-click it. A volume named **Dashcam Viewer <version>** mounts.
3. Drag **Dashcam Viewer** onto the **Applications** shortcut in the window.
4. Eject the volume (⏏ in the sidebar, or right-click → Eject).
5. Open **Applications** and launch **Dashcam Viewer**.

### First launch

The app is ad-hoc signed but not notarized by Apple, so the first launch needs one
manual confirmation:

- **Right-click** (or Control-click) the app icon → **Open** → **Open** in the dialog.

After that macOS remembers the decision and a normal double-click works forever.

If you would rather clear the quarantine flag from the terminal:

```bash
xattr -dr com.apple.quarantine "/Applications/Dashcam Viewer.app"
```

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
