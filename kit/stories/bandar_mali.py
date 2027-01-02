# Scenes for the Jataka tale "The Monkeys and the Gardener" (बंदर बने माली, Aramadusaka Jataka).
# Scene names: title, garden, mango, plants, mela, worry, ask, yes, leave, water, stop, which, idea, hidden, plan, pull,
# measure, wilt, back, sorry, teach, replant, bloom, moral, end.
# Speakers: kaka (gardener), golu (monkey leader, marigold crown), mini (little monkey, pink bow), none.
# Reusable: mali() (old gardener, white moustache), golu(), mini(), sapling() (healthy/wilted, roots, bloom, face), can() (watering can
# that pours), mango(), bg_bagh2() (flower garden with soil bed), bg_cut() (cut-open soil that shows roots), planted row bed_row().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from kabootar_chuha import cloud, hills, flowers, bush_tree, sky_grad, text_at, hearts
from bandar_magar import monkey, bubble, title_card
from nandi_vishal import turban, stache, hut, bg_mela, ease
from tenali_chor import _pos, lbl
from neela_siyar import flower_crown
from gubbu_ice_cat import smile
from gubbu_rainbow_sea import rainbow

ROBES.update(mali="#2f7bf0")
LN = (.25, .12, .1)

# ---------------- characters ----------------
def mali(c, x, y, s, t, talk=0.0, mood="smile", face=1, wave=False):
    """x, y = ground point. About 430*s tall."""
    y += 75; yb, hy = _pos(x, y, s, t, True); person(c, x, y, s, "mali", t, talk=talk, mood=mood, face=face, wave_arm=wave)
    c.move_to(x - 52 * s, yb - 150 * s); c.line_to(x + 52 * s, yb - 150 * s); c.line_to(x + 66 * s, yb - 8 * s); c.line_to(x - 66 * s, yb - 8 * s); c.close_path(); fill_outline(c, vgrad(c, yb - 150 * s, yb, [(0, "#ffe27a"), (1, "#ffb52e")]), lw=3 * s)
    rrect(c, x - 30 * s, yb - 92 * s, 60 * s, 46 * s, 10 * s); fill_outline(c, hx("#ff8a3d"), lw=3 * s)
    c.set_source_rgb(*hx("#ffb52e")); c.set_line_width(9 * s)
    for sg in (-1, 1): c.move_to(x + sg * 46 * s, yb - 148 * s); c.line_to(x + sg * 30 * s, yb - 226 * s); c.stroke()
    stache(c, x, hy, s * 1.1, "#ffffff"); turban(c, x, hy, s, "#ff7a8a", "#e0284f")

def golu(c, x, y, s, t, **kw):
    monkey(c, x, y, s, t, **kw); flower_crown(c, x, y + (3 * math.sin(t * 3 + kw.get("seed", 0)) - 240) * s, 58 * s)

def mini(c, x, y, s, t, **kw):
    monkey(c, x, y, s, t, **{"seed": 4, **kw}); f = kw.get("face", 1)
    c.save(); c.translate(x - f * 34 * s, y + (3 * math.sin(t * 3 + 4) - 246) * s); c.scale(s, s)
    for sg in (-1, 1): c.move_to(0, 0); c.curve_to(sg * 20, -34, sg * 52, -30, sg * 46, 0); c.curve_to(sg * 52, 30, sg * 20, 30, 0, 0); c.close_path(); fill_outline(c, hx("#ff5db0"), line=LN, lw=3.5)
    c.arc(0, 0, 11, 0, TAU); fill_outline(c, hx("#ffd23f"), line=LN, lw=3); c.restore()

