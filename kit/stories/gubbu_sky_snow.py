# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 420..1500).
# Why the sky is blue:       sky_intro, sky_white, sky_air, sky_scatter, sky_blue, sky_sunset, sky_moon
# How snowflakes are made:   sf_intro, sf_cloud, sf_dust, sf_hex, sf_grow, sf_unique, sf_land
# Shared: end, end_snow.  Speakers: gubbu, none.  Labels: brand, sub, air, noair, vapour, dust, six, himalaya.
# Reusable: flake() (six-armed snowflake, different for each seed), wave() (wavy light ray), airball() (smiling air particle).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, sun, lbl, kid, snow, bg_frost, lens, stars, space_static, earth
from gubbu_rainbow_sea import RB, bg_day, mountains, drop, dark_cloud
from kabootar_chuha import cloud, hills, flowers

def wave(c, x0, y0, x1, y1, cc, t, amp=12, wl=60, w=11, q=1.0, a=1.0):
    """Wavy ray of light from (x0,y0) towards (x1,y1), drawn up to fraction q."""
    L = math.hypot(x1 - x0, y1 - y0); an = math.atan2(y1 - y0, x1 - x0); n = int(L * q / 6)
    if n < 2: return
    c.save(); c.translate(x0, y0); c.rotate(an); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for ww, aa in ((w * 2.4, .25), (w, 1)):
        c.set_source_rgba(*hx(cc), aa * a); c.set_line_width(ww)
        for i in range(n): (c.move_to if i == 0 else c.line_to)(i * 6, amp * math.sin(i * 6 / wl * TAU - t * 9))
        c.stroke()
    c.restore()

def airball(c, x, y, r, t, k=0, face=True):
    x += 12 * math.sin(t * 1.3 + k * 2); y += 12 * math.cos(t * 1.1 + k); glow(c, x, y, r * 1.8, "#d8fbff", .45)
    g = cairo.RadialGradient(x - r * .3, y - r * .4, r * .1, x, y, r); g.add_color_stop_rgb(0, *hx("#ffffff")); g.add_color_stop_rgb(1, *hx(("#8fe8f4", "#c8b8ff", "#a0f0c8")[k % 3])); c.set_source(g); c.arc(x, y, r, 0, TAU); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(3); c.stroke()
    if face:
        for sg in (-1, 1): col(c, "#2a2a6a"); ell(c, x + sg * r * .32, y - r * .08, r * .12, r * .17); c.fill(); col(c, "#ffffff"); c.arc(x + sg * r * .32 - r * .04, y - r * .15, r * .05, 0, TAU); c.fill()
        c.set_source_rgb(*hx("#2a2a6a")); c.set_line_width(r * .09); c.arc(x, y + r * .18, r * .25, .4, math.pi - .4); c.stroke()

def flake(c, x, y, r, rot, seed=0, grow=1.0, face=False, t=0.0, halo=.5):
    """Six identical arms around a hexagon; seed picks the pattern, grow 0..1 lengthens the arms."""
    rnd = random.Random(seed * 31 + 7); br = [(rnd.uniform(.38, .5), rnd.uniform(.16, .34)), (rnd.uniform(.6, .72), rnd.uniform(.14, .3)), (rnd.uniform(.82, .9), rnd.uniform(.08, .16))][seed % 2:]; hub = rnd.uniform(.2, .3); tip = seed % 3
    glow(c, x, y, r * 1.5, "#e8fbff", halo); c.save(); c.translate(x, y); c.rotate(rot); c.set_line_cap(cairo.LINE_CAP_ROUND); R_ = max(r * grow, r * hub)
    for ww, cc in ((.115, "#3f9af0"), (.06, "#ffffff")):
        c.set_source_rgb(*hx(cc)); c.set_line_width(r * ww)
        for k in range(6):
            c.save(); c.rotate(k * TAU / 6); c.move_to(0, 0); c.line_to(R_, 0); c.stroke()
            for pos, ln in br:
                g = min(max((grow - pos) / .25, 0), 1)
                if g > 0:
                    for sg in (-1, 1): c.move_to(r * pos, 0); c.line_to(r * (pos + ln * g * .5), sg * r * ln * g * .866); c.stroke()
            if grow > .95 and tip == 1: c.arc(R_, 0, r * .045, 0, TAU); c.fill()
            c.restore()
    c.set_line_cap(cairo.LINE_CAP_BUTT); hr = r * hub * (1.25 if face else 1)
    for k in range(6): (c.move_to if k == 0 else c.line_to)(hr * math.cos(k * TAU / 6), hr * math.sin(k * TAU / 6))
    c.close_path(); g = cairo.RadialGradient(-hr * .3, -hr * .3, 1, 0, 0, hr); g.add_color_stop_rgb(0, *hx("#ffffff")); g.add_color_stop_rgb(1, *hx("#9fdcff")); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*hx("#3f9af0")); c.set_line_width(max(2, r * .03)); c.stroke()
    if face:
        c.rotate(-rot)
        for sg in (-1, 1): col(c, "#1a3a8a"); ell(c, sg * hr * .34, -hr * .08, hr * .12, hr * .17); c.fill(); col(c, "#ffffff"); c.arc(sg * hr * .34 - hr * .04, -hr * .15, hr * .05, 0, TAU); c.fill()
        c.set_source_rgb(*hx("#1a3a8a")); c.set_line_width(hr * .09); c.arc(0, hr * .15, hr * .28, .4, math.pi - .4); c.stroke()
    c.restore()

