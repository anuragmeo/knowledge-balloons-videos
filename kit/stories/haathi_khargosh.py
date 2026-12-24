# Scenes for the Hitopadesha tale "The Elephants and the Rabbits" (हाथी और खरगोश - चाँद की झील).
# Scene names: title, lake, rabbits, dry, thirsty, ele_king, ele_walk, splash, stomp, worry, plan,
# rock, rock_talk, rock_plead, ele_meet, reflect, touch, shiver, sorry, newpath, party, moral, end.
# Speakers: vijay (clever rabbit), gajraj (elephant king), none.
# Reusable: elephant() (trunk poses down/up/out/salute), rabbit(), burrow(), moon_face(), moon_reflection(),
# palm(), backgrounds bg_lake(), bg_dry(), bg_night(), bg_shore().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from kabootar_chuha import cloud, hills, flowers, bush_tree, sky_grad, text_at, hearts

LINE = (.2, .16, .32)

# ---------------- characters ----------------
TRUNKS = {  # bezier from the middle of the face, in elephant units (facing right)
    "down": ((165, -285), (172, -190), (160, -110), (222, -92)),
    "up": ((165, -285), (190, -150), (330, -230), (285, -440)),
    "out": ((165, -285), (185, -150), (240, -80), (312, 6)),
    "salute": ((165, -285), (195, -110), (375, -190), (268, -395)),
}

def trunk_path(pose, t, seed=0):
    a, b, e, f = TRUNKS[pose]; sw = 10 * math.sin(t * 1.8 + seed)
    pts = []
    for i in range(25):
        q = i / 24; u = 1 - q
        pts.append(tuple(u ** 3 * a[j] + 3 * u * u * q * b[j] + 3 * u * q * q * e[j] + q ** 3 * f[j] + (sw * q * q if j == 0 else 0) for j in (0, 1)))
    return pts