# ---------------- props ----------------
def mango(c, x, y, r):
    c.save(); c.translate(x, y); c.rotate(.4); ell(c, 0, 0, r * .82, r); c.restore(); g = cairo.RadialGradient(x - r * .3, y - r * .4, r * .1, x, y, r * 1.1); g.add_color_stop_rgb(0, *hx("#fff08a")); g.add_color_stop_rgb(.6, *hx("#ffb81f")); g.add_color_stop_rgb(1, *hx("#ff7a2e")); fill_outline(c, g, line=(.5, .22, .05), lw=max(2, r * .1))
    c.save(); c.translate(x - r * .25, y - r * 1.02); c.rotate(-.5); ell(c, r * .25, 0, r * .4, r * .15); c.restore(); col(c, "#3fb54a"); c.fill()

def sapling(c, x, y, s, t, k=0, h=1.0, root=0.0, bloom=0.0, face=False, rot=0.0, drink=0.0):
    """Little plant, 130*s tall above y. h 1 fresh .. 0 wilted; root = root length in px at s 1 (0 hides them)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if root:
        for w, cc in ((11, "#8a5228"), (6, "#ffe0b0")):
            c.set_source_rgb(*hx(cc))
            for i, (a, q) in enumerate(((0, 1), (-.55, .72), (.55, .72), (-1.05, .45), (1.05, .45))):
                L = root * q; wv = 9 * math.sin(t * 2 + i); ex, ey = L * math.sin(a), L * math.cos(a); c.set_line_width(w * (1 if i == 0 else .8)); c.move_to(0, -4); c.curve_to(ex * .2 + 10, ey * .35, ex * .9 - 12, ey * .6, ex + wv, ey); c.stroke()
        if drink:
            for i in range(9): q = (t * .55 + i / 9) % 1; a = (0, -.55, .55)[i % 3]; L = root * (1 - q) * (1 if i % 3 == 0 else .72); glow(c, L * math.sin(a), L * math.cos(a), 20, "#9fe8ff", .8); col(c, "#35b6ff"); c.arc(L * math.sin(a), L * math.cos(a), 8, 0, TAU); c.fill()
    sw = 7 * math.sin(t * 1.6 + k); dr = 1 - h; tx, ty = sw + 62 * dr, -118 + 66 * dr; A, B = ("#7be85a", "#2fae4c")
    mix = lambda a, b: tuple(a[i] + (b[i] - a[i]) * dr for i in range(3)); DRY = hx("#d8b04a")
    for w, src in ((16, (.1, .32, .12)), (9, mix(hx("#4cc85a"), DRY))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(0, 0); c.curve_to(0, -60, sw * .5 + 10 * dr, -118 + 8 * dr, tx, ty); c.stroke()
    for i, (q, sg, L) in enumerate(((.38, -1, 56), (.5, 1, 60), (.8, -1, 46), (.86, 1, 46))):
        lx, ly = sw * q * .5 + 16 * dr * q, -118 * q + 14 * dr; c.save(); c.translate(lx, ly); c.scale(sg, 1); c.rotate(-.5 + 1.7 * dr + .06 * math.sin(t * 2.4 + i + k))
        c.move_to(0, 0); c.curve_to(L * .3, -L * .42, L * .8, -L * .36, L, 0); c.curve_to(L * .8, L * .28, L * .3, L * .26, 0, 0); c.close_path(); c.restore(); fill_outline(c, mix(hx(A if i % 2 else B), hx("#c89a3a")), line=(.1, .3, .12), lw=3)
    c.translate(tx, ty); cc = ("#ff4d8f", "#ffd23f", "#ff7b2e", "#b07bff", "#ff6ad8")[k % 5]
    if bloom > .02:
        glow(c, 0, 0, 90 * bloom, cc, .45)
        for i in range(8): a = i * TAU / 8 + .2 * math.sin(t + k); ell(c, 34 * bloom * math.cos(a), 34 * bloom * math.sin(a), 21 * bloom, 21 * bloom); fill_outline(c, hx(cc), line=(.45, .1, .25), lw=2.5)
        c.arc(0, 0, 29 * bloom, 0, TAU); fill_outline(c, hx("#fff3b0"), line=(.6, .35, .1), lw=3); smile(c, 0, 0, 30 * bloom, "#6a2a10")
    elif face: c.arc(0, -8, 30, 0, TAU); fill_outline(c, hx("#b8ff8a"), line=(.1, .32, .12), lw=4); smile(c, 0, -8, 32, "#1a4a1a")
    else: ell(c, 0, -6, 12, 17); fill_outline(c, mix(hx("#c8ff7a"), DRY), line=(.1, .32, .12), lw=3)
    c.restore()

def can(c, x, y, s, t, face=1, pour=False, cc="#ff6a3d"):
    """Watering can held at its handle (x, y); the spout points to face."""
    c.save(); c.translate(x, y); c.scale(face * s, s)
    if pour:
        for i in range(16): q = (t * 1.5 + i / 16) % 1; col(c, "#4fc3ff", 1 - q * .3); ell(c, 128 + 34 * q + (i % 4 - 1.5) * 15, 62 + 150 * q * q, 5, 9); c.fill()
        c.rotate(.5)
    c.move_to(34, 62); c.line_to(104, 12); c.line_to(114, 24); c.line_to(40, 84); c.close_path(); fill_outline(c, hx(cc), line=LN, lw=4); ell(c, 111, 15, 11, 22); fill_outline(c, hx("#ffd23f"), line=LN, lw=4)
    c.set_source_rgb(*LN); c.set_line_width(17); c.arc(0, 32, 32, math.pi, TAU); c.stroke(); c.set_source_rgb(*hx("#ffd23f")); c.set_line_width(9); c.arc(0, 32, 32, math.pi, TAU); c.stroke()
    rrect(c, -44, 28, 88, 84, 14); fill_outline(c, vgrad(c, 28, 112, [(0, "#ffb08a"), (1, cc)]), line=LN, lw=4); col(c, "#ffffff", .7); rrect(c, -33, 40, 12, 44, 6); c.fill()
    c.restore()

def hnd(x, y, s, face, arm="offer"):
    """Where a monkey's raised hand is."""
    a = {"offer": 1.35, "wave": 2.5, "up": 2.6}[arm]; return x + face * s * (38 + 72 * math.sin(a)), y + s * (-112 + 72 * math.cos(a))

