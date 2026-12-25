# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 420..1500).
# How fog forms:            fog_intro, fog_vapour, fog_night, fog_drops, fog_float, fog_cloud, fog_sun
# Why camels have a hump:   cam_intro, cam_fat, cam_energy, cam_shrink, cam_drink, cam_sand, cam_ship
# Shared: end.  Speakers: gubbu, none.  Labels: brand, sub, vapour, cool, drops, cloud, water, fat, energy, litres.
# Reusable: camel() (hump size, neck up or drinking, walking), bg_desert(), bg_winter_village(), fog().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, sun, lbl, kid, lens, stars
from gubbu_rainbow_sea import drop, dark_cloud
from gubbu_sky_snow import ease, grad_bg
from kabootar_chuha import cloud, hills, flowers, bush_tree
from nandi_vishal import hut
from haathi_khargosh import palm, water_ell, dust
from birbal_kuan import cross

# ---------------- fog ----------------
def village(night):
    def f(c):
        c.set_source(vgrad(c, 0, 760, [(0, "#141052"), (.6, "#3a3a9e"), (1, "#8a6fce")] if night else [(0, "#4fa8ff"), (.6, "#ffd0b8"), (1, "#ffe9b0")])); c.paint()
        hills(c, 580, ("#4a4aa8", "#37508e") if night else ("#a0dcb0", "#74c890")); tc = ("#1f5a6a", "#2a7070", "#3a8a80") if night else ("#2f9a5c", "#3fb56c", "#6fd88f")
        for x, s in ((470, 1.0), (1010, .8), (1480, 1.1)): bush_tree(c, x, 760, s, tc)
        hut(c, 720, 800, .95, *(("#c8a0c8", "#8a5aa0") if night else ())); hut(c, 1260, 790, .85, *(("#a8a0d8", "#6a5ab0") if night else ("#ffc2b0", "#c9742c")))
        c.set_source(vgrad(c, 780, H, [(0, "#3f7a88"), (1, "#1f3f5a")] if night else [(0, "#9be07a"), (1, "#3f9a45")])); c.rectangle(0, 795, W, H); c.fill()
        if not night: flowers(c, 830, 1060, 60, seed=3)
    return f

def bg_winter_village(c, t, night=0.0):
    c.set_source_surface(cached("fc_day", village(False))); c.paint()
    if night > 0: c.set_source_surface(cached("fc_night", village(True))); c.paint_with_alpha(night)

def fog(c, t, a, y0=420, y1=1000, n=16, seed=4):
    """Soft drifting banks of fog, strength a 0..1."""
    if a <= 0: return
    c.set_source_rgba(.95, .97, 1, .32 * a); c.paint(); rnd = random.Random(seed)
    for i in range(n):
        x = 300 + (rnd.uniform(0, 1500) + t * (18 + 14 * (i % 3))) % 1500; y = y0 + (y1 - y0) * i / n; r = rnd.uniform(200, 320)
        c.save(); c.translate(x, y); c.scale(1.5, .5); glow(c, 0, 0, r, "#ffffff", .8 * a); c.restore()

def droplet(c, x, y, r, a=1.0):
    g = cairo.RadialGradient(x - r * .3, y - r * .4, r * .1, x, y, r); g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, .25, .65, 1, a); c.set_source(g); c.arc(x, y, r, 0, TAU); c.fill()

