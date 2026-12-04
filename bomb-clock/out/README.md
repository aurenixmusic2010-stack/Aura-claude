# The Bomb Clock in Your Eyes: deliverables

Revision 2, the kinetic cut: 11 kinetic transitions, new motion graphics and a case tracker for retention (details in
`BUILD_NOTES.md`, revision 2).

| File | What it is |
|---|---|
| `bomb-clock-final.mp4` | the film, encoded exactly as the brief specifies: 1080 x 1920, 30 fps, 60.0 s, H.264 CRF 16 (preset slow, yuv420p), AAC 320k, faststart. -14.0 LUFS, -1.1 dBTP. About 660 MB |
| `bomb-clock-share.mp4` | the same film encoded for sending and uploading: H.264 tuned for grain, about 10 Mbps (the CRF 16 master file above is about 88 Mbps, because the riso grain is re-seeded every frame) |
| `bomb-clock-novo.mp4` | same picture, music + foley + room tone only (no voice): the bed for recording your read |
| `master/00000.png` ... `master/01799.png` | the master, a PNG sequence of the printed frames |
| `bomb-clock.srt` | captions file from the same word timings as the burned-in captions |
| `cover.png` | cover frame: S10 at the `NOT ONCE.` stamp (frame 1334); nothing that matters in the bottom 440 px |
| `QA.md` | the section 11 checks with measurements and frame numbers; evidence images in `qa/` |
| `BUILD_NOTES.md` | tool versions, every swap and deviation from the brief, and why |
| `../research/FACTS.md` | the locked fact table and where every on-screen number comes from |
| `../CREDITS.md` | tools, fonts, samples, data |

## Your voiceover

The voice in this cut is a **scratch guide** (Kokoro, offline) that exists only to time the picture. To rebuild the film
on your read:

1. Put your recording at `audio/vo_raw.wav` (any sample rate; the clean-up chain runs in the mix).
2. Run `./build.sh`. It re-runs the timing brain on your read (Whisper words, phrase plan, beats, cut snapping), re-scores
   the music to the new phrase plan, re-renders every plate that is keyed to the voice (Manim, physics, Blender S14), the
   two-pass print, the mix, the captions and the MP4. About 2.5 hours on 4 CPU cores.
3. For audio only (for example a level tweak), `./build.sh --mix` re-masters and re-encodes from the existing frames.

## Editing text and timing by eye

`remotion/src/workbench.ts` connects the project to the video-shotcraft Motion Workbench (flat, unprinted view; scenes,
captions and the mix as tracks). From a video-shotcraft checkout: `node workbench/scripts/open.mjs <path>/bomb-clock/remotion`,
then `http://localhost:5198/?import=project`. Remotion Studio also has `BombClockFlat` (flat view), `Layers` (pass 1) and
`BombClock` (the print).
