#!/usr/bin/env python3
"""news-image-20261127 v2 — broadsheet front page, rebuilt after Yang Mulia's verdict
("perbaiki, atur tata letaknya, fontnya, gambarnya, grafiknya, diagramnya, masih ai slop").

Built with drawsvg (skill bounty-image-svg) as one SVG, rasterised by headless
Chromium at 2x and downscaled with PIL. Local fonts only: Noto Serif Display
(masthead), Liberation Serif (headlines/body), Liberation Sans (labels).
Deterministic: same code -> same SVG -> same PNG.

Layout (1024x1024): masthead+index 0-164 · lead zone 168-440 · story grid
448-760 · map 768-848 · briefs 856-988 · footer 996-1024.
"""
import drawsvg as dw
from PIL import ImageFont

W = H = 1024
M = 36
CW = W - 2 * M

PAPER = "#f6f1e4"
INK = "#1a1610"
MUTED = "#6f6450"
HAIR = "#c3b797"
RED = "#9c1f1f"
BLUE = "#33526b"
GREYDOT = "#9aa3ab"
LAND = "#dde1cb"
LANDLINE = "#a3ab8d"

SERIF = "Liberation Serif"
SANS = "Liberation Sans"
DISPLAY = "Noto Serif Display"

F_SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
F_SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
F_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
F_SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

_cache = {}
def _pf(path, size):
    k = (path, size)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(path, int(round(size)))
    return _cache[k]

def tw(s, path, size, ls=0.0):
    f = _pf(path, size)
    b = f.getbbox(s)
    return (b[2] - b[0]) * 1.01 + ls * max(len(s) - 1, 0)

def wrap(s, path, size, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, path, size) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

d = dw.Drawing(W, H)
d.append(dw.Rectangle(0, 0, W, H, fill=PAPER))

def T(x, y, s, fam, size, fill=INK, weight=None, style=None, anchor="start", ls=None, tl=None):
    kw = {}
    if weight: kw["font_weight"] = weight
    if style: kw["font_style"] = style
    if ls is not None: kw["letter_spacing"] = ls
    if tl is not None:
        kw["textLength"] = tl
        kw["lengthAdjust"] = "spacing"
    d.append(dw.Text(s, size, x, y, font_family=fam, fill=fill, text_anchor=anchor, **kw))

def rule(x1, x2, y, wdt=1, color=INK):
    d.append(dw.Line(x1, y, x2, y, stroke=color, stroke_width=wdt))

def vrule(x, y1, y2, wdt=1, color=HAIR):
    d.append(dw.Line(x, y1, x, y2, stroke=color, stroke_width=wdt))

def para(x, y, s, width, size=10, lh=13.5, fam=SERIF, path=F_SERIF, fill=INK, justify=True):
    for i, ln in enumerate(wrap(s, path, size, width)):
        lines = wrap(s, path, size, width)
        last = (i == len(lines) - 1)
        T(x, y, ln, fam, size, fill=fill, tl=width if (justify and not last) else None)
        y += lh
    return y

def headline(x, y, s, width, size, lh=None):
    lh = lh or size * 1.12
    for ln in wrap(s, F_SERIF_B, size, width):
        T(x, y, ln, SERIF, size, weight="bold")
        y += lh
    return y

def kicker(x, y, num, region, badge):
    d.append(dw.Rectangle(x, y - 8, 16, 2.5, fill=RED))
    label = f"{num} · {region}"
    T(x + 21, y, label, SANS, 9, weight="bold", ls=1.1)
    bw = tw(label, F_SANS_B, 9, ls=1.1)
    T(x + 21 + bw + 7, y, badge, SANS, 8, fill=MUTED, ls=1.1)

def source(x, y, s):
    T(x, y, s.upper(), SANS, 7.5, fill=MUTED, ls=0.8)

# ============================ MASTHEAD ============================
rule(M, W - M, 26, 1)
T(M, 42, "ALL THE WORLD'S NEWS ON ONE PAGE", SANS, 9.5, fill=MUTED, ls=1.6)
T(W - M, 42, "NO. 2026-11-27 · 30 STORIES", SANS, 9.5, fill=MUTED, ls=1.6, anchor="end")
T(W / 2, 96, "THE WORLD IN ONE DAY", DISPLAY, 53, weight="900", anchor="middle", ls=0.5)
rule(M, W - M, 108, 3)
rule(M, W - M, 113, 1)
T(M, 130, "FRIDAY, 27 NOVEMBER 2026", SANS, 11, weight="bold", ls=1.2)
T(W - M, 130, "EDITED FROM WIRE REPORTS", SANS, 10, fill=MUTED, ls=1.2, anchor="end")
rule(M, W - M, 140, 1, HAIR)
idx = [("€45bn", "Ukraine loan — no deal"), ("$97.71", "Brent crude"), ("155", "drones over Ukraine"),
       ("65/130", "NZ coalition seats"), ("16", "hunger hotspots"), ("12,021", "Ebola cases in Congo")]
