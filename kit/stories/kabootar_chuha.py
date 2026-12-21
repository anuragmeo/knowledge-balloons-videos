# Scenes for the Panchatantra tale "The Doves and the Mouse" (कबूतर और चूहा).
# Scene names: title, forest, tree_doves, mouse_home, sky_fly, grains, grains_land, net_fall, net_sad,
# hunter, net_king, net_count, fly_net, hunter_surprised, mouse_arrive, mouse_talk, mouse_chew,
# free, free_thanks, moral, end.  Speakers: king, young, mouse, none.
# Also usable by other bird / forest stories: dove(), mouse(), net_dome(), grains(), bg_forest(), bg_field(), bg_sky().
from kbstyle import *

ROBES.setdefault("hunter", "#4f8a3a")

# ---------------- characters ----------------
def dove(c, x, y, s, t, flap=0.0, talk=0.0, mood="smile", face=1, king=False, seed=0, shake=0.0):
    """x, y = point under the feet. flap 0 = sitting, 1 = flying."""
    x += shake * math.sin(t * 38 + seed) * 5
    bob = math.sin(t * 3 + seed) * (4 if flap < .5 else 10)
    yb = y - 58 * s + bob
    if flap < .5:
        g = cairo.RadialGradient(x, y, 0, x, y, 80 * s); g.add_color_stop_rgba(0, 0, 0, 0, .3); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.save(); c.translate(x, y); c.scale(1, .22); c.translate(-x, -y); c.set_source(g); c.arc(x, y, 80 * s, 0, TAU); c.fill(); c.restore()
        c.set_source_rgb(*hx("#ff6f8a")); c.set_line_width(5 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx in (-14, 14): c.move_to(x + dx * s, yb + 40 * s); c.line_to(x + dx * s, y - 2); c.move_to(x + dx * s - 8 * s, y - 2); c.line_to(x + dx * s + 8 * s, y - 2)
        c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    body = "#ffffff" if not king else "#f3f0ff"
    # tail fan
    for k, a in enumerate((-0.35, 0, 0.35)):
        c.save(); c.translate(x - face * 58 * s, yb + 4 * s); c.rotate(a + (math.pi if face > 0 else 0)); ell(c, 34 * s, 0, 36 * s, 13 * s); c.restore()
        fill_outline(c, shade("#b9b3e0", 1.0 - 0.05 * k), line=(.35, .3, .5), lw=2.5 * s)
    ang = math.sin(t * 15 + seed) * 0.9 * flap
    def wing(back):
        c.save(); c.translate(x - face * 8 * s, yb - 18 * s)
        c.scale(face, 1)
        if flap >= .5: c.rotate(-0.5 - ang - (0.25 if back else 0))
        else: c.rotate(0.15)
        c.move_to(0, 0); c.curve_to(-30 * s, -30 * s, -95 * s, -20 * s, -110 * s, 10 * s); c.curve_to(-80 * s, 30 * s, -30 * s, 32 * s, 0, 18 * s); c.close_path()
        c.restore()
        fill_outline(c, vgrad(c, yb - 80 * s, yb + 30 * s, [(0, "#ffffff"), (1, "#b9b3e0" if not back else "#a29bd0")]), line=(.35, .3, .5), lw=3 * s)
    if flap >= .5: wing(True)
    c.save(); c.translate(x, yb); c.scale(1, .72); c.arc(0, 0, 72 * s, 0, TAU); c.restore()
    gb = cairo.RadialGradient(x - 20 * s, yb - 30 * s, 5 * s, x, yb, 85 * s); gb.add_color_stop_rgb(0, *hx(body)); gb.add_color_stop_rgb(1, *hx("#bdb6e6"))
    fill_outline(c, gb, line=(.35, .3, .5), lw=3.5 * s)
    wing(False)
    hx_, hy = x + face * 44 * s, yb - 54 * s
    if king:  # rainbow neck (Chitragreeva = colourful neck)
        for i, cc in enumerate(("#ff4d6d", "#ffb627", "#7cff6b", "#3dd6ff", "#b07bff")):
            c.set_source_rgb(*hx(cc)); c.set_line_width(7 * s); c.arc(hx_, hy, 44 * s - i * 0.5 * s + 6 * s, 0.25 * math.pi + i * .1, 0.75 * math.pi - i * .1); c.stroke()
    gh = cairo.RadialGradient(hx_ - 12 * s, hy - 14 * s, 4 * s, hx_, hy, 44 * s); gh.add_color_stop_rgb(0, *hx(body)); gh.add_color_stop_rgb(1, *hx("#c9c3ee"))
    c.arc(hx_, hy, 40 * s, 0, TAU); fill_outline(c, gh, line=(.35, .3, .5), lw=3 * s)
    for sg in (-1, 1):
        g = cairo.RadialGradient(hx_ + sg * 24 * s, hy + 14 * s, 0, hx_ + sg * 24 * s, hy + 14 * s, 11 * s); g.add_color_stop_rgba(0, 1, .4, .55, .6); g.add_color_stop_rgba(1, 1, .4, .55, 0)
        c.set_source(g); c.arc(hx_ + sg * 24 * s, hy + 14 * s, 11 * s, 0, TAU); c.fill()
    blink = (int(t * 10 + seed * 7) % 37) in (0, 1)
    for dx in (-15, 15): eye(c, hx_ + (dx + 4 * face) * s, hy - 6 * s, 0.62 * s, face, blink, iris="#3a4aa8")
    if mood in ("sad", "angry"):
        c.set_source_rgb(.25, .2, .35); c.set_line_width(4 * s)
        for dx, sg in ((-15, 1), (15, -1)):
            bx = hx_ + (dx + 4 * face) * s; c.move_to(bx - 8 * sg * s, hy - 22 * s); c.line_to(bx + 8 * sg * s, hy - 28 * s)
        c.stroke()
    bx, by = hx_ + face * 6 * s, hy + 12 * s; op = 3 * s + talk * 9 * s + (4 * s if mood == "happy" else 0)
    col(c, "#ff9a1f"); c.move_to(bx - 9 * s, by); c.line_to(bx + 9 * s, by); c.line_to(bx, by + 4 * s - op * .2); c.close_path(); c.fill()
    col(c, "#ff8a00"); c.move_to(bx - 8 * s, by + op); c.line_to(bx + 8 * s, by + op); c.line_to(bx, by + op + 9 * s); c.close_path(); c.fill()
    if op > 5 * s: col(c, "#c2185b"); c.rectangle(bx - 7 * s, by + 1 * s, 14 * s, op - 1 * s); c.fill()
    if king:
        cy = hy - 40 * s
        c.move_to(hx_ - 22 * s, cy + 6 * s)
        for i, (px, py) in enumerate(((-22, -14), (-11, -2), (0, -20), (11, -2), (22, -14), (22, 6))): c.line_to(hx_ + px * s, cy + py * s)
        c.close_path(); fill_outline(c, vgrad(c, cy - 20 * s, cy + 6 * s, [(0, "#fff3a0"), (1, "#f2a516")]), line=(.55, .35, .05), lw=2 * s)
        glow(c, hx_, cy - 8 * s, 18 * s, "#ff3d6e", .6); col(c, "#ff2d5e"); c.arc(hx_, cy - 4 * s, 4 * s, 0, TAU); c.fill()

def mouse(c, x, y, s, t, talk=0.0, mood="smile", face=1, chew=False, seed=0):
    bob = math.sin(t * 3 + seed) * 4 + (math.sin(t * 30) * 4 if chew else 0)
    g = cairo.RadialGradient(x, y, 0, x, y, 90 * s); g.add_color_stop_rgba(0, 0, 0, 0, .3); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.save(); c.translate(x, y); c.scale(1, .22); c.translate(-x, -y); c.set_source(g); c.arc(x, y, 90 * s, 0, TAU); c.fill(); c.restore()
    # tail
    c.set_source_rgb(*hx("#e98aa0")); c.set_line_width(7 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    tx = x - face * 55 * s; c.move_to(tx, y - 30 * s)
    c.curve_to(tx - face * 70 * s, y - 20 * s, tx - face * 60 * s, y - 120 * s + 15 * s * math.sin(t * 3), tx - face * 120 * s, y - 110 * s); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    by = y - 62 * s + bob
    c.save(); c.translate(x, by); c.scale(1, .9); c.arc(0, 0, 64 * s, 0, TAU); c.restore()
    gb = cairo.RadialGradient(x - 20 * s, by - 25 * s, 5 * s, x, by, 80 * s); gb.add_color_stop_rgb(0, *hx("#d9c9b8")); gb.add_color_stop_rgb(1, *hx("#8f7766"))
    fill_outline(c, gb, line=(.3, .18, .12), lw=3.5 * s)
    col(c, "#f6e8da"); ell(c, x + face * 10 * s, by + 12 * s, 36 * s, 38 * s); c.fill()
    for dx in (-26, 26): col(c, "#e98aa0"); ell(c, x + dx * s, y - 6 * s, 18 * s, 9 * s); c.fill()
    hx_, hy = x + face * 22 * s, by - 88 * s
    for sg in (-1, 1):  # ears
        ex, ey = hx_ + sg * 44 * s, hy - 42 * s
        c.arc(ex, ey, 32 * s, 0, TAU); fill_outline(c, hx("#b49c8a"), line=(.3, .18, .12), lw=3 * s)
        col(c, "#ffb3c6"); c.arc(ex, ey + 3 * s, 20 * s, 0, TAU); c.fill()
    gh = cairo.RadialGradient(hx_ - 14 * s, hy - 18 * s, 4 * s, hx_, hy, 58 * s); gh.add_color_stop_rgb(0, *hx("#e4d6c6")); gh.add_color_stop_rgb(1, *hx("#9c8472"))
    c.arc(hx_, hy, 52 * s, 0, TAU); fill_outline(c, gh, line=(.3, .18, .12), lw=3.5 * s)
    for sg in (-1, 1):
        g = cairo.RadialGradient(hx_ + sg * 30 * s, hy + 18 * s, 0, hx_ + sg * 30 * s, hy + 18 * s, 13 * s); g.add_color_stop_rgba(0, 1, .45, .55, .6); g.add_color_stop_rgba(1, 1, .45, .55, 0)
        c.set_source(g); c.arc(hx_ + sg * 30 * s, hy + 18 * s, 13 * s, 0, TAU); c.fill()
    blink = (int(t * 10 + 5) % 43) in (0, 1)
    for dx in (-19, 19): eye(c, hx_ + (dx + 4 * face) * s, hy - 8 * s, 0.72 * s, face, blink, iris="#4a2a18")
    nx, ny = hx_ + face * 6 * s, hy + 16 * s
    c.set_source_rgba(.25, .15, .1, .8); c.set_line_width(2 * s)
    for sg in (-1, 1):
        for k in (-1, 0, 1): c.move_to(nx + sg * 12 * s, ny + 4 * s); c.line_to(nx + sg * 54 * s, ny + k * 10 * s); c.stroke()
    col(c, "#ff6f8a"); ell(c, nx, ny, 9 * s, 7 * s); c.fill(); col(c, "#ffffff", .8); c.arc(nx - 3 * s, ny - 2 * s, 2.5 * s, 0, TAU); c.fill()
    my = ny + 14 * s; op = talk * 12 * s + (6 * s if chew and math.sin(t * 30) > 0 else 0)
    c.set_source_rgb(*hx("#7a1630")); c.set_line_width(3.5 * s)
    if op > 2 * s:
        ell(c, nx, my + op / 2, 12 * s, op / 2 + 3 * s); c.fill()
    else:
        c.arc(nx, my - 6 * s, 12 * s, 0.5, math.pi - 0.5); c.stroke()
    col(c, "#ffffff"); c.rectangle(nx - 7 * s, my - 2 * s, 6 * s, 10 * s); c.rectangle(nx + 1 * s, my - 2 * s, 6 * s, 10 * s); c.fill()
    # little paws
    for sg in (-1, 1): col(c, "#e98aa0"); c.arc(x + face * 30 * s + sg * 16 * s, by + (0 if not chew else -25 * s), 11 * s, 0, TAU); c.fill()

def net_dome(c, cx, by, w, h, cut=0.0, t=0.0, wob=0.0):
    x0 = cx - w / 2
    def path():
        c.move_to(x0, by); c.curve_to(x0 + w * .05, by - h * 1.25, x0 + w * .95, by - h * 1.25, x0 + w, by); c.close_path()
    c.save(); path(); c.clip()
    if cut > 0: c.rectangle(x0 + cut * w, by - h * 1.5, w, h * 2); c.clip()
    col(c, "#ffe9b0", .12); c.paint()
    c.set_line_width(5)
    for sg in (-1, 1):
        for i in range(-30, 40):
            xx = x0 + i * 48 + wob * math.sin(t * 20 + i)
            c.move_to(xx, by + 20); c.line_to(xx + sg * (h + 60), by - h - 40)
    c.set_source_rgba(*hx("#8a5a2b"), .95); c.stroke_preserve() if False else None
    c.stroke()
    c.set_line_width(2)
    for sg in (-1, 1):
        for i in range(-30, 40):
            xx = x0 + i * 48 + 2 + wob * math.sin(t * 20 + i)
            c.move_to(xx, by + 20); c.line_to(xx + sg * (h + 60), by - h - 40)
    c.set_source_rgba(*hx("#e8c48a"), .8); c.stroke()
    c.restore()
    # edge rope with knots
    c.save()
    if cut > 0: c.rectangle(x0 + cut * w, 0, W, H); c.clip()
    path(); c.set_source_rgb(*hx("#6a4220")); c.set_line_width(9); c.stroke()
    for i in range(9):
        kx = x0 + w * i / 8; col(c, "#5a3a1a"); c.arc(kx, by, 11, 0, TAU); c.fill()
    c.restore()

def grains(c, x0, x1, y, t, n=40, seed=4, left=1.0):
    rnd = random.Random(seed)
    for i in range(n):
        gx, gy = rnd.uniform(x0, x1), y + rnd.uniform(-25, 30)
        if rnd.random() > left: continue
        glow(c, gx, gy, 22, "#ffe58a", .35 + .15 * math.sin(t * 4 + i))
        c.save(); c.translate(gx, gy); c.rotate(rnd.uniform(0, 3)); ell(c, 0, 0, 9, 5); c.restore()
        fill_outline(c, hx("#fff0b3"), line=(.6, .45, .1), lw=1.5)

# ---------------- backgrounds ----------------
def cloud(c, cx, cy, s, a=.95):
    col(c, "#ffffff", a)
    for dx, dy, r in ((0, 0, 60), (60, 10, 50), (-60, 12, 46), (30, -30, 48), (-25, -28, 42)): c.arc(cx + dx * s, cy + dy * s, r * s, 0, TAU); c.fill()

def sky_grad(c, bottom=760):
    c.set_source(vgrad(c, 0, bottom, [(0, "#3aa0ff"), (0.6, "#9fdcff"), (1, "#fff0c4")])); c.paint()
    glow(c, 1650, 150, 420, "#fff3a8", .55); glow(c, 1650, 150, 140, "#ffffff", .9)
    col(c, "#fff8d0"); c.arc(1650, 150, 70, 0, TAU); c.fill()

def hills(c, y, cols=("#7fd88a", "#58c06e")):
    for k, cc in enumerate(cols):
        col(c, cc); c.move_to(0, H)
        for x in range(0, W + 80, 80): c.line_to(x, y + k * 60 - 50 * math.sin(x / 300 + k * 2) - 30 * math.sin(x / 130 + k))
        c.line_to(W, H); c.close_path(); c.fill()

def flowers(c, y0, y1, n=40, seed=0):
    for i in range(n):
        rnd = random.Random(i + seed * 100); x, y = rnd.uniform(0, W), rnd.uniform(y0, y1)
        for k in range(5):
            a = k * TAU / 5; col(c, ["#ff5d8f", "#ffd23f", "#ffffff", "#b07bff"][i % 4]); c.arc(x + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, TAU); c.fill()
        col(c, "#ffb627"); c.arc(x, y, 5, 0, TAU); c.fill()

def bush_tree(c, x, y, s, cc=("#2f9a5c", "#3fb56c", "#6fd88f")):
    col(c, "#6b4a2b"); c.rectangle(x - 14 * s, y - 140 * s, 28 * s, 140 * s); c.fill()
    for dx, dy, r, k in ((0, -180, 100, 0), (-70, -140, 72, 1), (70, -140, 72, 1), (-25, -220, 62, 2)):
        col(c, cc[k]); c.arc(x + dx * s, y + dy * s, r * s, 0, TAU); c.fill()

def forest_static(c):
    sky_grad(c)
    for cx, cy, s in ((1050, 110, 1.1), (1450, 260, .8), (250, 90, .7)): cloud(c, cx, cy, s)
    hills(c, 560, ("#8ee09a", "#6ccf7e"))
    for i in range(8): bush_tree(c, 980 + i * 140, 700 + (i % 2) * 20, 0.7 + 0.15 * (i % 3))
    c.set_source(vgrad(c, 720, H, [(0, "#86d86e"), (1, "#3f9a45")])); c.rectangle(0, 740, W, H - 740); c.fill()
    # banyan trunk
    g = cairo.LinearGradient(320, 0, 560, 0); g.add_color_stop_rgb(0, *hx("#5a3a1e")); g.add_color_stop_rgb(.4, *hx("#9a6a3a")); g.add_color_stop_rgb(1, *hx("#4a2e16"))
    c.move_to(300, 900); c.curve_to(360, 700, 370, 500, 380, 300); c.line_to(500, 300); c.curve_to(510, 500, 520, 700, 590, 900); c.close_path(); c.set_source(g); c.fill()
    col(c, "#1a0e06"); c.move_to(400, 900); c.curve_to(400, 830, 490, 830, 490, 900); c.close_path(); c.fill()  # mouse hole
    col(c, "#3a2412", .6); c.set_line_width(6); c.move_to(400, 900); c.curve_to(400, 830, 490, 830, 490, 900); c.stroke()
    # canopy
    for dx, dy, r, cc in ((440, 210, 230, "#2f8a50"), (180, 260, 170, "#2f9a5c"), (720, 250, 190, "#2f9a5c"), (300, 120, 160, "#3fb56c"),
                          (600, 110, 170, "#3fb56c"), (450, 60, 140, "#5cc77f"), (80, 150, 130, "#3fb56c"), (860, 180, 130, "#4fbf6e")):
        col(c, cc); c.arc(dx, dy, r, 0, TAU); c.fill()
    for dx, dy, r in ((360, 90, 60), (620, 70, 55), (200, 190, 45), (760, 170, 50)):
        col(c, "#8ae69a", .55); c.arc(dx, dy, r, 0, TAU); c.fill()
    # aerial roots
    c.set_source_rgba(*hx("#7a5230"), .9); c.set_line_width(7)
    for rx in (150, 230, 690, 780, 860): c.move_to(rx, 300); c.curve_to(rx + 10, 450, rx - 10, 600, rx + 5, 760); c.stroke()
    # branch for doves
    c.set_source(vgrad(c, 360, 400, [(0, "#a87442"), (1, "#5a3a1e")])); c.move_to(470, 370); c.curve_to(650, 350, 850, 360, 1060, 380); c.line_to(1060, 404); c.curve_to(850, 392, 650, 390, 470, 410); c.close_path(); c.fill()
    for lx in (900, 1000, 1050): col(c, "#3fb56c"); ell(c, lx, 368, 34, 16); c.fill()
    flowers(c, 780, 1060, 40, seed=1)

def bg_forest(c, t):
    c.set_source_surface(cached("forest", forest_static)); c.paint()
    light_shafts(c, t, (650, 1150, 1550), top=0, bottom=900, width=180, slant=-260, rgbh="#fff6c8", a=0.12)
    for k, cc in enumerate(("#ff6fa8", "#ffd23f", "#7fd0ff")):
        butterfly(c, 1000 + k * 300 + 120 * math.sin(t * .6 + k), 640 + 60 * math.sin(t * 1.1 + k * 2), t + k, cc)
    motes(c, t, 25, seed=31, area=(0, 100, W, 820))

def field_static(c):
    sky_grad(c, 700)
    for cx, cy, s in ((400, 130, 1.0), (1000, 200, .8), (1300, 90, .6)): cloud(c, cx, cy, s)
    hills(c, 540, ("#9be6a4", "#78d68a"))
    for i, x in enumerate((80, 240, 1700, 1860)): bush_tree(c, x, 690, 0.9 + .2 * (i % 2))
    c.set_source(vgrad(c, 680, H, [(0, "#a6e07a"), (1, "#4fa84a")])); c.rectangle(0, 690, W, H - 690); c.fill()
    col(c, "#d8b878", .55); ell(c, 1000, 860, 640, 90); c.fill()   # bare patch where the grain is
    flowers(c, 720, 1060, 30, seed=2)

def bg_field(c, t):
    c.set_source_surface(cached("field", field_static)); c.paint()
    light_shafts(c, t, (900, 1300), top=0, bottom=900, width=200, slant=-300, rgbh="#fff6c8", a=0.11)
    motes(c, t, 20, seed=21, area=(0, 100, W, 820))

def sky_static(c):
    c.set_source(vgrad(c, 0, H, [(0, "#2a8cff"), (0.7, "#9fdcff"), (1, "#ffe9c4")])); c.paint()
    glow(c, 1650, 150, 420, "#fff3a8", .55); col(c, "#fff8d0"); c.arc(1650, 150, 70, 0, TAU); c.fill()
    hills(c, 980, ("#8ee09a", "#6ccf7e"))

def bg_sky(c, t):
    c.set_source_surface(cached("sky", sky_static)); c.paint()
    for i, (cy, s, sp) in enumerate(((180, 1.0, 40), (420, .7, 70), (650, 1.2, 55), (300, .5, 90))):
        cloud(c, (W + 300) - ((t * sp + i * 600) % (W + 600)), cy, s, .9)

# ---------------- groups ----------------
FLOCK = ((680, .8, 3), (850, .85, 1), (1020, 1.0, 0), (1190, .85, 2), (1360, .8, 4))   # x, scale, seed; centre one is the king

def flock_ground(c, t, dx=0, dy=0, mood="smile", flap=0.0, shake=0.0, tk=lambda w: 0.0, yg=860, faces=None):
    for i, (x, s, sd) in enumerate(FLOCK):
        king = i == 2; face = faces[i] if faces else (1 if x < 1020 else -1) if not king else 1
        dove(c, x + dx, yg + dy, s, t, flap=flap, talk=tk("king") if king else (tk("young") if i == 3 else 0), mood=mood, face=face, king=king, seed=sd, shake=shake)

def flock_sky(c, t, cx, cy, s=0.8, tk=lambda w: 0.0):
    for i, (ox, oy, sd) in enumerate(((-260, 40, 3), (-130, -30, 1), (0, 0, 0), (130, -30, 2), (260, 40, 4))):
        king = i == 2
        dove(c, cx + ox * s / .8, cy + oy + 15 * math.sin(t * 2 + i), s * (1.1 if king else 1), t, flap=1, face=1, king=king, seed=sd,
             talk=tk("king") if king else (tk("young") if i == 3 else 0), mood="happy")

def hunter(c, x, y, s, t, surprised=False, face=-1):
    person(c, x, y, s, "hunter", t, talk=0.7 if surprised else 0, mood="neutral", face=face)
    yb = y - 75 + math.sin(t * 2.2 + x) * 5; hy = yb - 305 * s
    c.save(); c.translate(x, hy - 50 * s); c.scale(1.15, .6); c.arc(0, 0, 70 * s, math.pi, TAU); c.restore()
    fill_outline(c, vgrad(c, hy - 100 * s, hy - 50 * s, [(0, "#9be36a"), (1, "#3f7a2a")]), lw=3 * s)
    col(c, "#2f5a1e"); c.rectangle(x - 82 * s, hy - 56 * s, 164 * s, 12 * s); c.fill()
    col(c, "#ff6f3c"); c.move_to(x + 30 * s, hy - 80 * s); c.curve_to(x + 70 * s, hy - 150 * s, x + 80 * s, hy - 120 * s, x + 50 * s, hy - 70 * s); c.fill()
    col(c, "#3b2416")
    for sg in (-1, 1): c.move_to(x, hy + 22 * s); c.curve_to(x + sg * 20 * s, hy + 12 * s, x + sg * 38 * s, hy + 18 * s, x + sg * 44 * s, hy + 30 * s); c.curve_to(x + sg * 30 * s, hy + 26 * s, x + sg * 14 * s, hy + 30 * s, x, hy + 28 * s)
    c.fill()
    if surprised:
        text_at(c, "?", x + 120 * s, hy - 140 * s, 90)

def text_at(c, s, x, y, size, rgbf=(1, .9, .3)):
    im, h = textimg(s, size, rgbf, 400); c.set_source_surface(im, x - W / 2, y - h / 2); c.paint()

def hearts(c, x, y, t, n=6, seed=5):
    rnd = random.Random(seed)
    for i in range(n):
        p = (t * .4 + rnd.random()) % 1; hx_ = x + rnd.uniform(-220, 220) + 20 * math.sin(t * 2 + i); hy = y - p * 260; r = rnd.uniform(14, 24)
        c.set_source_rgba(1, .35, .55, 1 - p)
        c.move_to(hx_, hy + r * .9); c.curve_to(hx_ - r * 1.6, hy - r * .2, hx_ - r * .6, hy - r * 1.3, hx_, hy - r * .4)
        c.curve_to(hx_ + r * .6, hy - r * 1.3, hx_ + r * 1.6, hy - r * .2, hx_, hy + r * .9); c.fill()

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    tk = R.tk; CFG = R.cfg; LB = CFG.get("labels", {}); starts = R.starts; p = min(lt / d, 1)
    if scene == "title":
        bg_forest(c, t)
        for i, x in enumerate((620, 760, 900)): dove(c, x, 372, .55, t, king=i == 1, seed=i, face=1 if i < 2 else -1, mood="happy")
        mouse(c, 640, 880, .9, t, mood="happy")
        sparkles(c, W / 2, 180, t, n=14, spread=500, seed=5)
        sc = max(0.02, min(1, lt / 0.5)); bounce = 1 + 0.12 * math.sin(min(lt, 1) * math.pi * 3) * (1 - min(lt, 1))
        c.save(); c.translate(1300, 300); c.scale(sc * bounce, sc * bounce); c.translate(-1300, -300)
        im, h = textimg(CFG["title"], 120, (1, .9, .3), 900); c.set_source_surface(im, 1300 - W / 2, 230 - h / 2); c.paint()
        im, h = textimg("एकता में बल", 80, (1, 1, 1), 900); c.set_source_surface(im, 1300 - W / 2, 400 - h / 2); c.paint()
        c.restore(); confetti(c, t, 0.3, 1300, 300); return
    if scene == "forest":
        bg_forest(c, t)
        for i, x in enumerate((600, 720, 840, 960)): dove(c, x, 372 - (x - 600) * .02, .45, t, king=i == 1, seed=i, face=1)
        return
    if scene == "tree_doves":
        bg_forest(c, t)
        for i, x in enumerate((560, 700, 840, 980)): dove(c, x, 372 - (x - 560) * .025, .55, t, king=i == 1, seed=i, face=1 if i != 3 else -1, mood="happy" if i == 1 else "smile")
        if lt > 2.5:
            glow(c, 700, 300, 160, "#fff1a0", .45); sparkles(c, 700, 250, t, n=10, spread=140, seed=7)
            dove(c, 700, 372 - 140 * .025, .55, t, king=True, seed=1, face=1, mood="happy")
        return
    if scene == "mouse_home":
        bg_forest(c, t)
        for i, x in enumerate((600, 720, 840, 960)): dove(c, x, 372 - (x - 600) * .02, .45, t, king=i == 1, seed=i, face=1)
        q = min(lt / 1.2, 1); mx = 445 + 300 * q
        mouse(c, mx, 880, 1.1, t, talk=tk("mouse"), mood="happy", face=1)
        sparkles(c, mx, 640, t, n=8, spread=160, seed=8); return
    if scene == "sky_fly":
        bg_sky(c, t); flock_sky(c, t, -300 + p * 2300, 480, .9); motes(c, t, 25, seed=4, rgbh="#ffffff"); return
    if scene.startswith("grains"):
        bg_field(c, t); grains(c, 600, 1400, 860, t)
        if scene == "grains":
            flock_sky(c, t, 1000 + 40 * math.sin(t * .7), 300, .75, tk=tk)
            if speaker == "king": think_q = True; text_at(c, "?", 1120, 140, 90)
            if speaker == "young": sparkles(c, 1000, 860, t, n=10, spread=300, seed=3)
            return
        q = min(lt / (d * .8), 1); e = q * q * (3 - 2 * q)
        for i, (x, s, sd) in enumerate(FLOCK):
            sx = 700 + (i - 2) * 260 * .9; sy = 300 + (40 if i in (0, 4) else (-30 if i in (1, 3) else 0))
            dove(c, sx + (x - sx) * e, sy + (860 - sy) * e, .75 + (s - .75) * e, t, flap=1 if e < .97 else 0, face=1 if x < 1020 else -1, king=i == 2, seed=sd)
        return
    if scene.startswith("net") or scene == "hunter":
        bg_field(c, t); grains(c, 600, 1400, 860, t, left=0.5)
        if scene == "net_fall":
            q = min(max((lt - 1.2) / 0.8, 0), 1); fall = (1 - q * q) * -900
            flock_ground(c, t, mood="happy" if q < 1 else "sad")
            c.save(); c.translate(0, fall); net_dome(c, 1020, 880, 960, 330, t=t); c.restore()
            if q >= 1: sparkles(c, 1020, 600, t, n=8, spread=400, seed=2)
            return
        if scene == "net_count":
            n = min(int(lt / (d / 4.2)), 3); flap = 1 if n >= 3 else 0.0
            dy = -min(max(lt - d * .75, 0) * 60, 40)
            flock_ground(c, t, mood="happy" if n >= 3 else "smile", flap=flap, tk=tk, dy=dy)
            net_dome(c, 1020, 880 + dy, 960, 330, t=t)
            if n >= 1:
                txt = ("एक", "दो", "तीन")[min(n, 3) - 1] if n < 3 or lt < d * .78 else "उड़ो!"
                if n == 3 and lt < d * .78: txt = "तीन"
                q = (lt % (d / 4.2)) / (d / 4.2); sc = 1 + .3 * (1 - min(q * 3, 1))
                c.save(); c.translate(W / 2, 180); c.scale(sc, sc); c.translate(-W / 2, -180); text_at(c, txt, W / 2, 180, 130); c.restore()
            if n >= 3: sparkles(c, 1020, 500, t, n=14, spread=500, seed=11)
            return
        sad = scene in ("net_sad", "hunter")
        flock_ground(c, t, mood="sad" if sad else "smile", flap=0.6 if scene == "net_sad" else 0, shake=1 if sad else 0, tk=tk)
        net_dome(c, 1020, 880, 960, 330, t=t, wob=4 if sad else 0)
        if scene == "hunter":
            hx_ = 2050 - min(lt / d, 1) * 300; hunter(c, hx_, 900, .7, t)
        if scene == "net_king": glow(c, 1020, 600, 200, "#fff1a0", .3); sparkles(c, 1020, 560, t, n=6, spread=120, seed=12)
        return
    if scene == "fly_net":
        bg_field(c, t); grains(c, 600, 1400, 860, t, left=0.4)
        q = min(lt / d, 1); dy = -q * 700; dx = q * 200
        c.save(); c.translate(1020 + dx, 600 + dy); s = 1 - .35 * q; c.scale(s, s); c.translate(-1020, -600)
        flock_ground(c, t, mood="happy", flap=1)
        net_dome(c, 1020, 880, 960, 330, t=t)
        c.restore(); sparkles(c, 1020 + dx, 600 + dy, t, n=14, spread=450, seed=13); confetti(c, t, starts[k] + 0.8, 1020, 700, seed=k); return
    if scene == "hunter_surprised":
        bg_field(c, t)
        c.save(); c.translate(500 + 80 * math.sin(t * .5), 260); c.scale(.3, .3); c.translate(-1020, -700)
        flock_ground(c, t, mood="happy", flap=1); net_dome(c, 1020, 880, 960, 330, t=t); c.restore()
        hunter(c, 1300, 980, 1.05, t, surprised=True, face=-1); return
    if scene in ("mouse_arrive", "mouse_talk", "mouse_chew", "free", "free_thanks"):
        bg_forest(c, t)
        if scene == "mouse_arrive":
            q = min(lt / (d * .85), 1); e = q * q * (3 - 2 * q)
            cx, cy, sc = 1500 - 260 * e, 250 + 620 * e, .45 + .4 * e
            c.save(); c.translate(cx, cy); c.scale(sc, sc); c.translate(-1020, -860)
            flock_ground(c, t, mood="smile", flap=1 if e < .97 else 0); net_dome(c, 1020, 880, 960, 330, t=t); c.restore()
            mouse(c, 445 + 160 * min(lt / 1.5, 1), 880, 1.0, t, face=1); return
        c.save(); c.translate(1240, 870); c.scale(.85, .85); c.translate(-1020, -860)
        if scene in ("free", "free_thanks"):
            if scene == "free":
                q = min(max((lt - 1.5) / 2.0, 0), 1)
                flock_ground(c, t, mood="happy", flap=1 if q > 0 else 0, dy=-q * 160)
                if q < 1: net_dome(c, 1020, 880, 960, 330, cut=.6 + .4 * min(lt / 1.5, 1), t=t)
            else:
                flock_ground(c, t, mood="happy", tk=tk, faces=(-1, -1, -1, -1, -1))
        else:
            flock_ground(c, t, mood="sad" if scene == "mouse_talk" else "smile", tk=tk)
            cut = 0 if scene == "mouse_talk" else min(max((lt - 2.0) / (d - 2.0), 0), 1) * .6
            net_dome(c, 1020, 880, 960, 330, cut=cut, t=t)
        c.restore()
        if scene == "mouse_chew":
            cut = min(max((lt - 2.0) / (d - 2.0), 0), 1) * .6; mxp = 1240 + (-480 + cut * 960) * .85 - 130
            mouse(c, mxp, 885, 1.0, t, talk=tk("mouse"), mood="happy", chew=lt > 2.0, face=1)
            if lt > 2.0:
                rnd = random.Random(int(t * 6))
                for i in range(5): col(c, "#8a5a2b"); c.rectangle(mxp + 90 + rnd.uniform(-30, 60), 700 + rnd.uniform(-60, 120), 14, 5); c.fill()
                sparkles(c, mxp + 120, 700, t, n=5, spread=80, seed=14)
        elif scene == "free":
            mouse(c, 680, 885, 1.0, t, mood="happy", face=1); confetti(c, t, starts[k] + 1.6, 1240, 600, seed=k); sparkles(c, 1240, 500, t, n=16, spread=500, seed=15)
        elif scene == "free_thanks":
            mouse(c, 680, 885, 1.1, t, mood="happy", face=1, talk=tk("mouse")); hearts(c, 900, 560, t); confetti(c, t, starts[k] + 0.3, 900, 400, seed=k)
        else:
            mouse(c, 600, 885, 1.0, t, talk=tk("mouse"), mood="neutral", face=1)
        return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300)
        dove(c, 330, 900, 1.2, t, king=True, flap=1, mood="happy", seed=1)
        mouse(c, 1600, 900, 1.2, t, mood="happy", face=-1)
        text(c, LB["moral"], 300, 120, (1, .9, .3)); text(c, LB["moral_text"], 500, 80, (1, 1, 1), maxw=1150); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))):
            balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
