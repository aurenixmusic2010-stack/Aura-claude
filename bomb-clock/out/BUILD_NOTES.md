# BUILD NOTES: The Bomb Clock in Your Eyes

Machine: cloud container, 4 CPU cores, 15 GB RAM, no GPU (all 3D, WebGL and rendering run on the CPU: Mesa llvmpipe / SwiftShader).

## Toolkit versions

| Tool | Version used | Role |
|---|---|---|
| lemo-opuscar | library commit 439b98a (2026-11-26), skill installed in `~/.claude/skills/lemo-opuscar`, library in `~/lemo-opuscar` | director's rules, custom style `~/lemo-my-styles/bomb-clock-dossier`, Kokoro scratch voice, sample-library score |
| video-shotcraft | commit 4f1fa2d (2026-12-02), skill in `~/.claude/skills/video-shotcraft`, Remotion 4.0.484 | shot recipe cards, components, final compositor |
| librosa | 1.0.1 | timing brain (`analysis/analyze_audio.py`) |
| faster-whisper | 1.2.1 (from lemo-opuscar's voice tier venv) | word timestamps |
| Manim Community | 0.22.1 (Cairo/Pango from apt) | bomb curve, ring clock, cell to DNA |
| react-three-rapier | see `physics/package.json` | physics scenes |
| MCP for Blender | server 2.4.1 (`uv tool install mcp-for-blender==2.4.1`), add-on from repo commit b66b871 | Blender scene checks: `get_scene_info`, `execute_code`, viewport screenshots |
| Blender | 4.0.2 (Ubuntu apt), run under Xvfb | eye, lens, pine rings, light table |
| pixelfx | 0.3.1, commit 5294518 | pixel accents |
| ffmpeg | 7.0.2 static (johnvansickle build) in `tools/ffmpeg7/` for mastering; system 6.1.1 elsewhere | encode, loudness |
| Node / Python | 22.23.5 / 3.13.18 | |

## Swaps and deviations

- **Voiceover:** the user's recording was not supplied yet. A scratch guide voice was generated offline with Kokoro (lemo-opuscar `core/tts/tts.py`) from the clean read in section 12, phrase by phrase, with the written pauses. It exists only to time the cut; drop `audio/vo_raw.wav` in and run `./build.sh` to re-time everything from the real read.
- **ffmpeg 7:** Ubuntu's 6.1.1 is too old for lemo-opuscar's mux. A static 7.0.2 build lives in `tools/ffmpeg7/` (the system copy was left untouched).
- **Bomb curve data:** the real Hua et al. 2022 Northern Hemisphere Zone 1 dataset was obtained (from the CRAN SoilR package); the fallback table was not needed. Details in `research/FACTS.md`.
- **S08 renewal rate: real rate, not 6x.** The brief asked for the per-block chance to be the real rate (1 % a year at 25, falling linearly to 0.45 % at 75) scaled up 6x for visibility. At 6x the expected share replaced between 25 and 75 is about 89 %, which would show "most of your heart gets replaced" under the locked text "less than half. ever." (F8) and contradict the brief's own end state ("AMBER blocks clearly fewer than half"). The real rate already gives ~30 visible swaps over the scene (seed 8: 32 of 100 replaced by 75), so the 6x scale-up was not applied. `physics/src/s08.tsx` `RATE_SCALE`.
- **Look-dev gate (section 5):** test frames of S01 (outside the eye, inside the lens) and S08 were rendered through the real print pass and checked: paper world, halftone instead of gradients, INK/AMBER/RISO_BLUE plates overprinting with misregistration, stamps and exhibit labels as framing, type inside the safe zones. Fixes made at the gate: gray-component separation in the shader (a plain 3x3 unmix turned greys into three-ink mud), knockout type on dark plates, paper pads behind fine print on halftone, real-rate heart.
- **pixelfx S03 blip:** `explosions/nuke` is a 400x320, 9 s simulated effect tuned for that size; shrunk to 48 x 48 it turns to mush. Following the pixelfx skill ("make a new one"), a toy-sized `explosions/nuke-blip` (48 x 48, 1.3 s: white pop, fireball on a stem into a rolling cap, floor dust, fade) was authored in the pixelfx checkout (copy in `pixelfx/custom/`), passed `tools/check.mjs`, and is shown at 2x nearest-neighbour (96 px) as the brief asks.
- **pixelfx S10 frost:** `status/frozen` recolours a character; it is rendered against a custom disc actor the size of the lens nucleus with empty pixels, so only the frost (ferns, rim, snow) is drawn over the plate's own nucleus (`pixelfx/render_custom.mjs`). Actor-based effects (leaf-storm, heavy-landing, respawn-beam, exclamation) are rendered with `--no-actor`. leaf-storm's separate `leaves` colours were mapped to the inks.
- **Blender frames:** the eye, lens and pine were built and checked through MCP for Blender (`blender/tools/bmcp.py`: `execute_blender_code`, `get_scene_info`, viewport `look`). The final S01 (107 frames) and S14 (188 frames) plates and the face-on stills were rendered with `blender -b` in background mode, the brief's documented fallback (the GUI Blender serving MCP was lost when this session's worker restarted mid-build). Same `.blend`, same camera paths (`blender/camera_paths.json`, S14 is the exact mirror of S01).
- **Freestyle:** on for the S01 and S14 eye frames (1.2 px INK, silhouette and crease, `bclib.freestyle`). Off for the two face-on stills (`render_eye.py stills`), where the lens shells draw their INK ring edges from a facing-ratio rim in the shader and the pine draws its own ring lines.
- **S06 light table:** built in 2D in Remotion rather than a second `lighttable.blend`: a cool backlit table (RISO_BLUE tint), 13 receipts (real BORN / C-14 pairs read off the same Hua et al. 2022 curve as the chart, all marked `example`), the face-on pine still, a loupe that magnifies the S05 receipt (BORN 1998, C-14 LEVEL 1.10) at 2.2x, scan brackets and an AMBER scan line. The pine still comes from the same Blender scene and camera as the lens still, so the S06 end frame and the S10 opening frame share centre and outer radius exactly. The pine is desaturated (`PINE_LOOK`) to push the sanded wood toward PAPER_DEEP and INK as the brief asks, which also keeps AMBER for the lens.
- **S10 match cut:** the pine and lens are two face-on renders from one Blender scene and camera (same origin, outer radius 950 px at 2160). The cut is shotcraft `circle-match-iris`: the lens opens from the shared centre inside a circle that grows to the outer ring in 10 frames (ease-out); the 12 % push and the voice-driven breathing are 2D scales of the face-on still (orthographic, so a 3D push and a 2D scale are the same picture).
- **S11 figure:** Poly Pizza is blocked from this machine and Poly Haven has no plain CC0 mannequin, so a generic, genderless mannequin was modelled from primitives in Blender and voxelised (`blender/voxelize_figure.py`): 3,902 cubes (free 3,744, occipital 50, lens_l 4, lens_r 4, heart_kept 66, heart_new 34). All 3,902 cubes were kept (no reduction to 2,500).
- **S11 freeze:** shotcraft `speed-ramp-freeze` says the freeze has no ease-in (slope 1 to 0 at once) and needs a pause signal. The physics freezes exactly on "didn't" (frame 1431, the same frame as the score's tape-stop); the pause signal is corner brackets, two hand-drawn AMBER rings on the parts that never moved, and a 2-frame press jolt (extra plate misregistration, the riso version of a shutter flash). The same jolt fires on every stamp (`riso-print-hits`).
- **S04:** the `14C` decals on the 300 spheres were skipped: at radius 0.03 a sphere is 7 px on screen and a decal would be a single grey pixel. The third beat ("you.") is re-staged at its own hard cut (the cut falls on the phrase, because no beat is within 80 ms of it) with a wider neck and a round head with a dashed lid, so the pile fills the head instead of clogging the neck.
- **S02:** "clock." is spoken only 13 frames before the S03 cut, so the hand's 20-frame sweep ends exactly on the cut and the tick-per-beat steps after it are dropped.
- **S03 peak label:** typeset as `×1.8` with the multiplication sign. In Instrument Serif the figure 1 after a lowercase x reads as "xl.8"; the font has no alternate 1. Same meaning, same digits.
- **S03 axis label:** keeps the brief's text exactly, including the parentheses `(1950 = 1.0, APPROX.)`. The QA bracket check flags it; it is the brief's own wording, not a placeholder.
- **S09 tag:** a hang-tag with its hole at the top centre, so it hangs level and the T-STAMP text has no rotation once it settles, as specified.
- **Type on dark plates:** headlines in S10 and S14 cross from paper onto the dark lens and iris. They are drawn in two reserved colours that the print shader turns into INK on light ground and a paper knockout on dark ground, per pixel (`tokens.KO`, `darkAt()` in `print/riso.ts`), like a riso plate that chokes the type out of a dark fill.
- **Freesound:** needs an API key, which this session does not have. All foley is synthesised in `audio/mix.py` from lemo-opuscar's `core/audio/sfx.py` building blocks, with the CC0 VCSL woodblock (through lemo's sampler) for the wood hits. The S14 whoosh is video-shotcraft's `whoosh-fast.mp3` (Mixkit SFX Free License, recorded in its `template/public/audio/ATTRIBUTION.md`); no file with an unverified licence was used.
- **S06 light-table hum:** not carried into the S10 silence. The brief's silence is "true silence apart from paper room tone", so the J-cut idea from the treatment was dropped in favour of the brief.
- **Print pass:** CPU only. Pass 1 (three 1080 x 1920 panels) renders at ~0.1 s a frame; the riso print (WebGL2 through SwiftShader, `--gl=swangle`) at ~3.3 s a frame, about 95 minutes for the film.
- **S01 `EXHIBIT A` stamp:** the brief puts it top right. With the headline filling the top block, top right put the stamp over
  y 250 and x 940 (QA safe-zone fail), so it sits on the right just below the headline, above the AMBER nucleus. Same time
  (0:01.6), size, rotation and slam.
