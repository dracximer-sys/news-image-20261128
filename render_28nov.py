#!/usr/bin/env python3
"""Render the 28 November 2026 news-image front page (1024x1024).

Build-time only. The graded program is main.py (stdlib only).
Written by hand for the make.fun bounty news-image-20261128.
"""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "entry.png")

W, H = 1024, 1024
MARGIN = 24
PAPER = (251, 248, 241)
INK = (17, 17, 17)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
SEA = (214, 228, 240)
LAND = (232, 224, 204)
GREY = (90, 90, 90)
LINE = (210, 205, 195)

FONT_DIR = "/usr/share/fonts/truetype/liberation"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, width, fill=INK, leading=None):
    lines = wrap(draw, text, fnt, width)
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def centre_crop(img, tw, th):
    """Centre-crop an image to the target aspect, then resize."""
    iw, ih = img.size
    target = tw / th
    if iw / ih > target:
        nw = int(ih * target)
        x0 = (iw - nw) // 2
        img = img.crop((x0, 0, x0 + nw, ih))
    else:
        nh = int(iw / target)
        y0 = (ih - nh) // 2
        img = img.crop((0, y0, iw, y0 + nh))
    return img.resize((tw, th), Image.LANCZOS)


# ---------------------------------------------------------------- data
TOP = [
    {
        "num": 1,
        "kicker": "AFGHANISTAN",
        "head": "Blast beside Afghan school kills 10, most of them students",
        "dek": "An explosives depot blew up beside a school in Kunar; about 110 wounded.",
        "photo": "asadabad.jpg",
    },
    {
        "num": 2,
        "kicker": "UKRAINE",
        "head": "Russia says it downed 1,246 Ukrainian drones in one night",
        "dek": "Nine civilians killed in Ukraine; Kyiv proposes a Black Sea ceasefire.",
        "photo": "kyiv.jpg",
    },
    {
        "num": 3,
        "kicker": "TAIWAN",
        "head": "Taiwan votes: opposition holds Taipei as ruling party gains",
        "dek": "KMT keeps Taipei and New Taipei; China sends 33 warplanes around the island.",
        "photo": "taipei101.jpg",
    },
    {
        "num": 4,
        "kicker": "AUSTRALIA",
        "head": "Labor loses Victoria after 12 years",
        "dek": "Jess Wilson to become the first woman to win the premiership at an election.",
        "photo": None,
    },
    {
        "num": 5,
        "kicker": "MYANMAR",
        "head": "Airstrike on wedding venue kills about 20",
        "dek": "Witnesses say children were among the dead in the civil-war strike.",
        "photo": None,
    },
]

# lon, lat, label — pins on the map (all >= 9 px apart by construction)
PINS = [
    (70.9, 34.9, "Kunar blast"),
    (30.5, 50.4, "Kyiv drones"),
    (121.5, 25.0, "Taiwan votes"),
    (145.0, -37.8, "Victoria election"),
    (96.0, 21.0, "Myanmar strike"),
    (34.5, 31.5, "Gaza MSF deaths"),
    (46.7, 24.6, "Riyadh missile"),
    (4.35, 50.8, "EU budget fails"),
    (-3.7, 40.4, "Spain votes"),
    (13.4, 52.5, "Germany budget"),
    (40.1, -3.2, "Kenya cult verdict"),
]

NUMBERS = [
    ("1,246", "drones Russia says it downed"),
    ("10", "killed in the Kunar school blast"),
    ("EUR 556bn", "Germany's 2027 budget passed"),
    ("$3,650", "gold an ounce, up 3.23%"),
    ("$59,818", "Bitcoin, down 1.56%"),
    ("114.81", "Malinin's world-record skate"),
]