# ---------------- camel ----------------
def camel(c, x, y, s, t, face=1, hump=1.0, neck="up", talk=0.0, mood="smile", walk=0.0, saddle=False, cc="#f0b060"):
    """Side-on camel standing at (x, y). hump 0.2..1, neck 'up' or 'drink' (or a 0..1 mix), walk = leg swing."""
    dk = "#c07a34"; line = hx("#5a2e12"); nq = {"up": 0.0, "drink": 1.0}.get(neck, neck); sw = lambda ph: walk * 26 * math.sin(t * 5 + ph)
    c.save(); c.translate(x, y); ell(c, 20, 4, 230 * s, 26 * s); c.set_source_rgba(.3, .1, 0, .25); c.fill(); c.scale(s * face, s); by = -4 * abs(math.sin(t * 5)) * walk + 3 * math.sin(t * 2)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def leg(lx, ph, cl):
        f = lx + sw(ph)
        for w, q in ((10, line), (0, cl)):
            c.set_source_rgb(*q); c.set_line_width(44 + w); c.move_to(lx, -210 + by); c.line_to(lx + sw(ph) * .3, -120); c.stroke(); c.set_line_width(28 + w); c.move_to(lx + sw(ph) * .3, -120); c.line_to(f, -18); c.stroke()
            c.arc(lx + sw(ph) * .3, -118, 20 + w / 2, 0, TAU); c.fill(); ell(c, f + 8, -13, 34 + w / 2, 14 + w / 2); c.fill()
    leg(-75, 2, shade(cc, .78)); leg(135, 5, shade(cc, .78))
    c.set_line_width(12); c.set_source_rgb(*hx(dk)); c.move_to(-172, -290 + by); c.curve_to(-215, -260, -205 + 14 * math.sin(t * 3), -200, -212 + 20 * math.sin(t * 3), -165); c.stroke(); col(c, "#7a4218"); ell(c, -212 + 20 * math.sin(t * 3), -155, 13, 24); c.fill()
    # neck end = head centre
    hx0, hy0 = 292 + 40 * nq, (-505 + by) * (1 - nq) + -95 * nq
    def neckpath(): c.move_to(125, -285 + by); c.curve_to(235, -200 + by - 40 * nq, 225 + 60 * nq, -330 + 60 * nq, hx0 - 18, hy0 + 10)
    neckpath(); c.set_source_rgb(*line); c.set_line_width(92); c.stroke()
    # body with hump
    hh = 175 * hump
    c.move_to(-178, -270 + by); c.curve_to(-185, -350 + by, -120, -355 + by, -85, -355 + by); c.curve_to(-50, -360 + by, -45, -355 - hh + by, 5, -355 - hh + by); c.curve_to(55, -355 - hh + by, 60, -360 + by, 95, -350 + by)
    c.curve_to(170, -345 + by, 190, -290 + by, 178, -250 + by); c.curve_to(160, -170 + by, 60, -165 + by, 0, -170 + by); c.curve_to(-80, -165 + by, -170, -170 + by, -178, -270 + by); c.close_path()
    fill_outline(c, vgrad(c, -530, -165, [(0, "#ffd894"), (.5, cc), (1, "#d8903f")]), line=line, lw=6)
    neckpath(); c.set_source_rgb(*hx(cc)); c.set_line_width(80); c.stroke()
    if hump > .5:  # woolly tuft on the hump
        col(c, dk, .85)
        for i in range(5): c.move_to(-28 + i * 14, -345 - hh + abs(i - 2) * 7 + by); c.line_to(-20 + i * 14, -372 - hh + abs(i - 2) * 7 + by); c.line_to(-10 + i * 14, -345 - hh + abs(i - 2) * 7 + by); c.fill()
    leg(-128, 0, hx(cc)); leg(88, 3, hx(cc)); ell(c, -118, -235 + by, 52, 50); col(c, cc); c.fill(); ell(c, 95, -235 + by, 48, 48); c.fill()
    if saddle:
        c.move_to(-112, -345 + by); c.curve_to(-60, -372 + by, -58, -355 - hh * .7 + by, -36, -345 - hh * .85 + by); c.curve_to(0, -330 - hh * .85 + by, 20, -330 - hh * .85 + by, 46, -345 - hh * .85 + by); c.curve_to(66, -355 - hh * .7 + by, 66, -372 + by, 112, -342 + by); c.line_to(100, -215 + by); c.line_to(-102, -215 + by); c.close_path(); fill_outline(c, vgrad(c, -480, -215, [(0, "#ff5d9a"), (1, "#c01f6a")]), line=line, lw=5)
        for i in range(8): col(c, ("#ffd23f", "#3dd6ff")[i % 2]); c.arc(-88 + i * 25, -240 + by, 9, 0, TAU); c.fill(); col(c, "#ffd23f"); c.move_to(-95 + i * 25, -213 + by); c.line_to(-81 + i * 25, -213 + by); c.line_to(-88 + i * 25, -188 + by); c.fill()
        c.set_source_rgb(*hx("#ffd23f")); c.set_line_width(8); c.move_to(-100, -262 + by); c.line_to(103, -262 + by); c.stroke()
    # head
    c.translate(hx0, hy0); c.rotate(.55 * nq)
    ell(c, -52, -52, 15, 28); fill_outline(c, hx(dk), line=line, lw=5)
    ell(c, 58, 24, 66, 44); fill_outline(c, vgrad(c, -20, 68, [(0, "#ffe2ac"), (1, "#f0b872")]), line=line, lw=6)
    ell(c, 0, 0, 76, 70); fill_outline(c, vgrad(c, -70, 70, [(0, "#ffd894"), (1, cc)]), line=line, lw=6); ell(c, 50, 24, 52, 38); c.set_source(vgrad(c, -20, 68, [(0, "#ffe2ac"), (1, "#f0b872")])); c.fill()
    col(c, dk)
    for i in range(4): ell(c, -34 + i * 20, -68 + abs(i - 1.5) * 3, 16, 17); c.fill()
    blink = (int(t * 10) % 43) in (0, 1); eye(c, 8, -16, 1.35, 1, blink, iris="#6a3a18")
    c.set_source_rgb(*hx("#3a1a08")); c.set_line_width(6)
    for i in range(4): a = -2.6 + i * .5; c.move_to(8 + 30 * math.cos(a), -13 + 32 * math.sin(a)); c.line_to(8 + 47 * math.cos(a - .12), -13 + 50 * math.sin(a - .12)); c.stroke()
    ell(c, -22, 30, 17, 12); col(c, "#ff8a6a", .55); c.fill(); col(c, "#7a4218"); ell(c, 100, 8, 9, 6); c.fill()
    if talk > .05: ell(c, 68, 46, 20, 6 + 14 * talk); col(c, "#7a1630"); c.fill()
    elif mood == "happy": c.arc(66, 34, 24, .1, math.pi - .1); c.close_path(); col(c, "#7a1630"); c.fill()
    else: c.set_source_rgb(*hx("#7a3a18")); c.set_line_width(6); c.arc(70, 26, 28, .4, math.pi - .5); c.stroke()
    c.restore()

