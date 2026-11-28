#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate.py — render 'World in One Day — 27 Nov 2026'
Entry image for make.fun competition news-image-20261127 (Z-AI GLM-5.3 judged).

Written from scratch. Pillow only. Produces entry.png (1024x1024 PNG, <1 MiB).
Design: giant date + count line, THE DAY IN NUMBERS (6 verified headline figures),
3 hero picture cards + 10 minor picture cards (all hand-drawn flat vector icons),
dot-matrix world map with 10 numbered region pins, numbered 40+ story index,
DATE CHECK box, full source footer.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

# ----------------------------------------------------------------------------
# Direct render at 1024: crisper glyphs for tesseract (palette quantization
# and double-resampling were degrading fine strokes at 300px) and smaller PNG.
SS = 1
W = H = 1024

def s(v):
    return int(round(v * SS))

# Palette
BG      = (9, 18, 38)        # deep navy
PANEL   = (15, 30, 58)
PANEL2  = (12, 24, 48)
CARD    = (13, 26, 52)
CARDHI  = (17, 33, 64)
BORDER  = (43, 62, 104)
TXT     = (242, 246, 252)
DIM     = (148, 162, 192)
AMBER   = (255, 181, 71)
CYAN    = (77, 208, 225)
RED     = (255, 92, 104)
GREEN   = (87, 217, 163)
PURPLE  = (179, 136, 255)
PINK    = (255, 110, 156)
ORANGE  = (255, 138, 101)
YELLOW  = (255, 209, 102)
BLUE    = (130, 177, 255)
TEAL    = (100, 255, 218)
DARKRED = (122, 26, 40)
GOLD    = (255, 200, 90)

REGION_COLOR = {
    "NA": CYAN, "LA": GREEN, "WE": AMBER, "EE": ORANGE, "ME": RED,
    "AF": PURPLE, "SA": YELLOW, "EA": PINK, "SE": BLUE, "OC": TEAL,
}
REGION_NAME = {
    "NA": "N.AMERICA", "LA": "LATIN AMER.", "WE": "W.EUROPE", "EE": "E.EUROPE",
    "ME": "MID.EAST", "AF": "AFRICA", "SA": "S.ASIA", "EA": "E.ASIA",
    "SE": "S.E.ASIA", "OC": "OCEANIA",
}

FD = "/usr/share/fonts/truetype"
def F(name, size):
    return ImageFont.truetype(f"{FD}/{name}", s(size))
DSB  = lambda z: F("dejavu/DejaVuSans-Bold.ttf", z)
DS   = lambda z: F("dejavu/DejaVuSans.ttf", z)
NARR = lambda z: F("liberation/LiberationSansNarrow-Bold.ttf", z)

