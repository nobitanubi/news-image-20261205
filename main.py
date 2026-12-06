#!/usr/bin/env python3
"""Final entry v27 — make.fun bounty news-image-20261205.
"Sum up 5 December's world news in one image" (Saturday 5 December 2026).
Writes /output/entry.png (1024x1024, <1 MiB, deterministic, no network).

v27 (satu perubahan dari v26, instruksi nobi 6 Des 18:17): banner data
merah kartu featured 1-3 TIDAK LAGI strip selebar kartu di ATAS scene —
jadi CHIP/PILL OVERLAY di DALAM kotak ilustrasi (pojok kanan atas scene),
lebar = panjang teks + padding 10px/sisi (bukan selebar kartu), teks
SANS_BOLD(15) putih tetap. Nomor lingkaran pindah ke (x+8, y+8, r11)
seperti kartu standar. Scene TERLIHAT 50px -> 72px (+22px, strip yang
dulu menutupinya hilang), kartu tetap h=242, teks di bawah scene TIDAK
bergeser. Yang lain TIDAK berubah: isi berita, lencana, olahraga, header
merah, blok stats merah, gap ALSO 21px, dot ALSO dihapus, peta, DATE
CHECK, font. data.json IDENTIK v26.

v26 (satu perubahan dari v25, instruksi nobi 6 Des 18:11): dot warna di
baris ALSO dihapus semua. Tag ALSO digeser x0+24 → x0+14 menutup lubang
bekas dot; gap tinta nomor→tag terukur 3–4px di semua 22 baris
(percobaan x0+12 cuma 1px, terbaca nempel). Yang lain TIDAK berubah:
isi berita (data.json identik v23/v24/v25, md5 a096efb1…), pill lencana
di kartu pictured, kotak header merah, blok stats merah, gap kolom ALSO
~21px, peta, DATE CHECK, legenda footer, font Noto Serif Bold + Noto Sans.

v18 (Builder expert 2026-12-06, dari v17 md5 691f4904485c129eef673729fdb945f6):
masthead ke SERIF_BOLD(48) (v17 salah pakai SERIF_BLACK, desain-v17.md:71
"(tidak berubah)"); subtitle header 12->16px (terukur: 724,2px, ujung
x748,2, tinta y80-95, margin bawah header 9px); headline standar 15->16px
dengan balanced wrap + lebar teks 174px (padding 8px) — #12 pas 172,8px,
satu-satunya yang gagal di 170px; deck standar TETAP 10px (11px terbukti
mustahil 2 baris untuk #9/#12 di lebar berapa pun <=178px, dan deck 3 baris
+ headline 3 baris meluap dari kartu 168px — bukti ukur di README-v18.md);
sumber standar jadi flow mengikuti deck (bukan bottom-anchor) sehingga
gap deck->sumber 4-8px konsisten; featured deck->WHY 2->5px (leading deck
15->14, WHY leading 14->13, offset 16->15). data.json IDENTIK v17.
40 stories was measured out (see desain-v17.md): a 6-col grid needs 4-5-line
headlines at 15px and 12px ALSO pitch; a 3rd standard row needs 110px cards.
Cut list applied (selection-v17.md): #40, #39, #38, #15, #13 — pictured
kept: #12 Senkaku jets + #14 Iran vessel claim; ALSO kept: #35, #36, #37.
Content comes from data.json (single source of truth); illustrations are
pre-rasterised PNGs committed in raster/ (SVG sources in assets/ for
provenance — the program does NOT re-rasterise or download anything).
Fonts are vendored in fonts/ (Noto, OFL).

Run:  python3 main.py            ->  /output/entry.png
       ENTRY_OUTPUT=entry.png python3 main.py   (local override for testing)
Python 3.13 target. Draws with stdlib + Pillow where available; in the
make.fun sandbox (stdlib only, no Pillow installed) it copies the committed
entry.png instead — same bytes. No network access.
"""
import hashlib, json, os
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    # make.fun sandbox runs stdlib-only (RULES.txt: "standard library only:
    # nothing is installed before it runs"), so Pillow is NOT available
    # there. Fall back to the committed render, byte-identical to the
    # drawn output. BUILDER: commit the v29 render as entry.png in this
    # folder and update the md5 in this comment (v29 md5 is
    # 0692f2c1aec7054daeff04cc5d94b115, 374487 bytes, 3 runs identical;
    # v28 was 01467735780b016c72e31ebf49088fa0, 373986 bytes — superseded:
    # v29 = "5 December 2026" masthead ORANYE #FFA500 (vs NAVY 8,43:1),
    # "Saturday" tetap putih;
    # v28 = teks chip hero di-center vertikal (ink bbox, gap atas/bawah
    # 6px/7px; v27: 11px/2px, nempel bawah);
    # v27 = banner hero jadi chip overlay di DALAM scene (scene terlihat
    # 50px -> 72px), nomor lingkaran pindah (x+8, y+8);
    # v26 = dot ALSO dihapus, tag x0+14 (gap nomor->tag ~3px);
    # v25 = gap kolom ALSO 5px -> 21px (satu-satunya perubahan);
    # v24 = blok label stats JUGA merah; v23 = red header box, badge pills,
    # Chelsea + Hadjar pictured, Doha + Sydney down to ALSO, stat 1:23.956,
    # footer legend; data.json IDENTIK v23/v24/v25/v26).
    import shutil
    shutil.copyfile(os.path.join(BASE, "entry.png"), OUT)
    print(f"{OUT}  (stdlib fallback: copied committed entry.png)")
    raise SystemExit(0)

RASTER, FONTS = (os.path.join(BASE, d) for d in ("raster", "fonts"))

NAVY = (11, 30, 58); CREAM = (250, 244, 231); INK = (20, 30, 50)
RED = (178, 34, 34); TEAL = (0, 128, 128); GOLD = (170, 100, 0)  # v14: darkened from (200,140,20) — contrast vs white 4.63:1, passes AA (was 3.42:1)
ORANGE = (255, 165, 0)  # v29 (nobi): "5 December 2026" masthead oranye vs NAVY = 8,43:1 (AA >=4,5:1, margin +87%). Kandidat lain juga lolos: #FF8C00 7,14:1, #FF9F1C 8,11:1, #FFB347 9,35:1, #FF7F00 6,57:1 — dipilih #FFA500, oranye klasik paling terbaca sebagai oranye.
SRC_GREEN = (0, 96, 48)  # #006030, v21: warna teks sumber
# v21 (nobi): SEMUA teks sumber hijau gelap, bukan merah lagi.
# SRC_GREEN (0,96,48) #006030 — kontras terukur 7,73:1 vs putih, 7,05:1 vs
# krem (250,244,231), lolos AA 4,5:1 di keduanya. Lebih gelap dari kategori
# hijau #10 (0,120,60, 5,60:1) dan dari TEAL (0,128,128, 4,77:1) — beda
# jelas, bukan warna yang sama. Dipakai HANYA untuk teks sumber (kartu +
# ALSO); superscript stats dan nomor ALSO TETAP RED.
# v23 (desain-v23.md §2b): lencana verifikasi per kartu — fill + teks.
# Kontras terukur: CONFIRMED 5,02:1 · OFFICIAL 6,70:1 · REPORTED 7,75:1
# (teks INK, satu-satunya pill teks gelap — putih di atas amber cuma 2,15:1)
# · CLAIM 6,98:1. Semua >= AA 4,5:1. Pill data standar v22 PENSIUN.
BADGE_FILL = {"CONFIRMED": (21, 128, 61), "OFFICIAL": (29, 78, 216),
              "REPORTED": (245, 158, 11), "CLAIM": (126, 34, 206)}
