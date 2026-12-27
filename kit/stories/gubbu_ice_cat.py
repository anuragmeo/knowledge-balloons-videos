# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 420..1500).
# Why ice floats:       ic_intro, ic_dance, ic_grid, ic_light, ic_berg, ic_lake
# Why cats' eyes glow:  ct_intro, ct_inside, ct_ray, ct_see, ct_dark, ct_friends
# Shared: end.  Speakers: gubbu, none.  Labels: brand, sub, water, ice, safe, mirror, light, none, cow, dog.
# Reusable: ice_cube(), glass(), molecule() (water, one big and two small balls), penguin(), pet() (sitting cat or dog with
# glowing eyes), eyeball() (cut-open eye with a shiny back layer), torch(), bg_night_wall().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, sun, lbl, lens, stars
from gubbu_rainbow_sea import fish, mountains
from gubbu_sky_snow import ease, grad_bg
from gubbu_fish_birds import snow
from kabootar_chuha import cloud
from nandi_vishal import bull

DK = (.1, .12, .32)

# ---------------- ice ----------------
def smile(c, x, y, r, cc="#1a2a6a"):
    for sg in (-1, 1): col(c, cc); ell(c, x + sg * r * .34, y - r * .08, r * .12, r * .17); c.fill(); col(c, "#ffffff"); c.arc(x + sg * r * .34 - r * .04, y - r * .15, r * .05, 0, TAU); c.fill()
    c.set_source_rgb(*hx(cc)); c.set_line_width(r * .09); c.arc(x, y + r * .14, r * .26, .4, math.pi - .4); c.stroke()

def ice_cube(c, x, y, r, t, rot=0.0, face=True, a=.88):
    """Slightly see-through ice cube, half-width r."""
    glow(c, x, y, r * 1.8, "#d8f8ff", .45); c.save(); c.translate(x, y); c.rotate(rot); d = r * .42
    for pts, cc in ((((-r, -r), (-r + d, -r - d), (r + d, -r - d), (r, -r)), "#ffffff"), (((r, -r), (r + d, -r - d), (r + d, r - d), (r, r)), "#8fd0f5")):
        c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); col(c, cc, a); c.fill_preserve(); c.set_source_rgba(.25, .5, .8, .8); c.set_line_width(max(3, r * .05)); c.stroke()
    rrect(c, -r, -r, 2 * r, 2 * r, r * .12); g = cairo.LinearGradient(-r, -r, r, r)
    for q, cc in ((0, "#f4fdff"), (.5, "#bfeaff"), (1, "#86cdf5")): g.add_color_stop_rgba(q, *hx(cc), a)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(.25, .5, .8, .8); c.set_line_width(max(3, r * .05)); c.stroke()
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(r * .09); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-r * .75, -r * .25); c.line_to(-r * .25, -r * .75); c.move_to(-r * .7, r * .1); c.line_to(-r * .55, -r * .05); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    if face: smile(c, 0, r * .1, r * .95)
    c.restore()

def glass(c, x, y, w, h, t, cubes=3):
    """Glass of water, base centre (x, y), with ice bobbing at the surface."""
    yw = y - h * .72; f = .86
    c.move_to(x - w / 2 * .97, yw); c.line_to(x + w / 2 * .97, yw); c.line_to(x + w / 2 * f, y - 16); c.line_to(x - w / 2 * f, y - 16); c.close_path(); c.set_source(vgrad(c, yw, y, [(0, "#8fe4ff"), (1, "#2f8fe8")])); c.fill()
    for i in range(cubes): r = w * .125; ice_cube(c, x + (i - (cubes - 1) / 2) * w * .3 - r * .2, yw + r * .55 + 9 * math.sin(t * 2 + i * 1.7), r, t, rot=.16 * math.sin(t * 1.4 + i * 2))
    c.move_to(x - w / 2 * .97, yw); c.line_to(x + w / 2 * .97, yw); c.line_to(x + w / 2 * f, y - 16); c.line_to(x - w / 2 * f, y - 16); c.close_path(); c.set_source_rgba(.25, .65, 1, .35); c.fill()
    rnd = random.Random(2)
    for i in range(12): q = (t * .25 + rnd.random()) % 1; c.set_source_rgba(1, 1, 1, .7 * (1 - q)); c.arc(x + rnd.uniform(-.38, .38) * w, y - 30 - q * h * .55, rnd.uniform(4, 10), 0, TAU); c.fill()
    c.move_to(x - w / 2, y - h); c.line_to(x - w / 2 * f, y); c.line_to(x + w / 2 * f, y); c.line_to(x + w / 2, y - h); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(15); c.stroke()
    c.set_source_rgba(1, 1, 1, .5); c.set_line_width(17); c.move_to(x - w * .4, y - h * .62); c.line_to(x - w * .37, y - h * .2); c.stroke()

