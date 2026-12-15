#!/usr/bin/env bash
#
# Package "dist/Dashcam Viewer.app" into a signed, compressed DMG.
#
# Must run on macOS (uses hdiutil). Run build_app.sh first.
#
#   ./packaging/make_dmg.sh [version]
#
# Output: dist/DashcamViewer-<version>.dmg
#
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"

APP_NAME="Dashcam Viewer"
VERSION="${1:-4.0}"
APP="dist/$APP_NAME.app"
STAGE="$REPO_ROOT/.build/dmg-stage"
DMG="dist/DashcamViewer-$VERSION.dmg"
VOLNAME="$APP_NAME $VERSION"

if [ ! -d "$APP" ]; then
  echo "error: $APP not found — run ./packaging/build_app.sh first" >&2
  exit 1
fi

echo "==> Staging"
rm -rf "$STAGE" "$DMG"
mkdir -p "$STAGE"
cp -R "$APP" "$STAGE/"
ln -s /Applications "$STAGE/Applications"

# Optional extras shipped next to the app
[ -f README.md ] && cp README.md "$STAGE/Read me first.txt" 2>/dev/null || true

echo "==> Creating disk image"
hdiutil create \
  -volname "$VOLNAME" \
  -srcfolder "$STAGE" \
  -fs HFS+ \
  -format UDZO \
  -imagekey zlib-level=9 \
  -ov \
  "$DMG"

echo "==> Verifying"
hdiutil verify "$DMG"

echo "==> Signing image (ad-hoc)"
codesign --force --sign - "$DMG" 2>/dev/null || true

SIZE=$(du -h "$DMG" | cut -f1)
echo
echo "Created: $(pwd)/$DMG  ($SIZE)"
echo "Install: open the DMG, drag the app to Applications."
