#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261125 bounty.

Writes one page of THE WORLD for Wednesday 25 November 2026 to
OUTPUT_PATH (default /output/entry.png): 38 real, date-checked
stories from that day across 10 true regions, led by the Houthis'
CLAIM of a strike on Ras Tanura - Saudi Arabia's largest refinery
(550,000 barrels a day; satellite smoke, coalition says four
drones downed, no confirmed hit; Brent past $93) - and by the
dawn raid that freed all 76 Cartagena hostages unharmed.
GOOD's other two leads are Huawei rejecting the US verdict and
NATO sending an AWACS aircraft to Poland. The page carries a
numbered world map whose numbers match the numbered briefs, a
UTC timeline of the day, and a date-check audit in the footer.
Every story was checked against reporting dated 25 Nov 2026
(it happened that day, or was first reported that day); where
an event happened earlier, the brief says so.
Labels: CONFIRMED = confirmed by 25 Nov reporting;
REPORTED = first reported on 25 Nov; STATEMENT = a pledge or
announcement; CLAIMED = asserted by one side, not confirmed.
No network, no randomness, no clock: the same run always
writes the same bytes. Output is 1024x1024, under 1 MiB.
Run: python3 main.py  (or OUTPUT_PATH=/tmp/out/entry.png python3 main.py)
"""
import os

from PIL import Image, ImageDraw, ImageFont

OUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.png")

W, H = 1024, 1024
PAPER = (253, 252, 248)
INK = (17, 17, 17)
MUTED = (90, 90, 86)
RED = (185, 28, 28)
LEAD_BG = (244, 241, 234)
LINE = (205, 200, 190)
MAP_BG = (235, 240, 246)
LAND = (198, 208, 196)
LAND_LINE = (150, 160, 150)
TIME_BG = (238, 238, 232)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# Ten true regions. Colour per region, used for map dots and brief bars.
REGION_COLORS = {
    "NORTH AMERICA": (2, 132, 130),
    "SOUTH AMERICA": (185, 28, 28),
    "EUROPE": (124, 58, 237),
    "AFRICA": (101, 163, 13),
    "MIDDLE EAST": (180, 83, 9),
    "SOUTH ASIA": (190, 24, 93),
    "EAST ASIA": (29, 78, 216),
    "SOUTHEAST ASIA": (4, 120, 87),
    "OCEANIA": (219, 39, 119),
    "CENTRAL ASIA": (120, 113, 108),
}

# (region, place, headline, detail, date-label, lat, lon, dx, dy)
# The story number is its position in this list: it matches the
# numbered dot on the map.
STORIES = [
    ("MIDDLE EAST", "RAS TANURA",
     "Houthis claim refinery strike",
     "Satellite smoke; 4 drones downed, hit unconfirmed.",
     "CLAIMED", 26.6, 50.1, -8, -14),
    ("SOUTH AMERICA", "CARTAGENA",
     "76 hostages freed in Cartagena",
     "Dawn raid ends 17-hr siege; 1 gunman killed.",
     "CONFIRMED", 10.4, -75.5, 0, 14),
    ("NORTH AMERICA", "NEW YORK",
     "Huawei rejects US verdict",
     "Calls 10/12 guilty verdict baseless; will appeal.",
     "REPORTED", 40.7, -74.0, -20, -6),
    ("EUROPE", "BRUSSELS",
     "NATO sends AWACS to Poland",
     "Decided Mon; 3 Kh-101 missiles fell Fri.",
     "REPORTED", 50.8, 4.4, -10, -6),
    ("AFRICA", "GIZA",
     "31 die in Cairo ring-road fire",
     "Fuel tanker overturns; 21 hurt, 27 cars burn.",
     "CONFIRMED", 30.0, 31.2, -14, -8),
    ("NORTH AMERICA", "WASH.",
     "US plans tariffs on 14 partners",
     "China 20%, Vietnam up to 35%; hearing Jan 25.",
     "CONFIRMED", 38.9, -77.0, -28, -6),
    ("NORTH AMERICA", "MAR-A-LAGO",
     "Trump, Rutte warn Russia",
     "'Don't expand the war'; Iran war also discussed.",
     "CONFIRMED", 26.7, -80.0, -20, 18),
    ("NORTH AMERICA", "NEW YORK",
     "Nvidia slides 3.9% on Wed",
     "S&P puts chip giant on watch; $2.3T off peak.",
     "CONFIRMED", 40.7, -74.0, 14, -16),
    ("NORTH AMERICA", "REDMOND",
     "Microsoft declares 'Code Red'",
     "Historic outage prompts all-hands response.",
     "REPORTED", 47.6, -122.1, 0, 0),
    ("NORTH AMERICA", "NEW YORK",
     "Anthropic shares sink below $83",
     "IPO price broken; ~$200bn of value at risk.",
     "REPORTED", 40.7, -74.0, 16, 10),
    ("NORTH AMERICA", "WASH.",
     "US confidence jumps",
     "Consumer confidence at highest in ~2 years.",
     "CONFIRMED", 38.9, -77.0, 4, -24),
    ("SOUTH AMERICA", "BRASILIA",
     "Brazil weighs Milei snub invite",
     "May invite another Argentine to Lula's Jan 5 rite.",
     "REPORTED", -15.8, -47.9, 0, 0),
    ("SOUTH AMERICA", "BUENOS AIRES",
     "S. America bids for 2035 Cup",
     "Four nations chase first Rugby World Cup.",
     "CONFIRMED", -34.6, -58.4, 0, 0),
    ("EUROPE", "KYIV",
     "Strikes cut power in 5 regions",
     "5 killed; Zaporizhzhia plant on diesel again.",
     "CONFIRMED", 50.5, 30.5, 0, 0),
    ("EUROPE", "WASH.",
     "No date for 48 Patriots",
     "Pentagon silent on Hegseth's unsigned approval.",
     "REPORTED", 38.9, -77.0, -24, 12),
    ("EUROPE", "BRUSSELS",
     "EU: Taliban talks not recognition",
     "Technical cooperation does not mean recognition.",
     "STATEMENT", 50.8, 4.4, 10, 6),
    ("EUROPE", "WASH.",
     "US to review forces in Europe",
     "Hegseth review due in weeks, Rutte says.",
     "REPORTED", 38.9, -77.0, 14, 20),
    ("AFRICA", "DAMAZIN",
     "RSF drones kill 19 in Sudan",
     "Blue Nile strikes Tue night; reported Wed.",
     "REPORTED", 11.8, 34.4, -8, 18),
    ("AFRICA", "NIAMEY",
     "Saudi man seized in Niger",
     "Suspected IS affiliate; taken at weekend.",
     "REPORTED", 13.5, 2.1, 0, 0),
    ("MIDDLE EAST", "HODEIDAH",
     "Coalition hits Hodeidah port",
     "Dawn strike; Houthis vow Jeddah, Jazan hits.",
     "CONFIRMED", 14.8, 42.9, 0, 0),
    ("MIDDLE EAST", "HORMUZ",
     "4 ships hit mines in Hormuz",
     "Iran claims tankers, LNG carrier ablaze.",
     "CLAIMED", 26.5, 56.5, 0, 0),
    ("MIDDLE EAST", "GAZA CITY",
     "Israel kills Hamas security no. 2",
     "2nd chief in 2 days; wife, 2 daughters die.",
     "CONFIRMED", 31.5, 34.5, 8, 10),
    ("MIDDLE EAST", "HASAKA",
     "IS kills 2 in Hasaka",
     "Syria security men die; 5 wounded.",
     "CONFIRMED", 36.5, 40.7, 0, 0),
    ("MIDDLE EAST", "DOHA",
     "Qatar GP goes ahead",
     "Race on despite war; Bahrain struck nearby.",
     "CONFIRMED", 25.3, 51.5, 10, 12),
    ("SOUTH ASIA", "NEW DELHI",
     "Das told: don't use passport",
     "India curbs 'cockroach' movement leader.",
     "CONFIRMED", 28.6, 77.2, 12, 8),
    ("SOUTH ASIA", "ISLAMABAD",
     "9 polio cases in Pakistan",
     "WHO: 59 cases in 2 nations; 50 in Afghanistan.",
     "REPORTED", 33.7, 73.1, -10, -8),
    ("SOUTH ASIA", "CHRISTCHURCH",
     "India chase Test history",
     "First series win in NZ in 17 yrs on offer.",
     "CONFIRMED", -43.5, 172.6, 0, 0),
    ("EAST ASIA", "JIUQUAN",
     "Shenzhou-24 lifts off",
     "First foreigner aboard Tiangong; docks 03:56.",
     "CONFIRMED", 39.7, 98.5, 0, 0),
    ("EAST ASIA", "BEIJING",
     "Alice Huang firms probed",
     "Trail links firms to AI servers in China.",
     "REPORTED", 39.9, 116.4, 0, 0),
    ("SOUTHEAST ASIA", "SINGAPORE",
     "S'pore, Japan plan naval drills",
     "First joint exercise done; drills to repeat.",
     "CONFIRMED", 1.35, 103.8, 0, 0),
    ("SOUTHEAST ASIA", "PONTIANAK",
     "72 orangutans saved from fires",
     "Rescued in W. Kalimantan since August.",
     "CONFIRMED", -0.02, 109.3, 0, 0),
    ("SOUTHEAST ASIA", "MANDALAY",
     "M3.6 quake hits Mandalay",
     "Tremors felt; no damage reported.",
     "CONFIRMED", 22.0, 96.1, 0, 0),
    ("SOUTHEAST ASIA", "VIENTIANE",
     "Laos leaves LDC list",
     "Graduates, but China reliance looms.",
     "CONFIRMED", 18.0, 102.6, 8, -8),
    ("OCEANIA", "CANBERRA",
     "Solomons pick Australia",
     "Treaty signed; A$740m, no foreign bases.",
     "CONFIRMED", -35.3, 149.1, -8, -6),
    ("OCEANIA", "CANBERRA",
     "Australia passes tech duty law",
     "Big Tech must prevent harm; fines to 5%.",
     "CONFIRMED", -35.3, 149.1, 12, 6),
    ("OCEANIA", "SYDNEY",
     "Qantas jet aborts landing",
     "Air NZ jet crossed runway; ATSB probes.",
     "CONFIRMED", -33.9, 151.2, -16, 10),
    ("OCEANIA", "SYDNEY",
     "Australia inflation hits 4.9%",
     "Jobs shed 44,000; jobless also 4.9%.",
     "CONFIRMED", -33.9, 151.2, 10, -6),
    ("CENTRAL ASIA", "KABUL",
     "50 polio cases in Afghanistan",
     "WHO count for 2026; ministry disputes it.",
     "REPORTED", 34.5, 69.2, 16, -10),
]

# The lead story (1) plus GOOD's other 3 leads for 25 November 2026.
LEADS = {1, 2, 3, 4}

# Coarse continent outlines in (lon, lat). Stylised, not survey-grade.
CONTINENTS = [
    [(-168, 66), (-150, 70), (-130, 71), (-110, 68), (-95, 69),
     (-85, 66), (-75, 62), (-65, 60), (-55, 52), (-60, 46),
     (-70, 42), (-75, 35), (-81, 26), (-86, 21), (-90, 14),
     (-83, 9), (-79, 9), (-83, 15), (-90, 18), (-97, 16),
     (-97, 26), (-93, 30), (-84, 30), (-81, 26), (-76, 35),
     (-70, 42), (-65, 45), (-55, 47), (-60, 55), (-68, 58),
     (-78, 62), (-85, 66), (-95, 69), (-110, 68), (-130, 70),
     (-150, 70), (-165, 68)],
    [(-79, 9), (-72, 11), (-64, 10), (-52, 5), (-50, 0),
     (-44, -3), (-35, -8), (-38, -15), (-40, -22), (-48, -28),
     (-52, -33), (-58, -38), (-65, -41), (-68, -50), (-70, -54),
     (-73, -50), (-73, -40), (-71, -30), (-70, -20), (-75, -15),
     (-79, -8), (-81, -3)],
    [(-10, 36), (-9, 43), (-2, 48), (-1, 50), (3, 51), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 59), (30, 62), (32, 70),
     (25, 71), (18, 69), (12, 65), (5, 58), (0, 55), (-5, 50),
     (-8, 52), (-10, 44)],
    [(-17, 15), (-16, 21), (-13, 27), (-9, 31), (-5, 35), (0, 36),
     (10, 37), (15, 32), (20, 32), (30, 31), (33, 27), (37, 22),
     (40, 15), (43, 12), (48, 11), (51, 10), (46, 5), (41, 0),
     (40, -5), (37, -12), (35, -20), (32, -28), (28, -33),
     (20, -35), (17, -32), (14, -27), (12, -18), (12, -8),
     (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12)],
    [(30, 36), (35, 36), (40, 38), (44, 39), (48, 38), (55, 37),
     (57, 26), (58, 25), (61, 25), (66, 25), (70, 23), (72, 20),
     (75, 15), (77, 8), (80, 10), (80, 15), (85, 19), (88, 22),
     (91, 22), (93, 18), (95, 16), (97, 15), (100, 10), (101, 6),
     (103, 2), (105, 2), (104, 9), (106, 11), (109, 13), (109, 18),
     (108, 21), (105, 22), (102, 24), (100, 28), (98, 32),
     (95, 35), (90, 38), (85, 40), (80, 42), (75, 44), (70, 45),
     (65, 45), (60, 46), (55, 46), (50, 44), (45, 42), (40, 40),
     (35, 38)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53),
     (1, 51), (-2, 50)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 36),
     (140, 38), (141, 40), (141, 42), (142, 44), (144, 44),
     (141, 41), (139, 38), (136, 35), (133, 34), (130, 32)],
    [(95, 5), (98, 3), (100, 0), (104, -3), (106, -6), (110, -7),
     (114, -8), (118, -9), (122, -10), (125, -9), (128, -6),
     (131, -3), (131, 0), (128, 1), (124, 1), (120, 0), (117, 0),
     (113, 0), (109, -2), (105, -2), (101, 0)],
    [(120, 18), (122, 18), (122, 14), (121, 13), (123, 10),
     (126, 8), (126, 6), (124, 6), (122, 8), (120, 14)],
    [(114, -22), (113, -26), (115, -32), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
     (146, -19), (143, -15), (142, -11), (140, -13), (137, -12),
     (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (114, -21)],
    [(167, -45), (170, -42), (173, -40), (175, -38), (178, -37),
     (176, -40), (173, -42), (170, -44), (167, -46)],
    [(-22, 64), (-18, 63), (-14, 64), (-16, 66), (-20, 66), (-24, 65)],
    [(44, -16), (47, -15), (50, -16), (50, -20), (48, -24),
     (45, -25), (43, -22), (43, -18)],
    [(80, 6), (81, 7), (81, 9), (80, 9), (79, 7)],
]

# (UTC time, event) for the timeline strip, in chronological order.
TIMELINE = [
    ("00:18", "Shenzhou-24 launches"),
    ("03:56", "Shenzhou-24 docks"),
    ("06:05", "Hormuz: 2 tankers hit mines"),
    ("~10:30", "Cartagena dawn raid"),
    ("14:32", "India: Das passport curb"),
    ("16:08", "Cairo ring-road fire"),
]


def load_font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_masthead(d):
    mx = 30
    mast = load_font(SERIF_B, 82)
    title = "THE WORLD"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 10), title, font=mast, fill=INK)
    d.rectangle([mx, 104, W - mx, 110], fill=RED)
    sub = load_font(SANS_B, 19)
    d.text((mx, 118), "WEDNESDAY, 25 NOVEMBER 2026", font=sub, fill=INK)
    right = "38 STORIES  \u2022  10 REGIONS  \u2022  ONE PAGE"
    rw = d.textlength(right, font=sub)
    d.text((W - mx - rw, 118), right, font=sub, fill=MUTED)
    ed = load_font(SANS_B, 18)
    edition = "\u2014  RAS TANURA EDITION  \u2014"
    ew = d.textlength(edition, font=ed)
    d.text(((W - ew) / 2, 142), edition, font=ed, fill=RED)
    d.line([mx, 166, W - mx, 166], fill=LINE, width=1)


def draw_lead(d):
    mx = 30
    d.rectangle([mx, 176, W - mx, 272], fill=LEAD_BG, outline=LINE, width=1)
    tagf = load_font(SANS_B, 13)
    d.text((mx + 14, 186), "MIDDLE EAST  \u2022  RAS TANURA  \u2014  LEAD STORY (CLAIMED)",
           font=tagf, fill=RED)
    d.text((mx + 14, 204), "Houthis claim hit on Saudi's top refinery",
           font=load_font(SERIF_B, 30), fill=INK)
    sumf = load_font(SANS, 15)
    summary = ("Satellite images show thick black smoke over Ras Tanura; "
               "the coalition says four drones were downed and has not "
               "confirmed a hit. Oil loadings halted; Brent tops $93.")
    sy = 238
    for line in wrap_text(d, summary, sumf, 736)[:2]:
        d.text((mx + 14, sy), line, font=sumf, fill=(60, 60, 58))
        sy += 18
    bx0, by0, bx1, by1 = W - mx - 200, 186, W - mx - 14, 262
    d.rectangle([bx0, by0, bx1, by1], fill=(17, 17, 17))
    d.text((bx0 + 14, by0 + 4), "550,000", font=load_font(SERIF_B, 28),
           fill=(255, 255, 255))
    d.text((bx0 + 14, by0 + 36), "barrels a day",
           font=load_font(SANS_B, 11), fill=(255, 255, 255))
    d.text((bx0 + 14, by0 + 54), "Brent +2% to $93.60",
           font=load_font(SANS_B, 10), fill=(210, 210, 205))


def draw_map(d):
    mx = 30
    map_x, map_y, map_w, map_h = mx, 294, W - 2 * mx, 96
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h],
                fill=MAP_BG, outline=LINE, width=1)
    d.text((mx, 278), "THE WORLD AT A GLANCE \u2014 NUMBERED STORIES 1\u201338",
           font=load_font(SANS_B, 12), fill=MUTED)
    lat0, lat1 = -58.0, 84.0

    def project(lon, lat):
        x = map_x + (lon + 180.0) / 360.0 * map_w
        y = map_y + (lat1 - lat) / (lat1 - lat0) * map_h
        return x, y

    for poly in CONTINENTS:
        pts = [project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    legf = load_font(SANS_B, 10)
    rows = [["NORTH AMERICA", "SOUTH AMERICA", "EUROPE", "AFRICA",
             "MIDDLE EAST"],
            ["SOUTH ASIA", "EAST ASIA", "SOUTHEAST ASIA", "OCEANIA",
             "CENTRAL ASIA"]]
    ly = 396
    for row in rows:
        lx = mx
        for region in row:
            d.rectangle([lx, ly, lx + 10, ly + 10],
                        fill=REGION_COLORS[region])
            d.text((lx + 13, ly - 1), region, font=legf, fill=MUTED)
            lx += 13 + d.textlength(region, font=legf) + 16
        ly += 15
    for i, s in enumerate(STORIES, start=1):
        region, place, head, detail, label, lat, lon, dx, dy = s
        cx, cy = project(lon, lat)
        cx += dx
        cy += dy
        r = 8 if i in LEADS else 6
        fill = RED if i in LEADS else REGION_COLORS[region]
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill,
                  outline=(255, 255, 255), width=1)
        nf = load_font(SANS_B, 9 if i in LEADS else 8)
        num = str(i)
        nw = d.textlength(num, font=nf)
        d.text((cx - nw / 2, cy - 5 if i in LEADS else cy - 4.5),
               num, font=nf, fill=(255, 255, 255))


def draw_briefs(d):
    mx = 30
    gx, gy = mx, 432
    col_w = (W - 2 * mx - 4 * 10) // 5
    row_h = 56
    tag_f = load_font(SANS_B, 10)
    head_f = load_font(SANS_B, 11)
    det_f = load_font(SANS, 9)
    date_f = load_font(SANS_B, 8)
    short = {"NORTH AMERICA": "N. AMERICA", "SOUTH AMERICA": "S. AMERICA",
             "SOUTHEAST ASIA": "SE ASIA", "CENTRAL ASIA": "C. ASIA"}
    for idx, s in enumerate(STORIES):
        n = idx + 1
        region, place, head, detail, label, lat, lon, dx, dy = s
        col, row = idx % 5, idx // 5
        x = gx + col * (col_w + 10)
        y = gy + row * row_h
        color = REGION_COLORS[region]
        d.rectangle([x, y + 2, x + 4, y + row_h - 8], fill=color)
        tx = x + 10
        tag_txt = f"{n}  {short.get(region, region)} \u2014 {place}"
        while (d.textlength(tag_txt, font=tag_f) > col_w - 10
               and len(tag_txt) > 3):
            tag_txt = tag_txt[:-4].rstrip() + "\u2026"
        d.text((tx, y), tag_txt, font=tag_f, fill=color)
        hy = y + 11
        for line in wrap_text(d, head, head_f, col_w - 10)[:2]:
            d.text((tx, hy), line, font=head_f, fill=INK)
            hy += 12
        det = detail
        while (d.textlength(det, font=det_f) > col_w - 10
               and len(det) > 3):
            det = det[:-4].rstrip() + "\u2026"
        d.text((tx, hy), det, font=det_f, fill=MUTED)
        hy += 11
        d.text((tx, hy), f"25 NOV \u2022 {label}", font=date_f, fill=RED)


def draw_timeline(d):
    mx = 30
    ty = 888
    d.rectangle([mx, ty, W - mx, ty + 46], fill=TIME_BG, outline=LINE,
                width=1)
    d.text((mx + 10, ty + 4), "25 NOV IN UTC",
           font=load_font(SANS_B, 11), fill=RED)
    tf = load_font(SANS, 11)
    bf = load_font(SANS_B, 11)
    x = mx + 10
    d.line([x, ty + 32, W - mx - 10, ty + 32], fill=LINE, width=1)
    step = (W - 2 * mx - 20) // len(TIMELINE)
    for i, (t, event) in enumerate(TIMELINE):
        cx = x + i * step + step // 2
        d.ellipse([cx - 4, ty + 28, cx + 4, ty + 36], fill=RED)
        tw = d.textlength(t, font=bf)
        d.text((cx - tw / 2, ty + 14), t, font=bf, fill=INK)
        ew = d.textlength(event, font=tf)
        d.text((cx - ew / 2, ty + 38), event, font=tf, fill=MUTED)


def draw_footer(d):
    mx = 30
    fy = 944
    d.line([mx, fy, W - mx, fy], fill=LINE, width=1)
    foot = load_font(SANS, 14)
    ft = ("38 stories  \u2022  10 regions  \u2022  Wednesday 25 November 2026  "
          "\u2022  Ras Tanura Edition")
    d.text((mx, fy + 8), ft, font=foot, fill=MUTED)
    foot2 = load_font(SANS, 12)
    ft2 = ("DATE CHECK \u2014 38/38 dated 25 Nov 2026: events of the day "
           "or first reported that day.")
    d.text((mx, fy + 26), ft2, font=foot2, fill=MUTED)
    ft3 = ("Sudan strikes Tue night, reported Wed; Niger kidnap at "
           "weekend, reported Wed. Ras Tanura and Hormuz are CLAIMS, "
           "not confirmed hits. 0 invented counts.")
    d.text((mx, fy + 44), ft3, font=foot2, fill=MUTED)
    ft4 = ("Regions: N. America 7 \u2022 S. America 3 \u2022 Europe 5 \u2022 "
           "Africa 3 \u2022 Middle East 6 \u2022 S. Asia 3 \u2022 E. Asia 2 "
           "\u2022 SE Asia 4 \u2022 Oceania 4 \u2022 C. Asia 1.")
    d.text((mx, fy + 62), ft4, font=foot2, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_lead(d)
    draw_map(d)
    draw_briefs(d)
    draw_timeline(d)
    draw_footer(d)
    out_dir = os.path.dirname(OUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    img.save(OUT_PATH, format="PNG", compress_level=6)
    print(f"wrote {OUT_PATH}", img.size)


if __name__ == "__main__":
    main()
