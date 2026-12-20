#!/usr/bin/env python3
"""Procedural picture-book art: reindeer napping, harness half on, sleigh waiting.
Drawn at 2x and downscaled to 1024x1024. No text anywhere in the picture."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (16, 32, 72))
d = ImageDraw.Draw(img, "RGBA")
rng = random.Random(1220)

def P(x, y): return (x * S, y * S)
def box(x0, y0, x1, y1): return [x0 * S, y0 * S, x1 * S, y1 * S]
INK = (38, 42, 74)

def bez(p0, p1, p2, p3, n=40):
    pts = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        pts.append((u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                    u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    return pts

def curve(pts, fill, width):
    d.line([P(*p) for p in pts], fill=fill, width=int(width * S), joint="curve")
    for p in (pts[0], pts[-1]):
        r = width * S / 2
        d.ellipse([p[0]*S-r, p[1]*S-r, p[0]*S+r, p[1]*S+r], fill=fill)

def capsule(a, b, fill, width):
    curve([a, b], fill, width)

def smooth_poly(pts, fill, outline=None, width=6):
    # Catmull-Rom closed smoothing
    out = []
    n = len(pts)
    for i in range(n):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1) % n], pts[(i+2) % n]
        for j in range(14):
            t = j / 14; t2, t3 = t*t, t*t*t
            out.append((0.5*((2*p1[0]) + (-p0[0]+p2[0])*t + (2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t2 + (-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t3),
                        0.5*((2*p1[1]) + (-p0[1]+p2[1])*t + (2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t2 + (-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t3)))
    d.polygon([P(*p) for p in out], fill=fill)
    if outline:
        d.line([P(*p) for p in out] + [P(*out[0])], fill=outline, width=int(width*S), joint="curve")
    return out

def ell(b, fill, outline=None, width=6):
    d.ellipse(box(*b), fill=fill, outline=outline, width=int(width*S) if outline else 1)

# ---- sky gradient ----
top, bot = (13, 28, 74), (58, 96, 150)
for y in range(W):
    t = y / W
    d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i]-top[i]) * t) for i in range(3)))

# stars
for _ in range(150):
    x, y = rng.uniform(0, 1024), rng.uniform(0, 560)
    r = rng.uniform(1.2, 3.2)
    a = rng.randint(90, 230)
    ell((x-r, y-r, x+r, y+r), (255, 246, 214, a))
for (x, y, r) in [(120,120,10),(430,80,8),(640,170,9),(250,250,7),(760,90,7)]:
    d.polygon([P(x, y-r), P(x+r*0.28, y-r*0.28), P(x+r, y), P(x+r*0.28, y+r*0.28),
               P(x, y+r), P(x-r*0.28, y+r*0.28), P(x-r, y), P(x-r*0.28, y-r*0.28)],
              fill=(255, 240, 190, 235))

# moon + glow (top right)
for r, a in [(150, 14), (118, 22), (96, 34)]:
    ell((862-r, 148-r, 862+r, 148+r), (255, 236, 180, a))
ell((862-76, 148-76, 862+76, 148+76), (255, 243, 205), INK, 5)
for (x, y, r) in [(830, 120, 13), (892, 172, 10), (858, 196, 7), (905, 112, 6)]:
    ell((x-r, y-r, x+r, y+r), (240, 220, 175))

# ---- distant pines ----
def pine(cx, base, h, col):
    w = h * 0.34
    capsule((cx, base), (cx, base - h*0.16), (74, 48, 36), h*0.045)
    for i, (yy, ww) in enumerate([(0.10, 1.0), (0.38, 0.78), (0.64, 0.54)]):
        yb = base - h*yy
        d.polygon([P(cx-ww*w, yb), P(cx+ww*w, yb), P(cx, yb - h*0.42)], fill=col)
        # snow dusting on tier edges
        curve([(cx-ww*w*0.8, yb-2), (cx, yb-h*0.10), (cx+ww*w*0.8, yb-2)], (220, 236, 252, 90), 4)
for cx, base, h in [(40,680,330),(130,665,250),(215,685,360),(540,660,270),(620,675,340),(985,670,380),(905,655,240)]:
    pine(cx, base, h, (24, 66, 70))
for cx, base, h in [(85,700,300),(320,690,230),(700,685,250)]:
    pine(cx, base, h, (30, 84, 82))

# string lights between left pines
wire = bez((40, 400), (150, 480), (250, 470), (330, 400))
curve(wire, (20, 30, 55), 3)
bulb_cols = [(255,90,90),(255,196,64),(110,230,160),(110,180,255),(255,140,220)]
for i in range(1, 12):
    x, y = wire[i*3]
    c = bulb_cols[i % len(bulb_cols)]
    ell((x-13, y-2, x+13, y+24), c + (60,))
    ell((x-7, y+3, x+7, y+19), c, INK, 2.5)

# ---- snow ground ----
ground = [(0, 660), (180, 628), (420, 648), (660, 622), (860, 645), (1024, 628),
          (1024, 1024), (0, 1024)]
smooth_poly(ground, (233, 243, 255))
curve(bez((0,660),(300,618),(700,650),(1024,628)), (190, 214, 242), 7)
# soft blue drifts / shadows
for b in [(-80,860,420,990),(520,880,1120,1010),(120,720,560,800)]:
    ell(b, (205, 226, 248, 120))

# ================= SLEIGH (right, waiting) =================
# shadow
ell((585, 700, 995, 762), (168, 198, 232, 170))
# reins first (behind body of deer, drawn later over snow): placeholder coords
# gifts + sack behind sleigh body
def gift(x, y, w, h, col, ribbon):
    d.rounded_rectangle(box(x, y, x+w, y+h), radius=10*S, fill=col, outline=INK, width=int(5*S))
    d.rectangle(box(x+w/2-7, y, x+w/2+7, y+h), fill=ribbon)
    d.rectangle(box(x, y+h/2-7, x+w, y+h/2+7), fill=ribbon)
    ell((x+w/2-22, y-20, x+w/2-2, y-2), ribbon, INK, 3)
    ell((x+w/2+2, y-20, x+w/2+22, y-2), ribbon, INK, 3)
# toy sack
smooth_poly([(838,560),(822,470),(862,408),(928,398),(972,452),(966,560)], (44,128,84), INK, 6)
curve(bez((852,430),(890,405),(930,408),(956,438)), (255,214,110), 9)
gift(666, 414, 118, 104, (66,120,205), (255,214,110))
gift(748, 368, 104, 96, (222,64,78), (255,240,200))
gift(806, 452, 92, 82, (140,90,200), (255,196,64))
# teddy peeking from sack
ell((884, 356, 946, 420), (196,138,88), INK, 5)
ell((880, 344, 908, 372), (196,138,88), INK, 4)
ell((922, 344, 950, 372), (196,138,88), INK, 4)
ell((906, 386, 924, 402), (240,205,165))
ell((900, 378, 908, 386), INK); ell((922, 378, 930, 386), INK)
# sleigh body
body = [(612,560),(640,512),(720,492),(900,492),(968,516),(958,612),(880,656),(700,656),(628,622)]
smooth_poly(body, (205, 42, 58), INK, 7)
smooth_poly([(640,540),(730,520),(900,520),(942,540),(930,596),(860,628),(716,628),(656,596)],
            (226, 66, 80))
curve(bez((628,600),(760,640),(900,638),(950,596)), (255,196,64), 10)   # gold trim
# front curl
curve(bez((628,580),(586,560),(578,508),(612,478)), (205,42,58), 26)
curve(bez((628,580),(586,560),(578,508),(612,478)), INK, 4)
ell((592, 456, 640, 504), (255,196,64), INK, 5)
ell((606, 470, 626, 490), (255,226,140))
# runners + struts
for (a, b) in [((680,650),(664,706)), ((800,656),(796,710)), ((916,644),(928,702))]:
    capsule(a, b, (146, 96, 40), 13)
curve(bez((592,716),(720,742),(900,740),(986,700)), (255,196,64), 13)
curve(bez((592,716),(720,742),(900,740),(986,700)), INK, 3)
curve(bez((986,700),(1006,686),(1004,662),(986,652)), (255,196,64), 11)
# lantern hanging at sleigh front, warm glow
for r, a in [(74, 42), (52, 62)]:
    ell((606-r, 612-r, 606+r, 612+r), (255, 196, 90, a))
d.rounded_rectangle(box(586, 584, 626, 644), radius=8*S, fill=(255,214,110), outline=INK, width=int(5*S))
ell((596, 598, 616, 630), (255, 244, 200))
capsule((606, 584), (606, 562), INK, 6)

# ================= REINDEER (foreground, sprawled asleep) =================
ell((90, 760, 760, 880), (168, 198, 232, 180))  # contact shadow
BROWN = (166, 104, 62); DARKB = (128, 76, 44); CREAM = (246, 222, 182)
# hind leg kicked up in the air (comic sprawl) — behind body top right
capsule((640, 600), (700, 492), BROWN, 62)
capsule((700, 492), (664, 408), BROWN, 52)
smooth_poly([(626,414),(662,374),(702,390),(698,436),(656,450)], (70,48,40), INK, 6)  # hoof up
# tail
smooth_poly([(692,566),(748,540),(764,578),(716,614)], CREAM, INK, 6)
# body blob
smooth_poly([(300,560),(430,498),(610,500),(706,570),(700,716),(560,792),(380,792),(288,712)],
            BROWN, INK, 7)
# belly
smooth_poly([(360,668),(500,622),(640,648),(646,736),(520,786),(400,772),(348,722)], CREAM)
# spots on back
for (x, y, r) in [(470,548,15),(545,532,11),(600,566,13),(420,576,10)]:
    ell((x-r, y-r*0.7, x+r, y+r*0.7), (196,140,92,200))
# front legs stretched out, crossed, hooves in snow
capsule((360, 720), (238, 806), BROWN, 56)
capsule((420, 748), (330, 842), DARKB, 52)
smooth_poly([(196,792),(248,782),(262,826),(214,848),(192,828)], (70,48,40), INK, 6)
smooth_poly([(292,830),(346,824),(356,868),(306,886),(288,860)], (70,48,40), INK, 6)
# hind leg flopped forward along ground
capsule((620, 726), (748, 772), BROWN, 60)
smooth_poly([(734,750),(792,752),(796,798),(742,810),(730,782)], (70,48,40), INK, 6)

# snow pillow under head
smooth_poly([(56,700),(170,652),(320,660),(356,724),(280,782),(110,782),(52,748)],
            (248,252,255), (170,200,232), 6)

# neck + head resting sideways on pillow
smooth_poly([(300,600),(360,540),(430,560),(420,680),(330,720)], BROWN)
# antlers (behind head top)
ANT = (122, 84, 52)
def antler(base, tip, branches):
    curve(bez(base, (base[0]+(tip[0]-base[0])*0.3, base[1]-70),
              (tip[0]-30, tip[1]+60), tip), ANT, 17)
    for (bx, by, tx, ty) in branches:
        curve(bez((bx,by),(bx+(tx-bx)*0.4, by-34),(tx-8, ty+30),(tx,ty)), ANT, 12)
antler((300, 470), (392, 268), [(330,392,404,330),(352,330,438,292),(318,436,268,368)])
antler((238, 478), (196, 282), [(226,396,150,338),(212,336,128,300),(240,440,300,376)])
# christmas lights tangled in antlers
light_pts = [(300,376),(352,330),(404,300),(250,352),(196,306),(150,330),(330,428),(228,430)]
for i, (x, y) in enumerate(light_pts):
    c = bulb_cols[i % len(bulb_cols)]
    ell((x-15, y-15, x+15, y+15), c + (70,))
    ell((x-8, y-8, x+8, y+8), c, INK, 2.5)
curve([(300,376),(352,330),(404,300)], (30,60,50), 3)
curve([(330,428),(250,352),(196,306),(150,330)], (30,60,50), 3)

# ear flopped
smooth_poly([(318,500),(392,478),(404,528),(340,560)], DARKB, INK, 6)
smooth_poly([(336,508),(378,496),(382,524),(348,542)], (240,178,168))
# head
smooth_poly([(150,540),(196,462),(300,440),(372,500),(366,622),(292,690),(196,676),(146,618)],
            BROWN, INK, 7)
# muzzle
smooth_poly([(118,586),(178,548),(252,560),(258,634),(196,676),(132,650)], CREAM, INK, 6)
# red nose
ell((96, 574, 168, 640), (226, 44, 58), INK, 6)
ell((112, 586, 136, 606), (255, 150, 150))
# closed eye (happy arc) + brow
curve(bez((238,540),(262,562),(292,562),(312,538)), INK, 9)
curve(bez((244,512),(268,500),(296,502),(310,514)), (90,56,34), 8)
# rosy cheek
ell((268, 586, 330, 634), (244, 150, 140, 170))
# open snoring mouth + tongue
ell((176, 636, 244, 692), (96, 40, 48), INK, 5)
smooth_poly([(196,672),(232,668),(238,700),(206,712),(192,694)], (244,130,150), INK, 4)
# snore bubbles rising from nose
for (x, y, r) in [(142,524,14),(126,466,22),(156,396,32)]:
    ell((x-r, y-r, x+r, y+r), (200,228,255,90), (150,196,238), 4)
    ell((x-r*0.45, y-r*0.55, x-r*0.05, y-r*0.15), (255,255,255,200))
# Santa hat slipped sideways over one antler base
smooth_poly([(238,462),(300,392),(392,378),(420,430),(330,478),(258,492)], (205,42,58), INK, 6)
capsule((246, 478), (372, 446), (250,250,252), 34)
ell((398, 404, 452, 458), (250,250,252), INK, 5)

# ---- HARNESS, HALF ON ----
RED = (205, 42, 58); GOLD = (255, 196, 64)
# (1) chest strap: buckled on, with bells
curve(bez((352,520),(392,610),(396,706),(368,782)), RED, 40)
curve(bez((352,520),(392,610),(396,706),(368,782)), INK, 3)
# gold buckle on chest strap
d.rounded_rectangle(box(356, 622, 416, 678), radius=8*S, fill=None, outline=GOLD, width=int(11*S))
capsule((386, 650), (408, 650), GOLD, 8)
for (x, y) in [(352,566),(372,724),(398,560)]:
    ell((x-17, y-17, x+17, y+17), GOLD, INK, 4)
    curve([(x-11,y+6),(x+11,y+6)], INK, 4)
    ell((x-4, y+6, x+4, y+14), INK)
# (2) belly strap: over the back but UNBUCKLED — ends dangling apart in the snow
curve(bez((548,506),(596,580),(600,650),(584,706)), RED, 38)          # over back, down front
curve(bez((584,706),(576,766),(540,800),(492,806)), RED, 34)          # loose end trailing
# open buckle half at end of trailing strap
d.rounded_rectangle(box(440, 782, 496, 830), radius=8*S, fill=None, outline=GOLD, width=int(10*S))
# the other strap end lying separately in snow, holes visible, not connected
curve(bez((566,836),(656,874),(782,872),(850,846)), RED, 34)
for (x, y) in [(664,862),(716,870),(772,866)]:
    ell((x-6, y-6, x+6, y+6), (120,24,36))
ell((836, 828, 870, 862), GOLD, INK, 4)  # strap tip ring, far from buckle
# loose harness loop caught around the raised hind ankle, strap end flapping
d.ellipse(box(648, 440, 716, 496), outline=RED, width=int(13*S))
curve(bez((706,478),(740,520),(738,566),(712,600)), RED, 22)
# slack reins from chest strap sagging to the sleigh (waiting, no tension)
curve(bez((408,648),(500,856),(660,856),(756,724)), (120,72,40), 10)
curve(bez((404,676),(540,892),(700,876),(796,738)), (96,58,34), 9)
# coiled spare rein in the snow
# (spare rein left coiled off-frame; foreground stays clean)

# knocked-over alarm clock in snow by the pillow (no numbers, just dots)
ell((384, 830, 472, 918), (250,250,252), INK, 7)
ell((384, 830, 472, 918), None, RED, 13)
for ang in range(0, 360, 30):
    x = 428 + 34*math.cos(math.radians(ang)); y = 874 + 34*math.sin(math.radians(ang))
    ell((x-4, y-4, x+4, y+4), INK)
capsule((428,874),(428,846), INK, 7)
capsule((428,874),(452,886), INK, 7)
ell((420,866,436,882), RED)
ell((392, 812, 428, 844), GOLD, INK, 5)   # clock bells
ell((428, 812, 464, 844), GOLD, INK, 5)
capsule((404, 912), (392, 936), INK, 8)
capsule((452, 912), (464, 936), INK, 8)

# falling snow foreground
for _ in range(190):
    x, y = rng.uniform(0, 1024), rng.uniform(0, 1024)
    r = rng.uniform(2.0, 5.2)
    ell((x-r, y-r, x+r, y+r), (255,255,255,rng.randint(110,220)))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
