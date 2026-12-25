# Scenes for the Akbar-Birbal tale "Birbal and the Well Water" (बीरबल और कुएँ का पानी).
# Scene names: title, farm, dry, deal, sold, draw_up, stop, pay, sad, court_arrive, court_hari, court_order, court_smug,
# court_think, court_birbal, court_ask, court_choice, dream, court_sorry, court_happy, water, share, moral, end.
# Speakers: hari, seth, akbar, birbal, none.
# Reusable: hari() (young farmer), seth() (round rich merchant), bucket(), purse(), bg_farm(grow 0..1), bubble().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from kabootar_chuha import cloud, sky_grad, hills, flowers, bush_tree, hearts
from tenali_chor import lbl, _pos, well, plant, wife
from nandi_vishal import turban, stache, hut, villager, ease
from gubbu_rainbow_sea import rainbow

ROBES.update(hari="#ff9a2e", seth="#8a3fd6")

# ---------------- characters ----------------
def hari(c, x, y, s, t, talk=0.0, mood="smile", face=1, wave=False):
    yb, hy = _pos(x, y, s, t, True); person(c, x, y, s, "hari", t, talk=talk, mood=mood, face=face, wave_arm=wave)
    c.set_source_rgb(*hx("#e8364f")); c.set_line_width(17 * s); c.move_to(x - 54 * s, yb - 222 * s); c.curve_to(x - 20 * s, yb - 172 * s, x + 20 * s, yb - 172 * s, x + 54 * s, yb - 222 * s); c.stroke()
    turban(c, x, hy, s, "#8dff9a", "#1fae5c")
    if mood == "sad": col(c, "#7fd0ff", .9); ell(c, x + 36 * s, hy + 18 * s + (t * 40 % 30) * s, 5 * s, 8 * s); c.fill()

def seth(c, x, y, s, t, talk=0.0, mood="smile", face=1, wave=False, sweat=False):
    """Round merchant: person() widened by a quarter, with pearls, a big moustache and a jewelled turban."""
    yb, hy = _pos(0, y, s, t, True); c.save(); c.translate(x, 0); c.scale(1.24, 1)
    person(c, 0, y, s, "seth", t, talk=talk, mood=mood, face=face, wave_arm=wave)
    col(c, "#ffd23f"); ell(c, 0, yb - 96 * s, 90 * s, 13 * s); c.fill()
    for i in range(11): a = math.pi * (.12 + .076 * i); col(c, "#ffffff" if i % 2 else "#ffe27a"); ell(c, 62 * s * math.cos(a), yb - 218 * s + 62 * s * math.sin(a), 7 * s, 9 * s); c.fill()
    glow(c, 0, yb - 148 * s, 30 * s, "#3dffb0", .6); col(c, "#16c07a"); c.arc(0, yb - 148 * s, 11 * s, 0, TAU); c.fill()
    stache(c, 0, hy, s * 1.15, "#4a2a1a"); turban(c, 0, hy, s, "#ff8ac0", "#e0287f")
    glow(c, 0, hy - 74 * s, 30 * s, "#ffd23f", .7); col(c, "#ffd23f"); ell(c, 0, hy - 74 * s, 10 * s, 13 * s); c.fill(); c.restore()
    if sweat:
        for i in range(6): q = (t * .9 + i / 6) % 1; sg = 1 if i % 2 else -1; col(c, "#7fd8ff", 1 - q); ell(c, x + sg * (84 + 50 * q) * s, hy - (50 - 60 * q) * s - i * 9, 7 * s, 12 * s); c.fill()

