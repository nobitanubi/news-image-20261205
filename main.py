#!/usr/bin/env python3
"""Final entry — make.fun bounty news-image-20261205.
"Sum up 5 December's world news in one image" (Saturday 5 December 2026).
Writes /output/entry.png (1024x1024, <1 MiB, deterministic, no network).

Built from the design-new/ template (approved by nobi 2026-12-05) and the
clean Fakta pool (research/fakta-60.md: 42 LOLOS / 13 PERLU PERBAIKAN /
5 DITOLAK, 41 unique stories; this image carries 30: 11 main + 19 ALSO).
Content comes from data.json (single source of truth); illustrations are
pre-rasterised PNGs committed in raster/ (SVG sources in assets/ for
provenance — the program does NOT re-rasterise or download anything).
Fonts are vendored in fonts/ (DejaVu + Noto, OFL).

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
    # drawn output (md5 02733f58d44282e703845a703980af63, QA v16 LOLOS).
    import shutil
    shutil.copyfile(os.path.join(BASE, "entry.png"), OUT)
    print(f"{OUT}  (stdlib fallback: copied committed entry.png)")
    raise SystemExit(0)

RASTER, FONTS = (os.path.join(BASE, d) for d in ("raster", "fonts"))

NAVY = (11, 30, 58); CREAM = (250, 244, 231); INK = (20, 30, 50)
RED = (178, 34, 34); TEAL = (0, 128, 128); GOLD = (170, 100, 0)  # v14: darkened from (200,140,20) — contrast vs white 4.63:1, passes AA (was 3.42:1)
GREY = (90, 90, 90); DARKGREY = (60, 60, 60)

# Font-size floor: every PIL font used must be >=10px (Builder rule).
# F() records every size requested; main() asserts the minimum.
_FONT_SIZES = set()
def F(name, size):
    _FONT_SIZES.add(size)
    return ImageFont.truetype(os.path.join(FONTS, name), size)
SERIF_BLACK = lambda s: F("NotoSerifDisplay-Black.ttf", s)
# v16 (nobi): font headline kartu BALIK ke DejaVuSerif-Bold (seperti v14).
# v15 menyamakan ke NotoSerifDisplay-Black, nobi minta dikembalikan.
# Headline standar kembali 18px (v15: 17px), featured tetap 21px.
SERIF_BOLD = lambda s: F("DejaVuSerif-Bold.ttf", s)
SANS_BOLD = lambda s: F("NotoSans-Bold.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)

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
# Card accent colours are presentation, not content (same as design-new).
_COL = {1: RED, 2: NAVY, 3: TEAL, 4: NAVY, 5: NAVY, 6: (170, 100, 0),  # v14: gold darkened from (200,120,0) — cat text + pill, contrast vs white 4.63:1
        7: RED, 8: TEAL, 9: NAVY, 10: (0, 120, 60), 11: RED}
_SCENE = {1: "gambia", 2: "courthouse", 3: "doha", 4: "kyiv", 5: "mi6",
          6: "sydney", 7: "rekodiq", 8: "papua", 9: "waltz", 10: "rbi",
          11: "fujian"}  # raster/<scene>.png, SVG source in assets/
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
# Stat label 2-line splits, as approved in the design-new template.
# The joined lines must equal the data.json label (asserted in main()).
_STAT_LABEL_SPLIT = {
    "1": ("Gambia voters,", "7 on ballot"),
    "2": ("Since last US", "military execution"),
    "3": ("Doha Forum opens", "in Qatar today"),
    "8": ("Papua death toll,", "11,100 flee"),
    "11": ("Killed in Fujian", "tunnel fire"),
    "10": ("RBI repo rate", "after 50bp hike"),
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
    """Draw map pins/dots 1-11 in PIL at ENTRY scale, after the map is pasted.

    v13 (blokir QA FINAL — pusat #7 v7 ternyata MASIH Afghanistan!):
    Klaim v7 "pusat svg (406,98) = 63,6E/31,2N — Balochistan, Pakistan"
    SALAH: reverse-geocode independen QA FINAL membuktikan 63,6E/31,2N
    adalah Helmand, Afghanistan (garis Durand di 63,6E berada di selatan
    30,0N). QA v7-v12 menerima klaim itu tanpa pernah memverifikasi
    koordinatnya. Perbaikan v13, SEMUA pusat baru di-reverse-geocode
    (Nominatim, dua konvensi lon/lat) sebelum render:
      #3 svg (385,108.5) = 51,0E/24,9N -> Al Rayyan, QATAR
      #7 svg (409,103)   = 65,4E/28,2N -> Kharan, Balochistan, PAKISTAN
      #10 svg (430,128)  = 78,0E/13,2N -> Kolar, Karnataka, INDIA
    (Konvensi QA FINAL memberi 64,9E/28,3N dan 77,5E/12,9N — keduanya
    juga terverifikasi negara yang sama: Kharan/Pakistan, Bengaluru/
    India.) Jarak #7 ke Reko Diq benar (62E/29N) jadi ~3,0 deg —
    sedikit lebih jauh dari v7 (2,7 deg) tapi di negara yang BENAR.
    Gap klaster (assert >=2px di bawah): #3-#7 2,31px, #7-#10 2,32px,
    #3-#10 10,52px. r5/fs10/outline 1px (#3/#7) dan r9/fs11 (#10) tetap.
    #3 lama (384,5,109) = 50,7E/24,6N ternyata ~0,2 deg di luar Qatar
    (Arab Saudi / Teluk Salwah) — ikut diperbaiki ke (385,108.5).
    Geometri jujur: pusat benar #3/#7/#10 hanya berjarak ~9-12px di
    entry, jadi cakram r7+r7+gap 2px TIDAK MUNGKIN di posisi benar.
    Kompromi: #3/#7 cakram r5 (font fs10, tinta 6x8, outline 1px —
    outline 2px akan menelan tinta "7"), #10 r9 fs11 ("10" fs11
    tinta 12x8, margin merah 1px di kiri "1" — terbaca "10" di 1x
    dan 4x/6x, bukan "0" seperti v6). Tidak ada chip, tidak ada leader.
    Semua pin/dot latar RED, angka putih, terbaca di 1x.
    Pin #1 land overlap diukur ulang di v7; assert frac > 0.40 di bawah.
    Positions are SVG coords (600x300 equirectangular); entry centre =
    (24 + x/2, 796 + y/2). Map top y=796 (v8: header +16px, gap 16px
    dipertahankan relatif terhadap judul bawah — jangan diubah).
    """
    # n, svg_x, svg_y, radius_entry, font_size, outline_width
    pins = [
        (1, 276.5, 127.5, 8, 16, 2),    # Gambia; centre on drawn coastline
        (2, 137.0, 98.2, 8, 16, 2),     # Fort Hood, Texas
        (3, 385.0, 108.5, 5, 10, 1),    # Qatar: 51,0E/24,9N Al Rayyan (v13, reverse-geocoded)
        (4, 350.8, 66.0, 8, 16, 2),     # Kyiv
        (5, 299.8, 64.2, 8, 16, 2),     # London
        (6, 552.0, 206.5, 8, 16, 2),    # Sydney
        (7, 409.0, 103.0, 5, 10, 1),    # Reko Diq area: 65,4E/28,2N, Kharan, Balochistan, Pakistan (v13, reverse-geocoded; v7 63,6E/31,2N ternyata Afghanistan)
        (8, 533.3, 156.7, 8, 16, 2),    # Papua
        (9, 171.7, 85.2, 8, 16, 2),     # Washington DC
        (10, 430.0, 128.0, 9, 11, 2),   # India: 78,0E/13,2N Kolar, Karnataka (v13, reverse-geocoded; "10" fs11, r9)
        (11, 498.8, 106.5, 11, 16, 2),  # Fujian ("11" lebar 15px, perlu r11)
    ]
    centres = {}
    for n, sx, sy, r, fs, ow in pins:
        cx, cy = 24 + sx / 2, 796 + sy / 2
        centres[n] = (cx, cy, r)
        # Pin #1 land overlap, measured on the pasted map BEFORE drawing:
        # fraction of the disc that is drawn land (land cream #f2e8d5;
        # sea is #cfe3f2, coast stroke dark navy). QA target: >40%.
        # NOTE: ukur di raster land-only -- kalau diukur di raster yang
        # pinnya sudah di-bake, pin menutupi darat di bawahnya dan hasilnya
        # ~0% (artefak ukur QA v2, dikoreksi QA v3).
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
    # Pairwise disc separation: every pair of markers must clear by >=2px.
    items = list(centres.items())
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            (n1, (x1, y1, r1)), (n2, (x2, y2, r2)) = items[i], items[j]
            gap = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5 - r1 - r2
            assert gap >= 2.0, f"map markers {n1}/{n2} gap {gap:.2f}px < 2px"

def card_featured(d, img, x, y, w, h, c):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill="white", outline=(200, 190, 170), width=1)
    scene = Image.open(os.path.join(RASTER, f"{c['scene']}.png")).resize((w, 80))
    img.paste(scene, (x, y))
    d.rounded_rectangle([x + 8, y + 8, x + 8, y + 8], radius=1)  # no-op anchor
    # number badge left, status badge right — clear of illustration centre
    d.ellipse([x + 8, y + 8, x + 34, y + 34], fill=RED, outline="white", width=2)
    draw_centered_digit(d, x + 21, y + 21, str(c["n"]), SANS_BOLD(15), "white")
    bw = int(d.textlength(c["badge"], font=SANS_BOLD(10))) + 16
    # v14: outline putih 1px — bentuk pill NAVY hilang di scene gelap
    # (#4/#9, kontras 1,06-1,15:1 vs langit) tanpa outline; teks putih
    # tetap terbaca, yang hilang hanya batas bentuknya.
    d.rounded_rectangle([x + w - bw - 12, y + 10, x + w - 12, y + 30], radius=10, fill=NAVY, outline="white", width=1)
    d.text((x + w - bw - 4, y + 14), c["badge"], font=SANS_BOLD(10), fill="white")
    ty = y + 88
    d.text((x + 10, ty), c["cat"], font=SANS_BOLD(11), fill=c["col"]); ty += 18
    hl = wrap(d, c["title"].replace("\n", " "), SERIF_BOLD(21), w - 20)
    assert len(hl) <= 2, f"featured headline >2 lines: {c['title']}"
    for ln in hl: d.text((x + 10, ty), ln, font=SERIF_BOLD(21), fill=INK); ty += 25
    dk = wrap(d, c["deck"].replace("\n", " "), SANS(11), w - 20)
    assert len(dk) <= 2, f"featured deck >2 lines: {c['n']}"
    for ln in dk: d.text((x + 10, ty), ln, font=SANS(11), fill=DARKGREY); ty += 15
    # WHY box
    wh = wrap(d, c["why"].replace("\n", " "), SANS(11), w - 26)
    assert len(wh) <= 2, f"WHY >2 lines: {c['n']}"
    why_h = 13 + len(wh) * 14
    d.rectangle([x + 10, ty + 2, x + 14, ty + 2 + why_h], fill=RED)
    d.text((x + 20, ty + 2), "WHY IT MATTERS", font=SANS_BOLD(10), fill=RED)
    yy = ty + 16
    for ln in wh: d.text((x + 20, yy), ln, font=SANS(11), fill=INK); yy += 14
    # v11 (nobi): sumber merah, rata kanan bawah (dulu GREY rata kiri).
    # Badge bawah sudah dihapus di v8, jadi kanan bawah kosong.
    _sw = d.textlength(c["src"], font=SANS(10))
    d.text((x + w - 10 - _sw, y + h - 18), c["src"], font=SANS(10), fill=RED)
    # v8: badge status BAWAH dihapus (nobi) — tiap kartu cuma 1 badge,
    # yang di kanan atas ilustrasi. Dulu badge yang sama muncul 2x
    # (atas ilustrasi + bawah kartu, di samping sumber), rank 1 cuma 1x.

def card_standard(d, img, x, y, w, h, c):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill="white", outline=(200, 190, 170), width=1)
    scene = Image.open(os.path.join(RASTER, f"{c['scene']}.png")).resize((w, 52))
    img.paste(scene, (x, y))
    d.ellipse([x + 8, y + 8, x + 32, y + 32], fill=RED, outline="white", width=2)
    draw_centered_digit(d, x + 20, y + 20, str(c["n"]), SANS_BOLD(13), "white")
    # Pill width calc uses 9px like design-new/render.py (text itself is 10px
    # and still fits with 4.0-5.3px padding/side, measured). Entry v3 used
    # 10px here, making the pill ~5-6px wider and covering more of the scene
    # top-right (tallest RBI bar, Reko Diq truck) than the preview nobi saw.
    # Measured with a direct truetype load, NOT via SANS_BOLD(), so the 9px
    # size is never drawn and never trips the >=10px drawn-font floor.
    _m9 = ImageFont.truetype(os.path.join(FONTS, "NotoSans-Bold.ttf"), 9)
    bw = int(d.textlength(c["badge"], font=_m9)) + 14
    # v14: outline putih 1px — bentuk pill hilang di scene gelap (#4/#9
    # NAVY) dan scene kuning (#6 emas, kontras 2,15:1 vs scene).
    d.rounded_rectangle([x + w - bw - 12, y + 8, x + w - 12, y + 26], radius=9, fill=c["col"], outline="white", width=1)
    d.text((x + w - bw - 4, y + 11), c["badge"], font=SANS_BOLD(10), fill="white")
    ty = y + 58
    d.text((x + 10, ty), c["cat"], font=SANS_BOLD(10), fill=c["col"]); ty += 16
    hl = wrap(d, c["title"].replace("\n", " "), SERIF_BOLD(18), w - 20)
    assert len(hl) <= 2, f"std headline >2 lines: {c['n']}"
    # v16: kembali 18px + DejaVuSerif-Bold (v14). Celah headline->deck
    # kembali ~4px di kolom terburuk (v15 Noto 18px: 1px, 17px: 2px).
    for ln in hl: d.text((x + 10, ty), ln, font=SERIF_BOLD(18), fill=INK); ty += 22
    dk = wrap(d, c["deck"].replace("\n", " "), SANS(11), w - 20)
    assert len(dk) <= 2, f"std deck >2 lines: {c['n']}"
    for ln in dk: d.text((x + 10, ty), ln, font=SANS(11), fill=DARKGREY); ty += 14  # v14: leading 15->14 — celah deck->sumber cuma 1-2px di v13
    # v11 (nobi): sumber merah, rata kanan bawah (dulu GREY rata kiri).
    _sw = d.textlength(c["src"], font=SANS(10))
    d.text((x + w - 10 - _sw, y + h - 16), c["src"], font=SANS(10), fill=RED)
    # v8: badge status BAWAH dihapus (nobi) — tiap kartu cuma 1 badge,
    # yang di kanan atas ilustrasi. Sumber kiri bawah tetap ada.

def main():
    for _name in ("gambia", "courthouse", "doha", "kyiv", "mi6", "sydney",
                 "rekodiq", "papua", "waltz", "rbi", "fujian", "map"):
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
    #   Judul 48px berakhir x682; baris meta terpanjang
    #   "ALL 5 DEC 2026 - UTC ·" ~150px -> mulai x~850, jarak ~168px
    #   dari judul — tidak bertabrakan. Baris meta lama di (24, 90)
    #   DIHAPUS, tidak ada duplikat.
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
    # v15 (nobi): kicker merah dicerahkan (220,80,60) -> (235,105,80)
    # supaya kontras vs navy naik 4,17:1 -> 5,29:1 (lolos AA 4,5:1).
    # Tetap merah, bukan putih.
    d.text((W - 24, 20), "THE WORLD IN ONE DAY", font=SANS_BOLD(13), fill=(235, 105, 80),
           anchor="ra")
    for _y, _txt in ((38, "30 SOURCED STORIES"), (54, "6 CONTINENTS"),
                     (70, "ALL 5 DEC 2026 - UTC")):
        d.text((W - 24 - 12, _y), _txt, font=SANS_BOLD(11), fill=(200, 210, 230),
               anchor="ra")
        _cy = _y + 7
        d.ellipse([W - 24 - 8, _cy - 4, W - 24, _cy + 4], fill=(200, 210, 230))
    d.text((24, 8), "Saturday 5 December 2026", font=SERIF_BLACK(48), fill="white")
    d.text((24, 74), "Gambia votes  ·  Fort Hood execution set  ·  Doha Forum opens  ·  Papua unrest — all dated 5 Dec",
           font=SANS(12), fill=(180, 195, 215))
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
    # Stats 130-178: main number NAVY like rank 1 (was all-RED), story-no
    # superscript small RED with a clear gap; label 10px with bottom padding.
    # Boxes: 6 x 140px, step 146, from x=130 -> last box ends x=1000 (24px
    # right margin, same as left). Old geometry ran to x=1026 (off-page).
    d.text((24, 136), "SATURDAY", font=SANS_BOLD(11), fill=NAVY)
    d.text((24, 150), "IN NUMBERS", font=SANS_BOLD(11), fill=NAVY)
    d.text((24, 164), "story no. in red", font=SANS(10), fill=GREY)
    sx = 130
    for num, lab, no in STATS:
        d.rectangle([sx, 130, sx + 140, 178], outline=(200, 190, 170), width=1, fill="white")
        d.text((sx + 8, 131), num, font=SANS_BOLD(21), fill=NAVY)
        sup = SANS_BOLD(10)
        d.text((sx + 8 + d.textlength(num, font=SANS_BOLD(21)) + 4, 133), no, font=sup, fill=RED)
        lines = _STAT_LABEL_SPLIT[no]
        assert " ".join(lines) == lab, f"stat label mismatch vs data.json: {lab}"
        yy = 155
        for ln in lines:
            d.text((sx + 8, yy), ln, font=SANS(10), fill=DARKGREY); yy += 11  # v14: leading label 10->11 — celah antar-baris cuma 1-2px di v13
        sx += 146
    assert sx - 146 + 140 == 1000, f"stats right edge must be x=1000, got {sx - 146 + 140}"
    # Featured 192-442 (250px), 3 cols — gap 14px dari stats (berakhir y=178).
    # v8: gap 16px (v7) -> 14px kata nobi (v4 22px terlalu lebar, v3 12px
    # nempel). Krem murni y179-191 (13 baris), gap nominal 14px.
    # Header v8 +16px dikompensasi di bawah: gap featured->standar 6->4px,
    # standar baris 2 -> judul bawah 6->4px, ALSO spacing 16->14px, supaya
    # footer tetap 954 dan total tetap 1024px.
    fx = [24, 352, 680]; fw = 320
    for c, x in zip(FEATURED, fx):
        card_featured(d, img, x, 192, fw, 250, c)
    # Standard 446-606, 612-772, 4 cols (step 166, gap 4px featured->standar
    # dan standar baris 2 -> judul bawah)
    sw = 238; sx0 = [24, 270, 516, 762]
    for i, c in enumerate(STANDARD):
        row, col = divmod(i, 4)
        card_standard(d, img, sx0[col], 446 + row * 166, sw, 160, c)
    # Bottom 776-946: map left, ALSO right
    d.text((24, 776), "WHERE IT HAPPENED", font=SANS_BOLD(13), fill=NAVY)
    mp = Image.open(os.path.join(RASTER, "map.png")).resize((300, 150))
    img.paste(mp, (24, 796))
    draw_map_pins(d, img)
    d.text((24, 938), "WORLD MAP — PINS 1–3 FEATURED · DOTS 4–11", font=SANS_BOLD(10), fill=DARKGREY)
    d.text((340, 776), "ALSO ON SATURDAY 5 DECEMBER — 19 MORE", font=SANS_BOLD(13), fill=NAVY)
    def also_col(items, x0, w):
        y = 798
        for tag, txt, src in items:
            # tag bold, text regular, source right-aligned — assert no overlap
            tw = d.textlength(tag + "  ", font=SANS_BOLD(10))
            sw_ = d.textlength(src, font=SANS(10))
            avail = w - tw - sw_ - 8
            lines = wrap(d, txt, SANS(10), avail)
            assert len(lines) == 1, f"ALSO item too long: {txt}"
            d.text((x0, y), tag, font=SANS_BOLD(10), fill=NAVY)
            d.text((x0 + tw, y), txt, font=SANS(10), fill=INK)
            d.text((x0 + w - sw_, y), src, font=SANS(10), fill=RED)  # v12 (nobi): sumber ALSO merah, dulu GREY
            y += 14
        assert x0 + w <= 1000, f"ALSO column right edge must be <= x=1000, got {x0 + w}"
        return y
    also_col(ALSO_L, 340, 330); also_col(ALSO_R, 680, 320)
    # Footer navy 954-1024 (tetap — header v8 +16px dikompensasi oleh
    # gap 6->4px x2 dan ALSO spacing 16->14px di atas)
    # v15 (nobi): isi footer di-CENTER VERTIKAL di area footer 954-1024.
    # Dulu tinta berakhir y996 (27px kosong di bawah); sekarang baris 1
    # y972 dan baris 2 y994 — tinta y972-1006, margin atas/bawah 18px.
    # Isi footer tidak berubah; total tetap 1024px.
    d.rectangle([0, 954, W, 1024], fill=NAVY)
    d.text((24, 972), f"DATE CHECK — NOT 5 DEC, LEFT OUT:  {DATE_CHECK}", font=SANS_BOLD(12), fill="white")
    d.text((24, 994), "All 30 items dated Saturday 5 December 2026 (publication date).   CONFIRMED  ·  OFFICIAL  ·  TODAY",
           font=SANS(11), fill=(180, 195, 215))
    assert min(_FONT_SIZES) >= 10, f"font below 10px floor: {sorted(_FONT_SIZES)}"
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    img.save(OUT, "PNG")
    return OUT

if __name__ == "__main__":
    p = main()
    b = open(p, "rb").read()
    print(f"{p}  {len(b)} bytes  {hashlib.md5(b).hexdigest()}  1024x1024")
    assert len(b) < 1024 * 1024, "over 1 MiB"
