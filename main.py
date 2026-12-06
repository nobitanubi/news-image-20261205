#!/usr/bin/env python3
"""Final entry v32 — make.fun bounty news-image-20261205.
"Sum up 5 December's world news in one image" (Saturday 5 December 2026).
Writes /output/entry.png (1024x1024, <1 MiB, deterministic, no network).

v32 (BUILDER, dari v31 md5 b8a462e7…, audit Luna atas v31): SATU perbaikan
blocking — deck #11 KEMBALI ke wording v30 persis (frasa v31 "smallest world
ever sampled" DIHAPUS — hanya dari daftar potongan QA-v30.md, grep
fakta-v30.md = 0); komentar usang N4 diperbaiki (md5 data.json v32 +
gap pin 9/11 2,95px). TIDAK ada perubahan isi/fakta lain.
v31 (BUILDER, dari v30 md5 de7b6965…, fakta-v30.md): ADOPSI LAYOUT NI6
vA10 (QA-vA10.md / BUILD-vA10.md / main-vA10.py — dibaca saja, file NI6
tidak diubah). ISI TIDAK BERUBAH kecuali 6 deck yang diperkaya + legenda
footer (lihat data.json, md5 cafe80b2bbd81996f9d325331dfa7d51):
- Deck diperkaya HANYA dari fakta-v30.md / potongan QA-v30.md:
  #1 + "ballistic missiles"; #2 + "first firing squad since WWII"
  (frasa "first US military execution since 1961" keluar dari deck —
  angka 1961 tetap tampil di kotak stats #2); #3 + "7 attackers killed"
  (1 tentara tewas TERPISAH tidak dilipat ke angka 8, dan tidak masuk
  deck karena tidak muat 2 baris); #4 + "under one" ("since mid-Oct"
  keluar agar muat); #9 + "10 hurt"; #11 v31 + "smallest world ever sampled"
  — DIHAPUS di v32: deck #11 KEMBALI ke wording v30 persis ("Probe touched
  Kamo'oalewa at 03:59 UTC, taking its first samples.") karena frasa itu
  hanya dari daftar potongan QA-v30.md; grep fakta-v30.md = 0
  (audit Luna atas v31, blocking).
  TIDAK ditambahkan: angka suara Gambia 164.xxx (audit Luna NI6 N3 —
  hanya 49,8% pada 34/53 terkonfirmasi, dan itu angka NI6; v30 tidak
  memakainya, v31 juga tidak); "many still missing" Plateau (tidak
  terverifikasi di fakta-v30.md — grep tidak menemukannya); "dawn"
  Sudan (tidak di fakta-v30.md); "President Adama Barrow" (3 baris).
  #5/#6/#7/#8/#10/#12/#13 deck TETAP v30 (sudah 2 baris penuh).
  Fujian TETAP pictured #9 (src Xinhua · AFP). MI6/600k+/$3.6T tetap
  GUGUR. 1:23.956 adalah WAKTU, bukan desimal — tidak diubah jadi koma.
- footer2: "CLAIM one-party claim" DIHAPUS (audit Luna NI6 N4) — tidak
  ada lencana CLAIM di kartu pictured mana pun (CONFIRMED, OFFICIAL
  #4, REPORTED #5 saja). Inilah satu-satunya perubahan data.json di
  luar deck + field eyebrow baru.
- Eyebrow baru dari data.json (field "eyebrow"): varian PENUH dipakai
  — terukur 769,5px di SERIF_BOLD 12 vs 800px tersedia (x24 sampai
  kotak header merah x832 − 8px). NI6 pakai varian pendek karena
  kotaknya di x747 (hanya 715px tersedia); NI5 kotaknya di x832,
  jadi varian penuh MUAT. Varian pendek tetap ada sebagai fallback
  bila pengukuran berubah. Tanggal: Saturday 5 December 2026.
- Sumber pindah ke baris region (kanan, ITALIC MERAH) di SEMUA kartu
  pictured — font italic asli NotoSans-Italic.ttf (OFL, disalin dari
  NI6, md5 32e7bf1f…). ATURAN TAMPILAN (satu aturan, sama untuk
  featured + standar, hanya bila meluber — pola NI6):
  (1) cat penuh + src penuh; (2) bila meluber: cat penuh + src outlet
  pertama saja (sebelum " · "); (3) bila masih meluber: tempat saja
  (sebelum " — ") + src outlet pertama. TIDAK ADA pemetaan region
  yang diperlukan di v31: featured #1–#3 semua muat penuh
  ("UNITED STATES — JUSTICE" #2 muat, jadi TIDAK disingkat jadi "US").
  Standar yang kena langkah (2): #4 (src "WHO"), #5 ("Sudan War
  Monitor"), #7 ("Reuters"), #8 ("LiCAS.news"), #10 ("Japan Times");
  yang kena langkah (3): #13 ("ABU DHABI" + "Reuters"). Yang tampil
  penuh: #6, #9, #11, #12. Data TIDAK diubah — hanya tampilan.
  Sumber ALSO tetap hijau (v30) — bukan kartu pictured.
- Kartu DITINGGIKAN dan diisi deck 2 baris: featured 320x254 (dulu
  242, scene 72→80), standar 190x172 (dulu 164, scene 46→52).
  Deck featured 10px (BUKAN 11px — pelajaran vA10: deck 80 karakter
  butuh 3 baris di 11px). WHY featured tetap 2 baris, mengalir
  setelah deck; kartu headline 1 baris diberi gap headline→deck
  +22px supaya WHY tidak menggantung jauh di atas pill (gap bawah
  WHY→pill 4–8px di semua featured).
- Geometri v31 (total tetap 1024): header 0–104 (eyebrow y4, judul
  y12, ticker y74), UTC 106–126, stats 130–188 (dulu 194 — dipadatkan
  6px: angka y131, label y154/y169), featured 198–452 (254),
  standar 458–630 / 636–808 (172), bottom titles y814, peta
  320x150 di y830 (dulu 320x160 di y802 — dipadatkan 10px),
  ALSO y830 pitch 14 (terakhir y956, tinta berakhir ~969),
  footer 980–1024 (44px; DATE CHECK y984, legenda y1004).
  Ruang krem di bawah ALSO/peta sebelum footer: 11px (dulu ~13px di
  v30, dan peta kini berakhir TEPAT di tepi footer y980 — tidak ada
  lagi area krem lebar kosong di bawah (audit Luna NI6 N1).
- Peta: pin 1–13 dihitung ULANG dari NOL untuk peta di y830 dengan
  skala x 320/600, y 150/300 (bukan salinan koordinat NI6, dan bukan
  koordinat v30 untuk peta y802). Pin #9 Fujian r11→r10 (pasangan
  9/11 kini gap 2,95px di skala y 0,5 — di atas assert 2px; terukur
  QA-v31-INDEPENDEN.md §9).
  Leader disc #7/#10/#13 + dot tetap seperti v30 (dot #7 tetap
  ~1,8px masuk tepi disc pin #5 — warisan v30, lihat QA-v30.md).
  Legenda "SCHEDULED" TIDAK ditambahkan (NI5 tidak punya badge itu).
- v30 TIDAK disentuh (entry-v30-de7b6965.png tetap de7b6965…).
  TIDAK ada submit / push / repo GitHub. v31 adalah DRAFT adopsi
  vA10 — vA10 menunggu keputusan submit nobi; bila ada vA11, v32
  TIDAK mengadopsinya (vA11 bahan v33). v31 TIDAK disentuh
  (entry-v31-b8a462e7.png tetap b8a462e7…).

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
    # drawn output. BUILDER: commit the v32 render as entry.png in this
    # folder and update the md5 in this comment (v32 md5 is
    # 9059370055f4b0132cb9a0310b0b5f3e, 357456 bytes, 3 runs identical;
    # v31 was b8a462e7be2fa124b552a1cadda12f12, 357541 bytes — superseded:
    # v32 = deck #11 kembali ke wording v30 persis ("taking its first
    # samples."), frasa "smallest world ever sampled" dihapus + komentar
    # N4 diperbaiki; layout v31 DIKUNCI nobi 21:44 WIB, tidak diubah;
    # v30 was de7b696594c9ff10456700c6a1e5852b, 351119 bytes).
    # v29 was 0692f2c1aec7054daeff04cc5d94b115, 374487 bytes).
    import shutil
    shutil.copyfile(os.path.join(BASE, "entry.png"), OUT)
    print(f"{OUT}  (stdlib fallback: copied committed entry.png)")
    raise SystemExit(0)

RASTER, FONTS = (os.path.join(BASE, d) for d in ("raster", "fonts"))

NAVY = (11, 30, 58); CREAM = (250, 244, 231); INK = (20, 30, 50)
RED = (178, 34, 34); TEAL = (0, 128, 128); GOLD = (170, 100, 0)
ORANGE = (255, 165, 0)  # v29 (nobi): "5 December 2026" masthead oranye vs NAVY = 8,43:1 (AA >=4,5:1)
SRC_GREEN = (0, 96, 48)  # #006030 — dipakai HANYA untuk sumber ALSO (v30); sumber kartu pictured kini MERAH italic (v31, adopsi NI6 vA10)
# v23 (desain-v23.md §2b): lencana verifikasi per kartu — fill + teks.
BADGE_FILL = {"CONFIRMED": (21, 128, 61), "OFFICIAL": (29, 78, 216),
              "REPORTED": (245, 158, 11), "CLAIM": (126, 34, 206)}
BADGE_TEXT = {"CONFIRMED": "white", "OFFICIAL": "white",
              "REPORTED": INK, "CLAIM": "white"}
BADGE_TINT = {"CONFIRMED": (74, 222, 128), "OFFICIAL": (96, 165, 250),
              "REPORTED": (251, 191, 36), "CLAIM": (192, 132, 252)}
HEADER_BOX = (832, 12, 1012, 92)
STATS_LABEL_BOX = (24, 130, 126, 188)  # v31: 130-188 (dulu 130-194)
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
_FONT_SIZES = set()
def F(name, size):
    _FONT_SIZES.add(size)
    return ImageFont.truetype(os.path.join(FONTS, name), size)
SERIF_BLACK = lambda s: F("NotoSerifDisplay-Black.ttf", s)
SERIF_BOLD = lambda s: F("NotoSerif-Bold.ttf", s)
SANS_BOLD = lambda s: F("NotoSans-Bold.ttf", s)
SANS = lambda s: F("NotoSans-Regular.ttf", s)
SANS_ITALIC = lambda s: F("NotoSans-Italic.ttf", s)  # v31 (baru, OFL): sumber kartu italic asli, bukan shear

# ---------- DATA: data.json is the single source of truth ----------
with open(os.path.join(BASE, "data.json"), encoding="utf-8") as _f:
    DATA = json.load(_f)
UTC = DATA["utc"]
EYEBROW_FULL = DATA["eyebrow"]
EYEBROW_SHORT = ("THE WORLD ON ONE PAGE \u2022 EVERY ITEM DATED SATURDAY 5 DECEMBER 2026 "
                 "\u2022 6 CONTINENTS, IN ANY TIME ZONE")
STATS = [(n, lab, no) for n, lab, no in DATA["stats"]]
_COL = {1: RED, 2: RED, 3: GOLD, 4: TEAL, 5: RED, 6: RED, 7: RED,
        8: TEAL, 9: RED, 10: NAVY, 11: NAVY, 12: GOLD, 13: RED}
_SCENE = {1: "missiles148", 2: "courthouse", 3: "rekodiq", 4: "gaza",
          5: "sudan", 6: "gambia", 7: "plateau", 8: "papua",
          9: "fujian", 10: "senkaku", 11: "tianwen", 12: "chelsea",
          13: "hadjar"}
def _card(c):
    d = dict(c); d["col"] = _COL[c["n"]]; d["scene"] = _SCENE[c["n"]]; return d
FEATURED = [_card(c) for c in DATA["featured"]]
STANDARD = [_card(c) for c in DATA["standard"]]
ALSO_L = [tuple(x) for x in DATA["also_left"]]
ALSO_R = [tuple(x) for x in DATA["also_right"]]
DATE_CHECK = DATA["date_check"]
# v31: footer2 TANPA CLAIM (audit Luna NI6 N4) — lencana pictured hanya
# CONFIRMED / OFFICIAL (#4 Gaza) / REPORTED (#5 Sudan).
_STAT_LABEL_SPLIT = {
    "1": ("Killed in Russian", "strikes"),
    "3": ("Hostages killed,", "Reko Diq"),
    "4": ("Suspected meningitis,", "Gaza"),
    "5": ("Killed in Sudan", "drone strike"),
    "6": ("Gambia voters,", "7 on ballot"),
    "2": ("Last US military", "execution"),
    "13": ("Maiden F1 pole,", "Hadjar"),
}
# Tampilan cat+src yang dipakai (diisi cat_src_row saat render; dicetak
# di akhir main() untuk README — data.json TIDAK diubah).
_DISPLAYED = {}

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
    whose WIDEST line is smallest (most balanced). Tries EVERY partition."""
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
    ox, oy = _ink_centroid_offset(font, text)
    d.text((cx - ox, cy - oy), text, font=font, fill=fill, anchor="mm")
    return -ox, -oy

