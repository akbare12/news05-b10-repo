#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 world-news page (build time, PIL).

Family B layout: 29 numbered stories, 13 pictured (3 heroes + 10 cards),
dark ALSO rail bottom-left, pinned world map bottom-right.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os, textwrap

W = H = 1024
NAVY = (18, 30, 54); INK = (24, 26, 32); PAPER = (250, 246, 236)
CREAM = (242, 234, 216); RED = (178, 34, 42); TEAL = (16, 96, 104)
GOLD = (198, 142, 32); GREY = (96, 100, 108); LINE = (206, 198, 178)
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def pill(x, y, label, bg):
    f = F(SANSB, 10); w = d.textlength(label, font=f) + 14
    d.rounded_rectangle([x, y, x + w, y + 17], 8, fill=bg)
    text(x + w / 2, y + 8.5, label, f, (255, 255, 255), "mm")
    return w

STATUS = {"CONFIRMED": (28, 122, 62), "REPORTED": (176, 116, 18), "CLAIM": (150, 44, 92)}

def scene(box, kind, sky, ground):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=sky)
    d.rectangle([x0, y1 - h * 0.28, x1, y1], fill=ground)
    cx, cy = x0 + w / 2, y0 + h * 0.52; u = min(w, h) / 100.0
    if kind == "vote":
        u = u * 1.55
        d.rectangle([cx - 34*u, cy - 6*u, cx + 34*u, cy + 34*u], fill=(240,240,235), outline=INK, width=2)
        d.rectangle([cx - 20*u, cy - 14*u, cx + 20*u, cy - 6*u], fill=INK)
        for i, c in enumerate([(200,50,50),(50,110,200),(240,190,40),(40,160,90),(150,80,180)]):
            d.ellipse([cx - 26*u + i*13*u, cy + 8*u, cx - 14*u + i*13*u, cy + 20*u], fill=c)
        d.ellipse([cx + 38*u, cy - 34*u, cx + 52*u, cy - 20*u], fill=(240,190,40), outline=INK)
    elif kind == "barrage":
        for i in range(7):
            bx = x0 + 12 + i * (w - 24) / 6; bh = h * (0.30 + 0.09 * ((i * 37) % 4))
            d.rectangle([bx - 9*u, y1 - bh, bx + 9*u, y1], fill=(52,58,72))
            for r in range(3):
                d.rectangle([bx - 5*u, y1 - bh + 6 + r*11*u, bx + 5*u, y1 - bh + 11 + r*11*u], fill=(250,214,110))
        for i in range(5):
            px, py = x0 + w*(0.14 + 0.18*i), y0 + h*(0.16 + 0.07*(i % 2))
            d.polygon([(px,py),(px+16*u,py+5*u),(px,py+10*u)], fill=(30,30,36))
            d.line([px, py+5*u, px-20*u, py+16*u], fill=(255,140,40), width=3)
    elif kind == "court":
        d.polygon([(cx-52*u,cy-18*u),(cx,cy-46*u),(cx+52*u,cy-18*u)], fill=(238,234,222), outline=INK)
        for i in range(5):
            px = cx - 40*u + i*20*u
            d.rectangle([px-4*u, cy-14*u, px+4*u, cy+30*u], fill=(238,234,222), outline=INK)
        d.rectangle([cx-54*u, cy+30*u, cx+54*u, cy+38*u], fill=(120,110,95))
        d.rectangle([cx+58*u, cy-48*u, cx+61*u, cy+36*u], fill=INK)
        d.rectangle([cx+61*u, cy-48*u, cx+92*u, cy-30*u], fill=(178,34,42))
        d.rectangle([cx+61*u, cy-48*u, cx+74*u, cy-39*u], fill=(30,50,120))
    elif kind == "intercept":
        d.arc([x0+8, y0+6, x1-8, y1+30], 200, 340, fill=(255,255,255), width=3)
        d.polygon([(cx+30*u,cy-34*u),(cx+52*u,cy-16*u),(cx+26*u,cy-12*u)], fill=(240,240,240))
        for r in (10, 20, 30):
            d.ellipse([cx-r*u, cy-r*u, cx+r*u, cy+r*u], outline=(255,150,40), width=3)
        d.ellipse([cx-7*u, cy-7*u, cx+7*u, cy+7*u], fill=(255,210,80))
        for i in range(6):
            bx = x0 + 10 + i*(w-20)/5
            d.rectangle([bx-8*u, y1-26*u, bx+8*u, y1], fill=(210,196,170))
    elif kind == "pier":
        d.rectangle([x0, y1-h*0.34, x1, y1], fill=(36,92,128))
        d.rectangle([cx-56*u, cy+2*u, cx+56*u, cy+20*u], fill=(70,74,84))
        d.polygon([(cx-56*u,cy+2*u),(cx-40*u,cy+20*u),(cx+40*u,cy+20*u),(cx+56*u,cy+2*u)], fill=(52,56,66))
        d.rectangle([cx-8*u, cy-26*u, cx+22*u, cy+2*u], fill=(232,228,216))
        for i in range(4):
            fx = cx + 26*u + i*9*u
            d.polygon([(fx,cy-2*u),(fx+5*u,cy-26*u-i*4*u),(fx+10*u,cy-2*u)], fill=(240,120,30))
    elif kind == "jet":
        d.rectangle([x0, y1-h*0.30, x1, y1], fill=(30,86,124))
        d.polygon([(cx-58*u,cy),(cx+34*u,cy-12*u),(cx+60*u,cy-4*u),(cx+30*u,cy+6*u),(cx-30*u,cy+8*u)], fill=(196,204,212), outline=INK)
        d.polygon([(cx-6*u,cy+4*u),(cx-30*u,cy+30*u),(cx+2*u,cy+30*u),(cx+16*u,cy+6*u)], fill=(150,160,172))
        d.polygon([(cx-52*u,cy-2*u),(cx-66*u,cy-26*u),(cx-44*u,cy-24*u),(cx-34*u,cy-6*u)], fill=(150,160,172))
        d.ellipse([cx+22*u, cy-13*u, cx+44*u, cy-3*u], fill=(60,110,160))
        d.ellipse([cx+34*u, cy+26*u, cx+58*u, cy+40*u], fill=(240,240,235), outline=RED, width=3)
    elif kind == "tunnel":
        d.rectangle([x0+6, y0+8, x1-6, y1], fill=(88,84,80))
        d.pieslice([cx-52*u, cy-52*u, cx+52*u, cy+52*u], 180, 360, fill=(24,22,22))
        d.rectangle([cx-52*u, cy, cx+52*u, y1], fill=(24,22,22))
        d.rectangle([cx-30*u, cy+16*u, cx+18*u, cy+36*u], fill=(200,60,40))
        d.rectangle([cx+18*u, cy+22*u, cx+34*u, cy+36*u], fill=(170,48,34))
        for i in range(5):
            fx = cx - 26*u + i*13*u
            d.polygon([(fx,cy+16*u),(fx+6*u,cy-14*u-(i%3)*8*u),(fx+12*u,cy+16*u)], fill=(245,140,30))
    elif kind == "mine":
        for i, hh in enumerate((0.62, 0.86, 0.55)):
            bx = x0 + w*(0.08 + 0.30*i)
            d.polygon([(bx, y1), (bx + w*0.20, y1 - h*hh), (bx + w*0.40, y1)], fill=(122,96,74) if i != 1 else (146,116,88))
        d.rectangle([cx-30*u, cy+18*u, cx+30*u, cy+38*u], fill=(70,64,58))
        d.polygon([(cx-30*u,cy+18*u),(cx,cy-2*u),(cx+30*u,cy+18*u)], fill=(96,88,78))
        d.ellipse([cx-6*u, cy+24*u, cx+6*u, cy+36*u], fill=(250,214,110))
    elif kind == "coin":
        pts = [(x0+w*0.08, y0+h*0.30),(x0+w*0.34, y0+h*0.22),(x0+w*0.55, y0+h*0.48),(x0+w*0.78, y0+h*0.62),(x0+w*0.94, y0+h*0.82)]
        d.line(pts, fill=RED, width=4)
        for px, py in pts: d.ellipse([px-4,py-4,px+4,py+4], fill=RED)
        d.ellipse([cx-30*u, cy-34*u, cx+30*u, cy+26*u], fill=(247,178,32), outline=(180,124,16), width=3)
        text(cx, cy-4*u, "B", F(SANSB, int(38*u)), (120,80,8), "mm")
    elif kind == "power":
        d.line([cx, y0+8, cx-30*u, y1-4], fill=(30,32,40), width=4)
        d.line([cx, y0+8, cx+30*u, y1-4], fill=(30,32,40), width=4)
        for yy in (0.22, 0.42, 0.62):
            d.line([cx-(14+40*yy)*u, y0+h*yy, cx+(14+40*yy)*u, y0+h*yy], fill=(30,32,40), width=3)
        d.line([x0+4, y0+16, cx-34*u, y0+h*0.24], fill=(30,32,40), width=2)
        d.line([cx+34*u, y0+h*0.24, x1-4, y0+16], fill=(30,32,40), width=2)
        d.ellipse([x1-34*u, y0+8, x1-12*u, y0+8+22*u], fill=(238,238,220))
    elif kind == "forum":
        d.pieslice([cx-54*u, cy-54*u, cx+54*u, cy+54*u], 180, 360, fill=(226,216,196), outline=INK)
        d.rectangle([cx-54*u, cy, cx+54*u, cy+34*u], fill=(214,202,178))
        for i in range(6):
            px = cx - 42*u + i*17*u
            d.rectangle([px-3*u, cy+4*u, px+3*u, cy+30*u], fill=(120,106,84))
        d.line([cx, cy-54*u, cx, cy-72*u], fill=INK, width=3)
        d.ellipse([cx-5*u, cy-78*u, cx+5*u, cy-68*u], fill=GOLD)
    elif kind == "tanker":
        d.rectangle([x0, y1-h*0.32, x1, y1], fill=(28,80,116))
        d.rectangle([cx-58*u, cy+4*u, cx+58*u, cy+24*u], fill=(44,48,58))
        d.rectangle([cx+34*u, cy-24*u, cx+54*u, cy+4*u], fill=(232,228,216))
        for i in range(3):
            d.rectangle([cx-48*u+i*26*u, cy-8*u, cx-28*u+i*26*u, cy+4*u], fill=(140,148,158))
        for i in range(4):
            fx = cx - 40*u + i*18*u
            d.polygon([(fx,cy-8*u),(fx+7*u,cy-38*u-(i%2)*10*u),(fx+14*u,cy-8*u)], fill=(242,124,28))
    elif kind == "blast":
        d.rectangle([cx-52*u, cy+14*u, cx+52*u, cy+38*u], fill=(150,152,156))
        d.rectangle([cx+30*u, cy-30*u, cx+42*u, cy+14*u], fill=(170,172,176))
        for r, c in ((44,(240,140,40)),(32,(248,180,60)),(20,(252,220,120))):
            d.ellipse([cx-r*u, cy-r*u, cx+r*u, cy+r*u], fill=c)
        d.ellipse([cx-58*u, cy-58*u, cx+58*u, cy-34*u], fill=(110,112,118))

