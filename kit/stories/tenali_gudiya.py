# Scenes for "Tenali Raman and the Three Dolls" (तेनालीराम और तीन गुड़ियाँ).
# Scene names: title, arrive, box, dolls, same, riddle, look, measure, ask, time, home, ears,
# tell1, go1, tell2, go2, turn3, go3, explain, best, clap, joy, moral, end.
# Speakers: tenali, raja, seth, none.  Labels: brand, sub, moral, moral_text, word.
# Reusable: doll() (big-eyed cloth doll; path 1/2/3 sends a glowing word ear-to-ear / ear-to-mouth / ear-to-heart),
# heart(), table(), balance() (weighing scale), magnifier().
# The word is a glowing star, never a wire or stick, so children do not copy poking ears.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from kabootar_chuha import hearts
from tenali_chor import tenali, lbl, bg_garden, trunk
from nandi_vishal import villager, ease
from tenali_matka import raja
from birbal_kuan import seth

LN = (.35, .12, .16)

def heart(c, x, y, r, cc="#ff3d6e", a=1.0):
    c.new_path(); c.move_to(x, y + r * .95); c.curve_to(x - r * 1.7, y - r * .1, x - r * .7, y - r * 1.35, x, y - r * .4); c.curve_to(x + r * .7, y - r * 1.35, x + r * 1.7, y - r * .1, x, y + r * .95); c.close_path(); col(c, cc, a); c.fill()

def word(c, x, y, s, t, LB=None):
    glow(c, x, y, 120 * s, "#ff3d9a", .85); r = 54 * s * (1 + .08 * math.sin(t * 8)); c.new_path()
    for i in range(10): a = -math.pi / 2 + i * math.pi / 5 + .15 * math.sin(t * 3); (c.line_to if i else c.move_to)(x + r * (1, .5)[i % 2] * math.cos(a), y + r * (1, .5)[i % 2] * math.sin(a))
    c.close_path(); fill_outline(c, vgrad(c, y - r, y + r, [(0, "#fffbb0"), (1, "#ffb01a")]), line=(.6, .1, .3), lw=max(3, 7 * s))
    if LB: lbl(c, LB, x, y - 82 * s, int(56 * s), (1, 1, .75))