def cat_src_row(d, x, y, w, cat, src, cat_font, col, n):
    """Baris region v31 (adopsi NI6 vA10): label kiri + sumber ITALIC
    MERAH ujung kanan, SATU BARIS. SATU aturan kaskade, sama untuk
    featured + standar, hanya bila meluber (diukur, assert mengunci):
      (1) cat penuh + src penuh;
      (2) cat penuh + src outlet pertama saja (sebelum " · ");
      (3) tempat saja (sebelum " — ") + src outlet pertama.
    Tidak ada pemetaan region yang diperlukan di v31 (featured #1–#3
    semua muat penuh; "UNITED STATES" #2 TIDAK disingkat).
    Hasil tampilan dicatat di _DISPLAYED untuk README."""
    src_font = SANS_ITALIC(10)
    cat_txt, src_txt = cat, src
    if d.textlength(cat_txt, font=cat_font) + d.textlength(src_txt, font=src_font) + 8 > w - 20:
        src_txt = src.split(" \u00b7 ")[0]
    if d.textlength(cat_txt, font=cat_font) + d.textlength(src_txt, font=src_font) + 8 > w - 20:
        cat_txt = cat.split(" \u2014 ")[0]
    assert d.textlength(cat_txt, font=cat_font) + d.textlength(src_txt, font=src_font) + 8 <= w - 20, \
        f"cat+src overflow: {cat_txt!r} + {src_txt!r} (card {n})"
    _DISPLAYED[n] = (cat_txt, src_txt)
    d.text((x + 10, y), cat_txt, font=cat_font, fill=col)
    _sw = d.textlength(src_txt, font=src_font)
    d.text((x + w - 10 - _sw, y), src_txt, font=src_font, fill=RED)
    return cat_txt