# ---------------- props ----------------
def bucket(c, x, y, s, full=True):
    c.set_source_rgb(*hx("#6a7a90")); c.set_line_width(5 * s); c.arc(x, y - 62 * s, 36 * s, math.pi, TAU); c.stroke()
    c.move_to(x - 40 * s, y - 62 * s); c.line_to(x + 40 * s, y - 62 * s); c.line_to(x + 29 * s, y); c.line_to(x - 29 * s, y); c.close_path(); fill_outline(c, vgrad(c, y - 62 * s, y, [(0, "#dfe8f4"), (1, "#7f8ea6")]), lw=3 * s)
    ell(c, x, y - 62 * s, 39 * s, 10 * s); fill_outline(c, hx("#4fc0ff" if full else "#5a6880"), lw=3 * s)

def purse(c, x, y, s, t):
    glow(c, x, y - 40 * s, 120 * s, "#ffd23f", .5)
    c.move_to(x - 18 * s, y - 78 * s); c.curve_to(x - 85 * s, y - 40 * s, x - 65 * s, y, x, y); c.curve_to(x + 65 * s, y, x + 85 * s, y - 40 * s, x + 18 * s, y - 78 * s); c.close_path(); fill_outline(c, vgrad(c, y - 80 * s, y, [(0, "#ff6a5a"), (1, "#b8283f")]), lw=4 * s)
    c.move_to(x - 30 * s, y - 104 * s); c.line_to(x + 30 * s, y - 104 * s); c.line_to(x + 16 * s, y - 76 * s); c.line_to(x - 16 * s, y - 76 * s); c.close_path(); fill_outline(c, hx("#ff8a6a"), lw=3 * s)
    coin(c, x, y - 36 * s, 19 * s); sparkles(c, x, y - 60 * s, t, n=4, spread=80 * s, seed=8)

def coin(c, x, y, r):
    c.arc(x, y, r, 0, TAU); fill_outline(c, vgrad(c, y - r, y + r, [(0, "#fff0a0"), (1, "#e8a51a")]), line=(.55, .35, .05), lw=max(2, r * .1)); c.arc(x, y, r * .62, 0, TAU); c.set_source_rgba(.7, .45, .05, .7); c.set_line_width(max(2, r * .1)); c.stroke()

def bubble(c, x, y, rx, ry, tail):
    glow(c, x, y, rx * 1.35, "#fff6c2", .35)
    for q, r in ((.12, 11), (.4, 17), (.72, 25)): col(c, "#ffffff", .96); c.arc(tail[0] + (x - tail[0]) * q * .8, tail[1] + (y + ry * .8 - tail[1]) * q, r, 0, TAU); c.fill()
    for k in range(12): a = k * TAU / 12; c.new_sub_path(); c.arc(x + rx * .78 * math.cos(a), y + ry * .72 * math.sin(a), ry * .36, 0, TAU)
    col(c, "#ffffff"); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.fill(); ell(c, x, y, rx * .85, ry * .82); c.fill()

def cross(c, x, y, r):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, cc in ((r * .42, "#ffffff"), (r * .26, "#ff2d4e")): c.set_source_rgb(*hx(cc)); c.set_line_width(w); c.move_to(x - r, y - r); c.line_to(x + r, y + r); c.move_to(x + r, y - r); c.line_to(x - r, y + r); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

# ---------------- farm ----------------
def farm_static(c):
    sky_grad(c)
    for cx, cy, s in ((330, 120, 1.0), (820, 190, .7), (1230, 100, .9)): cloud(c, cx, cy, s)
    hills(c, 520, ("#9be8a0", "#6fd07c"))
    for x, y, s in ((40, 700, 1.25), (640, 660, .7), (1120, 665, .75), (1870, 700, 1.3)): bush_tree(c, x, y, s)
    for x, y in ((0, 440), (75, 500), (1840, 470), (1905, 520)): col(c, "#ffb01f"); ell(c, x, y, 13, 18); c.fill()   # mangoes
    hut(c, 330, 705, 1.0)
    c.set_source(vgrad(c, 680, H, [(0, "#a8e67a"), (1, "#3f9a45")])); c.rectangle(0, 700, W, H - 700); c.fill()
    for k in range(3):  # ploughed rows
        y = 745 + k * 62; rrect(c, 60, y - 16, 1010, 46, 22); c.set_source(vgrad(c, y - 16, y + 30, [(0, "#c98a55"), (1, "#8f5530")])); c.fill()
        col(c, "#e0a874", .6); rrect(c, 80, y - 10, 970, 9, 4); c.fill()
    flowers(c, 930, 1070, 34, seed=9); flowers(c, 712, 735, 8, seed=2)

