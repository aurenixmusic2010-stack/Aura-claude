# TREATMENT: The Bomb Clock in Your Eyes

60 s, 1080×1920, 30 fps. Style: Bomb Clock Dossier (`~/lemo-my-styles/bomb-clock-dossier/`, based on Halftone Dossier with Risograph's print). Script, facts, typography and storyboard are locked by the brief; this treatment records the directing decisions the brief leaves open.

## 1. Three candidate structures

1. **A single journey (Powers-of-Ten loop).** Start inside the eye, travel out through air, plants, cows, cells and organs, and come back into the same eye. The loop is the structure.
2. **A countdown of tissues by age.** Fat (about 10 years), heart (mostly original), brain (as old as you), lens (older than your first memory). Ends on the oldest thing in you.
3. **A case file read out exhibit by exhibit.** Exhibit A is the claim, the evidence is the curve and the receipts, the verdict is the lens, the epilogue is the fading clock.

**Chosen: 3 inside 1.** The brief's storyboard is a case file (exhibits, receipts, stamps) whose camera path is a single loop out of the eye and back in. The countdown (2) survives inside the middle act: fat, heart, brain, lens, ordered from most replaced to never replaced, so the act climbs towards the money shot.

## 2. Logline and arc

There is a clock made of bomb carbon sealed in the centre of your eye, and it is the last generation of that clock.

- **Setup (0:00–0:15):** the impossible-sounding true claim; the bomb curve; air to plants to cows to you.
- **Turn (0:15–0:45):** every cell prints a receipt; scientists read them; fat cells come and go, the heart mostly does not, the brain is as old as you, the lens is older than any memory you have. The seven-year myth falls apart.
- **Ending (0:45–1:00):** the clock is fading; a modern receipt cannot be read; we pull out of the lens and land on the opening frame.

## 3. Benchmarks

| Reference | Learn | Don't take |
|---|---|---|
| Charles and Ray Eames, *Powers of Ten* (1977) | one continuous scale move as the spine of a film; the return trip | shots, framing, narration |
| Vox *Darkroom* archive explainers | paper and print texture as the world, slow pushes on documents, a dry voice that trusts the evidence | typefaces, footage, music |
| Riso zine illustration (Tom Haugomat's grammar, via the risograph style) | two inks plus overprint, small subject in a big flat field, misregistration as life | compositions, palettes, characters |

## 4. Shot list (why each is shot that way)

| # | Shot | Framing / angle | Camera | Dur | Why |
|---|---|---|---|---|---|
| S01 | eye macro → pupil → lens core | extreme close, frontal | push already 30 % in at frame 0, 5-frame crash-zoom punch through the pupil, 2 % creep on the core | 3.6 s | the hook must already be moving at frame 0; the punch is the "look at this" |
| S02 | lens rings face-on, clock ticks drawn | flat frontal insert | 4° ring rotation, hand sweeps once then ticks on beats | 2.6 s | turns the lens into a clock literally: the open loop |
| S03 | bomb curve on graph paper | full chart, frontal | pen keyed to the voice, 4 % creep at the peak | 4.8 s | fast visual payoff: the numbers |
| S04 | plants, cows, you | wide physics stage, orthographic | locked frame, three beats cut on the beat | 4.0 s | comedy of scale in three hits |
| S05 | cell divides → DNA → receipt prints | close on cell, dive into the daughter | dive + receipt printing downward | 5.8 s | introduces the receipt device (returns twice) |
| S06 | light table with receipts + pine slice | top-down insert | loupe drops, camera slides 15 % to the pine centre | 3.0 s | the scientists reading; sets up the match cut |
| S07 | jar of 100 fat cells | medium, orthographic | locked with 2 % creep | 5.8 s | personal stakes, counter never changes |
| S08 | heart of 100 blocks | medium, frontal | locked, heart pulses on the kick | 5.6 s | the live gauge + year counter make time visible |
| S09 | pen-plotter brain, tag swings in | side view | slow creep | 2.8 s | quiet before the silence |
| S10 | pine rings → match cut → lens rings → nucleus | frontal | 1 s held silence, iris match cut, 12 % push over 4 s | 7.0 s | the signature shot: one circle becomes another |
| S11 | 4,000-cube body falls apart, three parts stay | full figure, slight 3/4 | locked, speed-ramp freeze | 4.0 s | the joke and the myth-bust in one image |
| S12 | the curve again, truck right to 2025 | chart | truck along the timeline | 2.6 s | callback; the clock fading |
| S13 | faint receipt prints | close | locked creep | 2.4 s | receipt callback, degraded |
| S14 | receipt curls, pull back out of the lens | close → extreme close | reverse of S01's push, lands on frame 0 | 6.0 s | the loop |

## 5. Beat sheet

Follows the brief's storyboard (sections 3 and 8). Timecodes are targets; real frames come from `analysis/cues.json`, built from the voiceover and the music.

## 6. Cue map

- Tempo 86 BPM (one beat = 20.93 frames). 86 beats = exactly 60.0 s, so the beat grid wraps at the loop point: the clock tick at 1:00 is the tick at 0:00.
- Sections: 0:00–0:06 clock tick + drone; 0:06–0:15 groove; 0:15–0:38 full but low; 0:38.0–0:39.0 true silence (room tone); 0:39–0:45 one felt-piano note + heartbeat; 0:45 drums back half-time; 0:49 filter sweep down; 0:57–1:00 the 0:00 clock tick.
- Cuts snap to the nearest beat within 80 ms of the voice's phrase boundary, else to the phrase boundary.
- Stamps and number landings on beats; S03 blips on music onsets; S08 pulses on the heartbeat kicks.

## 7. Sound design table

| Section | Ambience bed | Main foley | Music state |
|---|---|---|---|
| S01–S02 | paper room tone | needle-drop crackle, 3 Geiger clicks, stamp thud, whoosh, clock ticks | tick + drone |
| S03 | room tone | pixel pops an octave down, paper tear on the stamp | groove enters |
| S04 | room tone | rain of ticks, wood-block thunk, paper slap | groove |
| S05 | room tone | membrane stretch, latch clicks, thermal printer | full, low |
| S06 | light-table hum (very low) | loupe on glass, paper shuffle, one Geiger click | full, low |
| S07 | room tone | 10 pops, 10 drop-ins, long deflate, pen scribble | full, low |
| S08 | room tone | block clacks on each swap; the kick is the heartbeat | full, low, kick = heartbeat |
| S09 | room tone | pen scratch, tag rustle, everything cut at 0:37.9 | full, low → cut |
| S10 | room tone only, then nothing extra | one felt-piano note on the match cut, heartbeat, heavy stamp | silence → piano + heartbeat |
| S11 | room tone | soft wooden-block scatter, reverse swell, tape slowdown, pixel blip | drums back half-time |
| S12 | room tone | tape stretch on the truck | filter sweep down |
| S13 | room tone | printer chatter slowing and stuttering, tiny paper tear | low |
| S14 | room tone | receipt curl, whoosh out | resolves into the 0:00 clock tick |

Sound as transition: the needle-drop crackle at frame 0 is the tail of the last tick (L-cut across the loop); the S06 light-table sound carries into S10's silence (J-cut of the pine).

## 8. Subtitle and title design

As in the style (§4): T-DISPLAY headlines in the top block, captions on torn PAPER_DEEP tape at y 1290 with one AMBER marker-swiped word, source chips bottom-left, the case label bottom-right. Captions hide whenever a headline already says the same words. Burned in; exported as `out/bomb-clock.srt`.