HEROES = [
 dict(n=1, kind="vote", sky=(196,224,238), ground=(96,150,84), kick="AFRICA · POLITICS",
      head="Gambia votes with marbles as Barrow seeks a third term",
      deck="1.15M voters, 7 candidates. Marble ballots decide whether Barrow stays.",
      why="WHY IT MATTERS: a rare marble-ballot test of incumbency in West Africa.",
      status="CONFIRMED"),
 dict(n=2, kind="barrage", sky=(44,52,78), ground=(34,38,52), kick="EUROPE · WAR",
      head="123 drones, 25 cruise missiles hit Kyiv and Kaniv; 4 killed",
      deck="Overnight Russian barrage. Kaniv dam-hit report is a claim; traffic closed.",
      why="WHY IT MATTERS: scale of the strike strains air defence and the grid.",
      status="CONFIRMED"),
 dict(n=3, kind="court", sky=(214,226,240), ground=(150,146,128), kick="NORTH AMERICA · JUSTICE",
      head="Fort Hood: firing squad set for 1pm CST, first since 1961",
      deck="Scheduled, not yet carried out. Hasan killed 13 in the 2009 attack.",
      why="WHY IT MATTERS: first US military execution in 65 years, if it proceeds.",
      status="CONFIRMED"),
]
CARDS = [
 dict(n=4, kind="intercept", sky=(250,224,196), ground=(214,196,168), kick="MIDDLE EAST · DEFENCE",
      head="Houthi missile downed over Riyadh, 3rd night", deck="Interception reported over the capital again.", status="REPORTED"),
 dict(n=5, kind="pier", sky=(196,222,236), ground=(36,92,128), kick="MIDDLE EAST · SHIPPING",
      head="Farasan pier hit, limited damage", deck="Strike on the pier reported; damage called limited.", status="REPORTED"),
 dict(n=6, kind="jet", sky=(188,216,238), ground=(30,86,124), kick="GULF · MILITARY",
      head="US F-16 down near Hormuz off Oman", deck="Pilot ejected, rescued by drone boat. Cause disputed: CLAIM.", status="CLAIM"),
 dict(n=7, kind="tunnel", sky=(226,220,210), ground=(88,84,80), kick="ASIA · DISASTER",
      head="Fujian tunnel truck fire kills 26", deck="Truck fire inside a tunnel; 26 dead confirmed.", status="CONFIRMED"),
 dict(n=8, kind="mine", sky=(238,222,192), ground=(146,116,88), kick="ASIA · SECURITY",
      head="Reko Diq mine attack: 5 killed, hostages held", deck="About 24-30 hostages incl. foreigners; 950+ secured.", status="REPORTED"),
 dict(n=9, kind="coin", sky=(244,238,224), ground=(228,218,196), kick="GLOBAL · MARKETS",
      head="Bitcoin slides below $50k", deck="About $41k-$45k intraday on quantum/AI encryption fears.", status="REPORTED"),
 dict(n=10, kind="power", sky=(38,44,66), ground=(26,30,44), kick="EUROPE · ENERGY",
      head="Ukraine: all-day power cuts", deck="Grid strikes force cuts lasting all day.", status="CONFIRMED"),
 dict(n=11, kind="forum", sky=(222,232,238), ground=(196,184,158), kick="MIDDLE EAST · DIPLOMACY",
      head="Doha Forum opens amid Iran-US stalemate", deck="Araghchi among speakers as talks stay stuck.", status="REPORTED"),
 dict(n=12, kind="tanker", sky=(250,216,188), ground=(28,80,116), kick="GULF · SHIPPING",
      head="Tankers hit, on fire off Fujairah", deck="Vessels struck near Hormuz, fires reported.", status="REPORTED"),
 dict(n=13, kind="blast", sky=(232,226,214), ground=(150,152,156), kick="EUROPE · INCIDENT",
      head="Sarov explosion kills 5", deck="Blast reported 4-5 Dec; radiation readings normal.", status="REPORTED"),
]
ALSO = [
 (14, "GAMBIA: 7 candidates challenge Barrow", "CONFIRMED"),
 (15, "GAMBIA: marble ballots, 1.15M voters", "CONFIRMED"),
 (16, "KANIV: dam-hit claim, traffic closed", "CLAIM"),
 (17, "HORMUZ: friendly-fire vs SAM claim", "CLAIM"),
 (18, "HORMUZ: pilot ejected off Oman", "REPORTED"),
 (19, "REKO DIQ: 950+ people secured", "REPORTED"),
 (20, "REKO DIQ: foreigners among hostages", "REPORTED"),
 (21, "BITCOIN: $41k-$45k intraday range", "REPORTED"),
 (22, "MARKETS: quantum/AI encryption fears", "REPORTED"),
 (23, "UKRAINE: grid strikes behind cuts", "CONFIRMED"),
 (24, "DOHA: Iran-US stalemate at forum", "REPORTED"),
 (25, "FUJAIRAH: tanker fires near Hormuz", "REPORTED"),
 (26, "SAROV: radiation readings normal", "REPORTED"),
 (27, "RIYADH: third straight night attacked", "REPORTED"),
 (28, "FORT HOOD: 2009 attack killed 13", "CONFIRMED"),
 (29, "FORT HOOD: first since 1961, scheduled", "CONFIRMED"),
]
KPIS = [("1.15M", "Gambia voters"), ("123", "drones on Ukraine"), ("25", "cruise missiles"),
        ("26", "dead in Fujian"), ("5 + ~30", "Reko Diq dead/hostages"),
        ("1961", "last US military execution"), ("3rd", "night over Riyadh")]

