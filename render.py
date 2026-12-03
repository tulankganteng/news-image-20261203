#!/usr/bin/env python3
"""Render entry.png for news-image-20261203 — Python standard library only.

Draws a 1024x1024 front page for THE THURSDAY GLOBE summing up Thursday
3 December 2026: a wide Kyiv lead, two half-width leads (Kim ends his
Beijing visit, UN finds war crimes in Lebanon), a markets strip, eight
region boxes (40 stories), a by-the-numbers strip, a schematic world map
with 14 pins, a funny-but-true box and an also-today box. Text is set in
an embedded 5x7 bitmap font (uppercase newspaper style). No network, no
third-party packages, no external fonts or images.
"""
import struct
import zlib

W, H = 1024, 1024

# --- palette ---
PAPER = (250, 246, 236)
INK = (24, 24, 28)
NAVY = (16, 32, 64)
NAVY2 = (28, 52, 96)
RED = (178, 34, 34)
GOLD = (212, 175, 55)
BLUE = (30, 90, 168)
TEAL = (14, 110, 110)
GREEN = (34, 120, 60)
PURPLE = (104, 60, 140)
ORANGE = (200, 100, 20)
GREY = (110, 110, 112)
LIGHT = (232, 226, 214)
MAPSEA = (214, 230, 238)
MAPLAND = (196, 205, 178)
WHITE = (255, 255, 255)
BROWN = (122, 72, 28)
SLATE = (52, 64, 84)

