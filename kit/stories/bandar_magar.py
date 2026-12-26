# Scenes for the Panchatantra tale "The Monkey and the Crocodile" (बंदर और मगरमच्छ).
# Scene names: title, river, monkey, croc_come, give, friends, gift, wife_ask, wife_demand, magru_sad, invite,
# ride, confess, shock, trick, trick2, back, jump, explain, scold, sorry, forgive, moral, end.
# Speakers: cheeku (monkey), magru (crocodile), magri (his wife), none.
# Reusable: monkey() (arm poses), croc() (floating, mouth opens, bow for the wife), jamun(), basket(),
# backgrounds bg_bank() (jamun tree by a river), bg_mid() (open river), bg_den() (evening river cave).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from kabootar_chuha import cloud, hills, flowers, bush_tree, sky_grad, text_at, hearts
from haathi_khargosh import palm, lotus, ripples, ease, drop_sweat

LINE = (.25, .12, .1)
GLINE = (.05, .22, .16)

# ---------------- characters ----------------
ARMS = {"down": (.35, .35), "up": (2.6, 2.6), "wave": (.35, 2.5), "offer": (.35, 1.35), "think": (.35, 2.95), "heart": (-.75, -.75)}

def monkey(c, x, y, s, t, face=1, talk=0.0, mood="smile", arms="down", seed=0, shadow=True, sit=False, hold=False):
    """x, y = ground (or branch) point. About 300*s tall, 170*s wide plus the tail."""
    if shadow:
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 80); g.add_color_stop_rgba(0, 0, 0, .05, .35); g.add_color_stop_rgba(1, 0, 0, .05, 0)
        c.save(); c.translate(x, y); c.scale(s, .2 * s); c.set_source(g); c.arc(0, 0, 80, 0, TAU); c.fill(); c.restore()
    fur, face_c = "#b5682f", "#ffdcb0"; bob = 3 * math.sin(t * 3 + seed)
    c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    # curly tail
    sw = 10 * math.sin(t * 2.4 + seed)
    for w, src in ((25, LINE), (17, hx("#9a5524"))):
        c.set_source_rgb(*src); c.set_line_width(w); c.move_to(-30, -35); c.curve_to(-120, -20, -145 + sw, -110, -112 + sw, -150); c.curve_to(-92 + sw, -172, -66 + sw, -148, -84 + sw, -128); c.stroke()
    # legs and feet
    for sg in (-1, 1):
        fx = sg * (48 if sit else 28)
        for w, src in ((33, LINE), (25, hx(fur))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(sg * 24, -48); c.line_to(fx, -16); c.stroke()
        ell(c, fx + 5, -9, 25, 12); fill_outline(c, hx(face_c), line=LINE, lw=3.5)
    c.translate(0, bob)
    ell(c, 0, -82, 47, 54); fill_outline(c, vgrad(c, -136, -28, [(0, "#d08444"), (1, "#9a5524")]), line=LINE, lw=4); ell(c, 3, -74, 30, 38); col(c, face_c); c.fill()
    def arm(sg, a):
        a += .1 * math.sin(t * (8 if a > 1.5 else 3) + seed + sg)
        x0, y0 = sg * 38, -112; ex, ey = x0 + sg * 72 * math.sin(a), y0 + 72 * math.cos(a)
        for w, src in ((29, LINE), (21, hx(fur))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(x0, y0); c.line_to(ex, ey); c.stroke()
        c.arc(ex, ey, 15, 0, TAU); fill_outline(c, hx(face_c), line=LINE, lw=3.5)
        return ex, ey
    A = ARMS[arms]; arm(-1, A[0])
    if arms != "think": hand = arm(1, A[1])
    # red neckerchief
    c.move_to(-40, -132); c.curve_to(-15, -112, 15, -112, 40, -132); c.line_to(6, -88); c.close_path(); fill_outline(c, hx("#ff3d5e"), line=LINE, lw=3.5)
    # ears, head
    hy = -190
    for sg in (-1, 1): c.arc(sg * 66, hy - 2, 24, 0, TAU); fill_outline(c, hx(fur), line=LINE, lw=4); c.arc(sg * 66, hy - 2, 14, 0, TAU); col(c, "#ffb08a"); c.fill()
    g = cairo.RadialGradient(-20, hy - 25, 5, 0, hy, 75); g.add_color_stop_rgb(0, *hx("#dc9250")); g.add_color_stop_rgb(1, *hx(fur))
    ell(c, 0, hy, 66, 62); fill_outline(c, g, line=LINE, lw=4)
    for i, (a, l) in enumerate(((-.45, 26), (0, 36), (.45, 26))):  # hair tuft
        c.set_source_rgb(*hx("#8a4a1e")); c.set_line_width(11); c.move_to(0, hy - 56); c.line_to(l * math.sin(a), hy - 56 - l * math.cos(a)); c.stroke()
    col(c, face_c)
    for sg in (-1, 1): ell(c, sg * 23 + 4, hy - 8, 29, 33); c.fill()
    ell(c, 4, hy + 24, 45, 30); c.fill()
    for sg in (-1, 1): glow(c, sg * 38 + 4, hy + 18, 17, "#ff5d7a", .6)
    blink = (int(t * 10 + seed * 7) % 41) in (0, 1)
    for sg in (-1, 1): eye(c, sg * 22 + 4, hy - 8, .86, 1, blink, iris="#6a3a14")
    c.set_source_rgb(*LINE); c.set_line_width(5)
    for sg in (-1, 1):
        if mood == "sad": c.move_to(sg * 12 + 4, hy - 44); c.line_to(sg * 34 + 4, hy - 35)
        elif mood == "angry": c.move_to(sg * 12 + 4, hy - 34); c.line_to(sg * 36 + 4, hy - 46)
        else: c.new_sub_path(); c.arc(sg * 23 + 4, hy - 30, 15, math.pi * 1.2, math.pi * 1.8)
        c.stroke()
    ell(c, 4, hy + 13, 7, 4.5); col(c, "#7a3a1a"); c.fill()
    if mood == "shock": ell(c, 4, hy + 35, 10, 13 + 2 * math.sin(t * 9)); col(c, "#8a1a3a"); c.fill()
    elif talk > .05 or mood == "happy":
        op = max(talk, .45 if mood == "happy" else 0); c.save(); c.translate(4, hy + 24); c.scale(1, .4 + .8 * op); c.arc(0, 0, 22, 0, math.pi); c.close_path(); c.restore(); col(c, "#8a1a3a"); c.fill_preserve(); c.save(); c.clip(); col(c, "#ff7a8a"); c.arc(4, hy + 24 + 22 * (.4 + .8 * op), 12, 0, TAU); c.fill(); c.restore()
    else:
        c.set_source_rgb(*hx("#8a1a3a")); c.set_line_width(4.5)
        if mood in ("sad", "angry"): c.arc(4, hy + 44, 15, math.pi * 1.22, math.pi * 1.78)
        else: c.arc(4, hy + 18, 19, .45, math.pi - .45)
        c.stroke()
    if arms == "think":  # finger on the chin, over the face
        for w, src in ((29, LINE), (21, hx(fur))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(40, -112); c.line_to(66, -92); c.line_to(42, -138); c.stroke()
        c.arc(40, -140, 15, 0, TAU); fill_outline(c, hx(face_c), line=LINE, lw=3.5)
    if hold: jamun(c, hand[0] + 8, hand[1] - 20, 17); jamun(c, hand[0] - 16, hand[1] - 14, 15)
    c.restore()

def croc(c, x, y, s, t, face=1, talk=0.0, mood="smile", seed=0, wife=False, open_=0.0, swim=0.0, rider=None):
    """Floating crocodile. x = middle of the back, y = waterline. Spans about -430..430 by 300*s. rider() is drawn on the back, in croc units (origin = seat)."""
    cc, hi, lo = ("#45b8a0", "#9af0d8", "#1f7f78") if wife else ("#4fb84a", "#b4f07a", "#22803f")
    y += 7 * math.sin(t * 2 + seed)
    c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.save(); c.rectangle(-700, -700, 1400, 700); c.clip()
    def scute(px, py, r, a=0.0):
        c.save(); c.translate(px, py); c.rotate(a); c.move_to(-r, r * .6); c.curve_to(-r * .5, -r * .3, -r * .2, -r, 0, -r * 1.15); c.curve_to(r * .2, -r, r * .5, -r * .3, r, r * .6); c.close_path(); fill_outline(c, hx(lo), line=GLINE, lw=4); c.restore()
    # tail
    w = 26 * math.sin(t * (3 + 4 * swim) + seed)
    for i in range(4): q = i / 3; scute(-245 - 125 * q, -62 - 22 * q + w * q * .7, 21 - 5 * q, -.1)
    c.move_to(-190, -90); c.curve_to(-280, -75, -340, -80 + w * .6, -432, -125 + w); c.curve_to(-400, -40 + w * .6, -330, 10, -190, 40); c.close_path(); fill_outline(c, vgrad(c, -120, 20, [(0, hi), (.5, cc), (1, lo)]), line=GLINE, lw=5)
    # body
    for i in range(6): a = -1.05 + i * .36; scute(-60 + 215 * math.sin(a), -8 - 104 * math.cos(a), 25, a * .55)
    ell(c, -60, 0, 218, 108); fill_outline(c, vgrad(c, -110, 30, [(0, hi), (.45, cc), (1, lo)]), line=GLINE, lw=5)
    for i in range(7): rr = random.Random(i + 3); ell(c, -60 + rr.uniform(-160, 90), rr.uniform(-70, -20), 13, 8); c.set_source_rgba(*hx(lo), .45); c.fill()
    c.restore()
    if rider: c.save(); c.translate(-80, -98); rider(); c.restore()
    c.save(); c.rectangle(-700, -700, 1400, 700); c.clip()
    # neck
    c.move_to(60, 20); c.curve_to(55, -90, 90, -170, 130, -190); c.line_to(225, -110); c.curve_to(215, -60, 215, -10, 225, 20); c.close_path(); fill_outline(c, vgrad(c, -190, 20, [(0, cc), (1, lo)]), line=GLINE, lw=5)
    c.move_to(150, 20); c.curve_to(150, -50, 170, -90, 205, -108); c.curve_to(208, -60, 205, -10, 213, 20); c.close_path(); col(c, "#fff0b0"); c.fill()
    op = max(open_, talk * .75, .16 if mood == "happy" else 0); jy = -128
    # lower jaw
    c.save(); c.translate(135, jy); c.rotate(.5 * op)
    c.move_to(0, -8); c.line_to(250, -6); c.curve_to(285, -4, 285, 34, 245, 38); c.line_to(20, 46); c.curve_to(-20, 40, -20, 0, 0, -8); c.close_path(); fill_outline(c, vgrad(c, -10, 46, [(0, "#fff0b0"), (1, "#e8c878")]), line=GLINE, lw=5)
    if op > .06:
        ell(c, 130, -2, 105, 13); col(c, "#ff6f8a"); c.fill()
    c.restore()
    if op > .06:  # inside of the mouth
        c.move_to(140, jy - 14); c.line_to(385, jy - 14 - 22 * op); c.line_to(135 + 250 * math.cos(.5 * op), jy + 245 * math.sin(.5 * op) - 4); c.close_path(); col(c, "#a81a48"); c.fill()
        c.save(); c.translate(135, jy); c.rotate(.5 * op); ell(c, 120, -8, 100, 5 + 12 * op); col(c, "#ff7a94"); c.fill(); c.restore()
    # head and snout
    c.save(); c.translate(135, jy); c.rotate(-.09 * op)
    for i in range(5):  # small rounded teeth
        tx = 95 + i * 37; c.move_to(tx - 10, -6); c.curve_to(tx - 7, 13, tx + 7, 13, tx + 10, -6); c.close_path(); fill_outline(c, hx("#ffffff"), line=GLINE, lw=2.5)
    c.move_to(-28, 18); c.curve_to(-60, -60, -30, -130, 40, -128); c.curve_to(100, -126, 110, -70, 160, -62); c.curve_to(200, -58, 225, -80, 262, -72); c.curve_to(300, -62, 302, -8, 262, -2); c.line_to(60, -2); c.curve_to(30, 2, 0, 24, -28, 18); c.close_path()
    fill_outline(c, vgrad(c, -130, 16, [(0, hi), (.5, cc), (1, cc)]), line=GLINE, lw=5)
    for nx in (246, 272): ell(c, nx, -56, 6, 5); col(c, lo); c.fill()
    if mood == "happy" or mood == "smile": c.set_source_rgb(*GLINE); c.set_line_width(5); c.arc(26, -24, 26, .5, 1.9); c.stroke()
    glow(c, 78, -30, 32, "#ff6f8a", .7)
    for ex, ey in ((20, -122), (84, -118)): c.arc(ex, ey, 39, 0, TAU); fill_outline(c, vgrad(c, ey - 39, ey + 39, [(0, hi), (1, cc)]), line=GLINE, lw=5)
    blink = (int(t * 10 + seed * 9) % 43) in (0, 1)
    for ex, ey in ((22, -120), (86, -116)):
        eye(c, ex, ey, 1.25, 1, blink, iris="#7a5a10" if not wife else "#7a2a8a")
        if wife:
            c.set_source_rgb(*GLINE); c.set_line_width(4.5)
            for i in range(3): a = -2.5 + i * .3; c.move_to(ex + 27 * math.cos(a), ey + 28 * math.sin(a)); c.line_to(ex + 43 * math.cos(a), ey + 45 * math.sin(a)); c.stroke()
    c.set_source_rgb(*GLINE); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ex, ey, sg in ((22, -120, -1), (86, -116, 1)):
        if mood == "sad": c.move_to(ex - sg * 18, ey - 52); c.line_to(ex + sg * 20, ey - 36); c.stroke()
        elif mood == "angry": c.move_to(ex - sg * 20, ey - 32); c.line_to(ex + sg * 20, ey - 50); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    if mood == "sad":
        for k in range(2): q = (t * .7 + k * .5 + seed) % 1; drop_sweat(c, 118, -100 + 95 * q, 1 - q * .6)
    if wife:  # bow
        c.save(); c.translate(-22, -152); c.rotate(-.35)
        for sg in (-1, 1): c.move_to(0, 0); c.curve_to(sg * 20, -40, sg * 58, -36, sg * 54, 0); c.curve_to(sg * 58, 34, sg * 20, 34, 0, 0); c.close_path(); fill_outline(c, hx("#ff4d9a"), line=(.5, .05, .25), lw=4)
        c.arc(0, 0, 13, 0, TAU); fill_outline(c, hx("#ffd23f"), line=(.5, .05, .25), lw=4); c.restore()
    c.restore()
    c.restore()
    # foam at the waterline
    for i in range(3): q = (t * (.35 + .4 * swim) + i / 3) % 1; c.set_source_rgba(1, 1, 1, .6 * (1 - q)); c.set_line_width(5); ell(c, 0, 4, 250 + 150 * q, 10 + 26 * q); c.stroke()
    c.set_source_rgba(1, 1, 1, .75); c.set_line_width(7); c.move_to(-270, 2)
    for px in range(-270, 241, 15): c.line_to(px, 2 + 4 * math.sin(px / 22 + t * 4))
    c.stroke(); c.restore()

def jamun(c, x, y, r):
    g = cairo.RadialGradient(x - r * .3, y - r * .4, r * .1, x, y, r * 1.3); g.add_color_stop_rgb(0, *hx("#b88aff")); g.add_color_stop_rgb(.5, *hx("#6a2ab8")); g.add_color_stop_rgb(1, *hx("#34106a"))
    ell(c, x, y, r * .82, r * 1.12); fill_outline(c, g, line=(.15, .02, .3), lw=max(1.5, r * .12)); ell(c, x - r * .3, y - r * .45, r * .16, r * .28); col(c, "#ffffff", .85); c.fill()

def bunch(c, x, y, r, t=0, k=0):
    c.save(); c.translate(x, y); c.rotate(.06 * math.sin(t * 1.6 + k)); c.set_source_rgb(*hx("#3f7a2a")); c.set_line_width(r * .3); c.move_to(0, -r * 2.6); c.line_to(0, 0); c.stroke()
    for dx, dy in ((-1, 0), (1, .1), (0, -.6), (-.5, 1.3), (.6, 1.4), (0, 2.6)): jamun(c, dx * r, dy * r, r)
    c.restore()

def basket(c, x, y, s):
    for i in range(9): jamun(c, x + (i % 5 - 2) * 27 * s + (13 * s if i > 4 else 0), y - 62 * s - (24 * s if i > 4 else 0), 18 * s)
    c.move_to(x - 88 * s, y - 60 * s); c.line_to(x + 88 * s, y - 60 * s); c.curve_to(x + 78 * s, y - 5 * s, x + 50 * s, y, x, y); c.curve_to(x - 50 * s, y, x - 78 * s, y - 5 * s, x - 88 * s, y - 60 * s); c.close_path(); fill_outline(c, vgrad(c, y - 60 * s, y, [(0, "#ffc46a"), (1, "#b8702a")]), line=LINE, lw=4)
    c.set_source_rgba(.45, .2, .05, .6); c.set_line_width(4 * s)
    for i in range(5): c.move_to(x - 60 * s + i * 30 * s, y - 56 * s); c.line_to(x - 44 * s + i * 22 * s, y - 6 * s); c.stroke()

def heart(c, x, y, r, a=1.0):
    glow(c, x, y, r * 2, "#ff8ab0", .5 * a); c.move_to(x, y + r * .9); c.curve_to(x - r * 1.6, y - r * .2, x - r * .6, y - r * 1.3, x, y - r * .4); c.curve_to(x + r * .6, y - r * 1.3, x + r * 1.6, y - r * .2, x, y + r * .9); c.close_path()
    fill_outline(c, vgrad(c, y - r, y + r, [(0, "#ff7aa0"), (1, "#f0245a")]), line=(.6, .05, .2), lw=r * .08); ell(c, x - r * .5, y - r * .4, r * .14, r * .2); col(c, "#ffffff", .85); c.fill()

def bubble(c, x, y, tail=-1):
    """White thought bubble, about 360 x 250, puffs trailing down to one side."""
    for i, r in enumerate((11, 18, 26)): col(c, "#ffffff", .95); c.arc(x + tail * (200 - i * 38), y + 190 - i * 38, r, 0, TAU); c.fill()
    for dx, dy, r in ((0, 0, 105), (90, 12, 80), (-90, 12, 80), (48, -60, 76), (-48, -60, 76)): c.new_sub_path(); c.arc(x + dx, y - 20 + dy, r, 0, TAU)
    col(c, "#ffffff"); c.fill()

# ---------------- backgrounds ----------------
def water(c, y, top="#6fe0ff", mid="#2f9af0", bot="#1450b0"): c.set_source(vgrad(c, y, H, [(0, top), (.35, mid), (1, bot)])); c.rectangle(0, y, W, H); c.fill()

def far_bank(c, y=600):
    hills(c, y - 130, ("#a6ecb8", "#76d890"))
    for i in range(13): bush_tree(c, 20 + i * 160, y + (i % 2) * 8, .62 + .16 * (i % 3))

def bank_static(c):
    sky_grad(c, 620)
    for cx, cy, s in ((1120, 130, 1.0), (1480, 260, .7)): cloud(c, cx, cy, s)
    far_bank(c); water(c, 600)
    for x, y, s, cc in ((1770, 700, .8, "#ff7ab8"), (1560, 655, .55, "#ffffff"), (1080, 660, .5, "#ff7ab8")): lotus(c, x, y, s, cc)
    # near bank
    c.move_to(0, 620); c.curve_to(260, 610, 560, 640, 690, 740); c.curve_to(780, 820, 760, 930, 860, H); c.line_to(0, H); c.close_path(); c.set_source(vgrad(c, 620, H, [(0, "#a6ea78"), (1, "#3f9a45")])); c.fill_preserve(); col(c, "#ffe6a0"); c.set_line_width(12); c.stroke()
    c.save(); c.rectangle(0, 700, 640, H); c.clip(); flowers(c, 760, 1060, 75, seed=8); c.restore()
    # jamun tree: trunk, long branch, leaves
    g = cairo.LinearGradient(170, 0, 370, 0); g.add_color_stop_rgb(0, *hx("#a86a3a")); g.add_color_stop_rgb(.4, *hx("#c88a52")); g.add_color_stop_rgb(1, *hx("#6b3f20"))
    c.move_to(120, 860); c.curve_to(200, 780, 205, 600, 195, 300); c.line_to(350, 300); c.curve_to(345, 420, 420, 440, 560, 452); c.curve_to(720, 462, 860, 452, 960, 425); c.curve_to(965, 440, 960, 450, 950, 458); c.curve_to(850, 500, 700, 512, 560, 505); c.curve_to(420, 500, 360, 530, 352, 600); c.curve_to(350, 720, 370, 800, 440, 865); c.curve_to(330, 845, 230, 845, 120, 860); c.close_path(); fill_outline(c, g, line=LINE, lw=5)
    c.set_source_rgba(.3, .14, .05, .4); c.set_line_width(5)
    for a in ((230, 520, 240, 640), (290, 560, 285, 700), (250, 700, 240, 800), (310, 740, 325, 830)): c.move_to(a[0], a[1]); c.curve_to(a[0] + 12, a[1] + 40, a[2] - 12, a[3] - 40, a[2], a[3]); c.stroke()
    ell(c, 272, 640, 26, 36); fill_outline(c, hx("#5a3018"), line=LINE, lw=4)
    rnd = random.Random(4)
    for cc, n, y1, rr in (("#1f8a4a", 26, 330, 105), ("#34b05e", 26, 270, 88), ("#62d67e", 22, 190, 62)):
        for i in range(n): x = -30 + (i + rnd.random()) * 1010 / n; col(c, cc); c.arc(x, rnd.uniform(-20, y1) * (1 - .45 * max(0, (x - 500) / 500)), rr, 0, TAU); c.fill()
    for i in range(90): x, y = rnd.uniform(0, 950), rnd.uniform(0, 250); c.save(); c.translate(x, y); c.rotate(rnd.uniform(0, 3)); ell(c, 0, 0, 20, 8); c.restore(); col(c, "#b0f59a", .45); c.fill()

def bg_bank(c, t):
    c.set_source_surface(cached("bm_bank", bank_static)); c.paint(); c.save(); c.rectangle(700, 600, W, H); c.clip(); shimmer(c, t, 640); c.restore()
    for i, (x, y) in enumerate(((60, 330), (170, 380), (430, 345), (540, 330), (900, 240), (980, 160))): bunch(c, x, y, 16, t, i)
    light_shafts(c, t, (1150, 1500), bottom=900, width=180, slant=-280, rgbh="#fff6c8", a=.12); motes(c, t, 24, seed=31, area=(0, 100, W, 860))
    for k, cc in enumerate(("#ff6fa8", "#ffd23f")): butterfly(c, 500 + k * 900 + 90 * math.sin(t * .6 + k), 640 - k * 110 + 40 * math.sin(t * 1.1 + k * 2), t + k, cc)

def shimmer(c, t, y0, n=8, v=26, a=.32):
    c.set_line_width(5)
    for r in range(n):
        y = y0 + r * 54; c.set_source_rgba(1, 1, 1, a)
        for x in range(-260, W, 250): xx = x + (t * v * (1 + r * .15) + r * 95) % 250; c.move_to(xx, y); c.curve_to(xx + 28, y - 8, xx + 62, y + 8, xx + 92, y); c.stroke()
    rnd = random.Random(3)
    for i in range(10): q = .5 + .5 * math.sin(t * 3 + i * 1.7); star4(c, rnd.uniform(60, W - 60), rnd.uniform(y0, 880), 13 * q + 2, q)

def mid_static(c):
    sky_grad(c, 560)
    for cx, cy, s in ((300, 150, 1.1), (840, 90, .8), (1300, 210, .9)): cloud(c, cx, cy, s)
    far_bank(c, 540); c.set_source_rgb(*hx("#ffe6a0")); c.rectangle(0, 536, W, 14); c.fill(); water(c, 546)
    for x, y, s, cc in ((160, 640, .7, "#ffffff"), (1780, 650, .8, "#ff7ab8"), (980, 590, .45, "#ff7ab8")): lotus(c, x, y, s, cc)

def bg_mid(c, t, scroll=0.0):
    """Open river; scroll (pixels) slides the far bank to show travel."""
    s = cached("bm_mid", mid_static); o = scroll % (2 * W)
    c.save()
    if scroll: c.rectangle(0, 0, W, 552); c.clip()
    c.set_source_surface(s); c.paint(); c.restore()
    if scroll: water(c, 546)
    c.save(); c.rectangle(0, 556, W, H); c.clip(); shimmer(c, t, 590, 9, 26 + (200 if scroll else 0)); c.restore()
    light_shafts(c, t, (900, 1300), bottom=900, width=190, slant=-300, rgbh="#fff6c8", a=.12); motes(c, t, 22, seed=32, area=(0, 100, W, 860))

def den_static(c):
    c.set_source(vgrad(c, 0, 600, [(0, "#5a3ac8"), (.5, "#ff6fa0"), (1, "#ffd27a")])); c.paint(); glow(c, 1130, 500, 480, "#fff0a0", .8); col(c, "#fff3b8"); c.arc(1130, 500, 95, 0, TAU); c.fill()
    for cx, cy, s in ((900, 170, .9), (1500, 110, 1.0)):
        col(c, "#ffc8dc", .8); [c.arc(cx + dx * s, cy + dy * s, r * s, 0, TAU) or c.fill() for dx, dy, r in ((0, 0, 60), (60, 10, 50), (-60, 12, 46), (30, -30, 48), (-25, -28, 42))]
    hills(c, 480, ("#b05aa8", "#7a48a0"))
    for i in range(12): bush_tree(c, 60 + i * 165, 590 + (i % 2) * 8, .6 + .15 * (i % 3), ("#5a3a90", "#7048a8", "#9a62c0"))
    water(c, 580, "#ffc07a", "#c85aa8", "#3a2a98")
    # cosy cave home on the left
    c.move_to(-20, 700); c.curve_to(-20, 360, 120, 230, 330, 240); c.curve_to(560, 250, 640, 460, 660, 700); c.close_path(); fill_outline(c, vgrad(c, 230, 700, [(0, "#d89ac8"), (1, "#6a4a98")]), line=(.2, .1, .3), lw=6)
    c.new_path(); c.arc(330, 520, 170, math.pi, TAU); c.line_to(500, 700); c.line_to(160, 700); c.close_path(); fill_outline(c, vgrad(c, 350, 700, [(0, "#3a1a5a"), (1, "#7a3a88")]), line=(.2, .1, .3), lw=6)
    glow(c, 330, 560, 190, "#ffcf5a", .5)
    for i in range(9): col(c, "#6fd88f" if i % 2 else "#3fb56c"); c.arc(60 + i * 64, 262 + 85 * ((i - 4) / 4) ** 2 + (60 if i > 7 else 0), 38, 0, TAU); c.fill()
    for i in range(7): col(c, ("#ff5d8f", "#ffd23f", "#ffffff")[i % 3]); a = math.pi * (1.05 + i * .15); c.arc(330 + 186 * math.cos(a), 520 + 186 * math.sin(a), 13, 0, TAU); c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(16):
        rnd = random.Random(i); x = rnd.uniform(1620, W) if i % 2 else rnd.uniform(0, 130); h = rnd.uniform(120, 250); c.set_source_rgb(*hx("#2f8a6a")); c.set_line_width(9); c.move_to(x, 760); c.curve_to(x + 8, 760 - h * .5, x - 14, 760 - h * .8, x + rnd.uniform(-24, 24), 760 - h); c.stroke()
        if i % 3 == 0: c.set_source_rgb(*hx("#a8602a")); c.set_line_width(22); c.move_to(x, 760 - h); c.line_to(x, 720 - h); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

def bg_den(c, t):
    c.set_source_surface(cached("bm_den", den_static)); c.paint(); c.save(); c.rectangle(0, 706, W, H); c.rectangle(664, 590, W, 200); c.clip(); shimmer(c, t, 625); c.restore()
    lantern(c, 330, 420, t); motes(c, t, 30, seed=23, rgbh="#ffe69a", area=(0, 300, W, 900), up=12)

def title_card(c, t, lt, LB, cx=960):
    sc = max(.02, min(1, lt / .5)) * (1 + .12 * math.sin(min(lt, 1) * math.pi * 3) * (1 - min(lt, 1)))
    c.save(); c.translate(cx, 260); c.scale(sc, sc); c.translate(-960, -260)
    im, h = textimg(LB["t1"], 128, (1, .9, .3), 1300); c.set_source_surface(im, 0, 190 - h / 2); c.paint()
    im, h = textimg(LB["t2"], 80, (1, 1, 1), 1200); c.set_source_surface(im, 0, 350 - h / 2); c.paint(); c.restore()

def splash(c, x, y, t0, n=26, seed=3):
    if not 0 <= t0 < 1.4: return
    rnd = random.Random(seed)
    for i in range(n): a = rnd.uniform(-2.6, -.5); v = rnd.uniform(250, 620); px, py = x + math.cos(a) * v * t0, y + math.sin(a) * v * t0 + 520 * t0 * t0; col(c, "#d8f6ff", max(0, 1 - t0 * .6)); c.arc(px, py, rnd.uniform(6, 14), 0, TAU); c.fill()

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); ch, mg, wf = R.tk("cheeku"), R.tk("magru"), R.tk("magri")
    mk = lambda x, y, s, **kw: monkey(c, x, y, s, t, talk=ch, **kw)
    BR = 458  # top of the branch
    if scene == "title":
        bg_mid(c, t); croc(c, 930, 860, 1.25, t, mood="happy", rider=lambda: monkey(c, 0, 8, .98, t, mood="happy", arms="up", shadow=False, sit=True)); sparkles(c, 960, 280, t, n=12, spread=460, seed=5); title_card(c, t, lt, LB); confetti(c, t, .3, 960, 330); return
    if scene == "river":
        bg_bank(c, t)
        for i in range(3): q = (t * .1 + i * .33) % 1; cloud(c, -200 + 2300 * q, 90 + i * 40, .5, .5)
        for i in range(9): q = (t * .35 + i / 9) % 1; jamun(c, 520 + 45 * i, 260 + 560 * q * q, 13) if i % 4 == 0 else None
        sparkles(c, 650, 280, t, n=10, spread=330, seed=2); return
    if scene == "monkey":
        bg_bank(c, t); mk(690, BR, 1.35, mood="happy", arms="offer" if int(lt * 1.6) % 2 else "up", sit=True, shadow=False, hold=True)
        for i in range(5): q = (t * .5 + i / 5) % 1; jamun(c, 800 + i * 38, 480 + 430 * q * q, 15)
        sparkles(c, 700, 260, t, n=8, spread=260, seed=4); return
    if scene == "croc_come":
        bg_bank(c, t); mk(700, BR, 1.15, mood="smile", arms="think", sit=True, shadow=False); q = ease(lt / (d * .7)); croc(c, 2250 - 900 * q, 860, 1.05, t, face=-1, mood="smile" if p < .65 else "sad", swim=1 - q); return
    if scene == "give":
        bg_bank(c, t); mk(720, BR, 1.25, mood="happy", arms="offer", sit=True, shadow=False, hold=True); op = .55 + .3 * math.sin(t * 5); croc(c, 1370, 860, 1.05, t, face=-1, mood="happy", open_=op)
        for i in range(6): q = (t * .55 + i / 6) % 1; jamun(c, 850 + 210 * q, 420 - 260 * q * (1 - q) + 300 * q * q, 19)
        return
    if scene == "friends":
        bg_bank(c, t); mk(720, BR, 1.25, mood="happy", arms="wave", sit=True, shadow=False); croc(c, 1370, 860, 1.05, t, face=-1, mood="happy", open_=.25 + .15 * math.sin(t * 6)); hearts(c, 1000, 420, t, 9); sparkles(c, 1000, 520, t, n=8, spread=300, seed=6); return
    if scene == "gift":
        bg_den(c, t); croc(c, 520, 860, 1.0, t, wife=True, mood="smile"); q = ease(lt / (d * .6)); croc(c, 1950 - 480 * q, 880, 1.0, t, face=-1, mood="happy", seed=2, swim=1 - q, rider=lambda: basket(c, 0, 14, 1.1)); hearts(c, 1010, 460, t, 6) if q >= 1 else None; return
    if scene in ("wife_ask", "wife_demand"):
        bg_den(c, t); dm = scene == "wife_demand"; croc(c, 560, 870, 1.15, t, wife=True, talk=wf, mood="angry" if dm else "happy"); croc(c, 1490, 880, 1.0, t, face=-1, mood="sad" if dm else "smile", seed=2, rider=None if dm else lambda: basket(c, 0, 14, 1.0))
        bubble(c, 1050, 230, -1)
        if dm: heart(c, 1050, 205, 74 + 7 * math.sin(t * 6)); 
        else:
            for i in range(3): jamun(c, 985 + i * 62, 215 + 22 * (i % 2), 32)
        return
    if scene == "magru_sad":
        bg_den(c, t); croc(c, 960, 860, 1.35, t, mood="sad", seed=2); q = .5 + .2 * math.sin(t * 2)
        bubble(c, 520, 290, 1); c.save(); c.translate(520, 330); monkey(c, 0, 0, .62, t, mood="happy", arms="wave", shadow=False); c.restore(); return
    if scene == "invite":
        bg_bank(c, t); mk(720, BR, 1.25, mood="happy", arms="wave", sit=True, shadow=False); croc(c, 1370, 860, 1.05, t, face=-1, mood="smile", talk=mg); return
    if scene in ("ride", "back"):
        f = 1 if scene == "ride" else -1; bg_mid(c, t, 1 + lt * 100); x = 960 + f * (-160 + 320 * p)
        croc(c, x, 860, 1.2, t, face=f, mood="happy" if f > 0 else "smile", swim=1, rider=lambda: monkey(c, 0, 8, 1.0, t, mood="happy" if f > 0 else "smile", arms="up" if f > 0 else "wave", shadow=False, sit=True))
        for i in range(12): q = (t * 1.2 + i / 12) % 1; c.set_source_rgba(1, 1, 1, .8 * (1 - q)); c.arc(x - f * (330 + 300 * q), 862 - 50 * math.sin(q * 3.1) + (i % 3) * 14, 13 * (1 - q) + 4, 0, TAU); c.fill()
        return
    if scene in ("confess", "shock", "trick", "trick2"):
        bg_mid(c, t); sad = scene in ("confess", "shock"); sh = scene == "shock"
        kw = {"confess": dict(mood="shock" if p > .6 else "smile", arms="down"), "shock": dict(mood="shock" if p < .45 else "smile", arms="heart" if p < .45 else "think"), "trick": dict(arms="offer"), "trick2": dict(mood="happy", arms="up")}[scene]
        croc(c, 900, 865, 1.3, t, mood="sad" if sad else "smile", talk=mg, seed=2, rider=lambda: monkey(c, 0, 8, 1.05, t, talk=ch, shadow=False, sit=True, **kw))
        if sh and p > .5: bubble(c, 1270, 230, -1); lamp(c, 1270, 240, 2.2, t); sparkles(c, 1270, 200, t, n=6, spread=150, seed=4)
        if sh and p < .45: text_at(c, "!", 800, 330, 140)
        if scene == "trick":  # the tree with a heart on it
            bubble(c, 1330, 250, -1); bush_tree(c, 1330, 340, .85); heart(c, 1330, 200, 30 + 4 * math.sin(t * 6))
        if scene == "trick2": sparkles(c, 800, 430, t, n=9, spread=260, seed=8)
        return
    if scene == "jump":
        bg_bank(c, t); q = min(max((lt - .5) / 1.1, 0), 1); croc(c, 1330, 860, 1.05, t, face=-1, mood="smile")
        x, y = 1415 + (700 - 1415) * q, 765 + (BR - 765) * q - 560 * q * (1 - q)
        if q < 1:
            for i in range(1, 5): qq = max(0, q - i * .06); star4(c, 1415 - 715 * qq, 650 + (BR - 765) * qq - 560 * qq * (1 - qq), 26 - i * 4, .8)
        monkey(c, x, y, 1.2, t, face=-1 if q < 1 else 1, mood="happy", arms="up", shadow=False, sit=q in (0, 1)); splash(c, 1400, 840, lt - .5)
        if q >= 1: confetti(c, t, T + 1.6, 700, 380, seed=k); sparkles(c, 700, 300, t, n=9, spread=230, seed=3)
        return
    if scene in ("explain", "scold", "sorry", "forgive"):
        bg_bank(c, t); m = {"explain": "smile", "scold": "sad", "sorry": "smile", "forgive": "happy"}[scene]
        mk(720, BR, 1.25, mood=m, arms={"explain": "heart", "scold": "offer", "sorry": "down", "forgive": "wave"}[scene], sit=True, shadow=False)
        croc(c, 1370, 860, 1.05, t, face=-1, mood="smile" if scene == "forgive" else "sad", talk=mg)
        if scene == "explain": heart(c, 1010, 300, 58 + 9 * abs(math.sin(t * 5))); sparkles(c, 1010, 300, t, n=6, spread=150, seed=7)
        if scene == "forgive": hearts(c, 1030, 430, t, 8); sparkles(c, 1000, 480, t, n=8, spread=320, seed=6)
        return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); monkey(c, 320, 900, 1.6, t, mood="happy", arms="wave"); croc(c, 1530, 890, .72, t, face=-1, mood="happy")
        text(c, LB["moral"], 230, 120, (1, .9, .3)); text(c, LB["moral_text"], 420, 76, (1, 1, 1), maxw=900); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
    raise ValueError(scene)