def desert_static(c):
    c.set_source(vgrad(c, 0, 760, [(0, "#2f9aff"), (.6, "#a0e0ff"), (1, "#ffe6b0")])); c.paint(); glow(c, 1350, 170, 480, "#fff3a8", .7)
    # sandstone fort far away
    col(c, "#e8a86a"); c.rectangle(520, 610, 330, 130); c.fill()
    for x, h in ((520, 90), (610, 130), (740, 130), (850, 90)): c.rectangle(x - 26, 640 - h, 52, h + 60); c.fill(); c.arc(x, 640 - h, 26, math.pi, 0); c.fill()
    col(c, "#a8603a", .7)
    for x in (560, 670, 700, 795): rrect(c, x, 650, 18, 34, 9); c.fill()
    for y, amp, a, b, ph in ((700, 50, "#ffd98a", "#f5b858", 0), (770, 40, "#ffcf78", "#eda548", 2.1), (850, 26, "#ffdc90", "#e89a3c", 4.0)):
        c.set_source(vgrad(c, y - amp, H, [(0, a), (1, b)])); c.move_to(0, H)
        for x in range(0, W + 40, 40): c.line_to(x, y - amp * math.sin(x / 300 + ph) - 12 * math.sin(x / 110 + ph))
        c.line_to(W, H); c.close_path(); c.fill()
    c.set_source_rgba(.85, .5, .15, .3); c.set_line_width(5)
    for j in range(6): y = 900 + j * 32; c.move_to(300, y); [c.line_to(x, y + 7 * math.sin(x / 55 + j * 1.7)) for x in range(300, 1650, 15)]; c.stroke()