ix = M
for i, (n, cap) in enumerate(idx):
    T(ix, 156, n, SERIF, 13, weight="bold")
    ix += tw(n, F_SERIF_B, 13) + 5
    T(ix, 156, cap, SERIF, 11, style="italic", fill="#3d362a")
    ix += tw(cap, F_SERIF_I, 11)
    if i < len(idx) - 1:
        T(ix + 6, 156, "·", SERIF, 12, fill=MUTED)
        ix += 16
rule(M, W - M, 164, 1, HAIR)

# ============================ LEAD ZONE (168-440) ============================
LY = 176
LX, LW = M, 556
RX, RW = 624, W - M - 624
vrule(608, LY, 440)

# ---- Story 1 (lead): EU loan ----
kicker(LX, LY + 8, 1, "EUROPE", "OFFICIAL")
y = headline(LX, LY + 38, "EU leaders fail to agree €45bn Ukraine loan", LW, 28, lh=31)
y = para(LX, y + 2, "Twelve hours in Brussels end without a deal on the 2027 loan or the 2028–34 budget; the decision is pushed to 17–18 December.", LW, size=12.5, lh=15.5, path=F_SERIF_I, justify=False)
sub_w = (LW - 18) / 2
body1 = ("An extraordinary summit broke up with no agreement on the proposed €45 billion loan to cover "
         "Ukraine's 2027 budget, nor on the Union's 2028–34 budget. Financed by joint EU borrowing, it "
         "would sit on top of the €90 billion already agreed for 2026–27.")
body2 = ("Twenty-four of the 27 member states backed the proposal, Council president António Costa said. "
         "Hungary, Slovakia and Czechia held out; Bulgaria would join only the non-military part. Leaders "
         "return to the question on 17–18 December.")
