# Scenes for the Akbar-Birbal tale "Birbal and the Crows" (बीरबल और कौवों की गिनती).
# Scene names: title, garden, caw, watch, ask, court_ask, court_fingers, chase, court_tired, court_enter, court_ask2, court_think,
# court_number, court_wow, court_more, guests, court_less, holiday, court_laugh, court_clever, court_praise, court_wise, feed, moral, end.
# Speakers: akbar, birbal, mantri1, mantri2, none.  Labels: caw, number, haha, moral, moral_text, brand, sub.
# Reusable: crow() (sit/fly, caw, suitcase, sunglasses), mantri(c, i, ...) (two ministers), bg_bagh (palace garden with a big tree), suitcase().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from kabootar_chuha import cloud, sky_grad, hills, flowers, bush_tree, hearts, grains
from tenali_chor import lbl, _pos
from nandi_vishal import turban, stache, ease
from birbal_kuan import bubble

ROBES.update(mantri1="#8a3fd6", mantri2="#1aa7b8")
CL = (.1, .08, .25)

# ---------------- characters ----------------
def suitcase(c, x, y, s, cc="#ff5d8f"):
    c.set_source_rgb(*CL); c.set_line_width(7 * s); c.arc(x, y - 58 * s, 16 * s, math.pi, TAU); c.stroke()
    rrect(c, x - 42 * s, y - 58 * s, 84 * s, 58 * s, 12 * s); fill_outline(c, vgrad(c, y - 58 * s, y, [(0, cc), (1, "#b0287a" if cc == "#ff5d8f" else "#c8601a")]), line=CL, lw=4 * s)
    col(c, "#ffd23f"); [(c.rectangle(x + dx * s - 5 * s, y - 56 * s, 10 * s, 54 * s), c.fill()) for dx in (-24, 24)]

