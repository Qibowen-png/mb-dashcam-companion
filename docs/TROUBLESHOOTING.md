# Troubleshooting

## If macOS says the app is damaged

The build is ad-hoc signed, not notarized. macOS quarantines anything downloaded
from the internet and reports the missing notarization as "damaged" — the file
itself is fine.

Fix it once, either way:

**GUI:** right-click the app → **Open** → **Open**.

**Terminal:**

```bash
xattr -dr com.apple.quarantine "/Applications/Dashcam Viewer.app"
open "/Applications/Dashcam Viewer.app"
```

If the app was launched from a DMG without being copied to Applications, copy it
first. Running from a mounted read-only volume can produce odd failures.

## “Dashcam Viewer cannot be opened because the developer cannot be verified”

Same cause. Right-click → **Open**, or allow it under
**System Settings → Privacy & Security → Open Anyway**.

## No audio

1. Check the speaker icon and slider in the viewport — it may be muted or at zero.
2. Check the system output device in **System Settings → Sound**.
3. In **Front + Rear** view, audio comes from the **left (front) viewport only**.
   The rear viewport is muted by design to avoid echo. Use the left viewport's
   slider.

If a specific clip is silent everywhere, it may be a video-only recording — many
dash cams store no audio at all. Verify with:

```bash
ffprobe -v error -select_streams a -show_entries stream=codec_name \
        -of default=noprint_wrappers=1 yourfile.mp4
```

No output means no audio track.

## Black window, or the picture never appears

- Confirm the file plays in QuickTime Player. If QuickTime cannot open it, the
  codec is unsupported here too; see [COMPATIBILITY.md](COMPATIBILITY.md).
- Files with a vendor-specific container or encryption will not decode.
- Try another clip to separate "one bad file" from "nothing works".

## Playback stutters

- Close other GPU-heavy apps. Hardware decoding is shared.
- Prefer the **Single view** tab for 4K material; two 4K streams at once is twice
  the decode load.
- If the source is on a slow SD card or network volume, copy it to the internal
  disk first.

## The Rear button shows the same picture as Front

Expected for files with a single video track. See the dual-channel section of
[COMPATIBILITY.md](COMPATIBILITY.md).

## Save frame reports that no frame was available

The grabber needs a decoded frame at the requested position. Play the clip, pause
where you want, then click **Save frame**. On very short clips, seek a little past
the start.

If the PNG cannot be written, check the target folder is writable — saving to
`/Applications` or a read-only volume fails.

## The file list flickers or shifts during playback

Fixed in 4.0: the sidebar has a fixed width and the viewports no longer negotiate
their size from the video's aspect ratio. If you still see it, please report the
macOS version and display scaling.

## Where are the logs

The packaged app is a normal GUI bundle; run it from a terminal to see stderr:

```bash
"/Applications/Dashcam Viewer.app/Contents/MacOS/Dashcam Viewer"
```

When reporting an issue, include:

- macOS version and Mac model
- the app version (Help → About, or the window title)
- `ffprobe` output for the clip
- the exact message shown
