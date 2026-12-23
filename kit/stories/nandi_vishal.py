# Scenes for the Jataka tale "Nandi Vishal and the Kind Words" (नंदी विशाल और मीठे बोल).
# Scene names: title, village, calf, feed, grown, offer, boast, mela, lineup, scold, hurt, lost, night_ask, night_sorry,
# night_smile, garland, kind, pull, pull_all, cheer, prize, after, moral, end.  Speakers: ramu, nandi, sarpanch, none.
# Reusable: bull() (calf=True for a calf), cart(), ramu(), sarpanch(), villager(), bg_village(), bg_mela(), bg_stable().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from kabootar_chuha import cloud, sky_grad, hills, flowers, bush_tree, hearts
from tenali_chor import lbl, _pos, wife

ROBES.update(ramu="#1f9ad6", sarpanch="#f7efe0", v0="#ff7a3c", v1="#8a4fe0", v2="#1fae7a", v3="#e8447a")

def ease(q): q = min(max(q, 0), 1); return q * q * (3 - 2 * q)

# ---------------- characters ----------------
def turban(c, x, hy, s, a, b):
    hy -= 12 * s
    c.save(); c.translate(x, hy - 46 * s); c.scale(1.16, .8); c.arc(0, 0, 74 * s, math.pi, TAU); c.restore(); c.close_path()
    fill_outline(c, vgrad(c, hy - 108 * s, hy - 40 * s, [(0, a), (1, b)]), lw=3 * s)
    c.set_source_rgba(1, 1, 1, .45); c.set_line_width(4 * s)
    for k in (-1, 0, 1): c.move_to(x - 74 * s, hy - (52 + k * 8) * s); c.curve_to(x - 20 * s, hy - (70 + k * 22) * s, x + 20 * s, hy - (82 + k * 20) * s, x + 62 * s, hy - (84 + k * 10) * s)
    c.stroke(); rrect(c, x - 86 * s, hy - 58 * s, 172 * s, 22 * s, 11 * s); fill_outline(c, hx(b), lw=3 * s)

def stache(c, x, hy, s, cc="#2a1a10"):
    col(c, cc)
    for sg in (-1, 1):
        c.move_to(x, hy + 21 * s); c.curve_to(x + sg * 18 * s, hy + 11 * s, x + sg * 34 * s, hy + 17 * s, x + sg * 46 * s, hy + 6 * s)
        c.curve_to(x + sg * 38 * s, hy + 31 * s, x + sg * 14 * s, hy + 30 * s, x, hy + 27 * s)
    c.fill()

def ramu(c, x, y, s, t, talk=0.0, mood="smile", face=1, wave=False):
    yb, hy = _pos(x, y, s, t, True); person(c, x, y, s, "ramu", t, talk=talk, mood=mood, face=face, wave_arm=wave)
    stache(c, x, hy, s); turban(c, x, hy, s, "#ffe05a", "#ff9a1f")
    c.set_source_rgb(*hx("#ffd23f")); c.set_line_width(16 * s); c.move_to(x - 56 * s, yb - 222 * s); c.curve_to(x - 20 * s, yb - 175 * s, x + 20 * s, yb - 175 * s, x + 56 * s, yb - 222 * s); c.stroke()
    if mood == "sad": col(c, "#7fd0ff", .9); ell(c, x + 36 * s, hy + 18 * s + (t * 40 % 30) * s, 5 * s, 8 * s); c.fill()

def sarpanch(c, x, y, s, t, talk=0.0, mood="smile", face=1, wave=False):
    yb, hy = _pos(x, y, s, t, True); person(c, x, y, s, "sarpanch", t, talk=talk, mood=mood, face=face, wave_arm=wave)
    c.set_source_rgb(*hx("#e8447a")); c.set_line_width(20 * s); c.move_to(x - 58 * s, yb - 220 * s); c.line_to(x + 80 * s, yb - 40 * s); c.stroke()
    stache(c, x, hy, s, "#f4f4fa"); turban(c, x, hy, s, "#ff7ab0", "#d6225f"); glow(c, x, hy - 72 * s, 26 * s, "#ffd23f", .7); col(c, "#ffd23f"); c.arc(x, hy - 72 * s, 11 * s, 0, TAU); c.fill()

def villager(c, i, x, y, s, t, mood="happy", wave=False, face=1):
    if i % 3 == 1: wife(c, x, y, s, t, mood=mood, face=face); return
    yb, hy = _pos(x, y, s, t, True); person(c, x, y, s, "v%d" % (i % 4), t, mood=mood, face=face, wave_arm=wave)
    turban(c, x, hy, s, *(("#7cff9b", "#1fae5c"), ("#ffd23f", "#ff8a1f"), ("#7fd8ff", "#2a7ad6"))[i % 3])
    if i % 2 == 0: stache(c, x, hy, s)