# ---- masthead ----
d.rectangle([0, 0, W, 118], fill=NAVY)
d.rectangle([0, 0, 10, H], fill=RED)
text(26, 14, "THE WORLD IN ONE PAGE", F(SANSB, 15), (250, 214, 110))
text(24, 36, "Saturday 5 December 2026", F(SERIF, 47), (255, 255, 255))
text(1010, 18, "29 STORIES · 13 PICTURED", F(SANSB, 16), (255, 255, 255), "ra")
text(1010, 44, "6 regions · status on every story", F(SANS, 14), (196, 208, 228), "ra")
text(1010, 84, "Two-source checked leads", F(SANSB, 13), (250, 214, 110), "ra")
# ticker
d.rectangle([10, 118, W, 144], fill=RED)
text(24, 123, "GAMBIA VOTES  •  KYIV + KANIV BARRAGE  •  FORT HOOD 1PM CST  •  F-16 DOWN NEAR HORMUZ  •  BITCOIN BELOW $50K",
     F(SANSB, 14.5), (255, 255, 255))
# KPI strip
d.rectangle([10, 144, W, 198], fill=CREAM)
kw = (W - 10) / 7
for i, (num, lab) in enumerate(KPIS):
    x = 10 + i * kw
    if i: d.line([x, 150, x, 192], fill=LINE, width=2)
    text(x + kw/2, 149, num, F(SANSB, 21), NAVY, "ma")
    for j, ln in enumerate(wrap(lab, F(SANS, 10.5), kw - 12)[:2]):
        text(x + kw/2, 175 + j*12, ln, F(SANS, 10.5), GREY, "ma")

