# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 420..1500).
# Why stars twinkle: tw_intro, tw_far, tw_travel, tw_air, tw_bend, tw_eye, tw_space
# How bees make honey: bee_intro, bee_flower, bee_carry, bee_pass, bee_cells, bee_fan, bee_thanks
# Shared: end.  Speakers: gubbu, none.  Labels used: brand, sub, air, nectar, honey, noair.
# Reusable: bee(), comb(), big_flower(), hive(), big_star(), astronaut().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, stars, bg_space, earth, ground, house, lbl, lens, kid

def big_star(c, x, y, r, t, a=1.0, cc="#ffd23f", face=True, spin=0.0):
    glow(c, x, y, r * 2.6, "#fff1a0", .55 * a); glow(c, x, y, r * 1.5, "#ffffff", .5 * a)
    c.save(); c.translate(x, y); c.rotate(spin)
    for i in range(10):
        rr = r if i % 2 == 0 else r * .56; an = -math.pi / 2 + i * TAU / 10
        (c.move_to if i == 0 else c.line_to)(rr * math.cos(an), rr * math.sin(an))
    c.close_path(); c.restore(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    g = cairo.RadialGradient(x - r * .2, y - r * .3, r * .1, x, y, r); g.add_color_stop_rgba(0, *hx("#fffbe0"), a); g.add_color_stop_rgba(1, *hx(cc), a)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*hx("#ff9a1f"), a); c.set_line_width(r * .07); c.stroke(); c.set_line_join(cairo.LINE_JOIN_MITER)
    if face:
        for sg in (-1, 1): col(c, "#5a2a10", a); ell(c, x + sg * r * .2, y - r * .03, r * .07, r * .1); c.fill(); col(c, "#ffffff", a); c.arc(x + sg * r * .2 - r * .02, y - r * .07, r * .03, 0, TAU); c.fill()
        c.set_source_rgba(*hx("#5a2a10"), a); c.set_line_width(r * .05); c.arc(x, y + r * .08, r * .16, .4, math.pi - .4); c.stroke()

def hill_night(c, y=860):
    ground(c, y, "#3f8a78", "#1f4a5a")

def beam(c, pts, t, a=.9, w=10):
    for ww, aa, cc in ((w * 3.4, .22, "#ffe58a"), (w, a, "#fff6c2")):
        c.set_source_rgba(*hx(cc), aa); c.set_line_width(ww); c.move_to(*pts[0])
        for q in pts[1:]: c.line_to(*q)
        c.stroke()
    n = len(pts) - 1
    for i in range(6):
        q = ((t * .4 + i / 6) % 1) * n; j = min(int(q), n - 1); f = q - j
        star4(c, pts[j][0] + (pts[j + 1][0] - pts[j][0]) * f, pts[j][1] + (pts[j + 1][1] - pts[j][1]) * f, 16, 1)

def globe(c, y, r, t):
    """Big curved Earth rising from the bottom of the frame; y = its top."""
    cy = y + r; glow(c, 960, cy, r * 1.18, "#6ad0ff", .8)
    c.arc(960, cy, r, 0, TAU); c.set_source(vgrad(c, y, y + 350, [(0, "#5cc4ff"), (1, "#1a5fd0")])); c.fill_preserve(); c.save(); c.clip()
    for i, (dx, dy, rx, ry) in enumerate(((-300, 190, 190, 70), (-40, 90, 170, 55), (260, 170, 180, 75), (60, 270, 200, 60), (-180, 330, 150, 60))):
        col(c, ["#4fc46a", "#6ad87a"][i % 2]); ell(c, 960 + dx + 14 * math.sin(t * .3), y + dy, rx, ry); c.fill(); ell(c, 960 + dx + rx * .6, y + dy + ry * .5, rx * .5, ry * .7); c.fill()
    for i in range(4): col(c, "#ffffff", .75); ell(c, 480 + (i * 270 + t * 18) % 1000, y + 130 + 55 * (i % 3), 80, 16); c.fill()
    c.restore(); c.arc(960, cy, r, 0, TAU); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(5); c.stroke()