def bull(c, x, y, s, t, talk=0.0, mood="smile", face=1, calf=False, walk=0.0, garland=False, strain=0.0, seed=0):
    """Side-on body with a big front-facing head. (x, y) = ground under the belly; about 420*s wide, 430*s tall."""
    c.save(); c.translate(x + strain * 4 * math.sin(t * 40), y); c.scale(s * face, s); bob = 4 * math.sin(t * 2.4 + seed) + walk * 6 * abs(math.sin(t * 7))
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 230); g.add_color_stop_rgba(0, 0, 0, 0, .35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.save(); c.scale(1, .16); c.set_source(g); c.arc(0, 0, 230, 0, TAU); c.fill(); c.restore()
    # tail
    sw = 24 * math.sin(t * 2.6 + seed); c.set_source_rgb(*hx("#b9a78e")); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-165, -225 - bob); c.curve_to(-225, -220, -205 + sw, -130, -215 + sw, -90); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT); col(c, "#4a2e1c"); ell(c, -215 + sw, -76, 15, 30); c.fill()
    # legs (far pair darker)
    for k, (lx, far) in enumerate(((-92, 1), (108, 1), (-132, 0), (72, 0))):
        a = walk * .38 * math.sin(t * 7 + (0, math.pi, math.pi, 0)[k]) + strain * -.22
        c.save(); c.translate(lx, -135 - bob); c.rotate(a); rrect(c, -25, -20, 50, 146, 20); fill_outline(c, hx("#d8c6aa" if far else "#fff3dc"), line=(.4, .26, .16), lw=4)
        rrect(c, -27, 104, 54, 30, 9); fill_outline(c, hx("#5a3a26"), lw=3); c.restore()
    # body and hump
    c.move_to(-175, -190 - bob); c.curve_to(-185, -285 - bob, -90, -275 - bob, -20, -272 - bob); c.curve_to(10, -345 - bob, 95, -350 - bob, 112, -265 - bob)
    c.curve_to(175, -240 - bob, 175, -120 - bob, 105, -100 - bob); c.curve_to(20, -82 - bob, -90, -82 - bob, -140, -104 - bob); c.curve_to(-172, -120 - bob, -176, -150 - bob, -175, -190 - bob); c.close_path()
    fill_outline(c, vgrad(c, -345, -90, [(0, "#fffaf0"), (.55, "#fbe9cc"), (1, "#d9bf98")]), line=(.4, .26, .16), lw=5)
    if not calf:  # decorated cloth
        c.move_to(-105, -274 - bob); c.line_to(-8, -274 - bob); c.line_to(2, -160 - bob); c.line_to(-112, -160 - bob); c.close_path(); fill_outline(c, vgrad(c, -274, -160, [(0, "#ff4d7d"), (1, "#c01a5a")]), lw=3)
        c.set_source_rgb(*hx("#ffd23f")); c.set_line_width(8); c.move_to(-108, -178 - bob); c.line_to(0, -178 - bob); c.stroke()
        for k in range(4): col(c, "#3dd6ff" if k % 2 else "#ffd23f"); c.arc(-92 + k * 27, -222 - bob, 9, 0, TAU); c.fill(); col(c, "#ffd23f"); c.arc(-98 + k * 31, -154 - bob, 7, 0, TAU); c.fill()
    # neck band / garland
    hd = 1.18 if calf else 1.0; HX, HY = 165, (-290 if not calf else -265) - bob + (12 if mood == "sad" else 0) + strain * 20
    if garland:
        for i in range(15):
            a = math.pi * (.02 + .96 * i / 14); px, py = HX - 42 + 88 * math.cos(a), HY + 40 + 125 * math.sin(a)
            col(c, ("#ff8a1f", "#ffd23f", "#ff5d8f")[i % 3]); c.arc(px, py, 18, 0, TAU); c.fill(); c.set_source_rgba(1, 1, 1, .35); c.arc(px - 4, py - 5, 6, 0, TAU); c.fill()
    # head
    c.save(); c.translate(HX, HY); c.scale(hd, hd); c.rotate(.05 * math.sin(t * 1.7 + seed) + (.12 if mood == "sad" else 0) + strain * .15)
    hl = 24 if calf else 82
    for sg in (-1, 1):  # horns then ears
        c.move_to(sg * 34, -66); c.curve_to(sg * 70, -80, sg * 96, -80 - hl * .6, sg * 72, -76 - hl); c.curve_to(sg * 72, -80 - hl * .4, sg * 48, -88, sg * 12, -80); c.close_path()
        fill_outline(c, vgrad(c, -76 - hl, -66, [(0, "#ffd23f"), (.35, "#ffd23f"), (.36, "#3aa6ff"), (1, "#2a6ae0")]) if not calf else hx("#c9b08a"), lw=4)
        c.save(); c.translate(sg * 72, -34); c.rotate(sg * (.25 + .1 * math.sin(t * 3 + sg) + (.35 if mood == "sad" else 0))); ell(c, sg * 32, 0, 42, 20); c.restore(); fill_outline(c, hx("#fbe9cc"), line=(.4, .26, .16), lw=4)
        c.save(); c.translate(sg * 72, -34); c.rotate(sg * (.25 + .1 * math.sin(t * 3 + sg) + (.35 if mood == "sad" else 0))); ell(c, sg * 34, 2, 26, 10); c.restore(); col(c, "#ffb3b8"); c.fill()
    c.move_to(-78, -30); c.curve_to(-80, -100, 80, -100, 78, -30); c.curve_to(76, 20, 62, 50, 58, 70); c.curve_to(40, 100, -40, 100, -58, 70); c.curve_to(-62, 50, -76, 20, -78, -30); c.close_path()
    fill_outline(c, vgrad(c, -90, 90, [(0, "#fffaf0"), (1, "#f3dcb8")]), line=(.4, .26, .16), lw=5)
    ell(c, 0, 62, 64, 40); fill_outline(c, hx("#ffc0b4"), line=(.5, .28, .2), lw=4)
    for sg in (-1, 1): col(c, "#8a4038"); ell(c, sg * 24, 48, 7, 9); c.fill(); glow(c, sg * 56, 14, 20, "#ff6d7d", .6)
    blink = (int(t * 10 + seed * 9) % 43) in (0, 1) or strain > .5
    for sg in (-1, 1): eye(c, sg * 36, -18, 1.12, 1, blink, iris="#6a3a1a")
    c.set_source_rgb(.35, .2, .12); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):
        if mood == "sad": c.move_to(sg * 22, -58); c.line_to(sg * 52, -46); c.stroke()
        elif strain > .5: c.move_to(sg * 20, -46); c.line_to(sg * 52, -58); c.stroke()
    c.set_source_rgb(*hx("#7a1630")); c.set_line_width(5)
    if talk > .05: ell(c, 0, 76, 20, 5 + 14 * talk); c.fill()
    elif mood == "sad": c.arc_negative(0, 92, 18, -.5, -math.pi + .5); c.stroke()
    elif mood == "happy": c.arc(0, 66, 22, .15, math.pi - .15); c.close_path(); c.fill()
    else: c.arc(0, 60, 22, .45, math.pi - .45); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    ell(c, 0, -66, 11, 15); col(c, "#e01440"); c.fill()  # tilak
    if mood == "sad": col(c, "#7fd0ff", .95); ell(c, 46, 14 + (t * 30 % 26), 7, 11); c.fill()
    c.restore()
    if not garland:  # bell
        c.set_source_rgb(*hx("#e8447a")); c.set_line_width(11); c.arc(HX - 20, HY + 60, 66, .25, math.pi - .4); c.stroke()
        c.save(); c.translate(HX - 16, HY + 128); c.rotate(.25 * math.sin(t * 5)); c.arc(0, 14, 24, math.pi, TAU); c.line_to(29, 30); c.line_to(-29, 30); c.close_path(); fill_outline(c, vgrad(c, -10, 30, [(0, "#fff0a0"), (1, "#e09a12")]), lw=3); col(c, "#a86c0c"); c.arc(0, 34, 7, 0, TAU); c.fill(); c.restore()
    c.restore()

