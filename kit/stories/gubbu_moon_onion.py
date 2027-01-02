# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 470..1440).
# Why the Moon follows us:  mn_intro, mn_near, mn_far, mn_moon, mn_same, mn_trick
# Why onions make us cry:   on_intro, on_cells, on_gas, on_eye, on_tears, on_cold
# Shared: end.  Speakers: gubbu, none.
# Labels: brand, sub, near, far, dist, cells, gas, tears, cold.
# Reusable: car() (child looks out of the window), night_drive() (scrolling trees/hills/road at true-to-life different speeds),
# onion() (whole or cut in half, smiling), gas() (cheeky green puff), big_eye() (open/blinking, red, tears), kitchen().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, lbl, lens, kid, bg_space, earth, beanie
from gubbu_sky_snow import ease, grad_bg, flake
from gubbu_ice_cat import smile, ice_cube
from gubbu_rainbow_sea import drop
from gubbu_kite_penguin import arrow
from gubbu_popcorn_ears import table
from kabootar_chuha import cloud, bush_tree, hearts
from haathi_khargosh import moon_face, night_sky, NTREE
from tenali_chor import wife, _pos

DK = (.1, .08, .3)

# ---------------- moon ----------------
def car(c, x, y, s, t, roll=0.0, wave=False):
    """x, y = road point under the middle; about 560*s wide."""
    c.save(); c.translate(x, y - abs(math.sin(t * 7)) * 5); c.scale(s, s)
    g = cairo.LinearGradient(260, 0, 760, 0); g.add_color_stop_rgba(0, 1, .95, .6, .75); g.add_color_stop_rgba(1, 1, .95, .6, 0); c.set_source(g); c.move_to(265, -125); c.line_to(760, -190); c.line_to(760, 10); c.line_to(265, -85); c.close_path(); c.fill()
    c.move_to(-190, -160); c.curve_to(-170, -290, -130, -310, -60, -312); c.line_to(70, -312); c.curve_to(130, -308, 170, -240, 200, -160); c.close_path(); fill_outline(c, vgrad(c, -312, -160, [(0, "#ffe27a"), (1, "#ffb52e")]), line=DK, lw=6)
    for x0, x1, x2, x3 in ((-162, -130, -14, -14), (14, 14, 90, 158)): c.move_to(x0, -165); c.line_to(x1, -285); c.line_to(x2, -285); c.line_to(x3, -165); c.close_path(); fill_outline(c, vgrad(c, -285, -165, [(0, "#bfeaff"), (1, "#7fc0ff")]), line=DK, lw=5)
    c.save(); c.rectangle(-160, -290, 146, 125); c.clip(); kid(c, -75, 62, .62, 0, mood="happy"); c.restore()
    rrect(c, -275, -170, 550, 120, 50); fill_outline(c, vgrad(c, -170, -50, [(0, "#ff7a9a"), (1, "#e0285a")]), line=DK, lw=6); rrect(c, -230, -150, 300, 16, 8); col(c, "#ffffff", .6); c.fill()
    ell(c, 262, -108, 17, 24); fill_outline(c, hx("#fff6b0"), line=DK, lw=4); rrect(c, 20, -130, 44, 11, 5); col(c, "#fff0f4"); c.fill()
    for wx in (-160, 160):
        c.arc(wx, -48, 52, 0, TAU); fill_outline(c, hx("#2a2448"), line=DK, lw=5); c.save(); c.translate(wx, -48); c.rotate(roll); c.arc(0, 0, 28, 0, TAU); col(c, "#e8ecff"); c.fill(); col(c, "#7a80b8")
        for i in range(5): c.arc(17 * math.cos(i * TAU / 5), 17 * math.sin(i * TAU / 5), 6, 0, TAU); c.fill()
        c.restore()
    c.restore()

def nsky(c): c.set_source(vgrad(c, 0, 760, [(0, "#1a1a6a"), (.5, "#4a38b0"), (1, "#c070e0")])); c.paint()

