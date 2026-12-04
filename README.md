# The Bomb Clock in Your Eyes

A 60-second vertical science short (1080 x 1920, 30 fps), made entirely in code: Blender (through MCP for Blender),
react-three-rapier physics, Manim, pixelfx, librosa, a lemo-opuscar custom style and a Remotion compositor with a
WebGL riso-print pass, using video-shotcraft shot cards.

## Download the film

The videos are on the release page, not in the branch (GitHub does not allow files over 100 MB in a repository):
**https://github.com/aurenixmusic2010-stack/aura-claude/releases/tag/bomb-clock-v2**

| File | What it is |
|---|---|
| `bomb-clock-final.mp4` | best quality: H.264 CRF 16 (preset slow), AAC 320k, -14 LUFS, about 660 MB |
| `bomb-clock-hq.mp4` | high quality at about 57 Mbps (about 410 MiB): looks the same, easier to download |
| `bomb-clock-share.mp4` | about 10 Mbps (77 MB): for posting; TikTok, Reels and Shorts re-compress every upload far below this |
| `bomb-clock-novo.mp4` | the same picture without the voice: a bed to record a voiceover against |
| `cover.png`, `bomb-clock.srt` | cover frame and captions |

The voice in this cut is a scratch read (Kokoro) used to time the picture.

## What is in this branch

`bomb-clock/` holds the whole project except the bulky renders, which are rebuilt by its build script:

- `out/README.md`, `out/QA.md`, `out/BUILD_NOTES.md`: deliverables, QA results with frame numbers, every swap and deviation
- `research/FACTS.md`: the locked fact table and the source of every on-screen number; `TREATMENT.md`, `CREDITS.md`
- `analysis/` timing brain (librosa + faster-whisper) and `cues.json`; `analysis/motion.json` transitions and tracker
- `audio/` scratch VO and the mix/master script; `music/` the original score script
- `blender/` the eye/lens/pine scene (`eye.blend`), build and render scripts, face-on stills
- `physics/` react-three-rapier scenes and capture; `manim/` charts and diagrams; `pixelfx/` sprite sheets
- `remotion/` the compositor (pass 1 layers, pass 2 riso print shader, flat edit view, Workbench manifest)
- `style/bomb-clock-dossier/` the custom lemo-opuscar style
- `tools/` render, QA and caption scripts; `build.sh` rebuilds everything from `audio/vo_raw.wav`

To rebuild: the scripts expect the project at `/home/user/bomb-clock` and the toolchain listed in `out/BUILD_NOTES.md`
(Blender 4, Manim 0.22, Node 22 with `npm install` in `remotion/` and `physics/`, Python with librosa and faster-whisper,
lemo-opuscar for the score, a static ffmpeg 7 in `tools/ffmpeg7/`).