- **Chart tick labels** fade out over 14 px as they reach the x 90 / 940 margins, so the S03 creep and the S12 truck never
  carry text through the platform UI areas.
- **Render log, for the record:** the pass renderer named frames by prefixing a zero to Remotion's padding, which pads to the
  digit count of the range's last frame; three partial re-renders with ranges ending below frame 1000 were written under
  4-digit names and the print read stale pass-1 frames for them. Caught by checking file names and timestamps, fixed in
  `tools/render_pass.mjs`, and the affected ranges (S01, S03, S07) were printed again. The master was verified complete:
  1800 files, all `NNNNN.png`, all decodable.
- **Motion Workbench:** see the end of this file.

## Motion Workbench

`remotion/src/workbench.ts` is the video-shotcraft Workbench manifest: the 14 scenes as shot clips (absolute frames from
`analysis/cues.json`), every caption as an editable clip (text and AMBER marker word), and `audio/mix.wav` as the music
track. The Workbench previews live, so it uses the flat edit view (`remotion/src/Flat.tsx`, composition `BombClockFlat`):
the three pass-1 layers stacked without the riso print, which is a 3.3 s-a-frame two-pass render. Change text or timing
there, then rebuild the print with `tools/render_pass.mjs` (or `./build.sh`).

It was opened here with `node workbench/scripts/open.mjs /home/user/bomb-clock/remotion` from the video-shotcraft checkout
and imported the film without errors (`out/qa/workbench.png`). This build ran in a cloud container, so that dev server
(`localhost:5198`) is not reachable from your browser. Run the same command on your machine to use it.

