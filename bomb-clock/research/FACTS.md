# FACTS: The Bomb Clock in Your Eyes

Locked fact table. Nothing goes on screen or into the voiceover unless it is in this table, in the exact on-screen form given. Do not round differently, do not add statistics.

| # | Claim used | Exact on-screen form | Source |
|---|---|---|---|
| F1 | Bomb tests from 1955 to 1963 nearly doubled atmospheric carbon-14 | "nearly doubled" (VO) / peak label `x1.8` | FASEB J 2013 bomb-curve figure, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3633810/ ; National Institute of Justice (NIJ) bomb-pulse material: peak 1.83 Fraction Modern in 1963 (1950 = 1.0), https://nij.ojp.gov/media/image/19536 |
| F2 | The 1963 Limited Test Ban Treaty ended above-ground testing by the main powers; the curve has fallen since | `1963: TEST BAN` | NOAA GML, "The Technical Details: The Bomb Spike", https://gml.noaa.gov/ccgg/isotopes/bombspike.html ; Wikipedia, "Bomb pulse", https://en.wikipedia.org/wiki/Bomb_pulse |
| F3 | Carbon-14 moves from air to plants to animals to people, so body tissue mirrors the air of its time | `plants.` / `cows.` / `you.` | Scientific American, "Cold War Clues"; Cold Spring Harb Perspect Biol 2015, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4484963/ |
| F4 | DNA does not swap carbon after a cell divides, so its carbon-14 dates the cell's birth | `LOCKED` (receipt STATUS line) | Spalding, Bhardwaj, Buchholz, Druid, Frisén, "Retrospective birth dating of cells in humans", Cell 2005;122(1):133-143, https://doi.org/10.1016/j.cell.2005.04.028 |
| F5 | The 2005 method was calibrated against Swedish pine tree rings | pine rings visual + tag `CALIBRATION: SWEDISH PINE RINGS` | Karolinska Institutet / Times Higher Education coverage of the 2005 paper; method section of Spalding et al. 2005 |
| F6 | About 10% of fat cells are replaced every year in adults, at every BMI | `1 in 10` + `/ year` | Spalding et al., "Dynamics of fat cell turnover in humans", Nature 2008;453:783-787, https://doi.org/10.1038/nature06902 |
| F7 | After weight loss, fat cells shrink but their number stays the same | `they shrink.` `they stay.` + fixed counter `COUNT: 100` | Same paper (bariatric surgery cohort); Ed Yong, National Geographic, 2008 coverage |
| F8 | Heart muscle cells renew about 1% a year at 25, falling to 0.45% at 75; fewer than half are replaced in a lifetime | `~1% a year at 25`, `0.45% at 75`, `less than half.` `ever.` | Bergmann et al., "Evidence for cardiomyocyte renewal in humans", Science 2009;324(5923):98-102, https://doi.org/10.1126/science.1164680 |
| F9 | Neurons in the occipital cortex (back of the brain) are as old as the person | `AGE: SAME AS YOU` | Spalding et al., Cell 2005 (above) |
| F10 | The proteins in the eye lens nucleus form around the time of birth and are essentially never replaced | `built the year` `you were born.` / `never swapped.` / `NOT ONCE.` | Lynnerup et al., "Radiocarbon dating of the human eye lens crystallines reveal proteins without carbon turnover throughout life", PLoS ONE 2008;3(1):e1529, https://doi.org/10.1371/journal.pone.0001529 |
| F11 | The relative carbon-14 level dropped back below pre-bomb levels around 2021, so the signal is fading and recent births barely carry it | `2021: BACK BELOW PRE-BOMB LEVEL` | Eos (Graven, Keeling, Xu / Scripps CO2 Program data), https://eos.org/articles/radiocarbons-blast-from-the-past and https://eos.org/?p=193224 ; Wikipedia, "Bomb pulse" |
| F12 | The bomb carbon-14 dose to a person is tiny | `the amount is tiny.` | General radiation-dose consensus. Kept to exactly that wording. |