def crow(c, x, y, s, t, face=1, fly=0.0, caw=0.0, mood="smile", seed=0, bag=None, shades=False, rot=0.0):
    """Big-eyed house crow. (x, y) = point under the feet; about 230*s wide, 230*s tall. fly 1 = wings flapping, caw 0..1 = beak open."""
    y += math.sin(t * 3 + seed) * (3 if fly < .5 else 14); c.save(); c.translate(x, y); c.scale(face * s, s); c.rotate(rot); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if fly < .5:
        c.save(); c.scale(1, .2); g = cairo.RadialGradient(0, 0, 0, 0, 0, 90); g.add_color_stop_rgba(0, 0, 0, 0, .35); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.arc(0, 0, 90, 0, TAU); c.fill(); c.restore()
    c.set_source_rgb(*hx("#ff9a3a")); c.set_line_width(8)
    if fly < .5: [(c.move_to(dx, -45), c.line_to(dx, -3), c.move_to(dx - 12, -2), c.line_to(dx + 16, -2), c.stroke()) for dx in (-18, 18)]
    else: [(c.move_to(dx, -50), c.line_to(dx - 26, -28), c.stroke()) for dx in (-22, 8)]
    if bag: suitcase(c, 6, 42 if fly >= .5 else 0, .95, bag) if fly >= .5 else suitcase(c, 118, 0, .95, bag)
    for k, a in enumerate((-.22, .02, .26)): c.save(); c.translate(-58, -82); c.rotate(math.pi - .25 + a); ell(c, 48, 0, 52, 15); c.restore(); fill_outline(c, shade("#3b3f8c", 1 - .12 * k), line=CL, lw=4)
    an = math.sin(t * 13 + seed) * .85
    def wing(back):
        c.save(); c.translate(-6, -112); c.rotate((.95 + an if fly >= .5 else -.12) + (.25 if back else 0))
        c.move_to(20, -14); c.curve_to(-30, -48, -100, -38, -140 if fly >= .5 else -108, 12)
        for q in range(3): c.line_to((-112 if fly >= .5 else -88) + q * 34, 20 + q * 7); c.line_to((-104 if fly >= .5 else -80) + q * 34, 12 + q * 6)
        c.curve_to(-10, 46, 26, 26, 20, -14); c.close_path(); c.restore(); fill_outline(c, vgrad(c, -190, -40, [(0, "#6a78e0"), (1, "#2a2c6e")]) if not back else hx("#2f3278"), line=CL, lw=4)
    if fly >= .5: wing(True)
    g = cairo.RadialGradient(10, -110, 8, 0, -88, 90); g.add_color_stop_rgb(0, *hx("#6f7ae0")); g.add_color_stop_rgb(1, *hx("#2b2d70")); ell(c, 0, -88, 76, 56); fill_outline(c, g, line=CL, lw=5); wing(False)
    ell(c, 50, -132, 44, 36); fill_outline(c, hx("#a9a6cc"), line=CL, lw=4)
    g = cairo.RadialGradient(42, -188, 6, 56, -166, 62); g.add_color_stop_rgb(0, *hx("#7a86f0")); g.add_color_stop_rgb(1, *hx("#2f3280")); c.arc(56, -166, 54, 0, TAU); fill_outline(c, g, line=CL, lw=5)
    c.set_source_rgb(*hx("#4a50b0")); c.set_line_width(8); [(c.move_to(50 + d, -216), c.curve_to(46 + d, -232, 40 + d * 1.6, -238, 32 + d * 2, -240), c.stroke()) for d in (-8, 4, 16)]
    op = caw * 26 + (7 if mood == "happy" else 0)   # beak
    if op > 3: c.move_to(80, -156); c.line_to(134, -154 - op * .5); c.line_to(128, -146 + op); c.line_to(80, -142); c.close_path(); col(c, "#ff5d7a"); c.fill()
    c.move_to(78, -146); c.curve_to(100, -146 + op * .5, 118, -146 + op, 130, -144 + op); c.curve_to(112, -130 + op, 90, -126, 78, -132); c.close_path(); fill_outline(c, hx("#e07a1a"), line=CL, lw=4)
    c.move_to(76, -176); c.curve_to(110, -182 - op * .5, 138, -168 - op * .5, 150, -148 - op * .5); c.curve_to(122, -152 - op * .4, 100, -148, 76, -148); c.close_path(); fill_outline(c, vgrad(c, -185, -145, [(0, "#ffc04a"), (1, "#ff8a1f")]), line=CL, lw=4)
    if shades:
        for ex in (38, 78): rrect(c, ex - 20, -192, 38, 30, 12); fill_outline(c, vgrad(c, -192, -162, [(0, "#ff3d8f"), (1, "#5a1f8a")]), line=CL, lw=4)
        c.set_source_rgba(1, 1, 1, .8); c.set_line_width(4); [(c.move_to(ex - 10, -184), c.line_to(ex - 2, -186), c.stroke()) for ex in (38, 78)]
    else:
        bl = (int(t * 10 + seed * 9) % 41) in (0, 1); [eye(c, ex, -180, .82, 1, bl, iris="#c05a1a") for ex in (38, 74)]
    glow(c, 34, -148, 18, "#ff6f9a", .6); c.restore(); c.set_line_cap(cairo.LINE_CAP_BUTT)

def mantri(c, i, x, y, s, t, talk=0.0, mood="smile", face=-1, wave=False, sweat=False):
    w = (1.0, 1.2)[i]; yb, hy = _pos(0, y, s, t, True); c.save(); c.translate(x, 0); c.scale(w, 1); person(c, 0, y, s, f"mantri{i + 1}", t, talk=talk, mood=mood, face=face, wave_arm=wave)
    col(c, "#ffd23f"); ell(c, 0, yb - 98 * s, 90 * s, 12 * s); c.fill(); c.set_source_rgb(*hx(("#ff9ad0", "#ffe27a")[i])); c.set_line_width(18 * s); c.move_to(-56 * s, yb - 218 * s); c.line_to(76 * s, yb - 60 * s); c.stroke()
    stache(c, 0, hy, s * (1, 1.2)[i], ("#f4f4fa", "#3a2010")[i]); turban(c, 0, hy, s, *((("#ffd0f0", "#e0489f"), ("#9affd8", "#ff8a1f"))[i])); glow(c, 0, hy - 74 * s, 28 * s, "#ffd23f", .7); col(c, "#3dd6ff"); c.arc(0, hy - 72 * s, 10 * s, 0, TAU); c.fill(); c.restore()
    if sweat:
        for j in range(6): q = (t * .9 + j / 6) % 1; sg = 1 if j % 2 else -1; col(c, "#7fd8ff", 1 - q); ell(c, x + sg * (84 + 50 * q) * s * w, hy - (50 - 60 * q) * s - j * 9, 7 * s, 12 * s); c.fill()