def dirt(c, x, y, q, seed=1):
    if not 0 < q < 1: return
    rnd = random.Random(seed)
    for i in range(14): a = rnd.uniform(-2.7, -.4); v = rnd.uniform(70, 190); col(c, ("#8a5228", "#b8743a")[i % 2], 1 - q); c.arc(x + math.cos(a) * v * q, y + math.sin(a) * v * q + 130 * q * q, rnd.uniform(5, 11), 0, TAU); c.fill()

# ---------------- backgrounds ----------------
def mango_tree(c, x, y, s, seed=1):
    g = cairo.LinearGradient(x - 50 * s, 0, x + 50 * s, 0); g.add_color_stop_rgb(0, *hx("#7a4a26")); g.add_color_stop_rgb(.4, *hx("#c08850")); g.add_color_stop_rgb(1, *hx("#5f381c"))
    c.move_to(x - 75 * s, y); c.curve_to(x - 40 * s, y - 70 * s, x - 40 * s, y - 200 * s, x - 46 * s, y - 380 * s); c.line_to(x + 46 * s, y - 380 * s); c.curve_to(x + 40 * s, y - 200 * s, x + 40 * s, y - 70 * s, x + 75 * s, y); c.close_path(); fill_outline(c, g, line=LN, lw=5)
    rnd = random.Random(seed)
    for cc, n, rx, ry, rr in (("#1f8a4a", 16, 250, 110, 88), ("#34b05e", 15, 220, 90, 74), ("#66d880", 12, 180, 70, 50)):
        for i in range(n): a = i * TAU / n; q = rnd.uniform(.5, 1); col(c, cc); c.arc(x + rx * s * q * math.cos(a), y - (440 - (88 - rr) * .8) * s + ry * s * q * math.sin(a), rr * s, 0, TAU); c.fill()
    for i in range(9): mango(c, x + rnd.uniform(-250, 250) * s, y - rnd.uniform(330, 520) * s, 21 * s)

