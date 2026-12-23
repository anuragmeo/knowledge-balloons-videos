# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 420..1500).
# How rainbows form: rb_intro, rb_white, rb_drops, rb_bend, rb_many, rb_find
# Why the sea is salty: sea_intro, sea_rain, sea_river, sea_sun, sea_time, sea_litre
# Shared: end.  Speakers: gubbu, none.  Labels: brand, sub, seven, sun, rain, salt, vapour, litre, gram.
# Reusable: rainbow(), drop(), rain(), crystal() (smiling salt), sea(), fish(), mountains(), dark_cloud().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, sun, lbl, kid
from kabootar_chuha import cloud, hills, flowers

RB = ("#ff3b3b", "#ff8a1f", "#ffe02e", "#3fd65a", "#2fa8ff", "#4a5ae8", "#a04ae8")   # red outside ... violet inside

def rainbow(c, x, y, r, w=26, a=.9, grow=1.0):
    c.save(); c.set_operator(cairo.OPERATOR_OVER); c.push_group(); c.set_line_width(w + 1)
    for i, cc in enumerate(RB): c.set_source_rgb(*hx(cc)); c.new_path(); c.arc(x, y, r - i * w, math.pi, math.pi + math.pi * max(grow, .001)); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def day_static(c):
    c.set_source(vgrad(c, 0, 820, [(0, "#2f8fff"), (.65, "#8fd4ff"), (1, "#ffeec4")])); c.paint(); hills(c, 760, ("#7fdc96", "#4fc06a"))
    c.set_source(vgrad(c, 860, H, [(0, "#86dc6e"), (1, "#3f9a45")])); c.rectangle(0, 890, W, H); c.fill(); flowers(c, 900, 1060, 70, seed=3)

def bg_day(c, t): c.set_source_surface(cached("rs_day", day_static)); c.paint(); motes(c, t, 20, seed=5, area=(380, 100, 1540, 900))

def dark_cloud(c, cx, cy, s, cc="#8f9ad0"):
    for dx, dy, r, f in ((0, 8, 62, .85), (60, 16, 52, .85), (-60, 18, 48, .85), (0, 0, 60, 1), (60, 8, 48, 1), (-60, 10, 44, 1), (30, -30, 48, 1.12), (-25, -28, 42, 1.12)): c.set_source_rgb(*shade(cc, f)); c.arc(cx + dx * s, cy + dy * s, r * s, 0, TAU); c.fill()

def rain(c, t, x0, x1, y0, y1, n=40, seed=2):
    rnd = random.Random(seed); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n): x = rnd.uniform(x0, x1); y = y0 + ((rnd.random() + t * .9) % 1) * (y1 - y0); c.set_source_rgba(.75, .93, 1, .85); c.move_to(x, y); c.line_to(x - 5, y + 26); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

def drop(c, x, y, r, t, face=True, a=1.0):
    glow(c, x, y, r * 1.7, "#bfeaff", .4 * a); c.move_to(x, y - r * 1.65); c.curve_to(x + r * .35, y - r, x + r, y - r * .55, x + r, y); c.arc(x, y, r, 0, math.pi); c.curve_to(x - r, y - r * .55, x - r * .35, y - r, x, y - r * 1.65); c.close_path()
    g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r * 1.3); g.add_color_stop_rgba(0, *hx("#d6f4ff"), a); g.add_color_stop_rgba(1, *hx("#2f9aff"), a); c.set_source(g); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .85 * a); c.set_line_width(max(2, r * .06)); c.stroke()
    col(c, "#ffffff", .8 * a); ell(c, x - r * .45, y - r * .3, r * .12, r * .24); c.fill()
    if face:
        for sg in (-1, 1): eye(c, x + sg * r * .32, y, r / 62, 0, (int(t * 10 + x) % 41) in (0, 1), iris="#2a4aa8")
        c.set_source_rgb(*hx("#1a3a8a")); c.set_line_width(r * .07); c.arc(x, y + r * .3, r * .22, .4, math.pi - .4); c.stroke()

def crystal(c, x, y, r, t, face=False, k=0):
    a = .25 * math.sin(t * 2 + k); glow(c, x, y, r * 1.9, "#ffffff", .4); c.save(); c.translate(x, y); c.rotate(a); rrect(c, -r, -r, 2 * r, 2 * r, r * .3); fill_outline(c, vgrad(c, -r, r, [(0, "#ffffff"), (1, "#ffc9e6")]), line=(.75, .35, .6), lw=max(2, r * .09))
    if face:
        for sg in (-1, 1): col(c, "#4a1a4a"); ell(c, sg * r * .38, -r * .1, r * .13, r * .18); c.fill(); col(c, "#ffffff"); c.arc(sg * r * .38 - r * .04, -r * .17, r * .05, 0, TAU); c.fill()
        c.set_source_rgb(*hx("#4a1a4a")); c.set_line_width(r * .1); c.arc(0, r * .15, r * .28, .4, math.pi - .4); c.stroke()
    else: col(c, "#ffffff", .9); c.rectangle(-r * .55, -r * .6, r * .4, r * .25); c.fill()
    c.restore()