# ---------------- palace garden ----------------
def palace(c, x, y, s):
    c.save(); c.translate(x, y); c.scale(s, s); G = lambda a, b: vgrad(c, a, b, [(0, "#fff4e4"), (1, "#ffc0a0")])
    for tx in (-330, 330):
        c.rectangle(tx - 38, -330, 76, 330); fill_outline(c, G(-330, 0), line=(.6, .3, .3), lw=4); c.move_to(tx - 50, -330); c.curve_to(tx - 60, -400, tx - 14, -410, tx, -455); c.curve_to(tx + 14, -410, tx + 60, -400, tx + 50, -330); c.close_path(); fill_outline(c, vgrad(c, -455, -330, [(0, "#ffd23f"), (1, "#ff8a5a")]), line=(.6, .3, .3), lw=4)
    c.rectangle(-290, -230, 580, 230); fill_outline(c, G(-230, 0), line=(.6, .3, .3), lw=4)
    c.move_to(-120, -230); c.curve_to(-160, -350, -40, -370, 0, -450); c.curve_to(40, -370, 160, -350, 120, -230); c.close_path(); fill_outline(c, vgrad(c, -450, -230, [(0, "#ffe27a"), (1, "#ff7a8a")]), line=(.6, .3, .3), lw=5)
    for i in range(5): ax = -220 + i * 110; c.move_to(ax - 34, 0); c.line_to(ax - 34, -110); c.curve_to(ax - 34, -150, ax - 8, -160, ax, -175); c.curve_to(ax + 8, -160, ax + 34, -150, ax + 34, -110); c.line_to(ax + 34, 0); c.close_path(); fill_outline(c, vgrad(c, -175, 0, [(0, "#b0489a"), (1, "#ff9a7a")]), line=(.6, .3, .3), lw=3)
    c.restore()

def bagh_static(c):
    sky_grad(c); [cloud(c, *q) for q in ((250, 130, .9), (820, 90, .7), (1180, 220, .55))]; hills(c, 560, ("#a0e8b0", "#6fd07c")); palace(c, 560, 700, .95)
    for x, s in ((60, .9), (980, .75), (1140, .85)): bush_tree(c, x, 715, s)
    c.set_source(vgrad(c, 690, H, [(0, "#a8e67a"), (1, "#3f9a45")])); c.rectangle(0, 700, W, H); c.fill()
    c.move_to(520, 700); c.line_to(600, 700); c.curve_to(700, 850, 1000, 950, 1200, H); c.line_to(300, H); c.curve_to(480, 900, 520, 800, 520, 700); c.close_path(); c.set_source(vgrad(c, 700, H, [(0, "#ffe9b8"), (1, "#f0c07a")])); c.fill()
    # big tree on the right with a long branch towards the middle
    c.move_to(1640, 500); c.curve_to(1480, 420, 1250, 450, 1060, 420); c.curve_to(1250, 480, 1450, 470, 1620, 590); c.close_path(); fill_outline(c, hx("#a86a3a"), line=(.3, .16, .08), lw=5)
    c.move_to(1560, 870); c.curve_to(1620, 700, 1600, 500, 1560, 380); c.line_to(1760, 340); c.curve_to(1740, 520, 1760, 720, 1840, 870); c.close_path(); g = cairo.LinearGradient(1560, 0, 1800, 0); g.add_color_stop_rgb(0, *hx("#c98a55")); g.add_color_stop_rgb(1, *hx("#7a4522")); fill_outline(c, g, line=(.3, .16, .08), lw=5)
    rnd = random.Random(4)
    for cc, n, r0 in (("#2f9a5c", 16, 120), ("#3fb56c", 16, 92), ("#7fe08f", 14, 55)):
        for _ in range(n): col(c, cc); c.arc(rnd.uniform(1380, 1900), rnd.uniform(-20, 270), r0 * rnd.uniform(.8, 1.1), 0, TAU); c.fill()
    for _ in range(12): col(c, "#ff7ab8"); c.arc(rnd.uniform(1360, 1900), rnd.uniform(20, 330), 13, 0, TAU); c.fill()
    flowers(c, 740, 860, 34, seed=3)

