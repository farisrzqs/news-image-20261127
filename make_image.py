#!/usr/bin/env python3
"""Entry image for make.fun news-image-20261127: "Sum up 27 November's world news in one image".

One 1024x1024 front page for Friday 27 November 2026, drawn from shapes with PIL (no photos,
no image model): masthead, region counts, key-numbers strip, three hero stories with drawn
illustrations, twelve cards, a world map strip with numbered pins, briefs 16-30, and a date-check
box excluding nearby stories that are not from 27 November. Every story carries region, a
confidence badge (OFFICIAL / CONFIRMED / REPORTED / CLAIM), a headline, a one- or two-line body
with a date anchor, and a source. Run to regenerate entry.png deterministically.
"""
from PIL import Image, ImageDraw, ImageFont
import math

W = H = 1024
PAPER = (247, 243, 234)
INK = (28, 26, 22)
MUTED = (96, 90, 78)
LINE = (201, 193, 176)
CARD = (255, 253, 247)
RED = (178, 34, 34)
DARK = (20, 20, 20)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FM = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def font(p, s):
    return ImageFont.truetype(p, s)

def text(x, y, s, f, fill=INK):
    d.text((x, y), s, font=f, fill=fill)

def tw(s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0]

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def badge(x, y, label):
    f = font(FM, 8)
    w = tw(label, f) + 8
    colors = {"OFFICIAL": (31, 94, 46), "CONFIRMED": (31, 94, 46), "REPORTED": (154, 105, 16), "CLAIM": (150, 40, 40)}
    c = colors.get(label, MUTED)
    d.rounded_rectangle([x, y, x + w, y + 13], 3, outline=c, width=1)
    text(x + 4, y + 2, label, f, c)
    return x + w + 5

# ---------- masthead ----------
text(28, 14, "THE WORLD IN ONE DAY", font(FB, 40))
text(30, 60, "FRIDAY, 27 NOVEMBER 2026  ·  ALL OF TODAY'S NEWS ON ONE PAGE", font(FM, 12), MUTED)
text(W - 28 - tw("NO. 2026-11-27", font(FM, 11)), 20, "NO. 2026-11-27", font(FM, 11), MUTED)
d.line([(28, 84), (W - 28, 84)], fill=INK, width=2)
counts = [("EUROPE 7", (38, 84, 124)), ("MIDDLE EAST 3", (154, 74, 30)), ("ASIA 6", (31, 94, 46)),
          ("AFRICA 5", (122, 54, 120)), ("AMERICAS 4", (46, 92, 96)), ("OCEANIA 1", (150, 96, 20)),
          ("GLOBAL 4", (70, 70, 70))]
x = 28
for label, c in counts:
    d.rectangle([x, 90, x + 9, 99], fill=c)
    text(x + 13, 89, label, font(FM, 10), INK)
    x += tw(label, font(FM, 10)) + 30
d.line([(28, 108), (W - 28, 108)], fill=LINE, width=1)

# ---------- key numbers ----------
nums = [("€45bn", "Ukraine loan backed\nby 24/27, no deal"), ("155", "drones fired at\nUkraine overnight"),
        ("$97.71", "Brent crude Friday\n07:45 GMT, +1.2%"), ("65/130", "NZ coalition seats —\none short of majority"),
        ("16", "hunger hotspots\n(up from 13)"), ("12,021", "Ebola cases in Congo\n(5,904 deaths)")]
kw = (W - 56 - 5 * 8) / 6
for i, (n, cap) in enumerate(nums):
    x = 28 + i * (kw + 8)
    d.rounded_rectangle([x, 116, x + kw, 164], 5, fill=CARD, outline=LINE)
    text(x + 8, 120, n, font(FB, 19), RED if i in (0, 2) else INK)
    for j, ln in enumerate(cap.split("\n")):
        text(x + 8, 143 + j * 10, ln, font(FM, 7), MUTED)

