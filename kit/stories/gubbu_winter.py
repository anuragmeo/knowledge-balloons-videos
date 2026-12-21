# Scenes for winter "Why? How?" Shorts with Gubbu the balloon (render with --short; keep content in x 420..1500).
# Shortest day (winter solstice): sol_intro, sol_spin, sol_tilt, sol_lowsun, sol_night, sol_longer
# Breath cloud in winter:         br_intro, br_inside, br_meet, br_drops, br_cloud, br_sky
# Shared: end.  Speakers: gubbu, kid, none.
# labels used: brand, sub, india, summer, winter, warm, cold.
from kbstyle import *

ROBES.setdefault("kid", "#3d7bff")

def beanie(c, x, y, w, cc="#3d7bff", band="#ffffff"):
    """Woolly hat whose brim centre is at (x, y), brim width w."""
    c.save(); c.translate(x, y); c.scale(1, .9); c.arc(0, 0, w / 2, math.pi, TAU); c.restore()
    fill_outline(c, vgrad(c, y - w / 2, y, [(0, "#%02x%02x%02x" % tuple(int(v * 255) for v in shade(cc, 1.35))), (1, cc)]), lw=3)
    c.set_source_rgba(1, 1, 1, .35); c.set_line_width(3)
    for k in range(-3, 4): c.move_to(x + k * w / 9, y - 4); c.line_to(x + k * w / 12, y - w * .4); c.stroke()
    rrect(c, x - w * .55, y - w * .08, w * 1.1, w * .2, w * .08); fill_outline(c, hx(band), lw=3)
    c.arc(x, y - w * .48, w * .13, 0, TAU); fill_outline(c, hx(band), lw=3)

def gubbu(c, x, y, r, t, talk=0.0, mood="smile", hat=True, look=0):
    y += math.sin(t * 2) * 14
    balloon(c, x, y, r, "#ff3b5c", t, face=False)
    s = r / 95
    for sg in (-1, 1):
        g = cairo.RadialGradient(x + sg * r * .45, y + r * .15, 0, x + sg * r * .45, y + r * .15, r * .16); g.add_color_stop_rgba(0, 1, .7, .75, .7); g.add_color_stop_rgba(1, 1, .7, .75, 0)
        c.set_source(g); c.arc(x + sg * r * .45, y + r * .15, r * .16, 0, TAU); c.fill()
    blink = (int(t * 10) % 39) in (0, 1)
    for sg in (-1, 1):
        ex, ey = x + sg * r * .27, y - r * .14
        if blink:
            c.set_source_rgb(*hx("#4a0f20")); c.set_line_width(r * .04); c.arc(ex, ey, r * .11, math.pi * 1.15, math.pi * 1.85); c.stroke(); continue
        col(c, "#ffffff"); ell(c, ex, ey, r * .14, r * .17); c.fill_preserve(); c.set_source_rgba(.3, .05, .12, .9); c.set_line_width(r * .025); c.stroke()
        ix = ex + look * r * .03
        g = cairo.RadialGradient(ix, ey + r * .03, 1, ix, ey, r * .1); g.add_color_stop_rgb(0, *hx("#7a6aff")); g.add_color_stop_rgb(1, *hx("#2a1a6a"))
        c.set_source(g); ell(c, ix, ey + r * .02, r * .1, r * .12); c.fill()
        col(c, "#120820"); ell(c, ix, ey + r * .03, r * .05, r * .06); c.fill()
        col(c, "#ffffff"); c.arc(ix - r * .04, ey - r * .05, r * .04, 0, TAU); c.fill(); c.arc(ix + r * .03, ey + r * .06, r * .015, 0, TAU); c.fill()
        c.set_source_rgb(*hx("#6a0f25")); c.set_line_width(r * .035); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.arc(ex, ey - r * .12, r * .12, math.pi * 1.25, math.pi * 1.75); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    my = y + r * .3
    if talk > 0.05:
        c.save(); c.translate(x, my - r * .06); c.scale(1, .55 + .9 * talk); c.move_to(-r * .2, 0); c.line_to(r * .2, 0); c.arc(0, 0, r * .2, 0, math.pi); c.close_path(); c.restore()
        col(c, "#6a0f25"); c.fill_preserve(); c.save(); c.clip(); col(c, "#ff8aa0"); c.arc(x, my + r * .16, r * .12, 0, TAU); c.fill(); c.restore()
    elif mood == "happy":
        c.arc(x, my - r * .08, r * .2, 0.15, math.pi - 0.15); c.close_path(); col(c, "#6a0f25"); c.fill()
    else:
        c.set_source_rgb(*hx("#6a0f25")); c.set_line_width(r * .05); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.arc(x, my - r * .12, r * .2, .5, math.pi - .5); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    if hat: beanie(c, x, y - r * 1.02, r * 1.05, "#3dbb7a", "#fff6e0")