To make the project linkable, every data import in `remotion/src` goes through `remotion/src/data/` (symlinks to
`analysis/cues.json`, the physics probes, the Manim layout, the camera paths and the pixelfx sheet JSON), because the
Workbench resolves the linked source by its own path.

## Revision 2: the kinetic cut (more transitions, more motion graphics, retention)

Asked for after the first delivery. Everything is driven by one table, `analysis/motion.json`, read by both the picture
(`remotion/src/motion.ts`, applied per layer in `Layers.tsx`) and the foley (`audio/mix.py`), so a transition and its
sound can never drift apart. All times still come from `cues.json` (the table names the scene a transition leads into).

**Kinetic transitions (11; the cut into the S10 silence and the S13 to S14 move stay as they were):**

| Into | Kind | What happens |
|---|---|---|
| S02 | plate split (print pass) | the INK, AMBER and BLUE plates fly up to 46 px apart for 3 frames either side of the cut and snap back into register |
| S03 | whip left | shotcraft whip pan: accelerate out with a directional smear (SVG blur up to 58 px), decelerate in from the far side |
| S04 | ink flood | a ramp of INK coverage sweeps the frame at 135°; the riso screen prints it as dots that grow, merge into solid ink, then shrink away to reveal the plants |
| S05 | page slide | the next exhibit arrives as a sheet slid up over the stack, with a printed shadow along its top edge |
| S06 | zoom-through | push into the printed receipt, land on the light table covered in receipts |
| S07 | whip right | |
| S08 | page slide | the heart page over the jar |
| S09 | whip up | |
| S11 | slam + plate split | the myth slams in at 116 % with a frame shake and a press jolt, on the drums coming back |
| S12 | whip left | back to the chart |
| S13 | ink flood (45°) | the chart drowns in ink and the lens core comes up out of it |

