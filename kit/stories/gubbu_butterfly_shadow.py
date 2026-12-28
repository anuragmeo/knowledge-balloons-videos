# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 420..1500).
# How a caterpillar becomes a butterfly: bf_intro, bf_egg, bf_eat, bf_case, bf_inside, bf_fly
# Why shadows get long and short:        sh_intro, sh_block, sh_morning, sh_noon, sh_evening, sh_wall
# Shared: end.  Speakers: gubbu, none.  Labels: brand, sub, egg, case, wings, light, shadow, morning, noon, evening.
# Reusable: caterpillar(), big_butterfly(), leaf(), chrysalis(), cast() (any drawing as a slanted shadow), bg_park().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, sun, lbl, lens, kid, house
from gubbu_stars_bees import bg_meadow, big_flower
from gubbu_sky_snow import ease, grad_bg
from gubbu_ice_cat import torch
from kabootar_chuha import cloud, bush_tree

GL = (.08, .28, .12)

# ---------------- butterfly ----------------
def leaf(c, x, y, l, w, rot=0.0, bites=0, a="#8be85a", b="#2f9a45"):
    """Leaf from its stem point (x, y), length l; bites cuts round holes in the upper edge."""
    c.push_group(); c.save(); c.translate(x, y); c.rotate(rot); c.move_to(0, 0); c.curve_to(l * .25, -w, l * .75, -w, l, 0); c.curve_to(l * .75, w, l * .25, w, 0, 0); c.close_path(); fill_outline(c, vgrad(c, -w, w, [(0, a), (1, b)]), line=GL, lw=6)
    c.set_source_rgba(1, 1, .8, .6); c.set_line_width(6); c.move_to(l * .03, 0); c.line_to(l * .95, 0); c.stroke(); c.set_line_width(4)
    for i in range(1, 6): q = i / 6.5; [(c.move_to(l * q, 0), c.line_to(l * (q + .1), sg * w * .55 * math.sin(math.pi * q)), c.stroke()) for sg in (-1, 1)]
    c.set_operator(cairo.OPERATOR_CLEAR)
    for i in range(bites): q = .84 - i * .125; c.arc(l * q, -w * .74 * math.sin(math.pi * min(q, .95)) ** .8, l * .078, 0, TAU); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); c.restore(); c.pop_group_to_source(); c.paint()

def caterpillar(c, x, y, s, t, n=6, talk=0.0, face=1, crawl=1.0):
    """Head at the front (right when face=1); y = the surface it walks on."""
    c.save(); c.translate(x, y); c.scale(face * s, s)
    for i in reversed(range(n)):
        px = -62 * (i + 1); up = 16 * max(0, math.sin(t * 5 - i * .9)) * crawl; R = 46 - 1.5 * i
        for dx in (-14, 14): ell(c, px + dx, -5 - up * .3, 9, 11); fill_outline(c, hx("#ff8a3a"), line=GL, lw=3)
        g = cairo.RadialGradient(px - 12, -62 - up, 4, px, -50 - up, 52); g.add_color_stop_rgb(0, *hx("#f2ff9a")); g.add_color_stop_rgb(1, *hx(("#8fd82f", "#ffd23f")[i % 2])); c.arc(px, -R - 4 - up, R, 0, TAU); fill_outline(c, g, line=GL, lw=5); col(c, "#ff5d8f"); c.arc(px, -R - 18 - up, 9, 0, TAU); c.fill()
    hy = -78 + 5 * math.sin(t * 3); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1): a = sg * .4 + .1 * math.sin(t * 4 + sg); ex, ey = 6 + 105 * math.sin(a), hy - 105 * math.cos(a); c.set_source_rgb(*GL); c.move_to(6 + sg * 16, hy - 48); c.line_to(ex, ey); c.stroke(); c.arc(ex, ey, 12, 0, TAU); fill_outline(c, hx("#ff5d8f"), line=GL, lw=4)
    c.set_line_cap(cairo.LINE_CAP_BUTT); g = cairo.RadialGradient(-18, hy - 22, 5, 0, hy, 66); g.add_color_stop_rgb(0, *hx("#f6ffa8")); g.add_color_stop_rgb(1, *hx("#8fd82f")); c.arc(4, hy, 62, 0, TAU); fill_outline(c, g, line=GL, lw=5)
    for sg in (-1, 1): glow(c, 8 + sg * 40, hy + 16, 18, "#ff5d7a", .7); eye(c, 8 + sg * 24, hy - 8, .95, 1, (int(t * 10) % 43) in (0, 1), iris="#3a6a1a")
    op = max(talk, .3); c.save(); c.translate(8, hy + 22); c.scale(1, .4 + op); c.arc(0, 0, 17, 0, math.pi); c.close_path(); c.restore(); col(c, "#8a1a3a"); c.fill(); c.restore()