def doll(c, x, y, s, t, path=0, q=0.0, ears=0.0, lit=0.0, seed=0, rot=0.0, LB=None):
    """Standing doll, feet at y, about 420*s tall. q 0..1 moves the word along the path; lit = glowing heart."""
    c.save(); c.translate(x, y); c.rotate(rot + .02 * math.sin(t * 2 + seed)); c.scale(s, s)
    ell(c, 0, 0, 125, 13); c.set_source_rgba(0, 0, 0, .28); c.fill()
    for sg in (-1, 1): ell(c, sg * 34, -8, 30, 13); fill_outline(c, hx("#ffb627"), line=LN, lw=4)
    for sg in (-1, 1):   # arms
        c.save(); c.translate(sg * 48, -206); c.rotate(-sg * .55); rrect(c, -15, 0, 30, 88, 15); fill_outline(c, hx("#ffd23f"), line=LN, lw=4); c.arc(0, 94, 16, 0, TAU); fill_outline(c, hx("#ffc9a0"), line=LN, lw=4); c.restore()
    c.move_to(-46, -142); c.curve_to(-76, -90, -118, -50, -124, -20); c.curve_to(-60, 2, 60, 2, 124, -20); c.curve_to(118, -50, 76, -90, 46, -142); c.close_path()
    fill_outline(c, vgrad(c, -142, 0, [(0, "#ff5da8"), (1, "#c81f86")]), line=LN, lw=5)
    for yy, w, cc in ((-34, 112, "#ffd23f"), (-62, 92, "#3de0ff")):
        c.set_source_rgb(*hx(cc)); c.set_line_width(9); c.move_to(-w, yy); c.curve_to(-w * .5, yy + 17, w * .5, yy + 17, w, yy); c.stroke()
    for i in range(7): col(c, "#ffffff"); c.arc(-72 + i * 24, -84 + 8 * math.sin(math.pi * i / 6), 5, 0, TAU); c.fill()
    c.move_to(-54, -218); c.curve_to(-58, -180, -52, -160, -48, -138); c.line_to(48, -138); c.curve_to(52, -160, 58, -180, 54, -218); c.close_path(); fill_outline(c, vgrad(c, -218, -138, [(0, "#ffe27a"), (1, "#ffb627")]), line=LN, lw=5)
    if lit > 0: glow(c, 0, -176, 150 * lit, "#ff7aa8", .95); glow(c, 0, -176, 70 * lit, "#fff6c2", .9)
    heart(c, 0, -176, 20 + 12 * lit * (1 + .15 * math.sin(t * 6)), "#ff2d5e")
    # plaits, head, hair
    for sg in (-1, 1):
        for j in range(4): ell(c, sg * (88 + 4 * j), -268 + j * 28, 17 - j, 18); fill_outline(c, hx("#4a2418"), line=(.15, .06, .05), lw=3)
        col(c, "#ff3d6e"); c.arc(sg * 101, -160, 12, 0, TAU); c.fill()
    ell(c, 0, -318, 97, 92); fill_outline(c, hx("#4a2418"), line=(.15, .06, .05), lw=4)
    for sg in (-1, 1):
        ell(c, sg * 89, -292, 20, 24); fill_outline(c, hx("#ffc9a0"), line=LN, lw=4)
        col(c, "#ffd23f"); c.arc(sg * 92, -262, 9, 0, TAU); c.fill()
    ell(c, 0, -296, 84, 78); g = cairo.RadialGradient(-25, -325, 8, 0, -296, 90); g.add_color_stop_rgb(0, *hx("#fff0dc")); g.add_color_stop_rgb(1, *hx("#ffbf96")); fill_outline(c, g, line=LN, lw=4)
    c.move_to(-85, -302); c.curve_to(-80, -400, 80, -400, 85, -302); c.curve_to(60, -345, 20, -358, 0, -362); c.curve_to(-20, -358, -60, -345, -85, -302); c.close_path(); col(c, "#4a2418"); c.fill()
    for i in range(5): a = -2.36 + i * .395; col(c, ("#ffffff", "#ff7ac8")[i % 2]); c.arc(90 * math.cos(a), -318 + 86 * math.sin(a), 13, 0, TAU); c.fill(); col(c, "#ffd23f"); c.arc(90 * math.cos(a), -318 + 86 * math.sin(a), 5, 0, TAU); c.fill()
    for sg in (-1, 1): eye(c, sg * 32, -298, 1.05, 0, (int(t * 10 + seed * 13) % 43) in (0, 1), iris="#2a7ad6"); glow(c, sg * 54, -266, 24, "#ff5d7a", .8)
    col(c, "#e01440"); c.arc(0, -338, 7, 0, TAU); c.fill()
    op = math.exp(-((q - .62) / .1) ** 2) if path == 2 else 0
    if op > .1: ell(c, 0, -250, 17, 6 + 15 * op); col(c, "#8a1230"); c.fill()
    else: c.set_source_rgb(*hx("#a8183c")); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.arc(0, -266, 20, .45, math.pi - .45); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    if ears > 0:
        for sg in (-1, 1): star4(c, sg * 94, -294, 38 * ears * (.7 + .3 * math.sin(t * 5 + sg + seed)), 1, "#fff6a0"); glow(c, sg * 94, -294, 70, "#ffe45a", .5 * ears)
    if path and 0 < q < 1.001:
        P = {1: ((-230, -330), (-92, -292), (92, -292), (300, -350)), 2: ((-230, -330), (-92, -292), (0, -250), (215, -215)), 3: ((-230, -330), (-92, -292), (0, -240), (0, -176))}[path]
        u = q * 3; i = min(2, int(u)); f = ease(u - i); px, py = P[i][0] + (P[i + 1][0] - P[i][0]) * f, P[i][1] + (P[i + 1][1] - P[i][1]) * f
        if not (path == 3 and q >= 1):
            for j in range(5): glow(c, px - j * 13 * (1 if path != 3 or i < 2 else 0), py, 34 - j * 4, "#ffe45a", .4)
            word(c, px, py, .62, t, LB if i != 1 else None)
    c.restore()

def table(c, x, y, w, h=150):
    for sg in (-1, 1): rrect(c, x + sg * w * .4 - 18, y + 10, 36, h, 8); fill_outline(c, vgrad(c, y, y + h, [(0, "#c87a3a"), (1, "#7a4420")]), lw=4)
    c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.line_to(x + w / 2 - 20, y + 62)
    for i in range(6): a = x + w / 2 - 20 - (w - 40) * (i + .5) / 6; c.curve_to(a + w / 16, y + 92, a - w / 16, y + 92, a - w / 12 + 3, y + 62)
    c.close_path(); fill_outline(c, vgrad(c, y, y + 90, [(0, "#7a5cff"), (1, "#4a2ac0")]), lw=4)
    rrect(c, x - w / 2 - 12, y - 16, w + 24, 30, 14); fill_outline(c, vgrad(c, y - 16, y + 14, [(0, "#fff0a0"), (1, "#e09a1a")]), lw=4)