# ---------------- props ----------------
def cart(c, x, y, s, t, roll=0.0, k=0):
    """Wooden bullock cart, wheel centre x, ground y; roll = distance travelled in px."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgb(*hx("#7a4a22")); c.set_line_width(14); c.move_to(-190, -92); c.line_to(190, -92); c.stroke()
    load = k % 3
    if load == 0:    # sacks
        for dx, dy in ((-85, 0), (0, 0), (85, 0), (-42, -62), (42, -62)): rrect(c, dx - 48, -185 + dy, 96, 74, 26); fill_outline(c, vgrad(c, -185 + dy, -110 + dy, [(0, "#ffe9bf"), (1, "#d6a865")]), lw=3); col(c, "#c0213b"); c.rectangle(dx - 14, -186 + dy, 28, 9); c.fill()
    elif load == 1:  # hay
        c.move_to(-140, -112); c.curve_to(-150, -270, 150, -270, 140, -112); c.close_path(); fill_outline(c, vgrad(c, -240, -112, [(0, "#ffe26a"), (1, "#e0a52a")]), lw=3)
        rnd = random.Random(k); c.set_source_rgba(*hx("#b87a12"), .7); c.set_line_width(4)
        for _ in range(16): hx0, hy0 = rnd.uniform(-105, 105), rnd.uniform(-195, -125); c.move_to(hx0, hy0); c.line_to(hx0 + rnd.uniform(-22, 22), hy0 + 22)
        c.stroke()
    else:            # fruit and vegetables
        for i in range(17):
            row = 0 if i < 8 else (1 if i < 14 else 2); n = (8, 6, 3)[row]; j = i - (0, 8, 14)[row]; px = (j - (n - 1) / 2) * 34; py = -128 - row * 30
            c.arc(px, py, 21, 0, TAU); fill_outline(c, hx(("#ff5a3c", "#ffb21a", "#6acb4a")[(i + row) % 3]), lw=2); c.set_source_rgba(1, 1, 1, .5); c.arc(px - 6, py - 7, 5, 0, TAU); c.fill()
    rrect(c, -155, -126, 310, 42, 8); fill_outline(c, vgrad(c, -126, -84, [(0, "#d98a4a"), (1, "#9a5a2a")]), lw=4)
    for j in range(6): col(c, ("#ffd23f", "#ff5d8f", "#3dd6ff")[j % 3]); c.arc(-125 + j * 50, -105, 9, 0, TAU); c.fill()
    c.save(); c.translate(0, -62); c.rotate(roll / (62 * s))
    c.arc(0, 0, 60, 0, TAU); c.set_source_rgb(*hx("#5a3418")); c.set_line_width(16); c.stroke(); c.arc(0, 0, 60, 0, TAU); c.set_source_rgb(*hx("#e0a052")); c.set_line_width(7); c.stroke()
    c.set_line_width(9)
    for i in range(4): a = i * math.pi / 4; c.move_to(-54 * math.cos(a), -54 * math.sin(a)); c.line_to(54 * math.cos(a), 54 * math.sin(a))
    c.set_source_rgb(*hx("#b8722f")); c.stroke(); c.arc(0, 0, 17, 0, TAU); fill_outline(c, hx("#ffd23f"), lw=3); c.restore()
    c.restore()

def train(c, x, y, s, t, n, roll=0.0, bx=None):
    """n carts in a line; x = first cart (right-most), going left. bx = where the yoke rope ends (the bull)."""
    c.set_source_rgb(*hx("#8a5226")); c.set_line_width(13 * s)
    if bx is not None: c.move_to(x + 185 * s, y - 92 * s); c.line_to(bx, y - 190 * s); c.stroke()
    for i in range(n - 1, -1, -1): cart(c, x - i * 392 * s, y, s, t, roll, i)

def dust(c, x, y, t, n=10, w=300):
    rnd = random.Random(5)
    for i in range(n):
        q = (t * .9 + rnd.random()) % 1; c.set_source_rgba(1, .93, .75, .55 * (1 - q)); c.arc(x + rnd.uniform(-w, w) - q * 60, y - q * 50, 12 + 30 * q, 0, TAU); c.fill()

def hut(c, x, y, s, wall="#ffd9a0", roof="#d98a3c"):
    rrect(c, x - 130 * s, y - 170 * s, 260 * s, 170 * s, 10); fill_outline(c, vgrad(c, y - 170 * s, y, [(0, wall), (1, "#e8a868")]), lw=4)
    rrect(c, x - 34 * s, y - 112 * s, 68 * s, 112 * s, 14 * s); fill_outline(c, hx("#8a4a22"), lw=3)
    for sg in (-1, 1): rrect(c, x + sg * 82 * s - 24 * s, y - 112 * s, 48 * s, 46 * s, 8 * s); fill_outline(c, hx("#7fd3ff"), lw=3)
    col(c, "#ffffff", .85)
    for j in range(9): c.arc(x - 116 * s + j * 29 * s, y - 16 * s, 7 * s, 0, TAU); c.fill()
    c.move_to(x - 175 * s, y - 150 * s); c.curve_to(x - 100 * s, y - 250 * s, x - 50 * s, y - 300 * s, x, y - 315 * s); c.curve_to(x + 50 * s, y - 300 * s, x + 100 * s, y - 250 * s, x + 175 * s, y - 150 * s); c.close_path()
    fill_outline(c, vgrad(c, y - 315 * s, y - 150 * s, [(0, "#ffd77a"), (1, roof)]), lw=4); c.set_source_rgba(.6, .35, .1, .4); c.set_line_width(3)
    for k in range(-4, 5): c.move_to(x + k * 9 * s, y - 300 * s); c.line_to(x + k * 36 * s, y - 156 * s)
    c.stroke()

# ---------------- backgrounds ----------------
def village_static(c):
    sky_grad(c)
    for cx, cy, s in ((420, 130, 1.0), (1050, 90, .8), (1350, 230, .7)): cloud(c, cx, cy, s)
    hills(c, 540, ("#8ee0a4", "#66cc7c"))
    for x, y, s in ((60, 720, 1.2), (760, 700, .9), (1180, 700, 1.0), (1880, 720, 1.2)): bush_tree(c, x, y, s)
    hut(c, 330, 745, 1.15); hut(c, 1530, 740, 1.05, "#ffc2b0", "#c9742c"); hut(c, 960, 715, .7, "#c8f0d0")
    c.set_source(vgrad(c, 720, H, [(0, "#8fdc72"), (1, "#3f9a45")])); c.rectangle(0, 740, W, H - 740); c.fill()
    c.set_source(vgrad(c, 780, 930, [(0, "#f5d79a"), (1, "#dba860")])); c.move_to(0, 800); c.curve_to(600, 770, 1300, 820, W, 785); c.line_to(W, 915); c.curve_to(1300, 940, 600, 900, 0, 930); c.close_path(); c.fill()
    flowers(c, 940, 1070, 26, seed=4); flowers(c, 750, 775, 14, seed=6)

def bg_village(c, t):
    c.set_source_surface(cached("nv_village", village_static)); c.paint()
    light_shafts(c, t, (900, 1300), top=0, bottom=900, width=200, slant=-300, rgbh="#fff6c8", a=.12)
    for k, cc in enumerate(("#ff6fa8", "#ffd23f", "#7fd0ff")): butterfly(c, 300 + k * 600 + 120 * math.sin(t * .6 + k), 560 + 60 * math.sin(t * 1.1 + k * 2), t + k, cc)
    motes(c, t, 25, seed=31, area=(0, 100, W, 820))

def mela_static(c):
    sky_grad(c)
    for cx, cy, s in ((300, 220, .9), (900, 250, .7)): cloud(c, cx, cy, s)
    hills(c, 540, ("#8ee0a4", "#66cc7c"))
    for i, x in enumerate((160, 560, 960, 1360, 1760)):
        a, b = (("#ff5d8f", "#fff2f6"), ("#3da5ff", "#eef8ff"), ("#ffb21a", "#fff8e0"), ("#8a5cff", "#f4efff"), ("#1fae7a", "#ecfff6"))[i]
        c.rectangle(x - 150, 520, 300, 230); fill_outline(c, vgrad(c, 520, 750, [(0, "#fff3d6"), (1, "#f0c890")]), lw=3)
        for j in range(6):
            c.move_to(x, 350); c.line_to(x - 180 + j * 60, 530); c.line_to(x - 120 + j * 60, 530); c.close_path(); col(c, a if j % 2 == 0 else b); c.fill()
            c.arc(x - 150 + j * 60, 530, 30, 0, math.pi); col(c, a if j % 2 == 0 else b); c.fill()
        col(c, "#ffd23f"); c.arc(x, 346, 14, 0, TAU); c.fill()
    c.set_source(vgrad(c, 735, H, [(0, "#f7dca4"), (1, "#d9a25a")])); c.rectangle(0, 735, W, H - 735); c.fill()
    flowers(c, 950, 1070, 18, seed=9)

def bunting(c, t):
    for row, (y0, dip) in enumerate(((20, 120), (70, 150))):
        c.set_source_rgba(1, 1, 1, .9); c.set_line_width(4); c.move_to(0, y0)
        pts = [(x, y0 + dip * math.sin(math.pi * ((x % 960) / 960)) + 5 * math.sin(t * 2 + x / 200)) for x in range(0, W + 1, 60)]
        for q in pts: c.line_to(*q)
        c.stroke()
        for i, (x, y) in enumerate(pts): col(c, ("#ff5d8f", "#ffd23f", "#3dd6ff", "#7cff6b", "#b07bff")[(i + row) % 5]); c.move_to(x - 22, y); c.line_to(x + 22, y); c.line_to(x + 6 * math.sin(t * 4 + i), y + 44); c.close_path(); c.fill()

def bg_mela(c, t, crowd=True, mood="happy", wave=False):
    c.set_source_surface(cached("nv_mela", mela_static)); c.paint(); bunting(c, t)
    if crowd:
        for i in range(9): j = abs(math.sin(t * 5 + i * 1.3)) * 26 if wave else 0; villager(c, i, 90 + i * 218, 850 - j, .5, t + i, mood=mood, wave=wave, face=1 if i % 2 else -1)
    motes(c, t, 20, seed=14, area=(0, 100, W, 820))

def stable_static(c):
    c.set_source(vgrad(c, 0, H, [(0, "#4a2a7a"), (.6, "#8a4a8a"), (1, "#b86a5a")])); c.paint()
    for x in range(0, W, 120): c.set_source_rgba(.15, .05, .25, .35); c.rectangle(x, 0, 6, 780); c.fill()
    rrect(c, 1195, 130, 285, 380, 30); c.set_source(vgrad(c, 130, 510, [(0, "#141a5a"), (1, "#4a3aa0")])); c.fill_preserve(); c.set_source_rgb(*hx("#d98a4a")); c.set_line_width(26); c.stroke()
    glow(c, 1390, 250, 150, "#dfe8ff", .6); col(c, "#fff8de"); c.arc(1390, 250, 52, 0, TAU); c.fill()
    for i in range(6): col(c, "#7a4322"); c.rectangle(i * 380 - 20, 0, 44, 800); c.fill()
    col(c, "#8f5228"); c.rectangle(0, 40, W, 46); c.fill()
    c.set_source(vgrad(c, 760, H, [(0, "#f0b860"), (1, "#b87430")])); c.rectangle(0, 770, W, H - 770); c.fill()
    rnd = random.Random(3); c.set_line_width(5)
    for _ in range(260): x, y = rnd.uniform(0, W), rnd.uniform(775, H); col(c, rnd.choice(("#ffe08a", "#ffcf5a", "#d99a3a"))); c.move_to(x, y); c.line_to(x + rnd.uniform(-40, 40), y + rnd.uniform(-12, 12)); c.stroke()
    c.move_to(40, 800); c.curve_to(60, 560, 380, 560, 420, 800); c.close_path(); fill_outline(c, vgrad(c, 600, 800, [(0, "#ffe26a"), (1, "#d99a2a")]), lw=4)

def bg_stable(c, t):
    c.set_source_surface(cached("nv_stable", stable_static)); c.paint()
    for i, (x, y) in enumerate(((1250, 200), (1330, 320), (1440, 400), (1260, 430))): star4(c, x, y, 9 + 5 * math.sin(t * 2 + i), .9)
    for k, x in enumerate((360, 960, 1750)): lantern(c, x, 200, t, k)
    motes(c, t, 28, seed=8, rgbh="#ffd98a")

def grass(c, x, y, s):
    c.set_line_width(8 * s)
    for i in range(13): col(c, ("#2fa34c", "#5fd06a", "#8ae65a")[i % 3]); a = (i - 6) * 8 * s; c.move_to(x + a * .3, y); c.curve_to(x + a * .5, y - 40 * s, x + a, y - 60 * s, x + a * 1.5, y - (80 + 14 * (i % 3)) * s); c.stroke()

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    tk = R.tk; LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); n_, r_ = tk("nandi"), tk("ramu")
    if scene == "title":
        bg_village(c, t); bull(c, 480, 878, 1.35, t, mood="happy", garland=True); ramu(c, 1080, 950, 1.05, t, mood="happy", face=-1)
        sc = max(.02, min(1, lt / .5)) * (1 + .12 * math.sin(min(lt, 1) * math.pi * 3) * (1 - min(lt, 1)))
        c.save(); c.translate(1330, 250); c.scale(sc, sc); c.translate(-1330, -250); lbl(c, LB["t1"], 1330, 180, 140, maxw=1100); lbl(c, LB["t2"], 1330, 370, 88, (1, 1, 1), 1100); c.restore()
        sparkles(c, 1330, 260, t, n=12, spread=460, seed=5); confetti(c, t, T + .3, 1300, 300); return
    if scene == "village":
        bg_village(c, t); ramu(c, 700 + 260 * ease(p), 930, 1.15, t, mood="happy", wave=True); return
    if scene == "calf":
        bg_village(c, t); ramu(c, 640, 930, 1.15, t, mood="happy"); bull(c, 1200, 878, .95, t, mood="happy", calf=True, face=-1); hearts(c, 960, 500, t); return
    if scene == "feed":
        bg_village(c, t); ramu(c, 620, 930, 1.15, t, mood="happy", wave=lt < d * .5); bull(c, 1180, 878, 1.05, t, mood="happy", calf=True, face=-1, talk=.4 * abs(math.sin(t * 8)) if lt < d * .55 else 0)
        if lt < d * .55: grass(c, 860, 790, 1.4); grass(c, 900, 890, 1.2)
        else:
            rnd = random.Random(4)
            for i in range(26): q = (t * .5 + rnd.random()) % 1; bx, by, br = 1180 + rnd.uniform(-240, 200), 860 - 420 * q * rnd.uniform(.5, 1), rnd.uniform(10, 30); c.set_source_rgba(.8, .95, 1, .55 * (1 - q)); c.arc(bx, by, br, 0, TAU); c.fill_preserve(); c.set_source_rgba(1, 1, 1, 1 - q); c.set_line_width(3); c.stroke()
        hearts(c, 940, 520, t, n=4); return
    if scene == "grown":
        bg_village(c, t); s = .8 + .85 * ease(lt / (d * .6)); glow(c, 980, 560, 520, "#fff1a0", .5); bull(c, 960, 878, s, t, mood="happy", calf=False); sparkles(c, 980, 480, t, n=14, spread=480, seed=6); return
    if scene in ("offer", "boast"):
        bg_village(c, t); bull(c, 1240 if scene == "offer" else 1330, 878, 1.4, t, talk=n_, mood="happy", face=-1); ramu(c, 520, 935, 1.15, t, mood="happy")
        if scene == "boast":
            c.set_source_rgba(1, 1, 1, .95); ell(c, 500, 230, 380, 165); c.fill()
            for i, r in enumerate((26, 17)): c.arc(850 + i * 50, 350 + i * 40, r, 0, TAU); c.fill()
            c.save(); ell(c, 500, 230, 365, 152); c.clip(); train(c, 700, 300, .55, t, 4, roll=t * 60); c.restore(); lbl(c, LB["n100"], 500, 125, 70, (1, .45, .1))
        else: hearts(c, 860, 480, t)
        return
    if scene == "mela":
        bg_mela(c, t); sarpanch(c, 960, 935, 1.2, t, talk=tk("sarpanch"), mood="happy", wave=True); glow(c, 1290, 760, 160, "#ffd23f", .4); coins(c, 1290, 820, t); sparkles(c, 960, 380, t, n=8, spread=500); return
    if scene == "lineup":
        bg_mela(c, t); q = ease(lt / (d * .7)); c.save(); c.translate(-(1 - q) * 700, 0); train(c, 940, 880, 1.0, t, 4, roll=(q - 1) * 700, bx=1420); c.restore(); bull(c, 1500, 878, 1.25, t, mood="smile"); return
    if scene in ("scold", "hurt"):
        bg_mela(c, t, mood="neutral"); train(c, 620, 880, 1.0, t, 3, bx=1050); bull(c, 1090, 878, 1.25, t, mood="sad" if scene == "hurt" or lt > d * .55 else "smile")
        ramu(c, 1680, 935, 1.1, t, talk=r_, mood="angry" if scene == "scold" else "neutral", face=-1)
        if scene == "scold" and lt > d * .4:
            c.set_source_rgb(*hx("#ff4d3c")); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for a in (-.4, 0, .4): q = 12 * math.sin(t * 20); x0, y0 = 1540 - q, 560; c.move_to(x0 - 15 * math.cos(a), y0 + 15 * math.sin(a) + a * 60); c.line_to(x0 - 80 * math.cos(a), y0 + 80 * math.sin(a) + a * 60); c.stroke()
            c.set_line_cap(cairo.LINE_CAP_BUTT)
        if scene == "hurt":  # broken heart
            c.save(); c.translate(1120, 250); z = 1 + .06 * math.sin(t * 4); c.scale(z, z); glow(c, 0, 0, 150, "#ff6f9a", .5)
            for sg in (-1, 1): c.save(); c.translate(sg * 12, 0); c.rotate(sg * .12); c.move_to(0, 70); c.curve_to(sg * 110, -10, sg * 60, -90, 0, -40); c.line_to(16, -10); c.line_to(-12, 20); c.close_path(); fill_outline(c, hx("#ff3d6e"), line=(1, 1, 1), lw=5); c.restore()
            c.restore()
        return
    if scene == "lost":
        c.set_source_surface(cached("nv_village", village_static)); c.paint(); c.set_source_rgba(.95, .35, .3, .3); c.paint(); glow(c, 1650, 420, 500, "#ffb35a", .6)
        x = 700 + 420 * p; ramu(c, x + 330, 935, 1.05, t, mood="sad"); bull(c, x - 120, 878, 1.2, t, mood="sad", walk=.7); motes(c, t, 20, rgbh="#ffd9a0"); return
    if scene.startswith("night"):
        bg_stable(c, t); sm = scene == "night_smile"; mood = "happy" if sm else "sad"
        bull(c, 1230, 878, 1.45, t, talk=n_, mood=mood if not (scene == "night_sorry" and lt > d * .6) else "smile", face=-1); ramu(c, 560, 935, 1.2, t, talk=r_, mood="happy" if sm else "sad")
        if sm: hearts(c, 880, 480, t); sparkles(c, 900, 380, t, n=9, spread=380)
        return
    if scene == "garland":
        bg_mela(c, t); train(c, 560, 880, 1.0, t, 2, bx=1000); on = lt > d * .3; bull(c, 1060, 878, 1.3, t, mood="happy", garland=on); ramu(c, 1640, 935, 1.1, t, mood="happy", face=-1, wave=lt < d * .6)
        if on: sparkles(c, 1230, 640, t, n=10, spread=230, seed=9); hearts(c, 1430, 470, t, n=4)
        return
    if scene == "kind":
        bg_mela(c, t); train(c, 560, 880, 1.0, t, 2, bx=1000); bull(c, 1060, 878, 1.3, t, mood="happy", garland=True); ramu(c, 1610, 935, 1.15, t, talk=r_, mood="happy", face=-1); hearts(c, 1400, 480, t, n=8); glow(c, 1200, 600, 420, "#ffe58a", .3); return
    if scene == "pull":
        bg_mela(c, t); st = d * .5; q = max(lt - st, 0); mv = 30 * q * q + 40 * q; stn = 1 if lt < st + .4 else .4
        train(c, 420 + mv, 880, 1.0, t, 3, roll=mv, bx=860 + mv); bull(c, 930 + mv, 878, 1.35, t, mood="smile", garland=True, strain=stn if lt < st + .4 else 0, walk=1 if q > 0 else 0)
        if q > 0: dust(c, 700 + mv, 890, t, 14, 500); sparkles(c, 1000 + mv, 450, t, n=8, spread=300)
        ramu(c, 1700, 935, .95, t, mood="happy", face=-1, wave=True); return
    if scene == "pull_all":
        bg_mela(c, t, wave=True); mv = -520 + lt * 110
        train(c, 1000 + mv, 880, .62, t, 14, roll=mv, bx=1290 + mv); bull(c, 1330 + mv, 878, .95, t, mood="happy", garland=True, walk=1); dust(c, 800, 895, t, 18, 800)
        z = 1 + .08 * math.sin(t * 6); c.save(); c.translate(960, 270); c.scale(z, z); c.translate(-960, -270); lbl(c, LB["n100"], 960, 270, 130); c.restore(); sparkles(c, 960, 260, t, n=12, spread=450, seed=8); return
    if scene == "cheer":
        bg_mela(c, t, crowd=False)
        for i in range(7): villager(c, i, 130 + i * 278, 830 - abs(math.sin(t * 5 + i * 1.3)) * 40, .7, t + i, wave=True, face=1 if i % 2 else -1)
        bull(c, 900, 878, 1.0, t, mood="happy", garland=True); confetti(c, t, T + .3, 600, 600, seed=k); confetti(c, t, T + 1.1, 1350, 600, seed=k + 1); confetti(c, t, T + 2.2, 960, 600, seed=k + 2); return
    if scene == "prize":
        bg_mela(c, t); bull(c, 900, 878, 1.3, t, mood="happy", garland=True, face=-1); ramu(c, 470, 935, 1.1, t, mood="happy", face=1, wave=lt > d * .5); sarpanch(c, 1580, 935, 1.1, t, mood="happy", face=-1); coins(c, 1290, 830, t)
        hearts(c, 690, 470, t, n=8); confetti(c, t, T + d * .45, 760, 500, seed=k); return
    if scene == "after":
        bg_village(c, t); bull(c, 1000, 878, 1.25, t, mood="happy", garland=True); ramu(c, 530, 935, 1.1, t, mood="happy", wave=True)
        villager(c, 1, 1480, 935, .95, t, face=-1); villager(c, 3, 1750, 935, .95, t, face=-1); hearts(c, 960, 430, t, n=8); sparkles(c, 960, 350, t, n=8, spread=600); return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); bull(c, 290, 980, 1.05, t, mood="happy", garland=True); ramu(c, 1670, 1010, 1.15, t, mood="happy", face=-1)
        text(c, LB["moral"], 200, 120, (1, .9, .3)); text(c, LB["moral_text"], 400, 80, (1, 1, 1), maxw=1000); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
    raise ValueError(scene)