def big_butterfly(c, x, y, s, t, flap=1.0, a="#ff8a1f", b="#ff3d8f", spread=1.0, rot=0.0):
    """Smiling butterfly seen from the front; spread 0.1..1 opens the wings."""
    f = spread * (1 - flap * .55 * (.5 + .5 * math.sin(t * 9))); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); D = (.25, .06, .25)
    for sg in (-1, 1):
        c.save(); c.scale(sg * max(f, .06), 1)
        c.move_to(8, 10); c.curve_to(60, 40, 190, 50, 170, 140); c.curve_to(150, 215, 60, 190, 8, 60); c.close_path(); fill_outline(c, vgrad(c, 10, 200, [(0, a), (1, b)]), line=D, lw=8); ell(c, 108, 118, 32, 28); col(c, "#fff3a0"); c.fill(); ell(c, 108, 118, 15, 13); col(c, "#5a2ac8"); c.fill()
        c.move_to(8, 0); c.curve_to(40, -150, 190, -240, 245, -165); c.curve_to(285, -80, 170, 40, 8, 25); c.close_path(); fill_outline(c, vgrad(c, -210, 30, [(0, "#ffe04a"), (.45, a), (1, b)]), line=D, lw=8)
        for px, py, r in ((170, -115, 38), (100, -65, 24), (215, -150, 13), (232, -110, 11)): ell(c, px, py, r, r * .9); col(c, "#fffbe0"); c.fill()
        ell(c, 170, -115, 19, 17); col(c, "#3da5ff"); c.fill(); c.restore()
    c.set_source_rgb(*D); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1): c.move_to(sg * 10, -70); c.curve_to(sg * 20, -120, sg * 40, -140, sg * 58, -146); c.stroke(); c.arc(sg * 58, -146, 8, 0, TAU); c.fill()
    c.set_line_cap(cairo.LINE_CAP_BUTT); ell(c, 0, 55, 21, 88); fill_outline(c, vgrad(c, -30, 140, [(0, "#8a5cff"), (1, "#4a2a9a")]), line=D, lw=5); c.arc(0, -45, 40, 0, TAU); fill_outline(c, vgrad(c, -85, -5, [(0, "#c8a8ff"), (1, "#8a5cff")]), line=D, lw=5)
    for sg in (-1, 1): eye(c, sg * 15, -50, .62, 0, (int(t * 10) % 41) in (0, 1))
    c.set_source_rgb(*hx("#5a0f35")); c.set_line_width(4); c.arc(0, -34, 11, .3, math.pi - .3); c.stroke(); c.restore()

def twig(c, y=200):
    for w, cc in ((46, "#4a2a14"), (34, "#a87040")): c.set_source_rgb(*hx(cc)); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(300, y + 24); c.curve_to(700, y - 24, 1100, y + 24, 1640, y - 24); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    for x, r in ((1330, -.6), (1440, .5)): leaf(c, x, y - 4, 170, 46, r)

