# Music production study plan

A 104-week self-study plan, at about an hour a day, that takes you from your first beat in FL Studio to your own song that fuses electronic pop (The Chainsmokers), melodic EDM (Alan Walker) and synthwave (The Midnight, VXLLAIN, Navjaxx). Every week links to specific free YouTube lessons (289 in total), reference songs and a hands-on task.

| Weeks | Phase |
|---|---|
| 1–6 | Studio, DAW and ears |
| 7–16 | Music theory for producers |
| 17–22 | Melody and hooks |
| 23–32 | Synthesis and sound design |
| 33–37 | Drums, groove and sampling |
| 38–44 | Arrangement and finishing |
| 45–53 | Mixing |
| 54–62 | Songwriting, toplines and vocals |
| 63–65 | Mastering |
| 66–71 | Release and growth |
| 72–87 | Genre deep dives: The Chainsmokers, Alan Walker, synthwave, edit-synthwave |
| 88–98 | Your fusion sound |
| 99–104 | The banger and your debut EP |

## Files

- **[PLAN.md](PLAN.md)** is the full plan, week by week: lesson links, reference songs and a task for every week, plus the banger blueprint. It reads directly on GitHub.
- **`index.html`** is the interactive version, with checkboxes, a timeline of all 104 weeks, dates from your start date, and search. Download the folder and open `index.html` in a browser. Progress is saved in that browser only.
- **`plan.json`** holds the plan data; `plan.js` is the same data in a form `index.html` can load when opened from disk.
- **`tools/`** rebuilds everything. The weeks are in `build_plan.py` and each week's lesson videos are in `picks.py`:

```sh
python3 tools/build_plan.py
python3 tools/render.py
```

## Notes

- The lesson videos were picked from YouTube search results for each topic. If one has been taken down, look up its title on YouTube.
- Listen links open each song's official upload. Some are official audio rather than a music video.
- The only paid items are FL Studio and the gear listed at the end of the plan. Every concept also works in Ableton Live or Logic.
- Remakes of other artists' songs are for private study only. Never release one.