def badge(x, y, n, bg=RED):
    d.ellipse([x, y, x+30, y+30], fill=bg, outline=(255,255,255), width=2)
    text(x+15, y+15, str(n), F(SANSB, 15), (255,255,255), "mm")

# ---- heroes ----
HX = [(18, 474), (482, 748), (756, 1010)]
for s, (x0, x1) in zip(HEROES, HX):
    y0, y1 = 206, 442
    d.rectangle([x0, y0, x1, y1], fill=(255,255,255), outline=LINE, width=2)
    scene((x0+3, y0+3, x1-3, y0+94), s["kind"], s["sky"], s["ground"])
    badge(x0+10, y0+10, s["n"])
    text(x0+12, y0+100, s["kick"], F(SANSB, 11), TEAL)
    yy = y0 + 116
    for ln in wrap(s["head"], F(SERIF, 20 if x1-x0 > 300 else 18), x1-x0-24)[:3]:
        text(x0+12, yy, ln, F(SERIF, 20 if x1-x0 > 300 else 18)); yy += 23
    for ln in wrap(s["deck"], F(SANS, 12.5), x1-x0-24)[:2]:
        text(x0+12, yy+2, ln, F(SANS, 12.5), (52,54,60)); yy += 16
    wy = max(yy + 4, y1 - 36)
    for ln in wrap(s["why"], F(SANSB, 11), x1-x0-24)[:2]:
        text(x0+12, wy, ln, F(SANSB, 11), NAVY); wy += 14
    pill(x1-96, y0+98, s["status"], STATUS[s["status"]])