def sea(c, y, t, amp=16, top="#3fc8f0", bot="#0f4aa8"):
    for k in range(3):
        c.move_to(300, H)
        for x in range(300, 1641, 20): c.line_to(x, y + k * 34 + amp * math.sin(x / 95 + t * (1.6 - k * .3) + k * 2))
        c.line_to(1640, H); c.close_path(); c.set_source(vgrad(c, y, H, [(0, top), (1, bot)])); c.fill_preserve() if False else c.fill()
        c.set_source_rgba(1, 1, 1, .55 - k * .12); c.set_line_width(6 - k)
        for x in range(300, 1641, 20): (c.move_to if x == 300 else c.line_to)(x, y + k * 34 + amp * math.sin(x / 95 + t * (1.6 - k * .3) + k * 2))
        c.stroke()

def fish(c, x, y, s, t, cc="#ff8a1f", face=1, k=0):
    y += 10 * math.sin(t * 2 + k); c.save(); c.translate(x, y); c.scale(s * face, s); w = 14 * math.sin(t * 8 + k)
    c.move_to(-60, 0); c.line_to(-115, -38 + w); c.line_to(-100, 0); c.line_to(-115, 38 + w); c.close_path(); fill_outline(c, shade(cc, .85), lw=4)
    c.move_to(-20, -40); c.curve_to(0, -80, 30, -70, 30, -38); c.close_path(); fill_outline(c, shade(cc, .85), lw=4)
    ell(c, 0, 0, 74, 48); fill_outline(c, vgrad(c, -48, 48, [(0, "#fff0b0"), (.4, cc), (1, cc)]), lw=4); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(9)
    for dx in (-22, 4): c.arc(dx - 24, 0, 36, -.75, .75); c.stroke()
    eye(c, 40, -10, .75, 1, (int(t * 10 + k * 7) % 39) in (0, 1)); c.set_source_rgb(*hx("#7a1630")); c.set_line_width(4); c.arc(52, 10, 12, .3, 2.2); c.stroke(); c.restore()

def mountains(c, y=900):
    for x, h, w, cc in ((560, 560, 330, "#8f7bc8"), (1330, 500, 330, "#7f8fd8"), (940, 700, 400, "#a08ad8")):
        c.move_to(x - w, y); c.line_to(x - w * .3, y - h * .72); c.line_to(x, y - h); c.line_to(x + w * .34, y - h * .66); c.line_to(x + w, y); c.close_path(); fill_outline(c, vgrad(c, y - h, y, [(0, "#d8ccff"), (.3, cc), (1, "#5a4a9a")]), lw=4)
        c.move_to(x - w * .22, y - h * .79); c.line_to(x, y - h); c.line_to(x + w * .24, y - h * .76); c.line_to(x + w * .1, y - h * .8); c.line_to(x, y - h * .72); c.line_to(x - w * .1, y - h * .82); c.close_path(); col(c, "#ffffff"); c.fill()

def under(c, t):
    c.set_source(vgrad(c, 0, H, [(0, "#3fd0ee"), (1, "#0c3a94")])); c.paint(); light_shafts(c, t, (380, 760, 1150), width=130, slant=230, a=.2, rgbh="#eaffff")
    c.set_source(vgrad(c, 930, H, [(0, "#ffe09a"), (1, "#d9a860")])); c.move_to(0, H)
    for x in range(0, W + 40, 40): c.line_to(x, 950 + 22 * math.sin(x / 130))
    c.line_to(W, H); c.close_path(); c.fill(); rnd = random.Random(4)
    for i in range(9):
        x = 430 + i * 135; c.set_source_rgb(*hx(("#ff6f9a", "#2fc88a", "#ff9a3c")[i % 3])); c.set_line_width(15); c.set_line_cap(cairo.LINE_CAP_ROUND); h = rnd.uniform(70, 150); c.move_to(x, 1000); c.curve_to(x + 20, 1000 - h * .4, x - 25, 1000 - h * .7, x + 14 * math.sin(t * 1.5 + i), 1000 - h); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    for i in range(16): q = (t * .2 + rnd.random()) % 1; c.set_source_rgba(1, 1, 1, .6 * (1 - q)); c.set_line_width(3); c.arc(rnd.uniform(420, 1500) + 10 * math.sin(t * 2 + i), 980 - q * 950, rnd.uniform(6, 16), 0, TAU); c.stroke()

