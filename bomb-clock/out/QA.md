# QA: The Bomb Clock in Your Eyes

Revision 2, the kinetic cut (more transitions, motion graphics and retention devices; see BUILD_NOTES, revision 2).
Checked on the printed master (`out/master/`, 1800 PNG frames) and the delivered file `out/bomb-clock-final.mp4`.
Measurements come from `tools/qa.py` (raw results in `out/qa/qa.json`); evidence images are in `out/qa/`.
Every failure found was fixed and the checks were run again; this file shows the final run.

| # | Check | Result |
|---|---|---|
| 1 | Facts match the locked table, by frame | **Pass**: every on-screen number and VO claim maps to F1 to F12 (table below) |
| 2 | Text scan (OCR every 10 frames) | **Pass** after review: no em dash, "not just", TODO, lorem or misspelling; the flags are drawn rules and the brief's own parentheses (below) |
| 3 | Contact sheet and rhythm | **Pass**: `qa/contact.png`; no stretch of more than 2 s without a change (none found) |
| 4 | Safe zones | **Pass** after fixes: `qa/safezones.png` (20 frames, overlay `qa/safe-zone.png`); remaining OCR hits outside the zone are reviewed below |
| 5 | Loudness | **Pass**: -14.0 LUFS integrated, -1.1 dBTP true peak (ffmpeg ebur128 on the MP4) |
| 6 | Loop | **Pass**: SSIM last vs first frame 0.9465 at quarter scale; audio seam step 0.0036 |
| 7 | Sync | **Pass**: every scene change is computed from its cue frame (on the beat, or on the phrase where no beat is within 80 ms); hard cuts found exactly on cue in the master; each kinetic transition lands the next scene on its cue; stamps and number landings on their cues (tables below) |
| 8 | AI-look pass | Notes below; nothing reads as a default template or stock asset |
| 9 | Gore and tone | **Pass**: the eye stays a clean museum model; the bomb imagery is a 48 px toy blip |
| 10 | video-shotcraft frame QA | Run below (items that apply to a science short; product-promo items marked n/a) |

## 1. Facts by frame

| # | Claim | VO frames | On-screen frames |
|---|---|---|---|
| F1 | Bomb tests 1955 to 1963 nearly doubled atmospheric C-14 | VO "nearly doubled" 289-327 | curve 202-376; year counter 1955 from 226, 1963 when the pen reaches 1963; `×1.8` 314-376 |
| F2 | 1963 test ban, curve falls after | (VO says 1963) 267 | stamp `1963: TEST BAN` 335-376; fall drawn in RISO_BLUE 1465-1548 |
| F3 | air to plants to animals to people | VO 381-470 | `plants.` 381, `cows.` 414, `you.` 450-473 |
| F4 | DNA keeps the birth-year carbon | VO "locks that year's carbon into its DNA" 541-595 | padlocks from 541; receipt `STATUS ....... LOCKED` from 603+; light-table receipts 628-734 |
| F5 | 2005 method calibrated on Swedish pine rings | VO "a team in Sweden" 673 | `2005` lands 649; tag `CALIBRATION: SWEDISH PINE RINGS` 712-734; chip Spalding, Frisén et al. 2005 |
| F6 | about 1 in 10 fat cells replaced a year | VO 762-818 | `1 in 10` 762-822, `/ YEAR` 797-822; 10 of 100 spheres pop and 10 drop in |
| F7 | weight loss shrinks fat cells, number stays | VO 823-888 | `they shrink.` 846, `they stay.` 868; `COUNT: 100` 735-892, circled 868 |
| F8 | heart ~1%/yr at 25 to 0.45% at 75, < half ever replaced | VO 920-1036 | `~1% a year at 25` from 920, `0.45% at 75` from 1027; gauge 1.00 to 0.45 %; age 25 to 75; `less than half.` 985, `ever.` 1012; 32 of 100 blocks replaced |
| F9 | occipital neurons as old as you | VO 1044-1122 | AMBER back of the brain from 1066; tag `AGE: SAME AS YOU` 1095-1127 |
| F10 | lens nucleus built at birth, never replaced | VO 1179-1348 | `built the year / you were born.` 1230-1290; `never swapped.` 1291-1352; stamp `NOT ONCE.` 1328-1352 |
| F11 | back below pre-bomb level about 2021; signal fading | VO 1510-1607 | curve dips under the dashed 1.0 line and label `2021: BACK BELOW PRE-BOMB LEVEL` 1537-1548; S13 receipt `BORN 2025`, `C-14 LEVEL 0.98`, `UNREADABLE` 1553-1611 |
| F12 | the dose is tiny | VO 131-160 | `the amount is tiny.` 131-170 |
| Footnote | hook true for people born after ~1955 |  | `*if you were born after 1955` frames 0-106 and 1752-1799 |