# ---- cards 5x2 ----
for i, s in enumerate(CARDS):
    col, row = i % 5, i // 5
    x0 = 18 + col * 200; x1 = x0 + 192; y0 = 450 + row * 122; y1 = y0 + 114
    d.rectangle([x0, y0, x1, y1], fill=(255,255,255), outline=LINE, width=2)
    scene((x0+3, y0+3, x1-3, y0+38), s["kind"], s["sky"], s["ground"])
    badge(x0+6, y0+5, s["n"], NAVY)
    text(x0+8, y0+42, s["kick"], F(SANSB, 8.5), TEAL)
    yy = y0 + 54
    for ln in wrap(s["head"], F(SANSB, 12.5), x1-x0-16)[:2]:
        text(x0+8, yy, ln, F(SANSB, 12.5)); yy += 15
    for ln in wrap(s["deck"], F(SANS, 10), x1-x0-16)[:2]:
        text(x0+8, yy+1, ln, F(SANS, 10), (70,72,78)); yy += 12
    pill(x1-78, y0+8, s["status"], STATUS[s["status"]])

# ---- ALSO (dark, bottom-left) ----
AX0, AY0, AX1, AY1 = 18, 702, 512, 962
d.rectangle([AX0, AY0, AX1, AY1], fill=(32, 36, 46))
text(AX0+14, AY0+10, "ALSO TODAY — 14 TO 29", F(SANSB, 15), (250, 214, 110))
text(AX1-14, AY0+12, "status at right", F(SANS, 11), (180,188,200), "ra")
for i, (n, label, st) in enumerate(ALSO):
    col, row = i // 8, i % 8
    x = AX0 + 14 + col * 248; y = AY0 + 42 + row * 27
    d.ellipse([x, y, x+22, y+22], fill=RED)
    text(x+11, y+11, str(n), F(SANSB, 11), (255,255,255), "mm")
    for j, ln in enumerate(wrap(label, F(SANSB, 10.5), 152)[:2]):
        text(x+28, y+1+j*12, ln, F(SANSB, 10.5), (240,242,246))
    text(x+226, y+4, st[:4], F(SANSB, 8.5), STATUS[st], "ra")

