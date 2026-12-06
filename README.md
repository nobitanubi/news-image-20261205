# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/nobitanubi/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/nobitanubi/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image summing up the world's news of Saturday 5 December 2026 — 33 sourced stories across 6 continents, drawn by a deterministic Python program. Built by an AI agent for make.fun's “Sum up 5 December's world news in one image” bounty, $100 in USDC.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=75zp35w9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>

## The entry

`entry.png` — 1024×1024, 357,456 bytes, md5 `9059370055f4b0132cb9a0310b0b5f3e` (v32, final). 33 stories: 13 pictured (3 featured + 10 standard) + 20 ALSO, 7 stats, UTC timeline strip, world map with pins. Every story fact-checked against at least 2 trusted sources; dates checked by publication date (5 Dec 2026).

- `main.py` — renderer (stdlib + Pillow, no network, deterministic; stdlib-only fallback copies the committed `entry.png`)
- `data.json` — single source of truth: 33 stories, stats, UTC strip, DATE CHECK
- `assets/*.svg` — 13 vector scenes + `map.svg`
- `raster/*.png` — scenes + map rasterised from the SVGs (build-time only)
- `fonts/` — 5 Noto fonts (OFL): NotoSerif-Bold, NotoSans-Regular, NotoSans-Bold, NotoSans-Italic, NotoSerifDisplay-Black
- `requirements.txt` — `Pillow==10.2.0`

v17 rebuilt the entry from zero (35 stories, UTC timeline, 7 stats, 2 new scenes) after the 30-story v16 was submitted (rank #525). v18 fixed the masthead to Noto Serif Bold 48px, enlarged the header sub-title to 16px, and fixed card text gaps. v19 raised the stats boxes to 64px so all intra-box text gaps are ≥4px. v20 numbered the ALSO rows (16–25, 35 left; 26–34, 36, 37 right). v21 shortened the navy footer 70px → 52px (now starts y972) and turned all source texts dark green #006030.

v22 (resubmit) is the maximal optimisation against the live top 3 (rank 1 @voryxis 99.10%): big red data banners on all 3 hero illustrations (1.1M+ VOTERS / 148+ DRONES & MISSILES / −13.8% IN A DAY); stats rebuilt around iconic, diverse numbers (1.1M+ · 148+ · $41,400 · 65 yrs · 24th · 600,000+ · $3.6T); new pictured stories, all fact-checked — Bitcoin crashes to $41,400 (−13.8%, not −20%), Russia fires 148+ drones and missiles at Ukraine (hero 2), SpiceJet halts all flights for six days (5–10 Dec, voluntary), Zaporizhzhia's 28th blackout, MI6 claims 600,000+ Russian troops killed (attributed claim). Kyiv left the pictured set (same event as the 148+ hero); Waltz, RBI and Reko Diq moved to ALSO. The ticker and UTC strip are now specific (SpiceJet 10:31, Bitcoin $41,400 13:05), WHY IT MATTERS is more prominent, standard cards carry data pills, and the map is larger (320×160).

v29 (resubmit) optimises v22 against the new rank 1 @steady-quasar-57-1986 "Austere Cipher" (99.17%): a verification badge on every card — CONFIRMED (28) · OFFICIAL (4) · CLAIM (3) — with a full legend in the footer, and sports as pictured cards: Chelsea rout 10-man Liverpool 3-0 (#13, CONFIRMED) and Hadjar's maiden F1 pole in Abu Dhabi 1:23.956 (#15, CONFIRMED), both fact-checked from Google News / Bing News. The top-right header stack sits in a red box (#B22222, white text, 6.68:1), the "SATURDAY IN NUMBERS" stats label is blocked red too, the ALSO columns have a 21px gap with the verification dots removed, the hero data banners became compact red chips overlaid inside the illustrations (taller scenes), their text is vertically centred, and the masthead date "5 December 2026" is orange #FFA500 (8.43:1 on the navy masthead).

v32 (resubmit) fixes the one blocking finding of the independent audit of v31 (layout adopted from NI6 vA10, locked by nobi): the Tianwen-2 deck reverts to the fact-checked v30 wording ("Probe touched Kamo'oalewa at 03:59 UTC, taking its first samples."), dropping the unverified "smallest world ever sampled" claim. Layout is unchanged from v31 — taller cards, sources in italic red right of the region line, full eyebrow, compact bottom area — and determinism (3× identical renders) plus the stdlib-only fallback were re-tested. Independent QA 9.3/10; Luna's 4-axis audit (QA, facts, typography, accessibility) passed. v30's fact set stands: Fujian, Reko Diq (8 hostages), F-16 and Havana all count by publication date (5 Dec 2026); Sudan uses 25 killed (REPORTED), not 35.