Extra numbers on screen, all from the same Hua et al. 2022 curve and marked `example`: the light-table receipts (S06) and
the S05 receipt (`BORN 1998`, `C-14 LEVEL 1.10`). Full list in `research/FACTS.md`.

## 2. Text scan

OCR (tesseract 5.3.4) on every 10th frame, read from the pass-1 type layers flattened to black on white at the print's
coordinates (tesseract cannot read type through a riso halftone; positions are the ones the viewer sees), plus an inverted
read of the tone layer where the plate is dark (knockout type).

- Em dash: OCR flagged frames [100, 610, 1070, 1080, 1550, 1590, 1600, 1610]. Each is a drawn rule read as a dash: the receipts' `------` lines (S05, S13),
  the brain's pen-plotter line, a stamp border, the straight edge of the ink flood (1550). No em dash exists in any on-screen string, caption or script line (source scan
  of `remotion/src`, `analysis/script.json` and the captions: zero hits).
- "not just", TODO, lorem: none ([], []).
- Brackets: frames [210, 220, 230, 240, 250, 260]... come from the S03/S12 axis label `CARBON-14 IN THE AIR (1950 = 1.0, APPROX.)`,
  which is the brief's own wording (kept exactly, see BUILD_NOTES); the others are line art read as brackets (the S08 age
  odometer mid-roll, the S09 brain). No placeholder brackets anywhere.
- Spelling: every on-screen string was read through by hand from the source (headlines, labels, stamps, chips, receipts,
  tag, footnote, 38 captions). No misspellings. The italic `eyes.`, `born.`, `stay.`, `ever.`, `clock.`, `you.` are AMBER as specified.
- Fonts: Instrument Serif, IBM Plex Mono, IBM Plex Sans Condensed, Departure Mono (all OFL). No Montserrat or Poppins.
  No emoji. Captions are torn PAPER_DEEP tape with one AMBER marker swipe, not yellow word-pop.

## 3. Contact sheet and rhythm

`qa/contact.png`: one frame every 15 frames (120 frames). Picture change measured on blurred thumbnails (so paper grain does
not count as change): the longest unchanged stretch is under 2 s everywhere. The S10 designed silence (frames
1128 to 1171) keeps its 2 % creep, so it moves but says nothing, as planned.

## 4. Safe zones

Text is kept inside x 90 to 940, y 250 to 1480. Two problems were found by this check and fixed:
- S01: the `EXHIBIT A` stamp at the top right crossed y 250 and x 940. It now sits below the headline on the right, above the
  nucleus (frames 48 to 106).
- S03/S12: the chart's tick labels drifted through the side margins during the S03 creep and the S12 truck. They now fade out
  as they reach x 90 / 940.

OCR boxes still outside the zone in the final run (5): frame 300 'Tr', frame 810 '10', frame 1560 'SF', frame 1580 'SF', frame 1590 'SF'.
These are tesseract box artifacts, not text in the margins: '10' (S07) is the T-MEGA `1 in 10`, whose ink starts at
y 269 (checked in the pass-1 layer; tesseract pads tall glyph boxes); 'Tr' is the chart's axis line and pixel blips; 'SF' (S13)
is the inverted read of the dark lens rings, a box spanning the whole lower frame. Headline ink was also measured directly in
the pass-1 layers during every word punch: it never starts left of x 92.

## 5. Loudness

`ffmpeg -af ebur128=peak=true` on `bomb-clock-final.mp4`: **-14.0 LUFS** integrated, **-1.1 dBTP** true peak. The mix
script's own meter (pyloudnorm, 4x oversampled peaks) agrees: -14.0 LUFS, -1.15 dBTP.
Music is ducked 10 dB under the voice (sidechain from the VO envelope). The 0:38 to 0:39 silence measures
-53.2 dBFS RMS: paper room tone only.

## 6. Loop

