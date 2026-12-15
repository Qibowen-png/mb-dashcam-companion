#!/usr/bin/env bash
#
# Build a standalone Dashcam Viewer.app with PyInstaller.
#
# Run this on macOS. Requires Python 3.10+ and network access the first time.
#
#   ./packaging/build_app.sh
#
# Output: dist/Dashcam Viewer.app
#
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"

APP_NAME="Dashcam Viewer"
BUNDLE_ID="com.dashcamviewer.app"
VERSION="4.0"
BUILD_DIR=".build"
VENV="$BUILD_DIR/venv"

echo "==> Preparing build environment"
python3 -m venv "$VENV"
"$VENV/bin/python" -m pip install --upgrade pip -q
"$VENV/bin/python" -m pip install -q "PySide6>=6.5" "pyinstaller>=6.0"

echo "==> Running PyInstaller"
rm -rf build dist
"$VENV/bin/python" -m PyInstaller \
  --noconfirm --clean --windowed \
  --name "$APP_NAME" \
  --icon "packaging/AppIcon.icns" \
  --osx-bundle-identifier "$BUNDLE_ID" \
  --add-data "packaging/AppIcon.icns:." \
  --exclude-module tkinter \
  --exclude-module matplotlib \
  --exclude-module numpy \
  --exclude-module cv2 \
  src/dashcam_viewer.py

APP="dist/$APP_NAME.app"

echo "==> Patching Info.plist"
/usr/libexec/PlistBuddy -c "Set :CFBundleShortVersionString $VERSION" "$APP/Contents/Info.plist" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Set :CFBundleVersion $VERSION" "$APP/Contents/Info.plist" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Add :LSMinimumSystemVersion string 11.0" "$APP/Contents/Info.plist" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Add :NSHighResolutionCapable bool true" "$APP/Contents/Info.plist" 2>/dev/null || true
/usr/libexec/PlistBuddy -c "Add :LSApplicationCategoryType string public.app-category.video" "$APP/Contents/Info.plist" 2>/dev/null || true

echo "==> Ad-hoc code signature"
codesign --force --deep --sign - "$APP"

echo "==> Verifying"
codesign --verify --deep --strict "$APP" && echo "signature OK"

echo
echo "Built: $(pwd)/$APP"
echo "Next:  ./packaging/make_dmg.sh"