def molecule(c, x, y, r, rot=0.0, face=True):
    c.save(); c.translate(x, y); c.rotate(rot)
    for sg in (-1, 1): c.arc(sg * r * .82, -r * .66, r * .46, 0, TAU); fill_outline(c, hx("#ffffff"), line=(.3, .5, .85), lw=max(2, r * .06))
    g = cairo.RadialGradient(-r * .3, -r * .35, r * .1, 0, 0, r); g.add_color_stop_rgb(0, *hx("#a8ecff")); g.add_color_stop_rgb(1, *hx("#2f86ff")); c.arc(0, 0, r, 0, TAU); c.set_source(g); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(max(2, r * .07)); c.stroke()
    c.rotate(-rot); smile(c, 0, 0, r) if face else None; c.restore()

def _layouts():
    a = 118; key = lambda q: (round(math.hypot(*q) / 60), math.atan2(q[1], q[0])); V = {}
    for cx, cy in [(0, 0)] + [(a * math.sqrt(3) * math.cos(j * TAU / 6), a * math.sqrt(3) * math.sin(j * TAU / 6)) for j in range(6)]:
        for j in range(6): x, y = cx + a * math.cos(j * TAU / 6 + math.pi / 6), cy + a * math.sin(j * TAU / 6 + math.pi / 6); V[(round(x), round(y))] = (x, y)
    ice = sorted(V.values(), key=key); b = 104; P = sorted(((b * (i + .5 * (j % 2)), b * .87 * j) for i in range(-4, 5) for j in range(-4, 5)), key=lambda q: math.hypot(*q))[:len(ice)]
    free = list(P); wat = []
    for q in sorted(ice, key=lambda q: -math.hypot(*q)): m = min(free, key=lambda w: math.hypot(w[0] - q[0], w[1] - q[1])); free.remove(m); wat.append((q, m))
    pairs = [(i, j) for i in range(len(wat)) for j in range(i) if abs(math.hypot(wat[i][0][0] - wat[j][0][0], wat[i][0][1] - wat[j][0][1]) - a) < 6]
    return wat, pairs
LAY, BONDS = _layouts()

def lattice(c, x, y, t, q):
    """q 0 = liquid (close together, jiggling), 1 = ice (open honeycomb, holding hands)."""
    pos = [(x + w[0] + (i_[0] - w[0]) * q + (1 - q) * 20 * math.sin(t * 2.1 + n * 1.9), y + w[1] + (i_[1] - w[1]) * q + (1 - q) * 20 * math.cos(t * 1.8 + n * 2.3)) for n, (i_, w) in enumerate(LAY)]
    if q > .6:
        c.set_source_rgba(1, 1, 1, (q - .6) / .4 * .95); c.set_line_width(15)
        for i, j in BONDS: c.move_to(*pos[i]); c.line_to(*pos[j])
        c.stroke()
    for n, (px, py) in enumerate(pos): molecule(c, px, py, 37, rot=(1 - q) * (t * .8 + n))