# ---------- story data ----------
heroes = [
    ("EUROPE", "OFFICIAL", "EU leaders fail to agree €45bn Ukraine loan",
     "Extraordinary Brussels summit ends after 12+ hours with no deal on the 2027 loan or the 2028–34 budget; decision pushed to 17–18 Dec. 24 of 27 states backed the loan; Hungary, Slovakia and Czechia held out, Bulgaria wanted non-military use only.",
     "AP / Council of the EU · Fri"),
    ("MIDDLE EAST", "REPORTED", "Brent jumps to $97.71 as Hormuz and Saudi attacks shake supply",
     "Oil rose $1.14 (+1.2%) by 07:45 GMT Friday, first weekly gain in four weeks. Iran claims two tankers hit mines near Khasab, Oman; Thursday's Jazan refinery hit killed one worker.",
     "Reuters · Fri 07:45 GMT"),
    ("EUROPE", "REPORTED", "Russia fires 155 drones at Ukraine; NATO jets scrambled over Baltics",
     "Overnight into Friday: 83 jet-powered Shaheds among 155 drones; Ukraine says 110 intercepted. Strikes at 27 locations in 9 regions killed 1, injured 16+; Estonia and Latvia warned of air threats.",
     "Kyiv Post / ERR · Fri"),
]

cards = [
    ("NORTH AMERICA", "REPORTED", "Hackers breach US Air Force Cloud One",
     "Reuters: the flagship cloud holding tactical, personnel and logistics data was breached; found during an upgrade in the past month. Who did it and what was taken is still unknown.", "Reuters · Fri"),
    ("OCEANIA", "OFFICIAL", "New Zealand final count leaves parliament deadlocked",
     "Electoral Commission: ruling coalition 65 of 130 seats — one short of a majority. National 40, ACT 13, NZ First 12; left bloc 58. The 7-seat Opportunity Party now holds the balance.", "Electoral Commission / AP · Fri"),
    ("GLOBAL", "OFFICIAL", "UN warns hunger will worsen in 16 hotspots",
     "FAO/WFP list for Dec 2026–May 2027 grows from 13 to 16. Sudan, South Sudan, Somalia, northern Nigeria and Yemen highest concern; famine risk in 13 areas of Sudan.", "FAO / WFP · Fri"),
    ("AFRICA", "OFFICIAL", "WHO issues new Ebola guidance as Congo toll reaches 12,021",
     "Bundibugyo strain, 5,904 deaths, 8 provinces since May; no vaccine. Fighting in Ituri is evacuating responders. WHO posted new guidance Friday; toll data came Thursday.", "WHO / Congo Health Ministry · Fri"),
    ("ASIA", "REPORTED", "Karachi toll rises to 8; man pulled alive after 54 hours",
     "Muhammad Adil, 28, rescued Friday from the 6-storey building that fell Wednesday. About 10 still missing; Sindh removed the buildings-control chief and ordered arrests.", "AP / Dawn · Fri"),
    ("MIDDLE EAST", "REPORTED", "Israel strike targets Hamas chief's son in Gaza City",
     "Dawn strike Friday aimed at Izzeldeen al-Hayya, son of Hamas chief Khalil al-Hayya; he survived, his daughter-in-law was wounded. A Hamas official confirmed he was the target.", "Ynet / Hamas official · Fri"),
    ("EUROPE", "REPORTED", "Russian sabotage in EU up 16% in a year, study says",
     "Incidents rose 16% over the past year, with Germany and Poland the most-targeted countries, according to a study reported Friday.", "Study reported Fri"),
    ("ASIA", "REPORTED", "China stocks surge as cabinet pledges market support",
     "Shares jumped Friday after the State Council promised stronger support for capital markets and urged state investors to buy.", "Reuters · Fri"),
    ("AMERICAS", "REPORTED", "Black Friday: shoppers spend more, get less",
     "Adobe forecasts $12.9bn online Friday (+9.2%); Thanksgiving hit $7.1bn (+10.4%). NRF sees a $1.013tn season (+4.2%) while inflation runs 3.8%.", "Adobe / NRF · Fri"),
    ("GLOBAL", "REPORTED", "US pushed Venezuela and Iraq to quit OPEC, sources say",
     "Reuters exclusive Friday: Washington pressed both states to leave OPEC; neither has announced a withdrawal. The State Department disputes parts of the account.", "Reuters · Fri"),
    ("AFRICA", "REPORTED", "Johannesburg picks Mashaba as mayor in ANC-backed deal",
     "The city council elected Herman Mashaba mayor on Friday under a deal backed by the ANC, Reuters reported.", "Reuters · Fri"),
    ("EUROPE", "REPORTED", "Eight migrants found dead on boat off Canary Islands",
     "Spanish rescue services found at least eight dead on a boat carrying about 100 people off the Canary Islands Friday; six were airlifted to hospital.", "Reuters · Fri"),
]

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