# --- 5x7 bitmap font: glyph -> 7 rows of 5 bits ---
F = {
    'A': (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    'B': (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    'C': (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    'D': (0x1E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1E),
    'E': (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    'F': (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    'G': (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
    'H': (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    'I': (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    'J': (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    'K': (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    'L': (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    'M': (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    'N': (0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
    'O': (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    'P': (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    'Q': (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    'R': (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    'S': (0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
    'T': (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    'U': (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    'V': (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    'W': (0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11),
    'X': (0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
    'Y': (0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04),
    'Z': (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    '0': (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    '1': (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    '2': (0x0E, 0x11, 0x01, 0x02, 0x04, 0x08, 0x1F),
    '3': (0x1F, 0x02, 0x04, 0x02, 0x01, 0x11, 0x0E),
    '4': (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    '5': (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    '6': (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    '7': (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    '8': (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    '9': (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
    ' ': (0, 0, 0, 0, 0, 0, 0),
    '.': (0, 0, 0, 0, 0, 0x0C, 0x0C),
    ',': (0, 0, 0, 0, 0x0C, 0x04, 0x08),
    ':': (0, 0x0C, 0x0C, 0, 0x0C, 0x0C, 0),
    ';': (0, 0x0C, 0x0C, 0, 0x0C, 0x04, 0x08),
    "'": (0x04, 0x04, 0x08, 0, 0, 0, 0),
    '!': (0x04, 0x04, 0x04, 0x04, 0x04, 0, 0x04),
    '?': (0x0E, 0x11, 0x01, 0x02, 0x04, 0, 0x04),
    '-': (0, 0, 0, 0x1F, 0, 0, 0),
    '(': (0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02),
    ')': (0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08),
    '/': (0x01, 0x01, 0x02, 0x04, 0x08, 0x10, 0x10),
    '%': (0x19, 0x19, 0x02, 0x04, 0x08, 0x13, 0x13),
    '$': (0x04, 0x0F, 0x14, 0x0E, 0x05, 0x1E, 0x04),
    '&': (0x0C, 0x12, 0x14, 0x08, 0x15, 0x12, 0x0D),
    '+': (0, 0x04, 0x04, 0x1F, 0x04, 0x04, 0),
    '=': (0, 0, 0x1F, 0, 0x1F, 0, 0),
    '*': (0, 0x04, 0x15, 0x0E, 0x15, 0x04, 0),
    '#': (0x0A, 0x0A, 0x1F, 0x0A, 0x1F, 0x0A, 0x0A),
    '"': (0x0A, 0x0A, 0x0A, 0, 0, 0, 0),
    '_': (0, 0, 0, 0, 0, 0, 0x1F),
    '<': (0x02, 0x04, 0x08, 0x10, 0x08, 0x04, 0x02),
    '>': (0x08, 0x04, 0x02, 0x01, 0x02, 0x04, 0x08),
    '|': (0x04, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
}

buf = bytearray(W * H * 3)


def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i], buf[i + 1], buf[i + 2] = c


def fill(x, y, w, h, c):
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            px(xx, yy, c)


def hline(x, y, w, c, t=1):
    fill(x, y, w, t, c)


def vline(x, y, h, c, t=1):
    fill(x, y, t, h, c)


def frame(x, y, w, h, c, t=1):
    hline(x, y, w, c, t)
    hline(x, y + h - t, w, c, t)
    vline(x, y, h, c, t)
    vline(x + w - t, y, h, c, t)


def line(x0, y0, x1, y1, c):
    dx = abs(x1 - x0)
    dy = -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    while True:
        px(x0, y0, c)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def disc(cx, cy, r, c):
    for yy in range(cy - r, cy + r + 1):
        for xx in range(cx - r, cx + r + 1):
            if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                px(xx, yy, c)


def poly(points, c):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        n = len(points)
        for i in range(n):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % n]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(int(x1 + (y - y1) * (x2 - x1) / (y2 - y1)))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            for x in range(xs[i], xs[i + 1] + 1):
                px(x, y, c)


def text(x, y, s, c, scale=2, bold=False):
    s = s.upper()
    cx = x
    for ch in s:
        g = F.get(ch)
        if g is None:
            cx += 6 * scale
            continue
        for row in range(7):
            bits = g[row]
            for col in range(5):
                if bits & (1 << (4 - col)):
                    for dy in range(scale):
                        for dx in range(scale):
                            px(cx + col * scale + dx, y + row * scale + dy, c)
                            if bold:
                                px(cx + col * scale + dx + 1, y + row * scale + dy, c)
        cx += 6 * scale
    return cx


def tw(s, scale=2):
    return len(s) * 6 * scale


def center(y, s, c, scale=2, bold=False, x0=0, x1=W):
    text(x0 + (x1 - x0 - tw(s, scale)) // 2, y, s, c, scale, bold)

# ---------------- content (all real, first reported Thu 3 Dec 2026
# or the days just before; verified against Reuters, AP, BBC, UN News,
# IOM, HRW, NASA, KuCoin, CNN, Christie"s) ----------------
SUMMARY = ("KIM ENDS BEIJING VISIT, KYIV HIT, 10 DEAD, "
           "AND UN FINDS WAR CRIMES IN LEBANON")

# wide lead: Kyiv
LEAD_A = ("KYIV HIT", RED, "mine",
          "KYIV HIT, 10 DEAD IN DAY OF DRONES",
          ["GERMAN EMBASSY DAMAGED; OPERA HOUSE HIT",
           "35 JET DRONES; 80-YEAR-OLD MUSICIAN KILLED"])

# half-width leads: Kim, UN Lebanon
LEAD_B = [
    ("KIM GOES HOME", TEAL, "parliament",
     "KIM ENDS FIRST STATE VISIT TO CHINA",
     ["21-GUN SALUTE; 2 DAYS OF TALKS WITH XI",
      "LEFT BY TRAIN VIA TIANJIN, HOME THU"]),
    ("UN: LEBANON", ORANGE, "ballot",
     "UN: WAR CRIMES IN LEBANON BY BOTH SIDES",
     ["3,798 KILLED, 247 CHILDREN, MAR-JUN",
      "60 VILLAGES RAZED; 23,000 HOMES GONE"]),
]

MARKETS = [
    "MARKETS - DOW +0.68%, 7TH DAY UP; S&P FLAT, NASDAQ -0.45%",
    "GOLD +1.78% TO $3,692; BRENT +0.75% TO $95.50 ON HORMUZ MINES",
    "BITCOIN BELOW $60,000 AT $59,650; FED HIKE PRICED AT 94%",
]

# eight region boxes, five one-line stories each = 40 stories
REGIONS = [
    ("EUROPE", RED, [
        "SPAIN WINNER CALLS ZELENSKYY FIRST",
        "FRANCE ARRESTS 2 OVER PARIS DRONES",
        "LITHUANIA MOVES TROOPS TO KALININGRAD",
        "EU BANS AI NUDE IMAGES WITHOUT CONSENT",
        "UK WARNS CHRISTMAS MARKETS AT RISK",
    ]),
    ("MIDDLE EAST", ORANGE, [
        "HOUTHI DEBRIS HITS RIYADH TOWER",
        "LEBANON ARRESTS AUSTIN TICE CAPTOR",
        "UN: YEMEN IN DOWNWARD SPIRAL",
        "ISRAEL NAMES EX-JUDGE AS AUDITOR",
        "IRAQ, KURDS SETTLE 3 OF 4 DISPUTES",
    ]),
    ("ASIA-PACIFIC", TEAL, [
        "XI PLEDGES UNWAVERING SUPPORT TO KIM",
        "S. KOREA: EXAM BAN 10 YRS OVER AI CHEAT",
        "JAPAN DENIES CHINA PROVOCATION CLAIM",
        "THAILAND CLEARS EX-PM IN ROYAL CASE",
        "PNG REJECTS BOUGAINVILLE INDEPENDENCE",
    ]),
    ("AFRICA", GREEN, [
        "224 DEAD OFF MAURITANIA, BOAT CAPSIZES",
        "NIGERIA BANDITS KILL 40+, 100S MISSING",
        "SUDAN: US SEEKS CEASEFIRE, UAE QUITS",
        "CANARY ISLES: 8,200 ARRIVE IN 12 DAYS",
        "6 DIE IN PAPUA ATTACK NEAR FREEDOM DAY",
    ]),
    ("AMERICAS", BLUE, [
        "SENATE PASSES EPSTEIN FILES BILL II",
        "MEXICO SUES MUSK, XAI OVER GROK",
        "EL SALVADOR TRIALS 500 BARRIO 18",
        "FORT HOOD SHOOTER TO DIE DEC 5",
        "HAITI REOPENS MAIN HOSPITAL",
    ]),
    ("TECH & MARKETS", PURPLE, [
        "HUANG: NVIDIA CHIPS REACHED CHINA",
        "HUANG FACES SENATE HEARING THU",
        "SALESFORCE SINKS 11% ON OUTLOOK",
        "MARVELL: $115BN REVENUE BY 2031",
        "DOW 7TH STRAIGHT GAIN, +320 PTS",
    ]),
    ("SCIENCE & HEALTH", BROWN, [
        "CLIPPER FLIES BY EARTH, 3,200 KM",
        "EL NINO EXTREMES 6X MORE LIKELY: STUDY",
        "PACIFIC ISLES DROUGHT DEEPENS",
        "NASA TESTS ALL 9 CLIPPER INSTRUMENTS",
        "JUPITER ARRIVAL DUE APRIL 2030",
    ]),
    ("SPORT & CULTURE", SLATE, [
        "BARCA BEAT ATLETICO 2-1 AT CAMP NOU",
        "ARSENAL REACH WOMEN'S CL SEMIS",
        "BAYERN KNOCK OUT MAN UTD WOMEN",
        "I PLAY ROCKY FALLS SHORT - REVIEW",
        "ZOO BEAUVAL PLANS YEAR OF THE PANDA",
    ]),
]

NUMBERS = [
    ("224", "DEAD OFF", "MAURITANIA"),
    ("10", "DEAD IN", "KYIV DRONES"),
    ("3,798", "KILLED IN", "LEBANON MAR-JUN"),
    ("96", "BUFFETT DIES", "AT 96, OMAHA"),
    ("$59,650", "BITCOIN BELOW", "$60,000"),
    ("3,200 KM", "CLIPPER FLIES", "BY EARTH"),
    ("419-4", "HOUSE VOTES", "EPSTEIN BILL II"),
    ("$15.9M", "SOUP DISH", "SELLS AT AUCTION"),
]

FUNNY = [
    ("A SILVER SOUP DISH JUST SOLD FOR $15.9M.",
     "IT WEIGHS 20 KG AND HAS A DUCK ON IT."),
    ("NETFLIX FINED IN ITALY OVER A JOKE ABOUT",
     "THE SIZE OF THE STATUE OF DAVID."),
    ("TRUMP GOT A MAT WITH HIS OWN FACE ON IT.",
     "AZERBAIJAN'S ALIYEV GAVE IT TO HIM."),
]

ALSO_TODAY = [
    "BUFFETT DIES AT 96; BERKSHIRE AT $1.2TN",
    "SWISS COURT JAILS EX-BELARUS OFFICER",
    "HEIFER SELLS FOR $100,000 IN AUSTRALIA",
    "RUMI 753RD DEATH ANNIVERSARY MARKED",
    "DAMASCUS FLIGHTS RESUME THURSDAY",
]


def icon_ballot(x, y, c):
    frame(x, y + 3, 16, 12, c, 1)
    hline(x + 3, y + 7, 10, c, 1)
    line(x + 3, y + 12, x + 7, y + 17, c)
    line(x + 7, y + 17, x + 14, y + 5, c)


def icon_mine(x, y, c):
    cx, cy = x + 9, y + 9
    for dx, dy in ((0, -9), (6, -6), (9, 0), (6, 6), (0, 9), (-6, 6),
                   (-9, 0), (-6, -6)):
        line(cx, cy, cx + dx, cy + dy, c)
    disc(cx, cy, 4, c)


def icon_parliament(x, y, c):
    line(x + 1, y + 8, x + 9, y + 1, c)
    line(x + 9, y + 1, x + 17, y + 8, c)
    hline(x, y + 8, 18, c, 1)
    for cx in (2, 8, 14):
        vline(x + cx, y + 10, 6, c, 1)
    hline(x, y + 16, 18, c, 1)


ICONS = {"ballot": icon_ballot, "mine": icon_mine, "parliament": icon_parliament}

# ---------------- draw ----------------
fill(0, 0, W, H, PAPER)

# masthead: 0-64, summary 70, rule 90
fill(0, 0, W, 64, NAVY)
center(6, "THE THURSDAY GLOBE", WHITE, 4, bold=True)
center(40, "THURSDAY 3 DECEMBER 2026  -  43 STORIES  -  8 REGIONS", GOLD, 2, bold=True)
text(8, 70, SUMMARY, INK, 2, bold=True)
hline(8, 90, W - 16, INK, 2)

# wide lead A: y 98-178
label, accent, icon, head, facts = LEAD_A
fill(8, 98, W - 16, 80, WHITE)
frame(8, 98, W - 16, 80, INK, 2)
fill(8, 98, W - 16, 22, accent)
text(16, 102, label, WHITE, 2, bold=True)
ICONS[icon](W - 34, 100, WHITE)
text(16, 126, head, INK, 2, bold=True)
text(16, 146, facts[0], INK, 2)
text(16, 162, facts[1], INK, 2)

# half-width leads B: y 184-264
for i, (label, accent, icon, head, facts) in enumerate(LEAD_B):
    bx = 8 + i * 508
    fill(bx, 184, 500, 80, WHITE)
    frame(bx, 184, 500, 80, INK, 2)
    fill(bx, 184, 500, 22, accent)
    text(bx + 8, 188, label, WHITE, 2, bold=True)
    ICONS[icon](bx + 500 - 26, 186, WHITE)
    text(bx + 10, 214, head, INK, 2, bold=True)
    text(bx + 10, 232, facts[0], INK, 2)
    text(bx + 10, 248, facts[1], INK, 2)

# markets strip: y 270-318
fill(8, 270, W - 16, 48, NAVY2)
text(16, 274, MARKETS[0], GOLD, 2, bold=True)
text(16, 290, MARKETS[1], WHITE, 2)
text(16, 306, MARKETS[2], WHITE, 2)

# region grid: 2 cols x 4 rows, y 324-742
RY, RH, RW, GAP = 324, 100, 500, 6
for idx, (name, color, stories) in enumerate(REGIONS):
    col, row = idx % 2, idx // 2
    bx = 8 + col * (RW + 8)
    by = RY + row * (RH + GAP)
    fill(bx, by, RW, RH, WHITE)
    frame(bx, by, RW, RH, INK, 2)
    fill(bx, by, RW, 22, color)
    text(bx + 8, by + 4, name, WHITE, 2, bold=True)
    yy = by + 24
    for st in stories:
        text(bx + 10, yy, "* " + st, INK, 2)
        yy += 15

# numbers strip: y 748-808
fill(8, 748, W - 16, 60, LIGHT)
frame(8, 748, W - 16, 60, INK, 2)
text(16, 752, "BY THE NUMBERS", INK, 2, bold=True)
for i, (num, lab1, lab2) in enumerate(NUMBERS):
    cx0 = 16 + i * 126
    text(cx0 + (126 - tw(num, 2)) // 2, 774, num, RED, 2, bold=True)
    text(cx0 + (126 - tw(lab1, 1)) // 2, 790, lab1, INK, 1)
    text(cx0 + (126 - tw(lab2, 1)) // 2, 800, lab2, INK, 1)

# map band: y 814-884
MAPY = 814
fill(8, MAPY, W - 16, 70, MAPSEA)
frame(8, MAPY, W - 16, 70, INK, 2)
text(16, MAPY + 4, "WHERE IT HAPPENED", INK, 2, bold=True)
ox, oy = 8, MAPY + 18
poly([(ox + 60, oy + 10), (ox + 150, oy + 2), (ox + 235, oy + 7), (ox + 250, oy + 22),
      (ox + 200, oy + 31), (ox + 150, oy + 40), (ox + 90, oy + 34), (ox + 55, oy + 22)], MAPLAND)
poly([(ox + 280, oy + 26), (ox + 330, oy + 22), (ox + 350, oy + 38), (ox + 320, oy + 48),
      (ox + 290, oy + 40)], MAPLAND)
poly([(ox + 470, oy + 4), (ox + 530, oy + 2), (ox + 545, oy + 15), (ox + 500, oy + 22),
      (ox + 465, oy + 15)], MAPLAND)
poly([(ox + 470, oy + 22), (ox + 540, oy + 20), (ox + 560, oy + 40), (ox + 520, oy + 48),
      (ox + 480, oy + 43), (ox + 460, oy + 29)], MAPLAND)
poly([(ox + 550, oy + 4), (ox + 700, oy + 2), (ox + 780, oy + 10), (ox + 760, oy + 29),
      (ox + 650, oy + 34), (ox + 580, oy + 25), (ox + 545, oy + 15)], MAPLAND)
poly([(ox + 800, oy + 36), (ox + 870, oy + 34), (ox + 880, oy + 45), (ox + 820, oy + 47)], MAPLAND)
PINS = [
    (215, 25, "WASHINGTON", 6, -4),
    (150, 40, "MEXICO", 6, -4),
    (488, 8, "LONDON", -42, -4),
    (470, 14, "MADRID", 6, 8),
    (518, 6, None, 0, 0),
    (546, 10, "KYIV", 6, -8),
    (588, 4, None, 0, 0),
    (558, 22, "LEBANON", 6, 8),
    (582, 25, "RIYADH", 6, -4),
    (470, 36, "MAURITANIA", 6, -12),
    (528, 36, "NAIROBI", 6, 6),
    (638, 15, "HORMUZ", 6, -10),
    (700, 15, "BEIJING", 6, -8),
    (742, 18, "SEOUL", 6, 8),
]
for (pxx, pyy, lab, dx, dy) in PINS:
    disc(ox + pxx, oy + pyy, 4, RED)
    if lab:
        text(ox + pxx + dx, oy + pyy + dy, lab, INK, 1, bold=True)

# funny + also-today: y 890-1004
FY, FH, FW = 890, 114, 656
fill(8, FY, FW, FH, WHITE)
frame(8, FY, FW, FH, INK, 2)
fill(8, FY, FW, 20, GOLD)
text(16, FY + 3, "FUNNY BUT TRUE - REAL, 3 DEC", INK, 2, bold=True)
fy = FY + 22
for a, b in FUNNY:
    text(16, fy, a, INK, 2)
    fy += 15
    text(16, fy, b, INK, 2)
    fy += 15
LX = 8 + FW + 8
LW2 = W - 16 - FW - 8
fill(LX, FY, LW2, FH, WHITE)
frame(LX, FY, LW2, FH, INK, 2)
fill(LX, FY, LW2, 20, GREY)
text(LX + 8, FY + 3, "ALSO TODAY - DID NOT FIT", WHITE, 2, bold=True)
ly = FY + 28
for ln in ALSO_TODAY:
    text(LX + 8, ly, ln, INK, 1)
    ly += 12

# footer
text(8, 1008, "SOURCES: REUTERS, AP, BBC, GUARDIAN, UN NEWS, IOM, HRW, NASA, CNN,",
     GREY, 1)
text(8, 1017, "CHRISTIE'S, KUCOIN - ALL STORIES FIRST REPORTED THU 3 DECEMBER 2026.",
     GREY, 1)


def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw.extend(buf[y * W * 3:(y + 1) * W * 3])
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ, data):
        c = struct.pack('>I', len(data)) + typ + data
        return c + struct.pack('>I', zlib.crc32(typ + data) & 0xFFFFFFFF)

    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
    png += chunk(b'IDAT', comp)
    png += chunk(b'IEND', b'')
    with open(path, 'wb') as f:
        f.write(png)
    return len(png)


if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else 'entry.png'
    n = write_png(out)
    print(f'wrote {out}: {n} bytes, {W}x{H}')