def soil(c, y, h):
    rrect(c, -40, y, W + 80, h, 36); c.set_source(vgrad(c, y, y + h, [(0, "#c98a55"), (.3, "#a8683a"), (1, "#7a4626")])); c.fill_preserve(); c.set_source_rgba(.3, .14, .06, .8); c.set_line_width(5); c.stroke()
    rnd = random.Random(4)
    for i in range(70): col(c, ("#e0a874", "#6a3a1e")[i % 2], .6); ell(c, rnd.uniform(0, W), rnd.uniform(y + 14, y + h - 10), rnd.uniform(4, 11), rnd.uniform(3, 6)); c.fill()

def fence(c, y):
    col(c, "#ffffff")
    for yy in (y - 62, y - 28): c.rectangle(0, yy, W, 12); fill_outline(c, hx("#fff8ec"), line=(.55, .45, .5), lw=3)
    for i in range(28): x = 10 + i * 70; c.move_to(x, y); c.line_to(x, y - 82); c.line_to(x + 15, y - 100); c.line_to(x + 30, y - 82); c.line_to(x + 30, y); c.close_path(); fill_outline(c, hx("#ffffff"), line=(.55, .45, .5), lw=3)

def bagh_static(c):
    sky_grad(c, 700); [cloud(c, *q) for q in ((620, 120, 1.0), (1150, 210, .8))]; hills(c, 500, ("#a6ecb8", "#7edb92"))
    for i in range(10): bush_tree(c, 60 + i * 200, 660 + (i % 2) * 10, .8 + .18 * (i % 3))
    hut(c, 1150, 672, .85); fence(c, 690)
    c.set_source(vgrad(c, 690, H, [(0, "#a6ea78"), (1, "#3f9a45")])); c.rectangle(0, 690, W, H); c.fill(); flowers(c, 702, 790, 30, seed=3)
    mango_tree(c, 190, 745, 1.08, 3); mango_tree(c, 1790, 740, .95, 8); soil(c, 822, 300)

def bg_bagh2(c, t):
    c.set_source_surface(cached("bm_bagh", bagh_static)); c.paint(); light_shafts(c, t, (900, 1300, 1600), bottom=900, width=190, slant=-300, rgbh="#fff6c8", a=.12)
    for k, cc in enumerate(("#ff6fa8", "#ffd23f", "#7fd0ff")): butterfly(c, 420 + k * 480 + 100 * math.sin(t * .6 + k), 470 + 50 * math.sin(t * 1.1 + k * 2), t + k, cc)
    motes(c, t, 22, seed=31, area=(0, 100, W, 860))

def cut_static(c):
    sky_grad(c, 520); [cloud(c, *q) for q in ((420, 110, .9), (1050, 90, .8))]; hills(c, 400, ("#a6ecb8", "#7edb92"))
    for i in range(10): bush_tree(c, 60 + i * 200, 490, .62 + .14 * (i % 3))
    c.set_source(vgrad(c, 480, H, [(0, "#d8965a"), (.35, "#a8683a"), (1, "#5f341c")])); c.rectangle(0, 500, W, H); c.fill()
    rnd = random.Random(7)
    for i in range(90): col(c, ("#e8b884", "#7a4626", "#c98a55")[i % 3], .6); ell(c, rnd.uniform(0, W), rnd.uniform(560, 1060), rnd.uniform(6, 20), rnd.uniform(5, 12)); c.fill()
    c.set_source(vgrad(c, 478, 535, [(0, "#a6ea78"), (1, "#4fb04f")])); c.move_to(0, 482); c.line_to(W, 482); c.line_to(W, 530)
    for i in range(33): c.line_to(W - i * 60 - 30, 530 + (16 if i % 2 else -2))
    c.line_to(0, 530); c.close_path(); fill_outline(c, vgrad(c, 478, 540, [(0, "#b0f080"), (1, "#4fb04f")]), line=(.15, .4, .15), lw=4)

