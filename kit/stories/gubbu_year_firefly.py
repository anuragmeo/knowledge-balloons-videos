# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 420..1500).
# Why a New Year comes (Earth goes round the Sun): ny_intro, ny_orbit, ny_days, ny_seasons, ny_age, ny_party
# Why fireflies glow:                              ff_intro, ff_meet, ff_mix, ff_cool, ff_talk, ff_care
# Shared: end.  Speakers: gubbu, none.  Labels: brand, sub, days, year, happy, s1..s4, tummy, special, oxygen, hot, cool, hi.
# Reusable: firefly() (blinking tummy lamp), orbit() (Earth circling the Sun), fireworks(), cake(), bulb(), bg_glade() (night meadow).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, sun, lbl, lens, kid, earth, bg_space, snow, stars
from gubbu_sky_snow import ease, grad_bg
from gubbu_rainbow_sea import rain
from gubbu_stars_bees import big_flower
from kabootar_chuha import bush_tree, cloud
from haathi_khargosh import night_sky, moon_face, NTREE

FL = (.16, .1, .2)

# ---------------- New Year ----------------
def orbit(c, x, y, rx, ry, t, a, er=78, sr=130, trail=0.0):
    """Earth on its path round the Sun; a = angle, trail = how much of the path behind it is lit."""
    ell(c, x, y, rx, ry); c.set_source_rgba(.7, .85, 1, .55); c.set_line_width(7); c.set_dash([22, 18]); c.stroke(); c.set_dash([])
    if trail > .01:
        for w, aa in ((30, .25), (12, .95)): c.save(); c.translate(x, y); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, a - trail, a); c.restore(); c.set_source_rgba(1, .85, .25, aa); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    ex, ey = x + rx * math.cos(a), y + ry * math.sin(a); r = er * (1 + .22 * math.sin(a)); E = lambda: (c.save(), c.translate(ex, ey), c.scale(r / 100, r / 100), earth(c, 0, 0, 100, t, tilt=.41, spin=1.6), c.restore())
    if math.sin(a) < 0: E()
    sun(c, x, y, sr, t)
    if math.sin(a) >= 0: E()
    return ex, ey

def fireworks(c, t, spots, period=1.9):
    for i, (x, y, r, cc) in enumerate(spots):
        q = (t / period + i * .37) % 1; e = 1 - (1 - q) ** 3; a = (1 - q) ** 1.2; glow(c, x, y, r * 1.2 * e + 10, cc, .5 * a); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(16):
            an = k * TAU / 16 + i; rr = r * e * (1 if k % 2 else .72); px, py = x + rr * math.cos(an), y + rr * math.sin(an) + 60 * q * q
            c.set_source_rgba(*hx(cc), a * .8); c.move_to(x + rr * .6 * math.cos(an), y + rr * .6 * math.sin(an) + 40 * q * q); c.line_to(px, py); c.stroke(); col(c, "#fff8d8", a); c.arc(px, py, 7, 0, TAU); c.fill()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
FW = ((560, 200, 170, "#ff5d9f"), (1370, 170, 180, "#5ad8ff"), (960, 130, 150, "#ffd23f"), (700, 420, 120, "#8aff7a"), (1240, 430, 130, "#c88aff"))