# ---------- hero illustrations (drawn from shapes) ----------
def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.42
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill)

def illo_eu(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 51, 102))  # EU blue
    cx, cy, R = x + w * 0.34, y + h * 0.52, min(w, h) * 0.34
    for i in range(12):
        a = -math.pi / 2 + i * 2 * math.pi / 12
        star(cx + R * math.cos(a), cy + R * math.sin(a), 7, (255, 204, 0))
    # document
    dx, dy, dw, dh = x + w * 0.58, y + h * 0.16, w * 0.36, h * 0.66
    d.rectangle([dx, dy, dx + dw, dy + dh], fill=(250, 248, 240), outline=(160, 155, 140))
    text(dx + 8, dy + 6, "€45bn", font(FB, 17), INK)
    text(dx + 8, dy + 28, "UKRAINE LOAN 2027", font(FM, 7), MUTED)
    for i in range(4):
        d.line([(dx + 8, dy + 42 + i * 9), (dx + dw - 10, dy + 42 + i * 9)], fill=(200, 196, 184), width=2)
    # NO DEAL stamp
    d.rectangle([dx + 6, dy + dh - 26, dx + dw - 6, dy + dh - 6], outline=RED, width=2)
    text(dx + 12, dy + dh - 22, "NO DEAL", font(FB, 13), RED)
    text(x + 10, y + h - 16, "24/27 BACKED IT · 3 HELD OUT", font(FM, 8), (255, 255, 255))

def illo_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(219, 233, 240))
    sea = y + h * 0.62
    d.rectangle([x, sea, x + w, y + h], fill=(46, 92, 140))
    # tanker hull + superstructure
    hx, hw = x + w * 0.10, w * 0.58
    d.polygon([(hx, sea), (hx + hw, sea), (hx + hw - 14, sea + 16), (hx + 12, sea + 16)], fill=(60, 60, 64))
    d.rectangle([hx + hw * 0.72, sea - 26, hx + hw * 0.94, sea], fill=(240, 238, 230), outline=(120, 120, 120))
    for i in range(4):
        d.rectangle([hx + 10 + i * (hw * 0.14), sea - 7, hx + 16 + i * (hw * 0.14), sea - 2], fill=(178, 34, 34))
    # naval mines
    for mx, my in [(x + w * 0.78, sea + 20), (x + w * 0.90, sea + 30), (x + w * 0.84, sea + 44)]:
        d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(30, 30, 30))
        for a in range(0, 360, 45):
            d.line([(mx, my), (mx + 10 * math.cos(math.radians(a)), my + 10 * math.sin(math.radians(a)))], fill=(30, 30, 30), width=2)
    # price chart arrow
    pts = [(x + w * 0.06, y + h * 0.42), (x + w * 0.30, y + h * 0.34), (x + w * 0.52, y + h * 0.38), (x + w * 0.78, y + h * 0.14)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(x + w * 0.78, y + h * 0.14), (x + w * 0.70, y + h * 0.13), (x + w * 0.76, y + h * 0.22)], fill=RED)
    text(x + w * 0.06, y + 6, "BRENT $97.71", font(FB, 14), INK)
    text(x + w * 0.06, y + 24, "+1.2% FRI 07:45 GMT", font(FM, 8), RED)

def illo_drones(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 44))
    # moon
    d.ellipse([x + w * 0.82, y + 10, x + w * 0.82 + 26, y + 36], fill=(230, 226, 200))
    # drone silhouettes (X quadcopters)
    def drone(cx, cy, s):
        d.ellipse([cx - s * 0.3, cy - s * 0.18, cx + s * 0.3, cy + s * 0.18], fill=(200, 204, 214))
        for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
            d.line([(cx, cy), (cx + sx * s * 0.55, cy + sy * s * 0.4)], fill=(200, 204, 214), width=2)
            d.ellipse([cx + sx * s * 0.55 - 4, cy + sy * s * 0.4 - 2, cx + sx * s * 0.55 + 4, cy + sy * s * 0.4 + 2], fill=(200, 204, 214))
    for cx, cy, s in [(0.18, 0.30, 16), (0.38, 0.20, 12), (0.55, 0.38, 18), (0.70, 0.24, 11), (0.28, 0.52, 10), (0.62, 0.58, 13)]:
        drone(x + w * cx, y + h * cy, s)
    # searchlight cone
    d.polygon([(x + w * 0.08, y + h), (x + w * 0.30, y + h * 0.30), (x + w * 0.44, y + h * 0.34)], fill=(90, 100, 130))
    # fighter jet silhouette
    jx, jy = x + w * 0.78, y + h * 0.50
    d.polygon([(jx - 26, jy), (jx + 10, jy - 6), (jx + 28, jy), (jx + 10, jy + 6)], fill=(160, 168, 186))
    d.polygon([(jx - 2, jy - 2), (jx - 14, jy - 16), (jx - 4, jy + 2)], fill=(160, 168, 186))
    d.polygon([(jx - 2, jy + 2), (jx - 14, jy + 16), (jx - 4, jy - 2)], fill=(160, 168, 186))
    text(x + 10, y + h - 16, "155 DRONES · 110 INTERCEPTED (UKRAINE)", font(FM, 8), (255, 255, 255))