def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu")
    gb = lambda x, y, r, **kw: gubbu(c, x, y, r, t, talk=g, hat=False, **kw)
    # ---------- rainbow ----------
    if scene == "rb_intro":
        bg_day(c, t); rainbow(c, 960, 900, 520, 32, .92, min(lt / 1.6, 1)); cloud(c, 500, 830, 1.2); cloud(c, 1420, 830, 1.2); gb(960, 610, 165); sparkles(c, 960, 330, t, n=10, spread=400); return
    if scene == "rb_white":
        c.set_source(vgrad(c, 0, H, [(0, "#1b1f6e"), (1, "#6a3ab0")])); c.paint(); motes(c, t, 25, area=(380, 0, 1540, H)); sun(c, 590, 330, 105, t)
        q = min(lt / (d * .35), 1); fan = min(max((lt - d * .42) / (d * .3), 0), 1)
        x1 = 720 + 260 * q; c.set_source_rgba(1, .98, .85, .25); c.set_line_width(74); c.move_to(720, 400); c.line_to(x1, 400 + (x1 - 720) * .5); c.stroke(); c.set_source_rgb(1, .99, .92); c.set_line_width(38); c.move_to(720, 400); c.line_to(x1, 400 + (x1 - 720) * .5); c.stroke()
        if fan > 0:
            for i, cc in enumerate(RB): a = .12 + i * .125; L = 580 * fan; c.set_source_rgb(*hx(cc)); a0, a1 = a - .066, a + .066; c.move_to(975, 525); c.line_to(975 + L * math.cos(a0), 525 + L * math.sin(a0)); c.line_to(975 + L * math.cos(a1), 525 + L * math.sin(a1)); c.close_path(); c.fill()
            sparkles(c, 1200, 740, t, n=8, spread=250); lbl(c, LB["seven"], 1215, 330, 80)
        star4(c, 975, 525, 60 + 10 * math.sin(t * 5), 1); gb(600, 800, 110, look=1); return
    if scene == "rb_drops":
        bg_day(c, t); dark_cloud(c, 660, 170, 1.7); dark_cloud(c, 1200, 130, 1.5); rain(c, t, 460, 1450, 230, 900, 26)
        for i, (x, y, r) in enumerate(((560, 520, 62), (820, 700, 78), (1110, 480, 70), (1370, 740, 60), (600, 830, 48))): drop(c, x, y + 16 * math.sin(t * 1.6 + i), r, t)
        gb(1340, 330, 95, look=-1); return
    if scene == "rb_bend":
        c.set_source(vgrad(c, 0, H, [(0, "#1d2a80"), (1, "#3a6ad0")])); c.paint(); motes(c, t, 25, area=(380, 0, 1540, H)); cx, cy, r = 1040, 410, 275
        glow(c, cx, cy, r * 1.4, "#9fe0ff", .5); g_ = cairo.RadialGradient(cx - 90, cy - 100, 20, cx, cy, r); g_.add_color_stop_rgba(0, *hx("#c8f0ff"), .55); g_.add_color_stop_rgba(1, *hx("#2f8aff"), .75); c.arc(cx, cy, r, 0, TAU); c.set_source(g_); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(8); c.stroke()
        # real path in a drop (incidence 59 deg) with the colour spread exaggerated: bend in, bounce off the back, bend out.
        # Red leaves steepest (lowest), violet shallowest (highest).
        P = lambda a: (cx + r * math.cos(a), cy + r * math.sin(a)); inc = math.radians(59.4); A = P(math.pi + inc); st = lambda u, v: min(max((p - u) / (v - u), 0), 1)
        def seg(a, b, q, cc, w): c.set_source_rgb(*hx(cc)); c.set_line_width(w); c.move_to(*a); c.line_to(a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND); q1, q2, q3, q4 = st(.02, .2), st(.2, .38), st(.38, .56), st(.56, .78)
        for ww, cc, al in ((54, "#fff6c2", .3), (26, "#ffffff", 1)): c.set_source_rgba(*hx(cc), al); c.set_line_width(ww); c.move_to(360, A[1]); c.line_to(360 + (A[0] - 360) * q1, A[1]); c.stroke()
        for i, cc in enumerate(RB):
            rf = math.asin(math.sin(inc) / (1.30 + i * .1 / 6)); B = P(2 * math.pi + inc - 2 * rf); C = P(3 * math.pi + inc - 4 * rf)
            an = 4 * rf - 2 * inc; E_ = (C[0] - 640 * math.cos(an), C[1] + 640 * math.sin(an))
            if q2 > 0: seg(A, B, q2, cc, 9)
            if q3 > 0: seg(B, C, q3, cc, 9)
            if q4 > 0: seg(C, E_, q4, cc, 17)
        c.set_line_cap(cairo.LINE_CAP_BUTT)
        if q4 >= 1: sparkles(c, 700, 860, t, n=8, spread=200)
        gb(1330, 850, 105, look=-1); return
    if scene == "rb_many":
        bg_day(c, t); rnd = random.Random(6); rainbow(c, 960, 930, 560, 36, .95, min(lt / (d * .6), 1)); a_ = max(0, 1 - lt / (d * .75))
        for i in range(60): x, y = rnd.uniform(400, 1520), rnd.uniform(330, 900); star4(c, x, y, 8 + 8 * abs(math.sin(t * 3 + i)), .35 + .6 * a_, RB[i % 7])
        for i in range(7): q = i * math.pi / 6; drop(c, 960 - 500 * math.cos(q) * .55, 880 - 230 * math.sin(q), 26, t, face=False, a=.9)
        gb(960, 790, 105, mood="happy"); confetti(c, t, T + d * .6, 960, 500, seed=k); return
    if scene == "rb_find":
        bg_day(c, t); rainbow(c, 1330, 900, 400, 27, .9, 1); dark_cloud(c, 1330, 150, 1.7); rain(c, t, 1140, 1510, 230, 900, 22); sun(c, 530, 230, 85, t)
        kid(c, 760, 1010, .85, t, mood="happy", face=1, talk=0); lbl(c, LB["sun"], 530, 420, 60); lbl(c, LB["rain"], 1330, 330, 60, (1, 1, 1))
        c.set_source_rgba(1, .95, .6, .9); c.set_line_width(10); c.set_dash([26, 18], -t * 60); c.move_to(610, 330); c.line_to(720, 560); c.stroke(); c.set_dash([]); gb(980, 420, 95, mood="happy"); return
    # ---------- salty sea ----------
    if scene == "sea_intro":
        c.set_source_surface(cached("rs_day", day_static)); c.paint(); sun(c, 560, 180, 75, t); cloud(c, 1300, 170, 1.0); sea(c, 700, t, 20); gb(960, 410, 175)
        for i, (x, f) in enumerate(((570, 1), (1360, -1))): fish(c, x, 860, 1.1, t, ("#ff8a1f", "#ff5d9a")[i], f, i)
        crystal(c, 790, 950, 30, t, True); crystal(c, 1130, 940, 30, t, True, 2); return
    if scene == "sea_rain":
        c.set_source(vgrad(c, 0, H, [(0, "#4a6ad0"), (.7, "#a8d0ff"), (1, "#ffe8d0")])); c.paint(); mountains(c); c.set_source(vgrad(c, 880, H, [(0, "#7fd070"), (1, "#3f9a45")])); c.rectangle(0, 880, W, 200); c.fill()
        dark_cloud(c, 700, 120, 1.7); dark_cloud(c, 1180, 140, 1.7); rain(c, t, 500, 1420, 210, 850, 45)
        for i in range(9): q = (t * .22 + i / 9) % 1; sg = -1 if i % 2 else 1; crystal(c, 940 + sg * (60 + 330 * q), 380 + 480 * q, 20 + 5 * (i % 3), t, i % 3 == 0, i)
        lbl(c, LB["salt"], 960, 800, 84); gb(1340, 420, 95, look=-1); return
    if scene == "sea_river":
        c.set_source_surface(cached("rs_day", day_static)); c.paint(); c.save(); c.translate(960 * .42, 90); c.scale(.58, .58); mountains(c); c.restore()
        c.set_source(vgrad(c, 610, H, [(0, "#86dc6e"), (1, "#4fae50")])); c.rectangle(0, 610, W, 470); c.fill(); flowers(c, 640, 860, 50, seed=8)
        c.move_to(925, 600); c.curve_to(1130, 680, 740, 740, 800, 880); c.line_to(1180, 880); c.curve_to(1010, 760, 1250, 680, 975, 600); c.close_path(); c.set_source(vgrad(c, 600, 880, [(0, "#8fe4ff"), (1, "#3fc8f0")])); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(6); c.stroke(); sea(c, 870, t, 12)
        def rv(q): a, b, cc, e = (950, 600), (1190, 690), (870, 750), (990, 900); u = 1 - q; return tuple(u ** 3 * a[j] + 3 * u * u * q * b[j] + 3 * u * q * q * cc[j] + q ** 3 * e[j] for j in (0, 1))
        for i in range(9): q = (t * .2 + i / 9) % 1; x, y = rv(q); crystal(c, x, y, 9 + 22 * q, t, q > .5, i)
        gb(1330, 330, 120, look=-1); fish(c, 560, 990, .85, t); return
    if scene == "sea_sun":
        c.set_source(vgrad(c, 0, 700, [(0, "#3aa0ff"), (1, "#ffe6b0")])); c.paint(); sun(c, 600, 210, 110, t); cloud(c, 1120, 130, 1.3); sea(c, 640, t, 16)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(8):
            q = (t * .3 + i * .37) % 1; x = 800 + i * 85; y = 640 - 400 * q; c.set_source_rgba(1, 1, 1, .9 * math.sin(q * math.pi)); c.set_line_width(15); c.move_to(x, y + 60); c.curve_to(x + 34, y + 35, x - 34, y + 20, x, y - 10); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT); lbl(c, LB["vapour"], 1080, 330, 72, (1, 1, 1))
        for i in range(7): crystal(c, 470 + i * 150, 860 + 50 * (i % 2) + 8 * math.sin(t * 2 + i), 38, t, True, i)
        lbl(c, LB["salt"], 780, 1000, 72); gb(1320, 480, 100, look=-1); return
    if scene == "sea_time":
        under(c, t); rnd = random.Random(9); n = int(8 + 55 * p)
        for i in range(n): crystal(c, rnd.uniform(430, 1490), rnd.uniform(90, 930) + 12 * math.sin(t + i), rnd.uniform(11, 24), t, False, i)
        fish(c, 560 + 90 * p, 380, 1.2, t); fish(c, 1370 - 90 * p, 690, 1.2, t, "#ff5d9a", -1, 2); fish(c, 620 + 60 * p, 790, .9, t, "#ffd23f", 1, 4); gb(960, 430, 160, mood="happy"); return
    if scene == "sea_litre":
        c.set_source(vgrad(c, 0, H, [(0, "#ff8ac0"), (1, "#ffc46a")])); c.paint(); motes(c, t, 25, area=(380, 0, 1540, H), rgbh="#ffffff"); c.set_source(vgrad(c, 860, H, [(0, "#d98a4a"), (1, "#9a5a2a")])); c.rectangle(0, 880, W, 200); c.fill()
        rrect(c, 520, 420, 270, 490, 50); c.set_source_rgba(1, 1, 1, .4); c.fill_preserve(); c.save(); c.clip(); c.set_source(vgrad(c, 500, 910, [(0, "#4fd0f4"), (1, "#1a6ad0")])); c.move_to(500, 920)
        for x in range(500, 811, 10): c.line_to(x, 510 + 8 * math.sin(x / 30 + t * 3))
        c.line_to(810, 920); c.close_path(); c.fill(); c.restore(); rrect(c, 520, 420, 270, 490, 50); c.set_source_rgba(1, 1, 1, .95); c.set_line_width(9); c.stroke(); rrect(c, 585, 350, 140, 75, 18); fill_outline(c, hx("#ff4d6d"), lw=5)
        col(c, "#ffffff", .7); rrect(c, 548, 540, 22, 230, 11); c.fill(); lbl(c, LB["litre"], 655, 710, 66, (1, 1, 1), 300)
        glow(c, 1170, 840, 260, "#ffffff", .5); ell(c, 1170, 890, 230, 34); fill_outline(c, hx("#5ac8ff"), lw=5); c.move_to(980, 885); c.curve_to(1080, 860, 1110, 690, 1170, 685); c.curve_to(1230, 690, 1260, 860, 1360, 885); c.close_path(); fill_outline(c, vgrad(c, 685, 885, [(0, "#ffffff"), (1, "#f4d0ea")]), line=(.75, .4, .6), lw=5)
        sparkles(c, 1170, 760, t, n=8, spread=190); crystal(c, 1170, 810, 34, t, True); lbl(c, LB["gram"], 1170, 990, 78); gb(1130, 330, 150, mood="happy"); confetti(c, t, T + .8, 1170, 600, seed=k); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); rainbow(c, 960, 640, 500, 24, .45); gubbu(c, 960, 330, 130, t, mood="happy", hat=False)
        for j, (cc, x) in enumerate((("#3da5ff", 620), ("#ffc23d", 1300))): balloon(c, x, 360 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 640, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 810, 70, maxw=1000); return
    raise ValueError(scene)