def grad_bg(c, t, stops, seed=5): c.set_source(vgrad(c, 0, H, stops)); c.paint(); motes(c, t, 22, seed=seed, rgbh="#ffffff", area=(380, 0, 1540, H))

ease = lambda q: (lambda v: v * v * (3 - 2 * v))(min(max(q, 0), 1))

def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu")
    gb = lambda x, y, r, **kw: gubbu(c, x, y, r, t, talk=g, **{"hat": False, **kw})
    # ---------- blue sky ----------
    if scene == "sky_intro":
        bg_day(c, t); sun(c, 610, 220, 80, t); cloud(c, 1320, 200, 1.1); cloud(c, 640, 560, .8); gb(980, 520, 180); kid(c, 1330, 1010, .75, t, mood="happy", face=-1); lbl(c, "?", 1290, 440, 150); sparkles(c, 960, 300, t, n=8, spread=380); return
    if scene == "sky_white":
        grad_bg(c, t, [(0, "#1b1f6e"), (1, "#6a3ab0")]); sun(c, 615, 300, 100, t); q = ease(lt / (d * .3)); fan = ease((lt - d * .35) / (d * .4))
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w, a in ((90, .25), (44, 1)): c.set_source_rgba(1, .99, .9, a); c.set_line_width(w); c.move_to(700, 370); c.line_to(700 + 170 * q, 370 + 85 * q); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
        for i, cc in enumerate(RB): wave(c, 890, 465, 890 + 660 * math.cos(.02 + i * .19), 465 + 660 * math.sin(.02 + i * .19), cc, t, 13, 92 - i * 8, 17, fan)
        star4(c, 885, 465, 64 + 10 * math.sin(t * 5)); gb(590, 800, 125, look=1); return
    if scene == "sky_air":
        grad_bg(c, t, [(0, "#4aa0f0"), (1, "#c8ecff")])
        def inner():
            c.set_source(vgrad(c, 100, 860, [(0, "#2f6ad8"), (1, "#6fb8f4")])); c.paint(); rnd = random.Random(3)
            for i in range(15): airball(c, 700 + (i % 4) * 175 + (i // 4 % 2) * 80, 230 + (i // 4) * 165, 40 + rnd.uniform(-8, 10), t, i)
        lens(c, 960, 480, 370, t, inner); lbl(c, LB["air"], 960, 965, 92); gb(1350, 890, 100, look=-1); return
    if scene == "sky_scatter":
        grad_bg(c, t, [(0, "#14206a"), (1, "#3f6ad0")]); q = min(lt / 1.4, 1); qq = ease((lt - 1.3) / 1.3)
        wave(c, 390, 250, 1530, 250, "#ff4a4a", t, 15, 120, 18, min(lt / 2.4, 1))
        airball(c, 700, 380, 38, t, 1); airball(c, 1240, 390, 38, t, 2)
        wave(c, 390, 640, 960, 640, "#4aa8ff", t, 13, 52, 18, q)
        for i in range(10):
            a = i * TAU / 10 + .31
            if abs(math.cos(a) + 1) > .12: wave(c, 960 + 75 * math.cos(a), 640 + 75 * math.sin(a), 960 + 330 * math.cos(a), 640 + 330 * math.sin(a), "#5ab8ff", t, 10, 48, 13, qq)
        if qq > 0: glow(c, 960, 640, 330 * qq, "#4aa8ff", .45)
        airball(c, 960, 640, 74, t, 0); gb(1345, 900, 95, look=-1); return
    if scene == "sky_blue":
        c.set_source(vgrad(c, 0, H, [(0, "#1a6af0"), (.7, "#6fc0ff"), (1, "#d8f4ff")])); c.paint(); sun(c, 1330, 180, 75, t); rnd = random.Random(8)
        for i in range(24):  # blue light arriving from every part of the sky
            q = (t * .3 + rnd.random()) % 1; a = math.pi * (1.06 + .88 * rnd.random()); r0 = 820 - 480 * q; x, y = 860 + r0 * math.cos(a), 800 + r0 * math.sin(a); wave(c, x, y, x - 90 * math.cos(a), y - 90 * math.sin(a), "#bfe6ff", t, 6, 34, 7, 1, math.sin(q * math.pi))
        c.set_source(vgrad(c, 900, H, [(0, "#86dc6e"), (1, "#3f9a45")])); c.rectangle(0, 910, W, 200); c.fill(); flowers(c, 930, 1060, 50, seed=3)
        kid(c, 860, 1040, .95, t, mood="happy", face=1); gb(1270, 620, 125, mood="happy", look=-1); sparkles(c, 860, 300, t, n=10, spread=350); return
    if scene == "sky_sunset":
        c.set_source(vgrad(c, 0, 800, [(0, "#5a3aa8"), (.45, "#ff6f7a"), (.8, "#ffa84a"), (1, "#ffe08a")])); c.paint(); stars(c, t, 14, y1=220); sun(c, 960, 640 + 70 * p, 125, t)
        for i, (x, y, s) in enumerate(((560, 300, .9), (1380, 240, 1.0), (1150, 420, .6))): dark_cloud(c, x + 14 * math.sin(t * .4 + i), y, s, "#ff9ab0")
        hills(c, 800, ("#a84a8a", "#7a3a8a")); c.set_source(vgrad(c, 900, H, [(0, "#5a2a7a"), (1, "#3a1a5a")])); c.rectangle(0, 920, W, 200); c.fill()
        for i in range(5): q = (t * .35 + i / 5) % 1; wave(c, 960 + (i - 2) * 60, 600, 960 + (i - 2) * 330, 220, ("#ff4a3a", "#ff8a2a", "#ffc03a")[i % 3], t, 12, 100, 11, q, 1 - q)
        gb(650, 720, 130, look=1); return
    if scene == "sky_moon":
        c.set_source_surface(cached("ss_space", space_dark)); c.paint(); stars(c, t, 90, seed=5, y1=760); sun(c, 610, 210, 75, t); earth(c, 1310, 270, 100, t, tilt=.4, spin=.4)
        c.set_source(vgrad(c, 700, H, [(0, "#f0ecff"), (1, "#8f88b8")])); c.move_to(0, H)
        for x in range(0, W + 40, 40): c.line_to(x, 780 - 40 * math.sin(x / 260))
        c.line_to(W, H); c.close_path(); c.fill()
        for x, y, r in ((560, 880, 85), (1000, 1010, 100), (1400, 860, 80), (1180, 850, 34), (800, 850, 28)): col(c, "#7a72a8"); ell(c, x, y, r, r * .32); c.fill(); col(c, "#b8b0dc"); ell(c, x + 4, y + r * .07, r * .88, r * .24); c.fill()
        gb(960, 560, 170, mood="happy"); lbl(c, LB["noair"], 960, 950, 84); return
    # ---------- snowflakes ----------
    if scene == "sf_intro":
        bg_frost(c, t)
        for i, (x, y, r) in enumerate(((590, 260, 105), (1335, 290, 110), (560, 740, 80), (1370, 760, 85), (960, 170, 75))): flake(c, x, y + 14 * math.sin(t * 1.4 + i), r, t * .25 * (1 if i % 2 else -1), i + 1, face=i < 2, t=t)
        gb(960, 570, 185, hat=True); return
    if scene == "sf_cloud":
        c.set_source(vgrad(c, 0, H, [(0, "#2a4ab8"), (1, "#a8d4ff")])); c.paint(); dark_cloud(c, 960, 430, 5.0, "#c4d4f8"); dark_cloud(c, 620, 800, 1.6, "#dfe9ff"); rnd = random.Random(4)
        for i in range(34): x, y = rnd.uniform(560, 1370), rnd.uniform(260, 640); a = .5 + .5 * math.sin(t * 2 + i); col(c, "#ffffff", .5 + .4 * a); c.arc(x + 14 * math.sin(t + i), y + 12 * math.cos(t * 1.2 + i), 9, 0, TAU); c.fill()
        for i, (x, y) in enumerate(((730, 330), (1190, 300), (880, 560), (1280, 540), (1010, 420))): mote(c, x + 12 * math.sin(t + i), y, 26, t, i)
        lbl(c, LB["vapour"], 960, 150, 76, (1, 1, 1), 900); lbl(c, LB["dust"], 900, 720, 76); snow(c, t, 25); gb(1320, 850, 125, hat=True, look=-1); return
    if scene == "sf_dust":
        grad_bg(c, t, [(0, "#1a2a80"), (1, "#5a8ae0")]); snow(c, t, 25); q = ease((lt - d * .25) / (d * .5)); rnd = random.Random(6)
        for i in range(26): a = rnd.uniform(0, TAU) + t * .3; r0 = (rnd.uniform(260, 460)) * (1 - q) + 90 * q; al = 1 - .85 * q; glow(c, 960 + r0 * math.cos(a), 470 + r0 * math.sin(a), 32, "#8fe0ff", .6 * al); c.set_source_rgba(.75, .94, 1, al); c.arc(960 + r0 * math.cos(a), 470 + r0 * math.sin(a), 13, 0, TAU); c.fill()
        if q > .05:
            r = 230 * q; glow(c, 960, 470, r * 1.7, "#e8fbff", .6); c.save(); c.translate(960, 470); c.rotate(.2 * math.sin(t))
            for j in range(6): (c.move_to if j == 0 else c.line_to)(r * math.cos(j * TAU / 6), r * math.sin(j * TAU / 6))
            c.close_path(); g_ = cairo.LinearGradient(-r, -r, r, r); g_.add_color_stop_rgba(0, 1, 1, 1, .95); g_.add_color_stop_rgba(1, .45, .78, 1, .85); c.set_source(g_); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(9); c.stroke()
            c.set_source_rgba(1, 1, 1, .7); c.set_line_width(5)
            for j in range(6): c.move_to(0, 0); c.line_to(r * .95 * math.cos(j * TAU / 6), r * .95 * math.sin(j * TAU / 6)); c.stroke()
            c.restore()
        mote(c, 960, 470, 66, t, 0); gb(1350, 860, 115, hat=True, look=-1)
        if q >= 1: sparkles(c, 960, 430, t, n=9, spread=300, seed=2)
        return
    if scene == "sf_hex":
        grad_bg(c, t, [(0, "#3a2a9a"), (1, "#3fa8e8")]); q = ease(lt / (d * .4)); rr = 300; rot = .1 * math.sin(t * .8)
        pts = [(960 + (rr + 330 * (1 - q)) * math.cos(j * TAU / 6 + rot), 500 + (rr + 330 * (1 - q)) * math.sin(j * TAU / 6 + rot)) for j in range(6)]
        if q >= 1:
            glow(c, 960, 500, 430, "#bfeaff", .5); c.set_line_width(20); c.set_source_rgb(1, 1, 1)
            for j, pt in enumerate(pts): (c.move_to if j == 0 else c.line_to)(*pt)
            c.close_path(); c.stroke()
        for j, (x, y) in enumerate(pts): drop(c, x, y, 66, t)
        lbl(c, "6" if q >= 1 else "", 960, 440, 210) if q >= 1 else None
        if q >= 1: lbl(c, LB["six"], 960, 590, 76, (1, 1, 1), 480); sparkles(c, 960, 480, t, n=8, spread=380, seed=3)
        gb(1360, 925, 85, hat=True, look=-1); return
    if scene == "sf_grow":
        c.set_source(vgrad(c, 0, H, [(0, "#24389a"), (1, "#8fc8ff")])); c.paint()
        for i in range(5): dark_cloud(c, 460 + i * 260, H + 200 - ((t * 110 + i * 330) % 1500), 1.1, "#a8bcf0")   # clouds drift up as the flake falls
        snow(c, t, 30); flake(c, 960, 470 + 18 * math.sin(t * 1.3), 380, t * .12, 4, grow=.25 + .75 * ease(lt / (d * .85)), face=True, t=t); gb(1370, 900, 105, hat=True, look=-1); sparkles(c, 960, 430, t, n=8, spread=400, seed=5); return
    if scene == "sf_unique":
        grad_bg(c, t, [(0, "#5a2a9a"), (1, "#ff8ac0")]); n = 9
        for i in range(n):
            q = ease((lt - i * .25) / .5); x, y = 610 + (i % 3) * 350, 210 + (i // 3) * 300
            if q > 0 and i != 4: glow(c, x, y, 170 * q, "#2a3aa8", .55); flake(c, x, y, 130 * q, t * .2 * (1 if i % 2 else -1), i + 2, halo=.35)
        gb(960, 500, 110, hat=True, mood="happy"); return
    if scene == "sf_land":
        c.set_source(vgrad(c, 0, H, [(0, "#4a8af0"), (.8, "#d0e8ff"), (1, "#ffffff")])); c.paint(); mountains(c); c.set_source(vgrad(c, 850, H, [(0, "#ffffff"), (1, "#bcd8f4")])); c.move_to(0, H)
        for x in range(0, W + 60, 60): c.line_to(x, 870 - 18 * math.sin(x / 170))
        c.line_to(W, H); c.close_path(); c.fill(); snow(c, t, 55)
        for i, x in enumerate((500, 1130, 1430)): y = ((t * 70 + i * 420) % 1100) - 60; flake(c, x + 25 * math.sin(t + i), y, 58, t * .5, i + 3)
        kid(c, 720, 1030, .95, t, mood="happy", face=1); snowman(c, 1230, 980, 1.0, t); gb(1000, 440, 130, hat=True, mood="happy"); lbl(c, LB["himalaya"], 960, 130, 88); confetti(c, t, T + .6, 960, 500, seed=k); return
    if scene in ("end", "end_snow"):
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); sn = scene == "end_snow"
        if sn:
            for i, (x, y) in enumerate(((500, 180), (1420, 180), (480, 930), (1440, 930))): flake(c, x, y, 85, t * .3, i + 1, halo=.3)
        else: cloud(c, 560, 940, 1.1, .8); cloud(c, 1370, 950, 1.1, .8)
        gubbu(c, 960, 330, 130, t, mood="happy", hat=sn)
        for j, (cc, x) in enumerate((("#3da5ff", 640), ("#ffc23d", 1280))): balloon(c, x, 380 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 640, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
    raise ValueError(scene)

def space_dark(c): c.set_source(vgrad(c, 0, H, [(0, "#03030f"), (1, "#100c30")])); c.paint()

def mote(c, x, y, r, t, k=0):
    """Smiling speck of dust."""
    glow(c, x, y, r * 1.8, "#ffd27a", .5); c.new_path()
    for i in range(24): a = i * TAU / 24; rr = r * (1 + .12 * math.sin(i * 2.3 + k)); c.line_to(x + rr * math.cos(a), y + rr * math.sin(a))
    c.close_path(); fill_outline(c, vgrad(c, y - r, y + r, [(0, "#ffd9a0"), (1, "#c8843f")]), line=(.4, .22, .08), lw=max(2, r * .07))
    for sg in (-1, 1): col(c, "#4a2410"); ell(c, x + sg * r * .34, y - r * .08, r * .12, r * .17); c.fill(); col(c, "#ffffff"); c.arc(x + sg * r * .34 - r * .04, y - r * .15, r * .05, 0, TAU); c.fill()
    c.set_source_rgb(*hx("#4a2410")); c.set_line_width(r * .09); c.arc(x, y + r * .16, r * .27, .4, math.pi - .4); c.stroke()

def snowman(c, x, y, s, t):
    for dy, r in ((-75, 95), (-215, 70)):
        g = cairo.RadialGradient(x - r * .3 * s, y + (dy - r * .3) * s, 5, x, y + dy * s, r * s); g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *hx("#b8d8f8")); c.arc(x, y + dy * s, r * s, 0, TAU); fill_outline(c, g, line=(.35, .5, .75), lw=4)
    for dy in (-110, -70, -30): col(c, "#3a3a6a"); c.arc(x, y + dy * s, 8 * s, 0, TAU); c.fill()
    for sg in (-1, 1): eye(c, x + sg * 24 * s, y - 230 * s, .7 * s, 0, (int(t * 10) % 37) in (0, 1))
    c.move_to(x - 3 * s, y - 212 * s); c.line_to(x + 52 * s, y - 200 * s); c.line_to(x - 3 * s, y - 194 * s); c.close_path(); fill_outline(c, hx("#ff8a2a"), lw=3)
    c.set_source_rgb(*hx("#3a3a6a")); c.set_line_width(5 * s); c.arc(x, y - 196 * s, 26 * s, .5, math.pi - .5); c.stroke()
    rrect(c, x - 62 * s, y - 160 * s, 124 * s, 26 * s, 12 * s); fill_outline(c, hx("#ff4d6d"), lw=3); rrect(c, x + 20 * s, y - 145 * s, 28 * s, 75 * s, 8 * s); fill_outline(c, hx("#ff4d6d"), lw=3)
    rrect(c, x - 62 * s, y - 290 * s, 124 * s, 18 * s, 8 * s); fill_outline(c, hx("#3d5aff"), lw=3); rrect(c, x - 40 * s, y - 350 * s, 80 * s, 66 * s, 10 * s); fill_outline(c, hx("#3d5aff"), lw=3)