def stars(c, t, n=60, seed=3, y1=700):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.uniform(380, 1540), rnd.uniform(20, y1); a = .5 + .5 * math.sin(t * rnd.uniform(1, 3) + i)
        if i % 6 == 0: star4(c, x, y, 12 * (.6 + .4 * a), a)
        else: c.set_source_rgba(1, 1, .9, .3 + .6 * a); c.arc(x, y, rnd.uniform(1.5, 3.5), 0, TAU); c.fill()

def space_static(c):
    c.set_source(vgrad(c, 0, H, [(0, "#0b0f3a"), (1, "#2a1a6a")])); c.paint()
    rnd = random.Random(1)
    for i in range(10): glow(c, rnd.uniform(300, 1600), rnd.uniform(0, H), rnd.uniform(80, 200), ["#ff7ac8", "#7ad0ff", "#b07bff"][i % 3], .18)

def bg_space(c, t):
    c.set_source_surface(cached("space", space_static)); c.paint(); stars(c, t, 70, seed=5, y1=H)

def earth(c, x, y, r, t, tilt=0.4, spin=1.0, india=None, lit_from=None):
    glow(c, x, y, r * 1.35, "#6ad0ff", .45)
    c.save(); c.translate(x, y); c.rotate(tilt)
    c.arc(0, 0, r, 0, TAU); g = cairo.RadialGradient(-r * .3, -r * .35, r * .1, 0, 0, r); g.add_color_stop_rgb(0, *hx("#6fd0ff")); g.add_color_stop_rgb(1, *hx("#1a5fd0")); c.set_source(g); c.fill_preserve()
    c.save(); c.clip()
    rnd = random.Random(2); off = t * 60 * spin
    for i in range(9):
        bx = rnd.uniform(-2 * r, 2 * r); by = rnd.uniform(-.75 * r, .75 * r); br = rnd.uniform(.18, .34) * r
        xx = ((bx + off + 2 * r) % (4 * r)) - 2 * r
        col(c, ["#4fc46a", "#6ad87a", "#c9b46a"][i % 3]); ell(c, xx, by, br * 1.3, br * .8); c.fill()
    col(c, "#ffffff", .9); ell(c, 0, -r, r * .7, r * .2); c.fill(); ell(c, 0, r, r * .7, r * .2); c.fill()
    if lit_from is not None:  # night side (away from the light), in screen space
        c.rotate(-tilt); gx = cairo.LinearGradient(-r * lit_from, 0, r * lit_from, 0)
        gx.add_color_stop_rgba(0, 0, 0, .1, 0); gx.add_color_stop_rgba(.45, 0, 0, .1, 0); gx.add_color_stop_rgba(.6, 0, 0, .15, .55); gx.add_color_stop_rgba(1, 0, 0, .15, .7)
        c.set_source(gx); c.paint(); c.rotate(tilt)
    c.restore()
    c.arc(0, 0, r, 0, TAU); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(4); c.stroke()
    c.set_source_rgba(1, .95, .6, .9); c.set_line_width(7); c.set_dash([18, 12]); c.move_to(0, -r * 1.35); c.line_to(0, r * 1.35); c.stroke(); c.set_dash([])
    if india is not None:
        ix, iy = r * .22, -r * .32
        glow(c, ix, iy, 40, "#ffb627", .7 + .2 * math.sin(t * 5)); col(c, "#ff8a00"); c.arc(ix, iy, 11, 0, TAU); c.fill()
    c.restore()
    if india is not None:
        ca, sa = math.cos(tilt), math.sin(tilt); ix, iy = r * .22, -r * .32
        px, py = x + ix * ca - iy * sa, y + ix * sa + iy * ca
        lx, ly = x - 20, y - r - 110
        c.set_source_rgba(1, 1, 1, .9); c.set_line_width(4); c.move_to(px - 6, py - 14); c.line_to(lx + 10, ly + 40); c.stroke()
        im, h = textimg(india, 54, (1, .9, .3), 400); c.set_source_surface(im, lx - W / 2, ly - h / 2); c.paint()