y1 = para(LX, y + 4, body1, sub_w, size=9.5, lh=12.5)
y2 = para(LX + sub_w + 18, y + 4, body2, sub_w, size=9.5, lh=12.5)
gy = max(y1, y2) + 6
source(LX, gy + 4, "AP / Council of the EU · Fri")
gy += 18
T(LX, gy, "THE LOAN VOTE — 24 OF 27 STATES BACKED IT", SANS, 8.5, weight="bold", ls=1.0)
sq, gap = 12, 4
for i in range(27):
    cx = LX + (i % 14) * (sq + gap)
    cy = gy + 8 + (i // 14) * (sq + gap)
    if i < 24:
        d.append(dw.Rectangle(cx, cy, sq, sq, fill=INK))
    else:
        d.append(dw.Rectangle(cx, cy, sq, sq, fill="none", stroke=INK, stroke_width=1.2))
lx2 = LX + 14 * (sq + gap) + 12
T(lx2, gy + 18, "24 backed · 3 held out:", SERIF, 10)
T(lx2, gy + 31, "Hungary, Slovakia, Czechia", SERIF, 10)
T(lx2, gy + 44, "Bulgaria: non-military only", SERIF, 10, style="italic", fill="#3d362a")

# ---- Story 2 (right rail): Brent ----
kicker(RX, LY + 8, 2, "MIDDLE EAST", "REPORTED")
y = headline(RX, LY + 36, "Brent jumps to $97.71 as Hormuz and Saudi attacks shake supply", RW, 17.5, lh=20)
y = para(RX, y + 2, "Oil rose $1.14 (+1.2%) by 07:45 GMT on Friday, its first weekly gain in four weeks. Iran says two tankers hit mines near Khasab, Oman; Thursday's strike on the Jazan refinery killed one worker.", RW, size=9.5, lh=12.5)
cy0 = y + 12
T(RX, cy0, "BRENT CRUDE, $ PER BARREL", SANS, 8.5, weight="bold", ls=1.0)
base = cy0 + 52
vals = [("Thu settle", 96.57), ("Fri 07:45 GMT", 97.71)]
lo, hi = 94.5, 99.0
for i, (lab, v) in enumerate(vals):
    bx = RX + 10 + i * 88
    bh = (v - lo) / (hi - lo) * 36
    d.append(dw.Rectangle(bx, base - bh, 50, bh, fill=BLUE if i == 0 else RED))
    T(bx + 25, base - bh - 5, f"${v:.2f}", SANS, 10, weight="bold", anchor="middle")
    T(bx + 25, base + 12, lab, SANS, 8, fill=MUTED, anchor="middle")
rule(RX, RX + RW, base, 1)
T(RX + 190, base - 26, "+1.2%", SERIF, 15, weight="bold", fill=RED)
T(RX + 190, base - 12, "first weekly gain", SERIF, 9.5, style="italic", fill="#3d362a")
T(RX + 190, base, "in four weeks", SERIF, 9.5, style="italic", fill="#3d362a")
source(RX, base + 26, "Reuters · Fri 07:45 GMT")
# rail note under Brent: what moved it, as ruled text (no second story crammed in)
ny = base + 44
rule(RX, RX + RW, ny - 10, 1, HAIR)
T(RX, ny + 2, "WHY IT MOVED", SANS, 8.5, weight="bold", ls=1.0)
para(RX, ny + 16, "Tankers attacked in the Strait of Hormuz and a projectile strike on Saudi Aramco's Jazan refinery revived fears over Middle East supply. Analysts say $100 is within reach.", RW, size=9.5, lh=12.5)

# ============================ STORY GRID (448-788) ============================
rule(M, W - M, 448, 1)
GY = 458
colw = (CW - 3 * 16) / 4
rowh0, rowh = 96, 78
row_y = [GY, GY + rowh0, GY + rowh0 + rowh, GY + rowh0 + 2 * rowh]
row_h = [rowh0, rowh, rowh, rowh]

# Story 3 spans two columns, with the drone pictogram at its right
SX, SW = M, colw * 2 + 16
kicker(SX, GY + 8, 3, "EUROPE", "REPORTED")
y = headline(SX, GY + 28, "Russia fires 155 drones at Ukraine; NATO jets scrambled", SW - 156, 17, lh=18.5)
y = para(SX, y + 1, "Overnight into Friday, 83 of the 155 were jet-powered Shaheds; Ukraine says 110 were intercepted. Strikes at 27 locations killed one man, injured 16+. Estonia raised an air-threat warning. — Kyiv Post/ERR", SW - 156, size=9, lh=11)
px0 = SX + SW - 146
T(px0, GY + 12, "155 LAUNCHED", SANS, 8, weight="bold", ls=0.8)
cols, r, sp = 20, 2.3, 6.9
for i in range(155):
    cx = px0 + 3 + (i % cols) * sp
    cyy = GY + 22 + (i // cols) * sp
    d.append(dw.Circle(cx, cyy, r, fill=GREYDOT if i < 110 else RED))
ly3 = GY + 22 + 8 * sp + 9
d.append(dw.Circle(px0 + 3, ly3 - 3, r, fill=GREYDOT))
T(px0 + 10, ly3, "110 intercepted", SERIF, 8)
d.append(dw.Circle(px0 + 78, ly3 - 3, r, fill=RED))
T(px0 + 85, ly3, "45 through", SERIF, 8)

cards = [
    ("NORTH AMERICA", "REPORTED", "Hackers breach US Air Force Cloud One",
     "Reuters: the cloud holding tactical and logistics data was breached; found during an upgrade in the past month. Who did it is unknown. — Reuters"),
    ("OCEANIA", "OFFICIAL", "New Zealand final count leaves parliament deadlocked",
     "Coalition 65 of 130 — one short of a majority. National 40, ACT 13, NZ First 12; left bloc 58. Opportunity (7) holds the balance. — Electoral Commission/AP"),
    ("GLOBAL", "OFFICIAL", "UN warns hunger will worsen in 16 hotspots",
     "FAO/WFP list for Dec 2026–May 2027 grows 13 → 16. Sudan, South Sudan, Somalia, northern Nigeria, Yemen highest concern; famine risk in 13 Sudan areas. — FAO/WFP"),
    ("AFRICA", "OFFICIAL", "WHO issues new Ebola guidance as Congo toll reaches 12,021",
     "Bundibugyo strain, 5,904 deaths, 8 provinces since May; no vaccine. Fighting in Ituri is evacuating responders. WHO posted new guidance Friday. — WHO"),
    ("ASIA", "REPORTED", "Karachi toll rises to 8; man pulled alive after 54 hours",
     "Muhammad Adil, 28, rescued Friday from the 6-storey building that fell Wednesday. About 10 still missing; Sindh removed the buildings-control chief. — AP/Dawn"),
    ("MIDDLE EAST", "REPORTED", "Israel strike targets Hamas chief's son in Gaza City",
     "Dawn strike Friday aimed at Izzeldeen al-Hayya, son of Hamas chief Khalil al-Hayya; he survived, his daughter-in-law was wounded. — Ynet"),
    ("EUROPE", "REPORTED", "Russian sabotage in EU up 16% in a year, study says",
     "Incidents rose 16% over the past year, with Germany and Poland the most-targeted countries, a study reported Friday."),
    ("ASIA", "REPORTED", "China stocks surge as cabinet pledges market support",
     "Shares jumped Friday after the State Council promised stronger support for capital markets and urged state investors to buy. — Reuters"),
    ("AMERICAS", "REPORTED", "Black Friday: shoppers spend more, get less",
     "Adobe forecasts $12.9bn online Friday (+9.2%); Thanksgiving hit $7.1bn (+10.4%). NRF sees a $1.013tn season (+4.2%); inflation runs 3.8%. — Adobe/NRF"),
    ("GLOBAL", "REPORTED", "US pushed Venezuela and Iraq to quit OPEC, sources say",
     "Reuters exclusive: Washington pressed both states to leave OPEC; neither has announced a withdrawal. The State Department disputes parts of it. — Reuters"),
    ("AFRICA", "REPORTED", "Johannesburg picks Mashaba as mayor in ANC-backed deal",
     "The city council elected Herman Mashaba mayor on Friday under a deal backed by the ANC, Reuters reported. — Reuters"),
    ("EUROPE", "REPORTED", "Eight migrants found dead on boat off Canary Islands",
     "Spanish rescue found at least eight dead on a boat carrying about 100 people off the Canary Islands Friday; six were airlifted to hospital. — Reuters"),
]
slots = [(2, 0), (3, 0),
         (0, 1), (1, 1), (2, 1), (3, 1),
         (0, 2), (1, 2), (2, 2), (3, 2),
         (0, 3), (1, 3)]
for i, (region, b, head, body) in enumerate(cards):
    col, row = slots[i]
    x = M + col * (colw + 16)
    y = row_y[row]
    if col > 0:
        vrule(x - 8, y - 2, y + row_h[row] - 10)
    kicker(x, y + 8, i + 4, region, b)
    yy = headline(x, y + 25, head, colw, 11.5, lh=12.5)
    yy = para(x, yy + 1, body, colw, size=8, lh=10)
# date-check box, row 3 cols 2-3
bx, by = M + 2 * (colw + 16), row_y[3]
vrule(bx - 8, by - 2, by + rowh - 10)
d.append(dw.Rectangle(bx, by, colw * 2 + 16, rowh - 8, fill="none", stroke=INK, stroke_width=1))
T(bx + 10, by + 15, "DATE CHECK — NOT 27 NOVEMBER, EXCLUDED", SANS, 8.5, weight="bold", ls=0.8)
para(bx + 10, by + 28, "ECB pick Thu 26 Nov · Jazan refinery hit Thu 26 Nov · Gaza strikes Thu killed 10 · Cairo tanker fire Wed 25 Nov (31 dead) · Karachi building collapse Wed 25 Nov (Friday's rescue counted) · corvette sunk 22 Nov.", colw * 2 + 16 - 20, size=8, lh=10.5)

# ============================ MAP (796-868) ============================
MY = GY + rowh0 + 3 * rowh + 8  # 796
rule(M, W - M, MY, 1)
T(M, MY + 15, "WHERE IT HAPPENED", SANS, 9.5, weight="bold", ls=1.4)
T(W - M, MY + 15, "NUMBERS MATCH THE STORIES ABOVE", SANS, 8, fill=MUTED, ls=1.2, anchor="end")
map_y0, map_h = MY + 22, 50
def mp(lon, lat):
    return (M + (lon + 180) / 360 * CW, map_y0 + (70 - lat) / 112 * map_h)
for lon in range(-150, 181, 30):
    x1, _ = mp(lon, 0)
    d.append(dw.Line(x1, map_y0, x1, map_y0 + map_h, stroke="#ddd5bf", stroke_width=0.6))
for lat in (60, 30, 0, -30):
    _, y1 = mp(0, lat)
    d.append(dw.Line(M, y1, W - M, y1, stroke="#ddd5bf", stroke_width=0.6))
continents = [
    [(-168,65),(-150,70),(-135,69),(-125,71),(-115,68),(-100,69),(-92,66),(-85,66),(-82,60),(-78,58),(-68,52),(-60,46),(-66,44),(-70,42),(-74,40),(-76,35),(-80,32),(-81,26),(-84,30),(-90,29),(-95,29),(-97,26),(-97,22),(-94,18),(-90,14),(-84,10),(-79,8),(-86,13),(-92,15),(-97,16),(-102,18),(-105,20),(-110,23),(-114,29),(-117,33),(-121,35),(-124,42),(-124,48),(-130,55),(-140,60),(-152,60),(-162,61)],
    [(-77,7),(-72,11),(-64,10),(-55,6),(-50,0),(-44,-3),(-35,-8),(-39,-13),(-40,-20),(-46,-24),(-50,-29),(-54,-34),(-58,-39),(-62,-41),(-65,-45),(-67,-50),(-68,-54),(-70,-54),(-73,-50),(-74,-44),(-73,-37),(-71,-30),(-70,-20),(-70,-18),(-75,-15),(-78,-9),(-81,-4),(-80,1)],
    [(-6,35),(0,36),(3,37),(10,37),(11,34),(20,32),(30,31),(32,31),(34,28),(36,24),(38,21),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-1),(40,-6),(40,-11),(36,-18),(35,-23),(33,-27),(29,-31),(26,-34),(20,-35),(17,-32),(15,-27),(13,-20),(12,-15),(13,-10),(9,-2),(9,4),(4,6),(-2,5),(-8,5),(-13,8),(-17,15),(-17,21),(-15,26),(-10,31)],
    [(-9,37),(-9,43),(-2,44),(-1,46),(-5,48),(-2,50),(3,51),(6,53),(8,55),(8,57),(12,56),(18,56),(21,55),(24,58),(28,59),(30,60),(29,65),(32,70),(40,68),(55,68),(68,70),(80,73),(95,76),(108,74),(120,73),(135,72),(150,70),(165,69),(178,66),(178,62),(170,60),(162,58),(158,52),(152,46),(145,44),(142,40),(140,35),(132,33),(127,34),(122,31),(120,26),(114,22),(108,16),(109,12),(106,9),(103,2),(100,6),(98,10),(97,15),(93,18),(91,22),(88,22),(84,19),(80,14),(77,8),(74,13),(72,19),(68,23),(66,25),(61,25),(57,27),(52,26),(50,24),(48,28),(44,29),(43,12),(39,20),(35,28),(34,31),(36,36),(30,36),(27,37),(23,36),(19,40),(15,38),(12,42),(10,44),(7,44),(3,43),(0,39)],
    [(113,-22),(114,-27),(115,-33),(118,-35),(124,-33),(129,-32),(133,-32),(136,-35),(139,-37),(141,-38),(146,-39),(150,-37),(153,-30),(153,-24),(150,-22),(146,-19),(143,-14),(142,-11),(140,-18),(136,-12),(132,-11),(127,-14),(122,-17),(118,-20),(114,-21)],
    [(168,-46),(172,-43),(174,-41),(177,-38),(178,-37),(176,-38),(174,-40),(172,-42),(169,-46)],
]
for poly in continents:
    flat = []
    for lon, lat in poly:
        px, py = mp(lon, lat)
        flat += [round(px, 1), round(py, 1)]
    d.append(dw.Lines(*flat, close=True, fill=LAND, stroke=LANDLINE, stroke_width=0.8))
pins = [(1, 4, 50), (2, 56, 26), (3, 31, 49), (4, -98, 39), (5, 175, -41), (6, 30, 13), (7, 29, 1),
        (8, 67, 25), (9, 34, 31), (10, 10, 51), (11, 105, 35), (12, -92, 44), (13, -66, 10),
        (14, 28, -26), (15, -17, 28)]
for n, lon, lat in pins:
    px, py = mp(lon, lat)
    d.append(dw.Circle(px, py, 6.5, fill=RED))
    T(px, py + 2.4, str(n), SANS, 7, fill="#ffffff", weight="bold", anchor="middle")

# ============================ BRIEFS (876-986) ============================
BY = map_y0 + map_h + 8         # 876
rule(M, W - M, BY, 1)
T(M, BY + 16, "IN BRIEF — ALSO TODAY", SANS, 9.5, weight="bold", ls=1.4)
briefs = [
    ("ASIA", "Fashion brands shift $254m of orders from Bangladesh to India", "Zara, H&M moved orders Nov 1–18; losses above $400m.", "Reuters · Fri"),
    ("AFRICA", "Libya coast guard rescues 240 migrants on 7 boats", "Seven boats intercepted off the Libyan coast, officials said Friday.", "Press reports · Fri"),
    ("EUROPE", "Russian flotilla to Libya turned back after warship sunk", "Ukrainian sea drones reportedly sank a corvette in Benghazi on Nov 22.", "Reuters · Fri"),
    ("AFRICA", "Zambia holds rate at 10.75%", "Central bank kept the policy rate Friday as inflation eased to 6.4% in November.", "Reuters · Fri"),
    ("ASIA", "VW drags rivals into $1.2bn India tax fight", "Volkswagen told an Indian court the tax demand 'deserves to be quashed'; filing dated Nov 10, reported Friday.", "Reuters · Fri"),
    ("AFRICA", "South Africa's Purple Group probes cyber incident", "Platform restricted after an incident identified Nov 25.", "Reuters · Fri"),
    ("ASIA", "India Supreme Court: judicial member on every PMLA bench", "The court mandated a judicial member on all benches hearing money-laundering cases Friday.", "Press reports · Fri"),
    ("ASIA", "North Korea reportedly suspends military aid to Russia", "Reports Friday said Pyongyang paused military support for Moscow.", "Press reports · Fri"),
    ("EUROPE", "Britain contacts 100,000 veterans over readiness", "The MoD is contacting former service personnel about their readiness, reports said Friday.", "Press reports · Fri"),
    ("GLOBAL", "UN forecasts zero growth in global maritime trade", "The UN's trade body expects seaborne trade to stall, reported Friday.", "Press reports · Fri"),
    ("AMERICAS", "Strobe Talbott, post-Soviet envoy, dies at 80", "Former deputy secretary of state; death reported Friday.", "Press reports · Fri"),
    ("AMERICAS", "Thanksgiving storm aftermath: ~1m lost power; parade postponed", "About a million lost power Thursday; Macy's parade moved to Saturday.", "Reuters · Fri"),
    ("MIDDLE EAST", "Turkey–Pakistan–Saudi defence pact ratified; committee meets", "Erdogan approved the Mecca Joint Defence Agreement Friday; the joint committee met in Islamabad.", "Press reports · Fri"),
    ("EUROPE", "Spain ends election campaign", "Final day of campaigning Friday; housing, migration and the economy dominated.", "Press reports · Fri"),
    ("GLOBAL", "China and Japan reject US Section 301 tariffs", "Beijing and Tokyo pushed back Friday against the tariff move.", "Press reports · Fri"),
]
bw = (CW - 2 * 16) / 3
for i, (region, head, body, src) in enumerate(briefs):
    col, row = i % 3, i // 3
    x = M + col * (bw + 16)
    y = BY + 29 + row * 18
    if col > 0:
        vrule(x - 8, y - 9, y + 10)
    T(x, y, f"{i+16}.", SERIF, 9.5, weight="bold", fill=RED)
    T(x + 20, y, f"{region} — ", SERIF, 9, weight="bold")
    rw = tw(f"{region} — ", F_SERIF_B, 9)
    hl = wrap(head, F_SERIF_B, 9, bw - 20 - rw)
    T(x + 20 + rw, y, hl[0], SERIF, 9, weight="bold")
    bl = wrap(body, F_SERIF, 8.5, bw - 20)
    T(x + 20, y + 9.5, bl[0], SERIF, 8.5, fill="#3d362a")

# ============================ FOOTER ============================
FY = 1005
rule(M, W - M, FY - 9, 1, HAIR)
T(M, FY + 1, "SOURCES: AP · REUTERS · FAO/WFP · WHO · NZ ELECTORAL COMMISSION · COUNCIL OF THE EU · KYIV POST · ERR · YNET · DAWN", SANS, 7.5, fill=MUTED, ls=0.6)
T(M, FY + 12, "Every story happened or was first reported on Friday 27 November 2026. OFFICIAL = authority said it · REPORTED = news agency reporting. AI-generated summary of public reporting — not an official record.", SANS, 7.5, fill=MUTED)

d.save_svg("page.svg")
print("saved page.svg")