def penguin(c, x, y, s, t, wave=True):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(.05 * math.sin(t * 2.5))
    for sg in (-1, 1): ell(c, sg * 26, -4, 26, 10); fill_outline(c, hx("#ff9a2f"), lw=4)
    for sg in (-1, 1): c.save(); c.translate(sg * 60, -115); c.rotate(sg * (-.35 - (.9 + .4 * math.sin(t * 7)) * (wave and sg > 0))); ell(c, 0, 38, 17, 46); c.restore(); fill_outline(c, hx("#2a3568"), lw=4)
    ell(c, 0, -90, 70, 90); fill_outline(c, vgrad(c, -180, 0, [(0, "#4a5a9a"), (1, "#1f2850")]), lw=5); ell(c, 0, -72, 50, 66); col(c, "#ffffff"); c.fill()
    for sg in (-1, 1): ell(c, sg * 23, -132, 30, 28); col(c, "#ffffff"); c.fill()
    for sg in (-1, 1): eye(c, sg * 23, -132, .8, 1, (int(t * 10) % 41) in (0, 1)); glow(c, sg * 44, -108, 16, "#ff6f8a", .8)
    c.move_to(-16, -114); c.line_to(16, -114); c.line_to(0, -94); c.close_path(); fill_outline(c, hx("#ffb21a"), lw=3); c.restore()

# ---------------- cat ----------------
def pet(c, x, y, s, t, kind="cat", shine=0.0, look=0, wide=False):
    """Sitting cat (kind='dog' for a puppy), ground at y, about 420*s tall. shine 0..1 = eyes glowing green-gold."""
    cat = kind == "cat"; a, b, m = ("#ffb45a", "#f07a2a", "#fff3dc") if cat else ("#d99a62", "#9a5f36", "#fff0dc"); LN = (.3, .13, .08)
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 170, 18); c.set_source_rgba(0, 0, 0, .3); c.fill()
    w = 22 * math.sin(t * 2); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, src in ((50, LN), (40, hx(b))): c.set_source_rgb(*src); c.set_line_width(lw); c.move_to(95, -40); c.curve_to(190, -20, 220 + w, -110, 170 + w, -190); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.move_to(-115, 0); c.curve_to(-140, -120, -90, -230, 0, -230); c.curve_to(90, -230, 140, -120, 115, 0); c.close_path(); fill_outline(c, vgrad(c, -230, 0, [(0, a), (1, b)]), line=LN, lw=6)
    ell(c, 0, -95, 58, 88); col(c, m); c.fill()
    for sg in (-1, 1): rrect(c, sg * 42 - 30, -95, 60, 97, 28); fill_outline(c, hx(a), line=LN, lw=5); c.set_source_rgb(*LN); c.set_line_width(4); [(c.move_to(sg * 42 + o, -16), c.line_to(sg * 42 + o, -2), c.stroke()) for o in (-10, 10)]
    # head
    if cat:
        for sg in (-1, 1):
            c.move_to(sg * 122, -315); c.line_to(sg * 118, -468); c.line_to(sg * 28, -400); c.close_path(); fill_outline(c, hx(b), line=LN, lw=6); c.move_to(sg * 106, -355); c.line_to(sg * 104, -435); c.line_to(sg * 55, -398); c.close_path(); col(c, "#ffb0b8"); c.fill()
    ell(c, 0, -300, 135, 115); fill_outline(c, vgrad(c, -415, -185, [(0, a), (1, b)]), line=LN, lw=6)
    if cat:
        c.set_source_rgb(*hx("#c9521a")); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx, l in ((-30, 34), (0, 46), (30, 34)): c.move_to(dx, -402); c.line_to(dx * .8, -402 + l); c.stroke()
        for sg in (-1, 1):
            for dy in (-14, 14): c.move_to(sg * 126, -285 + dy); c.line_to(sg * 100, -282 + dy); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
    else:
        for sg in (-1, 1): c.move_to(sg * 78, -395); c.curve_to(sg * 160, -420, sg * 190, -300, sg * 158, -225); c.curve_to(sg * 130, -225, sg * 118, -290, sg * 78, -395); c.close_path(); fill_outline(c, hx("#7a4526"), line=LN, lw=6)
    ell(c, 0, -243, 62, 42); col(c, m); c.fill()
    for sg in (-1, 1): glow(c, sg * 88, -252, 30, "#ff5d7a", .6)
    c.move_to(-15, -266); c.line_to(15, -266); c.line_to(0, -248); c.close_path(); fill_outline(c, hx("#ff6f8a" if cat else "#3a2020"), line=LN, lw=3)
    c.set_source_rgb(*LN); c.set_line_width(5)
    for sg in (-1, 1): c.arc(sg * 14, -246, 14, .1 if sg > 0 else 0, math.pi); c.stroke()
    if cat:
        c.set_source_rgba(1, 1, 1, .95); c.set_line_width(4)
        for sg in (-1, 1):
            for dy in (-14, 0, 14): c.move_to(sg * 62, -243 + dy * .5); c.line_to(sg * 165, -248 + dy * 1.8); c.stroke()
    for sg in (-1, 1):
        ex, ey = sg * 54, -312
        if shine > 0: glow(c, ex, ey, 130, "#c8ff5a", .5 * shine * (.85 + .15 * math.sin(t * 5)))
        ell(c, ex, ey, 38, 41); g = cairo.RadialGradient(ex, ey, 4, ex, ey, 41); A, B = (hx("#fdffd0"), hx("#a8f03a")) if shine > .3 else (hx("#e8f59a"), hx("#6fae3a")); g.add_color_stop_rgb(0, *A); g.add_color_stop_rgb(1, *B); fill_outline(c, g, line=LN, lw=5)
        if shine < .95: ell(c, ex + look * 7, ey, 20 if wide or shine else 13, 29); col(c, "#141020", 1 - shine * .5); c.fill()
        col(c, "#ffffff"); c.arc(ex - 12, ey - 14, 9, 0, TAU); c.fill()
        if shine > .5: star4(c, ex, ey, 46 * shine * (.8 + .2 * math.sin(t * 6 + sg)), .9)
    c.restore()