def night_drive(c, t, v=1.0, hot=""):
    """Near trees race past, mountains creep, the sky stays put. hot = 'near' or 'far' makes that layer glow."""
    c.set_source_surface(cached("mn_sky", nsky)); c.paint(); night_sky(c, t, 480); S = t * v
    for i in range(7):   # mountains
        x = (i * 330 - S * 14) % 2310 - 150; h = 250 + 70 * (i * 7 % 3); c.move_to(x - 260, 740); c.line_to(x - 60, 740 - h * .8); c.line_to(x, 740 - h); c.line_to(x + 80, 740 - h * .7); c.line_to(x + 260, 740); c.close_path(); fill_outline(c, vgrad(c, 740 - h, 740, [(0, "#ffe0ff" if hot == "far" else "#b8a8ff"), (1, "#8a5ae0" if hot == "far" else "#4a3a9a")]), line=(1, .9, .4) if hot == "far" else (.25, .2, .55), lw=8 if hot == "far" else 4)
    c.set_source(vgrad(c, 700, 860, [(0, "#3fa08a"), (1, "#237a6a")])); c.rectangle(0, 715, W, 200); c.fill()
    for i in range(6): bush_tree(c, (i * 400 - S * 150) % 2400 - 200, 770, .7, NTREE)
    c.set_source(vgrad(c, 850, H, [(0, "#5a5490"), (1, "#2f2a5a")])); c.rectangle(0, 850, W, H); c.fill(); col(c, "#ffd23f"); c.rectangle(0, 850, W, 8); c.fill()
    for i in range(9): rrect(c, (i * 260 - S * 620) % 2340 - 200, 990, 130, 16, 8); col(c, "#fff6d8"); c.fill()

def near_trees(c, t, v=1.0, glow_=False, y=870):
    for i in range(4):
        x = (i * 620 - t * v * 760) % 2480 - 250
        if glow_: glow(c, x, y - 330, 330, "#fff08a", .6)
        bush_tree(c, x, y, 1.7, ("#1fae6a", "#3fd07c", "#9af7a0") if glow_ else ("#1f8a7a", "#2fa88a", "#5fd0a0"))

# ---------------- onion ----------------
def opath(c): c.move_to(0, -175); c.curve_to(20, -125, 60, -120, 105, -80); c.curve_to(185, -10, 150, 120, 0, 125); c.curve_to(-150, 120, -185, -10, -105, -80); c.curve_to(-60, -120, -20, -125, 0, -175); c.close_path()
def onion(c, x, y, s, t, cut=False, mood="smile", rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); L = (.38, .06, .28)
    c.set_source_rgb(*hx("#e8c89a")); c.set_line_width(5)
    for i in range(-3, 4): c.move_to(i * 6, 118); c.line_to(i * 13, 150); c.stroke()
    opath(c); g = cairo.RadialGradient(-50, -40, 10, 0, 0, 180); g.add_color_stop_rgb(0, *hx("#ffb8e0")); g.add_color_stop_rgb(.5, *hx("#e0509a")); g.add_color_stop_rgb(1, *hx("#9a2470")); fill_outline(c, g, line=L, lw=6)
    if cut:
        for k, cc in ((.9, "#fff6ff"), (.76, "#f0a0d8"), (.7, "#fff6ff"), (.56, "#f0a0d8"), (.5, "#fffaff"), (.35, "#f4b8e0"), (.3, "#fffaff")): c.save(); c.translate(0, 4); c.scale(k, k); opath(c); c.restore(); col(c, cc); c.fill()
    else:
        c.set_source_rgba(1, .85, .95, .6); c.set_line_width(5)
        for q in (-.75, -.35, .35, .75): c.move_to(0, -140); c.curve_to(q * 150, -90, q * 190, 60, q * 40, 118); c.stroke()
        ell(c, -75, -25, 15, 34); col(c, "#ffffff", .7); c.fill()
    for sg in (-1, 1): glow(c, sg * 62, 32, 26, "#ff4d7a", .6); eye(c, sg * 34, 0, 1.25, 0, (int(t * 10 + x) % 41) in (0, 1), iris="#7a2a8a")
    c.set_source_rgb(*hx("#7a1040")); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood == "oops": ell(c, 0, 52, 12, 15); c.fill()
    else: c.arc(0, 36, 24, .35, math.pi - .35); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.restore()