def elephant(c, x, y, s, t, face=1, trunk="down", talk=0.0, mood="smile", king=False, seed=0, walk=0.0, cc="#8fa3dc"):
    """x, y = ground point under the body. The body spans about 420*s wide and 430*s tall."""
    bob = math.sin(t * 2.2 + seed) * 4 + abs(math.sin(t * 5 + seed)) * 12 * walk
    c.save(); c.translate(x, y); c.scale(face * s, s)
    c.save(); c.scale(1, .16); g = cairo.RadialGradient(0, 0, 0, 0, 0, 260); g.add_color_stop_rgba(0, 0, 0, .1, .4); g.add_color_stop_rgba(1, 0, 0, .1, 0); c.set_source(g); c.arc(0, 0, 260, 0, TAU); c.fill(); c.restore()
    def leg(lx, far, ph):
        dx = 26 * math.sin(t * 5 + seed + ph) * walk; up = max(0, math.cos(t * 5 + seed + ph)) * 16 * walk
        rrect(c, lx + dx - 40, -165 - up, 80, 165, 26); fill_outline(c, shade(cc, .72 if far else .92), line=LINE, lw=5)
        for k in (-1, 0, 1): col(c, "#fff3e0", .95 if not far else .6); ell(c, lx + dx + k * 22, -9 - up, 10, 9); c.fill()
    leg(-70, True, math.pi); leg(95, True, 0)
    c.translate(0, -bob)
    c.set_source_rgb(*shade(cc, .75)); c.set_line_width(11); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-190, -240); c.curve_to(-235, -210, -225, -160, -238 + 14 * math.sin(t * 3 + seed), -125); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    col(c, "#4a4470"); ell(c, -238 + 14 * math.sin(t * 3 + seed), -116, 12, 20); c.fill()
    c.translate(0, bob); leg(-135, False, 0); leg(45, False, math.pi); c.translate(0, -bob)
    gb = cairo.RadialGradient(-60, -290, 20, -20, -215, 215); gb.add_color_stop_rgb(0, *shade(cc, 1.4)); gb.add_color_stop_rgb(.6, *hx(cc)); gb.add_color_stop_rgb(1, *shade(cc, .75))
    ell(c, -30, -225, 190, 138); fill_outline(c, gb, line=LINE, lw=5)
    if king:  # royal cloth over the back
        c.save(); ell(c, -30, -225, 188, 136); c.clip()
        c.move_to(-125, -400); c.line_to(35, -400); c.curve_to(50, -300, 45, -220, 30, -160); c.line_to(-120, -160); c.curve_to(-135, -220, -140, -300, -125, -400); c.close_path()
        c.set_source(vgrad(c, -360, -160, [(0, "#ff4d7a"), (1, "#b0124a")])); c.fill_preserve(); col(c, "#ffd23f"); c.set_line_width(14); c.stroke()
        for k in range(3): star4(c, -95 + k * 50, -255, 20, 1, "#ffe58a")
        for k in range(6): col(c, "#ffd23f"); c.arc(-112 + k * 27, -150, 9, 0, TAU); c.fill()
        c.restore()
    # ears, head
    hx_, hy = 165, -315; fl = 1 + .1 * math.sin(t * 3 + seed)
    for sg in (-1, 1):
        ell(c, hx_ + sg * 118 * fl, hy + 6, 74 * fl, 96); fill_outline(c, shade(cc, .95), line=LINE, lw=5)
        ell(c, hx_ + sg * 118 * fl, hy + 12, 50 * fl, 70); c.set_source(vgrad(c, hy - 60, hy + 80, [(0, "#ffc4dc"), (1, "#ff8fb8")])); c.fill()
    gh = cairo.RadialGradient(hx_ - 30, hy - 45, 10, hx_, hy, 125); gh.add_color_stop_rgb(0, *shade(cc, 1.5)); gh.add_color_stop_rgb(1, *hx(cc))
    c.save(); c.translate(hx_, hy); c.scale(1, 1.04); c.arc(0, 0, 104, 0, TAU); c.restore(); fill_outline(c, gh, line=LINE, lw=5)
    for sg in (-1, 1): glow(c, hx_ + sg * 62, hy + 32, 30, "#ff6f9a", .55)
    # mouth sits behind the trunk
    if talk > .05 or mood == "happy":
        op = max(talk, .55 if mood == "happy" else 0); c.save(); c.translate(hx_, hy + 46); c.scale(1, .45 + .6 * op); c.arc(0, 0, 55, 0, math.pi); c.close_path(); c.restore(); fill_outline(c, hx("#8a1a3a"), line=LINE, lw=4)
    else:
        c.set_source_rgb(*hx("#4a2a5a")); c.set_line_width(6)
        if mood == "sad": c.arc(hx_, hy + 95, 52, math.pi * 1.2, math.pi * 1.8)
        else: c.arc(hx_, hy + 28, 54, .3, math.pi - .3)
        c.stroke()
    for sg in (-1, 1):  # tusks
        c.move_to(hx_ + sg * 34, hy + 46); c.curve_to(hx_ + sg * 40, hy + 86, hx_ + sg * 62, hy + 92, hx_ + sg * 74, hy + 74); c.curve_to(hx_ + sg * 66, hy + 74, hx_ + sg * 60, hy + 62, hx_ + sg * 58, hy + 44); c.close_path(); fill_outline(c, hx("#fffbea"), line=LINE, lw=3)
    # trunk: tapered tube with wrinkles
    P = trunk_path(trunk, t, seed); L, Rr = [], []
    for i, (px, py) in enumerate(P):
        q = i / 24; ax, ay = P[max(i - 1, 0)]; bx, by = P[min(i + 1, 24)]; d = math.hypot(bx - ax, by - ay) or 1; w = 40 - 19 * q
        L.append((px - (by - ay) / d * w, py + (bx - ax) / d * w)); Rr.append((px + (by - ay) / d * w, py - (bx - ax) / d * w))
    root = cairo.LinearGradient(0, -285, 0, -215); root.add_color_stop_rgba(0, *shade(cc, 1.12), 0); root.add_color_stop_rgba(1, *shade(cc, 1.12), 1)
    for a_, b_, src in ((0, 6, root), (5, 25, None)):  # fade the root into the face, the rest is solid
        c.move_to(*L[a_])
        for q_ in L[a_ + 1:b_] + Rr[a_:b_][::-1]: c.line_to(*q_)
        c.set_source(src) if src else c.set_source_rgb(*shade(cc, 1.12)); c.fill()
    c.set_source_rgba(*LINE, .85); c.set_line_width(5); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*L[4])
    for q_ in L[5:]: c.line_to(*q_)
    for q_ in reversed(Rr[4:]): c.line_to(*q_)
    c.stroke(); c.set_source_rgba(*LINE, .3); c.set_line_width(4)
    for i in range(7, 23, 3): c.move_to(*L[i]); c.line_to(*Rr[i]); c.stroke()
    ex, ey = P[-1]; col(c, "#ff9fc0"); c.arc(ex, ey, 11, 0, TAU); c.fill()
    # eyes
    blink = (int(t * 10 + seed * 9) % 43) in (0, 1)
    for sg in (-1, 1): eye(c, hx_ + sg * 50, hy - 22, 1.15, 1, blink, iris="#4a3a9a")
    c.set_source_rgb(.22, .16, .35); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):
        bx = hx_ + sg * 50
        if mood == "sad": c.move_to(bx - sg * 18, hy - 72); c.line_to(bx + sg * 16, hy - 58)
        else: c.arc(bx, hy - 46, 22, math.pi * 1.25, math.pi * 1.75)
        c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    if king:  # crown and forehead jewel
        cy = hy - 96; c.move_to(hx_ - 66, cy + 14)
        for px, py in ((-74, -52), (-36, -18), (0, -74), (36, -18), (74, -52), (66, 14)): c.line_to(hx_ + px, cy + py)
        c.close_path(); fill_outline(c, vgrad(c, cy - 70, cy + 14, [(0, "#fff3a0"), (1, "#f2a516")]), line=(.55, .32, .05), lw=5)
        for px, py, jc in ((-74, -52, "#3dd6ff"), (0, -74, "#ff2d5e"), (74, -52, "#3dd6ff")): glow(c, hx_ + px, cy + py, 30, jc, .6); col(c, jc); c.arc(hx_ + px, cy + py, 11, 0, TAU); c.fill()
        col(c, "#ff2d5e"); c.arc(hx_, cy - 6, 12, 0, TAU); c.fill()
    else:  # painted forehead flower
        for k in range(5): a = k * TAU / 5 - math.pi / 2; col(c, "#ffd23f"); c.arc(hx_ + 12 * math.cos(a), hy - 70 + 12 * math.sin(a), 8, 0, TAU); c.fill()
        col(c, "#ff5d8f"); c.arc(hx_, hy - 70, 7, 0, TAU); c.fill()
    c.restore()