def eyeball(c, x, y, r, t, ray=0.0, back=0.0):
    """Cut-open eye looking left; shiny layer at the back (right). ray / back 0..1 = light going in / coming out."""
    glow(c, x, y, r * 1.5, "#fff6d0", .5); c.arc(x, y, r, 0, TAU); g = cairo.RadialGradient(x - r * .2, y - r * .3, r * .1, x, y, r); g.add_color_stop_rgb(0, *hx("#fbfdff")); g.add_color_stop_rgb(1, *hx("#c8dcff")); fill_outline(c, g, line=DK, lw=9)
    c.arc(x - r * .86, y, r * .42, math.pi * .66, math.pi * 1.34); c.close_path(); fill_outline(c, hx("#c8f6ff"), line=DK, lw=7)
    for sg in (-1, 1): c.move_to(x - r * .87, y + sg * r * .46); c.line_to(x - r * .72, y + sg * r * .2); c.set_source_rgb(*hx("#7fc42f")); c.set_line_width(r * .1); c.stroke()
    ell(c, x - r * .6, y, r * .15, r * .29); fill_outline(c, vgrad(c, y - r * .29, y + r * .29, [(0, "#ffffff"), (1, "#8fdcff")]), line=DK, lw=6)
    # shiny back layer
    c.arc(x, y, r * .88, -.85, .85); c.set_source_rgb(*hx("#ff8a9a")); c.set_line_width(r * .06); c.stroke()
    for w, cc, al in ((r * .3, "#ffe45a", .35 + .15 * math.sin(t * 4)), (r * .13, "#ffd21f", 1), (r * .05, "#fffbd0", 1)): c.arc(x, y, r * .79, -.8, .8); c.set_source_rgba(*hx(cc), al); c.set_line_width(w); c.stroke()
    for i in range(5): v = -.64 + .32 * i; star4(c, x + r * .79 * math.cos(v), y + r * .79 * math.sin(v), r * .11 * (.6 + .4 * math.sin(t * 5 + i * 2)), 1)
    x0, x1 = x - r * 1.75, x + r * .72
    def beam(y0, yb, q, cc, rev):
        if q <= 0: return
        A, B = ((x1, yb), (x0, y0)) if rev else ((x0, y0), (x1, yb)); ex, ey = A[0] + (B[0] - A[0]) * q, A[1] + (B[1] - A[1]) * q; c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w, al in ((40, .3), (17, 1)): c.set_source_rgba(*hx(cc), al); c.set_line_width(w); c.move_to(*A); c.line_to(ex, ey); c.stroke()
        an = math.atan2(B[1] - A[1], B[0] - A[0]); c.save(); c.translate(ex, ey); c.rotate(an); c.move_to(38, 0); c.line_to(-14, -30); c.line_to(-14, 30); c.close_path(); fill_outline(c, hx(cc), line=DK, lw=4); c.restore(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    beam(y - r * .3, y + r * .03, min(ray, .985), "#ffb01f", False); beam(y + r * .36, y + r * .07, back, "#5fd83a", True)

def torch(c, x, y, s, ang, t, on=1.0, reach=700):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    if on > 0:
        g = cairo.LinearGradient(0, 0, reach, 0); g.add_color_stop_rgba(0, 1, .97, .7, .75 * on); g.add_color_stop_rgba(1, 1, .95, .6, 0); c.set_source(g); c.move_to(0, -34); c.line_to(reach, -190); c.line_to(reach, 190); c.line_to(0, 34); c.close_path(); c.fill()
    rrect(c, -170, -24, 130, 48, 12); fill_outline(c, vgrad(c, -24, 24, [(0, "#6fb8ff"), (1, "#2a5ad0")]), lw=4); c.move_to(-46, -24); c.line_to(-4, -42); c.line_to(-4, 42); c.line_to(-46, 24); c.close_path(); fill_outline(c, vgrad(c, -42, 42, [(0, "#ffd86a"), (1, "#e08a1a")]), lw=4)
    ell(c, -2, 0, 11, 40); fill_outline(c, hx("#fffbd8" if on > 0 else "#8a90b0"), lw=4); rrect(c, -118, -34, 28, 14, 6); fill_outline(c, hx("#ff4d6d"), lw=3); c.restore()

def night_static(bright):
    def f(c):
        c.set_source(vgrad(c, 0, 800, [(0, "#101050"), (.6, "#3a2f9a"), (1, "#8a5ac8")] if not bright else [(0, "#3a7ae0"), (.6, "#8fc8ff"), (1, "#ffe8c8")])); c.paint()
        T_ = ("#1f5a72", "#2a7282", "#3a9090") if not bright else ("#2f9a5c", "#4fbf6e", "#8ae69a")
        for i in range(6):
            x = 400 + i * 225
            for dx, dy, r, k in ((0, 560, 130, 0), (-75, 620, 95, 1), (80, 610, 95, 1), (-20, 520, 75, 2)): col(c, T_[k]); c.arc(x + dx, dy, r, 0, TAU); c.fill()
        c.set_source(vgrad(c, 760, H, [(0, "#b8709a"), (1, "#6a3a7a")] if not bright else [(0, "#ffc890"), (1, "#d8905a")])); c.rectangle(0, 800, W, H); c.fill(); c.set_source_rgba(.25, .1, .35, .45); c.set_line_width(5)
        for j in range(5):
            for i in range(12): c.rectangle(300 + i * 130 + (j % 2) * 65, 800 + j * 60, 130, 60); c.stroke()
        rrect(c, 200, 775, 1500, 44, 12); fill_outline(c, hx("#e09ab8" if not bright else "#ffe0b8"), lw=5)
        for i in range(14):
            x, y = 430 + i * 82, 865 + (i % 3) * 65
            for v in range(5): col(c, ("#ff7ab8", "#ffd84a", "#9fe0ff")[i % 3]); c.arc(x + 12 * math.cos(v * TAU / 5), y + 12 * math.sin(v * TAU / 5), 9, 0, TAU); c.fill()
            col(c, "#fff6b0"); c.arc(x, y, 7, 0, TAU); c.fill()
    return f

def bg_night_wall(c, t, moon=(1340, 190)):
    c.set_source_surface(cached("ct_night", night_static(False))); c.paint(); stars(c, t, 60, seed=4, y1=400)
    glow(c, *moon, 250, "#cfe0ff", .55); col(c, "#fff8de"); c.arc(*moon, 82, 0, TAU); c.fill(); col(c, "#e8dcb8", .7)
    for dx, dy, r in ((-25, -20, 16), (28, 24, 12), (18, -30, 8)): c.arc(moon[0] + dx, moon[1] + dy, r, 0, TAU); c.fill()
    motes(c, t, 26, seed=21, rgbh="#d8ff7a", area=(420, 420, 1500, 1000), up=8)

def butterfly2(c, x, y, s, t, cc): c.save(); c.translate(x, y); c.scale(s, s); butterfly(c, 0, 0, t * .6, cc); c.restore()

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu")
    gb = lambda x, y, r, **kw: gubbu(c, x, y, r, t, talk=g, **{"hat": scene.startswith("ic"), **kw})
    if scene == "ic_intro":
        grad_bg(c, t, [(0, "#ff9ad0"), (.6, "#ffc890"), (1, "#ffe8a0")]); rrect(c, 300, 960, 1320, 140, 20); fill_outline(c, vgrad(c, 960, 1080, [(0, "#d98a4a"), (1, "#8a4f22")]), lw=6)
        glass(c, 1130, 965, 520, 680, t); gb(650, 420, 155, look=1); lbl(c, "?", 1140, 150, 180); return
    if scene in ("ic_dance", "ic_grid"):
        ice = scene == "ic_grid"; grad_bg(c, t, [(0, "#3a7aff"), (1, "#7fe0ff")] if not ice else [(0, "#5a6af0"), (1, "#c8f0ff")]); q = ease((lt - .9) / 1.8) if ice else 0
        def inner(): c.set_source(vgrad(c, 60, 920, [(0, "#d8f6ff"), (1, "#7fc8ff")] if not ice else [(0, "#f4fcff"), (1, "#a8d4ff")])); c.paint(); lattice(c, 960, 490, t, q)
        lens(c, 960, 490, 415, t, inner); lbl(c, LB["ice" if q > .5 else "water"], 800, 990, 100); gb(1375, 890, 92, look=-1)
        if q >= 1: sparkles(c, 960, 420, t, n=9, spread=380)
        return
    if scene == "ic_light":
        grad_bg(c, t, [(0, "#8a5cff"), (.6, "#ff8ac8"), (1, "#ffd88a")]); q = ease((lt - .7) / 1.2); an = .2 * q + .015 * math.sin(t * 3) * q
        c.move_to(960, 640); c.line_to(860, 960); c.line_to(1060, 960); c.close_path(); fill_outline(c, vgrad(c, 640, 960, [(0, "#ffd86a"), (1, "#e08a1a")]), lw=6); col(c, "#ffe8b0", .6); ell(c, 960, 965, 420, 26); c.fill()
        c.save(); c.translate(960, 640); c.rotate(-an); rrect(c, -430, -17, 860, 34, 17); fill_outline(c, hx("#ff5d8f"), lw=5)
        X, r = 300, 105; rrect(c, -X - r - 8, -17 - 2 * r - 14, 2 * r + 16, 2 * r + 14, 16); fill_outline(c, vgrad(c, -240, -17, [(0, "#8fe4ff"), (1, "#1f7ae8")]), line=(1, 1, 1), lw=9); smile(c, -X, -17 - r, r * .95)
        ice_cube(c, X - 15, -17 - r, r, t); c.restore(); c.arc(960, 640, 22, 0, TAU); fill_outline(c, hx("#ffd23f"), lw=5)
        lbl(c, LB["water"], 640, 385, 84); lbl(c, LB["ice"], 1265, 165 if q > .5 else 300, 84); gb(850, 215, 105, look=1); return
    if scene == "ic_berg":
        c.set_source(vgrad(c, 0, 420, [(0, "#3a9aff"), (1, "#ffe0d0")])); c.paint(); sun(c, 1390, 130, 60, t); cloud(c, 1130, 110, .7); c.set_source(vgrad(c, 400, H, [(0, "#3fd0ee"), (1, "#0c3a94")])); c.rectangle(0, 400, W, H); c.fill()
        dy = 9 * math.sin(t * 1.3); c.save(); c.translate(1010, dy); c.set_line_join(cairo.LINE_JOIN_ROUND)
        pts = ((-150, 400), (-120, 330), (-60, 305), (50, 290), (110, 335), (165, 400), (270, 450), (330, 590), (270, 720), (290, 830), (140, 960), (10, 1020), (-130, 940), (-250, 800), (-230, 690), (-320, 560), (-260, 450)); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); fill_outline(c, vgrad(c, 290, 1020, [(0, "#ffffff"), (.2, "#d8f6ff"), (1, "#6fb8f0")]), line=(.3, .55, .85), lw=7)
        c.set_source_rgba(1, 1, 1, .5)
        for tri in (((-60, 305), (50, 290), (20, 400)), ((-260, 450), (-100, 440), (-180, 640)), ((60, 460), (270, 450), (130, 700)), ((-130, 700), (60, 760), (-60, 900))): c.move_to(*tri[0]); c.line_to(*tri[1]); c.line_to(*tri[2]); c.close_path(); c.fill()
        penguin(c, 0, 306, .72, t); smile(c, 0, 620, 150); c.restore()
        c.set_source_rgba(.1, .5, .9, .3); c.move_to(300, H)
        for x in range(300, 1660, 20): c.line_to(x, 405 + 9 * math.sin(x / 80 + t * 1.8))
        c.line_to(1660, H); c.close_path(); c.fill(); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(7)
        for x in range(300, 1660, 20): (c.move_to if x == 300 else c.line_to)(x, 405 + 9 * math.sin(x / 80 + t * 1.8))
        c.stroke(); light_shafts(c, t, (480, 1250), top=410, width=120, slant=160, a=.2, rgbh="#eaffff")
        for i, (x, y, cc, f) in enumerate(((540, 860, "#ff8a1f", 1), (1420, 950, "#ffd23f", -1), (590, 1000, "#ff5d9a", 1))): fish(c, x + 25 * math.sin(t * .8 + i), y, .62, t, cc, f, i)
        gb(560, 230, 105, look=1); return
    if scene == "ic_lake":
        c.set_source(vgrad(c, 0, 420, [(0, "#5a8af0"), (1, "#e8f2ff")])); c.paint()
        for i in range(8):
            x = 380 + i * 165
            for j in range(3): w = 72 - j * 17; yy = 372 - j * 50; c.move_to(x - w, yy); c.line_to(x, yy - 90); c.line_to(x + w, yy); c.close_path(); fill_outline(c, vgrad(c, yy - 90, yy, [(0, "#ffffff"), (1, "#5a9ac0")]), line=(.3, .4, .6), lw=3)
        c.set_source(vgrad(c, 460, H, [(0, "#4fd0f0"), (1, "#0f4aa8")])); c.rectangle(0, 460, W, H); c.fill(); light_shafts(c, t, (450, 800, 1150), top=460, width=130, slant=200, a=.22, rgbh="#eaffff")
        c.set_source(vgrad(c, 370, 500, [(0, "#ffffff"), (.4, "#d8f4ff"), (1, "#8fd0f5")])); c.move_to(0, 370); c.line_to(W, 370); c.line_to(W, 480)
        for x in range(W, -1, -60): c.line_to(x, 488 + 14 * math.sin(x / 70))
        c.close_path(); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .95); c.set_line_width(6); c.stroke(); lbl(c, LB["ice"], 1010, 432, 64, (1, .9, .3))
        for i in range(8):
            x = 420 + i * 155; c.set_source_rgb(*hx(("#2fc88a", "#ff8ab0")[i % 2])); c.set_line_width(17); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x, H); c.curve_to(x + 22, 1020, x - 26, 970, x + 16 * math.sin(t * 1.5 + i), 910 - 20 * (i % 3)); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
        for i, (x, y, s, cc, f) in enumerate(((700, 680, 1.25, "#ff8a1f", 1), (1240, 650, 1.05, "#ff5d9a", -1), (960, 800, 1.3, "#ffd23f", 1), (1370, 850, .9, "#b07bff", -1), (560, 860, .9, "#3dffb0", 1))): fish(c, x + 45 * math.sin(t * .7 + i * 2), y, s, t, cc, f, i)
        snow(c, t, 0); penguin(c, 1300, 385, 1.0, t); gb(640, 255, 110, look=1, mood="happy"); lbl(c, LB["safe"], 960, 1000, 84, maxw=1000); confetti(c, t, T + .6, 960, 500, seed=k); return
    if scene == "ct_intro":
        bg_night_wall(c, t); q = ease((lt - .4) / .6); pet(c, 1130, 782, 1.12, t, shine=q); gb(650, 400, 150, look=1); lbl(c, "?", 1130, 170, 170); return
    if scene in ("ct_inside", "ct_ray"):
        grad_bg(c, t, [(0, "#ffb84a"), (.5, "#ff7ab0"), (1, "#8a5cff")]); r = ease((lt - .3) / 1.1) if scene == "ct_ray" else 0; b = ease((lt - 1.6) / 1.1) if scene == "ct_ray" else 0
        X, Y, rr = (1000, 520, 330) if scene == "ct_inside" else (1080, 520, 330)
        eyeball(c, X, Y, rr, t, r, b)
        if scene == "ct_inside":
            lbl(c, LB["mirror"], 1130, 965, 92); c.set_source_rgb(1, 1, 1); c.set_line_width(9); c.move_to(1240, 905); c.line_to(1246, 700); c.stroke(); c.move_to(1246, 680); c.line_to(1226, 722); c.line_to(1267, 721); c.close_path(); c.fill(); pet(c, 560, 1050, .62, t, look=1); gb(600, 215, 110, look=1)
        else:
            lbl(c, LB["light"], 610, 265, 74); pet(c, 1310, 1068, .5, t, shine=b); gb(600, 860, 110, look=1)
        return
    if scene == "ct_see":
        bg_night_wall(c, t, moon=(560, 150)); pet(c, 650, 782, .92, t, shine=0, look=1)
        def inner(): c.set_source_surface(cached("ct_day", night_static(True)), 130, -130); c.paint(); [butterfly2(c, 1130 + i * 90 + 50 * math.sin(t * .8 + i * 2), 330 + (i % 2) * 130 + 30 * math.cos(t + i), 2.4, t + i, cc) for i, cc in enumerate(("#ff5d8f", "#ffd23f", "#ffffff"))]; light_shafts(c, t, (900, 1100), a=.15)
        for i, r_ in enumerate((14, 22, 30)): col(c, "#ffd23f"); c.arc(800 + i * 42, 440 - i * 14, r_ * .7, 0, TAU); c.fill()
        lens(c, 1200, 420, 262, t, inner); gb(1310, 890, 100, look=-1, mood="happy"); return
    if scene == "ct_dark":
        bg_night_wall(c, t, moon=(-500, -500)); q = ease(lt / .8); pet(c, 1120, 782, 1.12, t, shine=1 - q, wide=True); c.set_source_rgba(.01, .01, .06, .74 * q); c.paint(); gb(640, 440, 135, look=1)
        # a light bulb, crossed out
        c.save(); c.translate(1130, 165); c.arc(0, -15, 62, 0, TAU); fill_outline(c, vgrad(c, -80, 50, [(0, "#fff6b0"), (1, "#ffc23d")]), line=(1, 1, 1), lw=6); rrect(c, -27, 42, 54, 42, 8); fill_outline(c, hx("#b8c0d8"), line=(1, 1, 1), lw=5)
        for w, cc in ((30, "#ffffff"), (18, "#ff2d4e")): c.set_source_rgb(*hx(cc)); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-85, 85); c.line_to(85, -90); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT); c.restore(); lbl(c, LB["none"], 960, 950, 80, maxw=1000); return
    if scene == "ct_friends":
        bg_night_wall(c, t); c.set_source(vgrad(c, 700, H, [(0, "#3f9a88"), (1, "#1f5a6a")])); c.rectangle(0, 700, W, H); c.fill()
        bull(c, 690, 1000, 1.05, t, mood="happy", face=1); pet(c, 1270, 1000, .98, t, kind="dog", shine=1)
        bob = 4 * math.sin(t * 2.4); hx0, hy0 = 690 + 165 * 1.05, 1000 + (-290 - bob) * 1.05
        for sg in (-1, 1): ex, ey = hx0 + sg * 38, hy0 - 19; glow(c, ex, ey, 105, "#8affd0", .75); star4(c, ex, ey, 36 * (.8 + .2 * math.sin(t * 6 + sg)), .95, "#d8fff0")
        gb(960, 235, 125, mood="happy"); lbl(c, LB["cow"], 640, 520, 84); lbl(c, LB["dog"], 1270, 505, 84); confetti(c, t, T + .5, 960, 450, seed=k); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); cloud(c, 560, 940, 1.1, .8); cloud(c, 1370, 950, 1.1, .8); gubbu(c, 960, 330, 130, t, mood="happy", hat=False)
        for j, (cc, x) in enumerate((("#3da5ff", 640), ("#ffc23d", 1280))): balloon(c, x, 380 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 640, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
    raise ValueError(scene)