- Picture: S14 ends on the S01 frame-0 camera position (same Blender scene, mirrored path), with the same footnote and
  `CASE 14-C` label; the headline clears 6 frames before the end. SSIM last vs first frame: **0.9465**
  at quarter scale. At full resolution it is 0.6664, which is above what two neighbouring frames of the film
  score (0.6209): the riso grain and plate misregistration are re-seeded every frame,
  as the style requires, so no two frames are pixel-identical.
- Sound: the score and foley are rendered as two loops back to back and the second is kept, so tails from 0:59 spill into 0:00;
  the room tone is periodic. The sample step across the seam is 0.0036 (about -49 dBFS, no click). The
  final clock tick lands on the loop point and flows into the needle-drop crackle of frame 0.

## 7. Sync

Every scene change against `analysis/cues.json`. Kinetic transitions are computed in code from the cue frame, so the
incoming scene is fully in place on its cue frame (slides and floods spread the change over the frames listed); the two
hard cuts were also found in the master's picture jumps:

| Into | Cue frame | Transition | Frames around the cue | Check |
|---|---|---|---|---|
| S02 | 107 | split | 104 to 110 | plates fly apart and are back in register 3 frames after the cue |
| S03 | 202 | whip left | 198 to 205 | the next scene first appears on the cue frame and settles over the frames listed |
| S04 | 377 | dots | 371 to 382 | the next scene first appears on the cue frame and settles over the frames listed |
| S05 | 474 | slide | 466 to 473 | the new page is fully in place on the cue frame |
| S06 | 628 | zoom | 623 to 632 | the next scene first appears on the cue frame and settles over the frames listed |
| S07 | 735 | whip right | 731 to 738 | the next scene first appears on the cue frame and settles over the frames listed |
| S08 | 893 | slide | 885 to 892 | the new page is fully in place on the cue frame |
| S09 | 1041 | whip up | 1037 to 1044 | the next scene first appears on the cue frame and settles over the frames listed |
| S10 | 1128 | hard cut into the designed silence | 0 | jump found at 1128 (error 0) |
| S11 | 1353 | slam + split | 1350 to 1358 | the next scene first appears on the cue frame and settles over the frames listed |
| S12 | 1465 | whip left | 1461 to 1468 | the next scene first appears on the cue frame and settles over the frames listed |
| S13 | 1549 | dots | 1543 to 1554 | the next scene first appears on the cue frame and settles over the frames listed |
| S14 | 1612 | one continuous move (receipt curls, camera pulls back) | n/a | by design |

Other large picture changes are planned beats inside scenes: the S01 crash-zoom punch (39 to 43), the S04 beat cuts (419, 448),
the S05 dive (534), the S06 slide (717), the S10 iris (1175 to 1177), the stamp (1328), the S11 blast (1383 to 1392) and the S14
pull-back (1643 to 1660).

| Event | Frame | Cue |
|---|---|---|
| `EXHIBIT A` stamp | 48 | brief: 0:01.6 = frame 48 |
| crash-zoom punch lands | 42 | beat 42 |
| `×1.8` + AMBER peak dot | 314 | beat 314 (`land_frame`) |
| year counter reaches 1963 | 286 | pen reaches 1963 during the spoken "1963" (267 to 289) |
| `1963: TEST BAN` stamp | 335 | beat 335 |
| `2005` lands | 649 | beat 649 |
| `1 in 10` | 762 | "one in ten" 762 |
| `COUNT: 100` circled | 868 | "they don't leave" 868 |
| heart pulses | heartbeat frames | `cues.heartbeat` (music kick) |
| age 75 / gauge 0.45 % land | 1031 | end of "replaced" capped 10 frames before the cut |
| `NOT ONCE.` stamp | 1328 | "not once" 1328 |
| `7-YEAR MYTH` stamp | 1361 | beat 1361 |
| blast | 1382 | beat 1382 ("seven years") |
| freeze + strike-through | 1431 | "didn't" 1431 = score's tape-stop |
| `2021: BACK BELOW PRE-BOMB LEVEL` | 1537 | curve crosses 1.0 (`cross_frame`) |
| counter lands 2025 | 1541 | pen reaches 2025 |

All within 1 frame of their cue (most exactly on it), because every one of them is computed from `cues.json` in code.

## 8. AI-look pass (honest)

Watched as a contact sheet and frame by frame at key moments (this environment cannot play video in real time).
- Nothing is a template or stock asset: every plate is made for this film (Blender eye and lens, Manim curve and cell,
  physics captures, pen-plotter brain, light table) and shares one print pass, so 3D, charts and type sit in the same ink.
