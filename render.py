#!/usr/bin/env python3
"""THE THURSDAY GLOBE — front page for 3 December 2026.

Draws a dense one-day newspaper front page (1024x1024 PNG) from the
stories below. Written fresh for the news-image-20261203 bounty.
Run:  python3 render.py   ->  writes entry.png next to this file.
Requires Pillow and the DejaVu fonts shipped with most Linux systems.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (17, 17, 17)
NAVY = (14, 30, 58)
GOLD = (242, 183, 5)
CREAM = (250, 246, 236)
MAP_BG = (214, 232, 240)
LAND = (196, 205, 158)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
PLAIN = os.path.join(FONT_DIR, "DejaVuSans.ttf")

# ---------------------------------------------------------------- data

KICKER = "KIM ENDS BEIJING VISIT, KYIV HIT, 10 DEAD, AND UN FINDS WAR CRIMES IN LEBANON"

LEADS = [
    {
        "tag": "KYIV HIT",
        "color": (176, 42, 28),
        "mark": "\u2605",
        "lines": [
            "KYIV HIT, 10 DEAD IN DAY OF DRONES",
            "GERMAN EMBASSY DAMAGED; OPERA HOUSE HIT",
            "35 JET DRONES; 80-YEAR-OLD MUSICIAN KILLED",
        ],
    },
    {
        "tag": "KIM GOES HOME",
        "color": (13, 110, 102),
        "mark": "\u2302",
        "lines": [
            "KIM ENDS FIRST STATE VISIT TO CHINA",
            "21-GUN SALUTE; 2 DAYS OF TALKS WITH XI",
            "LEFT BY TRAIN VIA TIANJIN; HOME THU",
        ],
    },
    {
        "tag": "UN: LEBANON",
        "color": (196, 110, 16),
        "mark": "\u2709",
        "lines": [
            "UN: WAR CRIMES IN LEBANON BY BOTH SIDES",
            "3,798 KILLED; 247 CHILDREN; MAR-JUN",
            "60 VILLAGES RAZED; 23,000 HOMES GONE",
        ],
    },
]

MARKETS = [
    "MARKETS \u2014 DOW +0.68%: 7TH DAY UP; S&P FLAT; NASDAQ -0.45%",
    "GOLD +1.78% TO $3,692; BRENT +0.75% TO $95.50 ON HORMUZ MINES",
    "BITCOIN BELOW $60,000 AT $59,650; FED HIKE PRICED AT 94%",
]

REGIONS = [
    ("EUROPE", (198, 84, 44), [
        "SPAIN WINNER CALLS ZELENSKYY FIRST",
        "FRANCE ARRESTS 2 OVER PARIS DRONES",
        "LITHUANIA MOVES TROOPS TO KALININGRAD",
        "EU BANS AI NUDE IMAGES WITHOUT CONSENT",
        "UK WARNS CHRISTMAS MARKETS AT RISK",
    ]),
    ("MIDDLE EAST", (214, 116, 48), [
        "HOUTHI DEBRIS HITS RIYADH TOWER",
        "LEBANON ARRESTS AUSTIN TICE CAPTOR",
        "UN: YEMEN IN DOWNWARD SPIRAL",
        "ISRAEL NAMES EX-JUDGE AS AUDITOR",
        "IRAQ: KURDS SETTLE 3 OF 4 DISPUTES",
    ]),
    ("ASIA-PACIFIC", (25, 128, 106), [
        "XI PLEDGES UNWAVERING SUPPORT TO KIM",
        "S. KOREA: EXAM BAN 10 YRS OVER AI CHEAT",
        "JAPAN DENIES CHINA PROVOCATION CLAIM",
        "THAILAND CLEARS EX-PM IN ROYAL CASE",
        "PNG REJECTS BOUGAINVILLE INDEPENDENCE",
    ]),
    ("AFRICA", (74, 144, 74), [
        "224 DEAD OFF MAURITANIA; BOAT CAPSIZES",
        "NIGERIA BANDITS KILL 40+; 100S MISSING",
        "SUDAN: US SEEKS CEASEFIRE; UAE QUITS",
        "CANARY ISLES: 8,200 ARRIVE IN 12 DAYS",
        "6 DIE IN PAPUA ATTACK NEAR FREEDOM DAY",
    ]),
    ("AMERICAS", (58, 110, 205), [
        "SENATE PASSES EPSTEIN FILES BILL II",
        "MEXICO SUES MUSK, XAI OVER GROK",
        "EL SALVADOR TRIALS 500 BARRIO 18",
        "FORT HOOD SHOOTER TO DIE DEC 5",
        "HAITI REOPENS MAIN HOSPITAL",
    ]),
    ("TECH & MARKETS", (122, 74, 158), [
        "HUANG: NVIDIA CHIPS REACHED CHINA",
        "HUANG FACES SENATE HEARING THU",
        "SALESFORCE SINKS 11% ON OUTLOOK",
        "MARVELL: $115BN REVENUE BY 2031",
        "DOW 7TH STRAIGHT GAIN, +320 PTS",
    ]),
    ("SCIENCE & HEALTH", (138, 90, 42), [
        "CLIPPER FLIES BY EARTH, 3,200 KM",
        "EL NINO EXTREMES 6X MORE LIKELY: STUDY",
        "PACIFIC ISLES DROUGHT DEEPENS",
        "NASA TESTS ALL 9 CLIPPER INSTRUMENTS",
        "JUPITER ARRIVAL DUE APRIL 2030",
    ]),
    ("SPORT & CULTURE", (42, 74, 122), [
        "BARCA BEAT ATLETICO 2-1 AT CAMP NOU",
        "ARSENAL REACH WOMEN'S CL SEMIS",
        "BAYERN KNOCK OUT MAN UTD WOMEN",
        "I PLAY ROCKY FALLS SHORT \u2014 REVIEW",
        "ZOO BEAUVAL PLANS YEAR OF THE PANDA",
    ]),
]

NUMBERS = [
    ("224", "DEAD OFF\nMAURITANIA"),
    ("10", "DEAD IN\nKYIV DRONES"),
    ("3,798", "KILLED IN\nLEBANON MAR-JUN"),
    ("96", "BUFFETT DIES\nAT 96, OMAHA"),
    ("$59,650", "BITCOIN BELOW\n$60,000"),
    ("3,200 KM", "CLIPPER FLIES\nBY EARTH"),
    ("419-4", "HOUSE VOTES\nEPSTEIN BILL II"),
    ("$15.9M", "SOUP DISH\nSELLS AT AUCTION"),
]

# (label, lon, lat) — pins for the WHERE IT HAPPENED map.
PINS = [
    ("LONDON", -0.1, 51.5),
    ("KYIV", 30.5, 50.5),
    ("HORMUZ", 56.5, 27.0),
    ("BEIJING", 116.4, 39.9),
    ("SEOUL", 127.0, 37.5),
    ("RIYADH", 46.7, 24.7),
    ("LEBANON", 35.8, 33.9),
    ("MAURITANIA", -15.9, 18.1),
    ("NAIROBI", 36.8, -1.3),
    ("WASHINGTON", -77.0, 38.9),
    ("MEXICO", -99.1, 19.4),
    ("PARIS", 2.3, 48.9),
    ("DELHI", 77.2, 28.6),
    ("CANBERRA", 149.1, -35.3),
]

FUNNY = [
    "A SILVER SOUP DISH JUST SOLD FOR $15.9M. IT WEIGHS 20 KG AND HAS A DUCK ON IT.",
    "NETFLIX FINED IN ITALY OVER A JOKE ABOUT THE SIZE OF THE STATUE OF DAVID.",
    "TRUMP GOT A MAT WITH HIS OWN FACE ON IT. AZERBAIJAN'S ALIYEV GAVE IT TO HIM.",
]

ALSO_TODAY = [
    "BUFFETT DIES AT 96; BERKSHIRE AT $1.2TN",
    "SWISS COURT JAILS EX-BELARUS OFFICER",
    "HEIFER SELLS FOR $100,000 IN AUSTRALIA",
    "RUMI 753RD DEATH ANNIVERSARY MARKED",
    "DAMASCUS FLIGHTS RESUME THURSDAY",
]

FOOTER = ("SOURCES: REUTERS, AP, BBC, GUARDIAN, UN NEWS, IOM, HRW, NASA, CNN, "
          "CHRISTIE'S, KUCOIN \u2014 ALL STORIES FIRST REPORTED THU 3 DECEMBER 2026.")

# ------------------------------------------------------------- helpers

def load(size, bold=True):
    return ImageFont.truetype(BOLD if bold else PLAIN, size)


def wrap(draw, text, font, width):
    """Split text into lines that fit width, on word boundaries."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, font, width, max_lines=None):
    """Wrap text; if it still overflows, shrink the font until it fits."""
    size = font.size
    while True:
        lines = wrap(draw, text, font, width)
        if max_lines is None or len(lines) <= max_lines:
            return lines, font
        size -= 1
        font = ImageFont.truetype(font.path, size)