def sun(c, x, y, r, t):
    glow(c, x, y, r * 3.2, "#ffcf5a", .55); glow(c, x, y, r * 1.6, "#fff1b0", .8)
    c.save(); c.translate(x, y); c.rotate(t * .3)
    col(c, "#ffb21a")
    for k in range(12): c.save(); c.rotate(k * TAU / 12); c.move_to(r * 1.05, -r * .12); c.line_to(r * 1.45, 0); c.line_to(r * 1.05, r * .12); c.close_path(); c.fill(); c.restore()
    c.restore()
    g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r); g.add_color_stop_rgb(0, *hx("#fff6c2")); g.add_color_stop_rgb(1, *hx("#ffb21a")); c.set_source(g); c.arc(x, y, r, 0, TAU); c.fill()
    for sg in (-1, 1): col(c, "#7a3a10"); ell(c, x + sg * r * .3, y - r * .1, r * .07, r * .1); c.fill()
    c.set_source_rgb(*hx("#7a3a10")); c.set_line_width(r * .06); c.arc(x, y + r * .05, r * .3, .5, math.pi - .5); c.stroke()

def house(c, x, y, s, lit=False):
    rrect(c, x - 130 * s, y - 200 * s, 260 * s, 200 * s, 10 * s); fill_outline(c, vgrad(c, y - 200 * s, y, [(0, "#ffe0b3"), (1, "#f0b47a")]), lw=4)
    c.move_to(x - 160 * s, y - 190 * s); c.line_to(x, y - 330 * s); c.line_to(x + 160 * s, y - 190 * s); c.close_path(); fill_outline(c, vgrad(c, y - 330 * s, y - 190 * s, [(0, "#ff6f5a"), (1, "#c2412b")]), lw=4)
    for dx in (-70, 70):
        if lit: glow(c, x + dx * s, y - 120 * s, 90 * s, "#ffcf5a", .6)
        rrect(c, x + dx * s - 35 * s, y - 155 * s, 70 * s, 70 * s, 8 * s); fill_outline(c, hx("#ffe27a" if lit else "#8fd6ff"), lw=3)
    rrect(c, x - 30 * s, y - 95 * s, 60 * s, 95 * s, 8 * s); fill_outline(c, hx("#8a4a22"), lw=3)

def ground(c, y, top="#e8f4ff", bot="#b9d8f0"):
    c.set_source(vgrad(c, y, H, [(0, top), (1, bot)])); c.move_to(0, H)
    for x in range(0, W + 60, 60): c.line_to(x, y - 18 * math.sin(x / 200))
    c.line_to(W, H); c.close_path(); c.fill()

def snow(c, t, n=50, seed=6):
    rnd = random.Random(seed)
    for i in range(n):
        x0, ph, r = rnd.uniform(380, 1540), rnd.uniform(0, 1), rnd.uniform(3, 8)
        y = ((ph + t * .08 * (r / 5)) % 1) * H; x = x0 + 25 * math.sin(t + i)
        c.set_source_rgba(1, 1, 1, .85); c.arc(x, y, r, 0, TAU); c.fill()

def frost_static(c):
    c.set_source(vgrad(c, 0, 800, [(0, "#8fc8ff"), (.7, "#dceeff"), (1, "#fff1dc")])); c.paint()
    glow(c, 1350, 220, 300, "#fff3c0", .6); col(c, "#fff8e0"); c.arc(1350, 220, 60, 0, TAU); c.fill()
    for k, cc in enumerate(("#cfe3f5", "#b8d4ee")):
        col(c, cc); c.move_to(0, H)
        for x in range(0, W + 80, 80): c.line_to(x, 640 + k * 50 - 40 * math.sin(x / 260 + k * 2))
        c.line_to(W, H); c.close_path(); c.fill()
    for x in (440, 560, 1400, 1500):
        col(c, "#5a3a22"); c.rectangle(x - 10, 600, 20, 120); c.fill()
        for k in range(3):
            col(c, ["#2f8a5c", "#3fa06a", "#4fb07a"][k]); c.move_to(x - 80 + k * 15, 640 - k * 70); c.line_to(x, 520 - k * 70); c.line_to(x + 80 - k * 15, 640 - k * 70); c.close_path(); c.fill()
            col(c, "#ffffff", .9); c.move_to(x - 30 + k * 8, 560 - k * 70); c.line_to(x, 520 - k * 70); c.line_to(x + 30 - k * 8, 560 - k * 70); c.close_path(); c.fill()
    ground(c, 820)