def bg_desert(c, t):
    c.set_source_surface(cached("fc_desert", desert_static)); c.paint(); sun(c, 1370, 170, 68, t); motes(c, t, 22, seed=5, area=(380, 100, 1540, 950))

def cactus(c, x, y, s):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, cc in ((8, "#145a3a"), (0, "#3fb56c")):
        c.set_source_rgb(*hx(cc)); c.set_line_width(46 * s + w); c.move_to(x, y); c.line_to(x, y - 170 * s); c.stroke(); c.set_line_width(28 * s + w); c.move_to(x, y - 70 * s); c.line_to(x + 60 * s, y - 80 * s); c.line_to(x + 60 * s, y - 130 * s); c.move_to(x, y - 90 * s); c.line_to(x - 55 * s, y - 100 * s); c.line_to(x - 55 * s, y - 145 * s); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT); col(c, "#ff5d9a")
    for k in range(5): c.arc(x + 13 * s * math.cos(k * TAU / 5), y - 196 * s + 13 * s * math.sin(k * TAU / 5), 10 * s, 0, TAU); c.fill()

def energy(c, x, y, r, t):
    glow(c, x, y, r * 2, "#fff07a", .6); c.save(); c.translate(x, y); c.rotate(.12 * math.sin(t * 4)); c.scale(r / 50, r / 50)
    for i, q in enumerate(((14, -50), (-30, 8), (-4, 8), (-14, 50), (30, -10), (4, -10))): (c.move_to if i == 0 else c.line_to)(*q)
    c.close_path(); fill_outline(c, vgrad(c, -50, 50, [(0, "#fff6a0"), (1, "#ffb01f")]), line=(.7, .35, 0), lw=4); c.restore()

