# Building

Everything below runs on macOS. Linux and Windows are not supported targets — the
bundle, the icon pipeline and `hdiutil` are all macOS-specific.

## From source, for development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "PySide6>=6.5"
python src/dashcam_viewer.py
```

The app is a single module, `src/dashcam_viewer.py`. No build step is needed to run
it.

## Build the .app

```bash
./packaging/build_app.sh
```

What it does:

1. creates `.build/venv` and installs PySide6 + PyInstaller
2. runs PyInstaller with `--windowed`, the icon, and the bundle identifier
3. patches `Info.plist` (version, minimum system version, HiDPI, category)
4. applies an ad-hoc code signature and verifies it

Output: `dist/Dashcam Viewer.app`.

### Bundle identifiers and versioning

| Key | Where |
|---|---|
| Bundle id `com.dashcamviewer.app` | `packaging/build_app.sh` |
| Version string | `APP_VER` in `src/dashcam_viewer.py`, and `packaging/Info.plist` |
| Icon | `packaging/AppIcon.icns` |

## Build the DMG

```bash
./packaging/make_dmg.sh 4.0
```

This stages the app plus an `Applications` symlink, creates an HFS+ compressed
image with `hdiutil`, verifies it, and ad-hoc signs the image.

Output: `dist/DashcamViewer-4.0.dmg`.

### Why not zip

A DMG is what macOS users expect: it mounts like a disk, shows the drag target, and
does not leave a stray folder behind. More practically, a hand-rolled FAT image made
on a non-Apple machine is *not* mountable — macOS only accepts the UDIF container.
The normal route is `hdiutil` on macOS; the fallback below builds the same container
by hand.

### Building the DMG without a Mac

`packaging/mkdmg.py` writes a valid read-only UDIF image on any Linux box, given an
HFS+ volume that is already populated:

```bash
# 1. an HFS+ volume, formatted and populated (hfsprogs + libdmg-hfsplus)
dd if=/dev/zero of=volume.hfs bs=1M count=32
newfs_hfs -v "Dashcam Viewer" volume.hfs
hfsplus volume.hfs addall /path/to/staged/payload /
hfsplus volume.hfs chmod 755 "/Dashcam Viewer.app/Contents/MacOS/DashcamViewer"

# 2. wrap it in UDIF
python3 packaging/mkdmg.py volume.hfs DashcamViewer-4.0.dmg
```

The script builds the protective MBR and GPT with one `Apple_HFS` partition, writes
the `blkx` resource-fork table (raw, uncompressed chunks) and closes the file with
the 512-byte `koly` trailer, including the data-fork and master CRC-32 checksums.
The result is a `UDRO` image: it mounts on macOS, but it is not compressed and not
signed, so prefer `make_dmg.sh` whenever a Mac is available.

## Regenerate the icon

`packaging/AppIcon.icns` was produced from a 1024×1024 PNG:

```bash
python3 packaging/make_icns.py assets/icon-1024.png packaging/AppIcon.icns
```

The script rounds the artwork into a macOS-style squircle, builds the standard
`icns` chunk set (16 → 1024 px) and writes the container. It needs Pillow:

```bash
pip install pillow
```

Only rebuild the icon when the artwork changes; the generated `.icns` is committed.

## Continuous integration

`.github/workflows/build-macos.yml` runs on `macos-13` / `macos-latest`:

- tag push (`v*`) or manual dispatch: build the app and the DMG, upload as a
  workflow artifact
- tag push (`v*`): additionally attach the DMG to a GitHub Release

GitHub only provisions hosted macOS runners for accounts that are eligible for
macOS minutes. If a run stays queued, the account is not eligible — build with
`make_dmg.sh` on a real Mac, or use the Linux fallback above.

Cutting a release:

```bash
git tag v4.0
git push origin v4.0
```

The workflow takes the version from the tag name.

## Signing and notarization

Currently ad-hoc signed (`codesign --sign -`). That is enough for the app to run
after a one-time Gatekeeper confirmation, but it is not notarized, so first launch
still requires right-click → Open.

To ship without any prompt you need a paid Apple Developer account:

```bash
codesign --force --deep --options runtime \
  --sign "Developer ID Application: Your Name (TEAMID)" "dist/Dashcam Viewer.app"

xcrun notarytool submit dist/DashcamViewer-4.0.dmg \
  --keychain-profile "AC_PASSWORD" --wait

xcrun stapler staple dist/DashcamViewer-4.0.dmg
```

Add the certificate as a CI secret to automate this.

## Testing checklist

Before tagging a release, confirm on a real Mac:

- a dual-track clip switches between Front and Rear
- Front + Rear view loads both tracks and plays them together
- the timeline seeks without the picture freezing
- audio plays in single view and comes from the left viewport only in dual view
- Save frame writes a full-resolution PNG
- the folder scan picks up nested directories
- the app opens by double-click after the first Gatekeeper confirmation