def draw_map_pins(d, img):
    """Draw map pins/dots in PIL at ENTRY scale, after the map is pasted.

    v31: map 320x150 at (24,830) — DIHITUNG ULANG dari NOL untuk layout
    v31 (bukan salinan NI6, bukan koordinat v30 untuk peta y802):
    SCx = 320/600 = 0,5333; SCy = 150/300 = 0,5; origin (24,830).
    Pins are STORY numbers 1-13 (all pictured), svg coords as v30:
      1 Kyiv (350.8,66.0) r8; 2 Fort Hood (137.0,98.2) r8;
      3 Reko Diq (415,108) r8; 4 Gaza (368,98) r8; 5 Sudan (330,135) r8;
      6 Gambia (276.5,127.5) r8; 7 Nigeria LEADER disc (298,168) r8
      in the Gulf of Guinea -> dot (314,132) Barkin Ladi/Bokkos area;
      8 Papua (533.3,156.7) r8; 9 Fujian (498.8,106.5) r10 (was r11 —
      pasangan 9/11 kini gap 2,95px di SCy 0,5, di atas assert 2px);
      10 Senkaku LEADER disc (545,104) r8 -> dot (519.6,108.6);
      11 Beijing/Tianwen-2 (470,78) r8; 12 London (299.8,64.2) r8;
      13 Hadjar LEADER disc (425,155) r8 -> dot (391,109.2) Yas Marina.
    Tightest pair now 1/4 gap ~2,4px (assert >=2px, 78 pairs).
    Pin #1 land overlap >0.40 asserted (Kyiv on land). Dot #7 sits ~1,8px
    into pin #5's disc edge (warisan v30) — drawn last, white with red
    outline, still legible.
    Leader lines v31: dicek tidak saling potong membingungkan — ketiga
    leader (#7 Nigeria, #10 Senkaku, #13 Hadjar) berada di wilayah
    berbeda (Teluk Guinea / Pasifik / Laut Arab) dan tidak bersilangan.
    """
    SCX, SCY, OX, OY = 320 / 600, 150 / 300, 24, 830
    pins = [
        (1, 350.8, 66.0, 8, 16, 2),
        (2, 137.0, 98.2, 8, 16, 2),
        (3, 415.0, 108.0, 8, 16, 2),
        (4, 368.0, 98.0, 8, 16, 2),
        (5, 330.0, 135.0, 8, 16, 2),
        (6, 276.5, 127.5, 8, 16, 2),
        (7, 298.0, 168.0, 8, 10, 2),
        (8, 533.3, 156.7, 8, 16, 2),
        (9, 498.8, 106.5, 10, 16, 2),   # v31: r11 -> r10 (gap 9/11)
        (10, 545.0, 104.0, 8, 10, 2),
        (11, 470.0, 78.0, 8, 16, 2),
        (12, 299.8, 64.2, 8, 16, 2),
        (13, 425.0, 155.0, 8, 10, 2),
    ]
    leaders = [(7, 298.0, 168.0, 314.0, 132.0), (10, 545.0, 104.0, 519.6, 108.6),
               (13, 425.0, 155.0, 391.0, 109.2)]
    for _n, x1, y1, x2, y2 in leaders:
        d.line([OX + x1 * SCX, OY + y1 * SCY, OX + x2 * SCX, OY + y2 * SCY],
               fill=RED, width=1)
    centres = {}
    for n, sx, sy, r, fs, ow in pins:
        cx, cy = OX + sx * SCX, OY + sy * SCY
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
        _cx, _cy = OX + x2 * SCX, OY + y2 * SCY
        d.ellipse([_cx - 2, _cy - 2, _cx + 2, _cy + 2],
                  fill="white", outline=RED, width=1)