## Footnote rule

The hook claim ("There's carbon from a nuclear bomb test inside your eyes") is true for people born after about 1955. The hook frame and the loop frame carry: `*if you were born after 1955`.

## Bomb curve data actually plotted

- **Downloaded, not the fallback table.** Hua, Turnbull et al., "Atmospheric radiocarbon for the period 1950-2019", Radiocarbon 2022;64(4):723-745, https://doi.org/10.1017/RDC.2021.95. Northern Hemisphere Zone 1, monthly F14C, read from the copy bundled in the CRAN package SoilR 1.2.107 (`data(Hua2021)`, `NHZone1`). Raw file: `research/hua/SoilR/data/Hua2021.rda`. Annual means: `research/hua2022_nh1_annual.json`.
- **What is drawn:** a 12-month centred running mean (removes the seasonal wiggle, keeps the shape), resampled to quarter years: `research/bomb_curve.json`.
- **Ends of the series:** 1940.0 to 1941.6 is held at the first value (0.979, the fallback table says 0.98). After mid-2018 (end of the dataset's running mean) the series is extended with the 2010-2018 linear trend (-0.0043 per year). That extension is why the axis label keeps the word `APPROX.`
- **Checks against the locked facts:**
  - Peak of the plotted curve: 1.87 at the turn of 1963/1964. On screen the label reads `x1.8` (locked; NIJ gives 1.83). Both are "nearly doubled". The pen in S03 stops at the end of 1963, where the curve is at its top.
  - The plotted curve crosses back under 1.0 in late 2021, consistent with F11 (`2021: BACK BELOW PRE-BOMB LEVEL`).
  - Note for the careful viewer: on the F14C scale "1950 = 1.0" is the reference standard. The real 1950 Northern Hemisphere air was slightly lower (0.974, the fossil-fuel Suess effect), which is why the curve sits a hair under the 1.0 line before the tests.

## Numbers that appear on screen (and where they come from)

| On screen | Fact |
|---|---|
| `*if you were born after 1955` | Footnote rule |
| `CASE 14-C`, `EXHIBIT A` | framing device, not a claim |
| `CARBON-14 IN THE AIR (1950 = 1.0, APPROX.)`, axis years 1940 to 2025, y 0.9 to 2.0 | F1 data |
| year counter 1955 to 1963 | F1 |
| `×1.8` (the brief's `x1.8`, typeset with the multiplication sign; see BUILD_NOTES) | F1 |
| `1963: TEST BAN` | F2 |
| receipt `BORN 1998`, `C-14 LEVEL 1.10` (marked `example`) | F1 data: NH running mean in 1998 = 1.10 (checked in `bomb_curve.json`) |
| `2005` | F4 |
| light-table receipts (S06): BORN 1946, 1955, 1959, 1962, 1964, 1971, 1977, 1983, 1990, 1998, 2003, 2011 with C-14 LEVEL 0.98, 1.02, 1.23, 1.36, 1.85, 1.51, 1.34, 1.23, 1.15, 1.10, 1.08, 1.04 (all marked `example`) | F1 data: the plotted curve's value at mid-year, `research/bomb_curve.json` |
| `1 in 10` `/ year`, `COUNT: 100` | F6, F7 |
| `~1% a year at 25`, `0.45% at 75`, gauge `1.00%` to `0.45%`, year counter 25 to 75 | F8 |
| `2021: BACK BELOW PRE-BOMB LEVEL`, year counter 1963 to 2025 | F11 |
| receipt `BORN 2025`, `C-14 LEVEL 0.98` | F1 data extension (2025 = 0.986, shown as 0.98 per the brief's receipt) |

S08 visualisation note: the per-block replacement chance follows the real rate (1% at 25 falling linearly to 0.45% at 75), not the brief's 6x scale-up: at 6x about 89 % of the heart would be replaced on screen, contradicting F8. With the real rate 32 of 100 blocks are replaced by 75 (seed 8): clearly "less than half". Recorded in `out/BUILD_NOTES.md`.