REST = [
    "US disables ship breaching Iran blockade",
    "Israeli strike kills 2 MSF guards in Gaza",
    "Houthi missile at Riyadh intercepted",
    "Iran drone kills 2 Italians in Kuwait",
    "EU leaders fail to agree 2028-34 budget",
    "Germany's defence spending biggest since Cold War",
    "UK energy bills to rise 26% in January",
    "UK pensions dept confirms cyber-attack",
    "S&P cuts France outlook to negative",
    "Spain votes Sunday in snap election",
    "8 dead on migrant boat near Canary Islands",
    "Tanker with 7,000t diesel capsizes off Ibiza",
    "Student protests turn violent in Tirana",
    "Estonia to close Russia border on 1 Dec",
    "Turkey detains 9 in Halk TV probe",
    "Netanyahu offers rotating premiership",
    "Zelensky: Trump-Putin friendship 'strange'",
    "Putin unveils new nuclear submarine",
    "Argentina bans central bank money-printing",
    "Lula picks banker Trabuco as finance chief",
    "Venezuela to repeal opposition ban law",
    "Canada court upholds Quebec symbols ban",
    "India revives seats bill, freeze to 2051",
    "Kenya cult leader guilty over 123 deaths",
    "Uganda starts Africa's first mRNA Ebola trial",
    "UN: hunger to deepen in 16 countries",
    "Peru army helicopter crash kills 8",
    "El Nino floods hit Peru and Ecuador",
    "Wall Street rebounds; S&P 500 +1.6%",
    "Gold $3,650; silver +7.92%; Bitcoin $59,818",
    "Norse Atlantic files for bankruptcy",
    "BepiColombo reaches Mercury after glitch",
    "Black hole jet imaged in extreme detail",
    "Malinin sets short program world record",
    "US women 8-0 El Salvador; World Cup 2027",
    "Steelers rout Broncos 27-5",
    "Man Utd 0-4 Brentford; Pochettino debut ruined",
    "Ipswich 2-2 Aston Villa; Leeds 3-0 Coventry",
    "N. Korea hackers launder $6.3bn crypto haul",
]

# Simplified continent outlines (lon, lat) — stylised, hand-drawn.
CONTINENTS = [
    # North America
    [(-168, 66), (-150, 70), (-130, 71), (-110, 73), (-95, 80), (-85, 70),
     (-75, 73), (-65, 60), (-55, 52), (-60, 47), (-70, 44), (-76, 39),
     (-80, 32), (-81, 26), (-87, 21), (-95, 19), (-97, 16), (-92, 15),
     (-86, 13), (-83, 9), (-79, 9), (-83, 15), (-90, 14), (-97, 16),
     (-105, 20), (-110, 23), (-114, 28), (-120, 34), (-125, 40),
     (-124, 48), (-130, 55), (-140, 60), (-155, 58), (-165, 60)],
    # South America
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -52),
     (-68, -55), (-65, -55), (-68, -50), (-65, -45), (-62, -41),
     (-58, -35), (-52, -33), (-48, -28), (-41, -23), (-35, -9),
     (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-55, 5), (-60, 8),
     (-68, 11), (-72, 12), (-76, 10)],
    # Africa
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
     (-13, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (9, -1),
     (12, -5), (13, -10), (12, -17), (15, -27), (18, -33), (20, -35),
     (26, -34), (32, -29), (35, -24), (40, -16), (40, -10), (42, -4),
     (46, -1), (51, 2), (51, 11), (44, 11), (40, 15), (38, 18),
     (37, 22), (34, 27), (32, 31), (25, 32), (19, 33), (11, 34),
     (10, 37), (5, 37), (-1, 35)],
    # Eurasia
    [(-9, 43), (-9, 37), (-6, 36), (0, 38), (3, 42), (7, 44), (10, 44),
     (12, 42), (16, 40), (18, 40), (19, 42), (23, 36), (26, 36),
     (28, 37), (30, 36), (33, 36), (36, 36), (36, 33), (35, 31),
     (34, 29), (39, 31), (42, 33), (44, 36), (41, 38), (38, 41),
     (39, 44), (41, 46), (39, 48), (37, 47), (33, 46), (30, 46),
     (28, 45), (24, 45), (22, 44), (19, 44), (15, 44), (12, 45),
     (8, 44), (3, 43), (-2, 44), (-4, 48), (-2, 49), (0, 51),
     (3, 53), (7, 54), (8, 57), (10, 59), (5, 60), (5, 62),
     (10, 64), (13, 66), (18, 69), (25, 71), (30, 70), (35, 68),
     (40, 68), (45, 68), (50, 69), (55, 68), (60, 69), (65, 69),
     (70, 72), (75, 72), (80, 73), (90, 75), (100, 76), (110, 74),
     (120, 73), (130, 72), (140, 72), (150, 70), (158, 69), (162, 66),
     (170, 66), (178, 65), (178, 62), (170, 60), (162, 60), (158, 56),
     (156, 52), (150, 59), (142, 54), (140, 50), (135, 44), (130, 42),
     (127, 40), (126, 38), (122, 38), (120, 34), (122, 30), (120, 28),
     (118, 25), (115, 23), (110, 20), (108, 18), (105, 10), (103, 8),
     (100, 8), (98, 10), (97, 16), (94, 17), (92, 21), (89, 22),
     (86, 20), (83, 18), (80, 15), (77, 8), (75, 12), (73, 16),
     (72, 20), (70, 21), (66, 25), (62, 25), (58, 25), (56, 26),
     (54, 26), (52, 25), (50, 26), (48, 29), (48, 30), (50, 29),
     (52, 27), (54, 24), (56, 26), (57, 25), (59, 23), (58, 20),
     (55, 17), (52, 15), (48, 14), (44, 13), (43, 12), (40, 15),
     (39, 20), (38, 22), (37, 25), (35, 28), (34, 29), (32, 31),
     (30, 36), (28, 37), (26, 38), (23, 36), (22, 37), (19, 40),
     (16, 40), (14, 42), (12, 44), (10, 44), (7, 44), (3, 43),
     (0, 40), (-2, 37), (-6, 36), (-9, 37)],
    # Australia
    [(114, -22), (114, -30), (115, -33), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (147, -39), (150, -37), (153, -32), (153, -27),
     (150, -23), (146, -19), (142, -15), (142, -11), (137, -12),
     (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (114, -22)],
    # Greenland
    [(-55, 60), (-52, 64), (-55, 70), (-58, 74), (-62, 76), (-68, 77),
     (-60, 80), (-50, 80), (-40, 76), (-32, 70), (-25, 70), (-22, 65),
     (-30, 62), (-40, 60), (-48, 60)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53),
     (1, 51), (-2, 50)],
    # Japan
    [(130, 31), (132, 33), (134, 34), (136, 35), (139, 35), (140, 38),
     (141, 41), (143, 42), (145, 44), (143, 44), (141, 42), (140, 39),
     (139, 37), (137, 37), (135, 34), (133, 34), (131, 33)],
    # New Zealand
    [(167, -45), (168, -44), (171, -42), (174, -41), (176, -38),
     (178, -38), (175, -40), (173, -41), (170, -43), (167, -46)],
]


