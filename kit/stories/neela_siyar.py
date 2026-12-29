# Scenes for the Hitopadesha tale "The Blue Jackal" (नीला सियार - जंगल का नकली राजा).
# Scene names: title, meet, wish, village, dyer, spill, pond, amazed, claim, crowned, served, send, lonely,
# moon, howl, rain, reveal, sorry, kind, hug, song, moral, end.
# Speakers: jaggu (jackal), sher (lion king), none.
# Reusable: jackal() (upright jackal: brown to blue, arm poses, howling, flower crown), dye_pot(), cloth_line(),
# rainfall(), backgrounds bg_dyer() (dyer's yard at night), bg_pond() (sunny pond with a reflection).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from kabootar_chuha import cloud, hills, flowers, bush_tree, sky_grad, text_at, hearts, bg_forest
from haathi_khargosh import elephant, rabbit, ease, night_base, night_sky, bg_night, ripples, water_ell, lotus, moon_face, FAMILY
from bandar_magar import monkey, bubble, title_card, splash
from khargosh_sher import lion, deer, bg_rock, bg_run
from nandi_vishal import hut

JL = (.26, .13, .1)
DYE = ("#2f7bff", "#1a4fd0", "#bfe4ff")

def mix(a, b, q):
    A, B = hx(a), hx(b); return "#%02x%02x%02x" % tuple(int(round((x + (y - x) * q) * 255)) for x, y in zip(A, B))

# ---------------- characters ----------------
POSE = {"down": (.35, .35), "up": (2.5, 2.5), "wave": (.35, 2.5), "offer": (.35, 1.4), "sorry": (-.7, -.7), "point": (.35, 1.75), "hip": (.95, .95)}

def flower_crown(c, x, y, w):
    for i in range(7):
        a = (i - 3) / 3; px, py = x + a * w, y + 12 * a * a - 10 * (1 - abs(a)); r = 13 if i % 2 else 16
        for k in range(5): an = k * TAU / 5 + i; c.arc(px + r * .75 * math.cos(an), py + r * .75 * math.sin(an), r * .62, 0, TAU); col(c, ("#ff4d8f", "#ffd23f", "#ffffff", "#ff8a2e")[i % 4]); c.fill()
        c.arc(px, py, r * .42, 0, TAU); col(c, "#ffb627" if i % 4 != 1 else "#ff5d3d"); c.fill()

def jackal(c, x, y, s, t, blue=0.0, wash=False, **kw):
    """Half-dyed: the colour runs down from the top (dye pouring on), or wash=True lets the brown show from the top."""
    if blue <= .01 or blue >= .99: return _jackal(c, x, y, s, t, blue=round(blue), **kw)
    cut = y - 370 * s * (blue if wash else 1 - blue)
    for y0, y1, b in ((-400, cut, 0 if wash else 1), (cut, H + 400, 1 if wash else 0)): c.save(); c.rectangle(-400, y0, W + 800, y1 - y0); c.clip(); _jackal(c, x, y, s, t, blue=b, **kw); c.restore()