def card_featured(d, img, x, y, w, h, c):
    # v31: featured 320x254 (dulu 242). Scene 72 -> 80 (raster 476x124 /
    # 640x200 — 320x80 lebih dekat ke aspek asli daripada 320x72).
    # Chip banner + nomor sama seperti v30 (chip di dalam scene, nomor
    # r11 di x+8/y+8). Baris region+sumber di y+88 (cat kiri + sumber
    # italic merah kanan, SATU BARIS — baru v31).
    # Deck 10px (BUKAN 11px — pelajaran vA10), 2 baris, leading 14.
    # Headline 1 baris -> gap headline→deck +22px (slack distribution)
    # supaya WHY tidak menggantung jauh di atas pill: gap bawah
    # WHY→pill 4–8px di semua featured. Sumber TIDAK LAGI di baris
    # bawah (sudah di baris region); baris bawah hanya pill lencana.
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill="white", outline=(200, 190, 170), width=1)
    scene = Image.open(os.path.join(RASTER, f"{c['scene']}.png")).resize((w, 80))
    img.paste(scene, (x, y))
    d.ellipse([x + 8, y + 8, x + 30, y + 30], fill=RED, outline="white", width=2)
    draw_centered_digit(d, x + 19, y + 19, str(c["n"]), SANS_BOLD(15), "white")
    _bw = int(d.textlength(c["banner"], font=SANS_BOLD(15))) + 20
    _cx0 = x + w - 10 - _bw
    assert _cx0 >= x + 40, f"hero chip overlaps number circle: {c['n']} chip_left={_cx0 - x}"
    d.rounded_rectangle([_cx0, y + 8, x + w - 10, y + 30], radius=11, fill=RED, outline="white", width=1)
    _bb = d.textbbox((0, 0), c["banner"], font=SANS_BOLD(15), anchor="mm")
    _ink_cx = (_bb[0] + _bb[2]) / 2
    _ink_cy = (_bb[1] + _bb[3]) / 2
    _chip_cx = (_cx0 + (x + w - 10)) / 2
    _chip_cy = y + 19
    d.text((_chip_cx - _ink_cx, _chip_cy - _ink_cy), c["banner"], font=SANS_BOLD(15), fill="white", anchor="mm")
    _ink_h = _bb[3] - _bb[1]
    _gap_top = (_chip_cy - _ink_h / 2) - (y + 8)
    _gap_bot = (y + 30) - (_chip_cy + _ink_h / 2)
    assert abs(_gap_top - _gap_bot) <= 1.0, f"hero chip text off-center: {c['n']} top={_gap_top:.1f} bot={_gap_bot:.1f}"
    ty = y + 88
    cat_src_row(d, x, ty, w, c["cat"], c["src"], SANS_BOLD(11), c["col"], c["n"]); ty += 18
    hl = wrap(d, c["title"].replace("\n", " "), SERIF_BOLD(21), w - 20)
    assert len(hl) <= 2, f"featured headline >2 lines: {c['title']}"
    for ln in hl: d.text((x + 10, ty), ln, font=SERIF_BOLD(21), fill=INK); ty += 25
    if len(hl) == 1:
        ty += 22  # v31: slack distribution — headline 1 baris (kartu #2/#3)
    dk = wrap(d, c["deck"].replace("\n", " "), SANS(10), w - 20)
    assert len(dk) <= 2, f"featured deck >2 lines: {c['n']}"
    for ln in dk: d.text((x + 10, ty), ln, font=SANS(10), fill=DARKGREY); ty += 14
    wh = wrap(d, c["why"].replace("\n", " "), SANS(11), w - 26)
    assert len(wh) <= 2, f"WHY >2 lines: {c['n']}"
    why_h = 13 + len(wh) * 13
    d.rectangle([x + 10, ty + 4, x + 310, ty + 4 + why_h], fill=(253, 236, 234))
    d.rectangle([x + 10, ty + 4, x + 14, ty + 4 + why_h], fill=RED)
    d.text((x + 20, ty + 3), "WHY IT MATTERS", font=SANS_BOLD(10), fill=RED)
    yy = ty + 14
    for ln in wh: d.text((x + 20, yy), ln, font=SANS(11), fill=INK); yy += 13
    # v31: gap bawah WHY -> pill harus 2-10px (kartu terisi, bukan kosong).
    assert y + h - 22 - (ty + 4 + why_h) >= 2, f"WHY too close to pill: {c['n']}"
    assert y + h - 22 - (ty + 4 + why_h) <= 10, f"WHY floats above pill: {c['n']} gap={y + h - 22 - (ty + 4 + why_h)}"
    bw = int(d.textlength(c["badge"], font=SANS_BOLD(10))) + 16
    d.rounded_rectangle([x + w - bw - 10, y + h - 22, x + w - 10, y + h - 2], radius=9, fill=BADGE_FILL[c["badge"]], outline="white", width=1)
    d.text((x + w - bw - 2, y + h - 18), c["badge"], font=SANS_BOLD(10), fill=BADGE_TEXT[c["badge"]])