def project(lon, lat, mx, my, mw, mh):
    x = mx + (lon + 180.0) / 360.0 * mw
    y = my + (75.0 - lat) / 135.0 * mh
    return (x, y)


def draw_map(draw, mx, my, mw, mh):
    draw.rectangle([mx, my, mx + mw, my + mh], fill=SEA)
    for poly in CONTINENTS:
        pts = [project(lon, lat, mx, my, mw, mh) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=(190, 180, 158))
    # graticule
    for lon in range(-150, 181, 30):
        x = mx + (lon + 180) / 360.0 * mw
        draw.line([(x, my), (x, my + mh)], fill=(200, 215, 228), width=1)
    for lat in range(-60, 76, 30):
        y = my + (75 - lat) / 135.0 * mh
        draw.line([(mx, y), (mx + mw, y)], fill=(200, 215, 228), width=1)
    # pins
    pts = []
    for i, (lon, lat, label) in enumerate(PINS, start=1):
        px, py = project(lon, lat, mx, my, mw, mh)
        pts.append((px, py))
        r = 9
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                     outline=(255, 255, 255), width=2)
        draw.text((px, py), str(i), font=SANS_B(11), fill=(255, 255, 255),
                  anchor="mm")
    return pts


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN

    # ---- masthead ----
    title = "THE WORLD TODAY"
    tf = SERIF_B(58)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 26), title, font=tf, fill=INK)
    sub = "Saturday, 28 November 2026  •  44 stories from every region  •  One image"
    sf = SANS(15)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 92), sub, font=sf, fill=GREY)
    d.line([(x0, 112), (x1, 112)], fill=RED, width=3)

    # ---- top row: 3 photo cards ----
    card_w, card_x = 316, [24, 353, 682]
    y = 122
    for i, story in enumerate(TOP[:3]):
        cx = card_x[i]
        d.rectangle([cx, y, cx + card_w, y + 208], outline=LINE, width=1)
        photo = Image.open(os.path.join(BASE, "photos", story["photo"]))
        img.paste(centre_crop(photo, card_w, 118), (cx, y))
        d.rectangle([cx, y + 118, cx + card_w, y + 208], fill=PAPER)
        d.text((cx + 10, y + 124), story["kicker"], font=SANS_B(11), fill=RED)
        yy = draw_wrapped(d, story["head"], SERIF_B(19), cx + 10, y + 142,
                          card_w - 20, leading=22)
        draw_wrapped(d, story["dek"], SANS(11), cx + 10, yy + 2,
                     card_w - 20, fill=GREY, leading=13)

    # ---- second row: 2 text cards ----
    y2 = 342
    for i, story in enumerate(TOP[3:]):
        cx = [24, 518][i]
        cw = 482
        d.rectangle([cx, y2, cx + cw, y2 + 84], outline=LINE, width=1)
        d.text((cx + 12, y2 + 8), "%d  •  %s" % (story["num"], story["kicker"]),
               font=SANS_B(11), fill=RED)
        yy = draw_wrapped(d, story["head"], SERIF_B(18), cx + 12, y2 + 26,
                          cw - 24, leading=21)
        draw_wrapped(d, story["dek"], SANS(11), cx + 12, yy + 2, cw - 24,
                     fill=GREY, leading=13)

    # ---- map + pin key ----
    my, mh = 438, 274
    d.rectangle([x0, my, x1, my + mh], outline=LINE, width=1)
    d.text((x0 + 10, my + 8), "THE WORLD IN ONE MAP — 11 PLACES",
           font=SANS_B(12), fill=NAVY)
    map_x, map_y, map_w, map_h = x0 + 10, my + 28, 620, mh - 38
    pts = draw_map(d, map_x, map_y, map_w, map_h)
    # pin key panel
    kx = map_x + map_w + 12
    kw = x1 - kx - 10
    d.line([(kx - 6, map_y), (kx - 6, map_y + map_h)], fill=LINE, width=1)
    ky = map_y + 2
    for i, (lon, lat, label) in enumerate(PINS, start=1):
        r = 8
        d.ellipse([kx, ky, kx + 2 * r, ky + 2 * r], fill=RED)
        d.text((kx + r, ky + r), str(i), font=SANS_B(10),
               fill=(255, 255, 255), anchor="mm")
        d.text((kx + 22, ky + 1), label, font=SANS(12), fill=INK)
        ky += 21
    d.text((kx, ky + 2), "Pins sit on the story's place.", font=SANS(10),
           fill=GREY)
    d.text((kx, ky + 16), "Map: stylised equirectangular.", font=SANS(10),
           fill=GREY)

    # ---- numbers + date check ----
    by = 724
    bh = 88
    d.rectangle([x0, by, 506, by + bh], outline=LINE, width=1)
    d.text((x0 + 10, by + 7), "THE DAY IN NUMBERS", font=SANS_B(12), fill=RED)
    colw = (506 - x0 - 20) // 3
    for j, (num, label) in enumerate(NUMBERS):
        cx = x0 + 10 + (j % 3) * colw
        cy = by + 26 + (j // 3) * 31
        d.text((cx, cy), num, font=SERIF_B(16), fill=NAVY)
        d.text((cx, cy + 18), label, font=SANS(9), fill=GREY)
    d.rectangle([518, by, x1, by + bh], outline=LINE, width=1)
    d.text((528, by + 7), "DATE CHECK", font=SANS_B(12), fill=RED)
    dc = ("Excluded: Spain result (votes Sun 29 Nov); '460 drones' claim "
          "(conflicts with 1,246); Trump 'Mount Pickaxe' strike (unverified); "
          "Nvidia $950bn day, DART crater, cruise norovirus (blog-only). "
          "Dated as they happened: Argentina vote 26 Nov; Canada ruling 27 Nov; "
          "BepiColombo orbit 21-22 Nov.")
    draw_wrapped(d, dc, SANS(10), 528, by + 25, x1 - 528 - 10, fill=INK,
                 leading=13)

    # ---- remaining stories, 3 columns ----
    ry = 826
    d.line([(x0, ry - 6), (x1, ry - 6)], fill=RED, width=2)
    d.text((x0, ry), "THE REST OF THE DAY — 39 MORE STORIES",
           font=SANS_B(12), fill=NAVY)
    col_x = [24, 353, 682]
    fnt = SANS(10)
    for col in range(3):
        chunk = REST[col * 13:(col + 1) * 13]
        yy = ry + 18
        for k, item in enumerate(chunk):
            n = 6 + col * 13 + k
            d.text((col_x[col], yy), "%d. %s" % (n, item), font=fnt, fill=INK)
            yy += 12

    # ---- footer ----
    d.line([(x0, 1000), (x1, 1000)], fill=LINE, width=1)
    d.text((x0, 1006), "Built by @drac-ximer for make.fun bounty "
           "news-image-20261128  •  Photos: Wikimedia Commons (free licence)",
           font=SANS(10), fill=GREY)
    d.text((x1, 1006), "44 stories", font=SANS_B(10), fill=GREY, anchor="ra")

    img.save(OUT)
    print("saved", OUT)
    return pts


if __name__ == "__main__":
    pts = build()
    # pin spacing check: every pair >= 9 px apart
    bad = []
    for a in range(len(pts)):
        for b in range(a + 1, len(pts)):
            dx = pts[a][0] - pts[b][0]
            dy = pts[a][1] - pts[b][1]
            if (dx * dx + dy * dy) ** 0.5 < 9:
                bad.append((a + 1, b + 1))
    print("pins:", len(pts), "too-close pairs:", bad if bad else "none")