def three(c, x, y, s, gap, t, **kw):
    for i in range(3): doll(c, x + (i - 1) * gap, y, s, t, seed=i, **kw)

def magnifier(c, x, y, r):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, cc in ((34, "#5a2a10"), (24, "#d98a4a")): col(c, cc); c.set_line_width(w); c.move_to(x + r * .75, y + r * .75); c.line_to(x + r * 1.6, y + r * 1.6); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.arc(x, y, r, 0, TAU); c.set_source_rgba(.75, .95, 1, .3); c.fill_preserve(); col(c, "#ffd23f"); c.set_line_width(15); c.stroke(); c.arc(x, y, r * .72, 3.5, 4.4); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(8); c.stroke()

def balance(c, x, y, t):
    a = .05 * math.sin(t * 2.2); rrect(c, x - 110, y - 26, 220, 28, 12); fill_outline(c, hx("#e0a02a"), lw=4); rrect(c, x - 13, y - 520, 26, 500, 10); fill_outline(c, vgrad(c, y - 520, y, [(0, "#fff0a0"), (1, "#d9921a")]), lw=4)
    c.save(); c.translate(x, y - 500); c.rotate(a); rrect(c, -270, -12, 540, 24, 12); fill_outline(c, hx("#ffcf3a"), lw=4); c.restore(); c.arc(x, y - 505, 24, 0, TAU); fill_outline(c, hx("#ff3d6e"), lw=4)
    for i, sg in enumerate((-1, 1)):
        px, py = x + sg * 250 * math.cos(a), y - 500 + sg * 250 * math.sin(a); by = py + 400; c.set_source_rgb(*hx("#fff0a0")); c.set_line_width(5)
        for d in (-105, 105): c.move_to(px, py); c.line_to(px + d, by)
        c.stroke(); doll(c, px, by + 4, .72, t, seed=i); c.move_to(px - 118, by); c.curve_to(px - 80, by + 52, px + 80, by + 52, px + 118, by); c.close_path(); fill_outline(c, vgrad(c, by, by + 50, [(0, "#ffe27a"), (1, "#c98312")]), lw=4)

def qmarks(c, t, xs, y=300, size=120):
    for i, x in enumerate(xs): lbl(c, "?", x, y + 18 * math.sin(t * 3 + i), size)

def court(c, t, tk=lambda w: 0, rm="smile", sm="smile", tm="smile", tx=1330, rw=False, tw=False, sw=False, dolls=True, **kw):
    bg_court(c, t); throne(c, 300, 760, t); raja(c, 300, 1000, 1.12, t, talk=tk("raja"), mood=rm, wave=rw)
    if dolls: table(c, 820, 800, 600); three(c, 820, 786, .8, 200, t, **kw)
    if tx: tenali(c, tx, 1000, 1.12, t, talk=tk("tenali"), mood=tm, face=-1, wave=tw)
    seth(c, 1690, 1000, 1.08, t, talk=tk("seth"), mood=sm, face=-1, wave=sw)

def test(c, t, path, q, LB, lit=0.0, tk=0.0, mood="smile", hover=0.0):
    bg_court(c, t); glow(c, 1210, 450, 560, "#fff1b0", .35); villager(c, 0, 1740, 960, .85, t, mood="neutral", face=-1); table(c, 1210, 850, 500); doll(c, 1210, 836, 1.65, t, path, q, lit=lit, LB=LB)
    tenali(c, 500, 1010, 1.4, t, talk=tk, mood=mood, face=1)
    if hover > 0: word(c, 625 + 205 * hover, 440 - 150 * hover + 8 * math.sin(t * 4), .4 + .6 * hover, t, LB)