def header_bar(draw, x, y, w, text, color, size=17):
    draw.rectangle([x, y, x + w - 1, y + 23], fill=color)
    f = load(size)
    draw.text((x + 8, y + 3), text, font=f, fill=(255, 255, 255))
    return y + 24


def bullet_lines(draw, x, y, w, items, size=15, gap=16, color=INK):
    f = load(size)
    for item in items:
        lines = wrap(draw, item, f, w - 16)
        for i, line in enumerate(lines):
            prefix = "* " if i == 0 else "  "
            draw.text((x + 4, y), prefix + line, font=f, fill=color)
            y += gap
    return y

# Coarse continent outlines (lon, lat) for the WHERE IT HAPPENED map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-75, 62), (-65, 60), (-55, 52), (-60, 47), (-70, 44), (-75, 39),
     (-80, 32), (-85, 29), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-80, -5), (-80, -15), (-70, -18), (-70, -30),
     (-70, -40), (-65, -50), (-68, -55), (-60, -45), (-50, -35), (-40, -25),
     (-35, -10), (-45, -5), (-55, 0), (-65, 5), (-75, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 70), (40, 68),
     (45, 60), (40, 55), (35, 50), (30, 46), (28, 44), (23, 40), (19, 42),
     (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37)],
    [(-17, 15), (-15, 25), (-10, 30), (-5, 35), (10, 37), (20, 32),
     (30, 31), (35, 28), (40, 20), (43, 12), (48, 11), (51, 12), (44, 0),
     (40, -10), (35, -20), (32, -28), (26, -34), (20, -35), (15, -30),
     (12, -18), (9, -5), (8, 4), (-8, 5), (-13, 8), (-17, 12)],
    [(30, 70), (40, 68), (50, 70), (60, 70), (70, 72), (80, 73), (90, 75),
     (100, 76), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70),
     (160, 69), (170, 66), (178, 65), (170, 60), (162, 56), (158, 50),
     (150, 45), (142, 40), (140, 35), (135, 33), (130, 31), (127, 35),
     (122, 38), (120, 32), (115, 28), (110, 20), (105, 15), (103, 10),
     (100, 8), (98, 10), (95, 15), (92, 20), (90, 22), (86, 20), (82, 17),
     (78, 15), (75, 12), (72, 20), (68, 23), (65, 25), (60, 25), (57, 26),
     (55, 26), (52, 28), (50, 29), (48, 30), (45, 28), (42, 25), (40, 20),
     (38, 22), (35, 28), (35, 35), (33, 36), (30, 36), (28, 40), (26, 42),
     (28, 46), (30, 50), (32, 55), (30, 60), (30, 65)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (114, -21)],
]