def crop(c, t, grow, water=0.0):
    for r in range(3):
        y = 757 + r * 62
        for i in range(9): plant(c, 110 + i * 112 + (r % 2) * 40, y, .62 + r * .08, min(1, max(0, grow)), t + r, i + r)
        if water > 0:
            x0 = 1070 - 1000 * min(1, water * 1.4 - r * .1)
            if x0 < 1060: rrect(c, x0, y + 6, 1070 - x0, 13, 6); c.set_source(vgrad(c, y + 6, y + 19, [(0, "#b8f0ff"), (1, "#2f8fe8")])); c.fill()

def bg_farm(c, t, grow=0.0, water=0.0):
    c.set_source_surface(cached("bk_farm", farm_static)); c.paint(); crop(c, t, grow, water)
    light_shafts(c, t, (1050, 1400, 1700), top=0, bottom=900, width=170, slant=-340, rgbh="#fff6c8", a=.12)
    for k, cc in enumerate(("#ff6fa8", "#ffd23f", "#7fd0ff")): butterfly(c, 420 + k * 420 + 100 * math.sin(t * .6 + k), 560 + 50 * math.sin(t * 1.1 + k * 2), t + k, cc)
    motes(c, t, 24, seed=31, area=(0, 100, W, 820))

def zoom(c, x, y, z): c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-x, -y)

# ---------------- scenes ----------------
def court(c, t, tk, ak="smile", bi="smile", ha="neutral", se=None, wave=False, sweat=False, hx_=1240):
    bg_court(c, t); throne(c, 380, 760, t)
    person(c, 380, 1000, 1.2, "akbar", t, talk=tk("akbar"), mood=ak); person(c, 740, 1010, 1.05, "birbal", t, talk=tk("birbal"), mood=bi, wave_arm=wave, face=1)
    if ha: hari(c, hx_, 1010, 1.02, t, talk=tk("hari"), mood=ha, face=-1)
    if se: seth(c, 1610, 1010, 1.05, t, talk=tk("seth"), mood=se, face=-1, sweat=sweat)