def chrysalis(c, x, y, s, t, see=0.0, open_=0.0, wig=1.0):
    """Hanging case; (x, y) = where it is tied to the twig. see shows the wings inside, open_ splits it."""
    c.save(); c.translate(x, y); c.rotate(.05 * wig * math.sin(t * 2)); c.scale(s, s); c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.move_to(0, -8); c.line_to(0, 26); c.stroke(); glow(c, 0, 190, 240, "#d8ff9a", .4)
    def shell():
        c.move_to(0, 20); c.curve_to(50, 40, 105, 110, 100, 190); c.curve_to(92, 280, 45, 340, 0, 375); c.curve_to(-45, 340, -92, 280, -100, 190); c.curve_to(-105, 110, -50, 40, 0, 20); c.close_path()
    shell(); g = cairo.LinearGradient(-100, 0, 100, 0); al = 1 - .3 * see - .55 * open_
    for q, cc in ((0, "#7fd05a"), (.4, "#d8ffa0"), (1, "#3f9a4a")): g.add_color_stop_rgba(q, *hx(cc), al)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*GL, .9); c.set_line_width(7); c.stroke()
    if see > 0:
        c.save(); shell(); c.clip(); c.push_group()
        for sg in (-1, 1): c.move_to(0, 120); c.curve_to(sg * 100, 100, sg * 92, 270, sg * 14, 330); c.close_path(); c.set_source(vgrad(c, 110, 330, [(0, "#ffd23f"), (.5, "#ff8a1f"), (1, "#ff3d8f")])); c.fill_preserve(); c.set_source_rgba(.3, .05, .25, .8); c.set_line_width(5); c.stroke(); ell(c, sg * 48, 200, 14, 18); col(c, "#fffbe0"); c.fill()
        c.pop_group_to_source(); c.paint_with_alpha(see); c.restore()
    c.set_source_rgba(.15, .4, .15, .55); c.set_line_width(5)
    for i in range(3): yy = 250 + i * 36; w = 84 - i * 22; c.move_to(-w, yy); c.curve_to(-w * .4, yy + 16, w * .4, yy + 16, w, yy); c.stroke()
    for i in range(7): a = -.9 + i * .3; col(c, "#ffd23f"); c.arc(90 * math.sin(a), 95 - 22 * math.cos(a), 7, 0, TAU); c.fill()
    c.restore()

# ---------------- shadows ----------------
def cast(c, x, y, L, fn, a=.5, squash=.1, cc="#1a1f5a"):
    """Draw fn() as a flat shadow on the ground: feet stay at (x, y), a point h above goes L*h sideways.
    A long shadow turns the body's width into depth, so it stays a clear shape."""
    q = min(abs(L), 1); wx, wy = 1 - .75 * q, .3 * q * (1 if L > 0 else -1)
    c.push_group(); fn(); pat = c.pop_group(); c.save(); c.transform(cairo.Matrix(wx, wy, -L, -squash, x - wx * x + L * y, y - wy * x + squash * y)); c.set_source_rgba(*hx(cc), a); c.mask(pat); c.restore()

def park_static(kind):
    def f(c):
        S_ = {"day": [(0, "#2f9bff"), (.7, "#a8e3ff"), (1, "#fff3c9")], "am": [(0, "#5a9aff"), (.55, "#ffc8d8"), (1, "#ffe08a")], "pm": [(0, "#6a4ad8"), (.5, "#ff7a8a"), (1, "#ffc25a")]}[kind]
        c.set_source(vgrad(c, 0, 700, S_)); c.paint(); [cloud(c, x, y, s, .85) for x, y, s in ((620, 330, .7), (1330, 300, .8))]
        T_ = {"day": ("#2f9a5c", "#4fbf6e", "#8ae69a"), "am": ("#4fa870", "#74c888", "#b0eca8"), "pm": ("#7a5aa0", "#9a6ab0", "#d08ab8")}[kind]
        for i in range(9): bush_tree(c, 330 + i * 160, 700 + (i % 2) * 10, .6 + .14 * (i % 3), T_)
        c.set_source(vgrad(c, 690, H, {"day": [(0, "#b4f080"), (1, "#4fb04a")], "am": [(0, "#d8f08a"), (1, "#6fba50")], "pm": [(0, "#f0c070"), (1, "#8a8a50")]}[kind])); c.rectangle(0, 690, W, H); c.fill()
        for i in range(34):
            rnd = random.Random(i); x, y = rnd.uniform(380, 1540), rnd.choice((rnd.uniform(705, 745), rnd.uniform(985, 1070))); col(c, ("#ff5d8f", "#ffd23f", "#ffffff")[i % 3]); [(c.arc(x + 9 * math.cos(v * TAU / 5), y + 9 * math.sin(v * TAU / 5), 7, 0, TAU), c.fill()) for v in range(5)]; col(c, "#ffb627"); c.arc(x, y, 5, 0, TAU); c.fill()
    return f