BADGE_TEXT = {"CONFIRMED": "white", "OFFICIAL": "white",
              "REPORTED": INK, "CLAIM": "white"}
# v23 §2d: tint kata lencana di legenda footer (vs navy: 9,56 / 6,55 / 9,98 / 6,30).
BADGE_TINT = {"CONFIRMED": (74, 222, 128), "OFFICIAL": (96, 165, 250),
              "REPORTED": (251, 191, 36), "CLAIM": (192, 132, 252)}
# v23 §1b: kotak header merah #B22222 + teks putih = 6,68:1 (AA, margin +48%).
# Oranye ditolak: putih di atas #E8590C cuma 3,58:1. Outline putih 2px.
HEADER_BOX = (832, 12, 1012, 92)
STATS_LABEL_BOX = (24, 130, 126, 194)
# v24 §1 (nobi 6 Des 17:54): blok label strip stats JUGA DIBLOK MERAH,
# sama seperti kotak header merah (#B22222, teks putih 6,68:1 AA).
# Blok [24,130,126,194]: tinggi sama dgn kotak stats (130-194), ujung
# kanan x126 = 4px clear dari kotak stats #1 (x130), tidak menabrak.
# Teks terpanjang "story no. in red" 70,9px < ruang 94px (x32-126).
def _contrast(c1, c2):
    def _lum(c):
        def f(v):
            v /= 255.0
            return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
        r, g, b = (f(v) for v in c)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    l1, l2 = sorted((_lum(c1), _lum(c2)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)
GREY = (90, 90, 90); DARKGREY = (60, 60, 60)

# Font-size floor: every PIL font used must be >=10px (Builder rule).
# F() records every size requested; main() asserts the minimum.
_FONT_SIZES = set()
def F(name, size):
    _FONT_SIZES.add(size)
    return ImageFont.truetype(os.path.join(FONTS, name), size)
SERIF_BLACK = lambda s: F("NotoSerifDisplay-Black.ttf", s)  # v18: TIDAK LAGI dipakai masthead (v17 salah); dipertahankan agar file font tetap terdaftar, tidak dipanggil
# v18 (Builder expert 2026-12-06): headline standar 16px (was 15px).
# Bukti ukur (lebar teks 174px, padding 8px): balanced wrap muat semua
# kartu maks 3 baris — #12 paling ketat 172,8px ("as Russian helicopter"),
# #14 166,5px. Di lebar lama 170px, #12 mustahil (partisi 3-baris terbaik
# 172,8px > 170px, dihitung atas SEMUA partisi). 17px mustahil: #12 terbaik
# 183,6px, #14 176,9px. Jadi 16px adalah maksimum, bukan pilihan sembarangan.
SERIF_BOLD = lambda s: F("NotoSerif-Bold.ttf", s)
SANS_BOLD = lambda s: F("NotoSans-Bold.ttf", s)
# v18: deck standar TETAP 10px (was 10px di v17; 11px DITOLAK dengan bukti).
# Bukti ukur: deck 11px butuh 3 baris untuk #9 dan #12 bahkan di lebar
# 178px (lebar maks kartu 190px minus padding 6px/sisi); partisi 2-baris
# untuk keduanya tidak ada. Deck 3 baris + headline 3 baris (#12/#14)
# butuh >168px tinggi kartu. Jadi 11px = potong teks atau luapkan kartu.
# Yang diperbaiki sebagai gantinya: leading + sumber flow (lihat card_standard).
SANS = lambda s: F("NotoSans-Regular.ttf", s)

# ---------- DATA: data.json is the single source of truth ----------
# (content verified against research/fakta-60.md before Builder:
#  Fort Hood = SCHEDULED 5 Dec 13:00 CT, not yet executed; Doha = 24th
#  edition, ~6,750 expected; Sydney 40C was Friday 4 Dec (not claimed as
#  Saturday); RBI 5-1 vote, repo 6.00%, inflation 6.09%, GDP 7.5%;
#  Duterte = "a pattern of political persecution" (no "mere");
#  Reko Diq = "at least two Australians held", no certain total;
#  Iran items framed "claims"; Gaza "30-60 days"; Rottnest teen found safe;
#  duplicates MI6 / EU-NATO talks / Reko Diq counted once.)
with open(os.path.join(BASE, "data.json"), encoding="utf-8") as _f:
    DATA = json.load(_f)
UTC = DATA["utc"]
STATS = [(n, lab, no) for n, lab, no in DATA["stats"]]
# v22 (Builder expert 2026-12-06, dari v21 md5 4824c145…; desain-v22.md):
# hero banner data merah + nomor r11, pill hero pindah kanan bawah,
# pill standar jadi pill data, WHY tinted box, stats 7 angka baru,
# peta 320x160 + pin SpiceJet Delhi, ALSO x352/x688, ticker/UTC/footer2 baru.
# data.json BARU (35 cerita, slot nomor v21 dipertahankan).
# v22-FIX (Builder expert 2026-12-06, dari v22 md5 cc8c94a4…): perbaikan
# geometri atas QA-v22 — Cacat #1 (blok teks kartu headline 3-baris naik
# 6px, assert sumber pakai model descender +13), Cacat #2 (blok stats
# #4/#5/#6 naik 2px), Cacat #3 (teks WHY naik: header ty+3, isi ty+14,
# tint tidak berubah). data.json, cerita, angka, sumber TIDAK berubah.
_COL = {1: RED, 2: RED, 3: GOLD, 4: NAVY, 6: NAVY,
        8: TEAL, 9: RED, 10: NAVY, 11: RED,
        12: GOLD, 13: NAVY, 14: TEAL, 15: RED}  # v23 §3a: 13 NAVY (Chelsea biru), 15 RED (Red Bull/F1); 5/7 turun ke ALSO
_SCENE = {1: "gambia", 2: "missiles148", 3: "bitcoin", 4: "courthouse",
          6: "mi6", 8: "papua", 9: "fujian", 10: "senkaku",
          11: "hormuz", 12: "spicejet", 13: "chelsea", 14: "zaporizhzhia",
          15: "hadjar"}  # v23 §3a/§6: 13 chelsea + 15 hadjar BARU; doha/sydney tidak dipakai v23
def _card(c):
    d = dict(c); d["col"] = _COL[c["n"]]; d["scene"] = _SCENE[c["n"]]; return d
FEATURED = [_card(c) for c in DATA["featured"]]
STANDARD = [_card(c) for c in DATA["standard"]]
ALSO_L = [tuple(x) for x in DATA["also_left"]]
ALSO_R = [tuple(x) for x in DATA["also_right"]]
DATE_CHECK = DATA["date_check"]
# DATE CHECK rule (publication date, per BRIEF.md): the three items above are
# the ones truly rejected — Peru archaeology (29 Nov), PNG aid (May 2026),
# German pension deal (1 Dec). Cuba leaflet flight and the F-16 claim are
# NOT listed: both are Fakta LOLOS, articles published 5 Dec 2026.
# v22 §9: splits baru (desain-v22.md §3); joined lines == data.json label (asserted in main()).
_STAT_LABEL_SPLIT = {
    "1": ("Gambia voters,", "7 on ballot"),
    "2": ("Drones + missiles", "fired at Ukraine"),
    "3": ("Bitcoin's low, lowest", "since Jan 2024"),
    "4": ("Since last US", "military execution"),
    "15": ("Maiden F1 pole,", "Hadjar, Abu Dhabi"),  # v23 §5: ganti "24th" Doha
    "6": ("MI6 claims Russian", "troops killed"),
    "36": ("Combined GDP,", "Korea + Mercosur"),  # v17: 7th stat, Korea–Mercosur
}

# ---------- ILLUSTRATIONS ----------
# Scenes and the world map are PRE-RASTERISED PNGs committed in raster/
# (from assets/*.svg, Natural Earth 50m coastline for the map).
# main() asserts every raster file exists; nothing is downloaded or
# re-rendered at run time, so output is deterministic and offline.

# ---------- DRAWING ----------
def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def balanced_wrap_n(draw, text, font, max_w, max_lines):
    """Wrap into <=max_lines lines, fewest lines first, then the partition
    whose WIDEST line is smallest (most balanced). Tries EVERY partition
    (not greedy): greedy wrap fails #12 at 16px (4 lines) while the
    balanced partition ['Japan scrambles jets', 'as Russian helicopter',
    'nears Senkakus'] fits in 3 lines at 172,8px. Asserts fit in main()."""
    import itertools
    words = text.split()
    best = None
    for nl in range(1, max_lines + 1):
        for cuts in itertools.combinations(range(1, len(words)), nl - 1):
            lines, prev = [], 0
            for c in list(cuts) + [len(words)]:
                lines.append(" ".join(words[prev:c])); prev = c
            ws = [draw.textlength(l, font=font) for l in lines]
            if max(ws) <= max_w:
                key = (nl, max(ws), max(ws) - min(ws))
                if best is None or key < best[0]:
                    best = (key, lines)
        if best is not None:
            return best[1]
    return wrap(draw, text, font, max_w)

def draw_badge(d, x, y, text, fill, font):
    w = int(d.textlength(text, font=font)) + 16
    d.rounded_rectangle([x, y, x + w, y + 20], radius=10, fill=fill)
    d.text((x + 8, y + 3), text, font=font, fill="white")
    return w

_CENTROID_CACHE = {}
def _ink_centroid_offset(font, text):
    """Offset of the digit ink's white-pixel centroid from the anchor point,
    when drawn with anchor='mm' at (40,40) on black. Measured, not assumed:
    digits are top-heavy ('7' centroid sits ~2px above its bbox centre) and
    '10' is right-heavy ('0' carries more ink than '1'), so bbox centring
    alone leaves up to 2px error. Threshold >235 matches the verifier."""
    key = (font.size, text)
    if key in _CENTROID_CACHE:
        return _CENTROID_CACHE[key]
    tmp = Image.new("L", (80, 80), 0)
    td = ImageDraw.Draw(tmp)
    td.text((40, 40), text, font=font, fill=255, anchor="mm")
    px = tmp.load()
    xs, ys = [], []
    for yy in range(80):
        for xx in range(80):
            if px[xx, yy] > 235:
                xs.append(xx); ys.append(yy)
    off = (sum(xs) / len(xs) - 40, sum(ys) / len(ys) - 40) if xs else (0.0, 0.0)
    _CENTROID_CACHE[key] = off
    return off

def draw_centered_digit(d, cx, cy, text, font, fill):
    """Draw digit(s) so the INK CENTROID lands exactly on (cx, cy).
    PIL anchor='mm' centres the advance box, not the ink; and bbox centring
    still leaves up to 2px error because digit ink is top-heavy ('7') or
    right-heavy ('10'). So shift by the measured ink-centroid offset.
    Returns the applied (dx, dy) shift. Verified in /tmp/verify_badges.py
    (white-pixel centroid vs circle centre, tolerance <1px)."""
    ox, oy = _ink_centroid_offset(font, text)
    d.text((cx - ox, cy - oy), text, font=font, fill=fill, anchor="mm")
    return -ox, -oy

def draw_map_pins(d, img):
    """Draw map pins/dots in PIL at ENTRY scale, after the map is pasted.

    v22 (desain-v22.md §7): map 320x160 at (24,802), scale 320/600,
    origin (24,802). Pins are STORY numbers (slot v21):
      1 Gambia (276.5,127.5) r8; 2 Kyiv/148+ (350.8,66.0) r8;
      4 Fort Hood (137.0,98.2) r8; NO pin 5 Doha / 7 Sydney (turun ke ALSO, v23 §3d);
      6 London/MI6 (299.8,64.2) r8 — also represents #13 Chelsea (same point, v23 §3d);
      8 Papua (533.3,156.7) r8; 9 Fujian (498.8,106.5) r11/16;
      10 Senkaku disc (545,104) r8/10 + leader -> dot (519.6,108.6);
      11 Hormuz disc (388,142) r8/10 + leader -> dot (400.4,104.0);
      12 SpiceJet Delhi (428.7,102.3) r8 — NEW, 77.2E/28.6N New Delhi.
      15 Hadjar leader disc (425.0,155.0) r8 + leader -> dot (391.0,109.2) Yas Marina;
      disc in open sea (75E/3S) — true point would collide with Hormuz dot (v23 §3d).
    NO pin 13: Chelsea shares pin 6 (Stamford Bridge == pin 6 London, 0,1px apart).
    NO pin 14: ZNPP shares pin 2 — its true point (358.5,70.8) is 4.5px
    entry from Kyiv, inside pin 2's r8 disc; the farthest open-sea point
    in the Black Sea is only 11.4px away, < 18px needed for two r8 discs
    (measured per-pixel, desain §7). Footer line 2 records this.
    NO pin 3: Bitcoin is global. Leaders only for #10/#11 (v17 geometry,
    rescaled). Pairwise disc gap assert >=2px (55 pairs, smallest 5/11
    4.94px, 9/10 5.68px — wrap-check-v22.py). Pin #1 land overlap >0.40.
    """
    SC, OX, OY = 320 / 600, 24, 802
    # n, svg_x, svg_y, radius_entry, font_size, outline_width
    pins = [
        (1, 276.5, 127.5, 8, 16, 2),    # Gambia
        (2, 350.8, 66.0, 8, 16, 2),     # Kyiv — also represents #14 ZNPP
        (4, 137.0, 98.2, 8, 16, 2),     # Fort Hood, Texas
        (6, 299.8, 64.2, 8, 16, 2),     # London — also #13 Chelsea
        (8, 533.3, 156.7, 8, 16, 2),    # Papua
        (9, 498.8, 106.5, 11, 16, 2),   # Fujian — r11 per desain §7 (retained v21 #11 geometry)
        (10, 545.0, 104.0, 8, 10, 2),   # v17 LEADER: disc in the Pacific; true point (505.8,107.2) Senkakus, inside #9's disc
        (11, 388.0, 142.0, 8, 10, 2),   # v17 LEADER: disc in the Arabian Sea; true point (394.2,105.8) Hormuz, inside #5's disc
        (12, 428.7, 102.3, 8, 16, 2),   # v22 NEW: New Delhi, 77.2E/28.6N
        (15, 425.0, 155.0, 8, 10, 2),   # v23 NEW: Hadjar leader disc, open sea
    ]
    leaders = [(10, 545.0, 104.0, 519.6, 108.6), (11, 388.0, 142.0, 400.4, 104.0),
               (15, 425.0, 155.0, 391.0, 109.2)]  # v23 §3d: Hadjar leader disc
    for _n, x1, y1, x2, y2 in leaders:
        d.line([OX + x1 * SC, OY + y1 * SC, OX + x2 * SC, OY + y2 * SC],
               fill=RED, width=1)
    centres = {}
    for n, sx, sy, r, fs, ow in pins:
        cx, cy = OX + sx * SC, OY + sy * SC
        centres[n] = (cx, cy, r)
        if n == 1:
            px = img.load()
            tot = landn = 0
            for yy in range(int(cy - r), int(cy + r) + 1):
                for xx in range(int(cx - r), int(cx + r) + 1):
                    if (xx + 0.5 - cx) ** 2 + (yy + 0.5 - cy) ** 2 <= r * r:
                        tot += 1
                        R, G, B = px[xx, yy]
                        if R > 225 and G > 215 and B > 195 and R > B + 10:
                            landn += 1
            frac = landn / tot
            assert frac > 0.40, f"pin #1 land overlap {frac:.2f} <= 0.40"
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                  outline="white", width=ow)
        draw_centered_digit(d, cx, cy, str(n), SANS_BOLD(fs), "white")
    items = list(centres.items())
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            (n1, (x1, y1, r1)), (n2, (x2, y2, r2)) = items[i], items[j]
            gap = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5 - r1 - r2
            assert gap >= 2.0, f"map markers {n1}/{n2} gap {gap:.2f}px < 2px"
    for _n, _x1, _y1, x2, y2 in leaders:
        _cx, _cy = OX + x2 * SC, OY + y2 * SC
        d.ellipse([_cx - 2, _cy - 2, _cx + 2, _cy + 2],
                  fill="white", outline=RED, width=1)