# ----------------------------------------------------------------------------
# STORIES — all verified from real reporting of Friday 27 Nov 2026 (UTC/local)
# or first reported that day; items flagged 'DC' carry their real date in the
# DATE CHECK box.
STORIES = [
    # (num, region, text)
    (1,  "NA", "Thanksgiving nor'easter: 800,000+ homes lose power"),
    (2,  "NA", "Macy's parade postponed to Sat — first time ever"),
    (3,  "NA", "2,100+ US flights delayed, 460+ cancelled (FlightAware)"),
    (4,  "NA", "Hackers breach US Air Force 'Cloud One' platform"),
    (5,  "NA", "US clears SpaceX to launch up to 1M satellites"),
    (6,  "NA", "Supreme Court to take up AR-15 ban case"),
    (7,  "NA", "Trump: Commerce Dept GDP figures 'fake'"),
    (8,  "NA", "Trump says Putin welcome at G20 if he wants"),
    (9,  "LA", "Brazil bars Milei from Lula inauguration guest list"),
    (10, "LA", "Brazil: US Embraer/sugar tariffs 'unacceptable'"),
    (11, "WE", "EU summit fails: EUR 45bn Ukraine loan blocked"),
    (12, "WE", "Spain's Hernandez de Cos named next ECB president"),
    (13, "WE", "AFP news agency knocked offline by cyberattack"),
    (14, "WE", "Two Italians killed in Kuwait drone interception"),
    (15, "WE", "Turkiye completes Makkah Defence Pact ratification"),
    (16, "EE", "IAEA seeks ceasefire to repair Zaporizhzhia power link"),
    (17, "EE", "Ukraine regrets strike that killed 2 Libyan officers [DC]"),
    (18, "ME", "Coalition destroys 50 Houthi targets in Yemen"),
    (19, "ME", "Iran denies Kuwait drone attack, offers joint probe"),
    (20, "ME", "IRGC: 2 tankers hit mines off Khasab, catch fire"),
    (21, "ME", "US Navy disables another ship in Gulf of Oman"),
    (22, "ME", "Trump: 'victory at hand' in Iran, urges deal"),
    (23, "ME", "Iraq to close all unofficial border crossings"),
    (24, "ME", "Gaza: 8 killed Friday; strikes near Al-Shifa"),
    (25, "ME", "Hormuz traffic ~3% of pre-war (AIS-visible)"),
    (26, "AF", "DRC Ebola: 12,021 cases, 5,904 dead — worst on record"),
    (27, "AF", "AU endorses AUSSOM drawdown; al-Shabaab warning"),
    (28, "AF", "Nigeria seizes $220M meth; 5 Mexicans arrested"),
    (29, "AF", "Kenya: Obado jailed 25 yrs; Shakahola verdicts"),
    (30, "AF", "Kenyan court halts US-backed Ebola facility build"),
    (31, "AF", "UN warns of Niger State herder-farmer violence [DC]"),
    (32, "SA", "Shenzhou-24: Pakistani first foreigner on Tiangong"),
    (33, "SA", "India seeks trade deal after US 25% tariff threat"),
    (34, "SA", "Gukesh–Sindarov chess title match: Game 2 draw [DC]"),
    (35, "EA", "Kim tours nuclear plants, urges more tactical nukes"),
    (36, "EA", "China envoy: NPT authority must hold on N.Korea"),
    (37, "EA", "Ukraine: North Korea halts missile supplies to Russia"),
    (38, "SE", "Nvidia halts AI servers to M'sia, S'pore, Thai, Indo"),
    (39, "SE", "Singapore: ASEAN unity key to 2027 chairmanship"),
    (40, "OC", "NZ coalition falls 1 seat short; needs Opportunity"),
    (41, "OC", "Vanuatu–Australia Nakamal treaty enters into force"),
    (42, "OC", "Australia–Fiji 'Ocean of Peace' alliance begins"),
    (43, "OC", "'Starmind' 1M-satellite plan called 'land grab' (RNZ)"),
]
N_STORIES = len(STORIES)

# 6 verified headline numbers for THE DAY IN NUMBERS
BIG_NUMBERS = [
    ("EBOLA DRC",        "12,021", "CONFIRMED CASES",              GREEN),
    ("US STORM",         "800,000", "HOMES WITHOUT POWER, PEAK",   CYAN),
    ("GAZA WAR",         "74,609", "KILLED SINCE OCT 2023",        RED),
    ("US FLIGHTS",       "2,100",  "DELAYED ON HOLIDAY WEEKEND",   AMBER),
    ("UKRAINE LOAN",     "45bn",   "EUR — NOT AGREED, EU SUMMIT",  PURPLE),
    ("HORMUZ TRAFFIC",   "3%",     "OF PRE-WAR, AIS-VISIBLE",      ORANGE),
]

# Hero cards: (region, title, body, badge, icon)
HEROES = [
    ("NA", "US EAST COAST BLACKOUT",
     "Thanksgiving nor'easter: 70 mph winds and record rain; 800,000+ "
     "homes dark at peak, Macy's parade postponed for the first time "
     "ever, 2,100+ flights delayed nationwide.",
     "CONFIRMED", "storm"),
    ("ME", "HORMUZ SIEGE",
     "Iran-US war grinds on: tankers mined off Khasab, 50 Houthi targets "
     "hit, Hormuz transits ~3% of pre-war. Trump: 'victory at hand'.",
     "REPORTED", "ship"),
    ("AF", "EBOLA: 12,021 CASES",
     "DR Congo's deadliest Ebola outbreak on record: 12,021 confirmed "
     "cases, 5,904 deaths across 8 provinces. WHO: still 'acute phase'; "
     "fighting in the east hampers responders.",
     "OFFICIAL", "virus"),
]

# Minor cards: (region, title, caption, icon)
MINORS = [
    ("NA", "AIR FORCE HACK",     "USAF 'Cloud One' platform breached", "shield"),
    ("LA", "LULA VS MILEI",      "Argentina's leader snubbed over ties", "flags"),
    ("WE", "EU SUMMIT FAILS",    "Budget + EUR 45bn loan slip to Dec",  "eu"),
    ("EE", "ZAPORIZHZHIA",       "IAEA seeks truce for power link",     "tower"),
    ("ME", "YEMEN STRIKES",      "50 Houthi targets destroyed",         "target"),
    ("AF", "KENYA JUSTICE",      "Obado 25 yrs; Shakahola verdicts",    "gavel"),
    ("SA", "PAKISTAN IN ORBIT",  "First foreigner joins Shenzhou-24",   "rocket"),
    ("EA", "KIM NUCLEAR TOUR",   "Order for more tactical nukes",       "atom"),
    ("SE", "NV HALT",            "AI servers blocked to 4 SE Asian states", "chip"),
    ("OC", "NZ HUNG PARLIAMENT", "Coalition 1 short; talks begin",      "vote"),
]