def shrub(c, x, y, s):
    for i in range(9): a = math.pi * (1.08 + .105 * i); c.set_source_rgb(*hx(("#2f9a5c", "#5cd07f")[i % 2])); c.set_line_width(13 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x, y); c.line_to(x + 95 * s * math.cos(a), y + 105 * s * math.sin(a)); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu"); wh = (1, 1, 1)
    gb = lambda x, y, r, **kw: gubbu(c, x, y, r, t, talk=g, **{"hat": scene.startswith("fog"), **kw})
    if scene == "fog_intro":
        bg_winter_village(c, t); sun(c, 1370, 200, 60, t); fog(c, t, .85, 480); kid(c, 1330, 1040, .85, t, mood="neutral", face=-1); fog(c, t + 9, .4, 850, 1080, 6, 8); gb(900, 500, 185, look=1); lbl(c, "?", 1330, 440, 160); return
    if scene == "fog_vapour":
        bg_winter_village(c, t); sun(c, 1370, 190, 70, t); rnd = random.Random(7)
        water_ell(c, 960, 980, 430, 70, "#8fe4ff", "#2f8fe8", "#6fc05a")
        for i in range(46):  # invisible vapour rising
            q = (t * .16 + rnd.random()) % 1; x = 960 + rnd.uniform(-430, 430) + 26 * math.sin(t * 1.3 + i); y = 960 - 780 * q; r = rnd.uniform(9, 17)
            c.arc(x, y, r, 0, TAU); c.set_source_rgba(1, 1, 1, .3 * math.sin(q * math.pi)); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .95 * math.sin(q * math.pi)); c.set_line_width(3); c.set_dash([7, 5]); c.stroke(); c.set_dash([])
        gb(960, 480, 150); lbl(c, LB["vapour"], 960, 150, 88, maxw=1000); return
    if scene == "fog_night":
        n = ease(lt / 1.6); bg_winter_village(c, t, n); stars(c, t, int(50 * n), y1=420); glow(c, 1340, 190, 260, "#cfe0ff", .5 * n); col(c, "#fff8de", n); c.arc(1340, 190, 75, 0, TAU); c.fill()
        for i in range(7):  # cold spreading along the ground
            x = 480 + i * 160; y = 930 + 16 * math.sin(t * 2 + i); glow(c, x, y, 130, "#8fe8ff", .5 * n)
            c.save(); c.translate(x, y); c.rotate(t * .4 + i); c.set_source_rgba(1, 1, 1, n); c.set_line_width(7)
            for j in range(3): c.rotate(math.pi / 3); c.move_to(-32, 0); c.line_to(32, 0); c.stroke()
            c.restore()
        # thermometer
        x, y0, y1 = 580, 230, 560; rrect(c, x - 34, y0 - 30, 68, y1 - y0 + 60, 34); fill_outline(c, hx("#ffffff"), line=(.2, .2, .5), lw=5); lv = y0 + 20 + (y1 - y0 - 60) * ease(lt / (d * .8)); cc = "#3d8bff" if n > .5 else "#ff4d6d"; rrect(c, x - 13, lv, 26, y1 - lv, 12); col(c, cc); c.fill(); c.arc(x, y1 + 20, 46, 0, TAU); fill_outline(c, hx(cc), line=(.2, .2, .5), lw=5)
        gb(980, 480, 155); lbl(c, LB["cool"], 960, 800, 92, (.7, .95, 1), 1000); return
    if scene == "fog_drops":
        grad_bg(c, t, [(0, "#2a2a90"), (1, "#5aa8f0")])
        def inner():
            c.set_source(vgrad(c, 130, 850, [(0, "#4a6ad8"), (1, "#a8d8ff")])); c.paint(); q = ease((lt - d * .3) / (d * .4)); rnd = random.Random(3)
            for i in range(60):
                hx_, hy_ = 740 + (i % 4) * 150, 310 + (i // 4 % 3) * 175; x = (960 + rnd.uniform(-330, 330)) * (1 - q) + hx_ * q + 10 * math.sin(t * 3 + i); y = (480 + rnd.uniform(-330, 330)) * (1 - q) + hy_ * q
                c.set_source_rgba(1, 1, 1, .9 * (1 - q)); c.arc(x, y, 10, 0, TAU); c.fill()
            if q > .3:
                for i in range(12): drop(c, 740 + (i % 4) * 150 + 10 * math.sin(t * 2 + i), 310 + (i // 4) * 175 + 10 * math.cos(t * 1.6 + i), 46 * (q - .3) / .7, t)
        lens(c, 960, 480, 370, t, inner); lbl(c, LB["drops"], 880, 965, 76, maxw=1000); gb(1345, 880, 85, look=-1); return
    if scene == "fog_float":
        bg_winter_village(c, t); fog(c, t, .75 * ease(p * 2), 450); rnd = random.Random(12)
        for i in range(60): droplet(c, 400 + (rnd.uniform(0, 1120) + t * 26) % 1120, rnd.uniform(130, 1000) + 22 * math.sin(t * 1.2 + i), rnd.uniform(6, 14), .95)
        for i, (x, y) in enumerate(((560, 300), (1380, 330), (620, 820), (1330, 800))): drop(c, x + 24 * math.sin(t + i), y + 26 * math.sin(t * 1.4 + i * 2), 62, t)
        gb(960, 540, 165, mood="happy"); return
    if scene == "fog_cloud":
        bg_winter_village(c, t); q = ease(lt / (d * .6)); y = 200 + 620 * q
        for i, (dx, s) in enumerate(((-330, 2.0), (330, 2.1), (0, 2.7))): cloud(c, 960 + dx + 14 * math.sin(t + i), y + 40 * (i < 2), s, .88)
        for sg in (-1, 1): eye(c, 960 + sg * 62, y - 30, 2.0, 0, (int(t * 10) % 41) in (0, 1), iris="#3a5ab8"); glow(c, 960 + sg * 130, y + 30, 45, "#ff8ab0", .6)
        c.set_source_rgb(*hx("#3a4a8a")); c.set_line_width(9); c.arc(960, y + 25, 38, .4, math.pi - .4); c.stroke(); gb(1330, 400, 115, mood="happy", look=-1); lbl(c, LB["cloud"], 860, 130, 84, maxw=1000); sparkles(c, 960, y - 120, t, n=8, spread=420); return
    if scene == "fog_sun":
        bg_winter_village(c, t); q = ease(lt / (d * .75)); sun(c, 960, 520 - 290 * q, 110, t); light_shafts(c, t, (560, 800, 1040, 1260), top=0, bottom=H, width=130, slant=0, rgbh="#fff1a8", a=.22 * q); fog(c, t, .95 * (1 - q), 430); rnd = random.Random(2)
        for i in range(22): v = (t * .3 + rnd.random()) % 1; droplet(c, 450 + rnd.uniform(0, 1020), 950 - 500 * v, 11 * (1 - v) + 2, .8 * (1 - v) * (1 - q * .7))
        kid(c, 640, 1040, .9, t, mood="happy", face=1); gb(1280, 640, 145, mood="happy", look=-1)
        if q >= 1: confetti(c, t, T + d * .75, 960, 420, seed=k)
        return
    if scene == "cam_intro":
        bg_desert(c, t); palm(c, 470, 870, 1.0); camel(c, 900, 990, 1.12, t, walk=.25); gb(620, 370, 125, look=1); q = .5 + .5 * math.sin(t * 4); c.set_source_rgba(1, .3, .5, .6 + .4 * q); c.set_line_width(12); c.set_dash([28, 16]); ell(c, 906, 505, 130 + 8 * q, 125 + 8 * q); c.stroke(); c.set_dash([]); lbl(c, "?", 1010, 270, 170); return
    if scene == "cam_fat":
        bg_desert(c, t); camel(c, 900, 990, .9, t); a, b = ease(lt / .5), ease((lt - d * .52) / .5)
        for x, q, i in ((640, a, 0), (1110, b, 1)):
            if q <= 0: continue
            c.save(); c.translate(x, 260); c.scale(max(.02, q), max(.02, q)); glow(c, 0, 0, 240, "#ffffff", .5); c.arc(0, 0, 150, 0, TAU); fill_outline(c, vgrad(c, -150, 150, [(0, "#eaf8ff"), (1, "#a8dcff")] if i == 0 else [(0, "#fff6d0"), (1, "#ffd07a")]), line=(1, .8, .2), lw=10)
            if i == 0: drop(c, 0, 15, 62, t)
            else:
                for j, (dx, dy, r) in enumerate(((-42, 28, 44), (42, 28, 44), (0, -34, 48))): c.arc(dx, dy, r, 0, TAU); fill_outline(c, vgrad(c, dy - r, dy + r, [(0, "#fffbe0"), (1, "#ffc860")]), line=(.8, .5, .1), lw=4)
            c.restore()
        if a >= 1: lbl(c, LB["water"], 640, 445, 66)
        if lt > 1.5: cross(c, 640, 260, 85)
        if b >= 1: lbl(c, LB["fat"], 1110, 445, 66); sparkles(c, 1110, 230, t, n=6, spread=170)
        gb(570, 850, 100, look=1); return
    if scene == "cam_energy":
        bg_desert(c, t); cactus(c, 1440, 900, .9); camel(c, 860, 990, 1.12, t, walk=1, hump=1 - .25 * p, mood="happy"); dust(c, 700, 985, t, 7)
        for i in range(5): q = (t * .45 + i / 5) % 1; a = -2.6 + i * .5; r = 60 + 230 * q; energy(c, 866 + r * math.cos(a), 480 + r * math.sin(a) * .8, 40 * math.sin(q * math.pi) + 4, t + i)
        gb(1370, 640, 105, look=-1); lbl(c, LB["energy"], 960, 130, 92, maxw=1000); return
    if scene == "cam_shrink":
        bg_desert(c, t); q = lt / d; h = 1 - .75 * ease(q / .4) if q < .5 else .25 + .75 * ease((q - .55) / .35); camel(c, 880, 990, 1.12, t, hump=h, mood="smile" if q < .5 else "happy", neck=0.0 if q < .5 else .9 * ease((q - .5) / .12))
        if q >= .45: shrub(c, 1330, 985, 1.0); shrub(c, 1440, 1000, .8)
        x = 1120; dn = q < .5; col(c, "#ff4d6d" if dn else "#2fc46a"); yy = 330 + 14 * math.sin(t * 5); sg = 1 if dn else -1
        for i, v in enumerate(((-26, -90), (26, -90), (26, 10), (66, 10), (0, 85), (-66, 10), (-26, 10))): (c.move_to if i == 0 else c.line_to)(x + v[0], yy + sg * v[1])
        c.close_path(); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.stroke(); gb(560, 400, 115, look=1); return
    if scene == "cam_drink":
        bg_desert(c, t); palm(c, 1470, 800, .95); palm(c, 480, 820, 1.0); water_ell(c, 1240, 1000, 330, 62, "#8fe4ff", "#2f8fe8", "#6fc05a"); camel(c, 800, 990, .9, t, neck="drink", mood="happy")
        for i in range(3): q = (t * .8 + i / 3) % 1; c.set_source_rgba(1, 1, 1, .8 * (1 - q)); c.set_line_width(5); ell(c, 1140, 985, 40 + 150 * q, 8 + 26 * q); c.stroke()
        n = int(100 * ease(lt / (d * .75)))
        for i in range(10):
            if i * 10 < n: x, y = 560 + (i % 5) * 155, 190 + (i // 5) * 130; drop(c, x, y + 5 * math.sin(t * 3 + i), 44, t, face=False)
        lbl(c, LB["litres"].replace("#", str(n)), 870, 440, 92, maxw=1000); gb(1370, 640, 95, look=-1); return
    if scene == "cam_sand":
        c.set_source(vgrad(c, 0, H, [(0, "#ff9a5a"), (1, "#ffd98a")])); c.paint(); rnd = random.Random(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
        def wind():
            r2 = random.Random(6)
            for i in range(60): x = 380 + (r2.uniform(0, 1200) + t * 520) % 1200; y = r2.uniform(60, 1050) + 18 * math.sin(t * 2 + i); c.set_source_rgba(.8, .45, .12, .55); c.set_line_width(r2.uniform(4, 9)); c.move_to(x, y); c.line_to(x + 32, y); c.stroke()
        wind()
        def face():
            c.set_source(vgrad(c, 100, 640, [(0, "#8fd4ff"), (1, "#ffe6b0")])); c.paint(); camel(c, 60, 1620, 2.45, t); wind()
        def foot():
            c.set_source(vgrad(c, 560, 1000, [(0, "#a0e0ff"), (1, "#ffe6b0")])); c.paint(); col(c, "#f5b858"); c.rectangle(900, 880, 700, 300); c.fill(); camel(c, 990, 905, 2.6, t)
        lens(c, 800, 380, 300, t, face); lens(c, 1225, 820, 210, t, foot); gb(600, 860, 105, look=1); return
    if scene == "cam_ship":
        bg_desert(c, t); palm(c, 1450, 850, 1.0); camel(c, 820 + 60 * p, 990, 1.12, t, walk=.8, saddle=True, mood="happy"); dust(c, 700, 985, t, 7); gb(610, 330, 115, mood="happy", look=1); sparkles(c, 960, 300, t, n=10, spread=400); confetti(c, t, T + .3, 960, 380, seed=k); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); cloud(c, 560, 940, 1.1, .8); cloud(c, 1370, 950, 1.1, .8); gubbu(c, 960, 330, 130, t, mood="happy", hat=False)
        for j, (cc, x) in enumerate((("#3da5ff", 640), ("#ffc23d", 1280))): balloon(c, x, 380 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 640, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
    raise ValueError(scene)