def draw(c, scene, t, lt, d, speaker, k, R):
    tk = R.tk; LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1)
    if scene == "title":
        bg_farm(c, t, 1, 1); well(c, 960, 850, t, drop=.15 + .1 * math.sin(t * 2), turn=t * 3)
        person(c, 560, 1000, 1.2, "birbal", t, mood="happy", wave_arm=True); hari(c, 1360, 1000, 1.15, t, mood="happy", face=-1, wave=True)
        sparkles(c, W / 2, 200, t, n=14, spread=500, seed=5); sc = max(.02, min(1, lt / .5)); b = 1 + .12 * math.sin(min(lt, 1) * math.pi * 3) * (1 - min(lt, 1))
        c.save(); c.translate(W / 2, 190); c.scale(sc * b, sc * b); c.translate(-W / 2, -190); text(c, R.cfg["title"], 85, 122, (1, .9, .3)); c.restore(); confetti(c, t, .3, W / 2, 260); return
    if scene == "farm": bg_farm(c, t, .45); hari(c, 1330, 1000, 1.2, t, mood="happy", face=-1, wave=True); bucket(c, 1560, 905, 1.2, False); sparkles(c, 1330, 420, t, n=6, spread=220); return
    if scene == "dry":
        c.save(); zoom(c, 760, 620, 1.35); bg_farm(c, t, 0); hari(c, 1180, 1000, .95, t, mood="sad", face=-1); c.restore()
        glow(c, 1650, 60, 500, "#ffb84a", .35); return
    if scene in ("deal", "sold"):
        bg_farm(c, t, 0); well(c, 1240, 850, t, drop=.1); seth(c, 1610, 1000, 1.12, t, mood="happy", face=-1, wave=scene == "deal")
        if scene == "deal": hari(c, 800, 1000, 1.12, t, mood="smile", face=1, wave=True); sparkles(c, 1240, 420, t, n=8, spread=200)
        else:
            q = ease((lt - .5) / 1.6); hari(c, 860, 1000, 1.12, t, mood="happy", face=1, wave=True); purse(c, 960 + 520 * q, 640 - 170 * math.sin(q * math.pi) + 60 * q, 1.25, t)
            if q >= 1: confetti(c, t, T + 2.2, 1480, 560, n=40, seed=3)
        return
    if scene == "draw_up":
        bg_farm(c, t, 0); well(c, 1300, 850, t, drop=.5 + .5 * math.sin(t * 1.5), turn=t * 4); q = ease(lt / 1.8); x = 420 + 560 * q
        hari(c, x, 1000 - abs(math.sin(lt * 7)) * 22 * (q < 1), 1.15, t, mood="happy", face=1, wave=q >= 1); bucket(c, x - 150, 905, 1.15, False); return
    if scene in ("stop", "pay"):
        bg_farm(c, t, 0); well(c, 1010, 850, t, drop=0); hari(c, 620, 1000, 1.12, t, mood="sad" if scene == "pay" else "neutral", face=1); seth(c, 1430, 1000, 1.2, t, talk=tk("seth"), mood="angry", face=-1, wave=True)
        if scene == "stop": cross(c, 1010, 560 + 6 * math.sin(t * 5), 62)
        else:
            for i in range(5): q = (t * .35 + i / 5) % 1; coin(c, 700 + 640 * q, 480 - 190 * math.sin(q * math.pi), 30)
        return
    if scene == "sad":
        bg_farm(c, t, 0); c.set_source_rgba(.2, .15, .5, .22); c.paint(); well(c, 1400, 850, t); hari(c, 780, 1000, 1.25, t, mood="sad", face=1); bucket(c, 1010, 905, 1.2, False)
        for i, x in enumerate((660, 780, 900)): lbl(c, "?", x, 330 - 40 * (i == 1) + 14 * math.sin(t * 2 + i), 120)
        return
    if scene == "dream":
        # Seth imagining all that water
        bg_farm(c, t, 0); well(c, 330, 850, t, drop=.5 + .5 * math.sin(t * 4), turn=t * 8); n = int(3 + 18 * min(1, p * 1.3))
        seth(c, 1130 + 130 * math.sin(t * 2.2), 960 - 260 * ease(p * 1.4), .98, t, mood="sad", face=1 if math.cos(t * 2.2) > 0 else -1, wave=True, sweat=True)
        for i in range(n):
            row = 0 if i < 9 else (1 if i < 15 else 2); j = i - (0, 9, 15)[row]; bucket(c, 620 + j * 125 + row * 95 + (60 if row == 2 else 0) + 3 * math.sin(t * 9 + i), 885 - row * 88, 1.2)
        return
    if scene.startswith("court"):
        if scene == "court_arrive": court(c, t, tk, ha=None); q = ease(lt / 2); hari(c, 1880 - 560 * q, 1010, 1.1, t, mood="sad", face=-1, wave=q >= 1); return
        if scene == "court_hari":
            court(c, t, tk, ha="sad", hx_=1500); bubble(c, 1160, 270, 190, 165, (1390, 520)); c.save(); c.translate(1160, 385); c.scale(.5, .5); well(c, 0, 0, t); c.restore(); cross(c, 1270, 220, 34); return
        if scene == "court_order": court(c, t, tk, ha="neutral", se="neutral"); return
        if scene == "court_smug": court(c, t, tk, ak="neutral", bi="neutral", ha="sad", se="happy"); return
        if scene == "court_think": court(c, t, tk, ak="neutral", bi="smile", ha="neutral", se="smile"); think_bubble(c, 900, 300, t); return
        if scene == "court_birbal": court(c, t, tk, bi="happy", ha="sad", se="happy"); sparkles(c, 740, 520, t, n=6, spread=180); return
        if scene == "court_ask":
            court(c, t, tk, bi="happy", ha="neutral", se="neutral"); bubble(c, 1110, 260, 210, 175, (850, 520)); c.save(); c.translate(1110, 385); c.scale(.52, .52); well(c, 0, 0, t, bucket=False)
            c.save(); c.rectangle(-160, -260, 320, 140); c.clip(); c.set_source(vgrad(c, -180, -100, [(0, "#8fe4ff"), (1, "#2f8fe8")])); ell(c, 0, -132, 138, 30); c.fill(); c.restore(); c.restore(); lbl(c, "?", 1235, 230, 120, (1, .35, .5)); return
        if scene == "court_choice":
            court(c, t, tk, bi="happy", ha="happy", se="sad", sweat=True); a = ease(lt / .6); b = ease((lt - d * .5) / .5)
            for x, q, i in ((960, a, 0), (1330, b, 1)):
                if q <= 0: continue
                c.save(); c.translate(x, 250); c.scale(max(q, .02), max(q, .02)); glow(c, 0, 0, 230, "#fff6c2", .4); rrect(c, -160, -135, 320, 270, 50); fill_outline(c, vgrad(c, -135, 135, [(0, "#ffffff"), (1, "#ffe9c0")]), line=(.95, .6, .1), lw=8)
                if i == 0:
                    for j, (dx, dy) in enumerate(((-55, 40), (0, 50), (55, 40), (-28, -10), (28, -10), (0, -60))): coin(c, dx, dy, 38)
                else:
                    for dx, dy in ((-75, 100), (75, 100), (0, 100), (-38, 12), (38, 12)): bucket(c, dx, dy, .9)
                c.restore()
            return
        if scene == "court_sorry": court(c, t, tk, ak="smile", bi="happy", ha="happy", se="sad"); hearts(c, 1430, 520, t, n=6); return
        if scene == "court_happy": court(c, t, tk, ak="happy", bi="happy", ha="happy", se="smile", wave=True); sparkles(c, 700, 480, t, n=12, spread=340); confetti(c, t, T + .2, 700, 400, seed=k); return
    if scene == "water":
        bg_farm(c, t, p * 1.35, p * 1.3); well(c, 1240, 850, t, drop=.5 + .5 * math.sin(t * 2), turn=t * 4); hari(c, 1560, 1000, 1.15, t, mood="happy", face=-1, wave=True); sparkles(c, 560, 640, t, n=12, spread=440); rainbow(c, 700, 640, 460, 17, .45 * ease(p * 1.5 - .4)); return
    if scene == "share":
        bg_farm(c, t, 1, 1); well(c, 960, 850, t, drop=.5 + .5 * math.sin(t * 2), turn=t * 4)
        villager(c, 1, 210, 1000, .95, t); villager(c, 0, 440, 1010, .95, t, wave=True); hari(c, 700, 1005, 1.05, t, mood="happy", wave=True); seth(c, 1280, 1005, 1.05, t, mood="happy", face=-1, wave=True); villager(c, 2, 1540, 1010, .95, t, face=-1); wife(c, 1740, 1000, .95, t, mood="happy", face=-1)
        for x in (575, 1120, 1645): bucket(c, x, 900, .95)
        hearts(c, 960, 420, t, n=8); confetti(c, t, T + .3, 960, 350, seed=k); return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); c.save(); c.translate(W / 2, 400); c.scale(.62, .62); glow(c, 0, -240, 420, "#ffd76a", .4); well(c, 0, 0, t); c.restore()
        text(c, LB["moral"], 440, 120, (1, .9, .3)); text(c, LB["moral_text"], 610, 82); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
    raise ValueError(scene)