# Per-pin label offsets (dx, dy) from the dot, chosen so neighbouring
# labels in the crowded Europe / Middle East cluster do not collide.
LABEL_SPOT = {
    "LONDON": (-52, -16),
    "KYIV": (-14, -16),
    "HORMUZ": (7, -6),
    "BEIJING": (-46, -16),
    "SEOUL": (7, -6),
    "RIYADH": (-24, 8),
    "LEBANON": (-52, -16),
    "MAURITANIA": (-36, 8),
    "NAIROBI": (-20, 8),
    "WASHINGTON": (7, -6),
    "MEXICO": (-20, 8),
    "PARIS": None,          # dot only; label would collide with London
    "DELHI": (-16, 8),
    "CANBERRA": (-34, -16),
}


def project(lon, lat, x0, y0, w, h):
    px = x0 + (lon + 180.0) / 360.0 * w
    py = y0 + (75.0 - lat) / 130.0 * h
    return px, py


def draw_masthead(draw):
    draw.rectangle([0, 0, W - 1, 65], fill=NAVY)
    title = load(46)
    tw = draw.textlength("THE THURSDAY GLOBE", font=title)
    draw.text(((W - tw) / 2, 2), "THE THURSDAY GLOBE", font=title, fill=(255, 255, 255))
    sub = load(16)
    line = "THURSDAY 3 DECEMBER 2026  \u2014  43 STORIES  \u2014  8 REGIONS"
    tw = draw.textlength(line, font=sub)
    draw.text(((W - tw) / 2, 47), line, font=sub, fill=GOLD)


def draw_kicker(draw, y):
    draw.rectangle([0, y, W - 1, y + 25], fill=CREAM)
    f = load(19)
    tw = draw.textlength(KICKER, font=f)
    draw.text(((W - tw) / 2, y + 3), KICKER, font=f, fill=INK)
    return y + 27


def draw_lead(draw, x, y, w, lead):
    draw.rectangle([x, y, x + w - 1, y + 79], fill=(255, 255, 255),
                   outline=(0, 0, 0), width=2)
    header_bar(draw, x + 1, y + 1, w - 2, lead["tag"], lead["color"])
    mark_f = load(18)
    mw = draw.textlength(lead["mark"], font=mark_f)
    draw.text((x + w - mw - 8, y + 3), lead["mark"], font=mark_f,
              fill=(255, 255, 255))
    yy = y + 27
    for i, line in enumerate(lead["lines"]):
        f = load(19 if i == 0 else 14)
        draw.text((x + 8, yy), line, font=f, fill=INK)
        yy += 20 if i == 0 else 14
    return y + 80