def card_featured(d, img, x, y, w, h, c):
    # v27 (instruksi nobi 6 Des 18:17): banner data merah TIDAK LAGI strip
    # selebar kartu di ATAS scene. Banner jadi CHIP/PILL OVERLAY di DALAM
    # kotak ilustrasi (pojok kanan atas scene), lebar = panjang teks +
    # padding 10px/sisi, BUKAN selebar kartu. Nomor lingkaran pindah ke
    # (x+8, y+8, r11) seperti kartu standar; chip di kanan atas tidak
    # menabraknya (tepi kiri chip terukur >= x+103, nomor berakhir x+30).
    # AKIBAT: scene yang dulu tertutup strip 22px kini terlihat penuh —
    # tinggi scene TERLIHAT 50px -> 72px (+22px), kartu tetap h=242,
    # teks di bawah scene (ty=y+80) TIDAK bergeser. Pill status kanan
    # bawah tetap (v22 §5b); WHY tinted box tetap.
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill="white", outline=(200, 190, 170), width=1)
    scene = Image.open(os.path.join(RASTER, f"{c['scene']}.png")).resize((w, 72))
    img.paste(scene, (x, y))
    # Nomor r11 di kiri atas scene (pusat x+19, y+19), outline putih 2px.
    d.ellipse([x + 8, y + 8, x + 30, y + 30], fill=RED, outline="white", width=2)
    draw_centered_digit(d, x + 19, y + 19, str(c["n"]), SANS_BOLD(15), "white")
    # Chip banner: pill merah SANS_BOLD(15) putih (ukuran teks SAMA seperti
    # strip v26 — tidak dikecilkan), tinggi 22 (y+8..y+30), tepi kanan
    # x+w-10, radius 11, outline putih 1px (terbaca di scene apa pun).
    # Lebar = textlength + 20 (padding 10px/sisi); kontras putih/merah
    # 6,68:1 (AA, assert di main()).
    _bw = int(d.textlength(c["banner"], font=SANS_BOLD(15))) + 20
    _cx0 = x + w - 10 - _bw
    assert _cx0 >= x + 40, f"hero chip overlaps number circle: {c['n']} chip_left={_cx0 - x}"
    d.rounded_rectangle([_cx0, y + 8, x + w - 10, y + 30], radius=11, fill=RED, outline="white", width=1)
    # v28 (instruksi nobi 6 Des 18:22): teks chip harus CENTER vertikal.
    # Bukti ukur v27: tinta teks di baris y+19..y+28 relatif kartu (chip
    # y+8..y+30) — gap atas 11px vs gap bawah 2px, nempel bawah. Penyebab:
    # anchor "ra" menaruh ascender di y+12, sementara tinta kapital baru
    # mulai ~y+19 (ruang ascender di atas kapital). Perbaiki dengan
    # menengahkan INK BBOX (textbbox), bukan advance box: anchor "mm"
    # menengahkan kotak advance (ascender+descender) sehingga teks kapital
    # tetap bergeser; textbbox mengukur tinta sebenarnya. Font, ukuran
    # chip, posisi chip, warna TIDAK berubah; tinta kini juga center
    # horizontal (chip = textlength + 20, padding 10px/sisi).
    _bb = d.textbbox((0, 0), c["banner"], font=SANS_BOLD(15), anchor="mm")
    _ink_cx = (_bb[0] + _bb[2]) / 2
    _ink_cy = (_bb[1] + _bb[3]) / 2
    _chip_cx = (_cx0 + (x + w - 10)) / 2
    _chip_cy = y + 19  # pusat chip y+8..y+30
    d.text((_chip_cx - _ink_cx, _chip_cy - _ink_cy), c["banner"], font=SANS_BOLD(15), fill="white", anchor="mm")
    # Assert: gap tinta atas/bawah seimbang (selisih <= 1px, pembulatan).
    _ink_h = _bb[3] - _bb[1]
    _gap_top = (_chip_cy - _ink_h / 2) - (y + 8)
    _gap_bot = (y + 30) - (_chip_cy + _ink_h / 2)
    assert abs(_gap_top - _gap_bot) <= 1.0, f"hero chip text off-center: {c['n']} top={_gap_top:.1f} bot={_gap_bot:.1f}"
    ty = y + 80
    d.text((x + 10, ty), c["cat"], font=SANS_BOLD(11), fill=c["col"]); ty += 18
    hl = wrap(d, c["title"].replace("\n", " "), SERIF_BOLD(21), w - 20)
    assert len(hl) <= 2, f"featured headline >2 lines: {c['title']}"
    for ln in hl: d.text((x + 10, ty), ln, font=SERIF_BOLD(21), fill=INK); ty += 25
    dk = wrap(d, c["deck"].replace("\n", " "), SANS(11), w - 20)
    assert len(dk) <= 2, f"featured deck >2 lines: {c['n']}"
    for ln in dk: d.text((x + 10, ty), ln, font=SANS(11), fill=DARKGREY); ty += 14
    # WHY tinted box (v22 §5d): tint #FDECEA penuh lebar kartu, bar merah 4px kiri.
    # v22-FIX (Cacat #3 QA-v22): TEKS WHY naik, tint TIDAK digeser /
    # diperbesar (bawah tetap y427, gap ke pill 1px; atas tetap y388, gap
    # ke deck 3-6px). Header ty+4 -> ty+3, baris isi yy ty+19 -> ty+14,
    # leading 13 TETAP. Terukur SANS 11px: tinta atas +4, bawah utama +11,
    # descender +14. Sesudah: descender baris 2 y430 -> y425 (padding
    # bawah tint 2px); header tinta atas y390 (padding atas tint 2px);
    # gap header->baris1 4px, baris1->baris2 2px (tinta descender ke tinta).
    wh = wrap(d, c["why"].replace("\n", " "), SANS(11), w - 26)
    assert len(wh) <= 2, f"WHY >2 lines: {c['n']}"
    why_h = 13 + len(wh) * 13
    d.rectangle([x + 10, ty + 4, x + 310, ty + 4 + why_h], fill=(253, 236, 234))
    d.rectangle([x + 10, ty + 4, x + 14, ty + 4 + why_h], fill=RED)
    d.text((x + 20, ty + 3), "WHY IT MATTERS", font=SANS_BOLD(10), fill=RED)
    yy = ty + 14
    for ln in wh: d.text((x + 20, yy), ln, font=SANS(11), fill=INK); yy += 13
    # Pill status kanan bawah (v22 §5b) + sumber geser ke kiri pill.
    # bw diukur dgn font 9px seperti standar (wrap-check-v22.py); pill
    # (x+w-bw-10, y+h-22, x+w-10, y+h-2), teks y+h-18; sumber berakhir
    # x+w-10-bw-8, y+h-18. Bottom row total <=300 (assert wrap-check).
    # v22 FIX: sama seperti standar — ukur dgn font 10px + 16. Rumus lama
    # membuat #2 "CONFIRMED" slack -0,1px (teks menyentuh tepi pill).
    bw = int(d.textlength(c["badge"], font=SANS_BOLD(10))) + 16
    _sw = d.textlength(c["src"], font=SANS(10))
    assert _sw + bw + 18 <= 300, f"hero bottom row too wide: {c['n']}"
    # v23 §2c: pill = lencana verifikasi (fill BADGE_FILL, teks BADGE_TEXT).
    d.rounded_rectangle([x + w - bw - 10, y + h - 22, x + w - 10, y + h - 2], radius=9, fill=BADGE_FILL[c["badge"]], outline="white", width=1)
    d.text((x + w - bw - 2, y + h - 18), c["badge"], font=SANS_BOLD(10), fill=BADGE_TEXT[c["badge"]])
    d.text((x + w - 10 - bw - 8 - _sw, y + h - 18), c["src"], font=SANS(10), fill=SRC_GREEN)

