# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 420..1500).
# How fish breathe:            fs_intro, fs_lungs, fs_mix, fs_gulp, fs_gill, fs_dolphin
# Why birds migrate in winter: bd_intro, bd_cold, bd_fly, bd_him, bd_way, bd_home
# Shared: end.  Speakers: gubbu, none.  Labels: brand, sub, lungs, gills, oxy, mig, him, home.
# Reusable: big_fish() (open mouth, see-through gill), oxy() (smiling O2), dolphin(), goose() (flying, flaps),
# goose_swim(), flock() (V shape), bg_lake2(), bg_frozen(), compass().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, sun, lbl, kid, lens, stars, earth
from gubbu_rainbow_sea import under, fish, sea, mountains
from gubbu_sky_snow import ease, grad_bg
from kabootar_chuha import cloud, hills, flowers, bush_tree
from haathi_khargosh import palm, lotus

DK = (.12, .12, .3)

# ---------------- fish ----------------
def oxy(c, x, y, r, t, k=0, a=1.0, face=True):
    """Two joined red balls = one oxygen molecule."""
    c.save(); c.translate(x, y); c.rotate(.35 * math.sin(t * 1.6 + k))
    glow(c, 0, 0, r * 2.6, "#ffd0a0", .45 * a)
    for sg in (-1, 1):
        g = cairo.RadialGradient(sg * r * .75 - r * .3, -r * .35, r * .1, sg * r * .75, 0, r); g.add_color_stop_rgba(0, 1, .85, .75, a); g.add_color_stop_rgba(1, 1, .28, .25, a); c.arc(sg * r * .75, 0, r, 0, TAU); c.set_source(g); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .9 * a); c.set_line_width(max(2, r * .1)); c.stroke()
    if face and r > 18:
        for sg in (-1, 1): col(c, "#4a0f20", a); ell(c, sg * r * .55, -r * .1, r * .13, r * .19); c.fill()
        c.set_source_rgba(*hx("#4a0f20"), a); c.set_line_width(r * .1); c.arc(0, r * .15, r * .3, .4, math.pi - .4); c.stroke()
    c.restore()

def big_fish(c, x, y, s, t, face=1, open_=0.0, gill=0.0, cc="#ff8a1f"):
    """Cute large fish; open_ = mouth 0..1, gill = 0..1 glow and movement of the gill cover."""
    c.save(); c.translate(x, y + 10 * math.sin(t * 1.8)); c.scale(s * face, s); c.set_line_join(cairo.LINE_JOIN_ROUND); w = 24 * math.sin(t * 4)
    c.move_to(-190, 0); c.curve_to(-250, -40, -300, -120 + w, -350, -130 + w); c.curve_to(-320, -50 + w * .5, -320, 50 + w * .5, -350, 130 + w); c.curve_to(-300, 120 + w, -250, 40, -190, 0); c.close_path(); fill_outline(c, vgrad(c, -130, 130, [(0, "#ffc23d"), (1, "#ff5d3d")]), line=DK, lw=6)
    c.move_to(-110, -115); c.curve_to(-70, -215, 40, -225, 90, -120); c.close_path(); fill_outline(c, vgrad(c, -210, -110, [(0, "#ffc23d"), (1, "#ff6f3d")]), line=DK, lw=6)
    c.move_to(-60, 120); c.curve_to(-70, 185, -20, 200, 10, 130); c.close_path(); fill_outline(c, hx("#ff7a3d"), line=DK, lw=6)
    m = 34 * open_
    c.move_to(-215, 0); c.curve_to(-150, -140, 60, -185, 175, -80); c.curve_to(205, -52, 222, -30 - m, 232, -6 - m); c.line_to(196, 16); c.line_to(226, 38 + m); c.curve_to(150, 170, -130, 150, -215, 0); c.close_path(); fill_outline(c, vgrad(c, -150, 150, [(0, "#ffd84a"), (.5, cc), (1, "#ff6a2a")]), line=DK, lw=6)
    if open_ > .05: c.move_to(230, -4 - m); c.line_to(170, 14); c.line_to(224, 36 + m); c.close_path(); col(c, "#8a1a3a"); c.fill()
    c.save(); ell(c, -40, 0, 180, 130); c.clip(); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(20)
    for dx in (-150, -95, -40): c.arc(dx - 70, 0, 120, -.8, .8); c.stroke()
    c.restore()
    # gill: red combs under a curved cover
    if gill > 0: glow(c, 45, 5, 110, "#ff4d6d", .5 * gill * (.8 + .2 * math.sin(t * 6)))
    for i in range(3 if gill > 0 else 1): c.set_source_rgb(*hx("#e0204a" if gill > 0 else "#b8501a")); c.set_line_width(12 if gill > 0 else 8); c.set_line_cap(cairo.LINE_CAP_ROUND); c.arc(95 - i * 20, 5, 80, math.pi - .72, math.pi + .72); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.save(); c.translate(-40, 45); c.rotate(.25 * math.sin(t * 4)); c.move_to(0, -18); c.curve_to(-50, -30, -95, 5, -90, 40); c.curve_to(-50, 45, -20, 35, 0, 18); c.close_path(); fill_outline(c, hx("#ffc23d"), line=DK, lw=5); c.restore()
    glow(c, 130, 45, 36, "#ff3d6d", .6); eye(c, 118, -42, 2.0, 1, (int(t * 10) % 41) in (0, 1), iris="#1f5aa8"); c.restore()