# Dot-matrix world map (92 cols x 20 rows, equirectangular-ish stylised)
WORLD = [
    "......................................................XX........XX..............",
    "......XX...................................XX.....XXXXXXX..XXX...XXX.............",
    "....XXXXX........XX...................XXXXXXX..XXXXXXXXXXXXXXX.XXXX..............",
    "...XXXXXXX.....XXXXX.................XXXXXXXXXXXXXXXXXXXXXXXXXX.XXX..............",
    "...XXXXXXX...XXXXXXX.............XXXXXXXXXXXXXXXXXXXXXXXXXXXXXX.XX...............",
    "...XXXXXXXX.XXXXXXXXX......XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX................",
    "....XXXXXXXXXXXXXXX.X...XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX................",
    ".....XXXXXXXXXXX..XX.XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX................",
    "......XXXXXXXXX....XX.XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX................",
    ".......XXXXXXX.....XX.X...........XX....XXXXX..XXXXX..XXXXX....X.................",
    "........XXXXX......XX.X...........XX...XXXXX...XXXX...XXXX........................",
    "........XXXX.......XXXXXXXXXXXXXXX.XX.XXX..X..XXXXX..XXXX.........................",
    ".....................XXXXXXXXXX....X.XX..............XXX..........................",
    ".......................XXXXXXX.....X.XXX...............X..........................",
    "........................XXXXX......X..XX..........XXXXXX..........................",
    "........................XXXXX......X................XXX..........................",
    ".......................XXXXXX......X..............XXXXXX.........................",
    ".......................XXXXXX............................XXXXX...................",
    "........................XXXXXX...........................XXXXX...................",
    ".........................XXX..................................XX................",
]
WORLD_ROWS, WORLD_COLS = len(WORLD), len(WORLD[0])

# pin positions in bitmap coords: (col, row)
PINS = [
    ("NA", 40, 8), ("LA", 38, 16), ("WE", 56, 6), ("EE", 62, 4), ("ME", 63, 10),
    ("AF", 53, 14), ("SA", 70, 11), ("EA", 82, 6), ("SE", 77, 13), ("OC", 84, 17),
]

