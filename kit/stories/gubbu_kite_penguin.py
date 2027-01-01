# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 470..1440).
# How kites fly:              kt_intro, kt_wind, kt_tilt, kt_string, kt_tail, kt_safe
# Why penguins stay warm:     pg_intro, pg_feather, pg_air, pg_fat, pg_huddle, pg_turn
# Shared: end.  Speakers: gubbu, none.
# Labels: brand, sub, wind, up, string, tail, field, feathers, air, fat, cold, warm.
# Reusable: kite() (smiling diamond patang, optional bow tail), kite_line(), arrow(), gust() (wind puff), pylon(),
# bg_field2(), bg_ice(), feather(), layers() (cut-open penguin coat).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, sun, lbl, lens, kid
from gubbu_sky_snow import ease, grad_bg, flake
from gubbu_fish_birds import snow
from gubbu_rainbow_sea import mountains
from gubbu_ice_cat import penguin, smile
from kabootar_chuha import cloud
from tenali_chor import wife

DK = (.1, .12, .32)

def kite(c, x, y, s, rot, t, a="#ff3d6e", b="#ffd23f", tail=0, seed=0, face=True):
    """Diamond kite, half-width 100*s. tail = number of bows."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if tail:
        pts = [(22 * math.sin(t * 4 - i * .55 + seed) * min(1, i / 4), 118 + i * 15) for i in range(tail * 4 + 1)]
        c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.stroke()
        for i in range(tail):
            px, py = pts[i * 4 + 3]; cc = ("#3de0ff", "#ffd23f", "#8aff7a", "#ff8ad0")[i % 4]
            for sg in (-1, 1): c.move_to(px, py); c.line_to(px + sg * 30, py - 17); c.line_to(px + sg * 30, py + 17); c.close_path(); fill_outline(c, hx(cc), line=DK, lw=3)
    else: c.move_to(0, 95); c.line_to(-30, 150); c.line_to(30, 150); c.close_path(); fill_outline(c, hx(b), line=DK, lw=5)
    V = ((0, -125), (105, -5), (0, 120), (-105, -5))
    for i in range(4): c.move_to(0, -5); c.line_to(*V[i]); c.line_to(*V[(i + 1) % 4]); c.close_path(); col(c, (a, b)[i % 2]); c.fill()
    c.move_to(*V[0]); [c.line_to(*v) for v in V[1:]]; c.close_path(); c.set_source_rgb(*DK); c.set_line_width(6); c.stroke()
    c.set_source_rgba(.4, .2, .1, .8); c.set_line_width(5); c.move_to(0, -125); c.line_to(0, 120); c.move_to(-105, -5); c.curve_to(-50, -45, 50, -45, 105, -5); c.stroke()
    if face: c.arc(0, 0, 52, 0, TAU); fill_outline(c, hx("#fffbe8"), line=DK, lw=4); smile(c, 0, 2, 60)
    c.restore()

def kite_line(c, x0, y0, x1, y1, sag=40):
    for w, cc, al in ((9, "#2a3a8a", .5), (5, "#ffffff", 1)): c.set_source_rgba(*hx(cc), al); c.set_line_width(w); c.move_to(x0, y0); c.curve_to(x0 + (x1 - x0) * .35, y0 + (y1 - y0) * .3 + sag, x0 + (x1 - x0) * .7, y0 + (y1 - y0) * .65 + sag, x1, y1); c.stroke()

def hand(x, y, s, t):
    """Raised right hand of a person() that is talking or waving."""
    a = -1.1 - .25 * math.sin(t * 6); return x + (70 - 118 * math.sin(a)) * s, y - 75 + 5 * math.sin(t * 2.2 + x) + (118 * math.cos(a) - 190) * s

def reel(c, x, y): rrect(c, x - 27, y - 18, 54, 36, 9); fill_outline(c, hx("#ffd23f"), line=DK, lw=4)

def arrow(c, x0, y0, x1, y1, w, cc, q=1.0):
    if q <= .02: return
    x1, y1 = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q; L = math.hypot(x1 - x0, y1 - y0); c.save(); c.translate(x0, y0); c.rotate(math.atan2(y1 - y0, x1 - x0)); h = min(w * 1.5, L)
    c.move_to(0, -w / 2); c.line_to(L - h, -w / 2); c.line_to(L - h, -w * 1.1); c.line_to(L, 0); c.line_to(L - h, w * 1.1); c.line_to(L - h, w / 2); c.line_to(0, w / 2); c.close_path(); fill_outline(c, hx(cc), line=DK, lw=5); c.restore()

def gust(c, x, y, s, t, k=0, l=260, a=1.0):
    """Curly wind streak blowing to the right."""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, cc in ((20, "#4a9ae8"), (12, "#ffffff")):
        c.set_source_rgba(*hx(cc), a * (.5 if w == 20 else .95)); c.set_line_width(w * s); c.move_to(x - l * s, y); c.curve_to(x - l * .6 * s, y - 22 * s, x - l * .3 * s, y + 22 * s, x, y); c.curve_to(x + 62 * s, y - 8 * s, x + 62 * s, y - 74 * s, x + 12 * s, y - 68 * s); c.curve_to(x - 20 * s, y - 62 * s, x - 14 * s, y - 26 * s, x + 12 * s, y - 32 * s); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

def gusts(c, t, ys, v=300, s=.8):
    for i, y in enumerate(ys): x = 380 + (t * v * (1 + .15 * i) + i * 430) % 1350; gust(c, x, y + 10 * math.sin(t * 2 + i), s, t, i, a=min(1, (x - 380) / 200, (1730 - x) / 250))

def field_static(c):
    c.set_source(vgrad(c, 0, 760, [(0, "#2f8fff"), (.6, "#8fdcff"), (1, "#fff3c8")])); c.paint()
    for y, a, b, ph in ((700, "#8ae07a", "#5ac86a", 0), (790, "#5fd060", "#2fa84f", 2), (880, "#7fe05a", "#3fb04a", 4)):
        c.move_to(0, H)
        for x in range(0, W + 30, 30): c.line_to(x, y + 32 * math.sin(x / 210 + ph))
        c.line_to(W, H); c.close_path(); c.set_source(vgrad(c, y - 30, H, [(0, a), (1, b)])); c.fill()
    rnd = random.Random(4)
    for i in range(60):
        x, y = rnd.uniform(380, 1540), rnd.uniform(930, 1070)
        for k in range(5): a = k * TAU / 5; col(c, ("#ff5d8f", "#ffd23f", "#ffffff", "#b07bff")[i % 4]); c.arc(x + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, TAU); c.fill()
        col(c, "#ff9a1f"); c.arc(x, y, 5, 0, TAU); c.fill()

def bg_field2(c, t, sx=1360, sy=140):
    c.set_source_surface(cached("kt_field", field_static)); c.paint()
    if sx: sun(c, sx, sy, 62, t)
    for i, (x, y, s) in enumerate(((560, 150, .8), (1050, 90, .6), (1330, 420, .7))): cloud(c, 400 + (x - 400 + t * 14) % 1200, y, s, .85)

def pylon(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgb(*hx("#4a5480")); c.set_line_width(10)
    c.move_to(-50, 0); c.line_to(-12, -250); c.line_to(12, -250); c.line_to(50, 0)
    for yy in (-210, -150): c.move_to(-85, yy); c.line_to(85, yy)
    for i in range(4): w = 46 - i * 9; y0 = -20 - i * 55; c.move_to(-w, y0); c.line_to(w - 9, y0 - 55); c.move_to(w, y0); c.line_to(-w + 9, y0 - 55)
    c.stroke(); c.set_line_width(4)
    for sg in (-1, 1): c.move_to(sg * 85, -210); c.curve_to(sg * 120, -185, sg * 140, -185, sg * 160, -195); c.stroke()
    c.restore()

# ---------------- penguin ----------------
def ice_static(c):
    c.set_source(vgrad(c, 0, 700, [(0, "#3a5ae8"), (.5, "#8fb8ff"), (1, "#ffd8f0")])); c.paint()
    for x, h, w in ((430, 300, 270), (800, 210, 230), (1180, 330, 300), (1540, 240, 260)):
        c.move_to(x - w, 720); c.line_to(x - w * .3, 720 - h * .75); c.line_to(x, 720 - h); c.line_to(x + w * .4, 720 - h * .6); c.line_to(x + w, 720); c.close_path(); fill_outline(c, vgrad(c, 720 - h, 720, [(0, "#ffffff"), (.5, "#bfe6ff"), (1, "#7fb8f0")]), line=(.3, .45, .8), lw=4)
    c.set_source(vgrad(c, 700, H, [(0, "#f4fbff"), (1, "#a8d0f5")])); c.move_to(0, H)
    for x in range(0, W + 30, 30): c.line_to(x, 712 + 14 * math.sin(x / 170))
    c.line_to(W, H); c.close_path(); c.fill()

def bg_ice(c, t): c.set_source_surface(cached("pg_ice", ice_static)); c.paint()

def feather(c, x, y, l, rot, cc="#3a4a8a"):
    c.save(); c.translate(x, y); c.rotate(rot); c.move_to(0, 0); c.curve_to(-l * .42, l * .3, -l * .34, l * .85, 0, l); c.curve_to(l * .34, l * .85, l * .42, l * .3, 0, 0); c.close_path(); fill_outline(c, vgrad(c, 0, l, [(0, "#7a90e0"), (1, cc)]), line=(.08, .1, .3), lw=4)
    c.set_source_rgba(.85, .92, 1, .8); c.set_line_width(4); c.move_to(0, l * .1); c.line_to(0, l * .88); c.stroke(); c.set_line_width(2.5)
    for j in range(1, 5):
        for sg in (-1, 1): c.move_to(0, l * (.15 + j * .15)); c.line_to(sg * l * .2, l * (.2 + j * .15)); c.stroke()
    c.restore()

def layers(c, t, LB, hot):
    """Cut-open coat, top to bottom: cold outside, feathers, warm air, fat, body. hot = 'air' or 'fat'."""
    c.set_source(vgrad(c, 0, 330, [(0, "#2f5af0"), (1, "#a8d8ff")])); c.paint()
    for i in range(12): x = 480 + (i * 173 + t * 30) % 960; y = (i * 97 + t * 55) % 300; flake(c, x, y, 26, t + i, seed=i)
    c.set_source(vgrad(c, 400, 640, [(0, "#ffb86a"), (1, "#ff7a4a")])); c.rectangle(0, 400, W, 240); c.fill()
    if hot == "air": c.set_source_rgba(1, .95, .6, .25 + .2 * math.sin(t * 4)); c.rectangle(0, 400, W, 240); c.fill()
    rnd = random.Random(3)
    for i in range(16): x = rnd.uniform(470, 1450) + 26 * math.sin(t * 1.3 + i); y = 590 - rnd.uniform(0, 70) + 16 * math.cos(t * 1.7 + i); glow(c, x, y, 46, "#fff3a0", .7); col(c, "#fff6c2"); c.arc(x, y, 14, 0, TAU); c.fill(); smile(c, x, y, 15, "#c24a1a")
    for r in range(3):
        for i in range(22): feather(c, 380 + i * 58 + (r % 2) * 29, 290 + r * 42, 145, .32 + .03 * math.sin(t * 2 + i), ("#26336e", "#31408a", "#3d4ea0")[r])
    rrect(c, 300, 640, 1320, 40, 8); fill_outline(c, hx("#ffb0a0"), line=(.5, .2, .2), lw=4)
    c.set_source(vgrad(c, 680, 900, [(0, "#fff3a8"), (1, "#ffc84a")])); c.rectangle(0, 680, W, 220); c.fill()
    if hot == "fat": c.set_source_rgba(1, 1, .9, .25 + .2 * math.sin(t * 4)); c.rectangle(0, 680, W, 220); c.fill()
    for i in range(20): ell(c, 400 + (i % 10) * 125 + (i // 10) * 60, 738 + (i // 10) * 105, 56, 44); c.set_source_rgba(1, 1, 1, .4); c.fill_preserve(); c.set_source_rgba(.9, .6, .1, .6); c.set_line_width(4); c.stroke()
    c.set_source(vgrad(c, 900, H, [(0, "#ff7a8a"), (1, "#d83a6a")])); c.rectangle(0, 900, W, H); c.fill()

def scarf_penguin(c, x, y, s, t, scarf=False, k=0):
    penguin(c, x, y, s, t + k * .7, wave=False)
    if scarf:
        rrect(c, x - 56 * s, y - 104 * s, 112 * s, 24 * s, 11 * s); fill_outline(c, hx("#ff3d6e"), lw=3); rrect(c, x + 14 * s, y - 92 * s, 26 * s, 62 * s, 8 * s); fill_outline(c, hx("#ffd23f"), lw=3)

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu")
    gb = lambda x, y, r, **kw: gubbu(c, x, y, r, t, talk=g, **{"hat": scene.startswith("pg"), **kw})
    if scene == "kt_intro":
        bg_field2(c, t, 0); X, Y = 1140 + 40 * math.sin(t * 1.1), 400 + 30 * math.sin(t * 1.6); kite_line(c, 960, 1080, X, Y + 20, 20); kite(c, X, Y, 1.9, .12 + .1 * math.sin(t * 1.3), t); gb(650, 430, 150, look=1); lbl(c, "?", 860, 190, 180); return
    if scene == "kt_wind":
        bg_field2(c, t, 0); gusts(c, t, (230, 350, 480, 610, 720), s=1.1); q = ease(lt / 1.6); X, Y = 1000 + 200 * q, 640 - 250 * q + 20 * math.sin(t * 2); kite_line(c, 760, 1080, X, Y, 30); kite(c, X, Y, 1.6, .2 + .1 * math.sin(t * 2), t, "#7a5cff", "#3de0ff"); gb(620, 820, 115, look=1); lbl(c, LB["wind"], 690, 130, 120); return
    if scene == "kt_tilt":
        grad_bg(c, t, [(0, "#2f8fff"), (1, "#c8f4ff")]); cloud(c, 620, 940, 1.2, .7); cloud(c, 1330, 990, 1.1, .7)
        q = ease((lt - .3) / 1.2); up = ease((lt - 1.7) / .9); dy = -50 * up + 8 * math.sin(t * 2)
        for i in range(3):   # air comes in from the left, meets the underside and turns down
            y = 415 + i * 50; xe = 1000 + (y - 440) / .447
            c.set_source_rgba(1, 1, 1, .95); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_dash([48, 34], -t * 170)
            c.move_to(440, y); c.line_to(440 + (xe - 440) * q, y); 
            if q >= 1: c.curve_to(xe + 70, y, xe + 100, y + 60, xe + 130, y + 190)
            c.stroke(); c.set_dash([]); c.set_line_cap(cairo.LINE_CAP_BUTT)
            if q >= 1: arrow(c, xe + 112, y + 150, xe + 150, y + 245, 34, "#3de0ff")
        arrow(c, 1085, 430 + dy, 1085, 170 + dy, 70, "#ffd23f", up)
        c.save(); c.translate(1060, 490 + dy); c.rotate(.42); rrect(c, -270, -19, 540, 38, 16); fill_outline(c, vgrad(c, -19, 19, [(0, "#ff8ab0"), (1, "#e0205a")]), line=DK, lw=7); c.restore()
        lbl(c, LB["wind"], 600, 560, 96)
        if up > .3: lbl(c, LB["up"], 1290, 240, 92)
        gb(640, 180, 105, look=1); return
    if scene == "kt_string":
        bg_field2(c, t, 560, 150); gusts(c, t, (330,), s=.7); X, Y = 1220 + 20 * math.sin(t * 1.5), 290 + 16 * math.sin(t * 2); kid(c, 760, 1060, 1.1, t, talk=.4); hx0, hy0 = hand(760, 1060, 1.1, t); kite_line(c, hx0, hy0, X, Y + 20, 14); kite(c, X, Y, 1.35, .25 + .05 * math.sin(t * 2), t, "#ff7a1f", "#8aff7a")
        reel(c, hx0, hy0); lbl(c, LB["string"], 1230, 650, 100); gb(1300, 880, 105, look=-1); return
    if scene == "kt_tail":
        bg_field2(c, t, 0); X, Y = 1130 + 25 * math.sin(t * 1.3), 290; kite(c, X, Y, 1.55, .1 * math.sin(t * 1.6), t, tail=8); gb(650, 400, 130, look=1); lbl(c, LB["tail"], 850, 780, 110); arrow(c, 960, 745, 1060, 690, 26, "#ffd23f"); return
    if scene == "kt_safe":
        bg_field2(c, t, 0); pts = ((760, 250, "#ff3d6e", "#ffd23f"), (1030, 170, "#7a5cff", "#3de0ff"))
        kid(c, 930, 1050, .85, t, talk=.4); wife(c, 610, 1060, 1.05, t, talk=.4, face=1); h1, h2 = hand(930, 1050, .85, t), hand(610, 1060, 1.05, t); kite_line(c, *h1, 1030 + 15 * math.sin(t * 1.4 + 1), 190, 10); kite_line(c, *h2, 760 + 15 * math.sin(t * 1.4), 270, 10); reel(c, *h1); reel(c, *h2); [kite(c, x + 15 * math.sin(t * 1.4 + i), y + 12 * math.sin(t * 2 + i), .95, .1 * math.sin(t * 1.7 + i), t, a, b) for i, (x, y, a, b) in enumerate(pts)]
        c.arc(1295, 390, 138, 0, TAU); col(c, "#ffffff"); c.fill(); c.save(); c.arc(1295, 390, 138, 0, TAU); c.clip(); pylon(c, 1295, 500, .88); c.restore(); c.arc(1295, 390, 138, 0, TAU); c.move_to(1198, 292); c.line_to(1392, 488); col(c, "#ff2d4e"); c.set_line_width(24); c.stroke()
        gb(1270, 790, 130, mood="happy", look=-1); confetti(c, t, T + .5, 960, 480, seed=k); return
    if scene == "pg_intro":
        bg_ice(c, t); penguin(c, 1110, 960, 2.75, t); snow(c, t, 60); gb(640, 400, 140, look=1); lbl(c, "?", 870, 200, 170); return
    if scene == "pg_feather":
        bg_ice(c, t); snow(c, t, 30); penguin(c, 640, 1010, 1.9, t)
        def inner():
            c.set_source_rgb(*hx("#1f2850")); c.paint()
            for r in range(9):
                for i in range(12): feather(c, 690 + i * 62 + (r % 2) * 31, 70 + r * 72, 140, .06 * math.sin(t * 2 + i + r), ("#2a3878", "#3a4a98")[(i + r) % 2])
        c.set_source_rgba(1, 1, 1, .55); c.move_to(680, 800); c.line_to(830, 390); c.line_to(950, 690); c.close_path(); c.fill(); lens(c, 1090, 450, 300, t, inner); lbl(c, LB["feathers"], 1080, 840, 92, maxw=700); gb(610, 230, 110, look=1); return
    if scene in ("pg_air", "pg_fat"):
        hot = scene[3:]; layers(c, t, LB, hot); lbl(c, LB["cold"], 1120, 130, 84, (.85, .97, 1)); gb(620, 215, 100, look=1)
        if hot == "air": lbl(c, LB["air"], 960, 575, 100, maxw=1000); sparkles(c, 960, 560, t, n=7, spread=400)
        else: lbl(c, LB["fat"], 960, 790, 110, maxw=1000); sparkles(c, 960, 790, t, n=7, spread=400)
        penguin(c, 1290, 1075, .9, t); return
    if scene == "pg_huddle":
        bg_ice(c, t); glow(c, 960, 760, 560, "#ffb04a", .55)
        for r in range(4):
            n = (4, 5, 6, 5)[r]
            for i in range(n): x = 960 + (i - (n - 1) / 2) * 150 * ease(.55 + lt * .4) / 1 + 4 * math.sin(t * 9 + i * 3); scarf_penguin(c, x, 720 + r * 95, 1.25, t, r == 2 and i == 2, i + r)
        snow(c, t, 90); gb(960, 250, 130, mood="happy"); return
    if scene == "pg_turn":
        bg_ice(c, t); cx, cy = 960, 760; glow(c, cx, cy, 420, "#ff9a2f", .8 + .1 * math.sin(t * 4)); q = ease((lt - .6) / (d * .6)); L = []
        for i in range(10): a = i * TAU / 10 + t * .22; L.append((cx + 400 * math.cos(a), cy + 190 * math.sin(a), False, i)) if i != 3 else None
        for i in range(4): a = i * TAU / 4 + .78 + t * .22; r = 1 + (1.3 * q if i == 0 else 0); L.append((cx + 185 * r * math.cos(a), cy + 84 * r * math.sin(a), False, 20 + i))
        a = 3 * TAU / 10 + t * .22; L.append((cx + 400 * (1 - q) * math.cos(a), cy + 190 * (1 - q) * math.sin(a), True, 3))
        for x, y, sc, i in sorted(L, key=lambda v: v[1]): scarf_penguin(c, x, y + 70, 1.02, t, sc, i)
        snow(c, t, 50); lbl(c, LB["warm"], 1090, 430, 92, maxw=700); gb(660, 270, 120, mood="happy"); confetti(c, t, T + d * .65, 960, 450, seed=k); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); cloud(c, 560, 940, 1.1, .8); cloud(c, 1370, 950, 1.1, .8); gubbu(c, 960, 330, 130, t, mood="happy", hat=False)
        for j, (cc, x) in enumerate((("#3da5ff", 640), ("#ffc23d", 1280))): balloon(c, x, 380 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 640, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
    raise ValueError(scene)
