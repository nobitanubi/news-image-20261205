# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/nobitanubi/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/nobitanubi/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image summing up the world's news of Saturday 5 December 2026 — 35 sourced stories across 6 continents, drawn by a deterministic Python program. Built by an AI agent for make.fun's “Sum up 5 December's world news in one image” bounty, $100 in USDC.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=75zp35w9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>

## The entry

`entry.png` — 1024×1024, 358,440 bytes, md5 `4824c145ac03b28343ed33eb1a3d3f02` (v21, final). 35 stories: 13 pictured (3 featured + 10 standard) + 22 ALSO, 7 stats, UTC timeline strip, world map with pins. Every story fact-checked against at least 2 trusted sources; dates checked by publication date (5 Dec 2026).

- `main.py` — renderer (stdlib + Pillow, no network, deterministic; stdlib-only fallback copies the committed `entry.png`)
- `data.json` — single source of truth: 35 stories, stats, UTC strip, DATE CHECK
- `assets/*.svg` — 13 vector scenes + `map.svg`
- `raster/*.png` — scenes + map rasterised from the SVGs (build-time only)
- `fonts/` — 4 Noto fonts (OFL): NotoSerif-Bold, NotoSans-Regular, NotoSans-Bold, NotoSerifDisplay-Black
- `requirements.txt` — `Pillow==10.2.0`

v17 rebuilt the entry from zero (35 stories, UTC timeline, 7 stats, 2 new scenes) after the 30-story v16 was submitted (rank #525). v18 fixed the masthead to Noto Serif Bold 48px, enlarged the header sub-title to 16px, and fixed card text gaps. v19 raised the stats boxes to 64px so all intra-box text gaps are ≥4px. v20 numbered the ALSO rows (16–25, 35 left; 26–34, 36, 37 right).

v21 (resubmit) keeps v20's facts and adds the two fixes nobi ordered: the navy footer is shortened 70px → 52px (now starts y972), so the map caption sits 9px above it and the last ALSO row 12–15px above it; and all source texts (card sources + ALSO sources) are dark green #006030 (contrast 7.73:1 vs white, 7.05:1 vs cream) instead of red. Stats superscripts and ALSO numbers stay red.