def party_static(c):
    c.set_source(vgrad(c, 0, 800, [(0, "#14104a"), (.6, "#4a2a98"), (1, "#c05ab8")])); c.paint(); rnd = random.Random(3)
    for i in range(17):
        x = 340 + i * 75; h = rnd.uniform(120, 300); col(c, ("#2a1f6a", "#35287a", "#241a5c")[i % 3]); c.rectangle(x, 860 - h, 78, h); c.fill()
        for a in range(2):
            for b in range(int(h // 48)): col(c, "#ffd76a", .9 if rnd.random() < .6 else .15); c.rectangle(x + 14 + a * 32, 875 - h + b * 46, 18, 24); c.fill()
    c.set_source(vgrad(c, 850, H, [(0, "#6a4ac8"), (1, "#2f1f7a")])); c.rectangle(0, 855, W, H); c.fill()

def bg_party(c, t): c.set_source_surface(cached("ny_party", party_static)); c.paint(); stars(c, t, 40, y1=420); fireworks(c, t, FW)

def cake(c, x, y, s, t, n=3):
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 190, 26); fill_outline(c, hx("#d8f0ff"), line=FL, lw=5)
    for w, h, y0, a, b in ((150, 100, -8, "#ff9ac8", "#ff5d9f"), (105, 85, -108, "#fff0c0", "#ffcf6a")):
        rrect(c, -w, y0 - h, 2 * w, h, 18); fill_outline(c, vgrad(c, y0 - h, y0, [(0, a), (1, b)]), line=FL, lw=5); c.move_to(-w, y0 - h + 12); m = 6
        for i in range(m): xa = -w + 2 * w * i / m; xb = xa + 2 * w / m; c.curve_to(xa, y0 - h + 50, xb, y0 - h + 50, xb, y0 - h + 16)
        c.line_to(w - 8, y0 - h + 2); c.line_to(-w + 8, y0 - h + 2); c.close_path(); col(c, "#ffffff"); c.fill()
    for i in range(n): cx = (i - (n - 1) / 2) * 56; rrect(c, cx - 8, -262, 16, 70, 5); fill_outline(c, hx(("#3da5ff", "#7ad84a", "#b05af0")[i % 3]), line=FL, lw=3); f = 1 + .15 * math.sin(t * 12 + i); glow(c, cx, -285, 60, "#ffcf5a", .7); c.move_to(cx, -264 - 44 * f); c.curve_to(cx + 17, -282, cx + 12, -264, cx, -263); c.curve_to(cx - 12, -264, cx - 17, -282, cx, -264 - 44 * f); col(c, "#ffb21a"); c.fill()
    c.restore()

def season(c, i, x, y, w, h, t):
    """One of four little pictures: summer, rain, winter, spring."""
    c.save(); rrect(c, x, y, w, h, 36); c.clip(); G = (("#ffb03a", "#fff0a8", "#e8c060"), ("#4a6ab8", "#a8c8e8", "#3fae5a"), ("#7ab8f8", "#e8f4ff", "#ffffff"), ("#5ac8ff", "#d8f8ff", "#8fe06a"))[i]
    c.set_source(vgrad(c, y, y + h, [(0, G[0]), (1, G[1])])); c.paint(); col(c, G[2]); ell(c, x + w / 2, y + h + 40, w * .8, 130); c.fill()
    if i == 0: sun(c, x + w * .62, y + 125, 62, t); c.save(); c.translate(x + 105, y + h - 60); [(c.rotate(.0), c.move_to(-10, 0), c.line_to(-4, -130), c.line_to(8, -130), c.line_to(12, 0), c.close_path(), col(c, "#a87040"), c.fill())]; [(c.save(), c.translate(2, -130), c.rotate(-2.9 + k * .55), ell(c, 48, 0, 52, 14), c.restore(), col(c, "#2fae5a"), c.fill()) for k in range(6)]; c.restore()
    if i == 1:
        cloud(c, x + w * .35, y + 85, .85); cloud(c, x + w * .7, y + 105, .75); c.set_line_width(6)
        for k in range(22): q = (t * 1.3 + k * .377) % 1; xx = x + (k * 53) % w; c.set_source_rgba(.85, .95, 1, .85); c.move_to(xx, y + 120 + q * 230); c.line_to(xx - 6, y + 150 + q * 230); c.stroke()
        ux, uy = x + w / 2, y + h - 55; c.set_source_rgb(*FL); c.set_line_width(8); c.move_to(ux, uy - 90); c.line_to(ux, uy); c.stroke(); c.arc(ux, uy - 75, 88, math.pi, TAU); c.close_path(); fill_outline(c, hx("#ff4d6d"), line=FL, lw=5); [(c.move_to(ux, uy - 163), c.line_to(ux + dx, uy - 75), c.stroke()) for dx in (-30, 30)]
    if i == 2:
        for k in range(26): q = (t * .3 + k * .39) % 1; col(c, "#ffffff"); c.arc(x + (k * 71) % w + 10 * math.sin(t + k), y + q * h, 6 + k % 4, 0, TAU); c.fill()
        sx, sy = x + w / 2, y + h - 40
        for yy, r in ((-45, 62), (-130, 46)): c.arc(sx, sy + yy, r, 0, TAU); fill_outline(c, vgrad(c, sy + yy - r, sy + yy + r, [(0, "#ffffff"), (1, "#c8dcf8")]), line=(.3, .4, .7), lw=4)
        [(col(c, "#1a1a3a"), c.arc(sx + sg * 16, sy - 138, 6, 0, TAU), c.fill()) for sg in (-1, 1)]; c.move_to(sx, sy - 128); c.line_to(sx + 34, sy - 120); c.line_to(sx, sy - 116); c.close_path(); col(c, "#ff8a1f"); c.fill(); rrect(c, sx - 44, sy - 100, 88, 20, 10); col(c, "#ff4d6d"); c.fill()
    if i == 3:
        for k, cc in enumerate(("#ff5d8f", "#ffd23f", "#b07bff")):
            fx, fy = x + w * (.22 + .28 * k), y + h - 125 + 22 * (k % 2); c.set_source_rgb(*hx("#2fae5a")); c.set_line_width(9); c.move_to(fx, fy); c.line_to(fx, y + h - 20); c.stroke(); [(col(c, cc), c.arc(fx + 27 * math.cos(v * TAU / 6 + .2 * math.sin(t)), fy + 27 * math.sin(v * TAU / 6 + .2 * math.sin(t)), 20, 0, TAU), c.fill()) for v in range(6)]; col(c, "#fff3a0"); c.arc(fx, fy, 17, 0, TAU); c.fill()
        c.save(); c.translate(x + w * .62 + 30 * math.sin(t), y + 95 + 14 * math.sin(t * 2)); c.scale(2, 2); butterfly(c, 0, 0, t * .6, "#ff8a1f"); c.restore()
    c.restore(); rrect(c, x, y, w, h, 36); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.stroke()

# ---------------- fireflies ----------------
def firefly(c, x, y, s, t, on=1.0, face=1, talk=0.0, mood="smile", seed=0, rot=0.0, see=0.0):
    """Smiling beetle with a lamp in its tummy; on 0..1 = brightness. About 330*s tall."""
    y += 8 * math.sin(t * 2.4 + seed); c.save(); c.translate(x, y); c.rotate(rot); c.scale(face * s, s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if on > .02: glow(c, 0, 95, 330, "#d8ff3a", .55 * on); glow(c, 0, 95, 170, "#fbffb0", .7 * on)
    f = .75 + .25 * math.sin(t * 26 + seed)
    for sg in (-1, 1):  # see-through flying wings, then hard wing covers
        c.save(); c.scale(sg, 1); c.translate(20, -10); c.rotate(-.35 * f); ell(c, 105, 20, 108, 40); c.set_source_rgba(.8, .95, 1, .55); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .85); c.set_line_width(4); c.stroke(); c.restore()
        c.save(); c.scale(sg, 1); c.translate(22, -22); c.rotate(-1.0); c.move_to(0, -12); c.curve_to(50, -50, 140, -40, 150, 8); c.curve_to(120, 36, 40, 34, 0, 16); c.close_path(); fill_outline(c, vgrad(c, -40, 36, [(0, "#8a5a3a"), (1, "#4a2a2a")]), line=FL, lw=5); c.restore()
    def tum(): c.move_to(-56, 20); c.curve_to(-72, 90, -50, 170, 0, 182); c.curve_to(50, 170, 72, 90, 56, 20); c.close_path()
    dim, lit = ("#8a9a4a", "#5a6a3a"), ("#fdffc0", "#c8f52a"); m = lambda a, b: "#%02x%02x%02x" % tuple(int((u + (v - u) * on) * 255) for u, v in zip(hx(a), hx(b)))
    tum(); fill_outline(c, vgrad(c, 20, 182, [(0, m(dim[0], lit[0])), (1, m(dim[1], lit[1]))]), line=FL, lw=5); c.set_source_rgba(*FL, .45); c.set_line_width(5)
    for yy, w in ((72, 60), (112, 56), (148, 40)): c.move_to(-w, yy); c.curve_to(-w * .4, yy + 14, w * .4, yy + 14, w, yy); c.stroke()
    ell(c, 0, -8, 62, 50); fill_outline(c, vgrad(c, -58, 42, [(0, "#ff9a5a"), (1, "#e0523a")]), line=FL, lw=5)
    for sg in (-1, 1):
        c.set_source_rgb(*FL); c.set_line_width(13); c.move_to(sg * 48, 12); c.line_to(sg * 82, 44 + 6 * math.sin(t * 4 + sg)); c.stroke()
        c.set_line_width(7); c.move_to(sg * 22, -150); c.curve_to(sg * 30, -190, sg * 50, -205, sg * (72 + 5 * math.sin(t * 3)), -204); c.stroke(); c.arc(sg * 74, -204, 11, 0, TAU); fill_outline(c, hx("#ffd23f"), line=FL, lw=3)
    g = cairo.RadialGradient(-22, -120, 6, 0, -95, 80); g.add_color_stop_rgb(0, *hx("#a87aff")); g.add_color_stop_rgb(1, *hx("#5a35b8")); ell(c, 0, -95, 74, 66); fill_outline(c, g, line=FL, lw=5)
    for sg in (-1, 1): glow(c, sg * 48 + 4, -74, 19, "#ff6f9a", .8); eye(c, 4 + sg * 28, -102, 1.0, 1, (int(t * 10 + seed * 7) % 41) in (0, 1), iris="#2a7a4a")
    op = max(talk, .4 if mood == "happy" else 0)
    if op > .05: c.save(); c.translate(4, -70); c.scale(1, .5 + op); c.arc(0, 0, 16, 0, math.pi); c.close_path(); c.restore(); col(c, "#ff5d7a"); c.fill()
    else: c.set_source_rgb(1, .85, .9); c.set_line_width(5); c.new_sub_path(); c.arc(4, -80, 16, .4, math.pi - .4); c.stroke()
    c.restore()

def glade_static(c):
    c.set_source(vgrad(c, 0, 760, [(0, "#0f1450"), (.55, "#2a3a9a"), (1, "#5a6ad8")])); c.paint()
    for i in range(11): bush_tree(c, 300 + i * 135, 760 + (i % 2) * 14, .95 + .3 * (i % 3), NTREE)
    c.set_source(vgrad(c, 740, H, [(0, "#3fa080"), (1, "#174a5a")])); c.rectangle(0, 760, W, H); c.fill(); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(110): rnd = random.Random(i); x = rnd.uniform(380, 1540); y = rnd.uniform(800, 1090); col(c, ("#5fd09a", "#2f8a78", "#8af0a8")[i % 3], .75); c.move_to(x, y); c.curve_to(x + 4, y - 30, x + rnd.uniform(-20, 20), y - 50, x + rnd.uniform(-26, 26), y - 72); c.stroke()

def tiny(c, t, n=16, seed=4, area=(420, 260, 1500, 1000)):
    rnd = random.Random(seed)
    for i in range(n): ph = rnd.uniform(0, TAU); x = rnd.uniform(area[0], area[2]) + 45 * math.sin(t * .7 + ph); y = rnd.uniform(area[1], area[3]) + 30 * math.sin(t * 1.1 + ph * 2); a = max(0, math.sin(t * 2.1 + ph)) ** .6; glow(c, x, y, 62, "#d8ff3a", .75 * a); col(c, "#fbffc8", .25 + .75 * a); c.arc(x, y, 7, 0, TAU); c.fill()

def bg_glade(c, t, moon=True, n=16):
    c.set_source_surface(cached("ff_glade", glade_static)); c.paint(); night_sky(c, t, 460); moon_face(c, 1390, 150, 72, t) if moon else None; tiny(c, t, n)

def bulb(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); glow(c, 0, 0, 330, "#ffb03a", .7); c.arc(0, 0, 120, math.pi * .72, math.pi * 2.28); c.line_to(48, 150); c.line_to(-48, 150); c.close_path(); g = cairo.RadialGradient(-20, -20, 10, 0, 0, 130); g.add_color_stop_rgb(0, *hx("#fffbe0")); g.add_color_stop_rgb(1, *hx("#ffb82e")); fill_outline(c, g, line=FL, lw=6)
    c.set_source_rgb(*hx("#ff5a1f")); c.set_line_width(8); [(c.line_to if i else c.move_to)(-36 + i * 12, 20 + (18 if i % 2 else -18)) for i in range(7)]; c.stroke(); rrect(c, -50, 148, 100, 70, 12); fill_outline(c, hx("#a8b4c8"), line=FL, lw=5)
    c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(3): c.set_source_rgba(1, .35, .15, .85); yy = -165 - 8 * math.sin(t * 4 + i); xx = -70 + i * 70; c.move_to(xx, yy); c.curve_to(xx + 22, yy - 20, xx - 22, yy - 42, xx, yy - 64); c.stroke()
    c.restore()

def speck(c, x, y, r, cc, t, k=0, face=True):
    glow(c, x, y, r * 1.8, cc, .5); g = cairo.RadialGradient(x - r * .3, y - r * .4, r * .1, x, y, r * 1.1); g.add_color_stop_rgb(0, *shade(cc, 1.6)); g.add_color_stop_rgb(1, *hx(cc)); c.arc(x, y, r, 0, TAU); fill_outline(c, g, line=FL, lw=4)
    if face:
        for sg in (-1, 1): col(c, "#1a1030"); ell(c, x + sg * r * .32, y - r * .1, r * .11, r * .16); c.fill()
        c.set_source_rgb(*FL); c.set_line_width(max(3, r * .07)); c.new_sub_path(); c.arc(x, y + r * .1, r * .3, .4, math.pi - .4); c.stroke()

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu"); gb = lambda x, y, r, **kw: gubbu(c, x, y, r, t, **{"hat": False, "talk": g, **kw})
    if scene == "ny_intro":
        bg_party(c, t); gb(960, 520, 185); lbl(c, LB["year"], 960, 960, 190); sparkles(c, 960, 880, t, n=10, spread=420, seed=3); return
    if scene == "ny_orbit":
        bg_space(c, t); orbit(c, 960, 560, 440, 250, t, t * .9, trail=1.3); gb(600, 200, 95, look=1); return
    if scene == "ny_days":
        bg_space(c, t); q = ease(lt / (d * .72)); orbit(c, 960, 620, 440, 230, t, -math.pi / 2 + TAU * q, trail=TAU * q); lbl(c, f"{int(round(365 * q))} {LB['days']}", 960, 180, 135, maxw=1000)
        if q >= 1: sparkles(c, 960, 260, t, n=12, spread=420, seed=5); confetti(c, t, T + d * .74, 960, 330, seed=k)
        gb(560, 960, 80, look=1); return
    if scene == "ny_seasons":
        grad_bg(c, t, [(0, "#4a2ac8"), (.6, "#a84ad8"), (1, "#ff8ab8")])
        for i in range(4):
            q = ease((lt - .15 - i * d * .12) / .5); x, y = (480, 980)[i % 2], (70, 560)[i // 2]
            if q > .01: c.save(); c.translate(x + 220, y + 210); c.scale(q, q); c.translate(-x - 220, -y - 210); season(c, i, x, y, 440, 390, t); lbl(c, LB[f"s{i + 1}"], x + 220, y + 390, 74); c.restore()
        gb(960, 500, 92); return
    if scene == "ny_age":
        c.set_source(vgrad(c, 0, H, [(0, "#ff8ac0"), (.75, "#ffd28a"), (1, "#ffb86a")])); c.paint(); motes(c, t, 30, seed=4, rgbh="#ffffff", area=(380, 0, 1540, H)); c.set_source(vgrad(c, 880, H, [(0, "#c86ad8"), (1, "#7a3ab8")])); c.rectangle(0, 890, W, H); c.fill()
        for i, (x, cc) in enumerate(((470, "#3da5ff"), (560, "#ffd23f"), (1460, "#7ad84a"))): balloon(c, x, 190 + 50 * (i % 2) + 12 * math.sin(t * 2 + i), 58, cc, t, face=False)
        kid(c, 700, 1035, 1.05, t, mood="happy"); cake(c, 1130, 985, 1.15, t); c.save(); c.translate(1130, 330); c.scale(.42, .42); orbit(c, 0, 0, 440, 210, t, t * 1.6, er=88, trail=2.2); c.restore(); gb(860, 200, 88, look=1); confetti(c, t, T + .8, 1000, 420, seed=k); return
    if scene == "ny_party":
        bg_party(c, t); lbl(c, LB["happy"], 960, 250, 100, maxw=1000); kid(c, 640, 1035, .95, t, mood="happy"); gb(1010, 640, 150, mood="happy", look=-1)
        for i, (x, cc) in enumerate(((1270, "#3da5ff"), (1385, "#ffc23d"))): balloon(c, x, 620 + 90 * (i % 2) + 14 * math.sin(t * 2 + i), 78, cc, t)
        confetti(c, t, T + .4, 800, 500, seed=k); confetti(c, t, T + 1.7, 1150, 500, seed=k + 4); return
    # ---------- fireflies ----------
    bl = lambda ph=0: ease(.5 + 1.1 * math.sin(t * 3 + ph))
    if scene == "ff_intro":
        bg_glade(c, t, n=26); gb(690, 480, 160, look=1); firefly(c, 1160, 560, 1.0, t, on=bl(), face=-1, mood="happy", rot=.1 * math.sin(t)); firefly(c, 1350, 860, .55, t, on=bl(2), face=-1, seed=2); firefly(c, 850, 900, .5, t, on=bl(4), seed=3); lbl(c, "?", 930, 210, 170); return
    if scene == "ff_meet":
        bg_glade(c, t, moon=False, n=12); firefly(c, 960, 480, 1.75, t, on=max(.25 + .75 * bl(), ease((lt - d * .45) / .4)), mood="happy"); q = ease((lt - d * .5) / .5); gb(560, 250, 100, look=1)
        if q > 0: lbl(c, LB["tummy"], 960, 945, 82, maxw=1000); c.set_source_rgba(1, .9, .3, q); c.set_line_width(9); ell(c, 960, 655, 165 * q + 5, 170 * q + 5); c.stroke()
        return
    if scene == "ff_mix":
        grad_bg(c, t, [(0, "#1a2a6a"), (.6, "#2f6a7a"), (1, "#7ac85a")]); q = ease((lt - d * .3) / (d * .28)); L = ease((lt - d * .56) / .5); x1, x2 = 640 + 210 * q, 1280 - 210 * q; y = 560
        if L > 0:
            glow(c, 960, y, 560 * L, "#e8ff5a", .95); c.save(); c.translate(960, y); c.rotate(t * .25)
            for i in range(14): c.rotate(TAU / 14); rrect(c, 250 + 18 * math.sin(t * 5 + i), -9, 120 * L, 18, 9); col(c, "#fbffb0", .9 * L); c.fill()
            c.restore(); sparkles(c, 960, y, t, n=14, spread=400, seed=8)
        speck(c, x1, y + 10 * math.sin(t * 3), 118, "#ffb02e", t); speck(c, x2 - 45, y - 28 + 10 * math.sin(t * 3 + 1), 80, "#4ab8ff", t); speck(c, x2 + 52, y + 42 + 10 * math.sin(t * 3 + 1), 80, "#4ab8ff", t)
        if L < .5: lbl(c, LB["special"], x1, 770, 64, maxw=560); lbl(c, LB["oxygen"], x2, 770, 72, (.7, .95, 1), maxw=420)
        firefly(c, 1340, 190, .55, t, on=.2 + .8 * L, face=-1); gb(590, 190, 105, look=1); return
    if scene == "ff_cool":
        c.save(); c.rectangle(0, 0, 960, H); c.clip(); c.set_source(vgrad(c, 0, H, [(0, "#a82a4a"), (1, "#ff8a3a")])); c.paint(); c.restore(); c.save(); c.rectangle(960, 0, W, H); c.clip(); c.set_source(vgrad(c, 0, H, [(0, "#1a3a9a"), (1, "#3ac8d8")])); c.paint(); c.restore(); motes(c, t, 26, seed=6, area=(400, 0, 1520, H)); col(c, "#ffffff"); c.rectangle(954, 0, 12, H); c.fill()
        bulb(c, 690, 520, 1.1, t); firefly(c, 1212, 540, 1.0, t, on=.6 + .4 * bl(), face=-1, mood="happy"); lbl(c, LB["hot"], 690, 905, 110, (1, .9, .3)); lbl(c, LB["cool"], 1230, 905, 110, (.75, 1, 1)); gb(960, 165, 100); return
    if scene == "ff_talk":
        bg_glade(c, t, n=8); a = max(0, math.sin(t * 4)) > .3; b = max(0, math.sin(t * 4 + math.pi)) > .3; firefly(c, 700, 600, 1.0, t, on=1.0 if a else .08, mood="happy"); firefly(c, 1220, 600, 1.0, t, on=1.0 if b else .08, face=-1, mood="happy", seed=3)
        for on, x, f in ((a, 800, 1), (b, 1120, -1)):
            if on: [(c.set_source_rgba(.95, 1, .5, .9 - i * .25), c.set_line_width(11), c.new_sub_path(), c.arc(x, 690, 45 + i * 38, *((-.5, .5) if f > 0 else (math.pi - .5, math.pi + .5))), c.stroke()) for i in range(3)]
        lbl(c, LB["hi"], 700 if a else 1215, 320, 84) if a or b else None; gb(960, 215, 92); return
    if scene == "ff_care":
        bg_glade(c, t, n=26); kid(c, 700, 1035, 1.05, t, mood="happy"); [firefly(c, x + 40 * math.sin(t * .9 + i), y + 30 * math.cos(t * .8 + i), s, t, on=bl(i * 1.7), face=-1 if i % 2 else 1, seed=i, mood="happy") for i, (x, y, s) in enumerate(((1060, 700, .65), (1310, 480, .58), (1000, 330, .5), (1330, 850, .5)))]; gb(620, 260, 105, look=1, mood="happy"); sparkles(c, 1150, 540, t, n=9, spread=300, seed=7); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); gubbu(c, 960, 330, 130, t, mood="happy", hat=False)
        for j, (cc, x) in enumerate((("#3da5ff", 640), ("#ffc23d", 1280))): balloon(c, x, 380 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 640, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
    raise ValueError(scene)
