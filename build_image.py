#!/usr/bin/env python3
"""News Image entry - 'The World in One Page', Friday 27 November 2026.

Generator for the make.fun news-image-20261127 entry. Layout follows the
system refined across the 24 and 25 November editions, with the lesson
from the 25 Nov top-ten teardown applied from the start: illustrated
stories everywhere (12 scenes), not just in the leads.

Date discipline: every story drawn or listed here happened, or was first
reported, on Friday 27 November 2026 - checked the same night against
Reuters, AP, AFP, Anadolu, ANTARA and national outlets carrying a
27 November 2026 dateline. Big stories from other days are named in the
DATE CHECK box as deliberately left out.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 242, 227)
INK = (22, 34, 54)
NAVY = (20, 38, 76)
RED = (176, 48, 38)
TEAL = (24, 105, 88)
GOLD = (176, 116, 20)
GREY = (105, 100, 88)
CARD = (255, 253, 246)
LINE = (196, 188, 164)
SKY = (214, 226, 238)
SAND = (238, 220, 200)

F_BLACK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"
F_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
F_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

OUT = "/home/hatch/workspace/makefun/news-image-20261127/entry.png"
OUT300 = "/home/hatch/workspace/makefun/news-image-20261127/entry-300px.png"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def tw(text, font):
    return d.textlength(text, font=font)


def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tw(t, font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def block(x, y, text, font, maxw, leading, color=INK, max_lines=None):
    lines = wrap(text, font, maxw)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=color)
        y += leading
    return y


def badge(x, y, n, color=NAVY, r=10):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=color)
    f = F(F_BLACK, 11)
    s = str(n)
    d.text((x + r - tw(s, f) / 2, y + r - 7.5), s, font=f, fill=(255, 255, 255))


# ------------------------------------------------------------ scene library
def scene_eu(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    cx, cy, rr = x + w * 0.5, y + h * 0.52, h * 0.30
    for k in range(8):
        import math
        a = k * math.pi / 4
        sx, sy = cx + rr * math.cos(a), cy + rr * math.sin(a)
        d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=GOLD)
    f = F(F_BLACK, 15)
    d.text((x + 10, y + 8), "NO DEAL", font=f, fill=(255, 255, 255))


def scene_trade(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(224, 232, 240))
    cols = [RED, TEAL, GOLD]
    for i, c in enumerate(cols):
        bx = x + w * (0.16 + i * 0.26)
        d.rectangle([bx, y + h * 0.30, bx + w * 0.18, y + h * 0.52], fill=c)
        d.line([bx, y + h * 0.30, bx, y + h * 0.82], fill=INK, width=2)
    d.line([x + w * 0.10, y + h * 0.84, x + w * 0.92, y + h * 0.84], fill=INK, width=2)
    f = F(F_BLACK, 13)
    d.text((x + 10, y + 8), "CPTPP TALKS OPEN", font=f, fill=NAVY)


def scene_chart_up(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 238, 226))
    pts = [(x + w * 0.06, y + h * 0.80), (x + w * 0.28, y + h * 0.66),
           (x + w * 0.46, y + h * 0.70), (x + w * 0.66, y + h * 0.40),
           (x + w * 0.84, y + h * 0.30), (x + w * 0.95, y + h * 0.14)]
    d.line(pts, fill=TEAL, width=4)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=TEAL)
    f = F(F_BLACK, 13)
    d.text((x + 10, y + 8), "+3.73% SHANGHAI", font=f, fill=TEAL)


def scene_ship(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    gy = y + h * 0.78
    d.polygon([(x + w * 0.08, gy), (x + w * 0.86, gy), (x + w * 0.76, gy + h * 0.14),
               (x + w * 0.18, gy + h * 0.14)], fill=INK)
    d.rectangle([x + w * 0.30, gy - h * 0.22, x + w * 0.62, gy], fill=RED)
    d.rectangle([x + w * 0.64, gy - h * 0.34, x + w * 0.72, gy], fill=INK)
    f = F(F_BLACK, 11)
    d.text((x + 8, y + 6), "GULF OF OMAN", font=f, fill=NAVY)


def scene_drone(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 58, 74))
    for i in range(3):
        cx, cy = x + w * (0.24 + i * 0.26), y + h * (0.30 + (i % 2) * 0.16)
        d.line([cx - 12, cy, cx + 12, cy], fill=(240, 240, 230), width=3)
        d.line([cx, cy - 8, cx, cy + 8], fill=(240, 240, 230), width=3)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=GOLD)
    f = F(F_BLACK, 12)
    d.text((x + 8, y + h - 18), "155 DRONES", font=f, fill=(255, 255, 255))


def scene_building(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SAND)
    d.rectangle([x + w * 0.14, y + h * 0.28, x + w * 0.52, y + h * 0.88], fill=(168, 158, 140))
    for r_ in range(3):
        for c_ in range(2):
            d.rectangle([x + w * (0.20 + c_ * 0.15), y + h * (0.36 + r_ * 0.16),
                         x + w * (0.29 + c_ * 0.15), y + h * (0.46 + r_ * 0.16)],
                        fill=(70, 66, 58))
    d.ellipse([x + w * 0.68, y + h * 0.16, x + w * 0.68 + 13, y + h * 0.16 + 13], fill=RED)
    d.line([x + w * 0.70, y + h * 0.30, x + w * 0.60, y + h * 0.52], fill=RED, width=3)
    f = F(F_BLACK, 11)
    d.text((x + w * 0.60, y + 6), "GAZA", font=f, fill=RED)


def scene_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 216, 196))
    d.polygon([(x + w * 0.04, y + h), (x + w * 0.46, y + h * 0.16),
               (x + w * 0.86, y + h)], fill=(120, 100, 70))
    d.polygon([(x + w * 0.39, y + h), (x + w * 0.46, y + h * 0.52),
               (x + w * 0.53, y + h)], fill=(30, 26, 20))
    for k in range(3):
        bx = x + w * (0.68 + k * 0.10)
        d.polygon([(bx, y + h * 0.18), (bx + 5, y + h * 0.30), (bx - 5, y + h * 0.30)],
                  fill=RED)
    f = F(F_BLACK, 11)
    d.text((x + 8, y + 6), "PONGKOR", font=f, fill=(90, 70, 40))


def scene_fire(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 228, 208))
    for i in range(4):
        tx = x + w * (0.14 + i * 0.20)
        d.rectangle([tx, y + h * 0.52, tx + 4, y + h * 0.86], fill=(100, 76, 44))
        d.ellipse([tx - 11, y + h * 0.30, tx + 15, y + h * 0.56], fill=TEAL)
    for fx in (0.30, 0.55, 0.76):
        bx = x + w * fx
        d.polygon([(bx, y + h * 0.86), (bx + 7, y + h * 0.60), (bx + 13, y + h * 0.86)],
                  fill=RED)
        d.polygon([(bx + 4, y + h * 0.86), (bx + 7, y + h * 0.70), (bx + 10, y + h * 0.86)],
                  fill=GOLD)
    f = F(F_BLACK, 11)
    d.text((x + 8, y + 6), "FOREST FIRES", font=f, fill=RED)


def scene_ballot(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 240))
    d.rectangle([x + w * 0.18, y + h * 0.42, x + w * 0.82, y + h * 0.86], fill=(250, 250, 246),
                outline=INK, width=2)
    d.rectangle([x + w * 0.40, y + h * 0.34, x + w * 0.60, y + h * 0.44], fill=INK)
    d.rectangle([x + w * 0.34, y + h * 0.24, x + w * 0.54, y + h * 0.42], fill=(250, 250, 246),
                outline=GREY, width=1)
    d.line([x + w * 0.34, y + h * 0.30, x + w * 0.40, y + h * 0.36], fill=TEAL, width=3)
    d.line([x + w * 0.40, y + h * 0.36, x + w * 0.49, y + h * 0.22], fill=TEAL, width=3)
    f = F(F_BLACK, 12)
    d.text((x + 8, y + 6), "65 OF 130", font=f, fill=(90, 60, 130))


def scene_storm(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 216, 228))
    for i in range(5):
        sx = x + w * (0.10 + i * 0.18)
        d.line([sx, y + h * 0.14, sx - 8, y + h * 0.44], fill=(90, 120, 160), width=3)
    d.polygon([(x + w * 0.14, y + h * 0.86), (x + w * 0.30, y + h * 0.60),
               (x + w * 0.46, y + h * 0.86)], fill=NAVY)
    d.rectangle([x + w * 0.24, y + h * 0.72, x + w * 0.36, y + h * 0.86], fill=NAVY)
    d.polygon([(x + w * 0.62, y + h * 0.30), (x + w * 0.52, y + h * 0.58),
               (x + w * 0.60, y + h * 0.58), (x + w * 0.54, y + h * 0.86),
               (x + w * 0.74, y + h * 0.52), (x + w * 0.65, y + h * 0.52)], fill=GOLD)
    f = F(F_BLACK, 11)
    d.text((x + 8, y + 6), "NOR'EASTER", font=f, fill=NAVY)


def scene_rocket(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    cx = x + w * 0.58
    top = y + 8
    d.polygon([(cx - 11, top + 22), (cx, top), (cx + 11, top + 22)], fill=RED)
    d.rectangle([cx - 11, top + 22, cx + 11, top + 54], fill=(250, 250, 246))
    d.ellipse([cx - 4, top + 29, cx + 4, top + 37], fill=NAVY)
    d.polygon([(cx - 6, top + 54), (cx, top + 70), (cx + 6, top + 54)], fill=GOLD)
    d.ellipse([x + w * 0.14, y + h * 0.30, x + w * 0.30, y + h * 0.46], outline=TEAL, width=3)
    f = F(F_BLACK, 11)
    d.text((x + 8, y + 6), "19TH ELECTRON", font=f, fill=NAVY)


def scene_bowl(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 200))
    d.pieslice([x + w * 0.22, y + h * 0.30, x + w * 0.78, y + h * 0.78], 0, 180, fill=RED)
    d.rectangle([x + w * 0.22, y + h * 0.52, x + w * 0.78, y + h * 0.55], fill=RED)
    for k in range(3):
        sx = x + w * (0.36 + k * 0.13)
        d.arc([sx, y + h * 0.10, sx + 12, y + h * 0.30], 270, 90, fill=GREY, width=2)
    f = F(F_BLACK, 12)
    d.text((x + 8, y + 6), "16 HOTSPOTS", font=f, fill=RED)


SCENES = {
    "eu": scene_eu, "trade": scene_trade, "chart": scene_chart_up,
    "ship": scene_ship, "drone": scene_drone, "building": scene_building,
    "mine": scene_mine, "fire": scene_fire, "ballot": scene_ballot,
    "storm": scene_storm, "rocket": scene_rocket, "bowl": scene_bowl,
}

# ---------------------------------------------------------------- top strip
f = F(F_BOLD, 13)
d.text((16, 10), "THE WORLD IN ONE PAGE", font=f, fill=INK)
r = "30 STORIES - 7 REGIONS - EVERY ONE FROM FRIDAY 27 NOV 2026"
d.text((W - 16 - tw(r, f), 10), r, font=f, fill=INK)
d.line([16, 32, W - 16, 32], fill=INK, width=2)

# ---------------------------------------------------------------- masthead
f = F(F_SERIF, 54)
t = "Friday 27 November 2026"
d.text(((W - tw(t, f)) / 2, 40), t, font=f, fill=INK)
d.line([16, 106, W - 16, 106], fill=RED, width=3)
f = F(F_BOLD, 14)
t = "EU summit ends with no budget deal  -  CPTPP opens its doors to Indonesia  -  Asia markets roar back"
d.text(((W - tw(t, f)) / 2, 112), t, font=f, fill=(120, 32, 24))

# ---------------------------------------------------------------- numbers
nums = [
    ("EUR45BN", "UKRAINE LOAN LEFT\nBLOCKED IN BRUSSELS"),
    ("900,000+", "US HOMES WITHOUT POWER\nIN THANKSGIVING STORM"),
    ("155", "RUSSIAN DRONES IN ONE\nNIGHT - 110 DOWNED"),
    ("13 DEAD", "PONGKOR MINE SEARCH\nCLOSED - 14 MISSING"),
    ("+4.34%", "KOSPI LEADS ASIA'S\nRELIEF RALLY"),
    ("$61,573", "BITCOIN RECLAIMS $61K\nIN CRYPTO BOUNCE"),
]
x = 16
cw = (W - 32) / 6
for i, (big, lab) in enumerate(nums):
    cx = x + i * cw
    fb = F(F_BLACK, 24)
    d.text((cx + (cw - tw(big, fb)) / 2, 138), big, font=fb, fill=NAVY)
    fl = F(F_BOLD, 9.5)
    yy = 170
    for ln in lab.split("\n"):
        d.text((cx + (cw - tw(ln, fl)) / 2, yy), ln, font=fl, fill=GREY)
        yy += 12
    if i:
        d.line([cx, 140, cx, 190], fill=LINE, width=1)
d.line([16, 196, W - 16, 196], fill=INK, width=2)

# ---------------------------------------------------------------- leads
leads = [
    (1, "eu", RED, "EUROPE - BRUSSELS",
     "EU leaders leave Brussels with no budget deal",
     "After 12+ hours of talks, leaders fail to agree the 2028-34 budget or a EUR45bn loan for Ukraine. Macron sets an end-of-year deadline. (AP)"),
    (2, "trade", TEAL, "ASIA-PACIFIC - HANOI",
     "CPTPP opens accession talks with Indonesia",
     "The bloc's 12 members agree in Hanoi to start accession talks with Indonesia, the Philippines and the UAE, and set up working groups. (Reuters)"),
    (3, "chart", NAVY, "MARKETS - FRIDAY SESSION",
     "Asia's relief rally: Shanghai +3.73%, Kospi +4.34%",
     "China's SSE jumps to 3,606.49 and Seoul's Kospi climbs 4.34% to 4,915.68 as Beijing pledges market support; Nikkei +2.11%. (FXStreet)"),
]
lx, ly, lw, lh = 16, 206, 322, 208
for i, (n, sc, col, kick, head, body) in enumerate(leads):
    cx = lx + i * (lw + 13)
    d.rectangle([cx, ly, cx + lw, ly + lh], fill=CARD, outline=LINE)
    SCENES[sc](cx + 8, ly + 8, lw - 16, 84)
    badge(cx + 12, ly + 100, n, col)
    fk = F(F_BOLD, 10)
    d.text((cx + 38, ly + 104), kick, font=fk, fill=col)
    fh = F(F_BLACK, 16.5)
    yy = block(cx + 12, ly + 122, head, fh, lw - 24, 19, INK, 2)
    fb2 = F(F_REG, 11.5)
    block(cx + 12, max(yy, ly + 160), body, fb2, lw - 24, 14, (52, 52, 48), 3)

# ---------------------------------------------------------------- region bar
ry = 424
d.rectangle([16, ry, W - 16, ry + 22], fill=INK)
f = F(F_BOLD, 12)
t = "EUROPE  -  MIDDLE EAST  -  ASIA-PACIFIC  -  INDONESIA  -  AMERICAS  -  AFRICA  -  MARKETS"
d.text(((W - tw(t, f)) / 2, ry + 5), t, font=f, fill=(255, 253, 246))

# ---------------------------------------------------------------- story cards
cards = [
    (4, "ship", RED, "MIDDLE EAST",
     "US disables ship breaching Iran blockade",
     "CENTCOM says a US aircraft disabled the Palau-flagged Pacific Archer in the Gulf of Oman - the 6th vessel stopped, 158 redirected. Tehran vows a reply."),
    (5, "drone", NAVY, "UKRAINE WAR",
     "Russia fires 155 drones in one night",
     "Ukraine downs 110 of 155 drones, 83 of them jet Shaheds; impacts at 27 sites kill at least 4 people and injure 12 in the Zhytomyr region."),
    (6, "building", RED, "GAZA",
     "Strikes kill 8 Palestinians despite ceasefire",
     "Air and drone strikes hit Al-Mawasi and Gaza City; a separate strike near an MSF clinic kills 2 watchmen, taking MSF's Gaza staff toll to 17."),
    (7, "mine", (140, 100, 40), "INDONESIA",
     "Pongkor mine search closed: 13 dead",
     "Basarnas ends the Bogor gold-mine search at 20:00 WIB - 13 miners dead, 14 missing of 27 - ruling the flooded pits too dangerous. Police name 2 suspects."),
    (8, "fire", RED, "INDONESIA",
     "Prabowo: hundreds of firms probed on fires",
     "At Bank Indonesia's annual meeting, the president vows 'no tolerance' as police and prosecutors investigate hundreds of corporations over land fires."),
    (9, "ballot", (110, 70, 130), "NEW ZEALAND",
     "Final count leaves coalition 1 seat short",
     "The National-led coalition takes 65 of 130 seats - one short of a majority. The new Opportunity Party's 7 seats now hold the balance of power."),
    (10, "storm", NAVY, "UNITED STATES",
     "Nor'easter cuts power to 900,000+ homes",
     "The Thanksgiving storm delays 2,000+ flights, dumps up to 15in of snow on Missouri and postpones the Macy's parade for the first time in 100 years."),
    (11, "rocket", TEAL, "SPACE",
     "Rocket Lab flies a record 19th Electron",
     "Electron lifts off from Mahia at 0015 UTC, deploying Synspective's StriX radar satellite to 569 km - a company record, and its 14th flight for Synspective."),
    (12, "bowl", GOLD, "GLOBAL - UN",
     "UN: hunger to worsen in 16 hotspots",
     "FAO and WFP list 16 hunger hotspots for Dec-May, up from 13, with famine risk in parts of Sudan and South Sudan and 19.5m Sudanese acutely food-insecure."),
]
gx, gy, gw, gh, gap = 16, 456, 322, 104, 8
for i, (n, sc, col, kick, head, body) in enumerate(cards):
    cx = gx + (i % 3) * (gw + 13)
    cy = gy + (i // 3) * (gh + gap)
    d.rectangle([cx, cy, cx + gw, cy + gh], fill=CARD, outline=LINE)
    SCENES[sc](cx + 8, cy + 8, 92, gh - 16)
    badge(cx + 108, cy + 10, n, col, r=9)
    fk = F(F_BOLD, 9)
    d.text((cx + 132, cy + 12), kick, font=fk, fill=col)
    fh = F(F_BLACK, 12.5)
    yy = block(cx + 108, cy + 26, head, fh, gw - 118, 14.5, INK, 2)
    fb2 = F(F_REG, 10)
    block(cx + 108, yy + 1, body, fb2, gw - 118, 12, (52, 52, 48), 4)

# ---------------------------------------------------------------- also index
ay = 792
d.line([16, ay, W - 16, ay], fill=INK, width=2)
f = F(F_BLACK, 13)
d.text((16, ay + 6), "ALSO ON FRIDAY 27 NOVEMBER", font=f, fill=INK)
also = [
    "IDF strikes Hezbollah's Radwan camp and dozens of rockets in Lebanon's Bekaa Valley",
    "Ukrainian drones hit the Efremov synthetic-rubber plant in Russia's Tula region overnight",
    "Zelenskyy tells the BBC Putin is 'an aggressor and a killer' who 'can't be a friend'",
    "North Korea pauses military aid to Russia after a rift over Moscow's Seoul outreach - HUR",
    "Attacks kill at least 21 civilians across Sudan's Kordofan and Darfur regions",
    "Ex-PM Hamdok meets President Ramaphosa in Pretoria to push a Sudan peace process",
    "8 migrants found dead on a boat off the Canary Islands; about 90 people rescued",
    "Ecuador's El Nino floods: 34 dead and 47,000 affected, risk agency SNGR reports",
    "Hackers breach the US Air Force's Cloud One platform, Reuters reports",
    "OpenAI countersues Apple over trade secrets in a San Jose federal court",
    "Bank Indonesia lifts its 2027 outlook: growth 5.2-6.0%, bank credit 9-13%",
    "Wage subsidy of Rp900,000 for 13.3m workers promised 'soon' - Rp12tn budget",
    "Indonesia answers US AI-chip controls with 3 measures, Minister Meutya Hafid says",
    "Magnitude 4.6 quake off Tobelo, North Maluku - green alert, no damage reported",
    "Gold +2.45% to $3,670.80 and silver +6.75% as oil holds $85 before OPEC+ meets",
    "NASA's first space-crop system will fly to the ISS on Cygnus NG-25, launch due 29 Nov",
    "US restricts exports to 7 entities in Malaysia, Singapore and Thailand",
    "Football: Forest 3-2 Chelsea, Juventus 4-1 Omonia, Crystal Palace 2-1 Real Sociedad",
]
fa = F(F_REG, 11)
colw = (W - 32 - 16) / 2
for i, s in enumerate(also):
    cx = 16 + (i % 2) * (colw + 16)
    cy = ay + 27 + (i // 2) * 13.5
    d.text((cx, cy), str(13 + i) + ".", font=F(F_BOLD, 11), fill=NAVY)
    block(cx + 26, cy, s, fa, colw - 26, 12.5, (40, 40, 38), 1)

# ---------------------------------------------------------------- date check + footer
dy = 938
d.rectangle([16, dy, W - 16, dy + 52], fill=(238, 230, 208), outline=LINE)
f = F(F_BLACK, 11.5)
d.text((26, dy + 7), "DATE CHECK - LEFT OUT ON PURPOSE (OTHER DAYS' NEWS):", font=f, fill=RED)
fd = F(F_REG, 11)
block(26, dy + 24,
      "US tariffs on 14 economies and the Nvidia AI-server shipment halt (both Wed 25 Nov) - only Jakarta's Friday reply counts here. "
      "Bangkok's refinery fire and Hong Kong's fire-anniversary mourning (Thu 26 Nov). Cartagena's supermarket hostage rescue (24-25 Nov).",
      fd, W - 52, 13, (60, 54, 44), 2)
f = F(F_BOLD, 10.5)
t = "THE WORLD IN ONE PAGE - drawn from Friday 27 November 2026 reporting by Reuters, AP, AFP, Anadolu, ANTARA and national outlets - every story dated 27 Nov 2026"
d.text(((W - tw(t, f)) / 2, 998), t, font=f, fill=GREY)

img.save(OUT)
img.resize((300, 300)).save(OUT300)
print("saved", OUT)