def _jackal(c, x, y, s, t, face=1, talk=0.0, mood="smile", blue=0.0, crown=False, arms="down", howl=0.0, seed=0, walk=0.0, shadow=True):
    """x, y = ground point. About 330*s tall and 200*s wide plus a bushy tail. blue 0..1 = how much dye is on the fur."""
    A, B, M = mix("#e8a050", DYE[0], blue), mix("#a8622c", DYE[1], blue), mix("#fff0d2", DYE[2], blue); D = mix("#5a3420", "#122a7a", blue)
    y0 = y; y -= abs(math.sin(t * 6 + seed)) * 16 * walk * s
    if shadow:
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 90); g.add_color_stop_rgba(0, 0, 0, .05, .38); g.add_color_stop_rgba(1, 0, 0, .05, 0); c.save(); c.translate(x, y0); c.scale(s, .2 * s); c.set_source(g); c.arc(0, 0, 90, 0, TAU); c.fill(); c.restore()
    c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    # bushy tail
    c.save(); c.translate(-34, -50); c.rotate(.12 * math.sin(t * 3 + seed) + (.35 if mood == "sad" else 0))
    def tail(): c.move_to(0, 18); c.curve_to(-60, 40, -150, 0, -140, -85); c.curve_to(-138, -120, -120, -140, -108, -152); c.curve_to(-70, -120, -70, -60, 0, -20); c.close_path()
    if mood == "sad": c.scale(1, .6)
    tail(); fill_outline(c, vgrad(c, -150, 30, [(0, A), (1, B)]), line=JL, lw=4); c.save(); tail(); c.clip(); col(c, D); ell(c, -118, -140, 48, 46); c.fill(); c.restore(); c.restore()
    for sg in (-1, 1):  # legs
        dx = 16 * math.sin(t * 6 + seed) * sg * walk; rrect(c, sg * 25 - 15 + dx, -58, 30, 56, 13); fill_outline(c, hx(B), line=JL, lw=4); ell(c, sg * 26 + 7 + dx, -9, 25, 12); fill_outline(c, hx(D), line=JL, lw=3.5)
    c.translate(0, 3 * math.sin(t * 2.6 + seed))
    c.move_to(-50, -45); c.curve_to(-62, -110, -40, -165, 0, -168); c.curve_to(40, -165, 62, -110, 50, -45); c.curve_to(30, -28, -30, -28, -50, -45); c.close_path(); fill_outline(c, vgrad(c, -168, -30, [(0, A), (1, B)]), line=JL, lw=4)
    c.move_to(-30, -148); [c.line_to(-30 + i * 10, -98 + (14 if i % 2 else 0) + 34 * (1 - abs(i - 3) / 3)) for i in range(7)]; c.line_to(30, -148); c.close_path(); col(c, M); c.fill()
    def arm(sg, a):
        a += .1 * math.sin(t * (8 if a > 1.6 else 3) + seed + sg); ax, ay = sg * 42, -138; ex, ey = ax + sg * 74 * math.sin(a), ay + 74 * math.cos(a)
        for w, src in ((32, JL), (24, hx(A))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(ax, ay); c.line_to(ex, ey); c.stroke()
        c.arc(ex, ey, 16, 0, TAU); fill_outline(c, hx(D), line=JL, lw=3.5)
    arm(-1, POSE[arms][0])
    if arms != "sorry": arm(1, POSE[arms][1])
    # head (tilts back to howl)
    c.save(); c.translate(0, -165); c.rotate(-.62 * howl + (.14 if mood == "sad" else 0) + .03 * math.sin(t * 2 + seed)); hy = -62; droop = .5 if mood == "sad" else 0
    for sg in (-1, 1):
        c.save(); c.translate(sg * 42, hy - 38); c.rotate(sg * (.22 + droop) + .05 * math.sin(t * 3 + sg + seed))
        c.move_to(-28, 20); c.curve_to(-26, -30, -8, -72, 2, -88); c.curve_to(16, -66, 30, -26, 28, 20); c.close_path(); fill_outline(c, hx(A), line=JL, lw=4); c.move_to(-14, 12); c.curve_to(-12, -22, -4, -48, 2, -60); c.curve_to(10, -44, 16, -18, 15, 12); c.close_path(); col(c, "#ff9fb0"); c.fill(); c.restore()
    c.move_to(0, hy - 62); c.curve_to(52, hy - 62, 84, hy - 26, 84, hy + 12); c.line_to(66, hy + 18); c.line_to(66, hy + 34); c.curve_to(40, hy + 58, -40, hy + 58, -66, hy + 34); c.line_to(-66, hy + 18); c.line_to(-84, hy + 12); c.curve_to(-84, hy - 26, -52, hy - 62, 0, hy - 62); c.close_path()
    g = cairo.RadialGradient(-22, hy - 30, 5, 0, hy, 90); g.add_color_stop_rgb(0, *shade(A, 1.35)); g.add_color_stop_rgb(1, *hx(A)); fill_outline(c, g, line=JL, lw=4.5)
    for sg in (-1, 1): ell(c, 6 + sg * 38, hy + 22, 34, 22); col(c, M); c.fill(); glow(c, 4 + sg * 56, hy + 16, 19, "#ff5d7a", .65)
    op = max(talk, .85 * howl, .4 if mood == "happy" else 0, .55 if mood == "shock" else 0)
    if op > .05: c.save(); c.translate(8, hy + 40); c.scale(1 - .3 * howl, .5 + 1.1 * op); c.arc(0, 0, 17, 0, TAU if howl or mood == "shock" else math.pi); c.close_path(); c.restore(); fill_outline(c, hx("#8a1a3a"), line=JL, lw=3)
    ell(c, 8, hy + 24, 36, 23); fill_outline(c, hx(M), line=JL, lw=0.01); ell(c, 8, hy + 24, 36, 23); col(c, M); c.fill()
    ell(c, 10, hy + 11, 15, 11); fill_outline(c, hx("#2a1a22"), line=JL, lw=2); ell(c, 5, hy + 7, 5, 3); col(c, "#ffffff", .8); c.fill()
    if op <= .05:
        c.set_source_rgb(*JL); c.set_line_width(4)
        if mood == "sad": c.arc(8, hy + 50, 13, math.pi * 1.2, math.pi * 1.8); c.stroke()
        else: [(c.new_sub_path(), c.arc(8 + sg * 11, hy + 28, 11, .2, math.pi - .3), c.stroke()) for sg in (-1, 1)]
    blink = howl > .5 or (int(t * 10 + seed * 7) % 43) in (0, 1)
    for sg in (-1, 1): eye(c, 6 + sg * 30, hy - 14, .95 * (1.18 if mood == "shock" else 1), 1, blink, iris="#8a5a14" if blue < .5 else "#e07a14")
    c.set_source_rgb(*hx(D)); c.set_line_width(5.5)
    for sg in (-1, 1):
        if mood == "sad": c.move_to(6 + sg * 16, hy - 48); c.line_to(6 + sg * 42, hy - 38)
        else: c.new_sub_path(); c.arc(6 + sg * 30, hy - (36 if mood != "shock" else 44), 17, math.pi * 1.2, math.pi * 1.8)
        c.stroke()
    if crown: flower_crown(c, 0, hy - 58, 62)
    c.restore()
    if arms == "sorry": arm(1, POSE[arms][1])
    c.restore()

# ---------------- props and effects ----------------
def dye_pot(c, x, y, s, cc="#2f7bff", tip=0.0, full=True):
    """Big clay vat of dye; (x, y) = middle of its base. tip in radians tips it over to the left."""
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(-60 if tip else 0, 0); c.rotate(-tip); c.translate(60 if tip else 0, 0)
    c.move_to(-60, 0); c.curve_to(-120, -50, -110, -140, -70, -165); c.line_to(70, -165); c.curve_to(110, -140, 120, -50, 60, 0); c.close_path()
    g = cairo.LinearGradient(-110, 0, 110, 0); g.add_color_stop_rgb(0, *hx("#c8703a")); g.add_color_stop_rgb(.35, *hx("#f2a868")); g.add_color_stop_rgb(1, *hx("#8a4420")); fill_outline(c, g, line=JL, lw=5)
    c.set_source_rgb(*hx("#fff0c8")); c.set_line_width(5); [(c.line_to if i else c.move_to)(-100 + i * 20, -88 + (12 if i % 2 else -8)) for i in range(11)]; c.stroke()
    ell(c, 0, -167, 84, 24); fill_outline(c, hx("#e08a4a"), line=JL, lw=5); ell(c, 0, -167, 66, 16); col(c, cc if full else "#5a2a14"); c.fill()
    if full: ell(c, -20, -170, 24, 5); col(c, "#ffffff", .5); c.fill()
    c.restore()

def cloth_line(c, x0, x1, y, t, cols, h=190):
    c.set_source_rgb(*hx("#e8d8b0")); c.set_line_width(6); c.move_to(x0, y); c.curve_to(x0 + (x1 - x0) * .3, y + 30, x0 + (x1 - x0) * .7, y + 30, x1, y); c.stroke()
    n = len(cols); w = (x1 - x0) / n * .74
    for i, cc in enumerate(cols):
        x = x0 + (i + .5) * (x1 - x0) / n - w / 2; yy = y + 14 + 12 * math.sin(math.pi * (i + .5) / n); f = lambda q: 9 * math.sin(t * 2 + i + q * 5)
        c.move_to(x, yy); c.line_to(x + w, yy); c.curve_to(x + w + f(.3), yy + h * .4, x + w - f(.6), yy + h * .7, x + w + f(1), yy + h); c.curve_to(x + w * .7, yy + h + 14, x + w * .3, yy + h - 12, x + f(1), yy + h); c.curve_to(x - f(.6), yy + h * .7, x + f(.3), yy + h * .4, x, yy); c.close_path()
        fill_outline(c, vgrad(c, yy, yy + h, [(0, mix(cc, "#ffffff", .25)), (1, cc)]), line=JL, lw=4)
        for k in range(6): col(c, "#fff6c2", .85); c.arc(x + w * (.25 + .5 * (k % 2)), yy + h * (.2 + .27 * (k // 2)), 6, 0, TAU); c.fill()

def rainfall(c, t, a=1.0, n=110, seed=3):
    rnd = random.Random(seed); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n): x, v, ph = rnd.uniform(-50, W + 100), rnd.uniform(1.2, 1.9), rnd.random(); q = (t * v + ph) % 1; y = q * 920; c.set_source_rgba(.75, .92, 1, .65 * a); c.move_to(x - 30 * q, y); c.line_to(x - 30 * q - 7, y + 40); c.stroke()
    for i in range(16): q = (t * 1.6 + rnd.random()) % 1; c.set_source_rgba(.85, .96, 1, a * .7 * (1 - q)); ell(c, rnd.uniform(0, W), rnd.uniform(780, 900), 10 + 34 * q, 3 + 9 * q); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

def notes(c, x, y, t, n=6, seed=2, up=300):
    rnd = random.Random(seed)
    for i in range(n):
        q = (t * .35 + i / n) % 1; px, py = x + rnd.uniform(-60, 60) + 210 * q * (1 if i % 2 else .5) + 20 * math.sin(t * 3 + i), y - up * q; cc = ("#ffd23f", "#ff7ac8", "#7ff0ff", "#a8ff8a")[i % 4]; a = min(1, 4 * q) * (1 - q) ** .6
        glow(c, px, py, 46, cc, .35 * a); c.save(); c.translate(px, py); c.rotate(-.3); ell(c, 0, 0, 17, 12); c.restore(); col(c, cc, a); c.fill(); c.set_source_rgba(*hx(cc), a); c.set_line_width(6); c.move_to(px + 14, py - 4); c.line_to(px + 14, py - 58); c.curve_to(px + 20, py - 40, px + 40, py - 40, px + 36, py - 20); c.stroke()

def leaf_fan(c, x, y, s, a):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, cc in ((20, JL), (13, hx("#a8703a"))): c.set_source_rgb(*cc); c.set_line_width(w); c.move_to(0, 0); c.line_to(0, -90); c.stroke()
    c.move_to(0, -80); c.curve_to(-110, -120, -90, -260, 0, -300); c.curve_to(90, -260, 110, -120, 0, -80); c.close_path(); fill_outline(c, vgrad(c, -300, -80, [(0, "#b8f77a"), (1, "#3fae5a")]), line=(.05, .3, .15), lw=5)
    c.set_source_rgba(1, 1, .8, .7); c.set_line_width(5); c.move_to(0, -85); c.line_to(0, -285); c.stroke(); c.restore()

def fruit_plate(c, x, y, s):
    for i, (dx, dy, cc) in enumerate(((-52, -30, "#ff4d4d"), (52, -30, "#ffb627"), (0, -34, "#ff8a2e"), (-28, -66, "#ffd23f"), (28, -66, "#ff4d6d"), (0, -98, "#8fdc4a"))): c.arc(x + dx * s, y + dy * s, 29 * s, 0, TAU); fill_outline(c, hx(cc), line=JL, lw=4); col(c, "#ffffff", .7); ell(c, x + (dx - 9) * s, y + (dy - 10) * s, 7 * s, 5 * s); c.fill()
    c.move_to(x - 100 * s, y - 16 * s); c.curve_to(x - 60 * s, y + 26 * s, x + 60 * s, y + 26 * s, x + 100 * s, y - 16 * s); c.close_path(); fill_outline(c, vgrad(c, y - 16 * s, y + 20 * s, [(0, "#ffe58a"), (1, "#d49a12")]), line=JL, lw=4)

def crown_dream(c, x, y, t):
    bubble(c, x, y, -1); glow(c, x, y - 20, 130, "#ffe58a", .8); c.save(); c.translate(x, y - 5 + 8 * math.sin(t * 3)); c.scale(1.15, 1.15)
    c.move_to(-75, 40)
    for px, py in ((-85, -40), (-38, -2), (0, -66), (38, -2), (85, -40), (75, 40)): c.line_to(px, py)
    c.close_path(); fill_outline(c, vgrad(c, -66, 40, [(0, "#fff3a0"), (1, "#f2a516")]), line=(.55, .32, .05), lw=5)
    for px, py, cc in ((-85, -42, "#3dd6ff"), (0, -68, "#ff2d5e"), (85, -42, "#3dd6ff"), (0, 16, "#ff2d5e")): c.arc(px, py, 12, 0, TAU); col(c, cc); c.fill()
    c.restore(); sparkles(c, x, y - 40, t, n=5, spread=120, seed=4)

# ---------------- backgrounds ----------------
def dyer_static(c):
    c.set_source(vgrad(c, 0, 640, [(0, "#1a1866"), (.55, "#4a35a8"), (1, "#b06ad0")])); c.paint(); hills(c, 520, ("#5a55b8", "#4450a8"))
    for i in range(9): bush_tree(c, 60 + i * 235, 690, .9 + .2 * (i % 3), ("#1f5a78", "#2a7088", "#3f8f9a"))
    hut(c, 330, 745, 1.25, "#ffd0a0", "#c8743a"); hut(c, 1640, 735, .95, "#d8b8f0", "#8a5ab8")
    c.set_source(vgrad(c, 700, H, [(0, "#6ab08a"), (1, "#2a5a70")])); c.rectangle(0, 730, W, H); c.fill(); col(c, "#e8c890", .5); ell(c, 1050, 860, 760, 95); c.fill(); flowers(c, 940, 1070, 26, seed=4)

def bg_dyer(c, t, moon=True):
    c.set_source_surface(cached("ns_dyer", dyer_static)); c.paint(); night_sky(c, t, 440)
    if moon: moon_face(c, 1250, 170, 85, t)
    for x, y in ((330, 640), (1640, 650)): glow(c, x, y, 230, "#ffc85a", .42 + .05 * math.sin(t * 5 + x))
    for px in (640, 1420): rrect(c, px - 9, 380, 18, 400, 8); fill_outline(c, hx("#9a6a3a"), line=JL, lw=4)
    cloth_line(c, 640, 1420, 400, t, ("#ff4d6d", "#ffb627", "#2f9bff", "#b05af0", "#3fce7a"))
    lantern(c, 690, 330, t, 1); motes(c, t, 26, seed=21, rgbh="#d8ff8a", area=(0, 420, W, 900), up=10)

def puddle(c, x, y, rx, ry, t):
    ell(c, x, y, rx, ry); c.set_source(vgrad(c, y - ry, y + ry, [(0, "#6ab0ff"), (1, "#1a4fd0")])); c.fill(); ell(c, x - rx * .25, y - ry * .3, rx * .35, ry * .18); col(c, "#ffffff", .5); c.fill()

def pond_static(c):
    sky_grad(c, 700); [cloud(c, *q) for q in ((380, 130, 1.0), (1150, 200, .8))]; hills(c, 520, ("#a6ecb8", "#7edb92"))
    for i in range(12): bush_tree(c, 30 + i * 172, 660 + (i % 2) * 14, .75 + .18 * (i % 3))
    c.set_source(vgrad(c, 650, H, [(0, "#a6ea78"), (1, "#3f9a45")])); c.rectangle(0, 670, W, H); c.fill(); flowers(c, 700, 740, 24, seed=8); flowers(c, 1010, 1070, 20, seed=9)
    water_ell(c, 1150, 830, 640, 125, "#9fe8ff", "#2f8ae8", "#fff0c0")
    for x, y, s, cc in ((1640, 850, .8, "#ff7ab8"), (640, 850, .6, "#ffffff")): lotus(c, x, y, s, cc)

def bg_pond(c, t):
    c.set_source_surface(cached("ns_pond", pond_static)); c.paint(); light_shafts(c, t, (1000, 1400), bottom=900, width=190, slant=-300, rgbh="#fff6c8", a=.12); ripples(c, 1150, 830, 640, 125, t, .4); motes(c, t, 24, seed=31, area=(0, 100, W, 860))

def seat(c, x, y):
    """Flower throne for the rock."""
    glow(c, x, y - 150, 260, "#fff0a0", .5)
    for i in range(9): a = math.pi * (1 + i / 8); c.save(); c.translate(x, y - 110); c.rotate(a + math.pi / 2); ell(c, 0, -120, 34, 78); c.restore(); fill_outline(c, vgrad(c, y - 320, y, [(0, "#ff9ad0"), (1, "#e83d8f")]), line=(.4, .05, .25), lw=4)

# ---------------- scenes ----------------
def crowd(c, t, mood="smile", up=False):
    """Everyone gathered on the right, looking at the rock."""
    lion(c, 1330, 875, .8, t, face=-1, mood=mood); elephant(c, 1710, 850, .8, t, face=-1, mood=mood, seed=1, trunk="up" if up else "down")
    deer(c, 1085, 875, .68, t, face=-1, mood=mood, seed=2); monkey(c, 1500, 890, .72, t, face=-1, mood=mood if mood != "sad" else "shock", arms="up" if up else "down"); rabbit(c, 930, 890, .8, t, face=-1, mood=mood, seed=3, cc=FAMILY[1], wave=up)

def pack(c, t, xs, y=885, s=1.0, **kw):
    for i, x in enumerate(xs): jackal(c, x, y, s * (.95 - .08 * (i % 2)), t + i * .7, seed=i + 2, **kw)

def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); jg, sh = R.tk("jaggu"), R.tk("sher")
    J = lambda x, y, s, **kw: jackal(c, x, y, s, t, **{"talk": jg, **kw})
    if scene == "title":
        bg_rock(c, t); glow(c, 960, 700, 460, "#8fd0ff", .5); J(960, 890, 1.35, blue=1, crown=True, mood="happy", arms="up"); lion(c, 330, 885, .85, t, mood="happy"); elephant(c, 1650, 860, .8, t, face=-1, trunk="up", mood="happy"); monkey(c, 1290, 890, .95, t, face=-1, arms="up", mood="happy"); rabbit(c, 660, 890, .95, t, wave=True, mood="happy")
        sparkles(c, 960, 260, t, n=14, spread=620, seed=5); c.save(); c.translate(0, -45); title_card(c, t, lt, LB); c.restore(); confetti(c, t, .3, 960, 300); return
    if scene == "meet":
        bg_forest(c, t); J(1050, 885, 1.6, arms="wave", mood="happy"); rabbit(c, 1480, 885, .95, t, face=-1, mood="smile", cc=FAMILY[2]); sparkles(c, 1050, 420, t, n=8, spread=300, seed=3); return
    if scene == "wish":
        bg_forest(c, t); J(960, 885, 1.6, mood="smile", arms="sorry"); crown_dream(c, 1390, 350, t); return
    if scene == "village":
        bg_dyer(c, t); J(-150 + 900 * ease(p * 1.05), 890, 1.35, walk=1 if p < .95 else 0); dye_pot(c, 1280, 880, .95, "#ff4d6d"); dye_pot(c, 1530, 890, 1.15); return
    if scene == "dyer":
        bg_dyer(c, t); J(560, 890, 1.35, mood="smile", arms="point"); [dye_pot(c, x, 885, s, cc) for x, s, cc in ((950, 1.0, "#ff4d6d"), (1230, 1.0, "#ffc23d"), (1540, 1.3, "#2f7bff"))]; glow(c, 1540, 670, 190, "#5aa8ff", .5); sparkles(c, 1540, 620, t, n=8, spread=170, seed=6); return
    if scene == "spill":
        t0 = d * .42; q = lt - t0; bg_dyer(c, t); dye_pot(c, 1540, 880, 1.0, "#ffc23d"); tip = 1.15 * ease(q / .4); jx = 420 + 430 * ease(lt / t0)
        if q > .25: puddle(c, 900, 890, 370 * ease((q - .25) / .6), 46 * ease((q - .25) / .6), t)
        dye_pot(c, 1200, 880, 1.4, tip=tip, full=q < .5)
        J(jx, 890, 1.45, walk=1 if q < 0 else 0, mood="smile" if q < 0 else "shock", arms="down" if q < 0 else "up", blue=ease((q - .3) / .6))
        if .1 < q < .95:
            z = ease((q - .1) / .3); c.move_to(1075, 610); c.curve_to(1000, 520, 900, 420 + 60 * z, 760, 560 + 260 * z); c.curve_to(860, 640 + 180 * z, 960, 640 + 200 * z, 1070, 700); c.close_path(); P = c.copy_path(); c.new_path(); c.push_group(); c.append_path(P); c.set_source(vgrad(c, 450, 880, [(0, "#8fd0ff"), (1, "#1f5ae0")])); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(min(1, (.95 - q) / .25))
        if q > .2:
            rnd = random.Random(4); z = q - .2
            for i in range(46): a = rnd.uniform(-2.9, -.25); v = rnd.uniform(250, 780); py = 720 + math.sin(a) * v * z + 700 * z * z; (col(c, ("#5aa8ff", "#2f7bff", "#a8d8ff")[i % 3]), c.arc(900 + math.cos(a) * v * z, py, rnd.uniform(8, 20), 0, TAU), c.fill()) if py < 900 else None
        return
    if scene == "pond":
        bg_pond(c, t); X, Y, S = 900, 790, 1.35
        c.save(); ell(c, 1150, 830, 632, 118); c.clip(); c.push_group(); c.save(); c.translate(X, 745); c.scale(1, -.42); jackal(c, 5 * math.sin(t * 3), 0, S, t, blue=1, mood="shock", arms="up", shadow=False, talk=jg); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(.6); c.restore()
        J(X, 742, S, blue=1, mood="shock", arms="up"); text_at(c, "!", 1230, 330, 170); sparkles(c, X, 420, t, n=9, spread=280, seed=7); return
    if scene == "amazed":
        bg_run(c, t, 0); J(330, 888, 1.3, blue=1, mood="smile"); glow(c, 330, 680, 300, "#8fd0ff", .35); crowd(c, t); [text_at(c, "?", x, 330 + 24 * math.sin(t * 3 + i) + 50 * (i % 2), 130) for i, x in enumerate((900, 1130, 1420, 1700))]; return
    if scene == "claim":
        bg_rock(c, t); light_shafts(c, t, (120, 260), bottom=540, width=170, slant=60, rgbh="#bfe4ff", a=.4); J(340, 524, 1.15, blue=1, arms="point" if p < .5 else "hip"); crowd(c, t); sparkles(c, 340, 250, t, n=10, spread=260, seed=8); return
    if scene == "crowned":
        bg_rock(c, t); seat(c, 340, 530); q = ease(lt / (d * .5)); J(340, 524, 1.1, blue=1, crown=q >= 1, mood="happy", arms="up" if q >= 1 else "down")
        if q < 1: flower_crown(c, 340, 40 + 145 * q, 68)
        crowd(c, t, mood="happy", up=q >= 1); confetti(c, t, T + d * .5, 420, 320, seed=k); hearts(c, 700, 420, t, 5); return
    if scene == "served":
        bg_rock(c, t); seat(c, 340, 530); J(340, 524, 1.1, blue=1, crown=True, mood="happy", arms="hip"); elephant(c, 1130, 870, 1.05, t, face=-1, trunk="up", mood="smile"); a = -.75 + .28 * math.sin(t * 3.4)
        leaf_fan(c, 795, 470, .95, a); [(c.set_source_rgba(1, 1, 1, .5 * (1 - z)), c.set_line_width(6), c.move_to(600 - 90 * z, 300 + i * 50), c.curve_to(570 - 90 * z, 285 + i * 50, 540 - 90 * z, 315 + i * 50, 500 - 90 * z, 300 + i * 50), c.stroke()) for i in range(4) for z in ((t * .9 + i * .25) % 1,)]
        monkey(c, 1590, 890, 1.15, t, face=-1, mood="happy", arms="offer"); fruit_plate(c, 1435, 735, .95); sparkles(c, 1430, 640, t, n=5, spread=130, seed=9); return
    if scene == "send":
        bg_rock(c, t); seat(c, 340, 530); J(340, 524, 1.1, blue=1, crown=True, mood="sad", arms="point"); pack(c, t, (1050, 1300, 1550), s=1.15, face=-1, mood="sad"); return
    if scene == "lonely":
        bg_run(c, t, 0); [jackal(c, 700 + i * 290 + 330 * p, 885, 1.2 - .1 * (i % 2), t + i * .7, seed=i + 2, mood="sad", walk=.7) for i in range(3)]
        rabbit(c, 260, 890, 1.0, t, mood="sad"); return
    if scene in ("moon", "howl", "rain", "reveal"):
        bg_night(c, t); moon_face(c, 1330, 210, 125, t)
        if scene == "moon":
            J(490, 508, 1.05, blue=1, crown=True, mood="smile"); rock = [(1230, .42), (1400, .46), (1570, .42)]
            [jackal(c, x, 655, s, t + i, face=-1, howl=.7 + .3 * math.sin(t * 2 + i), seed=i + 2) for i, (x, s) in enumerate(rock)]; notes(c, 1150, 560, t, 7, up=330); return
        if scene == "howl":
            h = ease((lt - d * .3) / .5); J(490, 508, 1.15, blue=1, crown=True, howl=h, arms="down" if h < .5 else "up", mood="smile"); notes(c, 640, 330, t, 8, up=270) if h > .5 else None
            rabbit(c, 960, 890, 1.0, t, face=-1, mood="smile"); deer(c, 1230, 875, .8, t, face=-1); lion(c, 1610, 880, .85, t, face=-1); [text_at(c, "?", x, y, 100) for x, y in ((960, 520), (1240, 440))] if h > .9 else None; return
        b = 1 - ease((lt - d * .35) / (d * .5)) if scene == "rain" else 0
        [cloud(c, x + 20 * math.sin(t + x), 45, 1.3, .8) for x in (130, 820, 1080)] if scene == "rain" else None
        J(490, 508, 1.1, blue=b, wash=True, crown=scene == "rain" and p < .4, mood="shock" if scene == "rain" else "sad", arms="up" if scene == "rain" else "sorry")
        if scene == "rain":
            rainfall(c, t)
            for i in range(9): q = (t * 1.3 + i / 9) % 1; col(c, "#3a8aff", (1 - q) * (b > .02)); ell(c, 420 + i * 18, 430 + 330 * q, 8, 14); c.fill()
            rabbit(c, 1000, 890, 1.0, t, face=-1, mood="smile"); elephant(c, 1500, 865, .95, t, face=-1); return
        rabbit(c, 900, 890, .95, t, face=-1, mood="happy"); deer(c, 1110, 875, .75, t, face=-1); lion(c, 1430, 880, 1.0, t, face=-1, talk=sh); monkey(c, 1760, 890, .9, t, face=-1, mood="shock"); text_at(c, "!", 1130, 420, 140); return
    if scene in ("sorry", "kind"):
        bg_night(c, t); moon_face(c, 1050, 190, 110, t); so = scene == "sorry"; lion(c, 1480, 885, 1.15, t, face=-1, talk=sh, mood="smile"); J(1030, 890, 1.35, mood="sad" if so else "smile", arms="sorry", face=1); rabbit(c, 690, 890, .85, t, mood="smile" if so else "happy")
        if not so: hearts(c, 1230, 480, t, 7); sparkles(c, 1230, 430, t, n=7, spread=260, seed=8)
        return
    if scene == "hug":
        bg_run(c, t, 0); e = ease(lt / (d * .45)); hp = "happy" if p > .45 else "smile"; pack(c, t, (1235, 1550), s=1.3, face=-1, mood=hp, arms="offer"); jackal(c, 560, 890, 1.2, t, seed=5, mood=hp, arms="offer"); J(-100 + 1000 * e, 890, 1.4, mood="happy" if p > .4 else "sad", walk=1 if e < 1 else 0, arms="up" if e >= 1 else "down")
        if p > .45: hearts(c, 900, 480, t, 10); confetti(c, t, T + d * .47, 900, 450, seed=k)
        return
    if scene == "song":
        bg_night(c, t); moon_face(c, 1050, 190, 130, t, mood="smile"); h = .55 + .45 * math.sin(t * 2.4); J(490, 508, 1.1, howl=h, arms="up", mood="happy"); [jackal(c, x, 890, 1.0, t + i * .5, howl=.55 + .45 * math.sin(t * 2.4 + i), seed=i + 3, face=-1) for i, x in enumerate((850, 1060))]
        lion(c, 1400, 880, .8, t, face=-1, mood="happy"); elephant(c, 1760, 860, .78, t, face=-1, trunk="up", mood="happy"); rabbit(c, 680, 895, .75, t, mood="happy", wave=True); notes(c, 620, 340, t, 7); notes(c, 1200, 560, t, 7, seed=6); confetti(c, t, T + .5, 1000, 420, seed=k); sparkles(c, 960, 330, t, n=12, spread=600, seed=15); return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); jackal(c, 260, 960, 1.5, t, blue=1, crown=True); jackal(c, 1670, 960, 1.5, t, face=-1, mood="happy", arms="wave")
        text(c, LB["moral"], 200, 120, (1, .9, .3)); text(c, LB["moral_text"], 400, 70, (1, 1, 1), maxw=980); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
    raise ValueError(scene)