def bg_cut(c, t): c.set_source_surface(cached("bm_cut", cut_static)); c.paint(); light_shafts(c, t, (1000, 1500), bottom=520, width=160, slant=-200, rgbh="#fff6c8", a=.14); motes(c, t, 16, seed=32, area=(0, 60, W, 500))

XS = [130 + i * 166 for i in range(11)]
def bed_row(c, t, h=1.0, bloom=0.0, y=880, s=.95, skip=(), grow=1.0, tilt=0.0):
    for i, x in enumerate(XS):
        if i in skip: ell(c, x, y, 34, 11); col(c, "#4a2812"); c.fill(); continue
        ell(c, x, y + 2, 46, 14); col(c, "#6a3a1e"); c.fill(); sapling(c, x, y, s * grow * (1 + .25 * bloom), t, i, h, bloom=bloom, rot=tilt * math.sin(i * 2.3))

def extra(c, x, y, s, t, i, **kw): monkey(c, x, y, s, t, seed=i + 7, **kw)

def qdrops(c, x, y, n, t):
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * 62; yy = y + 8 * math.sin(t * 3 + i); glow(c, xx, yy, 44, "#9fe8ff", .6); c.move_to(xx, yy - 40); c.curve_to(xx + 30, yy, xx + 24, yy + 26, xx, yy + 26); c.curve_to(xx - 24, yy + 26, xx - 30, yy, xx, yy - 40); fill_outline(c, vgrad(c, yy - 40, yy + 26, [(0, "#c8f4ff"), (1, "#2f9aff")]), line=(.1, .3, .7), lw=4)

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); ka, go, mi = R.tk("kaka"), R.tk("golu"), R.tk("mini"); G = 812
    if scene == "title":
        bg_bagh2(c, t); mali(c, 1500, G, 1.1, t, mood="happy", face=-1); golu(c, 420, G + 30, 1.35, t, mood="happy", arms="wave"); mini(c, 720, G + 30, 1.0, t, mood="happy", arms="up"); extra(c, 1150, G + 30, 1.15, t, 2, face=-1, mood="happy", arms="offer"); hx_, hy_ = hnd(1150, G + 30, 1.15, -1); can(c, hx_, hy_, .9, t, -1, True); bed_row(c, t, bloom=1, s=.85)
        sparkles(c, 960, 260, t, n=14, spread=520, seed=5); title_card(c, t, lt, LB); confetti(c, t, .3, 960, 300); return
    if scene == "garden":
        bg_bagh2(c, t); mali(c, 830 + 60 * p, G, 1.3, t, mood="happy"); can(c, 1050 + 60 * p, G - 250, 1.15, t, 1, True); bed_row(c, t, bloom=1); sparkles(c, 900, 430, t, n=9, spread=420, seed=3); return
    if scene == "mango":
        bg_bagh2(c, t); mali(c, 560, G, 1.3, t, mood="happy"); q = (lt * .55) % 1
        golu(c, 1010, G + 20, 1.3, t, face=-1, mood="happy", arms="offer"); mango(c, *[a + b for a, b in zip(hnd(1010, G + 20, 1.3, -1), (-8, -34))], 34)
        mini(c, 1300, G + 20, 1.0, t, face=-1, mood="happy", arms="up"); extra(c, 1560, G + 20, 1.2, t, 1, face=-1, mood="happy", arms="offer"); mango(c, *[a + b for a, b in zip(hnd(1560, G + 20, 1.2, -1), (-8, -34))], 32)
        mango(c, 720 + 560 * q, 480 - 620 * q * (1 - q), 36); hearts(c, 900, 430, t, 7); bed_row(c, t, bloom=1, s=.8); return
    if scene == "plants":
        bg_bagh2(c, t); mali(c, 760, G, 1.3, t, mood="happy", wave=True); mini(c, 1160, G + 10, 1.05, t, face=-1, mood="happy", arms="heart")
        for i, x in enumerate(XS):
            g = ease((lt - .25 - i * .22) / .5); ell(c, x, 882, 46, 14); col(c, "#6a3a1e"); c.fill()
            if g > .02: sapling(c, x, 880, .95 * g * (1 + .2 * math.sin(g * math.pi)), t, i, face=True); dirt(c, x, 875, (lt - .25 - i * .22) / .8, i)
        return
    if scene == "mela": bg_mela(c, t, wave=True); mali(c, 960, 885, 1.25, t, mood="happy", wave=True); sparkles(c, 960, 330, t, n=12, spread=600, seed=4); return
    if scene == "worry":
        bg_bagh2(c, t); mali(c, 720, G, 1.4, t, talk=ka, mood="sad"); bubble(c, 1230, 330, -1); sapling(c, 1180, 400, 1.15, t, 1, face=True, h=.85); qdrops(c, 1310, 300, 1, t); text_at(c, "?", 1310, 395, 100, (1, .45, .5)); bed_row(c, t); return
    if scene in ("ask", "yes"):
        bg_bagh2(c, t); y = scene == "yes"; j = 70 * abs(math.sin(t * 5)) if y else 0
        mali(c, 620, G, 1.35, t, talk=ka, mood="happy" if y else "smile"); golu(c, 1090, G + 15 - j, 1.45, t, face=-1, talk=go, mood="happy" if y else "smile", arms="up" if y else "down"); mini(c, 1380, G + 15 - j * .6, 1.05, t, face=-1, mood="happy", arms="up" if y else "down"); extra(c, 1620, G + 15 - j * .8, 1.2, t, 1, face=-1, mood="happy" if y else "smile", arms="up" if y else "down"); bed_row(c, t)
        if y: sparkles(c, 1200, 380, t, n=10, spread=360, seed=2)
        else: text_at(c, "?", 860, 330 + 10 * math.sin(t * 4), 130)
        return
    if scene == "leave":
        bg_bagh2(c, t); mali(c, 1250 + 330 * p, G - 30, 1.15, t, mood="happy", wave=True); golu(c, 420, G + 15, 1.35, t, mood="happy", arms="wave"); mini(c, 690, G + 15, 1.0, t, mood="happy", arms="wave"); extra(c, 930, G + 15, 1.15, t, 1, mood="happy", arms="wave")
        for i, (x, cc) in enumerate(((560, "#ff6a3d"), (810, "#3da5ff"), (1070, "#b07bff"))): can(c, x, 700, 1.0, t, 1, cc=cc)
        bed_row(c, t); return
    if scene == "water":
        bg_bagh2(c, t)
        for i, (x, f, fn) in enumerate(((300, 1, golu), (760, 1, mini), (1180, -1, extra), (1640, -1, extra))):
            s = (1.3, 1.1, 1.2, 1.25)[i]; a = (i,) if fn is extra else (); fn(c, x, G + 15, s, t, *a, face=f, mood="happy", arms="offer"); can(c, *hnd(x, G + 15, s, f), 1.05, t + i, f, True, ("#ff6a3d", "#3da5ff", "#b07bff", "#1fbf7a")[i])
        bed_row(c, t); sparkles(c, 960, 450, t, n=9, spread=600, seed=6); return
    if scene in ("stop", "which", "hidden"):
        bg_bagh2(c, t); st = scene == "stop"; hd = scene == "hidden"
        golu(c, 620, G + 15, 1.5, t, talk=go, mood="smile", arms="wave" if st else "think"); mini(c, 1140, G + 15, 1.35, t, face=-1, talk=mi, arms="offer" if not st else "down", mood="smile"); extra(c, 1480, G + 15, 1.2, t, 1, face=-1, mood="shock" if st else "smile", arms="down" if st else "think")
        bed_row(c, t)
        if st: can(c, 930, 690, 1.1, t, 1); qdrops(c, 1000, 400, 1, t); [glow(c, 620, 420, 260, "#ffe27a", .25)]
        else:
            for i in (2, 5, 8): text_at(c, "?", XS[i] + 80, (300 if hd else 330) + 50 * (i % 2), 110)
        return
    if scene in ("idea", "plan"):
        bg_cut(c, t); pl = scene == "plan"; up = ease((lt - .8) / 1.0) * 150 if pl else 0
        golu(c, 960, 500, 1.15, t, talk=go, arms="up" if pl else "offer", mood="happy"); mini(c, 1640, 500, .95, t, face=-1, mood="happy" if pl else "smile", arms="think")
        for x, L, n in ((620, 290, 3), (1290, 120, 1)):
            if pl: ell(c, x, 505, 46, 16); col(c, "#5f341c"); c.fill(); rrect(c, x - 40, 505, 80, L * .9, 30); col(c, "#6a3a1e"); c.fill(); dirt(c, x, 500, (lt - .9) / 1.2, n)
            sapling(c, x, 500 - up, 1.25, t, n, root=L * .9, face=True)
            if not pl: text_at(c, LB["long" if n == 3 else "short"], x - 260 if n == 3 else x + 270, 620, 92); qdrops(c, x - 260 if n == 3 else x + 270, 760, n, t)
        if pl: text_at(c, "?", 1640, 130, 110)
        else: star4(c, 1080, 190, 42, 1)
        return
    if scene == "pull":
        bg_bagh2(c, t); M = ((260, 1, golu, 1.35), (640, 1, mini, 1.1), (1000, 1, extra, 1.25), (1370, -1, extra, 1.2), (1680, -1, extra, 1.3))
        bed_row(c, t, skip=[i for i in range(11) if lt > .2 + i * .25], tilt=.1)
        for i, (x, f, fn, s) in enumerate(M):
            q = (lt * .8 + i * .23) % 1; a = (i,) if fn is extra else (); fn(c, x, G + 15 - 18 * q, s, t, *a, face=f, mood="happy", arms="up"); X, Y = hnd(x, G + 15 - 18 * q, s, f, "up"); sapling(c, X + f * 10, Y + 6, .8, t, i, root=(120, 50, 90, 60, 110)[i], h=.9, rot=.15 * f); dirt(c, x + f * 90, 860, q, i)
        for i in range(4): q = (t * .8 + i / 4) % 1; sapling(c, 430 + i * 360, 520 - 620 * q * (1 - q), .7, t, i, root=70, rot=q * 5)
        return
    if scene == "measure":
        bg_bagh2(c, t); golu(c, 420, G + 15, 1.45, t, mood="smile", arms="offer"); X, Y = hnd(420, G + 15, 1.45, 1); sapling(c, X + 20, Y - 45, 1.15, t, 1, h=.75, root=185)
        rx = X + 130; rrect(c, rx, Y - 70, 52, 250, 8); fill_outline(c, hx("#ffe27a"), line=LN, lw=4); c.set_source_rgb(*LN); c.set_line_width(4); [(c.move_to(rx, Y - 50 + i * 24), c.line_to(rx + (30 if i % 2 == 0 else 18), Y - 50 + i * 24), c.stroke()) for i in range(10)]
        mini(c, 1010, G + 15, 1.2, t, mood="smile", arms="offer"); can(c, *hnd(1010, G + 15, 1.2, 1), 1.1, t, 1, True); extra(c, 1560, G + 15, 1.3, t, 2, face=-1, mood="happy", arms="offer"); X, Y = hnd(1560, G + 15, 1.3, -1); sapling(c, X - 10, Y - 10, 1.0, t, 3, h=.7, root=70); bed_row(c, t, h=.62, skip=(2, 8), tilt=.35); return
    if scene in ("wilt", "back", "sorry"):
        bg_bagh2(c, t); c.set_source_rgba(1, .45, .2, .2 if scene == "wilt" else .1); c.paint()
        if scene == "wilt": golu(c, 560, G + 15, 1.4, t, mood="shock", arms="up"); mini(c, 960, G + 15, 1.15, t, mood="sad"); extra(c, 1320, G + 15, 1.25, t, 1, face=-1, mood="shock", arms="think"); bed_row(c, t, h=max(.05, .6 - .9 * p), tilt=.3); text_at(c, "!", 760, 360, 140); return
        so = scene == "sorry"; mali(c, 560, G, 1.35, t, talk=ka, mood="smile" if so else "sad"); golu(c, 1040, G + 15, 1.45, t, face=-1, talk=go, mood="sad", arms="heart" if so else "down"); mini(c, 1350, G + 15, 1.1, t, face=-1, mood="sad"); extra(c, 1610, G + 15, 1.25, t, 1, face=-1, mood="sad"); bed_row(c, t, h=.06, tilt=.3)
        if not so: text_at(c, "?", 800, 330, 140)
        return
    if scene == "teach":
        bg_cut(c, t); mali(c, 420, 500, .95, t, talk=ka, mood="smile", wave=True); golu(c, 1330, 500, 1.1, t, face=-1, mood="happy", arms="heart"); mini(c, 1600, 500, .9, t, face=-1, mood="happy")
        for i in range(8): a = i * TAU / 8; xx, yy = 900 + 330 * math.cos(a), 720 + 120 * math.sin(a); col(c, "#35b6ff", .55); c.arc(xx + 10 * math.sin(t * 2 + i), yy, 13, 0, TAU); c.fill()
        glow(c, 900, 660, 330, "#9fe8ff", .35); sapling(c, 900, 500, 1.55, t, 2, root=225, face=True, drink=1, h=min(1, .45 + p)); text_at(c, LB["root"], 1260, 690, 96); return
    if scene == "replant":
        bg_bagh2(c, t); mali(c, 760, G, 1.35, t, mood="happy"); can(c, 985, G - 255, 1.15, t, 1, True); golu(c, 330, G + 15, 1.35, t, mood="happy", arms="offer"); X, Y = hnd(330, G + 15, 1.35, 1); sapling(c, X, Y + 20 * math.sin(t * 2), 1, t, 1, root=80); mini(c, 1290, G + 15, 1.15, t, face=-1, mood="happy", arms="heart"); extra(c, 1590, G + 15, 1.25, t, 1, face=-1, mood="happy", arms="offer"); can(c, *hnd(1590, G + 15, 1.25, -1), 1.05, t, -1, True, "#3da5ff"); bed_row(c, t, h=.35 + .65 * ease(p * 1.2), skip=(3,) if p < .5 else ()); hearts(c, 960, 430, t, 6); return
    if scene == "bloom":
        bg_bagh2(c, t); rainbow(c, 960, 760, 620, 24, .75, ease(lt / 1.5)); j = 50 * abs(math.sin(t * 4.5)); mali(c, 960, G, 1.3, t, mood="happy", wave=True); golu(c, 560, G + 15 - j, 1.35, t, mood="happy", arms="up"); mini(c, 1270, G + 15 - j, 1.1, t, face=-1, mood="happy", arms="up"); extra(c, 1560, G + 15 - j * .6, 1.25, t, 1, face=-1, mood="happy", arms="wave"); extra(c, 260, G + 15 - j * .5, 1.15, t, 3, mood="happy", arms="wave"); bed_row(c, t, bloom=max(.03, ease(lt / 1.3))); confetti(c, t, T + .5, 600, 450, seed=k); confetti(c, t, T + 1.8, 1300, 450, seed=k + 4); sparkles(c, 960, 360, t, n=14, spread=700, seed=12); return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); mali(c, 1660, 985, 1.3, t, face=-1, mood="happy", wave=True); golu(c, 270, 985, 1.6, t, mood="happy", arms="wave"); [sapling(c, 560 + i * 200, 1030, 1.0, t, i, bloom=1) for i in range(5)]
        text(c, LB["moral"], 180, 120, (1, .9, .3)); text(c, LB["moral_text"], 370, 70, (1, 1, 1), maxw=980); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
    raise ValueError(scene)