**Motion graphics added:**
- **S01:** AMBER target brackets lock onto the pupil during the push (sized from the Blender camera path) and ride it into
  the crash zoom.
- **Lead-word punches** (shotcraft `lead-word-zoom-assemble`, 45 % oversize snapping to size): `nuclear`, `eyes.`,
  `clock.`, `×1.8`, `you.`, `1 in 10`, and `eyes.` again at the loop.
- **S02:** `tiny.` shrinks to a third of its size after it lands.
- **S04:** each word shoves the previous one off to the left.
- **Hand-drawn AMBER marks on twos:** an arrow from `×1.8` to the peak (S03), an underline under `less than half.`
  (S08), an underline under `never swapped.` (S10), and an arrow riding the fall (S12).

**Retention devices:**
- **The case tracker:** a paper tab bottom right, styled like the source chips, reads `CASE 14-C`, then `EXHIBIT A` to
  `EXHIBIT I`, rolling to the next letter at each section with an AMBER tick. It gives the 60 seconds a visible structure
  and a sense of "one more exhibit". It replaces the S01/S14 `CASE 14-C` label, so the loop's first and last frames still
  match. It is hidden during the S10 designed silence.
- **More pattern breaks:** with the transitions and the marks, the picture now changes character every 1 to 1.5 s outside
  the S10 silence.
- **Foley on every transition:** whooshes on whips, a paper slide, an ink swell into a soft thump on the floods, a riso
  press clunk on the plate splits, a tracker flick, marker scribbles, and a falling bloop on `tiny.`.

**Fixes found by re-running QA on the kinetic cut:** the S08 and S10 underlines start at x 104 so their stroke caps stay inside
the x 90 margin; the S04 `you.` sits 16 px right because the italic y's tail overhangs its box (it reached x 76 at the top of
its punch); each S04 word starts leaving 3 frames before the next one lands, so two words never mash together.

**Departures from the original brief this revision makes, at your request:**
- The brief's type-out rule was "hard cut on the beat, or a print-texture wipe", and video-shotcraft's
  print-texture-transitions card asks for at most two medium-type transitions per film. There are now two ink floods, two
  plate splits, four whips, two page slides, a zoom-through and a slam.
- Whole-frame hits (shotcraft R4 guideline: at most 3) are now the four stamp shakes, the S01 punch, the S11 slam and the
  S11 freeze. Each lasts 2 frames.
- `CASE 14-C` now sits in a bordered paper tab (the tracker) rather than as a bare T-LABEL.