illos = [illo_eu, illo_tanker, illo_drones]
hw3 = (W - 56 - 16) / 3
for i, (region, b, head, body, src) in enumerate(heroes):
    x = 28 + i * (hw3 + 8)
    d.rounded_rectangle([x, 172, x + hw3, 402], 6, fill=CARD, outline=LINE)
    illos[i](x + 8, 180, hw3 - 16, 96)
    text(x + 10, 282, f"{i+1} · {region}", font(FM, 9), RED)
    badge(x + hw3 - 78, 281, b)
    y = 298
    for ln in wrap(head, font(FB, 14), hw3 - 20)[:3]:
        text(x + 10, y, ln, font(FB, 14)); y += 17
    y += 1
    for ln in wrap(body, font(FR, 9), hw3 - 20)[:5]:
        text(x + 10, y, ln, font(FR, 9)); y += 12
    text(x + 10, 386, src, font(FM, 7), MUTED)

# ---------- cards ----------
cw = (W - 56 - 24) / 4
for i, (region, b, head, body, src) in enumerate(cards):
    col, row = i % 4, i // 4
    x = 28 + col * (cw + 8); y = 410 + row * 108
    d.rounded_rectangle([x, y, x + cw, y + 100], 5, fill=CARD, outline=LINE)
    text(x + 8, y + 6, f"{i+4} · {region}", font(FM, 8), RED)
    badge(x + cw - 72, y + 5, b)
    yy = y + 22
    for ln in wrap(head, font(FB, 11), cw - 16)[:2]:
        text(x + 8, yy, ln, font(FB, 11)); yy += 13
    yy += 1
    for ln in wrap(body, font(FR, 8), cw - 16)[:4]:
        text(x + 8, yy, ln, font(FR, 8)); yy += 10
    text(x + 8, y + 88, src, font(FM, 6), MUTED)

# ---------- map strip ----------
my = 742
d.rounded_rectangle([28, my, W - 28, my + 86], 6, fill=(232, 238, 244), outline=LINE)
text(38, my + 6, "WHERE IT HAPPENED", font(FM, 9), MUTED)
# crude continents (lon/lat -> strip coords)
def mp(lon, lat):
    return (38 + (lon + 180) / 360 * (W - 76), my + 20 + (75 - lat) / 130 * 58)
