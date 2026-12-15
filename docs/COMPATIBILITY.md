# Compatibility

## Container formats

Recognized file extensions:

```
.mp4  .mov  .m4v  .avi  .mkv  .ts  .m2ts  .3gp
```

Files with other extensions are ignored during a folder scan, and the file picker
filters them out.

Most dash cams write `.mp4`. Some models use `.ts` or `.m2ts` (transport stream)
and a few older ones use `.avi`.

## Codecs

Decoding is delegated to the macOS media stack (AVFoundation / VideoToolbox), so
the supported codecs are those macOS supports:

| Codec | Status |
|---|---|
| H.264 / AVC | Hardware-accelerated, recommended |
| HEVC / H.265 | Hardware-accelerated on Apple silicon and recent Intel Macs |
| MJPEG (older `.avi`) | Usually works, software decoded |
| MPEG-2, MPEG-4 Part 2 | Usually works |
| Vendor-proprietary / encrypted | Not supported |

A file that will not decode shows a "could not be decoded" banner in the viewport.

## Dual-channel layouts

The **Front / Rear** switch works by changing the *active video track* of the file
being played. That requires the two cameras to be stored in **one file as two
video tracks**.

**Supported — single file, two tracks**

```
2026_1109_101500_001A.MP4      track 0 = front, track 1 = rear
```

One file plays, and **Front / Rear** toggles between the pictures.

**Not supported — two separate files**

```
2026_1109_101500_F.MP4         front only, one track
2026_1109_101500_R.MP4         rear only, one track
```

or a folder split such as `Front/` and `Rear/`. With these, **Rear** shows the same
picture as **Front**, because there is nothing else in the file.

For two-file units today, use the sidebar to open the front clip in one tab and the
rear clip in another. Automatic pairing of `_F`/`_R`, `front`/`rear` and `1`/`2`
name patterns is a natural next step — see the issue tracker.

### How to check what a file contains

```bash
# ffprobe ships with Homebrew's ffmpeg
ffprobe -v error -select_streams v -show_entries stream=index,codec_name,width,height \
        -of default=noprint_wrappers=1 2026_1109_101500_001A.MP4
```

Two entries with the same resolution means two video tracks: the Front / Rear
switch will work. One entry means a single-camera file.

## Resolution and length

Tested up to 4K (3840×2160) H.264 and HEVC. Multi-hour files are fine; the timeline
is duration-based, not frame-buffered.

## Tested hardware

| Device class | Result |
|---|---|
| Dual-channel dash cams with single-file dual-track output | Front / Rear and dual view work |
| Single-channel dash cams | Playback works; Front / Rear is a no-op |
| Two-file dual-channel units | Playback works; dual view shows one camera |

If your unit behaves differently, please open an issue with
`ffprobe` output for one clip.
