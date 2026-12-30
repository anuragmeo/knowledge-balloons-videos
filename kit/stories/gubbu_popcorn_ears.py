# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 470..1440).
# Why popcorn pops:            pop_intro, pop_kernel, pop_steam, pop_burst, pop_fluff, pop_safe
# Why elephants have big ears: ear_intro, ear_hot, ear_blood, ear_flap, ear_hear, ear_big
# Shared: end.  Speakers: gubbu, none.  Labels: brand, sub, water, steam, pop, shell, hot, warm, cool, ahh, africa, asia.
# Reusable: kernel() (corn seed, whole or cut open with drop/steam), popped() (fluffy popcorn), popcorn_tub(), ele_face() (front-on elephant, flapping ears, blood vessels), savanna.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, sun, lbl, kid
from gubbu_sky_snow import ease, grad_bg
from haathi_khargosh import elephant
from kabootar_chuha import cloud, hearts

LN = (.3, .14, .08); EL = (.2, .16, .32)

def face(c, x, y, r, mood="smile", cc="#4a200a"):
    for sg in (-1, 1): col(c, "#ffffff"); ell(c, x + sg * r * .38, y - r * .1, r * .2, r * .25); c.fill(); col(c, "#1a1030"); ell(c, x + sg * r * .36, y - r * .06, r * .12, r * .16); c.fill(); col(c, "#ffffff"); c.arc(x + sg * r * .36 - r * .04, y - r * .13, r * .045, 0, TAU); c.fill(); glow(c, x + sg * r * .62, y + r * .22, r * .2, "#ff5d7a", .55)
    c.new_path(); col(c, cc); c.set_line_width(r * .07); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "oh": ell(c, x, y + r * .36, r * .13, r * .17); c.fill()
    else: c.arc(x, y + r * .12, r * .27, .4, math.pi - .4); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

def kpath(c, k=1.0): c.move_to(0, 150 * k); c.curve_to(-70 * k, 130 * k, -150 * k, 20 * k, -128 * k, -70 * k); c.curve_to(-105 * k, -150 * k, 105 * k, -150 * k, 128 * k, -70 * k); c.curve_to(150 * k, 20 * k, 70 * k, 130 * k, 0, 150 * k); c.close_path()