def rabbit(c, x, y, s, t, face=1, talk=0.0, mood="smile", hero=False, seed=0, wave=False, hop=0.0, cc="#ffffff"):
    """x, y = ground point. About 290*s tall including the ears."""
    y0 = y; y -= abs(math.sin(t * 5 + seed)) * 60 * hop * s
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 75); g.add_color_stop_rgba(0, 0, 0, .05, .35); g.add_color_stop_rgba(1, 0, 0, .05, 0)
    c.save(); c.translate(x, y0); c.scale(s, .2 * s); c.set_source(g); c.arc(0, 0, 75, 0, TAU); c.fill(); c.restore()
    c.save(); c.translate(x, y - (math.sin(t * 3 + seed) * 2 + 2) * s); c.scale(face * s, s); ln = (.35, .2, .28); dk = shade(cc, .82)
    c.arc(-50, -40, 20, 0, TAU); fill_outline(c, hx("#ffffff"), line=ln, lw=3)
    for sg in (-1, 1): ell(c, sg * 28 + 4, -10, 30, 13); fill_outline(c, hx(cc), line=ln, lw=3.5)
    ell(c, 0, -58, 48, 54); fill_outline(c, vgrad(c, -110, 0, [(0, cc), (1, "#%02x%02x%02x" % tuple(int(v * 255) for v in dk))]), line=ln, lw=3.5)
    col(c, "#fff4ea"); ell(c, 4, -48, 30, 36); c.fill()
    droop = .55 if mood == "sad" else 0
    for sg in (-1, 1):  # ears
        c.save(); c.translate(sg * 24, -178); c.rotate(sg * (.16 + droop) + .07 * math.sin(t * 2.5 + seed + sg))
        ell(c, 0, -48, 18, 58); fill_outline(c, hx(cc), line=ln, lw=3.5); ell(c, 0, -44, 9, 42); col(c, "#ff9fc0"); c.fill(); c.restore()
    gh = cairo.RadialGradient(-14, -160, 5, 0, -145, 66); gh.add_color_stop_rgb(0, *shade(cc, 1.2)); gh.add_color_stop_rgb(1, *shade(cc, .9))
    ell(c, 0, -145, 58, 52); fill_outline(c, gh, line=ln, lw=3.5)
    for sg in (-1, 1): glow(c, sg * 36 + 3, -128, 16, "#ff5d8f", .6)
    blink = (int(t * 10 + seed * 7) % 41) in (0, 1)
    for sg in (-1, 1): eye(c, sg * 25 + 4, -147, .74, 1, blink, iris="#7a2a5a" if not hero else "#2a6aa8")
    c.set_source_rgb(*ln); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):
        if mood == "sad": c.move_to(sg * 15 + 4, -180); c.line_to(sg * 35 + 4, -172)
        else: c.new_sub_path(); c.arc(sg * 27 + 4, -166, 13, math.pi * 1.2, math.pi * 1.8)
        c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    col(c, "#ff6f9a"); ell(c, 4, -128, 7, 5); c.fill()
    if talk > .05 or mood == "happy":
        op = max(talk, .4 if mood == "happy" else 0); c.save(); c.translate(4, -120); c.scale(1, .5 + op); c.arc(0, 0, 13, 0, math.pi); c.close_path(); c.restore(); col(c, "#8a1a3a"); c.fill()
    else:
        c.set_source_rgb(*hx("#8a1a3a")); c.set_line_width(3.5)
        if mood == "sad": c.arc(4, -106, 10, math.pi * 1.2, math.pi * 1.8)
        else: c.arc(4, -122, 10, .4, math.pi - .4)
        c.stroke()
    col(c, "#ffffff"); c.rectangle(-1, -120, 5, 8); c.rectangle(5, -120, 5, 8); c.fill()
    if hero:  # Vijay's scarf
        c.move_to(-36, -103); c.curve_to(-14, -86, 18, -86, 40, -103); c.line_to(36, -84); c.curve_to(14, -70, -12, -70, -34, -84); c.close_path(); fill_outline(c, hx("#ff4d3d"), line=ln, lw=3)
        c.move_to(-28, -86); c.curve_to(-50, -70, -58, -66, -74 + 6 * math.sin(t * 5), -72 + 8 * math.sin(t * 4)); c.line_to(-66, -48); c.curve_to(-50, -48, -36, -60, -18, -78); c.close_path(); fill_outline(c, hx("#ff7a2e"), line=ln, lw=3)
    for sg in (-1, 1):  # paws
        c.save(); c.translate(sg * 36, -82); c.rotate(-sg * ((2.3 + .3 * math.sin(t * 9)) if (wave and (sg > 0 or hop)) else -.35 + .1 * math.sin(t * 3)))
        rrect(c, -10, 0, 20, 40, 10); fill_outline(c, hx(cc), line=ln, lw=3); c.restore()
    c.restore()

FAMILY = ("#ffffff", "#e8c39a", "#c9c4d8", "#ffe0c0", "#d9a878")