def bg_park(c, t, kind="day"):
    c.set_source_surface(cached("sh_" + kind, park_static(kind))); c.paint(); motes(c, t, 20, seed=5, area=(380, 100, 1540, 900))

def ray(c, x0, y0, x1, y1, t, w=12, a=.85):
    c.set_line_width(w); c.set_dash([34, 20], -t * 90); c.set_source_rgba(1, .85, .2, a); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke(); c.set_dash([])

def bunny_hands(c, x, y, s, cc, line=None):
    """Two hands making a rabbit head, looking right; line=None draws a flat silhouette."""
    c.save(); c.translate(x, y); c.scale(s, s)
    def part(fn): fn(); fill_outline(c, hx(cc), line=line, lw=5) if line else (col(c, cc), c.fill())
    part(lambda: rrect(c, -60, 40, 90, 190, 34))
    for a, l in ((-.42, 165), (-.02, 175)): c.save(); c.translate(-12 if a < -.3 else 30, -40); c.rotate(a); part(lambda: rrect(c, -23, -l, 46, l + 30, 23)); c.restore()
    part(lambda: ell(c, 20, 10, 84, 66)); part(lambda: ell(c, 80, 32, 36, 36)); c.restore()

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu"); gb = lambda x, y, r, **kw: gubbu(c, x, y, r, t, **{"hat": False, "talk": g, **kw})
    if scene == "bf_intro":
        bg_meadow(c, t); big_flower(c, 1390, 700, 85, t, "#ff6fb0", 330); leaf(c, 420, 930, 900, 130, -.04); caterpillar(c, 1080, 895, 1.15, t); big_butterfly(c, 1200, 350, .82, t, rot=.1 * math.sin(t)); gb(660, 330, 150, look=1); lbl(c, "?", 965, 210, 170); return
    if scene == "bf_egg":
        grad_bg(c, t, [(0, "#3fc8a0"), (.6, "#a8f07a"), (1, "#fff0a0")]); leaf(c, 380, 800, 1180, 250, -.08); q = ease((lt - d * .55) / .7)
        X, Y = 940, 720; glow(c, X, Y - 60, 260, "#fffbd0", .7)
        if q < 1:
            c.push_group(); c.save(); c.translate(X, Y); c.rotate(.05 * math.sin(t * 14) * (lt > d * .35)); ell(c, 0, -85, 72, 92); fill_outline(c, vgrad(c, -180, 0, [(0, "#ffffff"), (1, "#ffe8a0")]), line=(.6, .45, .2), lw=6); c.set_source_rgba(.85, .65, .3, .6); c.set_line_width(5)
            for i in range(-2, 3): c.move_to(i * 9, -172); c.curve_to(i * 34, -130, i * 34, -40, i * 9, 2); c.stroke()
            c.restore(); c.pop_group_to_source(); c.paint_with_alpha(1 - q); lbl(c, LB["egg"], X, 465, 96)
        if q > 0:
            caterpillar(c, X + 20 + 130 * q, Y, .35 + .5 * q, t, n=4); sparkles(c, X, Y - 130, t, n=9, spread=220, seed=3)
        gb(620, 260, 125, look=1); big_butterfly(c, 1290, 250, .55, t); return
    if scene == "bf_eat":
        bg_meadow(c, t); leaf(c, 1540, 560, 760, 170, math.pi - .1, a="#5cc84a"); q = ease(p * 1.15); n = 4 + int(3 * q); leaf(c, 420, 930, 1120, 200, -.05, bites=min(5, int(p * 6.5))); caterpillar(c, 1030 + 65 * q, 885, .75 + .4 * q, t, n=n, talk=.5 + .5 * math.sin(t * 14))
        for i in range(6): z = (t * 1.3 + i / 6) % 1; col(c, "#6fd04a", 1 - z); ell(c, 1140 + 60 * math.sin(i * 2.4) + 60 * z, 810 + 90 * z, 11, 7); c.fill()
        gb(640, 290, 130, look=1); return
    if scene == "bf_case":
        grad_bg(c, t, [(0, "#2f9bff"), (.6, "#9fe8c8"), (1, "#c8f58a")]); twig(c, 190); chrysalis(c, 1040, 215, 1.5, t); sparkles(c, 1040, 470, t, n=9, spread=300, seed=6); lbl(c, LB["case"], 1010, 940, 100); gb(620, 560, 135, look=1); return
    if scene == "bf_inside":
        grad_bg(c, t, [(0, "#4a2ac8"), (.6, "#c85ad8"), (1, "#ffb06a")]); twig(c, 110); lens(c, 1080, 510, 345, t, lambda: (c.set_source(vgrad(c, 140, 880, [(0, "#fff8c8"), (1, "#ffc8e8")])), c.paint(), chrysalis(c, 1080, 190, 1.62, t, see=ease(lt / (d * .55)), wig=.3)))
        sparkles(c, 1080, 470, t, n=12, spread=330, seed=8); lbl(c, LB["wings"], 1060, 945, 96); gb(610, 700, 108, look=1); return
    if scene == "bf_fly":
        bg_meadow(c, t); twig(c, 190); fl = ease((lt - d * .62) / (d * .34)); op = ease((lt - .3) / .9); sp = .15 + .85 * ease((lt - .9) / (d * .35)); chrysalis(c, 1080, 215, 1.0, t, open_=op)
        for i, (x, cc) in enumerate(((480, "#ff6fb0"), (1420, "#b07bff"))): big_flower(c, x, 860, 80, t, cc, 240, i)
        big_butterfly(c, 1080 - 110 * fl, 560 + 130 * op * (1 - fl) - 40 * fl + 25 * math.sin(t * 2) * fl, .5 + .5 * op + .25 * fl, t, flap=.15 + .85 * fl, spread=sp, rot=.12 * math.sin(t * 1.6) * fl); gb(590, 470, 115, look=1, mood="happy")
        if fl > 0: sparkles(c, 980, 540, t, n=12, spread=330, seed=9); confetti(c, t, T + d * .66, 980, 480, seed=k)
        return
    # ---------- shadows ----------
    kd = lambda x, y, s, **kw: kid(c, x, y + 75, s, t * .5, mood="happy", **kw)
    if scene in ("sh_intro", "sh_morning", "sh_noon", "sh_evening"):
        kind = {"sh_intro": "day", "sh_morning": "am", "sh_noon": "day", "sh_evening": "pm"}[scene]; bg_park(c, t, kind)
        if scene == "sh_intro": sw = math.sin(t * 1.3); L, X, sx, sy, s = .95 + .7 * sw, 900, 850 - 290 * (.5 + .5 * sw), 180 + 260 * (.5 + .5 * sw), 1.0
        elif scene == "sh_morning": L, X, sx, sy, s = 1.75, 770, 570, 430, 1.0
        elif scene == "sh_noon": L, X, sx, sy, s = .22, 960, 900, 150, 1.2
        else: L, X, sx, sy, s = -1.75, 1150, 1350, 430, 1.0
        sun(c, sx, sy, 78, t); y0 = 880
        cast(c, X, y0, L, lambda: kd(X, y0, s)); kd(X, y0, s, face=1 if L > 0 else -1)
        if scene == "sh_intro": gb(1330, 520, 125, look=-1); lbl(c, "?", 1330, 260, 170); return
        lbl(c, LB[scene[3:]], 960 if scene != "sh_noon" else 1225, 215 if scene != "sh_noon" else 330, 100)
        if scene == "sh_noon": ray(c, sx + 10, sy + 125, X - 5, 400, t); gb(600, 430, 110, look=1)
        else:
            f = 1 if L > 0 else -1; c.set_source_rgb(1, 1, 1); c.set_line_width(9); x0, x1 = X + f * 90, X + f * 680; c.move_to(x0, 1000); c.line_to(x1, 1000); c.stroke()
            for xx, dd in ((x0, f), (x1, -f)): c.move_to(xx, 1000); c.line_to(xx + dd * 30, 980); c.line_to(xx + dd * 30, 1020); c.close_path(); c.fill()
            gb(1290 if f > 0 else 630, 470, 105, look=-f)
        return
    if scene == "sh_block":
        grad_bg(c, t, [(0, "#5a3ac8"), (.6, "#a85ad8"), (1, "#ff9ac0")]); rrect(c, 1130, 150, 350, 760, 20); fill_outline(c, vgrad(c, 150, 910, [(0, "#fff6d0"), (1, "#ffe0a0")]), lw=6); c.set_source(vgrad(c, 900, H, [(0, "#d98a4a"), (1, "#8a4f22")])); c.rectangle(0, 905, W, H); c.fill()
        q = ease((lt - .4) / 1.0); yy = 560
        for i in range(-4, 5):  # straight rays; the middle ones stop at the ball
            y1 = yy + i * 78; blk = abs(i) <= 1; e = 850 if blk else 1140; xe = 560 + (e - 560) * q; ray(c, 560, yy + i * 9, xe, yy + i * 9 + (y1 - yy - i * 9) * (xe - 560) / 580, t)
        torch(c, 560, yy, 1.0, 0, t, on=0); glow(c, 560, yy, 120, "#fff3a0", .8)
        if q > .95: ell(c, 1305, yy, 112, 145); col(c, "#2a1f5a", .8); c.fill()
        rrect(c, 878, 640, 24, 268, 8); fill_outline(c, hx("#8fd0ff"), lw=4); g_ = cairo.RadialGradient(860, 520, 8, 890, yy, 100); g_.add_color_stop_rgb(0, *hx("#a8f0ff")); g_.add_color_stop_rgb(1, *hx("#1f8ae8")); c.arc(890, yy, 88, 0, TAU); fill_outline(c, g_, lw=5)
        lbl(c, LB["light"], 610, 720, 84); lbl(c, LB["shadow"], 1300, 800, 74, (1, 1, 1)); gb(700, 235, 115, look=1); return
    if scene == "sh_wall":
        c.set_source(vgrad(c, 0, H, [(0, "#2a2470"), (1, "#5a3a9a")])); c.paint(); glow(c, 1130, 400, 560, "#fff0a0", .95); c.arc(1130, 400, 350, 0, TAU); col(c, "#fff3b8"); c.fill()
        w = .05 * math.sin(t * 4); c.save(); c.translate(1080, 460); c.rotate(w); bunny_hands(c, 0, 0, 1.35, "#2a1f5a"); col(c, "#fff3b8"); c.arc(48, -10, 11, 0, TAU); c.fill(); c.restore()
        c.set_source(vgrad(c, 850, H, [(0, "#ff9a6a"), (1, "#c85a5a")])); c.rectangle(0, 880, W, H); c.fill(); torch(c, 600, 960, 1.05, -.62, t, on=.55, reach=560); c.save(); c.translate(905, 860); c.rotate(w); bunny_hands(c, 0, 0, .72, "#f2b48a", (.45, .22, .15)); c.restore()
        gb(610, 390, 130, look=1, mood="happy"); sparkles(c, 1130, 330, t, n=9, spread=330, seed=7); confetti(c, t, T + 1.0, 1000, 450, seed=k); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); cloud(c, 560, 940, 1.1, .8); cloud(c, 1370, 950, 1.1, .8); gubbu(c, 960, 330, 130, t, mood="happy", hat=False)
        for j, (cc, x) in enumerate((("#3da5ff", 640), ("#ffc23d", 1280))): balloon(c, x, 380 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 640, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
    raise ValueError(scene)