def kernel(c, x, y, s, t, cut=False, drop=1.0, steam=0.0, heat=0.0, mood="smile", rot=0.0, fc=True):
    """Corn seed about 270*s wide. cut = see inside; drop/steam 0..1 = water drop and pushing steam; heat reddens it."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if heat > 0: glow(c, 0, 0, 330, "#ff6a1f", .7 * heat)
    kpath(c); m = lambda a, b: "#%02x%02x%02x" % tuple(int((u + (v - u) * heat) * 255) for u, v in zip(hx(a), hx(b))); fill_outline(c, vgrad(c, -130, 150, [(0, m("#ffe04a", "#ffc02a")), (.7, m("#ffb01f", "#ff7a1a")), (1, "#fff0c0")]), line=LN, lw=7)
    if cut:
        kpath(c, .82); fill_outline(c, vgrad(c, -110, 120, [(0, "#fffbe8"), (1, "#ffe9b0")]), line=(.8, .5, .15), lw=4)
        if drop > .02:
            q = drop; glow(c, 0, 5, 100 * q, "#4ab8ff", .6); c.move_to(0, -72 * q); c.curve_to(12 * q, -40 * q, 52 * q, -10 * q, 52 * q, 26 * q); c.curve_to(52 * q, 92 * q, -52 * q, 92 * q, -52 * q, 26 * q); c.curve_to(-52 * q, -10 * q, -12 * q, -40 * q, 0, -72 * q); c.close_path(); fill_outline(c, vgrad(c, -70, 80, [(0, "#b8f0ff"), (1, "#2f8fe8")]), line=(.1, .3, .6), lw=4)
            face(c, 0, 26 * q, 44 * q, cc="#0a2a5a")
        if steam > .02:
            for i in range(9): a = i * TAU / 9 + t * 1.3; r = 28 + 38 * steam * (.75 + .25 * math.sin(t * 7 + i)); col(c, "#ffffff", .85 * steam); c.arc(r * math.cos(a), r * math.sin(a) - 5, 34, 0, TAU); c.fill()
            c.arc(0, -5, 50, 0, TAU); col(c, "#e4f4ff", steam); c.fill(); face(c, 0, -5, 46, "oh", cc="#4a5a8a")
            for i in range(8):
                a = i * TAU / 8; L = 72 + 10 * math.sin(t * 9); c.save(); c.rotate(a); c.move_to(L, -7); c.line_to(L + 14, -7); c.line_to(L + 14, -16); c.line_to(L + 34, 0); c.line_to(L + 14, 16); c.line_to(L + 14, 7); c.line_to(L, 7); c.close_path(); col(c, "#ff3d5e", steam); c.fill(); c.restore()
    elif fc: face(c, 0, -10, 78, mood)
    if not cut: c.set_source_rgba(1, 1, 1, .6); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-92, -62); c.curve_to(-84, -92, -62, -106, -36, -112); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.restore()

PUFF = ((0, -10, 78), (-78, -30, 60), (76, -42, 62), (-40, -92, 62), (44, -98, 58), (-72, 46, 56), (74, 40, 58), (0, 70, 62))
def popped(c, x, y, s, t, fc=True, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for dx, dy, r in PUFF: c.new_sub_path(); c.arc(dx, dy, r + 6, 0, TAU)
    c.set_source_rgb(.72, .48, .22); c.fill()
    for i, (dx, dy, r) in enumerate(PUFF[1:] + PUFF[:1]): g = cairo.RadialGradient(dx - r * .3, dy - r * .4, 2, dx, dy, r); g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(.7, *hx("#fff6dc")); g.add_color_stop_rgb(1, *hx("#ffe2a0")); c.arc(dx, dy, r, 0, TAU); c.set_source(g); c.fill()
    for a in (.6, 2.3, 4.4): col(c, "#ffb01f"); ell(c, 62 * math.cos(a), 62 * math.sin(a) - 10, 13, 9); c.fill()
    if fc: face(c, 0, -5, 70)
    c.restore()

def heap(c, x, y, w, t, n, seed=1, s=.3):
    rnd = random.Random(seed)
    for i in range(n): r = i / n; popped(c, x + rnd.uniform(-w, w) * (1 - r * .75), y - r * w * .8 + rnd.uniform(-10, 10), s * rnd.uniform(.85, 1.15), t, fc=False, rot=rnd.uniform(0, 6))

def popcorn_tub(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); heap(c, 0, -262, 135, t, 24)
    for i in range(6):
        a, b = -150 + i * 50, -110 + i * 36.7; c.move_to(a, -260); c.line_to(a + 50, -260); c.line_to(b + 36.7, 0); c.line_to(b, 0); c.close_path(); c.set_source(vgrad(c, -260, 0, [(0, ("#ff4d6d", "#ffffff")[i % 2]), (1, ("#c8203f", "#ffe4d0")[i % 2])])); c.fill()
    c.move_to(-150, -260); c.line_to(150, -260); c.line_to(110, 0); c.line_to(-110, 0); c.close_path(); c.set_source_rgba(*LN, .85); c.set_line_width(6); c.stroke(); face(c, 0, -130, 74); c.restore()

def flying(c, t, x, y, n=9, spread=420, h=520, seed=2, s=.33):
    rnd = random.Random(seed)
    for i in range(n): ph, vx = rnd.random(), rnd.uniform(-1, 1); q = (t * .55 + ph) % 1; popped(c, x + vx * spread * q, y - 4 * h * q * (1 - q), s * min(1, q * 6), t, fc=False, rot=t * 3 * vx + i)

def party_bg(c, t, stops): grad_bg(c, t, stops); light_shafts(c, t, (420, 800, 1150), width=140, slant=240, a=.13)

def table(c): c.set_source(vgrad(c, 880, H, [(0, "#e89a5a"), (1, "#a85a2a")])); c.rectangle(0, 880, W, H); c.fill(); col(c, "#ffd0a0", .8); c.rectangle(0, 880, W, 10); c.fill()

def big_pot(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sg in (-1, 1): rrect(c, sg * 265 - 45, -175, 90, 40, 18); fill_outline(c, hx("#4a5a8a"), line=LN, lw=6)
    c.move_to(-240, -230); c.line_to(240, -230); c.curve_to(240, -40, 210, 0, 160, 0); c.line_to(-160, 0); c.curve_to(-210, 0, -240, -40, -240, -230); c.close_path(); fill_outline(c, vgrad(c, -230, 0, [(0, "#8ad0ff"), (1, "#2a5ac8")]), line=LN, lw=7); rrect(c, -258, -256, 516, 40, 20); fill_outline(c, hx("#c8ecff"), line=LN, lw=6); face(c, 0, -115, 90); c.restore()

# ---------------- elephant ears ----------------
def ear_path(c, sg, big, fl):
    k = (1.0 if big else .72); w = 330 * k * fl; h = 1.0 if big else .82; X = lambda u: sg * (105 + u * w); Y = lambda v: v * h
    c.move_to(X(0), Y(-120)); c.curve_to(X(.25), Y(-270), X(.95), Y(-250), X(1), Y(-60)); c.curve_to(X(1.02), Y(90), X(.72), Y(250), X(.45), Y(260)); c.curve_to(X(.25), Y(250), X(.2), Y(120), X(0), Y(90)); c.close_path()
VES = (((.05, 0), (.45, -20), (.88, -80)), ((.05, 0), (.4, -90), (.72, -185)), ((.05, 0), (.45, 60), (.75, 80)), ((.05, 0), (.3, 90), (.5, 200)), ((.45, -20), (.62, -90), (.86, -140)), ((.42, 50), (.6, 110), (.68, 165)))

def ele_face(c, x, y, s, t, flap=0.0, big=True, blood=0.0, cool=0.0, talk=0.0, mood="happy", cc="#8fa3dc", seed=0, sweat=False):
    """Front-on elephant head; ears about 860*s across when big. flap 0..1, blood 0..1 shows the tubes, cool 0..1 turns them from red to blue."""
    c.save(); c.translate(x, y + 6 * math.sin(t * 2 + seed)); c.scale(s, s); fl = 1 - flap * (.22 + .22 * math.sin(t * 9 + seed)); lerp = lambda a, b, q: tuple(u + (v - u) * q for u, v in zip(hx(a), hx(b)))
    for sg in (-1, 1):
        ear_path(c, sg, big, fl); fill_outline(c, vgrad(c, -240, 260, [(0, "#a8b8ec"), (1, "#7284c4")]), line=EL, lw=7); c.save(); c.translate(sg * 22, 4); c.scale(.86, .86); ear_path(c, sg, big, fl); c.restore(); c.set_source(vgrad(c, -240, 260, [(0, "#ffd0e0"), (1, "#ff9abf")])); c.fill()
        if blood > 0:
            k = 1.0 if big else .72; h = 1.0 if big else .82
            for j, P in enumerate(VES):
                Q = [(sg * (105 + u * 330 * k * fl), v * h) for u, v in P]; (x0, y0), (x1, y1), (x2, y2) = Q; c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x0, y0); c.curve_to(x1, y1, x1, y1, x2, y2); c.set_source_rgba(*lerp("#ff2d4e", "#3a8aff", cool), .9 * blood); c.set_line_width(13 if j < 4 else 8); c.stroke()
                for i in range(3): q = (t * .5 + i / 3 + j * .13) % 1; bx = (1 - q) ** 3 * x0 + 3 * q * (1 - q) * x1 + q ** 3 * x2; by = (1 - q) ** 3 * y0 + 3 * q * (1 - q) * y1 + q ** 3 * y2; col(c, "#ffffff", .95 * blood); c.arc(bx, by, 7, 0, TAU); c.fill()
            c.set_line_cap(cairo.LINE_CAP_BUTT)
    g = cairo.RadialGradient(-40, -90, 12, 0, 0, 190); g.add_color_stop_rgb(0, *shade(cc, 1.5)); g.add_color_stop_rgb(1, *hx(cc)); ell(c, 0, -20, 158, 172); fill_outline(c, g, line=EL, lw=7)
    for sg in (-1, 1): glow(c, sg * 98, 40, 46, "#ff6f9a", .6)
    op = max(talk, .5 if mood == "happy" else 0)
    if op > .05: c.save(); c.translate(0, 78); c.scale(1, .5 + .6 * op); c.arc(0, 0, 82, 0, math.pi); c.close_path(); c.restore(); fill_outline(c, hx("#8a1a3a"), line=EL, lw=5)
    for sg in (-1, 1): c.move_to(sg * 52, 74); c.curve_to(sg * 60, 140, sg * 96, 150, sg * 116, 118); c.curve_to(sg * 102, 116, sg * 94, 100, sg * 92, 70); c.close_path(); fill_outline(c, hx("#fffbea"), line=EL, lw=4)
    sw = 26 * math.sin(t * 2 + seed); c.move_to(-52, 10); c.curve_to(-56, 120, -50 + sw * .4, 200, -36 + sw, 262); c.curve_to(-26 + sw, 292, 26 + sw, 292, 34 + sw, 262); c.curve_to(48 + sw * .4, 200, 56, 120, 52, 10); c.close_path(); gt = cairo.LinearGradient(0, 10, 0, 75); gt.add_color_stop_rgba(0, *shade(cc, 1.12), 0); gt.add_color_stop_rgba(1, *shade(cc, 1.12), 1); c.set_source(gt); c.fill()
    c.set_source_rgba(*EL, .85); c.set_line_width(6); [(c.move_to(sg * 54, 40), c.curve_to(sg * 56, 120, sg * 50 + sw * .4, 200, sg * 35 + sw, 262), c.stroke()) for sg in (-1, 1)]; c.move_to(-35 + sw, 262); c.curve_to(-26 + sw, 292, 26 + sw, 292, 35 + sw, 262); c.stroke()
    c.set_source_rgba(*EL, .35); c.set_line_width(5); [(c.move_to(-44 + sw * q * .5, 60 + 170 * q), c.curve_to(-15 + sw * q * .5, 72 + 170 * q, 15 + sw * q * .5, 72 + 170 * q, 44 + sw * q * .5, 60 + 170 * q), c.stroke()) for q in (.1, .35, .6, .85)]
    bl = (int(t * 10 + seed * 9) % 43) in (0, 1); [eye(c, sg * 78, -38, 1.75, 0, bl, iris="#4a3a9a") for sg in (-1, 1)]
    c.set_source_rgb(.22, .16, .35); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):
        if mood == "sad": c.move_to(sg * 52, -106); c.line_to(sg * 104, -90)
        else: c.arc(sg * 78, -72, 34, math.pi * 1.25, math.pi * 1.75)
        c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    if sweat: [(col(c, "#5ac8ff", 1 - q), ell(c, dx, -150 + 190 * q, 11, 17), c.fill()) for dx, q in ((dx, (t * .7 + i * .31) % 1) for i, dx in enumerate((-130, 128, -60, 62)))]
    c.restore()

def savanna_static(c):
    c.set_source(vgrad(c, 0, 760, [(0, "#ff9a3a"), (.5, "#ffc85a"), (1, "#fff0a8")])); c.paint(); c.set_source(vgrad(c, 690, H, [(0, "#f0c84a"), (1, "#c88a2a")]))
    c.move_to(0, 740); c.curve_to(600, 680, 1300, 780, W, 720); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.fill()
    for x, y, s in ((560, 740, .9), (1400, 745, 1.0), (1010, 725, .5)):   # flat-topped trees
        c.set_source_rgb(*hx("#7a4a2a")); c.set_line_width(22 * s); c.move_to(x, y); c.curve_to(x, y - 90 * s, x - 20 * s, y - 130 * s, x - 60 * s, y - 200 * s); c.move_to(x, y - 80 * s); c.line_to(x + 60 * s, y - 200 * s); c.stroke()
        for dx, dy, rx, cc in ((0, -215, 170, "#4a9a3a"), (-50, -240, 100, "#6fc04a"), (60, -238, 90, "#8ad85a")): ell(c, x + dx * s, y + dy * s, rx * s, 38 * s); col(c, cc); c.fill()
    rnd = random.Random(2); c.set_line_width(6)
    for _ in range(90): x, y = rnd.uniform(380, 1540), rnd.uniform(790, 1080); col(c, ("#ffe27a", "#a8842a", "#e8b03a")[_ % 3], .8); c.move_to(x, y); c.line_to(x + rnd.uniform(-14, 14), y - rnd.uniform(25, 48)); c.stroke()

def savanna(c, t, sn=True):
    c.set_source_surface(cached("ear_sav", savanna_static)); c.paint(); sun(c, 1330, 190, 80, t) if sn else None; light_shafts(c, t, (420, 800, 1150), width=140, slant=240, a=.12); motes(c, t, 24, seed=6, area=(380, 0, 1540, H))

def wind(c, t, x, y, sg):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(10)
    for i in range(4): q = (t * 1.1 + i * .27) % 1; xx = x + sg * 110 * q; yy = y + (i - 1.5) * 85; c.set_source_rgba(.75, .97, 1, .95 * math.sin(math.pi * q)); c.move_to(xx, yy); c.curve_to(xx + sg * 30, yy - 24, xx + sg * 55, yy + 24, xx + sg * 90, yy); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu"); gb = lambda x, y, r, **kw: gubbu(c, x, y, r, t, **{"hat": False, "talk": g, **kw})
    if scene == "pop_intro":
        party_bg(c, t, [(0, "#ff5d9f"), (.6, "#ff9a5a"), (1, "#ffd23f")]); table(c); flying(c, t, 1180, 690, n=9, spread=300, h=560); popcorn_tub(c, 1180, 990, 1.15, t); gb(700, 480, 185, look=1); kernel(c, 640, 930, .5, t); lbl(c, "?", 940, 200, 180); return
    if scene == "pop_kernel":
        party_bg(c, t, [(0, "#2a5ac8"), (.6, "#5ab8e8"), (1, "#a8f0d8")]); q = ease((lt - d * .35) / .5); z = 1.9; kernel(c, 960, 480, z, t, mood="smile") if q < .5 else kernel(c, 960, 480, z, t, cut=True, drop=ease((q - .5) * 2)); gb(600, 190, 100, look=1)
        if q >= .5: lbl(c, LB["water"], 960, 900, 88, (.7, .95, 1), maxw=1000); sparkles(c, 960, 480, t, n=8, spread=330)
        return
    if scene == "pop_steam":
        party_bg(c, t, [(0, "#5a1f8a"), (.6, "#d83a5a"), (1, "#ff9a2a")]); fire(c, 830, 1030, 1.35, t); fire(c, 1090, 1030, 1.35, t + 1); q = ease((lt - d * .2) / (d * .25)); sh = 6 * q * math.sin(t * 45); kernel(c, 960 + sh, 470, 1.8 + .1 * q * math.sin(t * 9), t, cut=True, drop=1 - q, steam=q, heat=.3 + .7 * q)
        if q > .5: lbl(c, LB["steam"], 1290, 170, 100, (1, 1, 1), maxw=500)
        gb(600, 190, 100, look=1); return
    if scene == "pop_burst":
        party_bg(c, t, [(0, "#ff3d6e"), (.6, "#ff8a2a"), (1, "#ffe05a")]); tp = d * .6; b = lt - tp
        if b < 0:
            sh = 10 * math.sin(t * 60); z = 1.75 + .35 * max(0, lt / tp) ** 3; kernel(c, 960 + sh, 520, z, t, heat=.6 + .4 * lt / tp, mood="oh"); c.set_source_rgb(*LN); c.set_line_width(8); q = lt / tp
            if q > .4: c.move_to(890, 520 - 130 * z); [c.line_to(890 + 26 * i, 520 - 130 * z + (14 if i % 2 else 58) + 12 * i) for i in range(1, 1 + int((q - .4) * 10))]; c.stroke()
            lbl(c, LB["shell"], 960, 930, 84, maxw=900)
        else:
            q = min(1, b / .25); c.save(); c.translate(960, 520); c.rotate(t * .3)
            for i in range(18): c.rotate(TAU / 18); c.move_to(0, -34); c.line_to(1000 * q, -95 * q); c.line_to(1000 * q, 95 * q); c.line_to(0, 34); c.close_path(); c.set_source_rgba(1, 1, .75, .38 if i % 2 else 0); c.fill()
            c.restore(); popped(c, 960, 520, 1.9 * q * (1 + .1 * math.sin(b * 12) * math.exp(-b * 3)), t); c.save(); c.translate(960, 930); z = q * (1 + .06 * math.sin(t * 9)); c.scale(z, z); lbl(c, LB["pop"], 0, 0, 200, maxw=900); c.restore(); confetti(c, t, T + tp, 960, 520, seed=k)
        gb(600, 190, 95, look=1); return
    if scene == "pop_fluff":
        c.set_source(vgrad(c, 0, H, [(0, "#3a9aff"), (1, "#d0f6ff")])); c.paint(); [cloud(c, 420 + (i * 330 + t * 18) % 1250, 150 + 240 * (i % 4), .8 + .2 * (i % 2)) for i in range(5)]; light_shafts(c, t, (420, 800, 1150), width=140, slant=240, a=.15); q = ease(lt / (d * .55)); popped(c, 960, 540 + 16 * math.sin(t * 2), .7 + 1.5 * q, t); sparkles(c, 960, 540, t, n=14, spread=440, seed=8); gb(600, 200, 105, look=1); return
    if scene == "pop_safe":
        party_bg(c, t, [(0, "#8a4ad8"), (.6, "#ff7ab0"), (1, "#ffd28a")]); ROBES.setdefault("mama", "#ff8a1f"); from tenali_chor import wife; wife(c, 640, 1010, 1.1, t, mood="happy", face=1); kid(c, 1290, 1040, 1.0, t, mood="happy", face=-1); table(c); flying(c, t, 965, 690, n=7, spread=170, h=480, seed=6); popcorn_tub(c, 965, 1020, 1.0, t); gb(960, 170, 105, mood="happy"); hearts(c, 960, 420, t, n=6); return
    # ---------- ears ----------
    if scene == "ear_intro": savanna(c, t, False); ele_face(c, 1000, 640, 1.0, t, flap=.6); gb(660, 210, 135, look=1); lbl(c, "?", 1200, 210, 180); return
    if scene == "ear_hot": savanna(c, t); glow(c, 1330, 190, 620, "#ff5a1f", .4); elephant(c, 890, 960, 1.38, t, mood="sad", trunk="down"); [(col(c, "#5ac8ff", 1 - q), ell(c, x, 330 + 170 * q, 11, 17), c.fill()) for x, q in ((x, (t * .7 + i * .33) % 1) for i, x in enumerate((960, 1330, 1080)))]; lbl(c, LB["hot"], 850, 210, 110, (1, .35, .2), maxw=700); gb(600, 420, 95, look=1); return
    if scene == "ear_blood": grad_bg(c, t, [(0, "#3a1f8a"), (.6, "#a83a8a"), (1, "#ff8a6a")]); ele_face(c, 960, 540, 1.06, t, blood=ease((lt - .6) / 1), mood="smile"); lbl(c, LB["warm"], 960, 965, 100, (1, .6, .6), maxw=900); gb(960, 172, 78); return
    if scene == "ear_flap":
        q = ease((lt - d * .4) / (d * .35)); grad_bg(c, t, [(0, "#0a6ad8"), (.6, "#2ac0d8"), (1, "#b0f8d0")]); ele_face(c, 960, 540, 1.0, t, flap=1, blood=1, cool=q); [wind(c, t, 960 + sg * 370, 480, sg) for sg in (-1, 1)]; lbl(c, LB["warm"] if q < .5 else LB["ahh"], 960, 965, 100, (1, .6, .6) if q < .5 else (.75, 1, 1), maxw=950); gb(960, 172, 78, mood="happy"); return
    if scene == "ear_hear":
        savanna(c, t, False); elephant(c, 760, 1000, 1.1, t, mood="happy", trunk="down"); elephant(c, 1370, 800, .42, t, face=-1, mood="happy", talk=.5 + .5 * math.sin(t * 6), seed=2, cc="#a8b4e8")
        for i in range(4): q = (t * .55 + i / 4) % 1; c.set_source_rgba(1, 1, 1, .95 * math.sin(math.pi * q)); c.set_line_width(11); c.new_sub_path(); c.arc(1280, 670, 40 + 260 * q, math.pi - .45, math.pi + .45); c.stroke()
        gb(610, 220, 110, look=1); return
    if scene == "ear_big":
        grad_bg(c, t, [(0, "#ff8a3a"), (.5, "#ffc84a"), (1, "#7ad86a")]); q = ease((lt - d * .5) / .5); ele_face(c, 960, 290, .8, t, flap=.4, big=True); lbl(c, LB["africa"], 960, 600, 78, maxw=900)
        if q > .01: c.save(); c.translate(960, 805); c.scale(q, q); ele_face(c, 0, 0, .5, t, flap=.4, big=False, cc="#a8a0d0", seed=3); c.restore(); lbl(c, LB["asia"], 960, 1005, 78, (.8, 1, 1), maxw=900)
        gb(590, 800, 90, look=1); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); gubbu(c, 960, 330, 130, t, mood="happy", hat=False)
        for j, (cc, x) in enumerate((("#3da5ff", 640), ("#ffc23d", 1280))): balloon(c, x, 380 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 640, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
    raise ValueError(scene)