def burrow(c, x, y, s, broken=False, t=0.0):
    """Little grassy rabbit home with a round door."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if broken: c.rotate(-.05); c.scale(1.08, .68)
    c.move_to(-120, 0); c.curve_to(-115, -170, 115, -170, 120, 0); c.close_path(); fill_outline(c, vgrad(c, -130, 0, [(0, "#8fe070"), (1, "#3f9a45")]), line=(.12, .3, .12), lw=5)
    rrect(c, 44, -178, 30, 60, 6); fill_outline(c, hx("#ff8a5a"), line=(.4, .15, .1), lw=4)
    c.new_path(); c.arc(-8, -40, 42, math.pi, TAU); c.line_to(34, 0); c.line_to(-50, 0); c.close_path(); fill_outline(c, vgrad(c, -80, 0, [(0, "#ffb04a"), (1, "#c8641e")]), line=(.4, .2, .08), lw=5)
    col(c, "#fff3a0"); c.arc(20, -32, 5, 0, TAU); c.fill()
    c.arc(72, -62, 17, 0, TAU); fill_outline(c, hx("#fff0a0"), line=(.4, .2, .08), lw=4)
    for k in range(5): col(c, ("#ff5d8f", "#ffd23f", "#ffffff")[k % 3]); c.arc(-92 + k * 46, -8 - 90 * math.sin(math.pi * (k + .4) / 5), 7, 0, TAU); c.fill()
    if broken:
        c.set_source_rgba(.25, .12, .05, .9); c.set_line_width(6)
        for x0 in (-60, 45): c.move_to(x0, -118); c.line_to(x0 + 16, -92); c.line_to(x0 - 6, -72); c.line_to(x0 + 12, -46); c.stroke()
    c.restore()

def dust(c, x, y, t, n=8, seed=1, cc="#fff0d0"):
    rnd = random.Random(seed)
    for i in range(n): q = (t * 1.1 + rnd.random()) % 1; col(c, cc, .6 * (1 - q)); c.arc(x + rnd.uniform(-1, 1) * (50 + 150 * q), y - 60 * q * rnd.random(), 14 + 34 * q, 0, TAU); c.fill()

def palm(c, x, y, s, a="#2f9a5c", b="#5cd07f"):
    c.set_source(vgrad(c, y - 380 * s, y, [(0, "#b98450"), (1, "#6b4526")])); c.move_to(x - 20 * s, y); c.curve_to(x - 12 * s, y - 180 * s, x + 10 * s, y - 280 * s, x + 26 * s, y - 370 * s); c.line_to(x + 48 * s, y - 365 * s); c.curve_to(x + 34 * s, y - 270 * s, x + 16 * s, y - 160 * s, x + 22 * s, y); c.close_path(); c.fill()
    for k in range(8):
        an = math.pi * (.95 + k * .16); ex, ey = x + 36 * s + 190 * s * math.cos(an), y - 370 * s + 110 * s * math.sin(an) + 70 * s
        c.move_to(x + 36 * s, y - 372 * s); c.curve_to(x + 36 * s + 90 * s * math.cos(an), y - 430 * s + 90 * s * math.sin(an), ex, ey - 60 * s, ex, ey); c.curve_to(ex - 20 * s * math.cos(an), ey - 40 * s, x + 36 * s + 60 * s * math.cos(an), y - 370 * s + 50 * s * math.sin(an), x + 36 * s, y - 372 * s); col(c, a if k % 2 else b); c.fill()

# ---------------- backgrounds ----------------
def water_ell(c, cx, cy, rx, ry, top, bot, rim):
    ell(c, cx, cy + 8, rx + 26, ry + 20); col(c, rim); c.fill(); ell(c, cx, cy, rx, ry); c.set_source(vgrad(c, cy - ry, cy + ry, [(0, top), (1, bot)])); c.fill()

def lotus(c, x, y, s, cc="#ff7ab8"):
    col(c, "#2fa866"); ell(c, x, y + 8 * s, 58 * s, 15 * s); c.fill()
    for k, a in enumerate((-1.0, 1.0, -.5, .5, 0)): c.save(); c.translate(x, y + 4 * s); c.rotate(a); ell(c, 0, -26 * s, 12 * s, 28 * s); c.restore(); fill_outline(c, shade(cc, 1.05 + .12 * (k % 3)), line=(.6, .15, .4), lw=2)

def lake_static(c):
    sky_grad(c, 620)
    for cx, cy, s in ((380, 130, 1.0), (900, 90, .8), (1300, 200, .7)): cloud(c, cx, cy, s)
    hills(c, 470, ("#9be6b4", "#6fd38a"))
    for i in range(12): bush_tree(c, 40 + i * 170, 590 + (i % 2) * 14, .75 + .18 * (i % 3))
    c.set_source(vgrad(c, 570, H, [(0, "#a0e676"), (1, "#3f9a45")])); c.rectangle(0, 575, W, H); c.fill()
    water_ell(c, 1000, 690, 640, 88, "#8fe9ff", "#1f8ee0", "#e8d08a"); palm(c, 150, 720, 1.1); palm(c, 1790, 730, 1.2)
    for x, y, s, cc in ((620, 690, .8, "#ff7ab8"), (1380, 715, .9, "#ffffff"), (1190, 655, .6, "#ff7ab8")): lotus(c, x, y, s, cc)
    flowers(c, 800, 1060, 46, seed=4)

def ripples(c, cx, cy, rx, ry, t, a=.5):
    c.save(); ell(c, cx, cy, rx, ry); c.clip(); c.set_line_width(4)
    for r in range(6):
        y = cy - ry + (r + .6) * ry / 3; c.set_source_rgba(1, 1, 1, a)
        for x in range(int(cx - rx) - 200, int(cx + rx), 230): xx = x + (t * 26 * (1 + r * .2) + r * 90) % 230; c.move_to(xx, y); c.curve_to(xx + 25, y - 7, xx + 55, y + 7, xx + 80, y); c.stroke()
    c.restore()

def bg_lake(c, t):
    c.set_source_surface(cached("hk_lake", lake_static)); c.paint(); ripples(c, 1000, 690, 640, 88, t)
    light_shafts(c, t, (1050, 1400), bottom=900, width=190, slant=-300, rgbh="#fff6c8", a=.12); rnd = random.Random(3)
    for i in range(9): a = .5 + .5 * math.sin(t * 3 + i * 1.7); star4(c, rnd.uniform(480, 1500), rnd.uniform(630, 750), 14 * a + 3, a)
    for k, cc in enumerate(("#ff6fa8", "#ffd23f", "#7fd0ff")): butterfly(c, 420 + k * 520 + 110 * math.sin(t * .6 + k), 560 + 50 * math.sin(t * 1.1 + k * 2), t + k, cc)
    motes(c, t, 22, seed=31, area=(0, 100, W, 820))

def homes(c, t, broken=(), xs=(250, 560, 1400, 1700)):
    for i, x in enumerate(xs): burrow(c, x, 850 + 14 * (i % 2), .85, broken=i in broken, t=t)

def dry_static(c):
    c.set_source(vgrad(c, 0, 640, [(0, "#ff9a3c"), (.6, "#ffc96a"), (1, "#fff0b8")])); c.paint()
    for k, cc in enumerate(("#eab070", "#d99a58")):
        col(c, cc); c.move_to(0, H)
        for x in range(0, W + 80, 80): c.line_to(x, 520 + k * 50 - 45 * math.sin(x / 300 + k * 2))
        c.line_to(W, H); c.close_path(); c.fill()
    c.set_source(vgrad(c, 610, H, [(0, "#f2c07a"), (1, "#c07f42")])); c.rectangle(0, 620, W, H); c.fill()
    water_ell(c, 1430, 745, 330, 50, "#c99a62", "#a9764a", "#e2b070"); water_ell(c, 1450, 755, 90, 13, "#8fd0e0", "#5aa8c8", "#8a5a34")
    rnd = random.Random(2); c.set_source_rgba(.45, .25, .1, .55); c.set_line_width(5)
    for i in range(34):
        x, y = rnd.uniform(0, W), rnd.uniform(700, 1060); c.move_to(x, y)
        for _ in range(3): x += rnd.uniform(-60, 70); y += rnd.uniform(-16, 22); c.line_to(x, y)
        c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for x, y, s in ((230, 700, 1.2), (1120, 640, .7), (1770, 690, 1.0)):
        c.set_source_rgb(*hx("#7a4a2a"))
        for w, pts in ((30, ((0, 0), (0, -230))), (17, ((0, -140), (-90, -250))), (17, ((0, -180), (85, -300))), (11, ((-52, -205), (-60, -290))), (11, ((48, -248), (120, -260))), (13, ((0, -225), (-25, -330)))):
            c.set_line_width(w * s); c.move_to(x + pts[0][0] * s, y + pts[0][1] * s); c.line_to(x + pts[1][0] * s, y + pts[1][1] * s); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

def bg_dry(c, t):
    c.set_source_surface(cached("hk_dry", dry_static)); c.paint(); glow(c, 960, 170, 420, "#fff6b0", .6 + .06 * math.sin(t * 3)); col(c, "#fffbe0"); c.arc(960, 170, 85, 0, TAU); c.fill()
    c.set_line_width(5)
    for r in range(3):  # heat shimmer
        c.set_source_rgba(1, 1, .9, .28); c.move_to(0, 590 + r * 14)
        for x in range(0, W + 30, 30): c.line_to(x, 590 + r * 14 + 6 * math.sin(x / 50 + t * 4 + r))
        c.stroke()
    motes(c, t, 26, seed=9, rgbh="#fff0b0")

def moon_face(c, x, y, r, t, mood="smile", halo=.55):
    glow(c, x, y, r * 3.4, "#cfdcff", halo); glow(c, x, y, r * 1.7, "#fff6d0", halo)
    g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r); g.add_color_stop_rgb(0, *hx("#fffdf0")); g.add_color_stop_rgb(1, *hx("#ffe9a0")); c.set_source(g); c.arc(x, y, r, 0, TAU); c.fill()
    col(c, "#e8cf8a", .5)
    for dx, dy, q in ((-.55, -.45, .15), (.6, .35, .12), (.45, -.6, .1), (-.5, .55, .09)): c.arc(x + dx * r, y + dy * r, q * r, 0, TAU); c.fill()
    for sg in (-1, 1): glow(c, x + sg * r * .45, y + r * .2, r * .22, "#ff7a9a", .5); eye(c, x + sg * r * .28, y - r * .08, r / 105, 0, (int(t * 10) % 45) in (0, 1), iris="#4a5ac8")
    c.set_source_rgb(*hx("#a8623a")); c.set_line_width(r * .06)
    if mood == "angry":
        c.arc(x, y + r * .52, r * .2, math.pi * 1.2, math.pi * 1.8); c.stroke()
        for sg in (-1, 1): c.move_to(x + sg * r * .12, y - r * .3); c.line_to(x + sg * r * .45, y - r * .44); c.stroke()
    else: c.arc(x, y + r * .18, r * .25, .4, math.pi - .4); c.stroke()

def moon_reflection(c, x, y, r, t, wob=0.0, mood="smile"):
    """Moon mirrored in the water, cut in strips that slide sideways; wob 0 = nearly still."""
    glow(c, x, y, r * 2.2, "#fff0c0", .4); n = 18; h = 2 * r / n
    for i in range(n):
        c.save(); c.rectangle(x - 3 * r, y - r + i * h, 6 * r, h + .7); c.clip(); c.translate((4 + 20 * wob) * math.sin(t * (3 + 4 * wob) + i * .7), 0); moon_face(c, x, y, r, t, mood, halo=0); c.restore()
    for k in range(5): c.set_source_rgba(1, .97, .8, .4); w_ = r * (1.7 - k * .2) + 14 * math.sin(t * 3 + k); rrect(c, x - w_ / 2, y + r + 8 + k * 15, w_, 5, 2); c.fill()

def night_sky(c, t, y1=520):
    rnd = random.Random(5)
    for i in range(80):
        x, y, ph = rnd.uniform(0, W), rnd.uniform(0, y1), rnd.uniform(0, TAU); tw = .5 + .5 * math.sin(t * 2.5 + ph)
        if i % 8 == 0: star4(c, x, y, 9 + 7 * tw, tw)
        else: c.set_source_rgba(1, 1, .9, .3 + .7 * tw); c.arc(x, y, 2.4, 0, TAU); c.fill()

NTREE = ("#1f5a78", "#2a7088", "#3f8f9a")
def night_base(c):
    c.set_source(vgrad(c, 0, 640, [(0, "#141452"), (.55, "#3a2a94"), (1, "#8f55c8")])); c.paint(); hills(c, 500, ("#4a4aa8", "#37499a"))
    for i in range(12): bush_tree(c, 30 + i * 172, 610 + (i % 2) * 14, .8 + .2 * (i % 3), NTREE)

def night_static(c):
    night_base(c); c.set_source(vgrad(c, 600, H, [(0, "#3f8f8a"), (1, "#1f4a68")])); c.rectangle(0, 600, W, H); c.fill()
    water_ell(c, 1000, 690, 520, 60, "#7a8cf0", "#2a3aa8", "#6a7ab0"); flowers(c, 800, 1060, 40, seed=6)
    # tall rock on the left
    c.move_to(180, 905); c.curve_to(200, 720, 260, 560, 340, 500); c.line_to(640, 492); c.curve_to(720, 560, 760, 740, 800, 905); c.close_path(); fill_outline(c, vgrad(c, 490, 905, [(0, "#a8a0e0"), (1, "#4a4290")]), line=(.12, .1, .3), lw=6)
    col(c, "#c8c4ff", .6); ell(c, 490, 508, 145, 15); c.fill(); c.set_source_rgba(.15, .1, .35, .5); c.set_line_width(6)
    for a in ((330, 600, 380, 690), (600, 620, 560, 720), (460, 760, 520, 850)): c.move_to(a[0], a[1]); c.line_to((a[0] + a[2]) / 2 + 18, (a[1] + a[3]) / 2); c.line_to(a[2], a[3]); c.stroke()

def shore_static(c):
    night_base(c); c.set_source(vgrad(c, 610, H, [(0, "#8a7af0"), (.35, "#3a4ac0"), (1, "#141a6a")])); c.rectangle(0, 620, W, H); c.fill()
    c.move_to(0, 640); c.curve_to(300, 630, 700, 660, 850, 760); c.curve_to(930, 830, 900, 940, 1000, H); c.line_to(0, H); c.close_path(); c.set_source(vgrad(c, 630, H, [(0, "#4fa894"), (1, "#1f4a68")])); c.fill_preserve(); col(c, "#c8d0ff", .6); c.set_line_width(7); c.stroke()
    for x, y, s, cc in ((1640, 830, 1.0, "#ff9ad0"), (1010, 700, .6, "#ffffff"), (1780, 720, .7, "#ffffff")): lotus(c, x, y, s, cc)
    for i in range(24):
        rnd = random.Random(i); x, y = rnd.uniform(0, 760), rnd.uniform(790, 1060); col(c, ("#ff9ad0", "#ffe27a", "#c8d8ff")[i % 3])
        for k in range(5): a = k * TAU / 5; c.arc(x + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, TAU); c.fill()

def bg_night(c, t):
    c.set_source_surface(cached("hk_night", night_static)); c.paint(); night_sky(c, t); c.save(); c.rectangle(800, 0, W, H); c.clip(); ripples(c, 1000, 690, 520, 60, t, .35); c.restore(); motes(c, t, 26, seed=21, rgbh="#d8ff8a", area=(0, 480, W, 900), up=10)

def bg_shore(c, t):
    c.set_source_surface(cached("hk_shore", shore_static)); c.paint(); night_sky(c, t); c.set_line_width(4)
    for r in range(8):
        y = 650 + r * 48; c.set_source_rgba(1, 1, 1, .22)
        for x in range(960 if r > 2 else 760 + r * 60, W, 240): xx = x + 18 * math.sin(t + r); c.move_to(xx, y); c.curve_to(xx + 25, y - 6, xx + 60, y + 6, xx + 90, y); c.stroke()
    motes(c, t, 24, seed=22, rgbh="#d8ff8a", area=(0, 480, 1000, 900), up=10)

def spray(c, x, y, t, face=1, n=34, seed=1):
    rnd = random.Random(seed)
    for i in range(n):
        q = (t * .8 + rnd.random()) % 1; vx = rnd.uniform(-60, 330) * face; px, py = x + vx * q, y - 330 * q + 560 * q * q
        g = cairo.RadialGradient(px - 3, py - 3, 1, px, py, 12); g.add_color_stop_rgba(0, 1, 1, 1, 1 - q * .5); g.add_color_stop_rgba(1, .3, .72, 1, 1 - q * .5); c.set_source(g); c.arc(px, py, rnd.uniform(6, 12), 0, TAU); c.fill()

ease = lambda q: (lambda v: v * v * (3 - 2 * v))(min(max(q, 0), 1))

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    tk = R.tk; LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); vj, gj = tk("vijay"), tk("gajraj")
    if scene == "title":
        bg_shore(c, t); moon_face(c, 1620, 170, 95, t); moon_reflection(c, 1400, 780, 92, t); elephant(c, 280, 890, .88, t, trunk="up", mood="happy", king=True); rabbit(c, 700, 905, 1.2, t, face=1, mood="happy", hero=True, wave=True)
        sparkles(c, W / 2, 330, t, n=14, spread=460, seed=5); sc = max(.02, min(1, lt / .5)) * (1 + .12 * math.sin(min(lt, 1) * math.pi * 3) * (1 - min(lt, 1)))
        c.save(); c.translate(960, 330); c.scale(sc, sc); c.translate(-960, -330)
        im, h = textimg(LB["t1"], 128, (1, .9, .3), 1000); c.set_source_surface(im, 0, 250 - h / 2); c.paint()
        im, h = textimg(LB["t2"], 84, (1, 1, 1), 1000); c.set_source_surface(im, 0, 420 - h / 2); c.paint(); c.restore(); confetti(c, t, .3, 960, 330); return
    if scene in ("lake", "rabbits"):
        bg_lake(c, t); homes(c, t)
        if scene == "lake":
            for i, x in enumerate((400, 1550)): rabbit(c, x, 880, .8, t, face=1 - 2 * i, seed=i, cc=FAMILY[i], hop=.6)
            sparkles(c, 1000, 620, t, n=12, spread=460, seed=3); return
        for i, x in enumerate((410, 740, 940, 1160, 1545)): rabbit(c, x + 30 * math.sin(t + i), 885 - 10 * (i % 2), 1.0 + .12 * (i == 2), t, face=1 if x < 960 else -1, mood="happy", hero=i == 2, seed=i, cc=FAMILY[(2, 1, 0, 3, 4)[i]], hop=.8 if i % 2 else 0, wave=i in (0, 2))
        return
    if scene == "dry": bg_dry(c, t); elephant(c, 500, 890, .8, t, mood="sad", seed=3, cc="#9fb0e4"); dust(c, 1430, 745, t * .4, 5); return
    if scene in ("thirsty", "ele_king"):
        bg_dry(c, t); king = scene == "ele_king"; m = "smile" if king else "sad"
        elephant(c, 330, 840, .82, t, mood=m, seed=2, cc="#a4b4e8"); elephant(c, 1670, 850, .85, t, face=-1, mood=m, seed=4, cc="#7f95d0"); elephant(c, 910, 885, 1.1, t, mood="sad" if not king else "smile", king=True, talk=gj, trunk="salute" if king else "down"); elephant(c, 1330, 890, .5, t, face=-1, mood=m, seed=5, cc="#b8c6f4")
        if king: sparkles(c, 1110, 420, t, n=7, spread=220, seed=6)
        else:
            for i in range(3): q = (t * .5 + i / 3) % 1; drop_sweat(c, 1300 - i * 380, 500 + 60 * q, 1 - q)
        return
    if scene == "ele_walk":
        bg_lake(c, t); homes(c, t, xs=(1420, 1720)); q = ease(lt / (d * .85)); dx = -700 * (1 - q); w = 1 if q < 1 else 0
        for i, (x, y, s, cc) in enumerate(((150, 810, .7, "#a4b4e8"), (420, 850, .5, "#b8c6f4"), (980, 860, .95, "#8fa3dc"))): elephant(c, x + dx, y, s, t, walk=w, mood="happy", trunk="up" if i == 2 or not w else "down", king=i == 2, seed=i, cc=cc)
        dust(c, 700 + dx, 870, t, 6); sparkles(c, 1100, 640, t, n=12, spread=380, seed=7); return
    if scene == "splash":
        bg_lake(c, t)
        for i, (x, y, s, f, cc) in enumerate(((430, 800, .85, 1, "#a4b4e8"), (1580, 810, .85, -1, "#7f95d0"), (950, 850, .95, 1, "#8fa3dc"))):
            elephant(c, x, y, s, t, face=f, trunk="up", mood="happy", king=i == 2, seed=i, cc=cc); spray(c, x + f * 285 * s, y - 440 * s, t + i * .3, f, seed=i)
            for r in range(3): q = (t * .6 + r / 3) % 1; c.set_source_rgba(1, 1, 1, .7 * (1 - q)); c.set_line_width(5); ell(c, x, y, (180 + 130 * q) * s, (26 + 22 * q) * s); c.stroke()
        elephant(c, 1290, 885, .42, t, face=-1, trunk="up", mood="happy", seed=8, cc="#c4d0fa"); return
    if scene == "stomp":
        sh = 9 * math.exp(-4 * (lt % .63)) * math.sin(lt * 60); c.save(); c.translate(0, sh); bg_lake(c, t); homes(c, t, broken=(1, 2) if lt > 1.2 else ())
        elephant(c, 980, 850, 1.1, t, walk=1, king=True, trunk="up", mood="happy"); dust(c, 560, 850, t, 9, 2); dust(c, 1400, 850, t, 9, 3); dust(c, 980, 860, t, 6, 4)
        for x, f, i in ((330, -1, 1), (1590, 1, 2)): rabbit(c, x + f * 120 * p, 890, .85, t, face=f, mood="sad", hop=1, seed=i, cc=FAMILY[i])
        c.restore(); return
    if scene in ("worry", "plan"):
        bg_lake(c, t); homes(c, t, broken=(0, 3), xs=(210, 480, 1480, 1730)); plan = scene == "plan"
        for i, x in enumerate((560, 760, 1190, 1390)): rabbit(c, x, 860, 1.1, t, face=1 if x < 960 else -1, mood="smile" if plan else "sad", seed=i + 1, cc=FAMILY[1:][i])
        rabbit(c, 975, 890, 1.45 if plan else 1.2, t, mood="smile" if plan else "sad", hero=True, talk=vj, wave=plan)
        if plan: think_moon(c, 1290, 330, t); sparkles(c, 975, 560, t, n=8, spread=200, seed=9)
        else: text_at(c, "?", 975, 470, 130)
        return
    if scene in ("rock", "rock_talk", "rock_plead", "ele_meet"):
        bg_night(c, t); moon_face(c, 820, 190, 105, t)
        q = ease(lt / 1.6) if scene == "rock" else 1; ry = 905 - 400 * q if scene == "rock" else 505
        rabbit(c, 850 - 360 * q if scene == "rock" else 490, ry, 1.15, t, hero=True, talk=vj, wave=scene != "ele_meet", hop=1 if scene == "rock" and q < 1 else 0, mood="sad" if scene == "rock_plead" else "smile")
        elephant(c, 1330, 880, 1.15, t, face=-1, king=True, talk=gj, mood="sad" if scene in ("rock_plead", "ele_meet") else "smile", trunk="salute" if scene == "ele_meet" else "down")
        if scene == "rock": sparkles(c, 490, 330, t, n=9, spread=230, seed=2)
        if scene == "rock_plead": burrow(c, 1790, 880, .7, broken=True)
        if scene == "ele_meet": text_at(c, "!", 1130, 300, 130)
        return
    if scene in ("reflect", "touch", "shiver", "sorry"):
        bg_shore(c, t); ang = scene == "shiver"; moon_face(c, 1330, 190, 90, t); touch = scene == "touch"; w = {"reflect": 0, "touch": ease((lt - 1.2) / 1), "shiver": 1, "sorry": .15}[scene]
        moon_reflection(c, 1330, 775, 92, t, w, mood="angry" if ang or (touch and w > .8) else "smile")
        if touch and w > 0 or ang:
            for r in range(4): q = (t * .5 + r / 4) % 1; c.set_source_rgba(1, 1, 1, .6 * (1 - q)); c.set_line_width(5); ell(c, 960, 800, 40 + 420 * q, 9 + 80 * q); c.stroke()
        elephant(c, 610, 830, 1.12, t, king=True, trunk={"touch": "out", "sorry": "salute"}.get(scene, "down"), talk=gj, mood="sad" if ang or scene == "sorry" else "smile")
        rabbit(c, 200, 880, 1.25, t, hero=True, talk=vj, wave=scene in ("reflect", "shiver"), mood="happy" if scene == "sorry" else "smile")
        if scene == "reflect": sparkles(c, 1330, 760, t, n=9, spread=230, seed=4)
        return
    if scene == "newpath":
        bg_lake(c, t); homes(c, t, xs=(250, 540))
        for i, (x, s, cc) in enumerate(((1330, .9, "#8fa3dc"), (1700, .62, "#a4b4e8"))): elephant(c, x + 260 * (1 - ease(lt / (d * .7))), 860, s, t, face=-1, walk=1 if lt < d * .7 else 0, mood="happy", king=i == 0, seed=i, cc=cc, trunk="up" if i else "down")
        for i, x in enumerate((400, 690, 860)): rabbit(c, x, 885, 1.0, t, mood="happy", wave=True, seed=i, hero=i == 1, cc=FAMILY[(0, 0, 1)[i]] if i else FAMILY[3])
        hearts(c, 960, 520, t); return
    if scene == "party":
        bg_lake(c, t); homes(c, t, xs=(200, 1800)); elephant(c, 1510, 850, .85, t, face=-1, king=True, trunk="up", mood="happy")
        for i, x in enumerate((400, 580, 1000, 1160)): rabbit(c, x, 890, 1.0, t, face=1 if x < 800 else -1, mood="happy", wave=True, hop=1, seed=i, cc=FAMILY[1:][i])
        y = 700 - 60 * abs(math.sin(t * 4)); rabbit(c, 795, 890, 1.05, t, mood="happy", wave=True, hop=.01, seed=7, cc="#c9c4d8"); rabbit(c, 795, y, 1.2, t, mood="happy", hero=True, wave=True, hop=.01)
        confetti(c, t, T + .3, 800, 520, seed=k); confetti(c, t, T + 2.0, 1150, 480, seed=k + 5); sparkles(c, 800, 400, t, n=14, spread=420, seed=15); return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); rabbit(c, 270, 960, 1.7, t, mood="happy", hero=True, wave=True); elephant(c, 1670, 960, .75, t, face=-1, king=True, mood="happy", trunk="up")
        text(c, LB["moral"], 250, 120, (1, .9, .3)); text(c, LB["moral_text"], 450, 76, (1, 1, 1), maxw=960); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
    raise ValueError(scene)

def drop_sweat(c, x, y, a):
    c.move_to(x, y - 20); c.curve_to(x + 14, y, x + 12, y + 14, x, y + 14); c.curve_to(x - 12, y + 14, x - 14, y, x, y - 20); c.set_source_rgba(.4, .8, 1, a); c.fill()

def think_moon(c, x, y, t):
    for i, r in enumerate((11, 18, 26)): col(c, "#ffffff", .95); c.arc(x - 190 + i * 38, y + 190 - i * 42, r, 0, TAU); c.fill()
    for dx, dy, r in ((0, 0, 105), (90, 12, 80), (-90, 12, 80), (48, -60, 76), (-48, -60, 76)): c.new_sub_path(); c.arc(x + dx, y - 20 + dy, r, 0, TAU)
    col(c, "#ffffff"); c.fill(); col(c, "#3a3aa0"); c.arc(x, y - 25, 92, 0, TAU); c.fill(); moon_face(c, x, y - 25, 58, t, halo=.3)
