# Knowledge Balloons "colourful storybook" drawing kit.
# Shared helpers, effects, characters and backgrounds used by every story and Short.
# Scenes for a particular story live in stories/<name>.py and do `from kbstyle import *`.
import cairocffi as cairo, math, random, io
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 30
FONT = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"   # set by render.py from the story json
TAU = 2 * math.pi

# ---------------- helpers ----------------
def hx(h, a=None):
    h = h.lstrip("#"); v = (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255)
    return v if a is None else v + (a,)

def col(c, h, a=1.0): c.set_source_rgba(*hx(h), a)

def shade(h, f):  # f<1 darker, f>1 lighter
    r, g, b = hx(h)
    if f < 1: return (r * f, g * f, b * f)
    return tuple(x + (1 - x) * (f - 1) for x in (r, g, b))

def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); c.close_path()

def ell(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, TAU); c.restore()

def vgrad(c, y0, y1, stops):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for p, h in stops: g.add_color_stop_rgb(p, *hx(h))
    return g

def glow(c, x, y, r, rgbh, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *hx(rgbh), a); g.add_color_stop_rgba(1, *hx(rgbh), 0)
    c.set_source(g); c.arc(x, y, r, 0, TAU); c.fill()

def fill_outline(c, fillsrc, line=(0.18, 0.08, 0.1), lw=4):
    c.set_source(fillsrc) if isinstance(fillsrc, cairo.Pattern) else c.set_source_rgb(*fillsrc)
    c.fill_preserve(); c.set_source_rgba(*line, 0.85); c.set_line_width(lw); c.stroke()

def star4(c, x, y, r, a=1.0, rgbh="#fff6c2"):
    glow(c, x, y, r * 2.2, rgbh, 0.35 * a)
    c.set_source_rgba(*hx(rgbh), a); c.move_to(x, y - r)
    for k in range(4):
        ang = -math.pi / 2 + k * math.pi / 2
        c.curve_to(x + math.cos(ang) * r * .15, y + math.sin(ang) * r * .15, x + math.cos(ang + math.pi / 2) * r * .15, y + math.sin(ang + math.pi / 2) * r * .15,
                   x + math.cos(ang + math.pi / 2) * r, y + math.sin(ang + math.pi / 2) * r)
    c.fill()

def sparkles(c, x, y, t, n=10, spread=160, seed=1, pal=("#fff6c2", "#ffd1f0", "#c2f0ff")):
    rnd = random.Random(seed)
    for i in range(n):
        ph = rnd.uniform(0, TAU); sp = rnd.uniform(1.5, 3.5)
        a = 0.5 + 0.5 * math.sin(t * sp + ph)
        star4(c, x + rnd.uniform(-spread, spread), y + rnd.uniform(-spread * .6, spread * .6) - (t * 20 + ph * 30) % 60, rnd.uniform(10, 26) * (0.6 + 0.4 * a), a, pal[i % len(pal)])

def motes(c, t, n=40, seed=3, rgbh="#fff2b0", area=(0, 0, W, H), up=18):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = area
    for i in range(n):
        bx, by = rnd.uniform(x0, x1), rnd.uniform(y0, y1); ph = rnd.uniform(0, TAU); r = rnd.uniform(2, 6)
        x = bx + 30 * math.sin(t * 0.5 + ph); y = y0 + (by - y0 - t * up * (0.5 + r / 6)) % (y1 - y0)
        a = 0.35 + 0.35 * math.sin(t * 2 + ph)
        glow(c, x, y, r * 4, rgbh, a * 0.5); c.set_source_rgba(*hx(rgbh), a + .2); c.arc(x, y, r * .6, 0, TAU); c.fill()

def light_shafts(c, t, x0s, top=0, bottom=H, width=160, slant=260, rgbh="#fff1c4", a=0.10):
    for i, x in enumerate(x0s):
        aa = a * (0.75 + 0.25 * math.sin(t * 0.8 + i))
        g = cairo.LinearGradient(0, top, 0, bottom); g.add_color_stop_rgba(0, *hx(rgbh), aa); g.add_color_stop_rgba(1, *hx(rgbh), 0)
        c.set_source(g); c.move_to(x, top); c.line_to(x + width, top); c.line_to(x + width + slant, bottom); c.line_to(x + slant - width * .3, bottom); c.close_path(); c.fill()