def draw(c, scene, t, lt, d, speaker, k, R):
    tk = R.tk; LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1)
    if scene == "title":
        bg_court(c, t); glow(c, W / 2, 620, 620, "#fff1b0", .4); tenali(c, 250, 1060, 1.3, t, mood="happy", wave=True); raja(c, 1670, 1060, 1.2, t, mood="happy", face=-1, wave=True); table(c, 960, 930, 980); three(c, 960, 916, 1.35, 320, t)
        sc = max(.02, min(1, lt / .5)); c.save(); c.translate(W / 2, 170); c.scale(sc, sc); c.translate(-W / 2, -170); text(c, R.cfg["title"], 75, 118, (1, .9, .3)); c.restore(); sparkles(c, W / 2, 190, t, n=14, spread=620, seed=5); confetti(c, t, .3, W / 2, 300); return
    if scene == "arrive":
        bg_court(c, t); throne(c, 300, 760, t); raja(c, 300, 1000, 1.12, t, mood="happy", wave=True); tenali(c, 660, 1000, 1.08, t, mood="smile"); q = ease(lt / 2.4); x = 2050 - 560 * q
        seth(c, x, 1000 - 14 * abs(math.sin(lt * 6)) * (q < 1), 1.15, t, mood="happy", face=-1, wave=q >= 1); trunk(c, x - 340, 905, .95); return
    if scene == "box":
        bg_court(c, t); glow(c, 900, 640, 600, "#ffe27a", .6 + .1 * math.sin(t * 3)); trunk(c, 900, 880, 1.9); sparkles(c, 900, 520, t, n=18, spread=420, seed=6); seth(c, 1560, 1000, 1.25, t, mood="happy", face=-1, wave=True); return
    if scene == "dolls":
        bg_court(c, t); glow(c, 960, 500, 700, "#ffe27a", .7); trunk(c, 960, 900, 1.5, open_=1.0)
        for i in range(3):
            q = ease((lt - .3 - i * .35) / .8)
            if q > 0: X = 960 + (i - 1) * 470 * q; doll(c, X, 760 + 120 * q - 320 * math.sin(q * math.pi), .5 + .9 * q, t, seed=i)
        sparkles(c, 960, 330, t, n=16, spread=640, seed=3); confetti(c, t, T + .5, 960, 500, seed=k); return
    if scene == "same":
        bg_court(c, t); table(c, 960, 860, 1480); three(c, 960, 846, 1.55, 480, t); [lbl(c, "=", 720 + 480 * i, 470, 150) for i in range(2)]; sparkles(c, 960, 200, t, n=10, spread=700); return
    if scene == "riddle": court(c, t, tk, sw=True, tx=0); qmarks(c, t, (620, 820, 1020)); return
    if scene == "look":
        bg_court(c, t); table(c, 1180, 860, 1080); x = 820 + 360 * (.5 + .5 * math.sin(lt * 1.3)) * 2; three(c, 1180, 846, 1.3, 360, t); raja(c, 380, 1000, 1.35, t, mood="neutral", face=1, wave=False); magnifier(c, x, 480 + 45 * math.sin(lt * 2.1), 120); qmarks(c, t, (640,), 230, 130); return
    if scene == "measure":
        bg_court(c, t); balance(c, 620, 870, t); villager(c, 0, 170, 980, 1.0, t, mood="sad"); table(c, 1310, 860, 300); doll(c, 1310, 846, 1.15, t, seed=2); villager(c, 2, 1670, 990, 1.1, t, mood="sad", face=-1)
        rrect(c, 1484, 380, 34, 466, 5); fill_outline(c, hx("#ffe94a"), lw=4); c.set_source_rgb(.3, .1, .1); c.set_line_width(4)
        for i in range(15): c.move_to(1484, 405 + i * 30); c.line_to(1502 if i % 2 else 1510, 405 + i * 30); c.stroke()
        qmarks(c, t, (1670,), 250); return
    if scene == "ask": court(c, t, tk, rw=True, sm="happy"); return
    if scene == "time": court(c, t, tk, tw=True, rm="happy"); c.save(); c.translate(1330, 190); glow(c, 0, 0, 150, "#cfe0ff", .9); c.new_path(); c.arc(0, 0, 66, 0, TAU); col(c, "#fff8de"); c.fill(); c.restore(); [star4(c, 1330 + dx, 190 + dy, 22, .6 + .4 * math.sin(t * 4 + dx)) for dx, dy in ((-120, -40), (115, 30), (100, -70))]; return
    if scene == "home":
        bg_garden(c, t, 1); tenali(c, 560, 1000, 1.25, t, mood="neutral"); table(c, 1230, 840, 820); three(c, 1230, 826, 1.0, 265, t); lamp(c, 850, 805, 1.5, t); qmarks(c, t, (560,), 190, 130); return
    if scene == "ears":
        bg_garden(c, t, 1); glow(c, 1230, 500, 620, "#fff1b0", .4); table(c, 1230, 860, 1120); three(c, 1230, 846, 1.3, 370, t, ears=ease(lt / .8)); tenali(c, 380, 1000, 1.3, t, mood="happy", talk=tk("tenali"), wave=True); lbl(c, "!", 380, 150, 150); return
    if scene in ("tell1", "tell2"): test(c, t, 0, 0, LB["word"], tk=.3 + .3 * math.sin(t * 12) if .2 < p < .9 else 0, hover=ease((lt - d * .35) / (d * .45))); return
    if scene in ("go1", "go2"):
        n = int(scene[2]); q = min(.999, max(.001, (lt - .1) / (d * .72))); gone = lt > .1 + d * .72
        test(c, t, 0 if gone else n, q, LB["word"], mood="smile"); return
    if scene == "turn3":
        bg_court(c, t); glow(c, 960, 480, 560, "#fff1b0", .5); raja(c, 260, 1000, 1.05, t, mood="neutral"); tenali(c, 560, 1000, 1.15, t, mood="smile"); table(c, 1000, 860, 440); doll(c, 1000, 846, 1.45, t); villager(c, 2, 1400, 990, 1.0, t, mood="neutral", face=-1); seth(c, 1700, 1000, 1.08, t, mood="smile", face=-1); return
    if scene == "go3":
        q = max(.001, min(1, lt / (d * .6))); lit = ease((lt - d * .58) / .5); test(c, t, 3, q, LB["word"], lit=lit, mood="happy")
        if lit > .5: hearts(c, 1210, 420, t, n=9); sparkles(c, 1210, 300, t, n=10, spread=330)
        return
    if scene in ("explain", "best"):
        bg_court(c, t); table(c, 1230, 860, 1180); u = (t * .42) % 1.15
        if scene == "explain":
            f = 0 if p < .48 else 1; glow(c, 840 + 390 * f, 480, 330, "#fff6a0", .75)
            for i in range(3): doll(c, 840 + 390 * i, 846, 1.3 if i == f else 1.1, t, (1, 2, 0)[i] if i == f else 0, u if u < 1 else 0, seed=i)
        else:
            glow(c, 1620, 480, 400, "#fff6a0", .85); doll(c, 840, 846, 1.0, t, seed=0); doll(c, 1180, 846, 1.0, t, seed=1); doll(c, 1590, 846, 1.5, t, seed=2, lit=1); hearts(c, 1590, 420, t); sparkles(c, 1590, 240, t, n=8, spread=250)
        tenali(c, 380, 1000, 1.3, t, talk=tk("tenali"), mood="happy", wave=True); return
    if scene == "clap": court(c, t, tk, rm="happy", sm="happy", tm="happy", sw=True); confetti(c, t, T + .3, 1400, 420, seed=k); sparkles(c, 1690, 300, t, n=8, spread=220); return
    if scene == "joy":
        bg_court(c, t); j = [18 * abs(math.sin(t * 5 + i)) for i in range(8)]
        villager(c, 0, 130, 980 - j[0], .9, t, wave=True); raja(c, 430, 1000 - j[1], 1.15, t, mood="happy", wave=True); seth(c, 1500, 1000 - j[2], 1.08, t, mood="happy", face=-1, wave=True); villager(c, 1, 1800, 980 - j[3], .9, t, face=-1)
        tenali(c, 1190, 1000 - j[4], 1.15, t, mood="happy", face=-1, wave=True); table(c, 810, 840, 440); [doll(c, 680 + 130 * i, 826 - j[5 + i], .68, t, seed=i, rot=.12 * math.sin(t * 5 + i), lit=float(i == 2)) for i in range(3)]
        confetti(c, t, T + .3, 700, 420, seed=k); confetti(c, t, T + 1.5, 1200, 420, seed=k + 9); return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); tenali(c, 270, 1090, 1.35, t, mood="happy", wave=True); doll(c, 1650, 1000, 1.6, t, lit=1); hearts(c, 1650, 420, t); heart(c, 960, 860, 90 + 8 * math.sin(t * 4)); word(c, 960, 850, .8, t)
        text(c, LB["moral"], 170, 120, (1, .9, .3)); text(c, LB["moral_text"], 350, 82, (1, 1, 1), maxw=950); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
    raise ValueError(scene)