def air_layer(c, y0, y1, t, a=.35):
    for i in range(5):
        yy = y0 + (y1 - y0) * (i + .5) / 5
        c.set_source_rgba(*hx(["#8fe0ff", "#b8c8ff", "#a0f0e8"][i % 3]), a); c.set_line_width((y1 - y0) / 5 * .8); c.move_to(300, yy)
        for x in range(300, 1660, 40): c.line_to(x, yy + 16 * math.sin(x / 90 + t * (1.5 + i * .3) * (1 if i % 2 else -1)))
        c.stroke()
        c.set_source_rgba(1, 1, 1, .55); c.set_line_width(4)
        for m in range(4):
            xx = 380 + ((m * 330 + t * (70 + 20 * i) * (1 if i % 2 else -1)) % 1200); c.move_to(xx, yy); c.curve_to(xx + 40, yy - 24, xx + 70, yy + 20, xx + 110, yy - 6); c.stroke()

def astronaut(c, x, y, s, t):
    y += 14 * math.sin(t * 1.3); c.save(); c.translate(x, y); c.rotate(.12 * math.sin(t * .8)); c.scale(s, s)
    rrect(c, -95, -30, 190, 190, 40); fill_outline(c, hx("#9aa8c8"), lw=4)
    for sg in (-1, 1):
        c.save(); c.translate(sg * 75, 10); c.rotate(sg * (-.9 if sg > 0 else -.5)); rrect(c, -24, 0, 48, 120, 24); fill_outline(c, hx("#eef2ff"), lw=4); c.arc(0, 122, 25, 0, TAU); fill_outline(c, hx("#ff8a3c"), lw=4); c.restore()
        rrect(c, sg * 38 - 30, 130, 60, 120, 26); fill_outline(c, hx("#eef2ff"), lw=4); rrect(c, sg * 38 - 36, 225, 72, 40, 18); fill_outline(c, hx("#ff8a3c"), lw=4)
    rrect(c, -78, -20, 156, 180, 50); fill_outline(c, vgrad(c, -20, 160, [(0, "#ffffff"), (1, "#cfd8f0")]), lw=4)
    rrect(c, -40, 50, 80, 50, 10); fill_outline(c, hx("#5a78c8"), lw=3)
    for i, cc in enumerate(("#ff4d6d", "#ffd23f", "#7cff6b")): col(c, cc); c.arc(-22 + i * 22, 75, 7, 0, TAU); c.fill()
    c.arc(0, -95, 100, 0, TAU); fill_outline(c, vgrad(c, -195, 5, [(0, "#ffffff"), (1, "#cfd8f0")]), lw=4)
    ell(c, 0, -92, 78, 68); fill_outline(c, vgrad(c, -160, -24, [(0, "#3a4aa8"), (1, "#22306e")]), lw=5)
    col(c, "#f2b48a"); ell(c, 0, -86, 58, 54); c.fill()
    for dx in (-22, 22): eye(c, dx, -94, .72, 0, (int(t * 10) % 40) in (0, 1))
    c.set_source_rgb(*hx("#7a1630")); c.set_line_width(5); c.arc(0, -74, 18, .4, math.pi - .4); c.stroke()
    col(c, "#ffffff", .45); c.save(); c.translate(-44, -126); c.rotate(-.7); ell(c, 0, 0, 22, 8); c.restore(); c.fill(); c.restore()