def bg_bagh(c, t):
    c.set_source_surface(cached("bk_bagh", bagh_static)); c.paint(); light_shafts(c, t, (100, 500, 900), top=0, bottom=900, width=170, slant=280, rgbh="#fff6c8", a=.12)
    for k, cc in enumerate(("#ff6fa8", "#ffd23f", "#7fd0ff")): butterfly(c, 320 + k * 420 + 100 * math.sin(t * .6 + k), 600 + 50 * math.sin(t * 1.1 + k * 2), t + k, cc)
    motes(c, t, 24, seed=31, area=(0, 100, W, 820))
BR = ((1110, 432), (1255, 452), (1400, 462), (1535, 500))   # perches on the branch

# ---------------- court ----------------
def court(c, t, tk, ak="smile", bi="smile", m=("smile", "smile"), bx=760, wave=False, wm=False, sweat=False):
    bg_court(c, t); throne(c, 380, 760, t); person(c, 380, 1000, 1.2, "akbar", t, talk=tk("akbar"), mood=ak)
    if bi: person(c, bx, 1010, 1.08, "birbal", t, talk=tk("birbal"), mood=bi, wave_arm=wave, face=-1 if bx > 900 else 1)
    for i, x in enumerate((1290, 1630)): mantri(c, i, x, 1010, 1.05, t, talk=tk(f"mantri{i + 1}"), mood=m[i], wave=wm, sweat=sweat)

def pop(q): return max(.02, ease(q) * (1 + .18 * math.sin(min(max(q, 0), 1) * math.pi)))