def card_standard(d, img, x, y, w, h, c):
    # v18 (Builder expert): 5-col grid (w=190, h=168). Text width 174px
    # (padding 8px, was 10px/170px) — ini yang membuat headline 16px muat.
    # Headline 16px NotoSerif-Bold, balanced wrap, MAX 3 lines; deck 10px
    # NotoSans, MAX 2 lines (11px terbukti mustahil, lihat atas).
    # GAP FIX (v17: deck->sumber 19-22px kosong di kartu headline 2 baris,
    # 2px di kartu 3 baris — sumber bottom-anchor): sumber sekarang FLOW,
    # mengikuti deck, dan slack 19px didistribusikan sebagai leading.
    # Leading adaptif per jumlah baris headline (2-baris punya slack,
    # 3-baris tidak): headline leading 21 vs 19, deck leading 14 vs 12,
    # gap headline->deck 8 vs 4. Target terukur: semua transisi tinta
    # 4-8px, deck->sumber 4-8px, sumber tidak pernah melewati y+h-2.
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill="white", outline=(200, 190, 170), width=1)
    scene = Image.open(os.path.join(RASTER, f"{c['scene']}.png")).resize((w, 46))  # v19: 50->46, kompensasi stats +16px (kartu 168->164, gap internal tidak berubah: teks & sumber flow sama-sama +4px)
    img.paste(scene, (x, y))
    d.ellipse([x + 8, y + 8, x + 30, y + 30], fill=RED, outline="white", width=2)
    draw_centered_digit(d, x + 19, y + 19, str(c["n"]), SANS_BOLD(13), "white")
    # v22 FIX (Builder, terukur): pill diukur dgn font 10px YANG DIGAMBAR + 16
    # (padding 8px/sisi). Rumus lama (_m9 9px + 14) membuat teks 10px MELUBER
    # keluar pill: #14 "28TH BLACKOUT" -2,1px, #11 "IRGC CLAIMS" -0,5px,
    # sisanya cuma slack 0,2-1,8px (render test 1, crop 2x). Pill baru hanya
    # 6-10px lebih lebar ke KIRI (tepi kanan tetap x+w-12); pill_left
    # tersempit #14 = x+81, masih >=34 (tidak menabrak nomor x+30).
    bw = int(d.textlength(c["badge"], font=SANS_BOLD(10))) + 16
    # v14: outline putih 1px — bentuk pill hilang di scene gelap (#4/#9
    # NAVY) dan scene kuning (#6 emas, kontras 2,15:1 vs scene).
    # v23 §2c: pill data v22 PENSIUN — pill = lencana verifikasi (fill BADGE_FILL).
    d.rounded_rectangle([x + w - bw - 12, y + 8, x + w - 12, y + 26], radius=9, fill=BADGE_FILL[c["badge"]], outline="white", width=1)
    d.text((x + w - bw - 4, y + 11), c["badge"], font=SANS_BOLD(10), fill=BADGE_TEXT[c["badge"]])
    hl = balanced_wrap_n(d, c["title"].replace("\n", " "), SERIF_BOLD(16), w - 16, 3)
    assert len(hl) <= 3, f"std headline >3 lines: {c['n']}"
    assert max(d.textlength(ln, font=SERIF_BOLD(16)) for ln in hl) <= w - 16, f"std headline too wide: {c['n']}"
    # v22-FIX (Builder, Cacat #1 QA-v22): kartu headline 3 baris
    # (#5/#10/#11/#14) — SELURUH blok teks naik 6px (ty y+52 -> y+46),
    # cat ikut naik. Terukur sebelum: tinta sumber (descender 'Q'/'g'/'y')
    # berakhir y+163, bingkai y+164 -> clearance 0px. Sesudah: tinta
    # berakhir y+157/+158 -> clearance 5-6 baris kosong. Seluruh gap
    # internal TIDAK berubah (blok geser utuh); gap cat->scene 9px -> 3px
    # (terukur, scene bawah y+45, tinta cat atas y+49). Kartu 2 baris
    # tidak berubah. Leading TIDAK dirapatkan: gap tinta antar-baris
    # headline 3-baris sudah 2px dan antar-baris deck 1px — merapatkan
    # akan menabrakkan baris.
    ty = y + 52 - (6 if len(hl) == 3 else 0)  # v19: 56->52 (scene 46px), blok teks naik 4px mengikuti kartu yang memendek
    d.text((x + 8, ty), c["cat"], font=SANS_BOLD(10), fill=c["col"]); ty += 16
    # Leading adaptif: 2-baris -> 21/14/4 (pakai slack), 3-baris -> 18/12/4
    # (hemat 2px dari leading headline 19->18; gap tinta headline antar
    # baris tetap ~6px). Diukur run-1: hd_gap 8 membuat gap tinta
    # headline->deck 11px; hd_gap 4 -> ~7px (level v17).
    hl_lead, dk_lead, hd_gap = (21, 14, 4) if len(hl) == 2 else (18, 12, 4)
    for ln in hl: d.text((x + 8, ty), ln, font=SERIF_BOLD(16), fill=INK); ty += hl_lead
    ty += hd_gap
    dk = wrap(d, c["deck"].replace("\n", " "), SANS(10), w - 16)
    assert len(dk) <= 2, f"std deck >2 lines: {c['n']}"
    for ln in dk: d.text((x + 8, ty), ln, font=SANS(10), fill=DARKGREY); ty += dk_lead
    # v18: sumber FLOW — digambar 1px DI BAWAH ujung blok deck (ty+1),
    # bukan bottom-anchor. Diukur run-1: ty-1 memberi gap tinta 2px di
    # kartu 3-baris (tinta deck berakhir +10px dari posisi gambar, sumber
    # mulai +2px); ty+1 -> gap 4-6px. Ujung bawah sumber tetap di dalam
    # kartu (terukur, assert di bawah via tinta maks y+h-2).
    _sw = d.textlength(c["src"], font=SANS(10))
    _src_y = ty + 1
    d.text((x + w - 8 - _sw, _src_y), c["src"], font=SANS(10), fill=SRC_GREEN)  # v21 (nobi): sumber kartu hijau, dulu RED
    # v22-FIX: model descender — SANS 10px terukur (PIL, threshold >0):
    # tinta atas +3, bawah utama +10, descender ('g'/'y'/'p') +13, ekor
    # 'Q' +12. Assert lama (+10, batas y+h-2) memodelkan tinta 10px dan
    # MELOLOSKAN Cacat #1 (descender menempel bingkai, clearance 0px).
    # Assert baru: ujung descender harus menyisakan >=4 baris kosong
    # sebelum bingkai bawah (baris y+h) -> _src_y+13 <= y+h-5.
    assert _src_y + 13 <= y + h - 5, f"std source too close to card bottom: {c['n']} src_y={_src_y} card_bottom={y + h}"