continents = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 70), (-85, 66), (-80, 62), (-76, 58), (-65, 50), (-60, 46), (-70, 42), (-74, 40), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 14), (-83, 9), (-78, 7), (-105, 20), (-110, 24), (-114, 29), (-117, 33), (-122, 37), (-124, 46), (-130, 55), (-150, 60), (-165, 60)],
    [(-78, 7), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -13), (-40, -21), (-48, -26), (-52, -33), (-58, -39), (-62, -41), (-65, -45), (-67, -50), (-68, -54), (-71, -54), (-74, -50), (-73, -44), (-73, -37), (-71, -30), (-70, -18), (-75, -15), (-79, -8), (-81, -4), (-80, 1), (-77, 4)],
    [(-10, 36), (-2, 37), (3, 42), (7, 44), (10, 44), (12, 46), (18, 40), (23, 36), (26, 38), (30, 36), (36, 36), (44, 29), (48, 28), (50, 26), (55, 24), (59, 22), (60, 25), (57, 27), (52, 26), (48, 30), (44, 12), (43, 12), (39, 21), (35, 28), (34, 31), (30, 31), (32, 31), (30, 31), (22, 33), (20, 32), (10, 34), (10, 37), (0, 36), (-6, 35), (-10, 31), (-17, 21), (-17, 15), (-13, 8), (-8, 5), (2, 6), (9, 4), (13, -12), (12, -18), (14, -22), (16, -28), (19, -34), (26, -34), (31, -29), (35, -24), (36, -18), (40, -15), (40, -10), (39, -6), (41, -2), (48, 5), (51, 12), (43, 12), (35, 24), (33, 27)],
    [(-10, 36), (-9, 43), (-2, 44), (0, 46), (-5, 48), (-1, 50), (2, 51), (5, 53), (8, 55), (8, 57), (18, 56), (21, 55), (24, 58), (28, 59), (30, 60), (28, 66), (32, 70), (45, 68), (60, 69), (75, 72), (90, 75), (105, 77), (120, 73), (140, 72), (160, 70), (178, 66), (178, 62), (162, 60), (158, 52), (150, 45), (142, 42), (140, 35), (129, 33), (122, 31), (120, 26), (108, 21), (106, 9), (103, 5), (100, 7), (98, 10), (95, 16), (92, 21), (89, 22), (80, 13), (77, 8), (72, 20), (66, 25), (61, 25), (57, 27), (52, 26), (48, 30), (44, 29), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40), (12, 44), (7, 44), (3, 42), (-2, 37)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (129, -32), (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -27), (153, -22), (146, -19), (142, -11), (142, -14), (136, -12), (135, -12), (132, -11), (126, -14), (122, -17), (117, -20), (113, -22)],
    [(167, -46), (172, -41), (174, -39), (178, -38), (176, -40), (174, -41), (173, -42), (168, -47)],
]
for poly in continents:
    d.polygon([mp(lon, lat) for lon, lat in poly], fill=(186, 196, 178), outline=(150, 160, 144))
pins = [(1, 4, 50), (2, 56, 26), (3, 31, 49), (4, -98, 39), (5, 175, -41), (6, 30, 13), (7, 29, 1),
        (8, 67, 25), (9, 34, 31), (10, 10, 51), (11, 105, 35), (12, -92, 44), (13, -66, 10),
        (14, 28, -26), (15, -17, 28)]
for n, lon, lat in pins:
    px, py = mp(lon, lat)
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED)
    s = str(n)
    text(px - tw(s, font(FM, 8)) / 2, py - 5, s, font(FM, 8), (255, 255, 255))

# ---------- briefs ----------
by = 838
text(28, by, "ALSO TODAY — BRIEFS 16–30", font(FB, 12))
bw = (W - 56 - 16) / 3
for i, (region, head, body, src) in enumerate(briefs):
    col, row = i % 3, i // 3
    x = 28 + col * (bw + 8); y = by + 20 + row * 27
    text(x, y, f"{i+16}.", font(FB, 9), RED)
    for j, ln in enumerate(wrap(f"{region} — {head}", font(FB, 8), bw - 24)[:1]):
        text(x + 22, y, ln, font(FB, 8))
    for j, ln in enumerate(wrap(body, font(FR, 7), bw - 24)[:1]):
        text(x + 22, y + 10, ln, font(FR, 7), MUTED)
    text(x + 22, y + 19, src, font(FM, 6), MUTED)

# ---------- footer + date check ----------
fy = 984
d.line([(28, fy - 6), (W - 28, fy - 6)], fill=LINE, width=1)
text(28, fy, "SOURCES: AP · REUTERS · FAO/WFP · WHO · NZ ELECTORAL COMMISSION · COUNCIL OF THE EU · KYIV POST · ERR · YNET · DAWN", font(FM, 7), MUTED)
text(28, fy + 11, "Every story happened or was first reported on Friday 27 November 2026. Badges: OFFICIAL = authority said it · REPORTED = news agency reporting · CLAIM = one side's claim.", font(FM, 7), MUTED)
text(28, fy + 22, "DATE CHECK — excluded: ECB pick Thu 26 Nov · Jazan hit Thu 26 Nov · Gaza strikes Thu killed 10 · Cairo tanker fire Wed 25 Nov (31 dead) · Karachi collapse Wed 25 Nov (rescue Fri counted) · corvette sunk 22 Nov.", font(FM, 7), MUTED)
text(28, fy + 33, "AI-generated summary of public reporting — not an official record.", font(FM, 7), MUTED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