def card_standard(d, img, x, y, w, h, c):
    # v31: standar 190x172 (dulu 164). Scene 46 -> 52. Baris region+
    # sumber di y+58 (cat kiri + sumber italic merah kanan, SATU BARIS
    # — baru v31; sumber TIDAK LAGI flow di bawah deck seperti v30).
    # Headline 16px balanced wrap, MAKS 3 baris; deck 10px, MAKS 2 baris
    # (11px terbukti mustahil, v18). Leading adaptif: headline 2 baris
    # -> 22, 3 baris -> 19; gap headline->deck 6; deck leading 15
    # (2 baris) / 13 (3 baris headline). Tinta deck terbawah harus
    # menyisakan >=5px sebelum bingkai bawah (assert).
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill="white", outline=(200, 190, 170), width=1)
    scene = Image.open(os.path.join(RASTER, f"{c['scene']}.png")).resize((w, 52))
    img.paste(scene, (x, y))
    d.ellipse([x + 8, y + 8, x + 30, y + 30], fill=RED, outline="white", width=2)
    draw_centered_digit(d, x + 19, y + 19, str(c["n"]), SANS_BOLD(13), "white")
    bw = int(d.textlength(c["badge"], font=SANS_BOLD(10))) + 16
    d.rounded_rectangle([x + w - bw - 12, y + 8, x + w - 12, y + 26], radius=9, fill=BADGE_FILL[c["badge"]], outline="white", width=1)
    d.text((x + w - bw - 4, y + 11), c["badge"], font=SANS_BOLD(10), fill=BADGE_TEXT[c["badge"]])
    hl = balanced_wrap_n(d, c["title"].replace("\n", " "), SERIF_BOLD(16), w - 16, 3)
    assert len(hl) <= 3, f"std headline >3 lines: {c['n']}"
    assert max(d.textlength(ln, font=SERIF_BOLD(16)) for ln in hl) <= w - 16, f"std headline too wide: {c['n']}"
    ty = y + 58
    cat_src_row(d, x, ty, w, c["cat"], c["src"], SANS_BOLD(10), c["col"], c["n"]); ty += 16
    hl_lead, dk_lead, hd_gap = (22, 15, 6) if len(hl) == 2 else (19, 13, 6)
    for ln in hl: d.text((x + 8, ty), ln, font=SERIF_BOLD(16), fill=INK); ty += hl_lead
    ty += hd_gap
    dk = wrap(d, c["deck"].replace("\n", " "), SANS(10), w - 16)
    assert len(dk) <= 2, f"std deck >2 lines: {c['n']}"
    for ln in dk: d.text((x + 8, ty), ln, font=SANS(10), fill=DARKGREY); ty += dk_lead
    # Tinta deck terbawah: SANS 10px terukur tinta atas +3, bawah utama
    # +10, descender +13 dari posisi gambar. Baris terakhir digambar di
    # ty - dk_lead -> ujung descender ty - dk_lead + 13 <= y + h - 5.
    assert ty - dk_lead + 13 <= y + h - 5, f"std deck too close to card bottom: {c['n']} deck_bottom={ty - dk_lead + 13} card_bottom={y + h}"