# ---------------- bees ----------------
def bee(c, x, y, s, t, face=1, mood="smile", seed=0, load=False, fan=False, talk=0.0):
    y += (0 if fan else 10 * math.sin(t * 3 + seed)); f = abs(math.sin(t * 24 + seed))
    c.save(); c.translate(x, y); c.scale(s * face, s)
    for k, a in enumerate((-.35, .25)):
        c.save(); c.translate(-10 + k * 10, -48); c.rotate(a + (f - .5) * .7); ell(c, -4, -48, 30, 54 * (.65 + .35 * f)); c.restore()
        c.set_source_rgba(*hx("#d8f4ff"), .82); c.fill_preserve(); c.set_source_rgba(.4, .55, .8, .8); c.set_line_width(3); c.stroke()
    c.move_to(-88, 4); c.line_to(-112, 8); c.line_to(-88, 16); c.close_path(); col(c, "#4a2a1a"); c.fill()
    ell(c, -22, 8, 74, 54); c.set_source(vgrad(c, -46, 62, [(0, "#ffe05a"), (1, "#ffab1a")])); c.fill_preserve(); c.save(); c.clip(); col(c, "#4a2a1a")
    for bx in (-72, -36, 0): c.rectangle(bx, -60, 18, 130); c.fill()
    col(c, "#ffffff", .35); ell(c, -25, -26, 50, 11); c.fill(); c.restore()
    ell(c, -22, 8, 74, 54); c.set_source_rgba(.25, .12, .06, .9); c.set_line_width(4); c.stroke()
    if load: glow(c, -20, 30, 60, "#ffb627", .7); ell(c, -22, 24, 26, 21); c.set_source(vgrad(c, 5, 45, [(0, "#ffd76a"), (1, "#ff8a00")])); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(3); c.stroke()
    c.set_source_rgb(.25, .12, .06); c.set_line_width(4)
    for dx, tip in ((44, 30), (66, 74)): c.move_to(dx, -44); c.curve_to(dx, -70, tip, -80, tip + 4, -88); c.stroke(); c.arc(tip + 4, -90, 7, 0, TAU); c.fill()
    c.arc(56, -4, 48, 0, TAU); fill_outline(c, vgrad(c, -52, 44, [(0, "#ffe98a"), (1, "#ffc23d")]), lw=4)
    for dx in (38, 76): eye(c, dx, -10, .72, 1, (int(t * 10 + seed * 7) % 37) in (0, 1))
    for dx in (24, 90): glow(c, dx, 14, 14, "#ff5d6d", .6)
    if talk > .05: ell(c, 58, 22, 9, 4 + 9 * talk); col(c, "#7a1630"); c.fill()
    else: c.set_source_rgb(*hx("#7a1630")); c.set_line_width(4); c.arc(58, 12, 13, .4, math.pi - .4); c.stroke()
    c.restore()

def big_flower(c, x, y, r, t, cc, stem=300, k=0):
    sw = 8 * math.sin(t * 1.2 + k); c.set_source_rgb(*hx("#2f9a4c")); c.set_line_width(r * .16); c.move_to(x + sw, y); c.curve_to(x + sw, y + stem * .5, x, y + stem * .6, x, y + stem); c.stroke()
    for sg in (-1, 1): c.save(); c.translate(x, y + stem * .65); c.rotate(-sg * .5); ell(c, sg * r * .6, 0, r * .55, r * .2); c.restore(); fill_outline(c, hx("#4fc65c"), line=(.1, .3, .15), lw=3)
    for i in range(8):
        a = i * TAU / 8 + .1 * math.sin(t + k); c.save(); c.translate(x + sw, y); c.rotate(a); ell(c, r * .66, 0, r * .42, r * .25); c.restore(); fill_outline(c, vgrad(c, y - r, y + r, [(0, "#ffffff"), (.35, cc), (1, cc)]), line=(.45, .1, .25), lw=3)
    glow(c, x + sw, y, r * .7, "#ffd23f", .5); c.arc(x + sw, y, r * .33, 0, TAU); fill_outline(c, vgrad(c, y - r * .3, y + r * .3, [(0, "#ffe27a"), (1, "#ff9a1f")]), lw=3)

def meadow_static(c):
    c.set_source(vgrad(c, 0, 800, [(0, "#2f9bff"), (.65, "#a8e3ff"), (1, "#fff3c9")])); c.paint()
    glow(c, 1380, 170, 340, "#fff3a8", .65); col(c, "#fff8d0"); c.arc(1380, 170, 66, 0, TAU); c.fill()
    for cx, cy, s in ((560, 150, 1), (1000, 90, .8), (1480, 330, .8)):
        col(c, "#ffffff", .95)
        for dx, dy, r in ((0, 0, 60), (60, 10, 50), (-60, 12, 46), (30, -30, 48), (-25, -28, 42)): c.arc(cx + dx * s, cy + dy * s, r * s, 0, TAU); c.fill()
    for k, cc in enumerate(("#9be6a4", "#6fd07e", "#4fb85e")):
        col(c, cc); c.move_to(0, H)
        for x in range(0, W + 60, 60): c.line_to(x, 640 + k * 90 - 40 * math.sin(x / 240 + k * 2))
        c.line_to(W, H); c.close_path(); c.fill()
    for i in range(60):
        rnd = random.Random(i); x, y = rnd.uniform(380, 1540), rnd.uniform(780, 1070)
        for a in range(5): col(c, ["#ff5d8f", "#ffd23f", "#ffffff", "#b07bff"][i % 4]); c.arc(x + 9 * math.cos(a * TAU / 5), y + 9 * math.sin(a * TAU / 5), 7, 0, TAU); c.fill()
        col(c, "#ffb627"); c.arc(x, y, 5, 0, TAU); c.fill()