def draw(c, scene, t, lt, d, speaker, k, R):
    tk = R.tk; LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); caw = lambda i: max(0, math.sin(t * 7 + i * 1.9))
    if scene == "title":
        bg_bagh(c, t); person(c, 430, 1000, 1.2, "akbar", t, mood="happy", wave_arm=True, face=-1); person(c, 1500, 1000, 1.2, "birbal", t, mood="happy", face=1, wave_arm=True)
        for i, (x, s) in enumerate(((715, .95), (965, 1.3), (1225, .95))): crow(c, x, 900, s, t, face=-1 if i == 2 else 1, caw=caw(i), mood="happy", seed=i)
        sparkles(c, W / 2, 200, t, n=14, spread=500, seed=5); sc = max(.02, min(1, lt / .5)); b = 1 + .12 * math.sin(min(lt, 1) * math.pi * 3) * (1 - min(lt, 1))
        c.save(); c.translate(W / 2, 190); c.scale(sc * b, sc * b); c.translate(-W / 2, -190); text(c, R.cfg["title"], 85, 122, (1, .9, .3)); c.restore(); confetti(c, t, .3, W / 2, 260); return
    if scene == "garden":
        bg_bagh(c, t); q = p * 260; hop = abs(math.sin(lt * 5)) * 12; person(c, 420 + q, 1000 - hop, 1.2, "akbar", t, mood="happy"); person(c, 740 + q, 1005 - abs(math.cos(lt * 5)) * 12, 1.12, "birbal", t, mood="smile", face=-1)
        [crow(c, x, y, .8, t, face=-1, seed=i) for i, (x, y) in enumerate(BR[2:])]; return
    if scene == "caw":
        c.save(); c.translate(W / 2, H / 2); c.scale(1.3, 1.3); c.translate(-1130, -470); bg_bagh(c, t)
        for i, (x, y) in enumerate(BR): crow(c, x, y, .74, t, face=-1, caw=caw(i), mood="happy", seed=i)
        crow(c, 850, 480 + 20 * math.sin(t), .9, t, face=1, fly=1, caw=caw(5), seed=7); c.restore()
        for i, (x, y) in enumerate(((360, 200), (880, 170), (1420, 760))):
            q = (lt / 1.3 + i * .4) % 1; z = pop(q * 3); c.save(); c.translate(x, y - 30 * q); c.rotate(.12 * (-1) ** i); c.scale(z, z); lbl(c, LB["caw"], 0, 0, 104, ((1, .9, .3), (1, .7, .85), (.7, .95, 1))[i]); c.restore()
        return
    if scene == "watch":
        bg_bagh(c, t); person(c, 480, 1000, 1.25, "akbar", t, mood="happy"); [crow(c, x, y, .74, t, face=-1, seed=i, caw=.6 * caw(i)) for i, (x, y) in enumerate(BR[1:])]; q = ease(p * 1.3)
        crow(c, 760, 880 - abs(math.sin(t * 4)) * 22, 1.05, t, face=-1, mood="happy", seed=8); crow(c, 1040, 880 - abs(math.cos(t * 4)) * 22, 1.05, t, face=-1, mood="happy", seed=9); crow(c, 1500 - 800 * q, 380 + 40 * math.sin(t * 2), .85, t, face=-1, fly=1, seed=5, mood="happy"); sparkles(c, 900, 600, t, n=7, spread=260); return
    if scene == "ask":
        bg_bagh(c, t); person(c, 480, 1000, 1.25, "akbar", t, talk=tk("akbar"), mood="smile"); person(c, 860, 1005, 1.15, "birbal", t, mood="neutral", face=-1)
        [crow(c, x, y, .85, t, face=-1, seed=i, caw=.4 * caw(i)) for i, (x, y) in enumerate(BR)]; crow(c, 1250, 880, 1.0, t, face=-1, seed=8); lbl(c, "?", 700, 330 + 12 * math.sin(t * 2), 170); return
    if scene == "chase":
        bg_bagh(c, t); q = lt * 1.6; x = 760 + 330 * math.sin(q); f = 1 if math.cos(q) > 0 else -1; mantri(c, 1, x, 1000 - abs(math.sin(lt * 9)) * 26, 1.1, t, mood="sad", face=f, wave=True, sweat=True)
        for i in range(8):
            a = i * TAU / 8 + t * .9; crow(c, 800 + 640 * math.cos(a), 390 + 150 * math.sin(a * 2) + 30 * math.sin(t + i), .72, t, face=1 if math.sin(a) < 0 else -1, fly=1, mood="happy", seed=i, caw=.5 * caw(i))
        [lbl(c, s, x + dx, 470 + dy + 14 * math.sin(t * 3 + dx), 92, cc) for s, dx, dy, cc in (("7", -210, 0, (1, .7, .85)), ("?", 200, -20, (1, .9, .3)), ("3", 270, 120, (.7, .95, 1)))]; return
    if scene in ("guests", "holiday"):
        if scene == "guests":
            sky_grad(c); cloud(c, 300, 140, 1.0); cloud(c, 1500, 110, 1.1); hills(c, 600, ("#a0e8b0", "#6fd07c")); c.set_source(vgrad(c, 690, H, [(0, "#a8e67a"), (1, "#3f9a45")])); c.rectangle(0, 700, W, H); c.fill(); palace(c, 1500, 760, .9); flowers(c, 780, 1060, 34, seed=5); light_shafts(c, t, (100, 700), bottom=900, width=170, slant=280, a=.12)
            for i in range(5):
                q = ease((lt + .5) / (d * .8)); x = -260 + 860 * q - (i % 3) * 170 + i * 95; y = 330 + (i % 3) * 165 + 22 * math.sin(t * 2 + i); crow(c, x + 120, y, .95, t, fly=1, mood="happy", seed=i, bag=("#ff5d8f", "#ffb02e")[i % 2], caw=.5 * caw(i))
            [crow(c, x, 890, 1.15, t, face=-1, mood="happy", seed=20 + i, caw=caw(i)) for i, x in enumerate((1130, 1370))]; hearts(c, 1100, 640, t, n=6); return
        c.set_source(vgrad(c, 0, 620, [(0, "#3aa8ff"), (1, "#c8f4ff")])); c.paint(); glow(c, 330, 170, 330, "#fff0a0", .9); col(c, "#ffe25a"); c.arc(330, 170, 90, 0, TAU); c.fill(); cloud(c, 1000, 130, .9); cloud(c, 1560, 190, .8)
        c.set_source(vgrad(c, 500, 760, [(0, "#2f8fe8"), (1, "#7ff0ea")])); c.rectangle(0, 500, W, 300); c.fill(); c.set_line_width(6)
        for r in range(5):
            for x in range(-200, W, 260): xx = x + (t * 30 * (1 + r * .2)) % 260; c.set_source_rgba(1, 1, 1, .5); c.move_to(xx, 540 + r * 38); c.curve_to(xx + 30, 530 + r * 38, xx + 60, 530 + r * 38, xx + 95, 540 + r * 38); c.stroke()
        c.move_to(0, 740); c.curve_to(500, 690, 1300, 780, W, 710); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.set_source(vgrad(c, 700, H, [(0, "#ffeab0"), (1, "#f2bd6a")])); c.fill()
        c.set_source_rgb(*hx("#fff4e0")); c.set_line_width(16); c.move_to(1010, 880); c.line_to(960, 330); c.stroke(); c.save(); c.translate(960, 330); c.rotate(-.09)
        for i in range(6): a0 = math.pi + i * math.pi / 6; c.move_to(0, 150); c.line_to(430 * math.cos(a0), 150 + 230 * math.sin(a0)); c.save(); c.translate(0, 150); c.scale(430, 230); c.arc(0, 0, 1, a0, a0 + math.pi / 6); c.restore(); c.close_path(); fill_outline(c, hx(("#ff4d7d", "#ffffff")[i % 2]), line=CL, lw=4)
        c.restore(); [crow(c, x, 890 + 8 * (i % 2) - abs(math.sin(t * 4 + i)) * 16, s, t, face=f, mood="happy", shades=True, seed=i, bag=b) for i, (x, s, f, b) in enumerate(((690, 1.45, 1, None), (1230, 1.45, -1, None), (1580, 1.15, -1, "#ff5d8f")))]
        c.arc(330, 850 - abs(math.sin(t * 3)) * 130, 58, 0, TAU); fill_outline(c, vgrad(c, 690, 910, [(0, "#ffd23f"), (1, "#ff5d8f")]), line=CL, lw=5); sparkles(c, 960, 240, t, n=8, spread=500); return
    if scene.startswith("court"):
        S = scene[6:]
        if S == "ask": court(c, t, tk, bi=None, m=("neutral", "neutral")); lbl(c, "?", 960, 400 + 14 * math.sin(t * 2), 220); return
        if S == "fingers":
            court(c, t, tk, bi=None, m=("smile", "neutral"), wm=True)
            for i, s in enumerate(("1", "2", "3", "4", "5")):
                q = (lt - .4 - i * d * .15) / .4
                if q > 0: a = -2.7 + i * .55; c.save(); c.translate(1290 + 330 * math.cos(a), 560 + 290 * math.sin(a) + 8 * math.sin(t * 3 + i)); c.scale(pop(q), pop(q)); lbl(c, s, 0, 0, 120, ((1, .9, .3), (1, .7, .85), (.7, .95, 1))[i % 3]); c.restore()
            return
        if S == "tired": court(c, t, tk, bi=None, ak="neutral", m=("neutral", "sad"), sweat=True); return
        if S == "enter":
            court(c, t, tk, bi=None, ak="happy"); q = ease(lt / (d * .6)); person(c, 1960 - 1130 * q, 1015 - abs(math.sin(lt * 7)) * 16 * (q < 1), 1.12, "birbal", t, mood="happy", face=-1, wave_arm=q >= 1); sparkles(c, 1960 - 1130 * q, 560, t, n=8, spread=170); return
        if S == "ask2":
            court(c, t, tk, bi="neutral", m=("smile", "neutral"), bx=800); bubble(c, 620, 235, 210, 160, (455, 500)); crow(c, 590, 320, .85, t, caw=.5 * caw(0)); lbl(c, "?", 735, 215, 120, (1, .35, .5)); return
        if S == "think": court(c, t, tk, m=("neutral", "neutral"), bx=820); think_bubble(c, 970, 300, t); return
        if S == "number":
            court(c, t, tk, bi="happy", ak="neutral", m=("neutral", "neutral"), wave=True, bx=800); q = (lt - d * .3) / .5
            if q > 0: z = pop(q); glow(c, 960, 260, 620, "#ffd23f", .55); c.save(); c.translate(960, 260); c.scale(z, z); lbl(c, LB["number"], 0, 0, 215, maxw=1500); c.restore(); sparkles(c, 960, 260, t, n=14, spread=480)
            return
        if S == "wow":
            court(c, t, tk, bi="happy", ak="neutral", m=("neutral", "neutral"), bx=800); [lbl(c, "!", x, 330 + 20 * math.sin(t * 9 + x), 150, cc) for x, cc in ((570, (1, .9, .3)), (1290, (1, .7, .85)), (1630, (.7, .95, 1)))]; return
        if S in ("more", "less"):
            court(c, t, tk, bi="smile", ak="neutral", bx=800); bubble(c, 1010, 240, 330, 185, (460, 500))
            for i in range(6 if S == "more" else 2):
                q = pop((lt - .2 - i * .16) / .35)
                x, y = ((850 + (i % 3) * 140, 245 + (i // 3) * 115) if S == "more" else (890 + i * 200, 315)); crow(c, x, y, (.48 if S == "more" else .8) * q, t, seed=i, face=-1 if i % 2 else 1)
            return
        if S == "laugh":
            court(c, t, tk, bi="happy", ak="happy", m=("happy", "happy"), wave=True, bx=800)
            for i, (x, y) in enumerate(((560, 330), (1080, 260), (1480, 330))): c.save(); c.translate(x, y); c.rotate(.1 * math.sin(t * 8 + i)); z = 1 + .1 * math.sin(t * 10 + i); c.scale(z, z); lbl(c, LB["haha"], 0, 0, 96, ((1, .9, .3), (1, .7, .85), (.7, .95, 1))[i]); c.restore()
            confetti(c, t, T + .3, 960, 420, seed=k); return
        if S == "clever":
            court(c, t, tk, bi="happy", ak="happy", m=("happy", "happy"), wave=False, bx=800); sparkles(c, 1290, 480, t, n=10, spread=220); hearts(c, 1000, 520, t, n=5); return
        if S == "praise":
            court(c, t, tk, bi="happy", ak="happy", m=("happy", "happy"), bx=1000); q = ease(lt / 1.4); coins(c, 690, 700 - 40 * q, t); sparkles(c, 800, 460, t, n=12, spread=340); confetti(c, t, T + .4, 900, 400, seed=k); return
        if S == "wise": court(c, t, tk, bi="smile", ak="smile", bx=820, wave=True); lamp(c, 1000, 330, 1.9, t); sparkles(c, 1000, 290, t, n=8, spread=160); return
    if scene == "feed":
        bg_bagh(c, t); person(c, 330, 1000, 1.15, "akbar", t, mood="happy", wave_arm=True); person(c, 1500, 1000, 1.12, "birbal", t, mood="happy", face=-1, wave_arm=True); grains(c, 560, 1280, 880, t, n=60)
        for i, (x, y) in enumerate(((600, 850), (770, 890), (940, 850), (1110, 890), (1270, 850))): crow(c, x, y - abs(math.sin(t * 4 + i * 1.3)) * 14, .95, t, face=-1 if i > 2 else 1, mood="happy", seed=i, caw=caw(i))
        crow(c, 1010, 430, .8, t, face=1, fly=1, seed=9, mood="happy"); crow(c, BR[3][0], BR[3][1], .8, t, face=-1, seed=6); hearts(c, 940, 600, t, n=8); confetti(c, t, T + .4, 940, 400, seed=k); return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); glow(c, W / 2, 280, 360, "#ffd76a", .4); crow(c, W / 2 - 20, 410, 1.3, t, mood="happy", caw=caw(0) * .6); text(c, LB["moral"], 440, 120, (1, .9, .3)); text(c, LB["moral_text"], 610, 82); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
    raise ValueError(scene)