def gas(c, x, y, r, t, k=0, a=1.0):
    """Cheeky puff of onion gas."""
    x += 12 * math.sin(t * 2 + k); y += 9 * math.cos(t * 2.4 + k); glow(c, x, y, r * 2, "#c8ff5a", .45 * a)
    for grow, cc in ((1.1, "#4a8a1a"), (1, "#c4f56a")):
        for i in range(7): an = i * TAU / 7 + t * .5; c.new_sub_path(); c.arc(x + r * .55 * math.cos(an), y + r * .5 * math.sin(an), r * .5 * grow, 0, TAU)
        col(c, cc, a); c.fill()
    c.arc(x, y, r * .6, 0, TAU); col(c, "#d8ff8a", a); c.fill()
    if a > .4: smile(c, x, y, r * .85, "#2a5a0a")

def big_eye(c, x, y, s, t, red=0.0, tears=0.0, half=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 340, 275); fill_outline(c, vgrad(c, -275, 275, [(0, "#ffd0a8"), (1, "#f0a47a")]), line=(.5, .25, .15), lw=6)
    c.move_to(-240, 20); c.curve_to(-130, -170, 130, -170, 240, 20); c.curve_to(130, 165, -130, 165, -240, 20); c.close_path(); P = c.copy_path(); col(c, "#ffffff"); c.fill()
    c.save(); c.append_path(P); c.clip()
    if red > 0:
        for sg in (-1, 1): glow(c, sg * 240, 20, 170, "#ff3a4a", .6 * red)
        c.set_source_rgba(1, .25, .3, .7 * red); c.set_line_width(4)
        for i in range(8): sg = -1 if i % 2 else 1; yy = -50 + i * 18; c.move_to(sg * 235, 20); c.curve_to(sg * 200, yy, sg * 170, yy + 14, sg * 135, yy); c.stroke()
    lx = 14 * math.sin(t * 1.3); g = cairo.RadialGradient(lx, 10, 20, lx, 0, 105); g.add_color_stop_rgb(0, *hx("#d88a3a")); g.add_color_stop_rgb(1, *hx("#5a2a10")); c.arc(lx, 0, 102, 0, TAU); c.set_source(g); c.fill(); col(c, "#140808"); c.arc(lx, 0, 50, 0, TAU); c.fill(); col(c, "#ffffff"); c.arc(lx - 34, -36, 24, 0, TAU); c.fill(); c.arc(lx + 30, 34, 10, 0, TAU); c.fill()
    if tears: c.set_source_rgba(.35, .75, 1, .6); c.rectangle(-260, 70 + 6 * math.sin(t * 4), 520, 200); c.fill()
    lid = -175 + 150 * half + (200 if (t % 2.6) < .13 else 0); c.rectangle(-260, -200, 520, 200 + lid); col(c, "#f5b088"); c.fill(); c.restore()
    c.append_path(P); c.set_source_rgb(.3, .12, .1); c.set_line_width(9); c.stroke(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(13)
    for i in range(7): a = math.pi * (1.16 + i * .113); c.move_to(215 * math.cos(a), 20 + 148 * math.sin(a)); c.line_to(262 * math.cos(a), 20 + 205 * math.sin(a)); c.stroke()
    c.set_line_width(26); c.move_to(-190, -225 + 15 * red); c.curve_to(-80, -285, 80, -285, 190, -225 + 15 * red); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT); c.restore()

def kitchen_static(c):
    c.set_source(vgrad(c, 0, 880, [(0, "#ffb86a"), (.6, "#ffe0a0"), (1, "#fff4d0")])); c.paint()
    for j in range(5):
        for i in range(17): rrect(c, 384 + i * 70, 560 + j * 66, 62, 58, 8); col(c, ("#8fe6e0", "#ffffff")[(i + j) % 2], .85); c.fill()
    rrect(c, 1010, 110, 380, 300, 20); fill_outline(c, vgrad(c, 110, 410, [(0, "#4fb6ff"), (1, "#d8f6ff")]), line=(.55, .3, .15), lw=18); c.save(); c.rectangle(1019, 119, 362, 282); c.clip(); cloud(c, 1130, 210, .7); ell(c, 1200, 430, 260, 80); col(c, "#7be08a"); c.fill(); c.restore()
def kitchen(c, t):
    c.set_source_surface(cached("on_kit", kitchen_static)); c.paint(); light_shafts(c, t, (1050, 1250), top=110, width=130, slant=-260, a=.16); motes(c, t, 18, seed=7, area=(400, 80, 1520, 860))

