# Bomb Clock Dossier (核弹时钟档案): Style Prompt

Based on Halftone Dossier (halftone-dossier) from Lemo-Opuscar, with moves borrowed from Risograph Print (risograph).
Default size: 1080×1920, 30 fps.

> A Cold War case file about your own body, printed on a risograph. Each scene is an exhibit on one sheet of warm paper: halftone instead of gradients, two translucent inks plus a near-black overprinting with misregistration, rubber stamps and exhibit numbers as the frame. Vertical, for science and health shorts.
> References (grammar only, never copy): Halftone Dossier's case-file apparatus (stamps, exhibits, case numbers); real risograph prints (translucent inks, misregistration, pinholes, feed streaks); museum anatomy models for anything bodily (clean, sculpted, never wet).

## 1. Essence, and what it is not

- **The whole film is paper.** Every background is PAPER with fixed low-frequency mottling and fine grain. Dark scenes are dense INK halftone on that paper, never a glowing black screen.
- **Shading is never a gradient**: it is a halftone screen per ink plate (INK 45°, AMBER 15°, RISO_BLUE 75°, 9 px pitch at 1080 wide). Plates overprint by multiply and land a few pixels apart.
- **Bureaucratic apparatus frames the science**: case number `CASE 14-C`, numbered exhibits, stamps, source chips, receipts, luggage tags. The seriousness is the frame; the tone stays warm and a little dry.
- **One idea per card**: one headline, one exhibit, one caption line, one stamp at most.

Not Halftone Dossier as it stands (no comic characters, no pop-art faces, no mugshot height charts, no telop caption pills, no Ben-Day pop colours). Not a science-channel template (no neon brain, no blue plexus network, no floating stock DNA, no lens-flare HUD, no glow). Not flat vector with a noise overlay: every colour comes from the plates.

## 2. Materials & rendering

- **One shared print pass.** All picture sources (3D renders, Manim plates, physics captures, type) are composed first, then printed once by a WebGL fragment shader: separation into three ink plates, halftone screens, misregistration, ink imperfections, paper. 3D, data and type share one screen.
- **Two kinds of ink on the sheet**:
  - *tone*: anything shaded (3D, physics, halftone fills) is screened;
  - *solid*: type, line work, stamps, pixel sprites and hand-drawn marks print as solid ink (no screen), so small type never breaks into dots. A lighter type (INK at 80 %) is a thinner solid ink, not a screen.
- **Physical objects on top of the print** (thermal receipts, tape strips, luggage tags) are paper objects lying on the sheet: they are not screened, they keep a soft contact shadow and share the paper grain.
- **Halftone screen**: INK 45°, AMBER 15°, RISO_BLUE 75°; dot pitch 9 px at 1080 wide; cosine spot function with a noisy threshold so dots are not perfect circles.
- **Misregistration**: each plate offset 1.5–4 px from the others, a new seeded offset every 4 frames, amplitude scaled up slightly by voice loudness.
- **Paper**: fine grain 6 % (multiply, reseeded every frame); low-frequency mottling 8 % (fixed: it is the sheet); 3–8 ink pinholes per frame inside large fills; gate weave up to 0.6 px; one faint horizontal feed streak every 2–3 s lasting 2 frames.
- **Line work**: INK, 1.2 px Freestyle-like silhouettes on 3D; hand-drawn marks (arrows, underlines, circles, strike-throughs) boil, redrawn with a slight tremble on each drawing.
- **Stamps**: double rule box (4 px outer, 1.5 px inner, 10 px gap), condensed bold caps, AMBER, rotated −7° to −3°, ink-bleed edge mask, multiply.

## 3. Colour logic

| Token | Hex | Use |
|---|---|---|
| PAPER | `#EFE8D8` | the world, every background |
| PAPER_DEEP | `#D9CFBA` | folds, paper shadow, tape strips |
| INK | `#16130F` | type, line work, dark halftone; never pure #000 |
| AMBER | `#FF5A1F` | bomb carbon, anything dated, stamps, the lens nucleus: the one signal colour |
| RISO_BLUE | `#2F5DA8` | second ink: air, time, the curve after 1963 |
| OVERPRINT | `#5B2D2A` (approx.) | what AMBER over RISO_BLUE makes by multiply. Never painted; the blend makes it |
| THERMAL | `#F7F5EF` | receipt paper only |

- AMBER covers no more than 15 % of any frame.
- Every area uses at most two plates, at most one of them as a tint.
- Dark scenes are dense INK halftone on PAPER.

## 4. Type & subtitles

All OFL, self-hosted.

| Token | Font | Size at 1080w | Settings | Use |
|---|---|---|---|---|
| T-DISPLAY | Instrument Serif Regular | 128 px | line-height 0.92, tracking −2 % | headlines |
| T-DISPLAY-ITAL | Instrument Serif Italic | 128 px | same, AMBER | the one emotional word in a headline |
| T-MEGA | Instrument Serif Regular | 260 px | tracking −4 %, tabular figures | single big numbers and years |
| T-LABEL | IBM Plex Mono Medium | 30 px | uppercase, tracking +8 %, INK 80 % | exhibit labels, axis labels, counters |
| T-CITE | IBM Plex Mono Regular | 24 px | sentence case, INK, square paper chip, 1.5 px INK border, 14 px padding | source chips |
| T-STAMP | IBM Plex Sans Condensed Bold | 64 px | uppercase, tracking +4 %, AMBER, double rule box, −7° to −3° | stamps |
| T-RECEIPT | Departure Mono | 34 px | INK 85 % on THERMAL, faint print banding, fade at the right edge | receipts |
| T-CAPTION | IBM Plex Sans Condensed SemiBold | 56 px | sentence case, INK on a torn PAPER_DEEP tape strip | captions |
| T-FOOT | IBM Plex Mono Regular | 22 px | INK 60 % | footnotes |