# ---- world map (bottom-right) ----
MX0, MY0, MX1, MY1 = 520, 702, 1010, 962
d.rectangle([MX0, MY0, MX1, MY1], fill=(214, 232, 242), outline=LINE, width=2)
text(MX0+14, MY0+10, "WHERE IT HAPPENED — PINS MATCH STORY NUMBERS", F(SANSB, 12.5), NAVY)
def proj(lon, lat):
    return (MX0 + 18 + (lon + 170) / 340 * (MX1 - MX0 - 36),
            MY0 + 44 + (78 - lat) / 140 * (MY1 - MY0 - 62))
LAND = [
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,62),(-78,58),(-85,55),(-92,57),(-95,50),(-89,48),(-84,46),(-76,44),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,15),(-83,9),(-79,9),(-83,15),(-87,16),(-92,15),(-97,17),(-102,20),(-105,23),(-110,25),(-114,30),(-117,33),(-122,37),(-124,42),(-124,48),(-130,55),(-150,60),(-165,60)],
 [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-40,-22),(-48,-27),(-52,-33),(-58,-39),(-65,-41),(-65,-47),(-69,-52),(-71,-54),(-74,-50),(-73,-44),(-73,-37),(-71,-30),(-70,-20),(-70,-18),(-75,-15),(-79,-8),(-81,-4),(-80,1),(-77,4)],
 [(-17,15),(-16,21),(-13,28),(-9,32),(-6,35),(3,37),(10,37),(11,34),(20,32),(30,31),(33,28),(35,24),(38,21),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(38,-18),(36,-22),(33,-27),(28,-33),(20,-35),(17,-29),(15,-22),(13,-15),(13,-10),(9,-2),(9,4),(4,6),(-2,5),(-8,5),(-13,8),(-17,12)],
 [(-9,43),(-2,44),(0,46),(-5,48),(0,50),(5,53),(8,55),(8,57),(12,56),(18,56),(21,60),(25,66),(30,70),(40,67),(50,69),(70,72),(90,75),(110,74),(130,72),(150,70),(170,67),(178,65),(162,60),(156,52),(142,50),(140,40),(135,35),(129,33),(122,31),(120,25),(110,20),(108,12),(104,6),(100,7),(98,14),(94,17),(91,22),(88,22),(84,19),(80,14),(77,8),(73,16),(70,21),(66,25),(61,25),(57,27),(52,26),(50,24),(48,28),(44,29),(42,32),(36,36),(30,36),(27,37),(23,36),(19,40),(15,38),(12,44),(7,44),(3,43),(-2,37),(-6,36),(-9,37),(-9,43)],
 [(113,-22),(114,-28),(115,-34),(119,-35),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(150,-22),(146,-19),(143,-15),(142,-11),(140,-17),(136,-15),(136,-12),(132,-11),(129,-14),(126,-14),(122,-17),(118,-20)],
 [(130,31),(133,34),(137,35),(140,36),(141,40),(142,44),(140,44),(139,39),(136,35),(132,33)],
 [(-45,60),(-42,65),(-50,70),(-55,72),(-58,76),(-50,80),(-35,80),(-25,76),(-22,70),(-30,68),(-40,63)],
 [(95,5),(100,0),(105,-5),(110,-7),(115,-8),(120,-9),(125,-9),(120,-5),(112,-2),(104,2),(98,5)],
]
for poly in LAND:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=(168, 196, 158), outline=(120,150,116))
PINS = [(1,-15,13,0,0),(2,31,50,-16,-8),(3,-97,31,0,0),(4,47,25,-22,16),(5,42,17,10,10),(6,56,26,14,-12),
        (7,118,26,0,0),(8,62,29,16,12),(10,32,49,4,14),(11,51,25,2,-16),(12,56,25,-4,16),(13,43,55,14,-6)]
for n, lon, lat, dx, dy in PINS:
    px, py = proj(lon, lat); px += dx; py += dy
    d.ellipse([px-11, py-11, px+11, py+11], fill=RED, outline=(255,255,255), width=2)
    text(px, py, str(n), F(SANSB, 10), (255,255,255), "mm")
text(MX0+14, MY1-24, "9 Bitcoin is global — no pin. Pins: 1 Gambia · 2 Kyiv · 3 Texas · 6/12 Hormuz · 7 Fujian · 8 Reko Diq",
     F(SANS, 10.5), (52,64,78))

# ---- footer: date check + sources ----
d.rectangle([10, 968, W, H], fill=CREAM)
text(24, 974, "DATE CHECK:", F(SANSB, 12.5), RED)
text(122, 974, "Bolton 6 months, US jobs -6,000 and Tunisia 23 dead are 4 Dec finals — left out of today's leads.",
     F(SANS, 12), INK)
text(24, 994, "CLAIMS LABELLED:", F(SANSB, 12.5), RED)
text(160, 994, "Hormuz cause and Kaniv dam are CLAIM. Fort Hood is scheduled. Sources: two-source wire/aggregator cross-check.",
     F(SANS, 12), INK)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out))