def lungs(c, x, y, s, t):
    q = 1 + .06 * math.sin(t * 3); c.save(); c.translate(x, y); c.scale(s, s); glow(c, 0, 20, 150, "#ffd0e0", .6); c.set_source_rgb(*hx("#ffffff")); c.set_line_width(24); c.move_to(0, -95); c.line_to(0, -30); c.stroke()
    for sg in (-1, 1): c.save(); c.scale(sg * q, q); c.move_to(12, -40); c.curve_to(60, -85, 105, 0, 100, 70); c.curve_to(95, 105, 30, 85, 14, 55); c.close_path(); fill_outline(c, vgrad(c, -60, 90, [(0, "#ffb0c8"), (1, "#ff5d8f")]), line=(.6, .1, .3), lw=5); c.restore()
    c.restore()

def dolphin(c, x, y, s, t, rot=0.0, face=1):
    c.save(); c.translate(x, y); c.scale(s * face, s); c.rotate(rot); c.set_line_join(cairo.LINE_JOIN_ROUND); g = vgrad(c, -110, 100, [(0, "#4a8ae8"), (.55, "#7ab8ff"), (1, "#d8efff")])
    c.move_to(-225, 40); c.curve_to(-275, 10, -320, 20, -345, 60); c.curve_to(-300, 60, -290, 75, -300, 125); c.curve_to(-255, 115, -225, 80, -215, 55); c.close_path(); fill_outline(c, hx("#4a8ae8"), line=DK, lw=6)
    c.move_to(-40, -95); c.curve_to(-50, -160, -90, -185, -120, -190); c.curve_to(-110, -150, -120, -110, -110, -72); c.close_path(); fill_outline(c, hx("#4a8ae8"), line=DK, lw=6)
    c.move_to(-240, 45); c.curve_to(-160, -70, -40, -115, 70, -100); c.curve_to(140, -90, 165, -55, 180, -32); c.curve_to(215, -30, 250, -22, 252, -6); c.curve_to(250, 14, 210, 16, 172, 18); c.curve_to(120, 85, -60, 95, -240, 45); c.close_path(); fill_outline(c, g, line=DK, lw=6)
    c.move_to(172, 14); c.curve_to(110, 75, -40, 84, -170, 55); c.curve_to(-60, 50, 60, 40, 172, 14); c.close_path(); col(c, "#ffffff", .9); c.fill()
    c.move_to(20, 45); c.curve_to(0, 100, -40, 130, -75, 132); c.curve_to(-70, 100, -60, 70, -40, 45); c.close_path(); fill_outline(c, hx("#4a8ae8"), line=DK, lw=6)
    ell(c, 30, -96, 17, 6); col(c, "#1f3a7a"); c.fill(); eye(c, 108, -38, 1.25, 1, (int(t * 10) % 43) in (0, 1), iris="#1f3a7a"); glow(c, 92, 8, 26, "#ff6f9a", .7); c.set_source_rgb(*hx("#1f3a7a")); c.set_line_width(5); c.move_to(238, 0); c.curve_to(200, 4, 160, 14, 138, -2); c.stroke(); c.restore()