def bg_frost(c, t):
    c.set_source_surface(cached("frost", frost_static)); c.paint(); snow(c, t, 40); motes(c, t, 15, seed=9, rgbh="#ffffff", area=(380, 0, 1540, 900))

def breath(c, x, y, t, face=1, period=2.6, big=1.0, warm=False):
    q = (t % period) / period
    if q > .75: return
    p = q / .75
    for i in range(6):
        pp = max(0, p - i * .06)
        if pp <= 0: continue
        bx = x + face * (40 + pp * 260) * big; by = y - pp * 50 * big + 10 * math.sin(i * 2 + t * 3); r = (14 + pp * 55) * big * (1 - i * .08)
        c.set_source_rgba(1, 1, 1, .75 * (1 - pp) + .1); c.arc(bx, by, r, 0, TAU); c.fill()

def kid(c, x, y, s, t, talk=0.0, mood="smile", face=1):
    person(c, x, y, s, "kid", t, talk=talk, mood=mood, face=face)
    yb = y - 75 + math.sin(t * 2.2 + x) * 5; hy = yb - 305 * s
    beanie(c, x, hy - 40 * s, 160 * s, "#ff5d8f", "#ffffff")
    c.set_source(vgrad(c, hy + 70 * s, hy + 100 * s, [(0, "#ffd23f"), (1, "#f2a516")])); rrect(c, x - 70 * s, hy + 68 * s, 140 * s, 34 * s, 14 * s); c.fill()
    return x + face * 18 * s, hy + 40 * s

def lens(c, x, y, r, t, inner):
    glow(c, x, y, r * 1.3, "#fff1b0", .35)
    c.save(); c.arc(x, y, r, 0, TAU); c.clip(); inner(); c.restore()
    c.arc(x, y, r, 0, TAU); c.set_source_rgba(*hx("#ffd23f"), 1); c.set_line_width(16); c.stroke()
    c.arc(x, y, r - 10, 0, TAU); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(4); c.stroke()