_cache = {}
def textimg(s, size, rgbf, maxw, outline=(40, 12, 60)):
    key = (s, size, rgbf, maxw)
    if key in _cache: return _cache[key]
    f = ImageFont.truetype(FONT, size, layout_engine=ImageFont.Layout.RAQM)
    words, rows, cur = s.split(), [], ""
    for w_ in words:
        t2 = (cur + " " + w_).strip()
        if f.getlength(t2) > maxw and cur: rows.append(cur); cur = w_
        else: cur = t2
    rows.append(cur)
    lh = int(size * 1.5); im = Image.new("RGBA", (W, lh * len(rows) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, r in enumerate(rows):
        d.text(((W - f.getlength(r)) / 2, 10 + i * lh), r, font=f, fill=tuple(int(x * 255) for x in rgbf), stroke_width=max(4, size // 8), stroke_fill=outline)
    b = io.BytesIO(); im.save(b, "PNG"); b.seek(0)
    s2 = (cairo.ImageSurface.create_from_png(b), im.size[1]); _cache[key] = s2; return s2

def text(c, s, y, size, rgbf=(1, 1, 1), maxw=W - 300):
    im, h = textimg(s, size, rgbf, maxw); c.set_source_surface(im, 0, y); c.paint()

# ---------------- static background layers (drawn once, cached) ----------------
_bg = {}
def cached(name, fn):
    if name not in _bg:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); fn(cairo.Context(s)); _bg[name] = s
    return _bg[name]

def court_static(c):
    c.set_source(vgrad(c, 0, 780, [(0, "#5b1a5e"), (0.5, "#8e2350"), (1, "#c2414b")])); c.paint()
    # windows with bright sky behind arches
    for i in range(5):
        x = 110 + i * 420
        c.move_to(x, 760); c.line_to(x, 330); c.arc(x + 140, 330, 140, math.pi, 0); c.line_to(x + 280, 760); c.close_path()
        c.set_source(vgrad(c, 190, 760, [(0, "#7fd3ff"), (0.6, "#ffe3a3"), (1, "#ffb36b")])); c.fill()
        # far garden in window
        for k in range(4):
            col(c, ["#3fae6a", "#5cc77f", "#2f9a5c", "#69d18a"][k]); c.arc(x + 40 + k * 70, 690, 70, 0, TAU); c.fill()
        col(c, "#ffffff", .7); c.arc(x + 200, 330, 26, 0, TAU); c.fill()
        # gold frame
        c.move_to(x, 760); c.line_to(x, 330); c.arc(x + 140, 330, 140, math.pi, 0); c.line_to(x + 280, 760)
        c.set_source(vgrad(c, 190, 760, [(0, "#fff0a0"), (0.5, "#f2b632"), (1, "#b87412")])); c.set_line_width(22); c.stroke()
        col(c, "#fff8d0", .8); c.set_line_width(4); c.move_to(x - 8, 760); c.line_to(x - 8, 330); c.arc(x + 140, 330, 148, math.pi, -math.pi / 2); c.stroke()
    # pillars
    for i in range(6):
        x = 60 + i * 420 - 40
        g = cairo.LinearGradient(x, 0, x + 70, 0); g.add_color_stop_rgb(0, *hx("#e8c2a8")); g.add_color_stop_rgb(.35, *hx("#fff4ea")); g.add_color_stop_rgb(1, *hx("#b98f7a"))
        c.set_source(g); c.rectangle(x, 150, 70, 620); c.fill()
        col(c, "#f2b632"); c.rectangle(x - 12, 140, 94, 26); c.fill(); c.rectangle(x - 12, 750, 94, 26); c.fill()
    # top garland
    col(c, "#f2b632"); c.rectangle(0, 0, W, 48); c.fill()
    for i in range(0, W, 60):
        col(c, ["#ff5d8f", "#ffb627", "#ff7b2e"][(i // 60) % 3]); c.arc(i + 30, 64, 14, 0, TAU); c.fill()
    col(c, "#ffe082"); c.set_line_width(3)
    for i in range(0, W, 60): c.move_to(i, 48); c.curve_to(i + 15, 90, i + 45, 90, i + 60, 48); c.stroke()
    # floor + carpet in perspective
    c.set_source(vgrad(c, 760, H, [(0, "#e0a35a"), (1, "#a8642c")])); c.rectangle(0, 760, W, H - 760); c.fill()
    c.move_to(700, 760); c.line_to(1220, 760); c.line_to(1700, H); c.line_to(220, H); c.close_path()
    c.set_source(vgrad(c, 760, H, [(0, "#c0213b"), (1, "#8a0f2a")])); c.fill()
    col(c, "#ffcc3d"); c.set_line_width(10)
    c.move_to(730, 770); c.line_to(1190, 770); c.line_to(1640, H); c.move_to(730, 770); c.line_to(280, H); c.stroke()
    col(c, "#ffcc3d", .6)
    for k in range(5):
        y = 800 + k * 55; sx = 960 + (y - 760) * 0.0
        c.save(); c.translate(960, y); c.scale(1 + k * 0.25, 0.35 + k * 0.03); c.arc(0, 0, 22, 0, TAU); c.restore(); c.fill()

def throne(c, x, y, t):
    glow(c, x, y - 200, 330, "#ffd76a", 0.35)
    g = cairo.LinearGradient(x - 140, 0, x + 140, 0); g.add_color_stop_rgb(0, *hx("#c98a12")); g.add_color_stop_rgb(.4, *hx("#ffe58a")); g.add_color_stop_rgb(1, *hx("#a86c0c"))
    rrect(c, x - 140, y - 350, 280, 350, 50); fill_outline(c, g, lw=5)
    rrect(c, x - 105, y - 305, 210, 270, 36); fill_outline(c, vgrad(c, y - 305, y, [(0, "#b02a7a"), (1, "#6a1050")]), lw=3)
    for k, cx in enumerate((x - 110, x, x + 110)):
        col(c, ["#3dd6ff", "#ff3d6e", "#3dd6ff"][k]); c.arc(cx, y - 360 + (20 if k != 1 else 0), 18 if k != 1 else 26, 0, TAU); c.fill()
        col(c, "#ffffff", .8); c.arc(cx - 6, y - 366 + (20 if k != 1 else 0), 6, 0, TAU); c.fill()

def lantern(c, x, y, t, k=0):
    sw = math.sin(t * 1.2 + k) * 0.05
    c.save(); c.translate(x, y); c.rotate(sw)
    col(c, "#5a3a1a"); c.set_line_width(3); c.move_to(0, -120); c.line_to(0, 0); c.stroke()
    glow(c, 0, 40, 120, "#ffcf5a", 0.45 + 0.08 * math.sin(t * 6 + k))
    rrect(c, -26, 0, 52, 78, 14); fill_outline(c, vgrad(c, 0, 78, [(0, "#ffe9a0"), (1, "#ff9e2c")]), lw=3)
    col(c, "#c9452b"); c.rectangle(-32, -6, 64, 12); c.fill(); c.rectangle(-32, 74, 64, 12); c.fill()
    c.restore()

def bg_court(c, t):
    c.set_source_surface(cached("court", court_static)); c.paint()
    light_shafts(c, t, (200, 620, 1040, 1460), top=200, bottom=H, width=140, slant=320, a=0.11)
    for k, x in enumerate((330, 1590)): lantern(c, x, 170, t, k)
    motes(c, t, 35, seed=11, area=(0, 150, W, 900))

def river_static(dawn):
    def f(c):
        if dawn < 0.5:
            c.set_source(vgrad(c, 0, 640, [(0, "#0b0f3a"), (0.55, "#2a1f6e"), (1, "#7a3f9e")])); c.paint()
        else:
            c.set_source(vgrad(c, 0, 640, [(0, "#5fa8ff"), (0.5, "#ffb3c8"), (1, "#ffd27a")])); c.paint()
        # hills, three layers
        layers = [("#3b2f86", "#ff9bb5"), ("#2a2268", "#d98aa0"), ("#1b1748", "#a8708a")]
        for li, (cn, cd) in enumerate(layers):
            hc = cd if dawn >= 0.5 else cn
            col(c, hc); c.move_to(0, 640)
            for x in range(0, W + 40, 40): c.line_to(x, 520 + li * 35 - 60 * math.sin(x / (260 - li * 50) + li * 2) - 30 * math.sin(x / 90 + li))
            c.line_to(W, 640); c.close_path(); c.fill()
        # palace silhouette
        pc = "#3a2a5a" if dawn < 0.5 else "#a0607a"
        col(c, pc); c.rectangle(1350, 430, 420, 170); c.fill(); c.arc(1560, 430, 92, math.pi, 0); c.fill()
        for x in (1380, 1740): c.rectangle(x - 22, 330, 44, 270); c.fill(); c.arc(x, 330, 32, math.pi, 0); c.fill()
        col(c, "#ffd76a", .9 if dawn < .5 else .4)
        for wx in (1420, 1480, 1640, 1700): rrect(c, wx, 480, 26, 40, 12); c.fill()
        # water
        c.set_source(vgrad(c, 600, H, [(0, "#3b4fb0" if dawn < .5 else "#ff9fb8"), (0.4, "#1d3a8a" if dawn < .5 else "#7fb6ff"), (1, "#0a1a4a" if dawn < .5 else "#3a6ac8")]))
        c.rectangle(0, 600, W, H - 600); c.fill()
        # reeds and riverbank flowers
        for i in range(26):
            rnd = random.Random(i); x = rnd.uniform(0, 500) if i % 2 else rnd.uniform(1450, W)
            col(c, "#1f6b4a" if dawn < .5 else "#3aa66a"); c.set_line_width(7); c.move_to(x, H); c.curve_to(x + 10, H - 120, x - 20, H - 200, x + rnd.uniform(-30, 30), H - rnd.uniform(180, 300)); c.stroke()
        for i in range(10):
            rnd = random.Random(100 + i); x = rnd.uniform(0, 480) if i % 2 else rnd.uniform(1480, W); y = H - rnd.uniform(20, 120)
            for k in range(5):
                a = k * TAU / 5; col(c, ["#ff6fa8", "#ffd84a", "#7fd0ff"][i % 3]); c.arc(x + 14 * math.cos(a), y + 14 * math.sin(a), 11, 0, TAU); c.fill()
            col(c, "#fff3a0"); c.arc(x, y, 8, 0, TAU); c.fill()
    return f

def bg_river(c, t, dawn=0.0):
    base = cached("river_n", river_static(0)); day = cached("river_d", river_static(1))
    c.set_source_surface(base); c.paint()
    if dawn > 0: c.set_source_surface(day); c.paint_with_alpha(min(dawn, 1))
    if dawn < 0.6:
        a = 1 - dawn / 0.6
        rnd = random.Random(5)
        for _ in range(90):
            x, y, ph = rnd.uniform(0, W), rnd.uniform(0, 470), rnd.uniform(0, TAU); tw = 0.5 + 0.5 * math.sin(t * 2.5 + ph)
            if rnd.random() < 0.12: star4(c, x, y, 9 + 6 * tw, a * tw)
            else: c.set_source_rgba(1, 1, .9, a * (0.3 + 0.7 * tw)); c.arc(x, y, 2.4, 0, TAU); c.fill()
        # moon with halo
        glow(c, 360, 200, 260, "#cfe0ff", 0.45 * a); col(c, "#fff8de", a); c.arc(360, 200, 80, 0, TAU); c.fill()
        col(c, "#e8dcb8", .6 * a)
        for mx, my, mr in ((335, 180, 16), (390, 225, 11), (380, 170, 8)): c.arc(mx, my, mr, 0, TAU); c.fill()
        # moon reflection
        for k in range(9):
            w_ = 90 - k * 8 + 10 * math.sin(t * 3 + k); c.set_source_rgba(1, .97, .85, 0.5 * a * (1 - k / 10))
            rrect(c, 360 - w_ / 2 + 8 * math.sin(t * 2 + k), 640 + k * 34, w_, 8, 4); c.fill()
        motes(c, t, 28, seed=21, rgbh="#c8ff7a", area=(0, 520, W, H), up=10)   # fireflies
    else:
        sun = (dawn - 0.6) / 0.4
        glow(c, 1560, 600 - 140 * sun, 420, "#ffd27a", 0.6); col(c, "#fff1b8"); c.arc(1560, 600 - 140 * sun, 85, 0, TAU); c.fill()
        light_shafts(c, t, (-200, 300, 800), top=0, bottom=H, width=220, slant=500, rgbh="#ffe8b0", a=0.12)
    # water shimmer lines
    c.set_line_width(4)
    for r in range(7):
        y = 650 + r * 62; c.set_source_rgba(1, 1, 1, 0.18 + 0.05 * r % 2)
        for x in range(-100, W, 260):
            xx = x + (t * 30 * (1 + r * .2)) % 260; c.move_to(xx, y + 6 * math.sin(xx / 70 + t * 2)); c.line_to(xx + 90, y + 6 * math.sin((xx + 90) / 70 + t * 2)); c.stroke()

def yard_static(c):
    c.set_source(vgrad(c, 0, 520, [(0, "#4fb6ff"), (0.7, "#a8e3ff"), (1, "#fff1c9")])); c.paint()
    for cx, cy, s in ((300, 140, 1.0), (980, 90, 1.3), (1650, 170, 0.9)):
        col(c, "#ffffff", .95)
        for dx, dy, r in ((0, 0, 60), (60, 10, 50), (-60, 12, 46), (30, -30, 48), (-25, -28, 42)): c.arc(cx + dx * s, cy + dy * s, r * s, 0, TAU); c.fill()
    # back trees
    for i in range(9):
        x = i * 240 + 40; col(c, "#6b4a2b"); c.rectangle(x - 14, 300, 28, 160); c.fill()
        for k, (dx, dy, r, cc) in enumerate(((0, 260, 110, "#2f9a5c"), (-70, 300, 80, "#3fb56c"), (70, 300, 80, "#3fb56c"), (-25, 230, 70, "#6fd88f"))):
            col(c, cc); c.arc(x + dx, dy, r, 0, TAU); c.fill()
    # courtyard wall
    c.set_source(vgrad(c, 380, 820, [(0, "#ffd9a8"), (1, "#f0b47a")])); c.rectangle(0, 400, W, 420); c.fill()
    col(c, "#e09b5e", .7); c.set_line_width(3)
    for j in range(400, 820, 60):
        for i in range(0, W, 120): c.rectangle(i + (j // 60 % 2) * 60, j, 120, 60); c.stroke()
    col(c, "#c2412b"); c.rectangle(0, 385, W, 22); c.fill()
    # ground
    c.set_source(vgrad(c, 820, H, [(0, "#7fd16a"), (1, "#3f9a45")])); c.rectangle(0, 820, W, H - 820); c.fill()
    for i in range(40):
        rnd = random.Random(i); x, y = rnd.uniform(0, W), rnd.uniform(860, H - 20)
        for k in range(5):
            a = k * TAU / 5; col(c, ["#ff5d8f", "#ffd23f", "#ffffff", "#b07bff"][i % 4]); c.arc(x + 9 * math.cos(a), y + 9 * math.sin(a), 7, 0, TAU); c.fill()
        col(c, "#ffb627"); c.arc(x, y, 5, 0, TAU); c.fill()

def butterfly(c, x, y, t, cc):
    f = abs(math.sin(t * 12)); c.save(); c.translate(x, y)
    for sg in (-1, 1):
        col(c, cc); ell(c, sg * 14 * (0.3 + .7 * f), -6, 14 * (0.3 + .7 * f), 12); c.fill()
        col(c, cc, .8); ell(c, sg * 10 * (0.3 + .7 * f), 8, 9 * (0.3 + .7 * f), 8); c.fill()
    col(c, "#3a2a1a"); ell(c, 0, 0, 3, 12); c.fill(); c.restore()

def bg_yard(c, t):
    c.set_source_surface(cached("yard", yard_static)); c.paint()
    light_shafts(c, t, (100, 700, 1300), top=0, bottom=900, width=200, slant=300, rgbh="#fff6c8", a=0.13)
    for k, cc in enumerate(("#ff6fa8", "#ffd23f", "#7fd0ff")):
        butterfly(c, 300 + k * 600 + 120 * math.sin(t * .6 + k), 620 + 60 * math.sin(t * 1.1 + k * 2), t + k, cc)
    motes(c, t, 25, seed=31, area=(0, 100, W, 820))

def fire(c, x, y, s, t):
    glow(c, x, y - 60 * s, 260 * s, "#ff8a2a", 0.55 + 0.1 * math.sin(t * 9))
    col(c, "#7a4a22")
    for a in (-0.4, 0.4): c.save(); c.translate(x, y); c.rotate(a); rrect(c, -75 * s, -10 * s, 150 * s, 20 * s, 8 * s); c.fill(); c.restore()
    for k, (cc, sc) in enumerate((("#ff3d1a", 1.0), ("#ff8a1a", 0.75), ("#ffd23f", 0.5), ("#fff6c2", 0.25))):
        f = sc * s * (1 + 0.14 * math.sin(t * 11 + k * 1.7)); sway = 8 * s * math.sin(t * 7 + k)
        col(c, cc); c.move_to(x - 48 * f, y); c.curve_to(x - 55 * f, y - 60 * f, x - 12 * f + sway, y - 80 * f, x + sway * 1.5, y - 140 * f)
        c.curve_to(x + 12 * f + sway, y - 80 * f, x + 55 * f, y - 60 * f, x + 48 * f, y); c.close_path(); c.fill()
    rnd = random.Random(7)
    for i in range(10):  # embers
        ph = rnd.uniform(0, 1); p = (t * 0.6 + ph) % 1
        c.set_source_rgba(1, .7 + .3 * rnd.random(), .2, 1 - p); c.arc(x + rnd.uniform(-60, 60) * s + 20 * math.sin(t * 3 + i), y - 60 * s - p * 300 * s, 4 * s, 0, TAU); c.fill()

def pot(c, x, y, s, t):
    c.set_source_rgb(.45, .32, .2); c.set_line_width(5)
    for dx in (-70, 0, 70): c.move_to(x + dx * s * 0.8, y - 40 * s); c.line_to(x, 0); c.stroke()
    g = cairo.RadialGradient(x - 30 * s, y - 30 * s, 10 * s, x, y, 95 * s); g.add_color_stop_rgb(0, *hx("#d78a4a")); g.add_color_stop_rgb(1, *hx("#7a3d1a"))
    c.save(); c.translate(x, y); c.scale(1, 0.85); c.arc(0, 0, 80 * s, 0, TAU); c.restore(); fill_outline(c, g, lw=4)
    col(c, "#5a2a10"); ell(c, x, y - 55 * s, 75 * s, 19 * s); c.fill()
    col(c, "#fff0b0"); ell(c, x, y - 55 * s, 60 * s, 13 * s); c.fill()
    col(c, "#ffffff", .5); ell(c, x - 38 * s, y - 20 * s, 12 * s, 24 * s); c.fill()

# ---------------- characters ----------------
SKIN = "#f2b48a"
ROBES = {"akbar": "#d6224a", "birbal": "#1fa35c", "beggar": "#b08158"}
def eye(c, ex, ey, s, look, blink, iris="#5a3418"):
    if blink:
        c.set_source_rgb(.2, .1, .1); c.set_line_width(4 * s); c.arc(ex, ey - 4 * s, 14 * s, 0.3, math.pi - 0.3); c.stroke(); return
    col(c, "#ffffff"); ell(c, ex, ey, 18 * s, 23 * s); c.fill_preserve(); c.set_source_rgba(.2, .1, .1, .9); c.set_line_width(2.5 * s); c.stroke()
    ix = ex + look * 4 * s
    g = cairo.RadialGradient(ix, ey + 4 * s, 1, ix, ey, 13 * s); g.add_color_stop_rgb(0, *shade(iris, 1.6)); g.add_color_stop_rgb(1, *hx(iris))
    c.set_source(g); ell(c, ix, ey + 2 * s, 13 * s, 17 * s); c.fill()
    col(c, "#1a0d08"); ell(c, ix, ey + 3 * s, 7 * s, 9 * s); c.fill()
    col(c, "#ffffff"); c.arc(ix - 5 * s, ey - 6 * s, 5.5 * s, 0, TAU); c.fill(); c.arc(ix + 4 * s, ey + 7 * s, 2 * s, 0, TAU); c.fill()
    c.set_source_rgb(.2, .1, .1); c.set_line_width(5 * s); c.arc(ex, ey + 3 * s, 22 * s, math.pi * 1.15, math.pi * 1.85); c.stroke()

def person(c, x, y, s, kind, t, talk=0.0, mood="smile", bob=True, face=1, wave_arm=False, lift=True, arms=True):
    if lift: y -= 75
    yb = y + (math.sin(t * 2.2 + x) * 5 if bob else 0)
    robe = ROBES[kind]
    # ground shadow
    g = cairo.RadialGradient(x, y + 5, 0, x, y + 5, 120 * s); g.add_color_stop_rgba(0, 0, 0, 0, .35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.save(); c.translate(x, y + 5); c.scale(1, .22); c.translate(-x, -(y + 5)); c.set_source(g); c.arc(x, y + 5, 120 * s, 0, TAU); c.fill(); c.restore()
    # body with side shading
    c.move_to(x - 98 * s, yb); c.curve_to(x - 88 * s, yb - 170 * s, x - 62 * s, yb - 232 * s, x, yb - 236 * s)
    c.curve_to(x + 62 * s, yb - 232 * s, x + 88 * s, yb - 170 * s, x + 98 * s, yb); c.close_path()
    gb = cairo.LinearGradient(x - 100 * s, 0, x + 100 * s, 0); gb.add_color_stop_rgb(0, *shade(robe, 1.25)); gb.add_color_stop_rgb(.55, *hx(robe)); gb.add_color_stop_rgb(1, *shade(robe, .7))
    fill_outline(c, gb, lw=4 * s)
    if kind == "akbar":
        col(c, "#ffd23f"); c.rectangle(x - 92 * s, yb - 112 * s, 184 * s, 18 * s); c.fill(); c.rectangle(x - 9 * s, yb - 232 * s, 18 * s, 120 * s); c.fill()
        for k in range(4): col(c, "#3dd6ff"); c.arc(x, yb - 210 * s + k * 28 * s, 6 * s, 0, TAU); c.fill()
        col(c, "#fff6c2", .8); c.set_line_width(4 * s); c.move_to(x - 70 * s, yb - 180 * s); c.curve_to(x - 40 * s, yb - 150 * s, x + 40 * s, yb - 150 * s, x + 70 * s, yb - 180 * s); c.stroke()
    if kind == "birbal":
        col(c, "#ffd23f"); c.rectangle(x - 92 * s, yb - 108 * s, 184 * s, 14 * s); c.fill()
        col(c, "#ffffff", .9)
        for k in range(3): c.arc(x + (k - 1) * 30 * s, yb - 200 * s + abs(k - 1) * 10 * s, 6 * s, 0, TAU); c.fill()
    if kind == "beggar":
        for px, py, cc in ((-40, -80, "#8a5a8a"), (35, -150, "#5a8aa8"), (-10, -40, "#a8865a")):
            col(c, cc); c.save(); c.translate(x + px * s, yb + py * s); c.rotate(0.2); c.rectangle(0, 0, 28 * s, 24 * s); c.restore(); c.fill()
    # arms (arms=False leaves them out, so a scene can draw its own)
    for sg in ((-1, 1) if arms else ()):
        raised = wave_arm and sg == face or (talk > 0.05 and sg == face)
        ang = (-1.1 - 0.25 * math.sin(t * 6)) if raised else 0.25
        c.save(); c.translate(x + sg * 70 * s, yb - 190 * s); c.rotate(sg * ang if sg > 0 else -ang)
        c.scale(sg, 1)
        rrect(c, -18 * s, 0, 36 * s, 110 * s, 18 * s); fill_outline(c, shade(robe, .9), lw=3 * s)
        col(c, SKIN); c.arc(0, 118 * s, 19 * s, 0, TAU); c.fill_preserve(); c.set_source_rgba(.4, .2, .15, .7); c.set_line_width(2.5 * s); c.stroke()
        c.restore()
    # head with shading
    hy = yb - 305 * s
    for sg in (-1, 1):
        col(c, SKIN); c.arc(x + sg * 72 * s, hy, 16 * s, 0, TAU); c.fill()
    gh = cairo.RadialGradient(x - 25 * s, hy - 30 * s, 10 * s, x, hy, 80 * s); gh.add_color_stop_rgb(0, *shade(SKIN, 1.15)); gh.add_color_stop_rgb(1, *shade(SKIN, .85))
    c.arc(x, hy, 74 * s, 0, TAU); fill_outline(c, gh, line=(.45, .22, .15), lw=3.5 * s)
    # cheeks
    for sg in (-1, 1):
        g = cairo.RadialGradient(x + sg * 42 * s, hy + 22 * s, 0, x + sg * 42 * s, hy + 22 * s, 20 * s); g.add_color_stop_rgba(0, 1, .4, .45, .55); g.add_color_stop_rgba(1, 1, .4, .45, 0)
        c.set_source(g); c.arc(x + sg * 42 * s, hy + 22 * s, 20 * s, 0, TAU); c.fill()
    # beards / moustaches
    if kind == "akbar":
        col(c, "#3b2416"); c.move_to(x - 62 * s, hy + 12 * s); c.curve_to(x - 52 * s, hy + 96 * s, x + 52 * s, hy + 96 * s, x + 62 * s, hy + 12 * s)
        c.curve_to(x + 30 * s, hy + 50 * s, x - 30 * s, hy + 50 * s, x - 62 * s, hy + 12 * s); c.fill()
    if kind in ("birbal", "akbar"):
        col(c, "#2a1a10"); c.move_to(x, hy + 24 * s)
        for sg in (-1, 1): c.move_to(x, hy + 22 * s); c.curve_to(x + sg * 20 * s, hy + 12 * s, x + sg * 38 * s, hy + 18 * s, x + sg * 44 * s, hy + 30 * s); c.curve_to(x + sg * 30 * s, hy + 26 * s, x + sg * 14 * s, hy + 30 * s, x, hy + 28 * s)
        c.fill()
    if kind == "beggar":
        col(c, "#8a8a8a"); ell(c, x, hy + 44 * s, 46 * s, 28 * s); c.fill()
    # eyes and brows
    blink = (int(t * 10 + x) % 41) in (0, 1)
    for dx in (-28, 28): eye(c, x + (dx + 5 * face) * s, hy - 8 * s, s, face, blink)
    c.set_source_rgb(.22, .12, .08); c.set_line_width(6 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx, sg in ((-26, 1), (26, -1)):
        bx = x + (dx + 5 * face) * s
        if mood == "angry": c.move_to(bx - 14 * sg * s, hy - 42 * s); c.line_to(bx + 12 * sg * s, hy - 30 * s)
        elif mood == "sad": c.move_to(bx - 14 * sg * s, hy - 32 * s); c.line_to(bx + 12 * sg * s, hy - 42 * s)
        else: c.arc(bx, hy - 26 * s, 16 * s, math.pi * 1.25, math.pi * 1.75)
        c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    # mouth
    my = hy + 40 * s
    if talk > 0.05:
        c.save(); c.translate(x, my); c.scale(1, 0.35 + 0.85 * talk); c.arc(0, 0, 17 * s, 0, TAU); c.restore()
        col(c, "#7a1630"); c.fill_preserve(); c.save(); c.clip(); col(c, "#ff7a8a"); c.arc(x, my + 14 * s, 12 * s, 0, TAU); c.fill(); c.restore()
    else:
        c.set_line_width(5 * s); col(c, "#7a1630"); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if mood == "happy":
            c.arc(x, my - 10 * s, 20 * s, 0.2, math.pi - 0.2); c.close_path(); col(c, "#7a1630"); c.fill()
        elif mood == "smile": c.arc(x, my - 14 * s, 20 * s, 0.45, math.pi - 0.45); c.stroke()
        elif mood == "sad": c.arc_negative(x, my + 18 * s, 18 * s, -0.5, -math.pi + 0.5); c.stroke()
        else: c.move_to(x - 13 * s, my); c.line_to(x + 13 * s, my); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
    if mood == "sad" and kind == "beggar":
        col(c, "#7fd0ff", .9); ell(c, x + 34 * s, hy + 18 * s + (t * 40 % 30) * s, 5 * s, 8 * s); c.fill()
    # headwear
    if kind == "akbar":
        c.save(); c.translate(x, hy - 58 * s); c.scale(1.18, 0.72); c.arc(0, 0, 72 * s, math.pi, TAU); c.restore()
        fill_outline(c, vgrad(c, hy - 120 * s, hy - 58 * s, [(0, "#ffffff"), (1, "#e6dcc4")]), lw=3 * s)
        col(c, "#ffd23f"); c.rectangle(x - 84 * s, hy - 66 * s, 168 * s, 18 * s); c.fill()
        glow(c, x, hy - 82 * s, 30 * s, "#ff3d6e", .6); col(c, "#ff2d5e"); c.arc(x, hy - 82 * s, 13 * s, 0, TAU); c.fill()
        col(c, "#ffffff"); c.arc(x - 4 * s, hy - 86 * s, 4 * s, 0, TAU); c.fill()
        col(c, "#ffffff"); c.move_to(x, hy - 92 * s); c.curve_to(x + 30 * s, hy - 155 * s, x + 55 * s, hy - 150 * s, x + 22 * s, hy - 92 * s); c.fill()
    if kind == "birbal":
        c.save(); c.translate(x, hy - 54 * s); c.scale(1.12, 0.62); c.arc(0, 0, 74 * s, math.pi, TAU); c.restore()
        fill_outline(c, vgrad(c, hy - 110 * s, hy - 54 * s, [(0, "#ffc23d"), (1, "#ff7a1a")]), lw=3 * s)
        col(c, "#e64a19"); c.rectangle(x - 80 * s, hy - 62 * s, 160 * s, 13 * s); c.fill()
        col(c, "#3dd6ff"); c.arc(x, hy - 70 * s, 9 * s, 0, TAU); c.fill()
    if kind == "beggar":
        col(c, "#6a6a6a"); c.arc(x, hy - 36 * s, 64 * s, math.pi * 1.1, math.pi * 1.9); c.set_line_width(16 * s); c.stroke()


def beggar_in_water(c, x, y, s, t, shiver=True):
    dx = math.sin(t * 40) * 4 if shiver else 0
    c.save(); c.rectangle(0, 0, W, y); c.clip()
    person(c, x + dx, y + 120 * s, s, "beggar", t, mood="sad" if shiver else "happy", bob=False, face=1, lift=False)
    c.restore()
    for k in range(3):
        p = (t * 0.5 + k / 3) % 1; c.set_source_rgba(1, 1, 1, 0.6 * (1 - p)); c.set_line_width(4)
        ell(c, x, y, (100 + 120 * p) * s, (25 + 30 * p) * s); c.stroke()
    if shiver:
        for k in range(3):  # cold puffs
            p = (t * .7 + k / 3) % 1; c.set_source_rgba(1, 1, 1, .5 * (1 - p)); c.arc(x + 70 * s + p * 60, y - 290 * s - p * 60, (10 + p * 25), 0, TAU); c.fill()

def think_bubble(c, x, y, t):
    for i, r in enumerate((10, 16, 24)): col(c, "#ffffff", .95); c.arc(x - 60 + i * 30, y + 120 - i * 40, r, 0, TAU); c.fill()
    glow(c, x + 40, y - 10, 200, "#fff6c2", .4)
    c.new_path()
    for dx, dy, r in ((0, 0, 72), (62, 10, 56), (-62, 10, 56), (32, -42, 52), (-32, -42, 52)): c.new_sub_path(); c.arc(x + 40 + dx, y - 20 + dy, r, 0, TAU)
    col(c, "#ffffff"); c.fill()
    lamp(c, x + 40, y, 1.0, t); sparkles(c, x + 40, y - 30, t, n=5, spread=90, seed=4)

def lamp(c, x, y, s, t, glow_on=True):
    if glow_on:
        glow(c, x, y - 20 * s, 160 * s, "#ffcf5a", .45 + .08 * math.sin(t * 7)); glow(c, x, y - 20 * s, 60 * s, "#fff1b0", .6)
    fl = 1 + 0.15 * math.sin(t * 13) + 0.1 * math.sin(t * 7.3)
    col(c, "#ffb21a"); c.move_to(x, y - 40 * s * fl); c.curve_to(x + 13 * s, y - 15 * s, x + 9 * s, y - 5 * s, x, y - 4 * s); c.curve_to(x - 9 * s, y - 5 * s, x - 13 * s, y - 15 * s, x, y - 40 * s * fl); c.fill()
    col(c, "#fff6c2"); c.move_to(x, y - 26 * s * fl); c.curve_to(x + 6 * s, y - 12 * s, x + 4 * s, y - 6 * s, x, y - 6 * s); c.curve_to(x - 4 * s, y - 6 * s, x - 6 * s, y - 12 * s, x, y - 26 * s * fl); c.fill()
    c.move_to(x - 30 * s, y - 4 * s); c.curve_to(x - 22 * s, y + 20 * s, x + 22 * s, y + 20 * s, x + 30 * s, y - 4 * s); c.close_path()
    fill_outline(c, vgrad(c, y - 4 * s, y + 20 * s, [(0, "#e0782a"), (1, "#9a3e12")]), lw=2 * s)

def coins(c, x, y, t):
    glow(c, x, y, 200, "#ffd23f", .5)
    rrect(c, x - 95, y + 5, 190, 55, 12); fill_outline(c, vgrad(c, y, y + 60, [(0, "#c0213b"), (1, "#7a0f22")]), lw=3)
    for i in range(7):
        cx, cy = x + (i % 4) * 42 - 63, y - (i // 4) * 22
        g = cairo.LinearGradient(cx - 26, 0, cx + 26, 0); g.add_color_stop_rgb(0, *hx("#ffe58a")); g.add_color_stop_rgb(1, *hx("#d49a12"))
        ell(c, cx, cy, 26, 11); fill_outline(c, g, line=(.55, .35, .05), lw=2)
    sparkles(c, x, y - 40, t, n=6, spread=110, seed=9)

def confetti(c, t, t0, x, y, n=60, seed=2):
    p = t - t0
    if p < 0: return
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(-math.pi, 0); v = rnd.uniform(400, 900)
        px = x + math.cos(a) * v * p; py = y + math.sin(a) * v * p + 600 * p * p
        if py > H: continue
        c.save(); c.translate(px, py); c.rotate(p * 8 + i); col(c, ["#ff5d8f", "#ffd23f", "#3dd6ff", "#7cff6b", "#b07bff"][i % 5])
        c.rectangle(-8, -4, 16, 8); c.fill(); c.restore()

def balloon(c, x, y, r, cc, t, face=True):
    c.set_source_rgba(1, 1, 1, .7); c.set_line_width(3); c.move_to(x, y + r * 1.2); c.curve_to(x + 15, y + r * 1.6, x - 15, y + r * 2.0, x, y + r * 2.6); c.stroke()
    g = cairo.RadialGradient(x - r * .35, y - r * .45, r * .1, x, y, r * 1.25); g.add_color_stop_rgb(0, *shade(cc, 1.5)); g.add_color_stop_rgb(1, *shade(cc, .75))
    glow(c, x, y, r * 1.8, cc, .35)
    c.save(); c.translate(x, y); c.scale(1, 1.15); c.arc(0, 0, r, 0, TAU); c.restore(); c.set_source(g); c.fill()
    col(c, "#ffffff", .7); ell(c, x - r * .38, y - r * .5, r * .16, r * .28); c.fill()
    if face:
        col(c, "#3a1a2a")
        for sg in (-1, 1): ell(c, x + sg * r * .28, y - r * .05, r * .08, r * .11); c.fill()
        col(c, "#ffffff")
        for sg in (-1, 1): c.arc(x + sg * r * .28 - r * .03, y - r * .1, r * .03, 0, TAU); c.fill()
        c.set_source_rgba(.23, .1, .16, 1); c.set_line_width(r * .05); c.arc(x, y + r * .12, r * .2, .5, math.pi - .5); c.stroke()

def magic_bg(c, t, top="#1b1464", bot="#7a2a9e"):
    c.set_source(vgrad(c, 0, H, [(0, top), (1, bot)])); c.paint()
    rnd = random.Random(8)
    for i in range(18):  # bokeh
        x, y, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(30, 90); ph = rnd.uniform(0, TAU)
        glow(c, x + 20 * math.sin(t * .4 + ph), y + 15 * math.cos(t * .3 + ph), r, ["#ff7ac8", "#7ad0ff", "#ffd23f"][i % 3], .25)
    motes(c, t, 40, seed=12, rgbh="#ffffff", up=25)

# ---------------- post: bloom, colour boost, vignette ----------------
_VIG = {}
def _vig(h, w):
    if (h, w) not in _VIG:
        yy, xx = np.mgrid[0:h, 0:w]
        v = (1 - 0.38 * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) ** 1.4).clip(0.55, 1)
        _VIG[(h, w)] = (v * 256).astype(np.uint16)[..., None]
    return _VIG[(h, w)]

def post_any(rgb):
    """Bloom on bright areas, colour boost and soft vignette. rgb: HxWx3 uint8."""
    h, w = rgb.shape[:2]
    im = Image.fromarray(rgb)
    small = im.resize((w // 4, h // 4), Image.BILINEAR)
    a = np.asarray(small).astype(np.int16); bright = np.clip((a - 185) * 2, 0, 255).astype(np.uint8)
    bl = Image.fromarray(bright).filter(ImageFilter.GaussianBlur(10)).resize((w, h), Image.BILINEAR)
    out = np.asarray(im).astype(np.uint16) + (np.asarray(bl).astype(np.uint16) * 4 // 10)
    grey = out.sum(axis=2, keepdims=True) // 3
    out = np.clip(grey.astype(np.int32) + (out.astype(np.int32) - grey) * 5 // 4, 0, 255).astype(np.uint16)
    out = (out * _vig(h, w)) >> 8
    return np.clip(out, 0, 255).astype(np.uint8)

post = post_any

def caption(c, s):
    rrect(c, 140, 902, W - 280, 160, 40)
    g = vgrad(c, 902, 1062, [(0, "#5a1f8a"), (1, "#2a0f5a")]); c.set_source(g); c.save(); c.clip(); c.paint_with_alpha(.78); c.restore()
    rrect(c, 140, 902, W - 280, 160, 40); c.set_source_rgba(*hx("#ffd23f"), .9); c.set_line_width(5); c.stroke()
    for bx, cc in ((175, "#ff5d8f"), (W - 175, "#3dd6ff")):
        col(c, cc); ell(c, bx, 950, 16, 19); c.fill(); col(c, "#ffffff", .7); c.arc(bx - 5, 943, 4, 0, TAU); c.fill()
    im, h = textimg(s, 50, (1, 1, 1), W - 380); c.set_source_surface(im, 0, 982 - h / 2); c.paint()

