# Using Dashcam Viewer

The window has two parts: a fixed sidebar listing your clips on the left, and a
tabbed player on the right.

---

## Loading clips

**Import folder** — pick the folder that holds your recordings. Every video file
in that folder *and all subfolders* is added, sorted by path. This is the fast way
to work through a card dump.

**＋** — add individual files without scanning a folder.

**－** — remove the selected rows from the list. Files on disk are untouched.

Double-click any row to play it in whichever tab is active.

---

## Single view

One viewport, one clip, both camera tracks available.

| Control | Effect |
|---|---|
| Play / pause button | Toggles playback. |
| Timeline | Drag to seek. The readout shows `position / duration`. |
| **Front** / **Rear** | Joined segmented control. Switches the active video track of the current file. |
| **Save frame** | Exports the current frame as a full-resolution PNG. |
| Speaker icon, slider | Volume and mute. |

If a file has only one video track, **Rear** simply shows the same picture — see
[COMPATIBILITY.md](COMPATIBILITY.md).

### Saving a frame

1. Play the clip and pause on the frame you want.
2. Click **Save frame**.
3. Choose where to save. The default is your Desktop, named
   `frame_YYYYMMDD_HHMMSS.png`.

The export pulls a clean full-resolution frame from the decoder, so the PNG is not
a screenshot of the window — no UI, no scaling, no letterboxing.

---

## Front + Rear view

Two viewports side by side: the **front camera track on the left**, the **rear
camera track on the right**, both loaded from the same file.

1. Switch to the **Front + Rear** tab.
2. Double-click a clip in the sidebar.

Both viewports load the file; the left one selects track 0, the right one track 1.

- **Sync play / pause** (green button at the bottom) starts and stops both
  viewports together.
- Each viewport keeps its own timeline, so you can nudge one side independently
  when the two tracks are slightly out of step.
- **Audio plays only from the left viewport.** Dual-channel recordings usually
  carry the same audio on both tracks, so playing both would produce an echo. The
  rear viewport's volume controls are hidden for that reason.
- **Save frame** works independently in each viewport.

---

## Menus and shortcuts

| Action | Shortcut |
|---|---|
| File → Open recording folder | `⌘O` |
| File → Quit | `⌘Q` |
| Help → About | — |

---

## Language

The interface follows the system language: Chinese systems get Chinese, everything
else gets English.

To force a language regardless of system settings:

```bash
DASHCAM_LANG=en "/Applications/Dashcam Viewer.app/Contents/MacOS/DashcamViewer"
DASHCAM_LANG=zh "/Applications/Dashcam Viewer.app/Contents/MacOS/DashcamViewer"
```

---

## Where files go

The app stores no settings and no cache. The only files it writes are the PNGs you
export, where you choose to put them.