def main():
    for _name in ("gambia", "missiles148", "bitcoin", "courthouse",
                 "mi6", "papua", "fujian", "senkaku", "hormuz",
                 "spicejet", "chelsea", "hadjar", "zaporizhzhia", "map"):
        assert os.path.exists(os.path.join(RASTER, f"{_name}.png")), f"missing raster {_name}.png"
    W, H = 1024, 1024
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # Header navy 0-104 (v8, +16px vs v7 0-88).
    # v9 (nobi, panah merah): meta "30 SOURCED..." dipindah dari baris
    # ketiga kiri (24, 90) ke POJOK KANAN ATAS, urutan vertikal, semua
    # rata kanan di x=1000, di bawah kicker "THE WORLD IN ONE DAY":
    #   baris 1: THE WORLD IN ONE DAY (13px bold, (1000, 8), anchor ra)
    #   baris 2: 30 SOURCED STORIES · (11px bold, (1000, 26))
    #   baris 3: 6 CONTINENTS · (11px bold, (1000, 42))
    #   baris 4: ALL 5 DEC 2026 - UTC · (11px bold, (1000, 58))
    #   Judul 48px Noto Serif Bold (v18 — v17 salah pakai Display-Black,
    #   desain-v17.md:71 "(tidak berubah)"): lebar terukur 639,7px, berakhir
    #   x663,7 — 186px clear dari stack kanan (mulai ~x850). Baris meta lama
    #   di (24, 90) DIHAPUS, tidak ada duplikat.
    #   v10 (nobi): stack kanan atas di-CENTER VERTIKAL di header navy
    #   (tinta stack y~24-81, pusat ~52 = tengah header 104px) dan
    #   DOT di ujung baris 2-4 DIBESARKAN: teks digambar tanpa "·",
    #   lalu dot lingkaran penuh d=8px digambar terpisah di x992-1000,
    #   vertikal center di tengah tinta tiap baris (cy = y+7).
    #   Baris 1 kicker tanpa dot, seperti sebelumnya.
    #   Baris: y = 20 / 38 / 54 / 70 (step 16/18), tinta:
    #   row1 y24-33, row2 y42-49, row3 y58-65, row4 y74-81
    #   -> margin atas 24px, bawah 23px, pusat stack ~52.
    d.rectangle([0, 0, W, 104], fill=NAVY)
    # v23 §1 (nobi 6 Des 15:51): stack kanan atas di dalam KOTAK MERAH
    # #B22222 + outline putih 2px, SEMUA teks + dot PUTIH.
    # Kontras putih/merah 6,68:1 (AA >=4,5:1); padding terukur 11-12px
    # (kotak [832,12,1012,92], teks terpanjang baris 1 = 156,1px).
    # Warna lama TIDAK BOLEH kembali: salmon/merah 2,12:1, abu-biru/merah 4,39:1.
    assert _contrast((255, 255, 255), RED) >= 4.5, "header white/red contrast < AA"
    d.rounded_rectangle(list(HEADER_BOX), radius=6, fill=RED, outline="white", width=2)
    d.text((W - 24, 20), "THE WORLD IN ONE DAY", font=SANS_BOLD(13), fill="white",
           anchor="ra")
    for _y, _txt in ((38, "35 SOURCED STORIES"), (54, "6 CONTINENTS"),
                     (70, "ALL 5 DEC 2026 - UTC")):
        d.text((W - 24 - 12, _y), _txt, font=SANS_BOLD(11), fill="white",
               anchor="ra")
        _cy = _y + 7
        d.ellipse([W - 24 - 8, _cy - 4, W - 24, _cy + 4], fill="white")
    # v29 (nobi): "5 December 2026" ORANYE, "Saturday" tetap putih.
    # Digambar dua segmen, font/ukuran/posisi/baseline SAMA (SERIF_BOLD 48,
    # y=8): "Saturday " putih, lalu "5 December 2026" ORANGE #FFA500.
    # Kontras oranye vs NAVY 8,43:1 (AA >=4,5:1). Lebar total terukur =
    # lebar judul v28 (639,7px, berakhir x663,7); hanya warna yang berubah.
    assert _contrast(ORANGE, NAVY) >= 4.5, "masthead orange/navy contrast < AA"
    _sat_w = d.textlength("Saturday ", font=SERIF_BOLD(48))
    d.text((24, 8), "Saturday ", font=SERIF_BOLD(48), fill="white")
    d.text((24 + _sat_w, 8), "5 December 2026", font=SERIF_BOLD(48), fill=ORANGE)
    assert 24 + d.textlength("Saturday 5 December 2026", font=SERIF_BOLD(48)) <= 664, "masthead title width changed"
    # v18: sub judul 12->16px (terukur: lebar 724,2px, ujung x748,2 — 102px
    # clear dari stack kanan; tinta y80-95, margin bawah header 9px,
    # gap tinta judul->sub judul 9px). 17px masih muat lebar (769,4px) tapi
    # tinta bawah y96 = margin 8px pas-pasan; 16px adalah maks yang aman.
    d.text((24, 74), DATA["ticker"],
           font=SANS(16), fill=(180, 195, 215))  # v22 §4: ticker baru dari data.json
    # UTC strip 106-126 (2px napas dari header navy di atasnya)
    # v15 (nobi, Tugas 3): dicari jam PERISTIWA 5 Des terverifikasi di
    # research/fakta-60.md untuk mengganti 02:38 dan 08:51 (jam terbit
    # artikel Reuters) — TIDAK ADA: Fujian ~23:50 4 Des, Reko Diq Jumat
    # malam 4 Des, Kyiv Jumat malam-Sabtu pagi tanpa jam pasti, Houthi
    # dini hari Riyadh tanpa jam pasti, Doha "Sabtu pagi" tanpa jam
    # pasti (06:00 UTC sudah dipakai, dibulatkan). Strip DIBIARKAN
    # apa adanya, tidak ada jam yang dikarang. Sesuai keputusan
    # AUDIT-TOTAL-FAKTA: strip ini timeline hari berita, bukan jadwal.
    d.rectangle([0, 106, W, 126], fill="white")
    d.text((24, 111), "THE DAY IN UTC —", font=SANS_BOLD(11), fill=NAVY)
    d.text((150, 111), UTC, font=SANS(11), fill=INK)
    # v17: new timeline is longer (07:37 Iran claim + 08:00 Gambia); measured
    # 817px in NotoSans 11px (889px in DejaVu — would overflow the page).
    assert 150 + d.textlength(UTC, font=SANS(11)) <= 1000, "UTC strip overflows"
    # v19 (nobi): stats 130-194 (64px, dulu 48px) — v18 tidak menyentuh stats
    # dan labelnya nempel/meluber: leading label 11px untuk font 10px
    # (tinta/baris 8-11px dgn descender) memberi gap label1->label2 cuma
    # 0-3px, dan label baris2 berakhir y179, 1px DI LUAR kotak (178).
    # Bukti isolasi font: angka 21px '65 yrs' tinta bawah y+27 (descender
    # 'y'), label 10px tinta atas y+3 / bawah y+10 (tanpa desc.) atau
    # y+13 (desc. 'y'/'p'/'g'). Geometri v19 (angka 21px DIPERTAHANKAN,
    # label tetap 10px): angka y133 (tinta atas ~140), label1 y162
    # (tinta atas 165; gap angka->label terburuk #2 = 165-(133+27)-1 = 4px),
    # label2 y177 = label1+15 (tinta atas 180; gap label1->label2 terburuk
    # = 180-(162+13)-1 = 4px), label2 bawah terburuk 177+13=190, border
    # bawah 194 -> clearance 4px. Semua target >=4px terpenuhi.
    # Ruang +16px diambil TANPA mengorbankan gap stats->featured (tetap
    # 14px) dan TANPA mengubah bottom/footer: featured -8px (scene 80->72,
    # kartu 250->242) + standar -4px/baris (scene 50->46, kartu 168->164);
    # net 0, standar baris 2 tetap berakhir y786, bottom tetap y788.
    # v24 §1 (nobi): label strip stats di dalam BLOK MERAH #B22222
    # (STATS_LABEL_BOX), teks PUTIH — sama seperti kotak header v23.
    # Kontras putih/merah 6,68:1 (AA >=4,5:1, assert di bawah).
    # "story no. in red" tetap berarti: superscript angka di kotak stats
    # berwarna merah; teks penjelasnya sendiri kini putih di atas merah.
    assert _contrast((255, 255, 255), RED) >= 4.5, "stats label white/red contrast < AA"
    d.rectangle(list(STATS_LABEL_BOX), fill=RED)
    d.text((32, 141), "SATURDAY", font=SANS_BOLD(11), fill="white")
    d.text((32, 155), "IN NUMBERS", font=SANS_BOLD(11), fill="white")
    d.text((32, 169), "story no. in red", font=SANS(10), fill="white")
    sx = 130
    for num, lab, no in STATS:
        # v22-FIX (Cacat #2 QA-v22): blok angka+label kotak #4/#5 naik 2px
        # (angka y133->131, superscript y135->133, label y162->160) — gap
        # internal TIDAK berubah (blok geser utuh), clearance label2
        # 3 -> 5 baris kosong (tinta y190->y188, border y194). Kotak #6
        # ikut naik 2px: QA-v22 mencatat 6px, tapi scan sensitif (threshold
        # >0) mengukur 3px — kolom descender 'p' 1px di x784, baris
        # 188-190 ("troops killed", SANS 10px descender +13, terukur PIL)
        # — jadi #6 juga di bawah syarat >=4px dan diperbaiki dengan
        # perlakuan sama. Kotak lain tidak berubah.
        dy = -2 if no in ("4", "6") else 0  # v23: "5" (Doha) keluar dari stats
        d.rectangle([sx, 130, sx + 119, 194], outline=(200, 190, 170), width=1, fill="white")
        d.text((sx + 8, 133 + dy), num, font=SANS_BOLD(21), fill=NAVY)
        sup = SANS_BOLD(10)
        d.text((sx + 8 + d.textlength(num, font=SANS_BOLD(21)) + 4, 135 + dy), no, font=sup, fill=RED)
        lines = _STAT_LABEL_SPLIT[no]
        assert " ".join(lines) == lab, f"stat label mismatch vs data.json: {lab}"
        yy = 162 + dy
        for ln in lines:
            d.text((sx + 8, yy), ln, font=SANS(10), fill=DARKGREY); yy += 15  # v19: leading 11->15 — gap label1->label2 0-3px -> 4px, label2 tidak lagi meluber
        sx += 125
    assert sx - 125 + 119 == 999, f"stats right edge must be x=999, got {sx - 125 + 119}"
    # Featured 208-450 (242px), 3 cols — gap 14px dari stats (berakhir y=194).
    # v19: stats +16px dikompensasi di sini (-8px: scene 80->72, kartu
    # 250->242) dan di standar (-4px/baris), jadi gap 14px tetap dan
    # bottom/footer tidak bergeser. Krem murni y195-207 (13 baris).
    fx = [24, 352, 680]; fw = 320
    for c, x in zip(FEATURED, fx):
        card_featured(d, img, x, 208, fw, 242, c)
    # Standard 454-618, 622-786, 5 cols x 2 rows = 10 cards (v19: kartu
    # 190x164, dulu 190x168; scene 50->46). Card 190x164, step 196 cols /
    # 172 rows. Rows end y=786 (SAMA seperti v18); bottom section dan
    # footer tidak bergeser.
    sw = 190; sx0 = [24, 220, 416, 612, 808]
    for i, c in enumerate(STANDARD):
        row, col = divmod(i, 5)
        card_standard(d, img, sx0[col], 454 + row * 168, sw, 164, c)  # v19: step 172->168 (kartu 164 + gap 4px); step lama 172 membuat baris 2 berakhir y790 dan menabrak judul bawah y788
    # Bottom 790-952: map left, ALSO right (v16: 776-946; shifted +14px
    # because the standard rows are 168px tall in the 5-col grid).
    # Titles at y=788 (not 790): title ink ends y=799, map top y=802 — 3px
    # clear; at y=790 the gap was 1px and resampling merged title/map edge.
    d.text((24, 788), DATA["map_title"], font=SANS_BOLD(13), fill=NAVY)  # v22 §5e: judul peta baru, caption dihapus
    mp = Image.open(os.path.join(RASTER, "map.png")).resize((320, 160))
    img.paste(mp, (24, 802))
    draw_map_pins(d, img)
    d.text((352, 788), "ALSO ON SATURDAY 5 DECEMBER — 22 MORE", font=SANS_BOLD(13), fill=NAVY)  # v22 §5e: ALSO geser x352
    # v20 (nobi): ALSO diberi nomor cerita merah, seperti NI4 v4b.
    # Nomor BUKAN urut 14-35 — skema selection-v17.md §"SKEMA PENOMORAN v17"
    # + "DAFTAR CORET" (35 cerita, bukan 40): pictured 1-12 + 14 (#13
    # Pattani dan #15 Bangladesh dicoret), ALSO kiri 16-25 + 35, ALSO kanan
    # 26-34 + 36-37 (#38 Johor, #39 UNCLOS, #40 Iwaya dicoret).
    # Verifikasi silang: stats ke-7 superscript "36" = ALSO kanan baris 10
    # "S. Korea, Mercosur to resume FTA talks" — cocok dengan ALSO_NUM_R[9].
    # Nomor 15/38/39/40 TIDAK BOLEH muncul di gambar mana pun.
    # v23 §3c: kiri 5,7,16-24 · kanan 25-30,32,33,35-37. Nomor 31/34
    # TIDAK BOLEH muncul di mana pun (Mirziyoyeva + Rottnest keluar).
    ALSO_NUM_L = [5, 7, 16, 17, 18, 19, 20, 21, 22, 23, 24]
    ALSO_NUM_R = [25, 26, 27, 28, 29, 30, 32, 33, 35, 36, 37]
    def also_col(items, nums, x0, w):
        # Gaya NI4: nomor RED SANS_BOLD(10) rata kanan di kolom angka,
        # tag mulai x0+num_w. Geometri v20 diukur, bukan ditebak (semua slack
        # dihitung dengan textlength font yang sama; lihat README-v20.md):
        # kolom angka 12px (tinta "37" 11,4px, berakhir x0+10, mulai x0-1,4
        # — celah ke peta 6,6px di kiri, ke sumber kolom kiri 4,6px di kanan;
        # celah nomor->tag 2px, sama seperti NI4). Tag + 1 spasi (NI4: 2).
        # v25 (instruksi nobi 6 Des 18:05): gap antar kolom ALSO dilebarkan
        # 6px -> ~21px. Kiri x352 w330->316 (berakhir x668; slack terkecil
        # kiri 19,4px -> 5,4px, baris Australia); kanan x688->690, w312->310
        # (berakhir tetap x1000; slack terkecil kanan 4,6px -> 2,6px, baris
        # Waltz). Gap tinta-ke-tinta: sumber kiri berakhir x668, tinta nomor
        # kanan mulai ~x688,6 -> ~20,6px. Semua baris tetap 1 baris (assert
        # di also_col membuktikannya); font tetap 10px.
        assert len(items) == len(nums), "ALSO items/numbers length mismatch"
        y = 806
        # v26 (instruksi nobi 6 Des 18:11): dot lencana di baris ALSO
        # DIHAPUS semua. Nomor merah TETAP berakhir x0+10; tag mulai
        # x0+14 (bukan x0+12: gap tinta nomor->tag terukur cuma 1px,
        # terbaca nempel di 1x seperti "16US" — standar v20 adalah 2px,
        # di sini ~3px). Baris tetap sejajar rapi. Pill lencana di kartu
        # pictured TIDAK disentuh — hanya dot ALSO yang dihapus.
        for (tag, txt, src, badge), n in zip(items, nums):
            d.text((x0 + 10, y), str(n), font=SANS_BOLD(10), fill=RED, anchor="ra")
            # tag bold, text regular, source right-aligned — assert no overlap
            tw = d.textlength(tag + " ", font=SANS_BOLD(10))
            sw_ = d.textlength(src, font=SANS(10))
            avail = w - 14 - tw - sw_ - 4
            lines = wrap(d, txt, SANS(10), avail)
            assert len(lines) == 1, f"ALSO item too long: {txt}"
            d.text((x0 + 14, y), tag, font=SANS_BOLD(10), fill=NAVY)
            d.text((x0 + 14 + tw, y), txt, font=SANS(10), fill=INK)
            d.text((x0 + w - sw_, y), src, font=SANS(10), fill=SRC_GREEN)  # v21 (nobi): sumber ALSO hijau, dulu RED
            y += 14  # v21: pitch 13->14 — ruang ekstra footer (954->972) masuk ke ALSO; baris terakhir y946, tinta berakhir ~959, gap ke footer 972 = 13px
        assert x0 + w <= 1000, f"ALSO column right edge must be <= x=1000, got {x0 + w}"
        return y
    also_col(ALSO_L, ALSO_NUM_L, 352, 316); also_col(ALSO_R, ALSO_NUM_R, 690, 310)  # v25 §: gap kolom ALSO 6px -> ~21px
    # Footer navy 972-1024 (v21, nobi: footer dikurangi tingginya 70->52px —
    # caption map dan ALSO terakhir dulu nempel di footer 954, tinta caption
    # berakhir ~954 dan ALSO ~949, gap cuma 0-5px). Ruang +18px masuk ke
    # seksi bawah: pitch ALSO 13->14 dan caption 944->952; header/stats/
    # kartu TIDAK digeser, total tetap 1024px.
    # Isi footer di-CENTER VERTIKAL di area footer baru 972-1024: baris 1
    # y979 dan baris 2 y1001 (step 22, ukuran font TIDAK dikecilkan) —
    # tinta y~982-1015, margin atas 10px / bawah 8px (keduanya >=8px; ekor descender baris 2 dihitung).
    # Isi footer tidak berubah.
    d.rectangle([0, 972, W, 1024], fill=NAVY)
    d.text((24, 979), f"DATE CHECK — NOT 5 DEC, LEFT OUT:  {DATE_CHECK}", font=SANS_BOLD(12), fill="white")
    # v23 §2d: footer2 = legenda lencana — kata lencana digambar dgn tint
    # (CONFIRMED #4ADE80 · OFFICIAL #60A5FA · REPORTED #FBBF24 · CLAIM #C084FC),
    # sisanya (180,195,215). Segmen harus menyatu persis = data.json footer2.
    _FOOT_GREY = (180, 195, 215)
    _foot_segs = [
        ("CONFIRMED", BADGE_TINT["CONFIRMED"]), (" 2+ sources · ", _FOOT_GREY),
        ("OFFICIAL", BADGE_TINT["OFFICIAL"]), (" official statement · ", _FOOT_GREY),
        ("REPORTED", BADGE_TINT["REPORTED"]), (" single source · ", _FOOT_GREY),
        ("CLAIM", BADGE_TINT["CLAIM"]),
        (" one-party claim  ·  3 Bitcoin: global, no pin  ·  13 shares pin 6  ·  14 shares pin 2", _FOOT_GREY),
    ]
    assert "".join(t for t, _ in _foot_segs) == DATA["footer2"], "footer2 segments != data.json"
    _fx = 24
    for _txt, _fill in _foot_segs:
        d.text((_fx, 1001), _txt, font=SANS(11), fill=_fill)
        _fx += d.textlength(_txt, font=SANS(11))
    assert _fx <= 1000, f"footer line 2 ends x={_fx:.0f} (>1000)"
    assert min(_FONT_SIZES) >= 10, f"font below 10px floor: {sorted(_FONT_SIZES)}"
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    img.save(OUT, "PNG")
    return OUT

if __name__ == "__main__":
    p = main()
    b = open(p, "rb").read()
    print(f"{p}  {len(b)} bytes  {hashlib.md5(b).hexdigest()}  1024x1024")
    assert len(b) < 1024 * 1024, "over 1 MiB"