def draw_markets(draw, y):
    draw.rectangle([0, y, W - 1, y + 49], fill=(30, 58, 95))
    yy = y + 3
    for i, line in enumerate(MARKETS):
        f = load(17 if i == 0 else 15)
        draw.text((8, yy), line, font=f,
                  fill=GOLD if i == 0 else (255, 255, 255))
        yy += 16
    return y + 51


def draw_region(draw, x, y, w, name, color, items):
    draw.rectangle([x, y, x + w - 1, y + 95], fill=(255, 255, 255),
                   outline=(0, 0, 0), width=2)
    header_bar(draw, x + 1, y + 1, w - 2, name, color)
    bullet_lines(draw, x, y + 23, w, items, size=14, gap=13)
    return y + 96


def draw_numbers(draw, y):
    draw.rectangle([0, y, W - 1, y + 63], fill=CREAM,
                   outline=(0, 0, 0), width=1)
    f = load(15)
    draw.text((8, y + 2), "BY THE NUMBERS", font=f, fill=INK)
    col = W / len(NUMBERS)
    big = load(22)
    small = load(10)
    for i, (num, label) in enumerate(NUMBERS):
        cx = col * i + col / 2
        nw = draw.textlength(num, font=big)
        draw.text((cx - nw / 2, y + 19), num, font=big, fill=(176, 42, 28))
        for j, part in enumerate(label.split("\n")):
            pw = draw.textlength(part, font=small)
            draw.text((cx - pw / 2, y + 41 + j * 10), part, font=small,
                      fill=INK)
    return y + 64


def draw_map(draw, y):
    draw.rectangle([0, y, W - 1, y + 103], fill=MAP_BG,
                   outline=(0, 0, 0), width=1)
    f = load(15)
    draw.text((8, y + 2), "WHERE IT HAPPENED", font=f, fill=INK)
    mx, my, mw, mh = 8, y + 22, W - 16, 80
    for poly in CONTINENTS:
        pts = [project(lon, lat, mx, my, mw, mh) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=(120, 130, 90))
    lab = load(10)
    for name, lon, lat in PINS:
        px, py = project(lon, lat, mx, my, mw, mh)
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(200, 30, 30),
                     outline=(0, 0, 0), width=1)
        spot = LABEL_SPOT.get(name)
        if spot is None:
            continue
        lx, ly = px + spot[0], py + spot[1]
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            draw.text((lx + dx, ly + dy), name, font=lab,
                      fill=(255, 255, 255))
        draw.text((lx, ly), name, font=lab, fill=INK)
    return y + 105


def draw_bottom(draw, y):
    left_w = 668
    draw.rectangle([0, y, left_w - 1, y + 133], fill=(255, 255, 255),
                   outline=(0, 0, 0), width=2)
    header_bar(draw, 1, y + 1, left_w - 2, "FUNNY BUT TRUE \u2014 REAL, 3 DEC",
               (212, 160, 16))
    f = load(15)
    yy = y + 27
    for item in FUNNY:
        for line in wrap(draw, item, f, left_w - 16):
            draw.text((8, yy), line, font=f, fill=INK)
            yy += 17
        yy += 4
    rx = left_w + 6
    rw = W - rx
    draw.rectangle([rx, y, W - 1, y + 133], fill=(255, 255, 255),
                   outline=(0, 0, 0), width=2)
    header_bar(draw, rx + 1, y + 1, rw - 2, "ALSO TODAY \u2014 DID NOT FIT",
               (110, 110, 110), size=14)
    f2 = load(13)
    yy = y + 27
    for item in ALSO_TODAY:
        for line in wrap(draw, item, f2, rw - 16):
            draw.text((rx + 8, yy), line, font=f2, fill=INK)
            yy += 16
        yy += 2
    return y + 135


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    y = draw_kicker(draw, 68)
    y = draw_lead(draw, 6, y + 2, W - 12, LEADS[0])
    y1 = draw_lead(draw, 6, y + 2, (W - 18) // 2, LEADS[1])
    y2 = draw_lead(draw, 6 + (W - 18) // 2 + 6, y + 2, (W - 18) // 2, LEADS[2])
    y = max(y1, y2)
    y = draw_markets(draw, y + 2)
    col_w = (W - 18) // 2
    for row in range(4):
        y1 = draw_region(draw, 6, y + 2, col_w, *REGIONS[row * 2])
        y2 = draw_region(draw, 6 + col_w + 6, y + 2, col_w,
                         *REGIONS[row * 2 + 1])
        y = max(y1, y2)
    y = draw_numbers(draw, y + 2)
    y = draw_map(draw, y + 2)
    y = draw_bottom(draw, y + 2)
    f = load(10, bold=False)
    note = FOOTER
    tw = draw.textlength(note, font=f)
    draw.text(((W - tw) / 2, y + 2), note, font=f, fill=INK)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
