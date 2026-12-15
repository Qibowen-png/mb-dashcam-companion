# Changelog

All notable changes to Dashcam Viewer are documented here.
This project follows [Semantic Versioning](https://semver.org/).

## [4.0] — 2026-12-15

First public release.

### Added
- Single view with a joined **Front / Rear** segmented control for switching
  between the two camera tracks of a dual-channel file
- **Front + Rear** view: front track on the left, rear track on the right,
  synchronized play / pause
- Recursive folder import with recursive scan of all subfolders
- Frame export to full-resolution PNG
- Per-viewport volume and mute, with the rear viewport muted by default
- English and Simplified Chinese interface, following the system language
- `DASHCAM_LANG` environment variable to override the interface language
- Open a clip directly from the command line or by dropping it on the app icon
- Native `.app` bundle, ad-hoc signed, shipped as a compressed DMG
- CI that builds the app and DMG on macOS and attaches the DMG to tagged releases

### Fixed
- **No audio.** Qt 6 requires an explicit `QAudioOutput`; volume alone produces
  silence. Each viewport now owns one.
- **The file list shifted during playback.** The sidebar has a fixed width and the
  video widgets no longer take their size hint from the video's aspect ratio.
- **Frame export always failed.** The old path tried to convert every frame with
  OpenCV while a hardware-accelerated widget did the drawing, so no frame was ever
  captured. Export now spins up a dedicated grabber, seeks to the current position
  and saves one image.
- **The timeline was invisible.** The seek bar had no minimum width and was
  squeezed out by the neighbouring controls.

### Removed
- OpenCV and NumPy dependencies — decoding is handled entirely by Qt Multimedia,
  which also cuts startup time and bundle size

### Known limitations
- Front / Rear switching requires both cameras to be stored as two video tracks in
  one file. Two-file dual-channel units are not paired automatically.
- No notarization yet, so the first launch needs right-click → Open.
