# Credits: The Bomb Clock in Your Eyes

## Code and tools
- lemo-opuscar (direction rules, style system, sample-library scoring, Kokoro scratch voice tier): https://github.com/lemomo-ai/lemo-opuscar
- video-shotcraft (shot recipe cards, Remotion components and helpers, frame QA): https://github.com/Vincentwei1021/video-shotcraft (Apache-2.0)
- Remotion 4.0.484 (compositing and the print pass): https://remotion.dev (Remotion licence)
- react-three-rapier and three.js (physics scenes): https://github.com/pmndrs/react-three-rapier (MIT)
- MCP for Blender (Blender scene building and checks): https://github.com/ahujasid/mcp-for-blender (MIT); Blender 4.0.2 (GPL)
- Manim Community 0.22 (charts and diagrams): https://github.com/ManimCommunity/manim (MIT)
- pixelfx (pixel accents; `explosions/nuke-blip` and the frozen-disc actor authored for this film): https://github.com/patch-gg/pixelfx
- librosa (timing brain): https://github.com/librosa/librosa (ISC); faster-whisper (word timestamps, MIT); pyloudnorm (loudness, MIT)
- ffmpeg 7.0.2 static build (encode and loudness checks), LGPL/GPL

## Fonts (SIL Open Font License 1.1, files and licences in `remotion/public/fonts/`)
- Instrument Serif, IBM Plex Mono, IBM Plex Sans Condensed, Departure Mono

## Sound
- Score: original, composed in code for this film (`music/score.py`).
- Samples, CC0, Versilian Studios: VS Chamber Orchestra: Community Edition (upright piano, bass drum) and the Versilian Community Sample Library (woodblock, snare). Recorded in `music/score_info.json` under `credits`.
- Foley: synthesised in `audio/mix.py`, except the S14 whoosh: video-shotcraft `template/public/audio/whoosh-fast.mp3`, Mixkit SFX Free License ("Fast whoosh transition", https://mixkit.co/license/#sfxFree).
- Scratch voice (guide only, to be replaced by the real read): Kokoro-82M, voice `af_heart`, Apache-2.0.

## Data
- Hua, Turnbull et al., "Atmospheric radiocarbon for the period 1950-2019", Radiocarbon 64(4), 2022, Northern Hemisphere Zone 1 (via CRAN SoilR 1.2.107, `data(Hua2021)`).
- Every on-screen claim and its source: `research/FACTS.md`.