- Revision 2 adds a kinetic transition at 11 of the 13 scene changes. Each one is built from the print itself (smeared ink,
  halftone floods, plate registration, paper sheets) rather than a stock wipe, so they read as part of the dossier.
- Weakest moments: the S12 chart is a plain line chart (the truck and the new marker arrow carry it); S06 is busy (a dozen
  receipts, loupe, brackets, counter, tag and caption in 3.6 s); the S11 debris behind `every 7` costs the headline some
  contrast for a few frames before the freeze. Two frames of near-solid ink at the floods (376, 1548) are deliberate blinks.
- Motion is mixed on purpose: physics and camera on ones, hand-drawn marks and the brain on twos with boil, 3-frame stamps,
  6 % overshoot on type. No uniform easing anywhere.
- S14's headline chokes from INK on the white of the eye to paper over the iris, letter by letter. That is how a riso plate
  behaves; a viewer may read it as a glitch for a frame or two (1658 to 1690).

## 9. Gore and tone

The eye is an anatomy-museum model: no vessels, no wet surface, no lids, no tears. The bomb appears only as a 48 x 48 pixel
blip shown at 96 px on the chart's axis, nine times, in four inks. No mushroom-cloud imagery at scale, no footage, no
casualties. The voice and type stay curious and dry.

## 10. video-shotcraft frame QA (`references/final-review.md`, `aesthetic-rules.md`)

Run by the builder from the checklist; the card asks for an independent reviewer in a clean context, which this session did
not use, so treat these as self-review.
- V1 visual direction: Bomb Clock Dossier tokens throughout (palette, four fonts, riso texture stack). ✓
- V3/V4 drift and banned looks: no neon brain, blue plexus, stock DNA (the ladder is drawn in Manim on twos), lens-flare HUD,
  Montserrat, Poppins, yellow word-pop or emoji. ✓
- S1 to S4 shot cards used where named: slam-entrance-moves + riso-print-hits (stamps and press jolt), crash-zoom-punch
  (S01), type-entrance-moves / lead-word-zoom-assemble (words on their spoken frames, 6 % overshoot, 8-frame settle),
  stroke-segment-build (S02 ticks), chart-live-moves + timeline-travel (S03, S12), draw-svg-trace (S05 ladder, S09 brain),
  document-typewriter-reveal (receipts), scan-bracket-sweep (S06), circle-match-iris (S10), gauge-readout-moves B (S08),
  speed-ramp-freeze (S11: instant freeze + pause signal, as the card's "no ease-in" rule asks), shot-transitions B whip
  pans (4), print-texture-transitions ink-bleed as halftone ink floods (2), lead-word-zoom-assemble punches (7). Known pitfalls respected:
  shared centre constants for the iris (S06/S10 `PINE`), brackets clipped to the receipt, freeze with a pause signal. ✓
- B1/B2 storyboard: order and content follow section 8; deviations are listed in BUILD_NOTES. ✓
- D1/D2 data: real published data only; no personal data. ✓
- A1 to A7 audio: music leaves room for the voice (10 dB duck); SFX pinned to the action frames from cues and probes; scene
  cuts follow the brief's rule (on the beat when one is within 80 ms of the phrase boundary: S04, S06, S12, S13, S14; else on
  the phrase boundary: S02, S03, S05, S07, S08, S09, S11; S10 opens the designed silence); every SFX audible in the rendered mix (per-scene levels checked in
  `audio/mix.py` output). A10: Freesound needs an API key here, so foley is synthesised; the only library file is a
  Mixkit-licensed whoosh with a recorded licence. ✓ (A8: a no-VO version is delivered for the voice session.)
- Q3 camera: no handheld shake; the only shakes are the 6-frame crash-zoom recoil and the 2-frame stamp shakes. ✓
- Q4 glints: none. ✓
- R1 to R3 rhythm: type holds at least to the next phrase; every key number lands and holds. ✓
- R4 whole-frame hits: seven (the S01 punch recoil, the 2-frame shake on each of the four stamps, the S11 slam and the S11
  freeze jolt), above the card's guideline of three. Kept: the brief specifies a frame shake on every stamp, and revision 2
  asked for more kinetic energy; each hit lasts 2 frames. ✗ (deliberate)
- print-texture-transitions guideline (at most 2 medium-type transitions per film): exceeded at your request (2 ink floods
  + 2 plate splits). ✗ (deliberate)
- Product items (P, F, wordmark holds, launch-photo ending): n/a for a science short.