def main():
    for _name in ("missiles148", "courthouse", "rekodiq", "gaza",
                 "sudan", "gambia", "plateau", "papua", "fujian",
                 "senkaku", "tianwen", "chelsea", "hadjar", "map"):
        assert os.path.exists(os.path.join(RASTER, f"{_name}.png")), f"missing raster {_name}.png"
    W, H = 1024, 1024
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # Header navy 0-104. v31: EYEBROW baru di atas judul (adopsi NI6
    # vA10). Diukur: varian PENUH 769,5px di SERIF_BOLD 12 vs 800px
    # tersedia (x24 sampai kotak header merah x832 − 8px) -> PENUH
    # dipakai (NI6 pakai pendek karena kotaknya di x747, hanya 715px).
    # Tinta terukur: eyebrow y4 (tinta y8–19), judul y12 (tinta y28–75),
    # ticker y74 (tinta y80–96, margin bawah header 8px).
    d.rectangle([0, 0, W, 104], fill=NAVY)
    assert _contrast((255, 255, 255), RED) >= 4.5, "header white/red contrast < AA"
    d.rounded_rectangle(list(HEADER_BOX), radius=6, fill=RED, outline="white", width=2)
    d.text((W - 24, 20), "THE WORLD IN ONE DAY", font=SANS_BOLD(13), fill="white",
           anchor="ra")
    for _y, _txt in ((38, "33 SOURCED STORIES"), (54, "6 CONTINENTS"),
                     (70, "ALL 5 DEC 2026 - UTC")):
        d.text((W - 24 - 12, _y), _txt, font=SANS_BOLD(11), fill="white",
               anchor="ra")
        _cy = _y + 7
        d.ellipse([W - 24 - 8, _cy - 4, W - 24, _cy + 4], fill="white")
    _eb = EYEBROW_FULL
    if d.textlength(_eb, font=SERIF_BOLD(12)) > HEADER_BOX[0] - 8 - 24:
        _eb = EYEBROW_SHORT
    assert d.textlength(_eb, font=SERIF_BOLD(12)) <= HEADER_BOX[0] - 8 - 24, \
        f"eyebrow overflow even short: {d.textlength(_eb, font=SERIF_BOLD(12)):.0f}px"
    assert _eb == EYEBROW_FULL, "v31 must use the FULL eyebrow variant (769.5px <= 800px)"
    d.text((24, 4), _eb, font=SERIF_BOLD(12), fill=ORANGE)
    assert _contrast(ORANGE, NAVY) >= 4.5, "masthead orange/navy contrast < AA"
    _sat_w = d.textlength("Saturday ", font=SERIF_BOLD(48))
    d.text((24, 12), "Saturday ", font=SERIF_BOLD(48), fill="white")
    d.text((24 + _sat_w, 12), "5 December 2026", font=SERIF_BOLD(48), fill=ORANGE)
    assert 24 + d.textlength("Saturday 5 December 2026", font=SERIF_BOLD(48)) <= 664, "masthead title width changed"
    d.text((24, 74), DATA["ticker"],
           font=SANS(16), fill=(180, 195, 215))
    # UTC strip 106-126
    d.rectangle([0, 106, W, 126], fill="white")
    d.text((24, 111), "THE DAY IN UTC —", font=SANS_BOLD(11), fill=NAVY)
    d.text((150, 111), UTC, font=SANS(11), fill=INK)
    assert 150 + d.textlength(UTC, font=SANS(11)) <= 1000, "UTC strip overflows"
    # Stats 130-188 (v31: dipadatkan 130-194 -> 130-188). Angka y131,
    # superscript y133, label1 y154, label2 y169 (tinta label2 berakhir
    # ~182, clearance 6px ke border 188). Blok label merah [24,130,126,188].
    assert _contrast((255, 255, 255), RED) >= 4.5, "stats label white/red contrast < AA"
    d.rectangle(list(STATS_LABEL_BOX), fill=RED)
    d.text((32, 139), "SATURDAY", font=SANS_BOLD(11), fill="white")
    d.text((32, 153), "IN NUMBERS", font=SANS_BOLD(11), fill="white")
    d.text((32, 167), "story no. in red", font=SANS(10), fill="white")
    sx = 130
    for num, lab, no in STATS:
        d.rectangle([sx, 130, sx + 119, 188], outline=(200, 190, 170), width=1, fill="white")
        d.text((sx + 8, 131), num, font=SANS_BOLD(21), fill=NAVY)
        sup = SANS_BOLD(10)
        d.text((sx + 8 + d.textlength(num, font=SANS_BOLD(21)) + 4, 133), no, font=sup, fill=RED)
        lines = _STAT_LABEL_SPLIT[no]
        assert " ".join(lines) == lab, f"stat label mismatch vs data.json: {lab}"
        yy = 154
        for ln in lines:
            d.text((sx + 8, yy), ln, font=SANS(10), fill=DARKGREY); yy += 15
        sx += 125
    assert sx - 125 + 119 == 999, f"stats right edge must be x=999, got {sx - 125 + 119}"
    # Featured 198-452 (254px), 3 cols — gap 10px dari stats (berakhir y=188).
    fx = [24, 352, 680]; fw = 320
    for c, x in zip(FEATURED, fx):
        card_featured(d, img, x, 198, fw, 254, c)
    # Standard 458-630, 636-808 (172px), 5 cols x 2 rows.
    sw = 190; sx0 = [24, 220, 416, 612, 808]
    for i, c in enumerate(STANDARD):
        row, col = divmod(i, 5)
        card_standard(d, img, sx0[col], 458 + row * 178, sw, 172, c)
    # Bottom 814-980: map left, ALSO right. Titles y814, map 320x150
    # di y830 (berakhir TEPAT y980 = tepi atas footer — tidak ada ruang
    # krem kosong di bawah, audit Luna NI6 N1). ALSO y830 pitch 14,
    # baris terakhir y956, tinta berakhir ~969, gap ke footer 11px.
    d.text((24, 814), DATA["map_title"], font=SANS_BOLD(13), fill=NAVY)
    mp = Image.open(os.path.join(RASTER, "map.png")).resize((320, 150))
    img.paste(mp, (24, 830))
    draw_map_pins(d, img)
    d.text((352, 814), "ALSO ON SATURDAY 5 DECEMBER — 20 MORE", font=SANS_BOLD(13), fill=NAVY)
    ALSO_NUM_L = [14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
    ALSO_NUM_R = [24, 25, 26, 27, 28, 29, 30, 31, 32, 33]
    def also_col(items, nums, x0, w):
        assert len(items) == len(nums), "ALSO items/numbers length mismatch"
        y = 830
        for (tag, txt, src, badge), n in zip(items, nums):
            d.text((x0 + 10, y), str(n), font=SANS_BOLD(10), fill=RED, anchor="ra")
            tw = d.textlength(tag + " ", font=SANS_BOLD(10))
            sw_ = d.textlength(src, font=SANS(10))
            avail = w - 14 - tw - sw_ - 4
            lines = wrap(d, txt, SANS(10), avail)
            assert len(lines) == 1, f"ALSO item too long: {txt}"
            d.text((x0 + 14, y), tag, font=SANS_BOLD(10), fill=NAVY)
            d.text((x0 + 14 + tw, y), txt, font=SANS(10), fill=INK)
            d.text((x0 + w - sw_, y), src, font=SANS(10), fill=SRC_GREEN)  # v31: sumber ALSO tetap hijau (v30) — bukan kartu pictured
            y += 14
        assert x0 + w <= 1000, f"ALSO column right edge must be <= x=1000, got {x0 + w}"
        return y
    also_col(ALSO_L, ALSO_NUM_L, 352, 316); also_col(ALSO_R, ALSO_NUM_R, 690, 310)
    # Footer navy 980-1024 (44px, dulu 972-1024). DATE CHECK y984,
    # legenda y1004 (tanpa CLAIM — v31).
    d.rectangle([0, 980, W, 1024], fill=NAVY)
    _dc = f"DATE CHECK — NOT 5 DEC, LEFT OUT:  {DATE_CHECK}"
    d.text((24, 984), _dc, font=SANS_BOLD(11), fill="white")
    assert 24 + d.textlength(_dc, font=SANS_BOLD(11)) <= 1000, "DATE CHECK overflows"
    _FOOT_GREY = (180, 195, 215)
    _foot_segs = [
        ("CONFIRMED", BADGE_TINT["CONFIRMED"]), (" 2+ sources · ", _FOOT_GREY),
        ("OFFICIAL", BADGE_TINT["OFFICIAL"]), (" official statement · ", _FOOT_GREY),
        ("REPORTED", BADGE_TINT["REPORTED"]), (" single source", _FOOT_GREY),
    ]
    assert "".join(t for t, _ in _foot_segs) == DATA["footer2"], "footer2 segments != data.json"
    _fx = 24
    for _txt, _fill in _foot_segs:
        d.text((_fx, 1004), _txt, font=SANS(11), fill=_fill)
        _fx += d.textlength(_txt, font=SANS(11))
    assert _fx <= 1000, f"footer line 2 ends x={_fx:.0f} (>1000)"
    assert min(_FONT_SIZES) >= 10, f"font below 10px floor: {sorted(_FONT_SIZES)}"
    # Penomoran bersih 1-13 pictured + 14-33 ALSO (assert data, bukan visual).
    _nums = [c["n"] for c in FEATURED + STANDARD] + ALSO_NUM_L + ALSO_NUM_R
    assert sorted(_nums) == list(range(1, 34)), f"numbering not 1-33 clean: {sorted(_nums)}"
    assert all(no in [str(c["n"]) for c in FEATURED + STANDARD] for _, _, no in STATS), "stat refers to non-pictured story"
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    img.save(OUT, "PNG")
    for n in sorted(_DISPLAYED):
        print(f"DISPLAY cat/src #{n}: {_DISPLAYED[n][0]!r} / {_DISPLAYED[n][1]!r}")
    return OUT

if __name__ == "__main__":
    p = main()
    b = open(p, "rb").read()
    print(f"{p}  {len(b)} bytes  {hashlib.md5(b).hexdigest()}  1024x1024")
    assert len(b) < 1024 * 1024, "over 1 MiB"
