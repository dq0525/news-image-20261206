#!/usr/bin/env python3
"""One page of newspaper for Sunday 6 December 2026.

A single 1024x1024 page holds the day in print: a masthead, a small
schematic world map with numbered pins, a lead story with a drawn scene,
six picture cards, six short rows and a closing ticker. Pillow and the
DejaVu faces do all the drawing; the script reads no files but the fonts,
touches no network, consults no clock and takes no random input, so two
runs write the same bytes.

Run: python3 generate.py
Writes: entry.png, next to this script.
"""

from math import cos, pi, sin

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024

PALETTE = {
    "paper": "#f7f3ea",
    "ink": "#14213d",
    "red": "#b3261e",
    "gold": "#c9a227",
    "mist": "#dbe7f3",
    "sea": "#cbdeee",
    "leaf": "#7a946e",
    "white": "#ffffff",
    "body": "#1e1e1e",
    "grey": "#6e6e6e",
    "pine": "#2e6e3e",
}


def to_rgb(code):
    return (int(code[1:3], 16), int(code[3:5], 16), int(code[5:7], 16))


PAINT = {name: to_rgb(code) for name, code in PALETTE.items()}

FONT_DIR = "/usr/share/fonts/truetype/dejavu/DejaVuSans"


def typeface(bold, size):
    face = FONT_DIR + ("-Bold.ttf" if bold else ".ttf")
    return ImageFont.truetype(face, size)


def fit_lines(draw, text, face, width):
    """Greedy word wrap: lines that fit inside width."""
    lines = []
    current = ""
    for word in text.split(" "):
        candidate = (current + " " + word).strip()
        if draw.textlength(candidate, font=face) <= width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def write_block(draw, x, y, text, face, color, width, lead=1.25):
    """Write wrapped text from (x, y); return the next free y."""
    for line in fit_lines(draw, text, face, width):
        draw.text((x, y), line, font=face, fill=color)
        y += int(face.size * lead)
    return y