def bg_meadow(c, t):
    c.set_source_surface(cached("meadow", meadow_static)); c.paint()
    light_shafts(c, t, (900, 1250), top=0, bottom=900, width=170, slant=-300, rgbh="#fff6c8", a=.13); motes(c, t, 25, seed=31, area=(380, 100, 1540, 900))

def hive(c, x, y, s, t):
    glow(c, x, y - 130 * s, 260 * s, "#ffd76a", .5)
    for i, (w, yy) in enumerate(((95, -250), (140, -195), (165, -135), (160, -75), (125, -20))): rrect(c, x - w * s, y + (yy - 32) * s, 2 * w * s, 66 * s, 32 * s); fill_outline(c, vgrad(c, y + (yy - 32) * s, y + (yy + 34) * s, [(0, "#ffd873"), (1, "#e8952a")]), lw=4)
    col(c, "#5a2f12"); ell(c, x, y - 85 * s, 42 * s, 36 * s); c.fill()

def hexa(c, x, y, r):
    for i in range(6): a = math.pi / 6 + i * TAU / 6; (c.move_to if i == 0 else c.line_to)(x + r * math.cos(a), y + r * math.sin(a))
    c.close_path()

def comb(c, t, x0=380, x1=1560, y0=40, y1=1080, r=88, fill=lambda i, x, y: 1.0, cap=lambda i: False):
    i = 0; dy = r * 1.5; dx = r * math.sqrt(3); row = 0; y = y0
    while y < y1 + r:
        x = x0 + (dx / 2 if row % 2 else 0)
        while x < x1 + r:
            hexa(c, x, y, r * .97); c.set_source(vgrad(c, y - r, y + r, [(0, "#a85a14"), (1, "#7a3d0c")])); c.fill()
            q = max(0, min(1, fill(i, x, y)))
            if q > 0:
                c.save(); hexa(c, x, y, r * .86); c.clip(); top = y + r - 2 * r * q
                c.set_source(vgrad(c, y - r, y + r, [(0, "#ffd95a"), (1, "#ff9a12")])); c.move_to(x - r, y + r); c.line_to(x - r, top)
                for j in range(9): c.line_to(x - r + j * r / 4, top + 5 * math.sin(t * 3 + j + i))
                c.line_to(x + r, y + r); c.close_path(); c.fill(); col(c, "#ffffff", .45); ell(c, x - r * .35, y - r * .3, r * .16, r * .1); c.fill(); c.restore()
            hexa(c, x, y, r * .93); c.set_source_rgb(*hx("#fff0b0")); c.set_line_width(r * .14); c.stroke()
            x += dx; i += 1
        y += dy; row += 1

def bg_comb(c, t, **kw):
    c.set_source(vgrad(c, 0, H, [(0, "#8a4a10"), (1, "#5a2a08")])); c.paint(); comb(c, t, **kw)
    c.set_source_rgba(.35, .14, .02, .22); c.paint(); glow(c, 960, 420, 620, "#ffd76a", .4); motes(c, t, 22, seed=9, area=(380, 0, 1540, H))

def jar(c, x, y, s, t, label):
    glow(c, x, y - 130 * s, 300 * s, "#ffd23f", .6); rrect(c, x - 110 * s, y - 230 * s, 220 * s, 230 * s, 46 * s); fill_outline(c, vgrad(c, y - 230 * s, y, [(0, "#ffe07a"), (1, "#ff8f0a")]), line=(.6, .3, .05), lw=5)
    col(c, "#ffffff", .5); rrect(c, x - 88 * s, y - 200 * s, 22 * s, 150 * s, 11 * s); c.fill(); rrect(c, x - 118 * s, y - 275 * s, 236 * s, 56 * s, 18 * s); fill_outline(c, hx("#ff5d8f"), lw=4)
    rrect(c, x - 92 * s, y - 160 * s, 184 * s, 90 * s, 18 * s); fill_outline(c, hx("#fff8e0"), lw=3); lbl(c, label, x, y - 112 * s, int(50 * s), (1, .75, .2))

