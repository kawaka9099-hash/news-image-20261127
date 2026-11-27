#!/usr/bin/env python3
"""Draw THE WORLD TODAY — front page for Friday 27 November 2026.

A code-drawn 1024x1024 newspaper front page summing up Thursday
26 November's world news (the Friday paper). Every story carries its
source and a CONFIRMED / REPORTED / CLAIM label; a DATE CHECK box
names the stale stories deliberately left out.

Run:  python3 draw.py   ->  writes entry.png in this directory.
Requires Pillow and the DejaVu / Noto Serif fonts at the paths below.
"""

import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28
CW = W - 2 * MARGIN  # 968 content width

PAPER = (247, 243, 231)
INK = (18, 18, 18)
SOFT_INK = (62, 60, 54)
RULE = (30, 30, 30)
FAINT = (150, 146, 134)
SEA = (210, 224, 230)
LAND = (184, 194, 176)
LAND_EDGE = (88, 98, 86)
RED = (178, 34, 28)
BLUE = (28, 64, 110)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
BLACK = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

_cache = {}


def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def wrap(d, text, font, width):
    """Greedy word wrap; returns a list of lines fitting width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, width, lh, color=INK, max_lines=None):
    """Draw wrapped paragraph; returns y just below the last line."""
    lines = wrap(d, text, font, width)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and d.textlength(lines[-1] + " ...", font=font) > width:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + " ..."
    for line in lines:
        d.text((x, y), line, font=font, fill=color)
        y += lh
    return y


def hrule(d, y, x0=MARGIN, x1=W - MARGIN, weight=1):
    d.line([(x0, y), (x1, y)], fill=RULE, width=weight)


def vrule(d, x, y0, y1, weight=1):
    d.line([(x, y0), (x, y1)], fill=RULE, width=weight)


def tagline(d, x, y, text, size=9):
    f = F(SANS_B, size)
    d.text((x, y), text, font=f, fill=SOFT_INK)
    return d.textlength(text, font=f)


# ------------------------------------------------------------------ masthead
def masthead(d):
    d.rectangle([0, 0, W, H], fill=PAPER)
    d.rectangle([0, 0, W, 5], fill=INK)
    d.text((MARGIN, 12), "No. 331  •  EST. 2021  •  ONE DAY, ONE PAGE",
           font=F(SANS, 11), fill=SOFT_INK)
    right = "PRICE: FREE  •  READ IN 3 MINUTES"
    d.text((W - MARGIN - d.textlength(right, font=F(SANS, 11)), 12),
           right, font=F(SANS, 11), fill=SOFT_INK)
    title = "THE WORLD TODAY"
    tf = F(BLACK, 54)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 20), title, font=tf, fill=INK)
    hrule(d, 90, weight=3)
    d.text((MARGIN, 97), "FRIDAY 27 NOVEMBER 2026",
           font=F(SANS_B, 15), fill=INK)
    mid = "THE DAY'S WORLD NEWS  •  FRIDAY PAPER, THURSDAY'S NEWS"
    d.text(((W - d.textlength(mid, font=F(SANS_B, 11))) / 2, 100),
           mid, font=F(SANS_B, 11), fill=SOFT_INK)
    r = "ALL TIMES LOCAL TO EACH STORY"
    d.text((W - MARGIN - d.textlength(r, font=F(SANS, 10)), 100),
           r, font=F(SANS, 10), fill=SOFT_INK)
    hrule(d, 114)
    return 122


# ------------------------------------------------------------------ headline
def headline(d, y0):
    x = MARGIN
    w_left = 652
    y = y0
    d.text((x, y), "STRAIT OF HORMUZ  •  IRAN CLAIMS  •  THURSDAY  —  UNVERIFIED",
           font=F(SANS_B, 12), fill=RED)
    y += 18
    hf = F(SERIF_B, 38)
    for line in ["TWO MORE TANKERS HIT", "MINES IN HORMUZ"]:
        d.text((x, y), line, font=hf, fill=INK)
        y += 42
    y += 3
    body = ("Tehran says a supertanker carrying over two million barrels of "
            "crude exploded and burned off Oman\u2019s Khasab port, and an LNG "
            "carrier was also claimed hit. The Guards Navy said they struck "
            "mines on what Tehran called an \u201cunauthorised route\u201d. UKMTO "
            "reported an explosion near a tanker 50 nautical miles west of "
            "Dubai. Reuters could not verify the claims.")
    y = para(d, x, y, body, F(SERIF, 12), w_left, 14, max_lines=4)
    y += 4
    tagline(d, x, y, "SOURCES: IRNA, REUTERS, ARAB NEWS, TIMES OF ISRAEL, OILPRICE, XINHUA")
    y += 13
    block_bottom = y

    # right panel: tanker sketch + timeline + Brent
    px, pw = 712, W - MARGIN - 712
    d.rectangle([px, y0, px + pw, block_bottom], outline=RULE, width=1)
    d.rectangle([px, y0, px + pw, y0 + 23], fill=INK)
    d.text((px + 10, y0 + 4), "THE STORY SO FAR", font=F(SANS_B, 12), fill=PAPER)
    sy = y0 + 34
    d.rectangle([px, sy + 40, px + pw, sy + 58], fill=SEA)
    d.polygon([(px + 28, sy + 40), (px + 252, sy + 40), (px + 240, sy + 56),
               (px + 40, sy + 56)], fill=(38, 38, 40))
    d.rectangle([px + 198, sy + 20, px + 216, sy + 40], fill=(38, 38, 40))
    d.rectangle([px + 152, sy + 28, px + 192, sy + 40], fill=(72, 72, 74))
    for fx, fy, s in [(118, 10, 16), (138, 2, 20), (160, 10, 14)]:
        d.polygon([(px + fx, sy + fy + s), (px + fx + s // 2, sy + fy - 6),
                   (px + fx + s, sy + fy + s)], fill=(224, 110, 20))
    for cx, cy, r in [(126, 4, 6), (144, 0, 7), (162, 4, 5)]:
        d.ellipse([px + cx - r, sy + cy - r, px + cx + r, sy + cy + r],
                  fill=(120, 118, 112))
    cy = sy + 62
    cy = para(d, px + 10, cy, "A supertanker burns. (Illustration)",
            F(SERIF, 11), pw - 20, 14, color=SOFT_INK, max_lines=1)
    cy += 4
    for when, what in [("MON NIGHT", "3 vessels hit by projectiles (UKMTO)"),
                       ("WEDNESDAY", "Two tankers hit mines in the Strait"),
                       ("THURSDAY", "Two more tankers + LNG carrier hit")]:
        d.text((px + 10, cy), when, font=F(SANS_B, 10), fill=RED)
        d.text((px + 100, cy), what, font=F(SANS, 10), fill=INK)
        cy += 14
    hrule(d, cy + 2, px + 10, px + pw - 10)
    d.text((px + 10, cy + 7), "BRENT CRUDE  $94.71 A BARREL",
           font=F(SANS_B, 12), fill=INK)
    return block_bottom


# --------------------------------------------------------------- big stories
BIG = [
    ("US PROPOSES DUTIES ON 14 PARTNERS",
     "The US proposed new Section 301 duties on 14 economies over excess "
     "factory capacity: China up to 20%, the EU to its 15% ceiling, "
     "Vietnam up to 35%, Singapore up to 20%. South Korea could "
     "rise to 25% from 15%. Mexico and Norway were left out; memory chips "
     "were spared. A hearing is set for 25 January.",
     "PROPOSED WEDNESDAY  •  REUTERS, CNBC, FT  —  CONFIRMED"),    ("ASIA STEADIES AFTER WEDNESDAY ROUT",
     "Asian markets steadied on Thursday after Wednesday\u2019s rout: South "
     "Korea\u2019s KOSPI rose 0.29% to 4,711.21, Japan\u2019s Nikkei rose 0.86% "
     "to 57,499 and Taiwan\u2019s Taiex jumped about 3%. Wednesday saw the "
     "KOSPI plunge 6.16% and the Nikkei fall 2.78%. The Dow rose "
     "0.33% after recovering nearly 1,270 points.",
     "ROUT WED, REBOUND THU  •  BUSINESS TIMES, CNBC  —  CONFIRMED"),
    ("NVIDIA HALTS AI SERVER SHIPMENTS",
     "Nvidia told Dell and Supermicro to stop shipping servers with its AI "
     "chips to Malaysia, Singapore, Thailand and Indonesia, the FT reported "
     "on Thursday. The move follows new US export controls that took effect "
     "last week. S&P put Nvidia\u2019s AA rating on CreditWatch Negative.",
     "REPORTED THURSDAY  •  FT VIA REUTERS  —  REPORTED"),
]


def big_stories(d, y0):
    hrule(d, y0, weight=2)
    y0 += 8
    col_w, gap = 312, 16
    bottom = y0
    for i, (head, body, src) in enumerate(BIG):
        x = MARGIN + i * (col_w + gap)
        y = y0
        y = para(d, x, y, head, F(SERIF_B, 19), col_w, 22)
        y += 3
        y = para(d, x, y, body, F(SERIF, 11), col_w, 14, max_lines=6)
        y += 4
        for line in wrap(d, src, F(SANS_B, 9), col_w):
            d.text((x, y), line, font=F(SANS_B, 9), fill=SOFT_INK)
            y += 11
        bottom = max(bottom, y)
        if i < 2:
            vrule(d, x + col_w + 8, y0, bottom)
    return bottom + 4


# ------------------------------------------------------------ medium stories
MEDIUM = [
    ("HOUTHIS HIT SECOND SAUDI REFINERY",
     "The Saudi-led coalition said the Houthis attacked Aramco\u2019s Jazan "
     "refinery on Thursday; Saudi forces intercepted missiles headed for "
     "Riyadh and al-Kharj.",
     "THURSDAY  •  REUTERS, AL JAZEERA  —  CLAIM"),
    ("GAZA: 16 KILLED IN 24 HOURS",
     "Israeli strikes killed at least 16 Palestinians in Gaza in 24 hours "
     "\u2014 the third straight night of attacks despite a year-old "
     "ceasefire.",
     "THURSDAY  •  AL JAZEERA  —  CONFIRMED"),
    ("MACY\u2019S PARADE POSTPONED \u2014 FIRST TIME EVER",
     "The 100th Macy\u2019s Thanksgiving Day Parade moves from Thursday to "
     "Saturday over a nor\u2019easter, a first for weather. NBC aired a "
     "repeat of the 2025 parade.",
     "DECIDED WEDNESDAY  •  CNN, REUTERS  —  CONFIRMED"),
    ("EGYPT: 31 KILLED IN CAIRO FUEL TANKER FIRE",
     "A fuel tanker overturned and exploded in Cairo, killing 31 and "
     "injuring up to 21, Egypt\u2019s health ministry said. The driver was "
     "arrested for speeding at 110 km/h.",
     "THURSDAY  •  NDTV  —  CONFIRMED"),
    ("INDONESIA: GOLD MINE FLOOD TOLL RISES",
     "Thirteen miners were found dead and 13 still missing in a flooded "
     "unauthorised gold mine in Bogor, West Java, after heavy rain.",
     "THURSDAY  •  XINHUA  —  CONFIRMED"),
    ("UK NET MIGRATION FALLS TO 77,000",
     "UK net migration fell to 77,000 in the year to June 2026, the lowest "
     "since 1997 outside the pandemic years, official figures showed.",
     "THURSDAY  •  NDTV  —  CONFIRMED"),
    ("BANGKOK OIL DEPOT BLAST",
     "A huge explosion rocked an oil facility in Bangkok, injuring seven "
     "people, four critically; residents were told to evacuate as smoke "
     "rose over the depot.",
     "THURSDAY  •  DAILY MIRROR, NDTV  —  CONFIRMED"),
    ("IBIZA: DIESEL TANKER SINKS, ONE DEAD",
     "An oil tanker carrying up to 7,000 tonnes of diesel sank off Ibiza, "
     "leaving one crew member dead, authorities said.",
     "THURSDAY  •  DAILY MIRROR  —  CONFIRMED"),
    ("SPACEX GETS NOD FOR 1 MILLION SATELLITES",
     "US regulators gave SpaceX the go-ahead to launch a million satellites "
     "to build data centres in space \u2014 the first approval of its kind.",
     "THURSDAY  •  DAILY MIRROR, NDTV  —  CONFIRMED"),
    ("NETANYAHU TRIAL: JUDGES URGE DROPPING BRIBERY CHARGE",
     "Judges hearing Prime Minister Benjamin Netanyahu\u2019s corruption trial "
     "recommended prosecutors drop Case 4000, which contains the only "
     "bribery charge.",
     "WEDNESDAY  •  AL JAZEERA, REUTERS  —  CONFIRMED"),
]


def medium_stories(d, y0):
    hrule(d, y0, weight=2)
    y0 += 8
    col_w, gap = 476, 16
    y = y0
    for row in range(5):
        row_top = y
        row_bottom = y
        for col in range(2):
            head, body, src = MEDIUM[row * 2 + col]
            x = MARGIN + col * (col_w + gap)
            yy = row_top
            yy = para(d, x, yy, head, F(SANS_B, 12), col_w, 13)
            yy += 1
            yy = para(d, x, yy, body, F(SERIF, 10), col_w, 11, max_lines=2)
            yy += 1
            tagline(d, x, yy, src, size=8)
            yy += 8
            row_bottom = max(row_bottom, yy)
        y = row_bottom
    return y


# ------------------------------------------------------------------ world map
# Rough equirectangular continent outlines (lon, lat). Stylised on purpose.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-55, 60),
     (-60, 47), (-75, 35), (-80, 25), (-90, 21), (-97, 16), (-105, 20),
     (-115, 28), (-125, 40), (-125, 49), (-145, 60), (-168, 66)],
    # Greenland
    [(-55, 60), (-30, 68), (-20, 70), (-40, 76), (-60, 76), (-55, 60)],
    # South America
    [(-80, 10), (-75, 5), (-60, 0), (-50, 0), (-35, -8), (-40, -20),
     (-48, -28), (-58, -38), (-65, -45), (-70, -52), (-73, -40),
     (-70, -20), (-77, -12), (-80, 10)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (32, -28),
     (20, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 4), (-17, 15)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
     (15, 70), (10, 62), (5, 58), (-2, 50), (-5, 48), (-10, 43), (-10, 36)],
    # Asia
    [(30, 62), (40, 68), (60, 70), (80, 73), (100, 76), (120, 73),
     (140, 72), (160, 70), (178, 66), (170, 60), (162, 55), (158, 50),
     (142, 45), (140, 38), (135, 35), (127, 35), (122, 30), (120, 22),
     (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
     (80, 15), (77, 8), (72, 20), (66, 25), (60, 25), (55, 28), (50, 30),
     (48, 30), (44, 29), (40, 32), (36, 36), (30, 36), (30, 42), (30, 62)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (124, -33), (129, -32), (137, -35),
     (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (146, -19),
     (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (118, -20),
     (113, -22)],
]

# (number, lon, lat, place) — where the news happened
MARKERS = [
    (1, 56, 26, "Strait of Hormuz"),
    (2, 42, 17, "Jazan, Saudi Arabia"),
    (3, 34.5, 31.5, "Gaza"),
    (4, 31.2, 30, "Cairo, Egypt"),
    (5, 30.5, 50.4, "Kyiv, Ukraine"),
    (6, 100.5, 13.7, "Bangkok, Thailand"),
    (7, 106.8, -6.6, "Bogor, Indonesia"),
    (8, -74, 40.7, "New York, USA"),
    (9, 1.4, 38.9, "Ibiza, Spain"),
    (10, 127, 37.5, "Seoul, South Korea"),
]


def world_map(d, y0):
    hrule(d, y0, weight=2)
    y0 += 8
    d.text((MARGIN, y0), "WHERE THE NEWS HAPPENED",
           font=F(SANS_B, 13), fill=INK)
    d.text((MARGIN + 250, y0), "—  Thursday 26 November, mapped",
           font=F(SERIF, 12), fill=SOFT_INK)
    y0 += 14
    mx, my, mw, mh = MARGIN, y0, 640, 76
    d.rectangle([mx, my, mx + mw, my + mh], fill=SEA, outline=RULE, width=1)
    lon0, lon1, lat0, lat1 = -170, 190, 75, -55

    def proj(lon, lat):
        return (mx + (lon - lon0) / (lon1 - lon0) * mw,
                my + (lat0 - lat) / (lat0 - lat1) * mh)

    for lon in range(-150, 181, 30):
        x = mx + (lon - lon0) / (lon1 - lon0) * mw
        d.line([(x, my), (x, my + mh)], fill=(196, 206, 212), width=1)
    for lat in range(-30, 76, 30):
        y = my + (lat0 - lat) / (lat0 - lat1) * mh
        d.line([(mx, y), (mx + mw, y)], fill=(196, 206, 212), width=1)
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    for label, lon, lat in [("ATLANTIC", -30, 5), ("PACIFIC", -150, -5),
                            ("PACIFIC", 165, -15), ("INDIAN", 75, -25)]:
        lx, ly = proj(lon, lat)
        d.text((lx, ly), label, font=F(SANS_B, 8), fill=(110, 130, 145))
    for num, lon, lat, _place in MARKERS:
        cx, cy = proj(lon, lat)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=PAPER, width=1)
        nf = F(SANS_B, 9)
        tw = d.textlength(str(num), font=nf)
        d.text((cx - tw / 2, cy - 6), str(num), font=nf, fill=PAPER)
    # legend on the right, two columns of five
    lx = mx + mw + 16
    ly = my
    d.text((lx, ly), "KEY", font=F(SANS_B, 11), fill=INK)
    ly += 16
    for col in range(2):
        yy = ly
        for num, _lon, _lat, place in MARKERS[col * 5:(col + 1) * 5]:
            xx = lx + col * 158
            d.ellipse([xx, yy + 1, xx + 11, yy + 12], fill=RED)
            nf = F(SANS_B, 9)
            tw = d.textlength(str(num), font=nf)
            d.text((xx + 5.5 - tw / 2, yy + 1), str(num), font=nf, fill=PAPER)
            d.text((xx + 17, yy), place, font=F(SANS, 10), fill=INK)
            yy += 15
    return my + mh + 4


# --------------------------------------------------------------- the day in brief
BRIEF = [
    "Kyiv: Russian missiles hit a shopping centre, wounding seven. (Thu)",
    "Germany arrests two Iraqis over a synagogue attack plot. (Thu)",
    "UN: five women killed every hour by partners in 2025. (Thu)",
    "3.5 billion passwords exposed in a massive data leak. (Thu)",
    "Kuwait: two Italians die after facility attack blamed on Iran. (Thu)",
    "India marks 18 years since the 26/11 Mumbai attacks. (Thu)",
    "Kim Jong Un calls for diversified tactical nuclear weapons. (Thu)",
    "US has deported 1,700 Indians this year, Delhi says. (Thu)",
    "Sheikh Hasina\u2019s ex-aide arrested in Dhaka before her return. (Thu)",
    "Korean anchor tears up on air over the market crash. (Thu)",
    "Bangladesh garment protests shut factories over pay. (Thu)",
    "American Airlines flight lands after door-open scare. (Thu)",
    "WhatsApp finally adds scheduled messages. (Thu)",
    "China\u2019s submarine expansion shifts undersea balance. (Thu)",
    "Bollywood union asks Modi to bar Netflix Pakistani series. (Thu)",
    "India satellite link could transform Nepal connectivity. (Thu)",
    "Jaishankar meets Mauritius FM at IORA in New Delhi. (Thu)",
    "Yemen: Houthi shelling in Taiz kills a woman, injures seven. (Thu)",
]


def brief_list(d, y0):
    hrule(d, y0, weight=2)
    y0 += 8
    d.text((MARGIN, y0), "THE DAY IN BRIEF  —  18 MORE STORIES",
           font=F(SANS_B, 13), fill=INK)
    y0 += 14
    col_w, gap = 476, 16
    font = F(SERIF, 11)
    lh = 11
    # fit: shrink until every item fits on one line
    while any(d.textlength(f"{i + 1}. {t}", font=font) > col_w
              for i, t in enumerate(BRIEF)):
        font = F(SERIF, font.size - 1)
        lh = font.size + 3
    y = y0
    for col in range(2):
        yy = y0
        for i in range(col * 9, min((col + 1) * 9, len(BRIEF))):
            d.text((MARGIN + col * (col_w + gap), yy),
                   f"{i + 1}. {BRIEF[i]}", font=font, fill=INK)
            yy += lh
        y = max(y, yy)
    return y + 2


# ----------------------------------------------------------------- date check
def date_check(d, y0):
    hrule(d, y0, weight=2)
    y0 += 6
    d.rectangle([MARGIN, y0, W - MARGIN, y0 + 40], outline=RULE, width=1)
    d.text((MARGIN + 10, y0 + 4), "DATE CHECK \u2014 NOT IN THIS PAPER:",
           font=F(SANS_B, 11), fill=RED)
    text = ("Shenzhou-24 launch (Wed)  •  Solomon Is.\u2013Australia treaty (Wed)  •  "
            "Colombia siege rescue (Wed)  •  Huawei verdict (Tue)  •  Chen Jining "
            "probe (Tue)  •  Nvidia apology (Mon\u2013Tue)  •  Ras Tanura claim (Wed)  •  "
            "COP31 (Sun)  •  KOSPI \u22126.16% (Wed)  •  GTA 6 (19 Nov)  •  Riemann "
            "claim (old)  •  Egypt / Indonesia early tolls (superseded).")
    para(d, MARGIN + 10, y0 + 17, text, F(SANS, 10), CW - 20, 11,
         color=SOFT_INK, max_lines=2)
    return y0 + 40


# ---------------------------------------------------------------------- footer
def footer(d, y0):
    y0 += 2
    left = ("32 STORIES  •  SOURCES: REUTERS, IRNA, FT, AL JAZEERA, CNN, NDTV, "
            "XINHUA, DAILY MIRROR, BUSINESS TIMES, CNBC")
    d.text((MARGIN, y0), left, font=F(SANS_B, 9), fill=SOFT_INK)
    right = "DRAWN BY CODE  •  THE WORLD TODAY"
    d.text((W - MARGIN - d.textlength(right, font=F(SANS_B, 9)), y0),
           right, font=F(SANS_B, 9), fill=SOFT_INK)
    return y0 + 10


# ---------------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = masthead(d)
    y = headline(d, y + 6)
    y = big_stories(d, y + 6)
    y = medium_stories(d, y + 6)
    y = world_map(d, y + 6)
    y = brief_list(d, y + 6)
    y = date_check(d, y + 4)
    y = footer(d, y)
    print(f"final y = {y} (page height {H})")
    assert y <= H, f"layout overflow: {y} > {H}"

    # subtle deterministic paper grain so the PNG stays dense
    rng = random.Random(20261127)
    noise = Image.new("L", (W, H))
    noise.putdata([rng.randint(0, 10) for _ in range(W * H)])
    grain = Image.new("RGB", (W, H), (255, 255, 255))
    img = Image.composite(
        Image.blend(img, grain, 0.04),
        img, noise.point(lambda v: 255 if v > 5 else 0))
    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    build()