# ---------------- birds ----------------
def goose_head(c, hx_, hy, t, k=0):
    """Bar-headed goose head: white with two dark bars at the back."""
    ell(c, hx_, hy, 40, 34); fill_outline(c, hx("#ffffff"), line=DK, lw=5); c.set_source_rgb(*hx("#2a2440")); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.arc(hx_, hy, 31, math.pi * 1.02, math.pi * 1.4); c.stroke(); c.arc(hx_ - 2, hy + 14, 31, math.pi * 1.0, math.pi * 1.28); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.move_to(hx_ + 30, hy - 13); c.curve_to(hx_ + 60, hy - 10, hx_ + 78, hy, hx_ + 80, hy + 8); c.curve_to(hx_ + 60, hy + 16, hx_ + 40, hy + 16, hx_ + 28, hy + 14); c.close_path(); fill_outline(c, vgrad(c, hy - 13, hy + 16, [(0, "#ffc23d"), (1, "#ff8a1f")]), line=DK, lw=4)
    eye(c, hx_ + 10, hy - 6, .72, 1, (int(t * 10 + k * 7) % 41) in (0, 1)); glow(c, hx_ + 8, hy + 17, 13, "#ff5d7a", .6)

def goose(c, x, y, s, t, face=1, k=0, rot=0.0):
    """Flying goose, wings flapping. About 420*s long."""
    f = math.sin(t * 6 + k * 1.3); c.save(); c.translate(x, y - 10 * s * f); c.scale(face * s, s); c.rotate(rot); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def wing(dx, cc, sg):
        tip = -190 * f - 20; c.move_to(-60 + dx, -18); c.curve_to(-70 + dx, tip * .7, -110 + dx, tip, -150 + dx, tip * 1.05); c.curve_to(-70 + dx, tip * 1.02, 45 + dx, tip * .5, 62 + dx, -14); c.close_path(); fill_outline(c, cc, line=DK, lw=5)
        c.move_to(-150 + dx, tip * 1.05); c.curve_to(-128 + dx, tip * 1.03, -108 + dx, tip * .98, -88 + dx, tip * .9); c.line_to(-104 + dx, tip * .8); c.close_path(); col(c, "#3a3458"); c.fill()
    wing(26, hx("#8a90b8"), 1)
    c.move_to(-120, -14); c.line_to(-195, -30); c.line_to(-180, 0); c.line_to(-195, 22); c.line_to(-115, 20); c.close_path(); fill_outline(c, hx("#ffffff"), line=DK, lw=5)
    for w, src in ((44, DK), (34, hx("#e8ecff"))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(70, -2); c.curve_to(120, -8, 140, -24, 170, -30); c.stroke()
    ell(c, -20, 0, 125, 48); fill_outline(c, vgrad(c, -48, 48, [(0, "#c8d0f0"), (1, "#ffffff")]), line=DK, lw=5); wing(0, vgrad(c, -200, 180, [(0, "#dfe6ff"), (1, "#9aa4d0")]), -1)
    goose_head(c, 188, -36, t, k); c.restore()

def goose_swim(c, x, y, s, t, face=1, k=0, ice=False):
    """Goose on water, or standing on ice/ground at y with ice=True."""
    y += 5 * math.sin(t * 2 + k) if not ice else -52 * s; c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if ice:
        ell(c, -10, 54, 120, 14); c.set_source_rgba(.2, .3, .6, .25); c.fill(); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for lx in (-30, 25):
            for w, src in ((18, DK), (10, hx("#ff9a2f"))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(lx, 10); c.line_to(lx, 50); c.line_to(lx + 26, 52); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.save(); c.rectangle(-300, -400, 600, 400 if not ice else 440); c.clip()
    for w, src in ((52, DK), (42, hx("#e8ecff"))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(65, -30); c.curve_to(120, -80, 70, -130, 88, -190); c.stroke()
    c.move_to(-160, -92); c.curve_to(-110, -80, -40, -92, 40, -82); c.curve_to(120, -72, 130, 0, 90, 30); c.line_to(-90, 30); c.curve_to(-130, 0, -140, -50, -160, -92); c.close_path(); fill_outline(c, vgrad(c, -95, 20, [(0, "#d8deff"), (1, "#ffffff")]), line=DK, lw=5)
    c.move_to(-130, -72); c.curve_to(-70, -88, 20, -84, 50, -48); c.curve_to(20, -14, -70, -18, -130, -72); c.close_path(); fill_outline(c, vgrad(c, -85, -15, [(0, "#b8c0e8"), (1, "#8a94c4")]), line=DK, lw=5)
    c.restore(); goose_head(c, 94, -205, t, k)
    for i in range(0 if ice else 2): q = (t * .5 + i / 2 + k * .2) % 1; c.set_source_rgba(1, 1, 1, .7 * (1 - q)); c.set_line_width(5); ell(c, -10, 2, 115 + 60 * q, 8 + 14 * q); c.stroke()
    c.restore()

def flock(c, x, y, s, t, face=1, n=3, dx=175, dy=95):
    """V-shaped flock, leader at (x, y)."""
    for i in range(n, 0, -1):
        for sg in (-1, 1): goose(c, x - face * i * dx * s / .5, y + sg * i * dy * s / .5, s * (1 - .05 * i), t, face, k=i * 2 + sg)
    goose(c, x, y, s * 1.12, t, face)

def lake2(frozen):
    def f(c):
        c.set_source(vgrad(c, 0, 620, [(0, "#6a8ae0"), (.7, "#cfe0ff"), (1, "#ffffff")] if frozen else [(0, "#3a9aff"), (.6, "#ffc8b0"), (1, "#ffeab0")])); c.paint()
        hills(c, 510, ("#dfe9ff", "#b8ccf5") if frozen else ("#a0e4b4", "#70d08c"))
        for i in range(8):
            x = 330 + i * 180
            if frozen:
                for j in range(3): w = 78 - j * 18; yy = 600 - j * 55; c.move_to(x - w, yy); c.line_to(x, yy - 95); c.line_to(x + w, yy); c.close_path(); fill_outline(c, vgrad(c, yy - 95, yy, [(0, "#ffffff"), (1, "#5a9ac0")]), line=(.3, .4, .6), lw=3)
            else: bush_tree(c, x, 610, .7 + .15 * (i % 3))
        c.set_source(vgrad(c, 600, H, [(0, "#eaf6ff"), (.4, "#b0d8f8"), (1, "#7ab0e8")] if frozen else [(0, "#ffd8a8"), (.25, "#6fd0f5"), (1, "#1f6ac8")])); c.rectangle(0, 600, W, H); c.fill()
        if frozen:
            c.set_source_rgba(1, 1, 1, .9); c.set_line_width(5); rnd = random.Random(3)
            for i in range(16):
                x, y = rnd.uniform(380, 1540), rnd.uniform(650, 1050); c.move_to(x, y)
                for _ in range(3): x += rnd.uniform(-80, 90); y += rnd.uniform(-18, 26); c.line_to(x, y)
                c.stroke()
        else:
            for x, y, s, cc in ((520, 690, .7, "#ff7ab8"), (1420, 700, .8, "#ffffff"), (1000, 1010, 1.0, "#ff7ab8")): lotus(c, x, y, s, cc)
    return f

def bg_lake2(c, t):
    c.set_source_surface(cached("fb_lake", lake2(False))); c.paint(); c.set_line_width(5)
    for r in range(8):
        y = 640 + r * 55; c.set_source_rgba(1, 1, 1, .35)
        for x in range(200, 1700, 240): xx = x + (t * 24 + r * 90) % 240; c.move_to(xx, y); c.curve_to(xx + 28, y - 8, xx + 60, y + 8, xx + 90, y); c.stroke()
    motes(c, t, 20, seed=6, area=(380, 100, 1540, 900))

def snow(c, t, n=70, seed=2):
    rnd = random.Random(seed)
    for i in range(n): r = rnd.uniform(4, 11); c.set_source_rgba(1, 1, 1, .9); c.arc(rnd.uniform(380, 1540) + 30 * math.sin(t + i), (rnd.uniform(0, H) + t * (60 + 9 * r)) % H, r, 0, TAU); c.fill()

def bg_frozen(c, t): c.set_source_surface(cached("fb_ice", lake2(True))); c.paint()

def sky(c, t, seed=1):
    c.set_source(vgrad(c, 0, H, [(0, "#2f86ff"), (.6, "#8fd8ff"), (1, "#ffe8b8")])); c.paint(); rnd = random.Random(seed)
    for i in range(7): s = rnd.uniform(.7, 1.5); cloud(c, 1750 - (rnd.uniform(0, 1700) + t * 90 * s) % 1700, rnd.uniform(80, 1000), s, .85)

def compass(c, x, y, r, t):
    glow(c, x, y, r * 1.8, "#ffe58a", .5); c.arc(x, y, r, 0, TAU); fill_outline(c, hx("#fffbe8"), line=(.75, .5, .1), lw=r * .14)
    for i in range(8): a = i * TAU / 8; c.set_source_rgb(*hx("#8a6a3a")); c.set_line_width(5); c.move_to(x + r * .72 * math.cos(a), y + r * .72 * math.sin(a)); c.line_to(x + r * .86 * math.cos(a), y + r * .86 * math.sin(a)); c.stroke()
    c.save(); c.translate(x, y); c.rotate(.25 * math.sin(t * 3) * math.exp(-.2 * (t % 6)))
    for sg, cc in ((-1, "#ff2d4e"), (1, "#3d7aff")): c.move_to(-r * .16, 0); c.line_to(0, sg * r * .68); c.line_to(r * .16, 0); c.close_path(); col(c, cc); c.fill()
    c.arc(0, 0, r * .09, 0, TAU); col(c, "#ffd23f"); c.fill(); c.restore()

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu")
    gb = lambda x, y, r, **kw: gubbu(c, x, y, r, t, talk=g, **{"hat": scene.startswith("bd"), **kw})
    if scene == "fs_intro":
        under(c, t); big_fish(c, 1040, 720, 1.05, t, face=-1); gb(680, 330, 150, look=1); lbl(c, "?", 1150, 330, 190)
        for i, (x, cc) in enumerate(((520, "#3dd6ff"), (1400, "#b07bff"))): fish(c, x + 40 * math.sin(t * .7 + i), 950 - i * 30, .8, t, cc, face=1 - 2 * i, k=i)
        return
    if scene == "fs_lungs":
        c.set_source(vgrad(c, 0, H, [(0, "#ffd86a"), (1, "#ff9a8a")])); c.paint(); c.save(); c.rectangle(960, 0, W, H); c.clip(); under(c, t); c.restore(); c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.move_to(960, 0); c.line_to(960, H); c.stroke()
        kid(c, 690, 1010, 1.25, t, mood="happy", face=1); lens(c, 690, 815, 150, t, lambda: (c.set_source_rgb(*hx("#fff0f6")), c.paint(), lungs(c, 690, 820, 1.15, t))); lbl(c, LB["lungs"], 690, 330, 84, maxw=480)
        big_fish(c, 1235, 640, .74, t, gill=1, open_=.3 + .3 * math.sin(t * 4)); lbl(c, LB["gills"], 1225, 330, 84, maxw=480); gb(960, 170, 92); return
    if scene == "fs_mix":
        under(c, t)
        def inner():
            c.set_source(vgrad(c, 100, 900, [(0, "#8fecff"), (1, "#2a7ae0")])); c.paint(); rnd = random.Random(6)
            for i in range(50): x, y = 960 + rnd.uniform(-420, 420) + 14 * math.sin(t * 1.5 + i), 500 + rnd.uniform(-400, 400) + 14 * math.cos(t * 1.2 + i); c.set_source_rgba(1, 1, 1, .45); c.arc(x, y, rnd.uniform(8, 17), 0, TAU); c.fill()
            for i, (dx, dy) in enumerate(((-210, -150), (60, -230), (230, -60), (-60, 20), (-240, 130), (130, 190), (-40, 270))): oxy(c, 960 + dx + 22 * math.sin(t + i * 2), 490 + dy + 22 * math.cos(t * .9 + i), 48 * ease((lt - .25 * i) / .5) + 1, t, i)
        lens(c, 960, 490, 390, t, inner); lbl(c, LB["oxy"], 920, 975, 92); gb(1370, 880, 90, look=-1); return
    if scene in ("fs_gulp",):
        under(c, t); big_fish(c, 930, 570, 1.12, t, open_=.55 + .45 * math.sin(t * 4), gill=.8)
        for i in range(16):  # water drawn in to the mouth
            q = (t * .5 + i / 16) % 1; sp = (i % 5 - 2) * 75 * (1 - q); x, y = 1520 - 335 * q, 588 + sp
            if i % 3 == 0: oxy(c, x, y, 21, t, i, a=min(1, 4 * (1 - q)))
            else: c.set_source_rgba(.85, .97, 1, .9 * min(1, 4 * (1 - q))); c.arc(x, y, 12, 0, TAU); c.fill()
        for i in range(7):  # and on towards the gills
            q = (t * .6 + i / 7) % 1; c.set_source_rgba(1, 1, 1, .9 * math.sin(q * math.pi)); c.arc(1165 - 165 * q, 612 + 9 * math.sin(q * 6 + i), 10, 0, TAU); c.fill()
        gb(610, 210, 110, look=1); lbl(c, LB["gills"], 960, 910, 92); return
    if scene == "fs_gill":
        under(c, t)
        def inner():
            c.set_source(vgrad(c, 100, 880, [(0, "#7adcff"), (1, "#2a6ad0")])); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for j in range(4):  # feathery gill combs
                y = 250 + j * 165; pts = [(620 + i * 28, y + 24 * math.sin(i / 4 + j + t * 1.4)) for i in range(29)]
                for px, py in pts:
                    for sg in (-1, 1): c.set_source_rgb(*hx("#ff6f8a")); c.set_line_width(13); c.move_to(px, py); c.line_to(px - 12, py + sg * 44); c.stroke()
                c.set_source_rgb(*hx("#d81a48")); c.set_line_width(24); c.move_to(*pts[0]); [c.line_to(*q_) for q_ in pts[1:]]; c.stroke()
            c.set_line_cap(cairo.LINE_CAP_BUTT)
            for i in range(24):  # water streams through to the left
                q = (t * .3 + i / 24) % 1; c.set_source_rgba(.9, 1, 1, .9); c.arc(1380 - 840 * q, 332 + (i % 3) * 165 + 14 * math.sin(q * 14 + i), 11, 0, TAU); c.fill()
            for i in range(9):  # oxygen moves with it, then hops into the comb
                q = (t * .28 + i / 9) % 1; m = ease((q - .35) / .3); y0 = 332 + (i % 3) * 165; oxy(c, 1340 - 560 * min(q, .62), y0 - 78 * m, 30 * (1 - .45 * m), t, i, a=1 if q < .72 else max(0, 1 - (q - .72) / .15))
        lens(c, 960, 490, 390, t, inner); lbl(c, LB["oxy"], 920, 975, 92); gb(1370, 880, 90, look=-1, mood="happy"); return
    if scene == "fs_dolphin":
        c.set_source(vgrad(c, 0, 760, [(0, "#2f8fff"), (1, "#ffe6b8")])); c.paint(); sun(c, 1360, 190, 75, t); cloud(c, 620, 170, 1.0); cloud(c, 1080, 110, .7)
        q = (lt / 2.6) % 1; x = 640 + 640 * q; y = 900 - 1500 * q * (1 - q); ang = math.atan2(-1500 * (1 - 2 * q), 640) * .75; dolphin(c, x, y, 1.15, t, rot=ang)
        for i in range(6): v = (t * .9 + i / 6) % 1; bx, by = x + 40 * math.sin(ang) + 30, y - 125 * math.cos(ang); c.set_source_rgba(1, 1, 1, .8 * (1 - v)); c.arc(bx - 40 * v + 14 * math.sin(i * 2), by - 120 * v, 8 + 20 * v, 0, TAU); c.fill()
        sea(c, 830, t, 18); gb(600, 420, 105, look=1, mood="happy"); return
    if scene == "bd_intro":
        bg_lake2(c, t); gb(700, 330, 145, look=1); lbl(c, "?", 1270, 300, 180)
        for i, (x, y, s, f) in enumerate(((1290, 760, .85, -1), (610, 790, .85, 1), (960, 960, 1.15, 1))): goose_swim(c, x + 25 * math.sin(t * .5 + i), y, s, t, f, i)
        return
    if scene == "bd_cold":
        bg_frozen(c, t); shv = 3 * math.sin(t * 45)
        for i, (x, f) in enumerate(((720, 1), (1210, -1))): goose_swim(c, x + shv, 900 + 20 * i, 1.15, t, f, i, ice=True)
        snow(c, t); gb(960, 330, 145); return
    if scene == "bd_fly":
        sky(c, t); sun(c, 1360, 200, 75, t); flock(c, 1180 + 20 * math.sin(t), 500, .6, t, n=2, dx=185, dy=108); gb(560, 500, 90, look=1); lbl(c, LB["mig"], 960, 930, 120, maxw=1000); sparkles(c, 960, 930, t, n=6, spread=420); return
    if scene == "bd_him":
        c.set_source(vgrad(c, 0, H, [(0, "#3a5ae0"), (.6, "#a8c8ff"), (1, "#ffe0c8")])); c.paint(); mountains(c, 1080); lbl(c, LB["him"], 960, 930, 104, maxw=1000); 
        for i in range(4): cloud(c, 1700 - (i * 430 + t * 60) % 1500, 720 + 50 * (i % 2), 1.1, .7)
        flock(c, 1080 + 160 * p, 330 - 40 * p, .5, t, n=2, dx=165, dy=92); gb(540, 330, 80, look=1); snow(c, t, 25, 5); return
    if scene == "bd_way":
        c.set_source(vgrad(c, 0, H, [(0, "#141052"), (.5, "#5a3ab8"), (1, "#ff9a8a")])); c.paint(); stars(c, t, 60, y1=600); q = [ease((lt - d * v) / .5) for v in (.12, .32, .55)]
        for (x, y), v, i in (((600, 330), q[0], 0), ((960, 240), q[1], 1), ((1320, 330), q[2], 2)):
            if v <= 0: continue
            c.save(); c.translate(x, y); c.scale(max(.02, v), max(.02, v))
            if i == 0: sun(c, 0, 0, 88, t)
            elif i == 1:
                for j, (dx, dy, r) in enumerate(((0, 0, 82), (-85, 62, 42), (88, 55, 48))): star4(c, dx, dy, r * (.9 + .1 * math.sin(t * 4 + j)))
            else: compass(c, 0, 0, 112, t)
            c.restore()
        goose(c, 1040, 660, 1.0, t); gb(590, 860, 110, look=1); return
    if scene == "bd_home":
        sky(c, t, 3); sun(c, 510, 290, 66, t); hills(c, 800, ("#8fe0a0", "#5cc874")); c.save(); c.rectangle(0, 900, W, H); c.clip(); flowers(c, 910, 1070, 80, seed=5); c.restore()
        flock(c, 760, 500, .56, t, face=-1, n=2, dx=185, dy=95); gb(1345, 780, 115, look=-1, mood="happy"); lbl(c, LB["home"], 960, 150, 100, maxw=1000); confetti(c, t, T + .5, 960, 420, seed=k); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); cloud(c, 560, 940, 1.1, .8); cloud(c, 1370, 950, 1.1, .8); gubbu(c, 960, 330, 130, t, mood="happy", hat=False)
        for j, (cc, x) in enumerate((("#3da5ff", 640), ("#ffc23d", 1280))): balloon(c, x, 380 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 640, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
    raise ValueError(scene)