def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu")
    if scene in ("tw_intro", "tw_eye"):
        c.set_source(vgrad(c, 0, H, [(0, "#0d0f4a"), (.6, "#3a2a9e"), (1, "#9a4fae")])); c.paint(); stars(c, t, 90, y1=760)
    if scene == "tw_intro":
        for i, (x, y, r) in enumerate(((600, 170, 60), (1330, 190, 72), (960, 130, 42))): tw = .5 + .5 * math.sin(t * 5 + i * 2); big_star(c, x, y, r * (.8 + .25 * tw), t, a=.55 + .45 * tw)
        hill_night(c); house(c, 620, 900, .75, lit=True); gubbu(c, 1010, 530, 170, t, talk=g); return
    if scene == "tw_far":
        bg_space(c, t); big_star(c, 960, 400, 270 + 8 * math.sin(t * 2), t, spin=.05 * math.sin(t))
        for i in range(14): a = i * TAU / 14 + t * .2; q = (t * .5 + i * .37) % 1; glow(c, 960 + (290 + 90 * q) * math.cos(a), 400 + (290 + 90 * q) * math.sin(a), 36, "#ff9a3c", .7 * (1 - q))
        earth(c, 560, 910, 55, t, spin=.5); gubbu(c, 1330, 860, 95, t, talk=g, look=-1); return
    if scene in ("tw_travel", "tw_air", "tw_bend"):
        bg_space(c, t); globe(c, 805, 760, t); sx, sy = 960, 175
        if scene != "tw_travel": air_layer(c, 470, 800, t, a=.42 if scene == "tw_air" else .34)
        if scene == "tw_bend":
            pts = [(sx, sy + 40), (sx, 470)] + [(sx + (55 * math.sin(j * 1.35 + t * 3.0)) * min(j / 2, 1), 470 + j * 44) for j in range(1, 8)]
            beam(c, pts, t); b = .6 + .4 * math.sin(t * 7); glow(c, *pts[-1], 90, "#fff6c2", b)
        else: beam(c, [(sx, sy + 40), (sx, 175 + (640 if scene == "tw_travel" else 300) * (min(lt / 1.8, 1) if scene == "tw_travel" else 1) + 10)], t)
        big_star(c, sx, sy, 105, t)
        if scene == "tw_air": lbl(c, LB["air"], 700, 640, 84, (1, 1, 1))
        gubbu(c, 1330, 400 if scene != "tw_travel" else 560, 105, t, talk=g, look=-1); return
    if scene == "tw_eye":
        tw = .5 + .5 * math.sin(t * 6.5); big_star(c, 960, 270, 130 + 40 * tw, t, a=.5 + .5 * tw)
        for i in range(8): a = i * TAU / 8 + .2; star4(c, 960 + 250 * math.cos(a), 270 + 210 * math.sin(a), 24 * (.4 + .6 * (1 - tw if i % 2 else tw)), .9)
        hill_night(c); kid(c, 700, 1020, .95, t, mood="happy", face=1); gubbu(c, 1270, 680, 125, t, talk=g, mood="happy", look=-1); return
    if scene == "tw_space":
        bg_space(c, 0)   # frozen on purpose: stars must not twinkle in space
        for x, y, r in ((560, 170, 50), (860, 100, 38), (1360, 160, 56), (1150, 270, 34), (520, 420, 36)): big_star(c, x, y, r, 0)
        globe(c, 900, 760, t); astronaut(c, 760, 560, 1.1, t); gubbu(c, 1270, 610, 130, t, talk=g, mood="happy", look=-1); confetti(c, t, T + 1.2, 960, 480, seed=k); return
    # ---------- honey ----------
    if scene == "bee_intro":
        bg_meadow(c, t); hive(c, 670, 800, 1.1, t); jar(c, 1330, 1000, 1.0, t, LB["honey"])
        for i, (x, y) in enumerate(((640, 270), (1310, 330), (830, 740))): bee(c, x + 50 * math.sin(t * 1.1 + i * 2), y, .8, t, face=1 if math.cos(t * 1.1 + i * 2) > 0 else -1, seed=i)
        gubbu(c, 980, 420, 160, t, talk=g, hat=False); return
    if scene == "bee_flower":
        bg_meadow(c, t)
        for i, (x, y, r, cc) in enumerate(((610, 620, 135, "#ff6fa8"), (960, 720, 120, "#b07bff"), (1290, 610, 130, "#ff8a3c"))): big_flower(c, x, y, r, t, cc, 420, i)
        q = min(max((p - .4) / .2, 0), 1); e = q * q * (3 - 2 * q); bx, by = 560 + 360 * e, 480 + 100 * e - 120 * math.sin(e * math.pi)
        bee(c, bx, by, 1.15, t, seed=1); sparkles(c, bx + 80, by + 90, t, n=7, spread=90, seed=3); bee(c, 1330, 470, .85, t, face=-1, seed=2)
        lbl(c, LB["nectar"], 760, 230, 74); gubbu(c, 1330, 190, 90, t, talk=g, hat=False, look=-1); return
    if scene == "bee_carry":
        bg_meadow(c, t); hive(c, 1270, 830, 1.1, t); big_flower(c, 540, 800, 90, t, "#ff6fa8", 300)
        for i in range(16): col(c, "#ffffff", .8); q = i / 16; c.arc(600 + 560 * q, 700 - 210 * math.sin(q * math.pi) + 20, 5, 0, TAU); c.fill()
        bee(c, 720 + 260 * p, 640 - 190 * math.sin((.2 + .6 * p) * math.pi), 1.75, t, load=True, seed=1); gubbu(c, 1290, 250, 105, t, talk=g, hat=False, look=-1); return
    if scene == "bee_pass":
        bg_comb(c, t, fill=lambda i, x, y: .25 if i % 3 else 0); bee(c, 700, 560, 1.65, t, load=True, seed=1); bee(c, 1240, 560, 1.65, t, face=-1, seed=2)
        for i in range(5): q = (t * .7 + i / 5) % 1; dx = 845 + 250 * q; glow(c, dx, 590 - 40 * math.sin(q * math.pi), 34, "#ffd23f", .8); col(c, "#ff9a12"); c.arc(dx, 590 - 40 * math.sin(q * math.pi), 13, 0, TAU); c.fill()
        gubbu(c, 960, 260, 105, t, talk=g, hat=False); return
    if scene == "bee_cells":
        bg_comb(c, t, r=120, fill=lambda i, x, y: p * 2.4 - (i * 7 % 11) / 9); bee(c, 640, 380, 1.2, t, seed=1); bee(c, 1010, 800, 1.2, t, face=-1, seed=4); sparkles(c, 960, 520, t, n=9, spread=320); gubbu(c, 1310, 330, 115, t, talk=g, hat=False, look=-1); return
    if scene == "bee_fan":
        bg_comb(c, t, r=105, fill=lambda i, x, y: .92 - .22 * p)
        for i, (x, y, f) in enumerate(((610, 640, 1), (860, 760, 1), (1310, 700, -1))): bee(c, x, y, 1.15, t, face=f, fan=True, seed=i)
        for i in range(16): q = (t * .5 + i / 16) % 1; x = 520 + (i * 137) % 880; c.set_source_rgba(.85, .97, 1, .85 * (1 - q)); ell(c, x + 14 * math.sin(t * 3 + i), 560 - 460 * q, 9, 13); c.fill()
        c.set_source_rgba(1, 1, 1, .6); c.set_line_width(6)
        for i in range(4): q = (t * .9 + i / 4) % 1; xx = 960 + 100 * q; c.move_to(xx, 560 + i * 45); c.curve_to(xx + 30, 540 + i * 45, xx + 60, 580 + i * 45, xx + 100, 560 + i * 45); c.stroke()
        gubbu(c, 960, 300, 115, t, talk=g, hat=False); return
    if scene == "bee_thanks":
        bg_meadow(c, t); jar(c, 660, 960, 1.45, t, LB["honey"])
        for i in range(4): bee(c, 960 + 400 * math.cos(t * .6 + i * TAU / 4), 330 + 170 * math.sin(t * .6 + i * TAU / 4), .85, t, face=1 if math.sin(t * .6 + i * TAU / 4) < 0 else -1, seed=i)
        gubbu(c, 1170, 640, 165, t, talk=g, mood="happy", hat=False); confetti(c, t, T + .5, 960, 520, seed=k); sparkles(c, 900, 420, t, n=10, spread=350); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); gubbu(c, 960, 330, 130, t, mood="happy", hat=False)
        for j, (cc, x) in enumerate((("#3da5ff", 620), ("#ffc23d", 1300))): balloon(c, x, 360 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 620, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