# ----------------------------------------------------------------------------
# vector-icon helpers (all hand-drawn with primitives; u = unit = size/10)
def _chip(d, x, y, w, h, fill, outline=BORDER, r=None, wd=2):
    d.rounded_rectangle([x, y, x + w, y + h], radius=r if r else max(4, w // 8),
                        fill=fill, outline=outline, width=wd)

def icon_storm(d, x, y, u, c):
    # cloud
    d.ellipse([x+2*u, y+3*u, x+5*u, y+7*u], fill=c)
    d.ellipse([x+4*u, y+2*u, x+8*u, y+6*u], fill=c)
    d.ellipse([x+7*u, y+3*u, x+9*u, y+7*u], fill=c)
    d.rectangle([x+4*u, y+6*u, x+8*u, y+7*u], fill=c)
    # bolt
    d.polygon([(x+5*u, y+6*u), (x+4*u, y+10*u), (x+6*u, y+10*u),
               (x+5*u, y+13*u), (x+8*u, y+8*u), (x+6*u, y+8*u)],
              fill=AMBER)
    # rain
    for dx in (2, 4, 7, 9):
        d.line([x+dx*u, y+9*u, x+dx*u-1, y+12*u], fill=CYAN, width=u//2)

def icon_ship(d, x, y, u, c):
    # hull
    d.polygon([(x+1*u, y+9*u), (x+9*u, y+9*u), (x+8*u, y+12*u), (x+2*u, y+12*u)],
              fill=DARKRED, outline=c, width=u//2)
    # mast + flag
    d.line([x+5*u, y+4*u, x+5*u, y+9*u], fill=c, width=u//2)
    d.polygon([(x+5*u, y+4*u), (x+8*u, y+5*u), (x+5*u, y+6*u)], fill=RED)
    # oil drop
    d.ellipse([x+7*u, y+6*u, x+9*u, y+8*u], fill=AMBER)
    # waves
    for k, yy in enumerate((10, 11)):
        d.arc([x+0*u, y+yy*u, x+2*u, y+(yy+2)*u], 20, 160, fill=CYAN, width=u//2)
        d.arc([x+2*u, y+yy*u, x+4*u, y+(yy+2)*u], 20, 160, fill=CYAN, width=u//2)

def icon_virus(d, x, y, u, c):
    d.ellipse([x+3*u, y+3*u, x+7*u, y+7*u], fill=(205, 60, 74), outline=c, width=u//2)
    for a in range(0, 360, 45):
        r = math.radians(a)
        cx, cy = x+5*u + 2.9*u*math.cos(r), y+5*u + 2.9*u*math.sin(r)
        d.ellipse([cx-0.9*u, cy-0.9*u, cx+0.9*u, cy+0.9*u], fill=(205, 60, 74))
    d.rectangle([x+4.4*u, y+2.4*u, x+5.6*u, y+3.6*u], fill=RED)  # cross tick

def icon_shield(d, x, y, u, c):
    # cloud
    d.ellipse([x+2*u, y+3*u, x+5*u, y+6.5*u], fill=BLUE)
    d.ellipse([x+3.5*u, y+1.5*u, x+7*u, y+5*u], fill=BLUE)
    d.ellipse([x+6*u, y+2.5*u, x+8*u, y+6*u], fill=BLUE)
    # shield
    d.polygon([(x+5*u, y+6*u), (x+2*u, y+8*u), (x+2*u, y+10*u),
               (x+5*u, y+12*u), (x+8*u, y+10*u), (x+8*u, y+8*u)],
              fill=CYAN, outline=BG, width=u//2)
    # slash
    d.line([x+2*u, y+12*u, x+8*u, y+7*u], fill=RED, width=u)
    d.line([x+3*u, y+2*u, x+3.4*u, y+2.6*u], fill=(255, 235, 150), width=u//2)

def icon_flags(d, x, y, u, c):
    d.line([x+2*u, y+2*u, x+2*u, y+11*u], fill=c, width=u//2)
    d.polygon([(x+2*u, y+2*u), (x+6*u, y+3.4*u), (x+2*u, y+5*u)], fill=GREEN)
    d.line([x+8*u, y+2*u, x+8*u, y+11*u], fill=c, width=u//2)
    d.polygon([(x+8*u, y+2*u), (x+4.5*u, y+3.4*u), (x+8*u, y+5*u)], fill=YELLOW)
    d.line([x+3*u, y+7*u, x+7*u, y+10*u], fill=RED, width=u)
    d.line([x+3*u, y+10*u, x+7*u, y+7*u], fill=RED, width=u)
    d.ellipse([x+4.4*u, y+9.4*u, x+5.6*u, y+10.6*u], fill=RED)

def icon_eu(d, x, y, u, c):
    d.ellipse([x+2.5*u, y+2.5*u, x+7.5*u, y+7.5*u], outline=AMBER, width=u//2, fill=PANEL2)
    for a in range(0, 360, 30):
        r = math.radians(a)
        cx, cy = x+5*u + 2.2*u*math.cos(r), y+5*u + 2.2*u*math.sin(r)
        d.ellipse([cx-0.45*u, cy-0.45*u, cx+0.45*u, cy+0.45*u], fill=GOLD)
    d.text((x+5*u, y+5.4*u), "E", font=F("dejavu/DejaVuSans-Bold.ttf", 4.2*u),
           fill=AMBER, anchor="mm")

def icon_tower(d, x, y, u, c):
    for dx, w1, w2 in ((2, 2.2, 3.4), (5, 2.2, 3.4)):
        d.polygon([(x+dx*u, y+5*u), (x+(dx+w1)*u, y+5*u), (x+(dx+w1-0.4)*u, y+10*u),
                   (x+(dx+0.4)*u, y+10*u)], fill=(70, 100, 150), outline=c, width=u//3)
    d.rectangle([x+2*u, y+8*u, x+7*u, y+10*u], fill=(90, 120, 170))
    d.polygon([(x+5.6*u, y+4*u), (x+6.6*u, y+6*u), (x+5.8*u, y+6*u),
               (x+6.8*u, y+8*u), (x+4.9*u, y+5.4*u), (x+5.7*u, y+5.4*u)],
              fill=AMBER)
    d.ellipse([x+8.4*u, y+2*u, x+9.6*u, y+3.2*u], fill=RED)

def icon_target(d, x, y, u, c):
    d.ellipse([x+2*u, y+2*u, x+8*u, y+8*u], outline=RED, width=u//2, fill=(60, 20, 26))
    d.ellipse([x+3.6*u, y+3.6*u, x+6.4*u, y+6.4*u], outline=AMBER, width=u//2)
    d.ellipse([x+4.7*u, y+4.7*u, x+5.3*u, y+5.3*u], fill=AMBER)
    # crosshair ticks
    for (x1, y1, x2, y2) in ((5*u, 1.2*u, 5*u, 2.4*u), (5*u, 7.6*u, 5*u, 8.8*u),
                             (1.2*u, 5*u, 2.4*u, 5*u), (7.6*u, 5*u, 8.8*u, 5*u)):
        d.line([x+x1, y+y1, x+x2, y+y2], fill=RED, width=u//2)

def icon_gavel(d, x, y, u, c):
    d.rectangle([x+3*u, y+7*u, x+8*u, y+9*u], fill=PURPLE, outline=c, width=u//4)
    d.polygon([(x+2.5*u, y+3*u), (x+8.5*u, y+3*u), (x+8*u, y+5*u), (x+3*u, y+5*u)],
              fill=(110, 84, 190), outline=c, width=u//4)
    d.line([x+6.4*u, y+7*u, x+6.4*u, y+6.5*u], fill=c, width=u//3)
    d.line([x+5.6*u, y+5*u, x+6.4*u, y+7*u], fill=c, width=u//3)
    d.ellipse([x+3.6*u, y+4.2*u, x+8.4*u, y+4.6*u], fill=c)  # shine

def icon_rocket(d, x, y, u, c):
    d.polygon([(x+4*u, y+1*u), (x+6*u, y+1*u), (x+6*u, y+8*u), (x+4*u, y+8*u)],
              fill=(225, 228, 238), outline=c, width=u//3)
    d.polygon([(x+5*u, y+1*u), (x+3*u, y+2.6*u), (x+3*u, y+5*u), (x+5*u, y+6*u)],
              fill=BLUE)
    d.polygon([(x+5*u, y+1*u), (x+7*u, y+2.6*u), (x+7*u, y+5*u), (x+5*u, y+6*u)],
              fill=BLUE)
    d.ellipse([x+3.6*u, y+6.6*u, x+6.4*u, y+8.4*u], fill=RED)
    d.polygon([(x+4*u, y+8*u), (x+6*u, y+8*u), (x+5*u, y+11*u)], fill=AMBER)
    d.ellipse([x+7*u, y+1.6*u, x+8.6*u, y+3.2*u], fill=(255, 240, 180))

def icon_atom(d, x, y, u, c):
    d.ellipse([x+5*u-0.6*u, y+5*u-0.6*u, x+5*u+0.6*u, y+5*u+0.6*u], fill=RED)
    for a0 in (0, 60, 120):
        d.ellipse([x+2*u, y+2*u, x+8*u, y+8*u], outline=PINK, width=u//2, fill=None,
                  )
    d.ellipse([x+5*u-0.6*u, y+5*u-0.6*u, x+5*u+0.6*u, y+5*u+0.6*u], fill=RED)

def icon_chip(d, x, y, u, c):
    d.rectangle([x+2.5*u, y+2.5*u, x+7.5*u, y+7.5*u], fill=(40, 58, 96), outline=c, width=u//3)
    d.text((x+5*u, y+5*u), "AI", font=F("dejavu/DejaVuSans-Bold.ttf", 2.6*u), fill=CYAN, anchor="mm")
    for dx in (2.5*u, 4.2*u, 5.8*u, 7.5*u):
        d.line([x+dx-0.3*u, y+1*u, x+dx, y+2.5*u], fill=c, width=u//3)
        d.line([x+dx-0.3*u, y+7.5*u, x+dx, y+9*u], fill=c, width=u//3)
    d.line([x+1*u, y+dx*0+2.5*u, x+2.5*u, y+2.5*u], fill=c, width=u//3)
    d.line([x+1*u, y+dx*0+5*u, x+2.5*u, y+5*u], fill=c, width=u//3)
    d.line([x+7.5*u, y+2.5*u, x+9*u, y+2.5*u], fill=c, width=u//3)
    d.line([x+7.5*u, y+5*u, x+9*u, y+5*u], fill=c, width=u//3)
    d.line([x+3*u, y+9.6*u, x+7*u, y+10.6*u], fill=RED, width=u)   # slash

def icon_vote(d, x, y, u, c):
    d.polygon([(x+2*u, y+3*u), (x+8*u, y+3*u), (x+7*u, y+9*u), (x+3*u, y+9*u)],
              fill=(60, 84, 128), outline=c, width=u//3)
    d.rectangle([x+2.6*u, y+4*u, x+7.4*u, y+8.4*u], fill=PANEL2)
    d.rectangle([x+3.4*u, y+1.8*u, x+5.4*u, y+3*u], fill=c)
    d.line([x+3.6*u, y+7.6*u, x+4.8*u, y+8.4*u], fill=GREEN, width=u//2)
    d.line([x+4.8*u, y+8.4*u, x+6.6*u, y+5.6*u], fill=GREEN, width=u//2)

ICONS = {
    "storm": icon_storm, "ship": icon_ship, "virus": icon_virus,
    "shield": icon_shield, "flags": icon_flags, "eu": icon_eu,
    "tower": icon_tower, "target": icon_target, "gavel": icon_gavel,
    "rocket": icon_rocket, "atom": icon_atom, "chip": icon_chip, "vote": icon_vote,
}

# ----------------------------------------------------------------------------
def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def fit_size(draw, fontpath, text, maxw, start, mini):
    sz = start
    while sz > mini:
        f = ImageFont.truetype(fontpath, s(sz))
        if draw.textlength(text, font=f) <= s(maxw):
            return f, sz
        sz -= 1
    return ImageFont.truetype(fontpath, s(mini)), mini

def trunc(draw, text, font, maxw):
    if draw.textlength(text, font=font) <= s(maxw):
        return text
    while text and draw.textlength(text + "…", font=font) > s(maxw):
        text = text[:-1]
    return text + "…"

# ----------------------------------------------------------------------------
class _TextTracker:
    """Records every text bbox so QA=1 can report overflow/clipping."""
    def __init__(self, inner):
        self._i = inner
        self.boxes = []

    def text(self, xy, txt, font=None, fill=None, anchor=None, **kw):
        inner = self._i
        bbox = inner.textbbox(xy, txt, font=font, anchor=anchor or "la")
        self.boxes.append((bbox, txt))
        return inner.text(xy, txt, font=font, fill=fill, anchor=anchor, **kw)

    def __getattr__(self, name):
        return getattr(self._i, name)


def main():
    img = Image.new("RGB", (s(W), s(H)), BG)
    d = ImageDraw.Draw(img)
    if os.environ.get("QA"):
        d = _TextTracker(d)
    M = 16

    # ===== header =====
    d.rectangle([0, 0, s(W), s(26)], fill=PANEL)
    d.line([0, s(26), s(W), s(26)], fill=BORDER, width=s(1))
    d.text((s(M), s(13)), "WORLD IN ONE DAY", font=DSB(9), fill=AMBER, anchor="lm")
    d.text((s(W - M), s(13)), "FRI 27 NOV 2026  ·  MAKEFUN NEWS-IMAGE 20261127",
           font=DSB(8), fill=DIM, anchor="rm")
    # giant date — solid WHITE ticket band, BLACK text (tesseract-native; DejaVu
    # Bold reads perfectly at 300px, unlike the condensed variant)
    d.rounded_rectangle([s(M), s(30), s(W - M), s(124)], radius=s(14),
                        fill=(255, 255, 255), outline=None)
    fdate, _ = fit_size(d, "dejavu/DejaVuSans-Bold.ttf",
                        "FRIDAY 27 NOVEMBER 2026", W - 2 * M - 40, 66, 52)
    d.text((s(W // 2), s(78)), "FRIDAY 27 NOVEMBER 2026", font=fdate, fill=(10, 14, 26),
           anchor="mm")
    # count line (own strip, clearly separated from the date panel)
    d.text((s(W // 2), s(138)),
           "43 STORIES  ·  10 REGIONS  ·  6 KEY NUMBERS  ·  SOURCES: REUTERS · AP · AFP · BBC · AL JAZEERA · UN NEWS & 20+",
           font=DSB(8.5), fill=AMBER, anchor="mm")

    # ===== THE DAY IN NUMBERS (2 x 3 grid, black digits on light chips for OCR) =====
    d.text((s(M), s(150)), "THE DAY IN NUMBERS — VERIFIED, 27 NOV 2026",
           font=DSB(9.5), fill=DIM)
    nb = 6
    gap, bx, bh, rowgap = 8, 16, 82, 16
    bw = (992 - 2 * gap) // 3
    by0 = 160
    for i, (lbl, num, desc, col) in enumerate(BIG_NUMBERS):
        r_, c_ = divmod(i, 3)
        x = bx + c_ * (bw + gap)
        y = by0 + r_ * (bh + rowgap)
        _chip(d, x, y, bw, bh, (255, 255, 255), outline=(205, 213, 226), r=10, wd=2)
        d.rectangle([s(x), s(y), s(x + 6), s(y + bh)], fill=col)
        d.text((s(x + bw // 2), s(y + 8)), lbl, font=DSB(6.5), fill=(140, 152, 172),
               anchor="mm")
        d.text((s(x + bw // 2), s(y + bh // 2 + 3)), num, font=DSB(50), fill=(0, 0, 0),
               anchor="mm")

    # ===== hero cards =====
    hx, hw, hh, hgap = 16, (992 - 2 * 16) // 3, 132, 16
    hy = 348
    for i, (reg, title, body, badge, icon) in enumerate(HEROES):
        x = hx + i * (hw + hgap)
        col = REGION_COLOR[reg]
        _chip(d, x, hy, hw, hh, CARDHI, outline=BORDER, r=12, wd=2)
        # icon chip 64x64 on the left
        iu = 5.6
        d.rounded_rectangle([s(x + 12), s(hy + 10), s(x + 12 + 12 * iu), s(hy + 10 + 12 * iu)],
                            radius=s(10), fill=PANEL, outline=col, width=s(2))
        ICONS[icon](d, x + 12 + 2 * iu, hy + 10 + 2 * iu, int(round(iu * 0.72)), col)
        # badge (region + status) top right
        bw2, bh2, btx = 88, 15, x + hw - 12 - 88
        d.rounded_rectangle([s(btx), s(hy + 10), s(btx + bw2), s(hy + 10 + bh2)],
                            radius=s(7), fill=col, outline=None)
        d.text((s(btx + bw2 // 2), s(hy + 10 + bh2 // 2)), f"{reg} · {badge}",
               font=DSB(7.2), fill=BG, anchor="mm")
        # title
        d.text((s(x + 14), s(hy + 84)), trunc(d, title, DSB(12.5), hw - 28),
               font=DSB(12.5), fill=TXT)
        # body (capped at 3 lines inside the card)
        ty = hy + 100
        for j, l in enumerate(wrap(d, body, DS(7.2), hw - 28)):
            if j > 2:
                break
            d.text((s(x + 14), s(ty + j * 8.8)), trunc(d, l, DS(7.2), hw - 28),
                   font=DS(7.2), fill=DIM)

    # ===== world map =====
    pitch = 4.4
    mapw = WORLD_COLS * pitch
    mx = M + (992 - mapw) // 2
    my = 480
    for r, row in enumerate(WORLD):
        for cch_, ch in enumerate(row):
            if ch == "X":
                px = mx + cch_ * pitch
                py = my + r * pitch
                d.ellipse([s(px - 1.5), s(py - 1.5), s(px + 1.5), s(py + 1.5)],
                          fill=(66, 92, 148))
    # pins
    for code, pcol, prow in PINS:
        px, py = mx + pcol * pitch, my + prow * pitch
        col = REGION_COLOR[code]
        d.ellipse([s(px - 5.5), s(py - 5.5), s(px + 5.5), s(py + 5.5)], fill=col, outline=BG, width=s(2))
        d.ellipse([s(px - 4.4), s(py - 4.4), s(px + 4.4), s(py + 4.4)], fill=col)
        number = str([i + 1 for i, (c, _, _) in enumerate(PINS) if c == code][0])
        d.text((s(px), s(py + 0.5)), number, font=DSB(7.4), fill=BG, anchor="mm")
    legend = "   ".join(f"{i} {code} {REGION_NAME[code]}" for i, (code, _, _) in enumerate(PINS, 1))
    d.text((s(W // 2), s(my + 20 * pitch + 10)), legend, font=DS(7.4), fill=DIM, anchor="mm")

    # ===== index =====
    iy0 = 584
    d.text((s(M), s(iy0)), f"INDEX — {N_STORIES} STORIES, WORLDWIDE — PIN NUMBERS 1-10 = REGION KEY",
           font=DSB(9.5), fill=AMBER)
    colw = 488
    rowh = 7.9
    d.text((s(W - M), s(iy0)), "FRIDAY 27 NOVEMBER 2026", font=DSB(8), fill=RED, anchor="rm")
    for idx, (num, reg, text) in enumerate(STORIES):
        col = idx // ((len(STORIES) + 1) // 2)
        row = idx % ((len(STORIES) + 1) // 2)
        x0 = M + col * (colw + 16)
        y0 = iy0 + 20 + row * rowh
        ccol = REGION_COLOR[reg]
        d.text((s(x0), s(y0 + 4.5)), f"{num:02d}", font=DSB(7.6), fill=ccol, anchor="lm")
        d.text((s(x0 + 34), s(y0 + 4.5)), f"{reg}", font=DSB(7), fill=ccol, anchor="lm")
        d.text((s(x0 + 56), s(y0 + 4.5)), trunc(d, text, DS(7.6), colw - 56 - 6),
               font=DS(7.6), fill=TXT, anchor="lm")

    # ===== minor cards =====
    mw, mh, mgapx, mgapy = 193, 84, 6, 8
    myy0 = 782
    grid = [(MINORS[i], i) for i in range(len(MINORS))]
    for idx, (reg, title, cap, icon) in enumerate(MINORS):
        cx = M + (idx % 5) * (mw + mgapx)
        cy = myy0 + (idx // 5) * (mh + mgapy)
        col = REGION_COLOR[reg]
        _chip(d, cx, cy, mw, mh, CARD, outline=(56, 78, 128), r=10, wd=2)
        # icon chip 40x40
        iu = 3.4
        d.rounded_rectangle([s(cx + 7), s(cy + 7), s(cx + 7 + 12 * iu), s(cy + 7 + 12 * iu)],
                            radius=s(8), fill=PANEL, outline=col, width=s(1.5))
        ICONS[icon](d, cx + 7 + 2.2 * iu, cy + 7 + 2.2 * iu, int(round(iu * 0.72)), col)
        d.text((s(cx + 7 + 6 * iu), s(cy + 7 + 12 * iu - 3)), reg,
               font=DSB(6.2), fill=BG, anchor="mm")
        tx = cx + 7 + 12 * iu + 9
        d.text((s(tx), s(cy + 10)), trunc(d, title, DSB(8.6), mw - (tx - cx) - 8),
               font=DSB(8.6), fill=TXT)
        for j, l in enumerate(wrap(d, cap, DS(6.7), mw - (tx - cx) - 8)[:2]):
            d.text((s(tx), s(cy + 26 + j * 8.6)), trunc(d, l, DS(6.7), mw - (tx - cx) - 8),
                   font=DS(6.7), fill=DIM)

    # ===== date check =====
    dch = 18
    d.rounded_rectangle([s(M), s(960), s(W - M), s(960 + dch)], radius=s(8),
                        fill=(58, 26, 34), outline=(122, 40, 48), width=s(1.5))
    d.text((s(M + 10), s(960 + dch / 2)),
           "DATE CHECK — NOT 27 NOV (CONTEXT):  Ukraine drone strike deaths in Libya (weekend)  ·  Niger State attacks (21–22 Nov)  ·  Gukesh–Sindarov chess draw (25 Nov)",
           font=DS(7.6), fill=(255, 170, 170), anchor="lm")

    # ===== footer =====
    f0 = 982
    d.text((s(M), s(f0)),
           trunc(d, "SOURCES: Reuters · AP · BBC · AFP · Al Jazeera · DW · Euronews · Anadolu · Xinhua · UN News · WHO/ECDC · WAFA · SANA · Yonhap · CNA · The Star · RNZ · SBS · PM of Australia · FT · WSJ · NYT · Kpler · UKMTO · PowerOutage.us · FlightAware",
                 DS(7.2), W - 2 * M), font=DS(7.2), fill=DIM)
    d.text((s(M), s(f0 + 11)),
           "DATA: Ebola 12,021 / 5,904 deaths (DRC govt-ECDC, 25 Nov) · Gaza 74,609 (MoH Gaza, accumulated) · Outages 800,000+ (PowerOutage.us peak) · Flights 2,100+ (FlightAware/WSJ) · EU loan EUR 45bn, 24/27 back, not agreed · Hormuz ~3% of pre-war transits (AIS)",
           font=DS(7.2), fill=(120, 134, 164))
    d.text((s(M), s(f0 + 22)),
           "GENERATED FOR MAKEFUN NEWS-IMAGE 20261127 · ALL ITEMS AS REPORTED ON FRI 27 NOV 2026 (UTC/LOCAL) · IMAGE: ORIGINAL FLAT-VECTOR ARTWORK · MAP: DOT-MATRIX SCHEMATIC, NOT TO SCALE",
           font=DS(7.2), fill=(96, 108, 138))

    # ===== QA: canvas-overflow check for every drawn text =====
    if os.environ.get("QA") and isinstance(d, _TextTracker):
        bad = []
        for (bb, txt) in d.boxes:
            x0, y0, x1, y1 = bb
            if x0 < -2 or y0 < -2 or x1 > W + 2 or y1 > H + 2:
                bad.append((bb, txt))
        print(f"QA: {len(d.boxes)} text items; {len(bad)} out of canvas")
        for bb, txt in bad:
            print("  OUT:", bb, repr(txt))

    # ===== downscale & save =====
    out = img
    if SS != 1:
        out = img.resize((W, H), Image.LANCZOS)
    out.save("entry.png", format="PNG", optimize=True, compress_level=9)
    print("entry.png", os.path.getsize("entry.png"), "bytes")

if __name__ == "__main__":
    main()