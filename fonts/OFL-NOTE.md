# Vendored fonts — licences
All fonts in this folder are under the SIL Open Font License 1.1
(OFL-1.1) and may be redistributed with the entry:
- `NotoSerif-Bold.ttf` — Google Fonts / Noto project (OFL-1.1) —
  headlines (featured 21px, standard 15–16px). Chosen by nobi
  (2026-12-06, after discussion): Noto Serif Bold + Noto Sans, newspaper
  theme kept. Verified: font name table ID 13 states "licensed under the
  SIL Open Font License, Version 1.1"; Debian fonts-noto-core copyright
  confirms License: OFL-1.1.
- `NotoSans-Regular.ttf` — Google Fonts / Noto project (OFL-1.1) —
  decks, body, ALSO, labels, UTC strip (10–12px). Same OFL-1.1
  verification as above.
- `NotoSans-Bold.ttf` — Google Fonts / Noto project (OFL-1.1) —
  categories, badges, stat numbers, header stack, tags.
- `NotoSerifDisplay-Black.ttf` — Google Fonts / Noto project (OFL-1.1)
  — date masthead 48px (unchanged from v16; the masthead is not a card
  headline, so nobi's headline decision does not change it).
Builder: copy these four files into the entry repo under `fonts/` and
include the OFL-1.1 licence text there. Never rely on the grader image's
system fonts, and never reference absolute font paths.
Removed in v17 (unused): DejaVuSerif-Bold.ttf, DejaVuSans.ttf.
Note: an earlier v17 draft tested Liberation fonts; nobi overruled it —
Liberation files were removed from fonts/ and the Liberation test crops
from font-test/. The Noto decision is final.

v31 (baru): `NotoSans-Italic.ttf` — Google Fonts / Noto project
(OFL-1.1) — sumber kartu pictured, italic asli 10px merah di baris
region (adopsi NI6 vA10). Disalin byte-identik dari NI6
(`entry/fonts/NotoSans-Italic.ttf`, md5
32e7bf1f1aed5c0fad4f5690e8c41363); file NI6 tidak diubah.