- Safe zone for text: x 90–940, y 250–1480. Headlines: x 96, y 300–760. Captions centred on y 1290. Source chips bottom-left x 96, y 1400–1460.
- Captions: 2–4 words, phrased as spoken, from word timestamps; on the first word's start frame, off 2 frames after the last word ends. One key word per line gets an AMBER marker swipe (drawn on twos, 6 frames). Tape enters with a 4-frame 18 px slide up and a 1° rotation settle. No caption when a headline already says the same words.
- No em dashes in on-screen text. No Montserrat or Poppins, no yellow word-pop captions, no emoji.

## 5. Motion quality

- 3D, physics and camera moves on ones (30 fps). Hand-drawn marks on twos (15 drawings per second) with line boil. Stamps arrive in 3 frames and hold.
- Type in: letter or word entrances with about 6 % overshoot and an 8-frame settle; never a plain fade. Type out: hard cut on the beat, or a print-texture wipe.
- Numbers always roll and land on the beat.
- Every hold creeps 2–4 %; nothing is ever frozen except the designed silence. Punches are 5–6 frame crash zooms.
- Stamps: 3-frame scale 1.25 → 1.0, 2-frame 6 px frame shake, ink splat mask.
- No perfectly smooth ease-in-out on everything: motion has weight, overshoot and the odd hold.
- Something on screen changes at least every 1.8 s.

## 6. Camera grammar

| Move | Expresses | Can serve |
|---|---|---|
| Slow creep 2–4 % on every hold | scrutiny; the file is alive | any exhibit |
| Crash-zoom punch (5–6 f) | "look at this" | into the pupil; onto a number |
| Truck along a printed timeline | time passing | a data curve; a history |
| Snap into a halftone detail | look closer | a cell; a receipt |
| Match cut on a circle | continuity through form | tree rings to lens rings |
| Reverse zoom back to the opening frame | the loop | the ending |

Compose like a printed page: headline top-left in the top block, subject centre, caption on its tape strip at y 1290, source chip bottom-left, case label bottom-right.

## 7. Sound palette

- Score: felt piano single notes, a tape-wobbled Rhodes, a sub drone, a hi-hat made from a clock tick, a sparse Geiger-counter click texture, a soft kick that can double as a heartbeat. 86 BPM, D minor by default.
- Foley follows the print and the paper: stamp thud, paper tear, paper slap, thermal-printer chatter, latch clicks, pen scratch, loupe on glass, wood blocks.
- One designed silence before the emotional peak; paper room tone only.
- Voice: warm, close, conversational, dry humour; −14 LUFS, true peak ≤ −1 dBTP, music ducked ~10 dB under the voice.

## 8. Native moves

- **The exhibit.** Each beat of the explanation is an exhibit with a label and a stamp.
- **The receipt.** A thermal receipt prints out of the subject: what it is, when it was made, its status. It can come back degraded.
- **The stamp.** A verdict is a physical slam (`NOT ONCE.`, `1963: TEST BAN`).
- **Plates as meaning.** AMBER marks what is dated; RISO_BLUE is air and time; INK is the record.
- **Match cut through form.** A circle in one exhibit becomes a circle in the next.
- **The loop.** The last frame is the first frame.

## 9. Pitfalls of the medium

- Small type screened into dots falls apart → type prints as solid ink, lighter type is a thinner solid ink.
- Dots under ~9 px pitch at 1080 wide alias after platform re-encoding → keep 9 px; check at 100 % and 50 %.
- Three halftoned plates in one area = mud → two plates, one tint.
- Badly mixed hashes draw stripes across solids → use a well-mixed hash in the shader.
- Per-frame registration jitter flickers → offsets change every 4 frames only.
- Fonts not loaded before layout → preload every family before the first frame.
- AMBER over 15 % of a frame turns the whole film orange → budget it per frame.
- Pixel sprites scaled by non-integer factors smear → whole-number nearest-neighbour scaling only.
- Orange and blue inks cannot make green → leaves are blue halftone with amber overprint; read them by shape.

## 10. Engine

The style's code lives in the film project that introduced it (`/home/user/bomb-clock/`): the print pass `remotion/src/print/RisoPrint.tsx` and `remotion/src/print/riso.frag.ts`, the tokens `remotion/src/tokens.ts`, the stamp, caption tape and receipt components in `remotion/src/components/`. Techniques from `$LIB/styles/halftone-dossier/` (stamps, exhibits) and `$LIB/styles/risograph/` (plate print shader).

## 11. Variation space

Free in every film: the topic, the exhibits, the order, the opening, the ending, the camera path and the score. Keep the inks, the screens, the paper and the stamp grammar.