def tear_run(c, x, y, s, t, n=4):
    for sg in (-1, 1):
        for i in range(n): q = (t * .8 + i / n + (sg > 0) * .13) % 1; drop(c, x + sg * (34 + 26 * q) * s, y + 130 * q * s, 11 * s, t, face=False, a=1 - q * .5)

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu")
    gb = lambda x, y, r, **kw: gubbu(c, x, y, r, t, talk=g, **{"hat": False, **kw})
    if scene == "mn_intro": night_drive(c, t); moon_face(c, 1200, 260, 125, t); car(c, 960, 965, 1.15, t, t * 9); gb(660, 340, 145, look=1); lbl(c, "?", 950, 200, 180); return
    if scene == "mn_near":
        night_drive(c, t); moon_face(c, 1290, 170, 75, t); near_trees(c, t, 1, True); car(c, 900, 1020, 1.05, t, t * 9); arrow(c, 1330, 690, 1080, 690, 44, "#ffd23f"); lbl(c, LB["near"], 1180, 590, 100); gb(630, 250, 120, look=1); return
    if scene == "mn_far":
        night_drive(c, t, 1, "far"); moon_face(c, 1290, 170, 75, t); car(c, 960, 1000, 1.05, t, t * 9); lbl(c, LB["far"], 1020, 350, 110); gb(630, 260, 120, look=1); return
    if scene == "mn_moon":
        bg_space(c, t); q = ease((lt - .3) / (d * .5)); earth(c, 640, 830, 175, t, spin=.5); c.set_source_rgba(1, .9, .4, .95); c.set_line_width(12); c.set_dash([30, 22]); c.move_to(765, 700); c.line_to(765 + 460 * q, 700 - 420 * q); c.stroke(); c.set_dash([])
        moon_face(c, 1310, 205, 70, t); lbl(c, LB["dist"], 1120, 760, 84, maxw=560) if q > .5 else None; gb(660, 250, 130, look=1); return
    if scene == "mn_same":
        c.set_source_surface(cached("mn_sky", nsky)); c.paint(); night_sky(c, t, 560); c.set_source(vgrad(c, 800, H, [(0, "#4fc08a"), (1, "#237a6a")])); c.rectangle(0, 830, W, H); c.fill()
        q = ease((lt - .4) / (d * .75)); X = 620 + 600 * q; bush_tree(c, 920, 845, 1.35, ("#1fae6a", "#3fd07c", "#9af7a0")); kid(c, X, 1085, .8, t, mood="happy"); mx = X + 130; moon_face(c, mx, 215, 92, t)
        arrow(c, X + 30, 650, mx - 20, 350, 36, "#ffd23f"); dx = 920 - X; sg = 1 if dx > 0 else -1; u = min(1, abs(dx) / 120); arrow(c, X + sg * 75, 860, X + sg * (95 + 110 * u), 860 - 40 * (1 - u), 32, "#8aff7a"); gb(565, 320, 95, look=1); return
    if scene == "mn_trick": night_drive(c, t); j = 18 * math.sin(t * 5); moon_face(c, 1130, 300 + j, 150, t); car(c, 960, 965, 1.15, t, t * 9); hearts(c, 960, 620, t, 7); sparkles(c, 1130, 300, t, n=10, spread=300, seed=4); gb(640, 380, 130, mood="happy", look=1); confetti(c, t, T + .5, 960, 450, seed=k); return
    if scene == "on_intro":
        kitchen(c, t); wife(c, 1190, 1090, 1.4, t, mood="sad", face=-1); yb, hy = _pos(1190, 1090, 1.4, t, True); tear_run(c, 1183, hy + 10, 1.4, t); table(c); onion(c, 810, 850, 1.05, t, cut=True); gb(640, 320, 140, look=1); lbl(c, "?", 880, 190, 170); return
    if scene == "on_cells":
        grad_bg(c, t, [(0, "#ff8ac0"), (1, "#ffe08a")]); q = ease((lt - d * .45) / .7)
        def inner():
            c.set_source_rgb(*hx("#9a2470")); c.paint()
            for j in range(6):
                for i in range(6):
                    x, y = 700 + i * 150 + (j % 2) * 75 - 40, 250 + j * 105; far = (x - 1060) / 400; x += 70 * q * (1 if far > 0 else -1); rrect(c, x - 68, y - 46, 136, 92, 28); fill_outline(c, vgrad(c, y - 46, y + 46, [(0, "#ffe0f4"), (1, "#f59ad0")]), line=(.5, .1, .35), lw=5); c.arc(x + 22, y + 4, 17, 0, TAU); col(c, "#a03ac0"); c.fill()
            if q > 0:
                for i in range(18): z = (t * .7 + i / 18) % 1; a = i * 2.4; col(c, "#eaff7a", q * (1 - z)); c.arc(1060 + math.cos(a) * 260 * z, 500 + math.sin(a) * 260 * z, 15, 0, TAU); c.fill()
        lens(c, 1070, 500, 320, t, inner); onion(c, 640, 860, 1.05, t, cut=True, mood="oops" if q > .3 else "smile"); lbl(c, LB["cells"], 1110, 925, 100, maxw=700); gb(610, 290, 110, look=1); return
    if scene == "on_gas":
        kitchen(c, t); table(c); onion(c, 830, 850, 1.25, t, cut=True, rot=-.12, mood="oops"); onion(c, 1160, 860, 1.2, t, cut=True, rot=.14, mood="oops")
        for i in range(8): q = (t * .28 + i / 8) % 1; gas(c, 990 + (i % 4 - 1.5) * 190 * (.4 + .7 * q), 720 - 600 * q, 62, t, i, min(1, q * 6, (1 - q) * 4))
        lbl(c, LB["gas"], 1300, 590, 120); gb(590, 420, 110, look=1); return
    if scene == "on_eye":
        grad_bg(c, t, [(0, "#7a5cff"), (1, "#ff9ad0")]); q = ease(lt / 1.5); big_eye(c, 1080, 430, 1.05, t, red=q, half=.35 * q)
        for i in range(6): z = (t * .3 + i / 6) % 1; gas(c, 560 + 400 * z + (i % 3) * 120, 980 - 440 * z + (i % 2) * 40, 58, t, i, min(1, z * 5, (1 - z) * 3))
        gb(1290, 890, 115, look=-1); return
    if scene == "on_tears":
        grad_bg(c, t, [(0, "#2f9aff"), (1, "#b8f4ff")]); big_eye(c, 1085, 370, .98, t, red=max(0, .8 - p * 1.2), tears=1)
        for i in range(8): z = (t * .5 + i / 8) % 1; x = 850 + (i * 3 % 8) * 57; drop(c, x, 520 + 520 * z, 34, t, face=i % 2 == 0, a=min(1, (1 - z) * 4, z * 8))
        for i in range(4): z = (t * .3 + i / 4) % 1; gas(c, 770 - 190 * z + (i % 2) * 30, 560 + 500 * z, 46, t, i, min(1, (1 - z) * 2)) if i < 3 else None
        lbl(c, LB["tears"], 1320, 850, 110); gb(590, 290, 105, mood="happy", look=1); return
    if scene == "on_cold":
        kitchen(c, t); wife(c, 1230, 1090, 1.35, t, mood="happy", face=-1); table(c); glow(c, 810, 820, 260, "#bfeaff", .8); onion(c, 810, 820, 1.1, t); beanie(c, 810, 705, 165, "#3da5ff")
        for i, (x, r) in enumerate(((640, 40), (985, 42), (700, 32))): ice_cube(c, x, 935 if i < 2 else 985, r, t, .1 * i, face=False)
        for i in range(9): q = (t * .2 + i / 9) % 1; flake(c, 610 + i * 52, 480 + 420 * q, 22, t + i, seed=i)
        lbl(c, LB["cold"], 870, 500, 92, maxw=560); gb(630, 300, 115, mood="happy", look=1); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); cloud(c, 560, 940, 1.1, .8); cloud(c, 1370, 950, 1.1, .8); gubbu(c, 960, 330, 130, t, mood="happy", hat=False)
        for j, (cc, x) in enumerate((("#3da5ff", 640), ("#ffc23d", 1280))): balloon(c, x, 380 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 640, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
    raise ValueError(scene)