def number_disc(draw, cx, cy, n, r=12):
    """Red disc with a white number, centred on (cx, cy)."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PAINT["red"])
    face = typeface(True, 2 * r - 9)
    label = str(n)
    draw.text((cx - draw.textlength(label, font=face) / 2, cy - r + 3),
              label, font=face, fill=PAINT["white"])


def burst(draw, cx, cy, r, color):
    """Twelve-point starburst, for blasts and explosions."""
    points = []
    for k in range(12):
        ang = -pi / 2 + k * pi / 6
        points.append((cx + r * cos(ang), cy + r * sin(ang)))
        ang += pi / 12
        points.append((cx + r * 0.45 * cos(ang), cy + r * 0.45 * sin(ang)))
    draw.polygon(points, fill=color)


page = Image.new("RGB", (PAGE, PAGE), PAINT["paper"])
draw = ImageDraw.Draw(page)

# ---------------------------------------------------------------- masthead
draw.rectangle([0, 0, PAGE, 104], fill=PAINT["ink"])
draw.text((36, 16), "THE WORLD IN ONE IMAGE", font=typeface(True, 44),
          fill=PAINT["white"])
draw.text((36, 64), "SUNDAY  6  DECEMBER  2026", font=typeface(True, 30),
          fill=PAINT["gold"])
draw.rectangle([PAGE - 218, 20, PAGE - 36, 84], outline=PAINT["gold"],
               width=3)
draw.text((PAGE - 200, 30), "WORLD", font=typeface(True, 26),
          fill=PAINT["white"])
draw.text((PAGE - 200, 58), "NEWS", font=typeface(True, 26),
          fill=PAINT["white"])

# -------------------------------------------------------------- world map
MAP_X, MAP_Y, MAP_W, MAP_H = 36, 116, 952, 96
draw.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H],
               fill=PAINT["sea"], outline=PAINT["ink"], width=2)
SCALE_X = (MAP_W - 16) / 360.0
SCALE_Y = (MAP_H - 12) / 130.0


def project(lon, lat):
    return (MAP_X + 8 + (lon + 170) * SCALE_X,
            MAP_Y + 6 + (75 - lat) * SCALE_Y)


# Rough continent outlines, as (lon, lat) corners; the map is schematic.
CONTINENTS = [
    [(-165, 65), (-140, 70), (-120, 71), (-100, 73),
     (-85, 70), (-70, 60), (-55, 50), (-65, 44),
     (-75, 35), (-81, 25), (-90, 20), (-97, 16),
     (-105, 20), (-117, 30), (-125, 42), (-130, 55), (-155, 58)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5),
     (-35, -8), (-40, -20), (-48, -28), (-58, -38),
     (-65, -45), (-70, -52), (-73, -40), (-72, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51),
     (5, 53), (8, 57), (10, 59), (18, 56),
     (21, 55), (28, 59), (30, 60), (24, 65),
     (18, 70), (12, 71), (5, 60), (-5, 58), (-10, 50)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37),
     (20, 32), (30, 31), (35, 28), (40, 15),
     (48, 11), (51, 12), (43, 0), (40, -10),
     (35, -20), (32, -28), (25, -34), (18, -35),
     (15, -27), (12, -18), (9, -2), (9, 4), (-8, 5)],
    [(30, 36), (35, 42), (40, 45), (48, 47),
     (55, 50), (60, 55), (70, 60), (80, 68),
     (90, 72), (100, 75), (110, 73), (120, 72),
     (130, 72), (140, 72), (150, 70), (158, 60),
     (162, 55), (158, 50), (142, 45), (135, 43),
     (130, 38), (127, 35), (122, 30), (120, 25),
     (110, 20), (108, 12), (105, 8), (100, 8),
     (95, 15), (90, 22), (85, 20), (80, 15),
     (75, 8), (72, 20), (68, 24), (60, 25),
     (55, 27), (50, 29), (48, 30), (43, 35), (40, 36), (35, 36)],
    [(113, -22), (122, -14), (132, -12), (142, -11),
     (146, -19), (150, -22), (153, -27), (150, -37),
     (140, -38), (130, -32), (124, -33), (115, -35)],
]
for outline in CONTINENTS:
    draw.polygon([project(lon, lat) for lon, lat in outline],
                 fill=PAINT["leaf"])

# Pins for stories 1-8; a few are nudged so no two discs touch.
PINS = [
    (1, 67, 34),
    (2, -97, 31),
    (3, 34, 31),
    (4, 54, 22),
    (5, 26, 54),
    (6, -17, 15),
    (7, 116, 40),
    (8, -112, 33),
]
for num, lon, lat in PINS:
    cx, cy = project(lon, lat)
    draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=PAINT["red"],
                 outline=PAINT["white"], width=2)
    face = typeface(True, 13)
    draw.text((cx - draw.textlength(str(num), font=face) / 2, cy - 7),
              str(num), font=face, fill=PAINT["white"])
draw.text((MAP_X + 8, MAP_Y + MAP_H - 20),
          "WHERE IT HAPPENED  ·  SCHEMATIC MAP", font=typeface(True, 13),
          fill=PAINT["ink"])

# ------------------------------------------------------------------- lead
LEAD_X, LEAD_Y, LEAD_W, LEAD_H = 36, 224, 952, 168
draw.rectangle([LEAD_X, LEAD_Y, LEAD_X + LEAD_W, LEAD_Y + LEAD_H],
               fill=PAINT["white"], outline=PAINT["ink"], width=2)
SC_X, SC_Y, SC_W, SC_H = LEAD_X + 14, LEAD_Y + 14, 260, LEAD_H - 28
draw.rectangle([SC_X, SC_Y, SC_X + SC_W, SC_Y + SC_H], fill=(238, 240, 244))
draw.ellipse([SC_X + 10, SC_Y + 10, SC_X + 40, SC_Y + 40],
             fill=PAINT["gold"])
# Desert ridges, then the open pit's terraces and a haul truck.
draw.polygon([(SC_X, SC_Y + 78), (SC_X + 70, SC_Y + 34),
              (SC_X + 130, SC_Y + 78)], fill=(122, 102, 78))
draw.polygon([(SC_X + 90, SC_Y + 78), (SC_X + 170, SC_Y + 44),
              (SC_X + 260, SC_Y + 78)], fill=(140, 118, 90))
draw.rectangle([SC_X, SC_Y + 78, SC_X + SC_W, SC_Y + SC_H - 30],
               fill=(198, 164, 110))
draw.rectangle([SC_X + 150, SC_Y + 88, SC_X + 250, SC_Y + 98],
               fill=(160, 124, 78))
draw.rectangle([SC_X + 160, SC_Y + 98, SC_X + 250, SC_Y + 108],
               fill=(140, 106, 66))
draw.rectangle([SC_X + 170, SC_Y + 108, SC_X + 250, SC_Y + SC_H - 30],
               fill=(120, 90, 56))
burst(draw, SC_X + 195, SC_Y + 62, 24, PAINT["gold"])
draw.rectangle([SC_X + 20, SC_Y + 88, SC_X + 78, SC_Y + 104],
               fill=PAINT["ink"])
draw.rectangle([SC_X + 58, SC_Y + 78, SC_X + 78, SC_Y + 88],
               fill=PAINT["ink"])
draw.ellipse([SC_X + 26, SC_Y + 102, SC_X + 38, SC_Y + 112],
             fill=(30, 30, 30))
draw.ellipse([SC_X + 60, SC_Y + 102, SC_X + 72, SC_Y + 112],
             fill=(30, 30, 30))
draw.rectangle([SC_X, SC_Y + SC_H - 30, SC_X + SC_W, SC_Y + SC_H],
               fill=PAINT["ink"])
draw.text((SC_X + 10, SC_Y + SC_H - 26), "REKO DIQ, BALOCHISTAN",
          font=typeface(True, 15), fill=PAINT["white"])
TX = LEAD_X + 296
draw.text((TX, LEAD_Y + 12), "1  ·  REKO DIQ  ·  BALOCHISTAN  ·  6 DEC",
          font=typeface(True, 19), fill=PAINT["red"])
next_y = write_block(draw, TX, LEAD_Y + 38, "EIGHT KILLED AT REKO DIQ",
                     typeface(True, 40), PAINT["ink"], LEAD_W - 310, 1.05)
write_block(draw, TX, next_y + 4,
            "Separatists storm the Reko Diq copper and gold mine, killing "
            "eight hostages — an Australian, two South Africans, five "
            "Pakistanis. Pakistan says the gunmen are all dead.",
            typeface(False, 20), PAINT["body"], LEAD_W - 310, 1.28)

# ------------------------------------------------------------------ glyphs
def fire(draw, x, y, s):
    draw.polygon([(x + s * 0.50, y + s * 0.06), (x + s * 0.78, y + s * 0.34),
                  (x + s * 0.86, y + s * 0.58), (x + s * 0.72, y + s * 0.86),
                  (x + s * 0.50, y + s * 0.94), (x + s * 0.28, y + s * 0.86),
                  (x + s * 0.14, y + s * 0.58), (x + s * 0.22, y + s * 0.34)],
                 fill=PAINT["ink"])
    draw.polygon([(x + s * 0.50, y + s * 0.42), (x + s * 0.66, y + s * 0.58),
                  (x + s * 0.62, y + s * 0.78), (x + s * 0.38, y + s * 0.78),
                  (x + s * 0.34, y + s * 0.58)], fill=PAINT["gold"])


def cell(draw, x, y, s):
    draw.line((x + s * 0.12, y + s * 0.15, x + s * 0.88, y + s * 0.15),
              fill=PAINT["ink"], width=4)
    draw.line((x + s * 0.12, y + s * 0.85, x + s * 0.88, y + s * 0.85),
              fill=PAINT["ink"], width=4)
    for kx in (0.22, 0.44, 0.66):
        draw.line((x + s * kx, y + s * 0.15, x + s * kx, y + s * 0.85),
                  fill=PAINT["ink"], width=4)


def orbit(draw, x, y, s):
    cx, cy = x + s * 0.5, y + s * 0.5
    draw.ellipse([cx - s * 0.08, cy - s * 0.08, cx + s * 0.08,
                  cy + s * 0.08], fill=PAINT["ink"])
    for w, h in ((0.86, 0.34), (0.34, 0.86)):
        draw.ellipse([cx - s * w / 2, cy - s * h / 2, cx + s * w / 2,
                      cy + s * h / 2], outline=PAINT["ink"], width=3)


def swell(draw, x, y, s):
    for k in range(3):
        yy = y + s * (0.26 + k * 0.22)
        pts = []
        for i in range(17):
            px = x + s * 0.10 + i * s * 0.80 / 16
            py = yy + (s * 0.06 if i % 2 == 0 else -s * 0.06)
            pts.append((px, py))
        draw.line(pts, fill=PAINT["ink"], width=3)


def figures(draw, x, y, s):
    for kx, ky in ((0.28, 0.34), (0.72, 0.34), (0.50, 0.62)):
        draw.ellipse([x + s * (kx - 0.14), y + s * (ky - 0.14),
                      x + s * (kx + 0.14), y + s * (ky + 0.14)],
                     fill=PAINT["ink"])
        draw.rectangle([x + s * (kx - 0.16), y + s * ky,
                        x + s * (kx + 0.16), y + s * (ky + 0.22)],
                       fill=PAINT["ink"])


def blast(draw, x, y, s):
    burst(draw, x + s * 0.5, y + s * 0.45, s * 0.34, PAINT["ink"])
    draw.ellipse([x + s * 0.42, y + s * 0.72, x + s * 0.58, y + s * 0.88],
                 fill=PAINT["ink"])


def boat(draw, x, y, s):
    draw.polygon([(x + s * 0.08, y + s * 0.62), (x + s * 0.92, y + s * 0.62),
                  (x + s * 0.80, y + s * 0.86), (x + s * 0.20, y + s * 0.86)],
                 fill=PAINT["ink"])
    draw.rectangle([x + s * 0.38, y + s * 0.38, x + s * 0.62, y + s * 0.62],
                   fill=PAINT["ink"])
    draw.line((x + s * 0.50, y + s * 0.14, x + s * 0.50, y + s * 0.38),
              fill=PAINT["ink"], width=3)


def orbiter(draw, x, y, s):
    draw.rectangle([x + s * 0.08, y + s * 0.44, x + s * 0.38, y + s * 0.56],
                   outline=PAINT["ink"], width=3)
    draw.rectangle([x + s * 0.62, y + s * 0.44, x + s * 0.92, y + s * 0.56],
                   outline=PAINT["ink"], width=3)
    draw.rectangle([x + s * 0.40, y + s * 0.42, x + s * 0.60, y + s * 0.58],
                   fill=PAINT["ink"])
    draw.line((x + s * 0.50, y + s * 0.42, x + s * 0.50, y + s * 0.18),
              fill=PAINT["ink"], width=3)
    draw.ellipse([x + s * 0.44, y + s * 0.12, x + s * 0.56, y + s * 0.24],
                 fill=PAINT["ink"])


ICONS = {"fire": fire, "cell": cell, "orbit": orbit, "swell": swell,
         "figures": figures, "blast": blast, "boat": boat,
         "orbiter": orbiter}

# ------------------------------------------------------------- six cards
CARDS = [
    (2, "USA · 6 DEC", "Hasan executed by firing squad",
     "Fort Hood gunman Nidal Hasan is executed in Texas.", "cell"),
    (3, "GAZA · 6 DEC", "Israel says it killed Hamas chief",
     "Nafez Sabih, head of the Qassam Brigades, dies in an overnight strike.",
     "blast"),
    (4, "HORMUZ · 6 DEC", "Iran says five tankers on fire",
     "Tehran claims five tankers burned; an Indian tanker is hit off the UAE.",
     "fire"),
    (5, "UKRAINE · 6 DEC", "Twelve dead in Russian attacks",
     "Strikes since Friday hit several regions; the Kaniv dam is targeted.",
     "swell"),
    (6, "SENEGAL · 6 DEC", "President visits Bargny families",
     "About 200 died trying to reach Europe by sea; Faye meets the bereaved.",
     "boat"),
    (7, "CHINA · 6 DEC", "China's satellite missile test",
     "Reuters: a satellite tried to intercept a missile fired from the ground.",
     "orbiter"),
]
CARD_W, CARD_H, CARD_GAP = 309, 146, 12
for i, (n, tag, title, body, icon) in enumerate(CARDS):
    col, row = i % 3, i // 3
    px, py = 36 + col * (CARD_W + CARD_GAP), 404 + row * (CARD_H + 10)
    draw.rectangle([px, py, px + CARD_W, py + CARD_H], fill=PAINT["white"],
                   outline=PAINT["ink"], width=2)
    number_disc(draw, px + 22, py + 22, n)
    draw.text((px + 42, py + 12), tag, font=typeface(True, 14),
              fill=PAINT["red"])
    ax, ay, s = px + 12, py + 46, 52
    draw.rectangle([ax, ay, ax + s, ay + s], fill=PAINT["mist"])
    ICONS[icon](draw, ax + 4, ay + 4, s - 8)
    tx = px + 76
    next_y = write_block(draw, tx, py + 42, title, typeface(True, 19),
                         PAINT["ink"], CARD_W - 88, 1.1)
    write_block(draw, tx, next_y + 2, body, typeface(False, 15),
                PAINT["body"], CARD_W - 88, 1.18)

# -------------------------------------------------------------- six rows
ROWS = [
    (8, "USA · 6 DEC", "TSMC breaks ground on fifth Arizona fab",
     "Trump attends the ceremony at the Arizona site."),
    (9, "GAMBIA · 6 DEC", "Vote closes as Barrow seeks third term",
     "The incumbent faces six rivals for the presidency."),
    (10, "ISRAEL · 6 DEC", "Eisenkot faces Sunday deadline",
     "He must form a government before the day ends."),
    (11, "TECH · 6 DEC", "Nvidia delays filing over Taiwan probe",
     "Shipments inquiry holds up the quarterly report."),
    (12, "YEMEN · 6 DEC", "Houthis threaten Riyadh tower, Aramco HQ",
     "Saudi-led coalition had ordered a Sanaa depot cleared."),
    (13, "AUSTRALIA · 6 DEC", "Under-16 ban hit 1.5m accounts",
     "Meta deleted the accounts in the ban's first year."),
]
ROW_W, ROW_H = 464, 76
for i, (n, tag, title, body) in enumerate(ROWS):
    col, row = i % 2, i // 2
    px, py = 36 + col * (ROW_W + 24), 706 + row * (ROW_H + 8)
    draw.rectangle([px, py, px + ROW_W, py + ROW_H], fill=PAINT["white"],
                   outline=PAINT["ink"], width=2)
    number_disc(draw, px + 21, py + 21, n, r=11)
    draw.text((px + 40, py + 11), tag, font=typeface(True, 13),
              fill=PAINT["red"])
    draw.text((px + 40, py + 30), title, font=typeface(True, 18),
              fill=PAINT["ink"])
    draw.text((px + 40, py + 53), body, font=typeface(False, 14),
              fill=PAINT["body"])

# ------------------------------------------------------------------ ticker
draw.rectangle([36, 950, 988, 1002], fill=PAINT["ink"])
draw.text((52, 962), "ALSO 6 DEC", font=typeface(True, 18),
          fill=PAINT["gold"])
draw.text((196, 965),
          "Gaia maps 2bn stars  ·  Bitcoin under $42k  ·  Hadjar's maiden "
          "F1 pole  ·  France halves Russian visas",
          font=typeface(False, 15), fill=PAINT["white"])

# ------------------------------------------------------------------ footer
draw.text((36, 1006),
          "Summarised from reports published Sunday 6 December 2026  ·  "
          "17 stories",
          font=typeface(False, 13), fill=PAINT["grey"])

page.save("entry.png", format="PNG", optimize=True)
print("entry.png written")