def vapour(c, x, y, r, t, drop=0.0, n=70, seed=4):
    rnd = random.Random(seed)
    for i in range(n):
        ang, rr, ph = rnd.uniform(0, TAU), rnd.uniform(0, r * .9), rnd.uniform(0, TAU)
        px = x + rr * math.cos(ang) + 20 * math.sin(t * 2 + ph); py = y + rr * math.sin(ang) + 20 * math.cos(t * 1.7 + ph)
        cx_, cy_ = x + (i % 7 - 3) * r * .22, y + (i // 7 % 5 - 2) * r * .3   # cluster centres for droplets
        px, py = px + (cx_ - px) * drop * .85, py + (cy_ - py) * drop * .85
        if drop < .5:
            c.set_source_rgba(.85, .95, 1, .35 + .3 * math.sin(t * 3 + ph)); c.arc(px, py, 4 + 2 * drop, 0, TAU); c.fill()
        else:
            g = cairo.RadialGradient(px - 4, py - 4, 1, px, py, 14); g.add_color_stop_rgb(0, *hx("#e8f8ff")); g.add_color_stop_rgb(1, *hx("#3da5ff"))
            c.set_source(g); c.arc(px, py, 6 + 8 * (drop - .5) * 2, 0, TAU); c.fill()

def lbl(c, s, x, y, size=58, rgbf=(1, .9, .3), maxw=600):
    im, h = textimg(s, size, rgbf, maxw); c.set_source_surface(im, x - W / 2, y - h / 2); c.paint()

def draw(c, scene, t, lt, d, speaker, k, R):
    tk = R.tk; LB = R.cfg.get("labels", {}); starts = R.starts; p = min(lt / d, 1)
    g = tk("gubbu")
    # ---------- shortest day ----------
    if scene == "sol_intro":
        c.set_source(vgrad(c, 0, H, [(0, "#2a2a7a"), (.55, "#ff7a8a"), (1, "#ffc27a")])); c.paint(); stars(c, t, 30, y1=400)
        sun(c, 1250, 760 + p * 200, 80, t); ground(c, 860, "#8fcf8a", "#4f9a55"); house(c, 600, 900, .9, lit=True)
        gubbu(c, 960, 430, 170, t, talk=g); sparkles(c, 960, 300, t, n=8, spread=300); return
    if scene == "sol_spin":
        bg_space(c, t); earth(c, 960, 520, 300, t, tilt=0.41, spin=1.5)
        gubbu(c, 1350, 880, 90, t, talk=g, hat=True, look=-1); return
    if scene == "sol_tilt":
        bg_space(c, t); sun(c, 470, 520, 120, t)
        for i in range(6):  # sun rays travelling to Earth
            q = ((t * .5 + i / 6) % 1); star4(c, 600 + q * 420, 520 + (i - 2.5) * 50, 9, 1 - q)
        earth(c, 1220, 560, 230, t, tilt=0.41, spin=0.0, india=LB.get("india", "India"), lit_from=1.0)
        gubbu(c, 700, 900, 80, t, talk=g, look=1); return
    if scene == "sol_lowsun":
        c.set_source(vgrad(c, 0, 860, [(0, "#4aa8ff"), (1, "#fff0c4")])); c.paint()
        ground(c, 860, "#9be6a4", "#4fa84a"); house(c, 960, 900, .8)
        c.set_source_rgba(1, 1, 1, .7); c.set_line_width(5); c.set_dash([14, 14])
        c.save(); c.translate(960, 860); c.scale(480, 640); c.arc(0, 0, 1, math.pi, TAU); c.restore(); c.stroke()
        c.set_source_rgba(1, .85, .3, .95); c.set_line_width(7)
        c.save(); c.translate(960, 860); c.scale(480, 330); c.arc(0, 0, 1, math.pi, TAU); c.restore(); c.stroke(); c.set_dash([])
        lbl(c, LB.get("summer", "Summer"), 960, 170, 52, (1, 1, 1)); lbl(c, LB.get("winter", "Winter"), 960, 470, 52)
        a = math.pi + math.pi * ((lt / d * 1.3) % 1); sun(c, 960 + 480 * math.cos(a), 860 + 330 * math.sin(a), 55, t)
        gubbu(c, 1330, 680, 75, t, talk=g); return
    if scene == "sol_night":
        c.set_source(vgrad(c, 0, H, [(0, "#060a2e"), (1, "#2a2a7a")])); c.paint(); stars(c, t, 80, y1=700)
        glow(c, 650, 230, 160, "#e8f0ff", .5); col(c, "#f4f4ff"); c.arc(650, 230, 70, 0, TAU); c.fill(); col(c, "#060a2e"); c.arc(680, 210, 62, 0, TAU); c.fill()
        ground(c, 860, "#2f6a5a", "#1a3a3a"); house(c, 820, 900, .8, lit=True)
        gubbu(c, 1270, 520, 130, t, talk=g); return
    if scene == "sol_longer":
        q = min(lt / d, 1)
        c.set_source(vgrad(c, 0, 860, [(0, "#3aa0ff"), (1, "#fff0c4")])); c.paint(); ground(c, 860, "#9be6a4", "#4fa84a")
        for i, hgt in enumerate((330, 400, 470, 540)):
            if q * 4 < i: break
            c.set_source_rgba(1, .85, .3, .5 + .12 * i); c.set_line_width(5)
            c.save(); c.translate(960, 860); c.scale(480, hgt); c.arc(0, 0, 1, math.pi, TAU); c.restore(); c.stroke()
        sun(c, 960, 860 - 330 - 210 * q, 70, t)
        gubbu(c, 1290, 690, 100, t, talk=g, mood="happy"); confetti(c, t, starts[k] + .6, 960, 400, seed=k); sparkles(c, 960, 300, t, n=12, spread=400); return
    # ---------- breath cloud ----------
    if scene in ("br_intro", "br_cloud"):
        bg_frost(c, t)
        mx, my = kid(c, 720, 1010, .95, t, talk=tk("kid"), mood="happy", face=1)
        breath(c, mx, my, t, big=1.0 if scene == "br_intro" else 1.5, period=2.6 if scene == "br_intro" else 2.0)
        gubbu(c, 1300, 450, 120, t, talk=g, mood="happy" if scene == "br_cloud" else "smile", look=-1)
        if scene == "br_cloud": sparkles(c, 1050, 600, t, n=10, spread=250, seed=4)
        return
    if scene == "br_inside":
        c.set_source(vgrad(c, 0, H, [(0, "#ffb27a"), (1, "#ff6f8a")])); c.paint(); motes(c, t, 25, rgbh="#fff2c4", area=(380, 0, 1540, H))
        def inner():
            c.set_source(vgrad(c, 120, 820, [(0, "#ffcf8a"), (1, "#ff8a5a")])); c.paint(); vapour(c, 960, 470, 340, t, 0.0)
        lens(c, 960, 470, 340, t, inner); lbl(c, LB.get("warm", "Warm"), 960, 470, 64, (1, 1, 1))
        gubbu(c, 1330, 900, 85, t, talk=g, look=-1); return
    if scene == "br_meet":
        c.set_source(vgrad(c, 0, H, [(0, "#8fc8ff"), (1, "#dceeff")])); c.paint()
        glow(c, 700, 500, 380, "#ff9a5a", .45)
        snow(c, t, 40)
        mx, my = kid(c, 650, 1010, .95, t, mood="smile", face=1)
        rnd = random.Random(3)
        for i in range(40):
            q = (t * .35 + rnd.random()) % 1; px = mx + 20 + q * 900; py = my - 60 + rnd.uniform(-80, 80) * (0.3 + q) - q * 60
            cold = min(max((px - 900) / 250, 0), 1)
            rr, gg, bb = 1 - .6 * cold, .65 + .25 * cold, .35 + .65 * cold
            c.set_source_rgba(rr, gg, bb, .85); c.arc(px, py, 6 + 6 * cold, 0, TAU); c.fill()
        lbl(c, LB.get("warm", "Warm"), 700, 180, 60, (1, .75, .4)); lbl(c, LB.get("cold", "Cold"), 1300, 180, 60, (.6, .9, 1))
        gubbu(c, 1320, 640, 80, t, talk=g, look=-1); return
    if scene == "br_drops":
        c.set_source(vgrad(c, 0, H, [(0, "#5aa8ff"), (1, "#bfe2ff")])); c.paint(); snow(c, t, 30)
        q = min(lt / (d * .8), 1)
        def inner():
            c.set_source(vgrad(c, 120, 820, [(0, "#d8f0ff"), (1, "#8fc8ff")])); c.paint(); vapour(c, 960, 470, 340, t, q)
        lens(c, 960, 470, 340, t, inner)
        gubbu(c, 1330, 900, 85, t, talk=g, look=-1)
        if q >= 1: sparkles(c, 960, 470, t, n=10, spread=300)
        return
    if scene == "br_sky":
        c.set_source(vgrad(c, 0, H, [(0, "#3aa0ff"), (.8, "#bfe6ff"), (1, "#ffffff")])); c.paint()
        for i, (cy, s, sp) in enumerate(((180, 1.3, 30), (380, 1.0, 45), (90, .8, 60))):
            cx = 380 + ((t * sp + i * 400) % 1300); col(c, "#ffffff", .95)
            for dx, dy, r in ((0, 0, 60), (60, 10, 50), (-60, 12, 46), (30, -30, 48), (-25, -28, 42)): c.arc(cx + dx * s, cy + dy * s, r * s, 0, TAU); c.fill()
        ground(c, 880)
        mx, my = kid(c, 720, 1010, .95, t, mood="happy", face=1); breath(c, mx, my, t)
        gubbu(c, 1300, 560, 110, t, talk=g, mood="happy", look=-1); confetti(c, t, starts[k] + .5, 960, 500, seed=k); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        gubbu(c, 960, 330, 130, t, mood="happy", hat=True)
        for j, (cc, x) in enumerate((("#3da5ff", 620), ("#ffc23d", 1300))): balloon(c, x, 360 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 620, 96, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
