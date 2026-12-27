# Scenes for "Tenali Raman and the Painted Pot" (तेनालीराम और मटका).
# Scene names: title, court, sing, croak, laugh, angry, home_sad, home_wife, home_ask, home_pot, paint, street,
# enter, who, reveal, obey, frog_pot, king_laugh, sorry, friends, song, moral, end.
# Speakers: tenali, raja, wife, none.
# Reusable: raja() (crowned king), frog() (puffing throat), matka() (clay pot, painted face), tenali_pot() (holds the pot
# in front of the face), note() / notes() (music), haha().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from kabootar_chuha import hearts
from tenali_chor import tenali, wife, lbl, _pos, bg_garden, bed, well
from nandi_vishal import villager, stache, bg_village, ease

ROBES.update(raja="#2f5fe0")
SKIN_LINE = (.4, .2, .15)

# ---------------- characters ----------------
def raja(c, x, y, s, t, talk=0.0, mood="smile", face=1, wave=False):
    yb, hy = _pos(x, y, s, t, True)
    glow(c, x, hy - 60 * s, 230 * s, "#ffd76a", .3)
    person(c, x, y, s, "raja", t, talk=talk, mood=mood, face=face, wave_arm=wave)
    # red silk sash, belt and pearls
    c.set_source_rgb(*hx("#ff3d6e")); c.set_line_width(26 * s); c.move_to(x - 50 * s, yb - 220 * s); c.line_to(x + 80 * s, yb - 40 * s); c.stroke()
    c.set_source_rgb(*hx("#ffd23f")); c.set_line_width(5 * s)
    for o in (-15, 15): c.move_to(x + (o - 50) * s, yb - (220 + o * .6) * s); c.line_to(x + (o + 80) * s, yb - (40 + o * .6) * s); c.stroke()
    col(c, "#ffd23f"); c.rectangle(x - 92 * s, yb - 40 * s, 184 * s, 17 * s); c.fill()
    for i in range(11):
        a = math.pi * (.1 + .08 * i); col(c, "#ffffff" if i % 2 else "#ffe27a"); c.arc(x + 58 * s * math.cos(a), yb - 222 * s + 52 * s * math.sin(a), 7 * s, 0, TAU); c.fill()
    stache(c, x, hy, s * 1.1)
    for sg in (-1, 1): col(c, "#ffd23f"); c.arc(x + sg * 75 * s, hy + 26 * s, 10 * s, 0, TAU); c.fill()
    # tall gold crown
    c.move_to(x - 78 * s, hy - 38 * s); c.curve_to(x - 74 * s, hy - 110 * s, x - 34 * s, hy - 130 * s, x - 24 * s, hy - 178 * s)
    c.line_to(x + 24 * s, hy - 178 * s); c.curve_to(x + 34 * s, hy - 130 * s, x + 74 * s, hy - 110 * s, x + 78 * s, hy - 38 * s)
    c.curve_to(x + 40 * s, hy - 56 * s, x - 40 * s, hy - 56 * s, x - 78 * s, hy - 38 * s); c.close_path()
    fill_outline(c, vgrad(c, hy - 178 * s, hy - 38 * s, [(0, "#fff3a8"), (.5, "#ffcf3a"), (1, "#d9921a")]), line=(.5, .28, .05), lw=4 * s)
    c.set_source_rgba(.65, .38, .05, .7); c.set_line_width(4 * s)
    for dy, w in ((-84, 62), (-128, 36)): c.move_to(x - w * s, hy + dy * s); c.curve_to(x - w * .5 * s, hy + (dy - 14) * s, x + w * .5 * s, hy + (dy - 14) * s, x + w * s, hy + dy * s); c.stroke()
    c.arc(x, hy - 188 * s, 15 * s, 0, TAU); fill_outline(c, hx("#ffd23f"), line=(.5, .28, .05), lw=3 * s)
    for dx, dy, r, cc in ((0, -76, 14, "#ff2d5e"), (-42, -68, 9, "#2fd6a0"), (42, -68, 9, "#2fd6a0"), (0, -116, 9, "#3dd6ff")):
        glow(c, x + dx * s, hy + dy * s, r * 2.2 * s, cc, .6); col(c, cc); c.arc(x + dx * s, hy + dy * s, r * s, 0, TAU); c.fill(); col(c, "#ffffff", .85); c.arc(x + (dx - r * .3) * s, hy + (dy - r * .3) * s, r * .28 * s, 0, TAU); c.fill()

def frog(c, x, y, s, t, croak=0.0, mood="happy", face=1):
    """Sitting frog, ground at y, about 230*s wide and 190*s tall. croak 0..1 blows up the throat."""
    c.save(); c.translate(x, y); c.scale(s * face, s); LN = (.06, .25, .12)
    ell(c, 0, 0, 120, 14); c.set_source_rgba(0, 0, 0, .25); c.fill()
    for sg in (-1, 1):
        ell(c, sg * 78, -38, 42, 38); fill_outline(c, hx("#3fae4a"), line=LN, lw=5)
        ell(c, sg * 92, -7, 40, 11); fill_outline(c, hx("#8fe05a"), line=LN, lw=4)
    ell(c, 0, -72, 92, 72); fill_outline(c, vgrad(c, -144, 0, [(0, "#a8f06a"), (.6, "#5fcf4a"), (1, "#2f9a45")]), line=LN, lw=5)
    ell(c, 0, -42, 60, 40); col(c, "#fbffd0"); c.fill()
    for sg in (-1, 1): c.save(); c.translate(sg * 40, -6); rrect(c, -13, -34, 26, 38, 12); fill_outline(c, hx("#6fd850"), line=LN, lw=4); c.restore()
    for sg in (-1, 1):
        c.arc(sg * 46, -146, 35, 0, TAU); fill_outline(c, hx("#7fe05a"), line=LN, lw=5); eye(c, sg * 46, -148, 1.12, 1, (int(t * 10 + 3) % 37) in (0, 1), iris="#c9780a")
        glow(c, sg * 66, -92, 20, "#ff7a8a", .7)
    if croak > .03:
        r = 22 + 44 * croak; glow(c, 0, -58, r * 1.5, "#fffbd0", .5); ell(c, 0, -56, r * 1.15, r); fill_outline(c, vgrad(c, -56 - r, -56 + r, [(0, "#ffffff"), (1, "#ffe98a")]), line=LN, lw=4)
    c.set_source_rgb(*LN); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-54, -100); c.curve_to(-26, -76, 26, -76, 54, -100); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.restore()

def matka(c, x, y, r, t, paint=1.0):
    """Clay pot, centre (x, y). paint 0..1 = how much of the smiling face is drawn."""
    glow(c, x, y, r * 1.6, "#ffcf7a", .3)
    g = cairo.RadialGradient(x - r * .4, y - r * .45, r * .1, x, y, r * 1.1); g.add_color_stop_rgb(0, *hx("#ffb878")); g.add_color_stop_rgb(.55, *hx("#e07a3c")); g.add_color_stop_rgb(1, *hx("#a84a1f"))
    c.save(); c.translate(x, y); c.scale(1, .93); c.arc(0, 0, r, 0, TAU); c.restore(); fill_outline(c, g, line=(.35, .14, .06), lw=max(3, r * .045))
    rrect(c, x - r * .5, y - r * 1.08, r, r * .26, r * .1); fill_outline(c, vgrad(c, y - r * 1.08, y - r * .82, [(0, "#ffb070"), (1, "#b8562a")]), line=(.35, .14, .06), lw=max(3, r * .045))
    for i in range(9):
        a = math.pi * (1.17 + .0825 * i); col(c, ("#ffffff", "#ffe27a")[i % 2]); c.arc(x + r * .84 * math.cos(a), y + r * .76 * math.sin(a), r * .045, 0, TAU); c.fill()
    if paint <= 0: return
    n = paint * 4
    if n > 0:
        for sg in (-1, 1)[:2 if n > .5 else 1]: eye(c, x + sg * r * .32, y - r * .14, r / 78, 0, False, iris="#1f7a5a")
    if n > 1:
        c.set_source_rgb(*hx("#3a160a")); c.set_line_width(r * .075); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for sg in (-1, 1): c.arc(x + sg * r * .32, y - r * .4, r * .2, math.pi * 1.2, math.pi * 1.8); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
    if n > 2:
        c.arc(x, y + r * .26, r * .36, 0, math.pi); c.close_path(); fill_outline(c, hx("#8a1230"), line=(.25, .05, .05), lw=r * .04)
        c.rectangle(x - r * .27, y + r * .27, r * .54, r * .1); col(c, "#ffffff"); c.fill()
    if n > 3:
        for sg in (-1, 1): c.arc(x + sg * r * .62, y + r * .2, r * .13, 0, TAU); col(c, "#ff4d7d", .85); c.fill()
        stache(c, x, y - r * .02, r / 85)

def tenali_pot(c, x, y, s, t, face=1, talk=0.0, drop=0.0, mood="happy", walk=0.0):
    """Tenali holding the painted pot in front of his face; drop 0..1 lowers it to his chest."""
    y -= walk * 20 * abs(math.sin(t * 6)); yb, hy = _pos(x, y, s, t, True)
    tenali(c, x, y, s, t, mood=mood, talk=talk if drop > .5 else 0, face=face, arms=False)
    r = 102 * s * (1 - .15 * drop); px, py = x + 5 * face * s, hy + 2 * s + 205 * s * drop + talk * 9 * s * (drop < .5)
    matka(c, px, py, r, t)
    robe = ROBES["tenali"]
    for sg in (-1, 1):
        ax, ay, bx, by = x + sg * 72 * s, yb - 188 * s, px + sg * r * .9, py + r * .42; ex, ey = (ax + bx) / 2 + sg * 34 * s, max(ay, by) - 10 * s
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w, src in ((41, (.18, .08, .1)), (34, shade(robe, .92))): c.set_source_rgb(*src); c.set_line_width(w * s); c.move_to(ax, ay); c.curve_to(ex, ey, ex, ey, bx + sg * 6 * s, by + 14 * s); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT); ell(c, bx, by, 20 * s, 18 * s); fill_outline(c, hx(SKIN), line=SKIN_LINE, lw=3 * s)
        for k in range(3): ell(c, bx - sg * (13 + 2 * (k % 2)) * s, by + (k - 1) * 11 * s, 12 * s, 6.5 * s); fill_outline(c, hx(SKIN), line=SKIN_LINE, lw=2 * s)
    return px, py - r * 1.08

# ---------------- effects ----------------
def note(c, x, y, s, cc, a=1.0, k=0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(.15 * math.sin(x / 40)); glow(c, 0, 0, 60, cc, .4 * a); col(c, cc, a); c.set_line_width(8)
    c.save(); c.rotate(-.35); ell(c, 0, 0, 20, 14); c.restore(); c.fill(); c.move_to(17, -4); c.line_to(17, -78)
    if k % 2:
        c.line_to(74, -92); c.line_to(74, -20); c.stroke(); c.save(); c.translate(57, -16); c.rotate(-.35); ell(c, 0, 0, 20, 14); c.restore(); c.fill(); c.set_line_width(15); c.move_to(14, -76); c.line_to(77, -91); c.stroke()
    else: c.curve_to(26, -56, 50, -52, 44, -24); c.stroke()
    c.restore()

def notes(c, x, y, t, dx=420, dy=-260, n=7):
    for i in range(n):
        q = (t * .32 + i / n) % 1; note(c, x + dx * q, y + dy * q + 45 * math.sin(q * 9 + i), .75 + .5 * q, ("#ffd23f", "#ff7ac8", "#7fe8ff", "#a8ff8a")[i % 4], min(1, q * 6) * min(1, (1 - q) * 4), i)

def haha(c, x, y, t, s, size=95):
    c.save(); c.translate(x, y + 12 * math.sin(t * 9)); c.rotate(.06 * math.sin(t * 7)); c.translate(-x, -y); lbl(c, s, x, y, size); c.restore()

def crowd(c, t, mood="smile", xs=(1010, 1190, 1700, 1850)):
    for i, x in enumerate(xs): villager(c, (0, 2, 5, 3)[i % 4], x, 930, .72, t + i, mood=mood, face=-1 if x > 700 else 1)

def court(c, t, mood="smile", talk=0.0, wave=False, cm="smile", xs=(860, 1010, 1650, 1800)):
    bg_court(c, t); throne(c, 430, 760, t); crowd(c, t, cm, xs); raja(c, 430, 1000, 1.2, t, talk=talk, mood=mood, wave=wave)

def home(c, t, h=.9):
    bg_garden(c, t, 0); bed(c, t, h)

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    tk = R.tk; LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1)
    if scene == "title":
        bg_court(c, t); throne(c, W / 2, 760, t); raja(c, 460, 1010, 1.15, t, mood="happy", wave=True); tenali_pot(c, 1440, 1010, 1.2, t, face=-1)
        frog(c, W / 2, 850, 1.25, t, croak=max(0, math.sin(t * 5))); sparkles(c, W / 2, 180, t, n=14, spread=500, seed=5)
        sc = max(.02, min(1, lt / .5)); b = 1 + .12 * math.sin(min(lt, 1) * math.pi * 3) * (1 - min(lt, 1))
        c.save(); c.translate(W / 2, 180); c.scale(sc * b, sc * b); c.translate(-W / 2, -180); text(c, R.cfg["title"], 80, 126, (1, .9, .3)); c.restore(); confetti(c, t, .3, W / 2, 260); return
    if scene == "court": court(c, t, "happy"); tenali(c, 1380, 1000, 1.15, t, mood="happy", face=-1, wave=True); sparkles(c, 1380, 480, t, n=8, spread=240); return
    if scene in ("sing", "croak"):
        court(c, t, "happy", talk=(.4 + .4 * math.sin(t * 7)) if scene == "sing" else 0, wave=True); tenali(c, 1480, 1000, 1.1, t, mood="smile", face=-1); notes(c, 560, 560, t)
        if scene == "croak":
            q = ease(lt / .9); fx = 1960 - 860 * q; cr = max(0, math.sin(t * 6)) * (q >= 1); frog(c, fx, 862 - 190 * abs(math.sin(q * math.pi * 2)), 1.35, t, croak=cr, face=-1)
            if q >= 1: haha(c, 1120, 500, t, LB["croak"], 105)
        return
    if scene == "laugh":
        court(c, t, "neutral", cm="happy"); frog(c, 930, 862, 1.0, t); c.save(); c.translate(0, 8 * math.sin(t * 16)); tenali(c, 1380, 1000, 1.25, t, talk=.35 + .35 * math.sin(t * 14), mood="happy", face=-1); c.restore(); haha(c, 1360, 330, t, LB["haha"], 120); return
    if scene == "angry":
        court(c, t, "angry", talk=tk("raja"), wave=True, cm="neutral"); tenali(c, 1380, 1000, 1.15, t, mood="sad", face=-1)
        yb, hy = _pos(430, 1000, 1.2, t, True)
        for i in range(6): q = (t * .9 + i / 6) % 1; sg = 1 if i % 2 else -1; c.set_source_rgba(1, 1, 1, .75 * (1 - q)); c.arc(430 + sg * (105 + 80 * q), hy - 20 - 60 * q, 12 + 20 * q, 0, TAU); c.fill()
        return
    if scene in ("home_sad", "home_wife", "home_ask"):
        home(c, t); q = ease(lt / 1.8) if scene == "home_sad" else 1
        matka(c, 1620, 800, 92, t, 0); tenali(c, 1900 - 660 * q, 1000 - abs(math.sin(lt * 6)) * 16 * (q < 1), 1.15, t, talk=tk("tenali"), mood="sad" if scene != "home_ask" else "neutral", face=-1)
        wife(c, 740, 1000, 1.1, t, talk=tk("wife"), mood="smile", face=1)
        if scene == "home_ask":
            for i in range(3): lbl(c, "?", 1090 + i * 130, 330 + 20 * math.sin(t * 3 + i), (90, 130, 90)[i])
        return
    if scene == "home_pot":
        home(c, t); glow(c, 1500, 760, 420, "#fff1a8", .6 + .2 * math.sin(t * 4)); matka(c, 1500, 755, 140, t, 0); sparkles(c, 1500, 640, t, n=14, spread=260, seed=4)
        wife(c, 560, 1000, 1.05, t, mood="smile", face=1); tenali(c, 1000, 1000, 1.2, t, mood="happy", face=1, wave=True); lbl(c, "!", 1000, 300, 150); return
    if scene == "paint":
        home(c, t); q = min(1, lt / (d * .75)); X, Y, r = 1080, 600, 235; rrect(c, X - 210, Y + 205, 420, 60, 18); fill_outline(c, vgrad(c, Y + 205, Y + 265, [(0, "#d98a4a"), (1, "#8a4f22")]), lw=5); matka(c, X, Y, r, t, q)
        tenali(c, 560, 1000, 1.2, t, mood="happy", face=1, wave=True); wife(c, 1620, 1000, 1.1, t, mood="happy", face=-1)
        if q < 1:  # brush
            ph = q * 4; bx, by = ((X - 75, Y - 30), (X - 75, Y - 95), (X, Y + 90), (X + 140, Y + 50))[min(3, int(ph))]; bx += 40 * math.sin(t * 7); by += 14 * math.cos(t * 9)
            c.save(); c.translate(bx, by); c.rotate(-2.3); rrect(c, -9, 26, 18, 190, 8); fill_outline(c, vgrad(c, 26, 216, [(0, "#ffd23f"), (1, "#ff7a2e")]), lw=3); c.move_to(-14, 30); c.curve_to(-14, 8, -4, 2, 0, -10); c.curve_to(4, 2, 14, 8, 14, 30); c.close_path(); fill_outline(c, hx("#3a160a"), lw=2); c.restore()
        else: sparkles(c, X, Y - 80, t, n=12, spread=300)
        for i, cc in enumerate(("#ffffff", "#ff4d7d", "#3a160a")): ell(c, 1300 + i * 62, 868, 27, 17); fill_outline(c, hx(cc), lw=3)
        return
    if scene == "street":
        bg_village(c, t); 
        for i, x in enumerate((290, 520, 1450, 1690)): villager(c, i, x, 950, .92, t + i, mood="happy", face=1 if x < 960 else -1, wave=i == 2)
        tenali_pot(c, 700 + 420 * p, 1015, 1.2, t, face=1, walk=1); haha(c, 1560, 330, t, LB["haha"], 80); notes(c, 760 + 420 * p, 330, t, 200, -200, 4); return
    if scene in ("enter", "who"):
        court(c, t, "neutral", talk=tk("raja"), wave=scene == "who", cm="neutral"); q = ease(lt / 1.6) if scene == "enter" else 1; tenali_pot(c, 1980 - 580 * q, 1005, 1.2, t, face=-1, walk=float(q < 1))
        if scene == "enter" and p > .4 or scene == "who":
            for i, x in enumerate((860, 1010, 1650)): lbl(c, "?", x, 480 + 16 * math.sin(t * 4 + i), 90)
        return
    if scene in ("reveal", "obey"): court(c, t, "neutral" if scene == "reveal" else "smile"); tenali_pot(c, 1380, 1005, 1.28, t, face=-1, talk=tk("tenali")); sparkles(c, 1380, 420, t, n=6, spread=260); return
    if scene == "frog_pot":
        court(c, t, "smile", cm="happy"); _, top = tenali_pot(c, 1380, 1005, 1.2, t, face=-1); q = ease((lt - .3) / .9)
        fx, fy = 900 + 480 * q, 862 + (top - 862) * q - 230 * math.sin(q * math.pi); frog(c, fx, fy + 6, .95, t, croak=max(0, math.sin(t * 6)) * (q >= 1), face=1)
        if q >= 1: haha(c, 1000, 330, t, LB["croak"], 105)
        return
    if scene == "king_laugh":
        court(c, t, "happy", talk=.35 + .35 * math.sin(t * 13), wave=True, cm="happy"); _, top = tenali_pot(c, 1380, 1005, 1.2, t, face=-1); frog(c, 1380, top + 6, .95, t, croak=max(0, math.sin(t * 4)))
        haha(c, 760, 250, t, LB["haha"], 130); confetti(c, t, T + .4, 900, 450, seed=k); return
    if scene == "sorry": court(c, t, "smile"); tenali_pot(c, 1380, 1005, 1.2, t, face=-1, talk=tk("tenali"), drop=ease(lt / .7), mood="smile"); frog(c, 960, 862, 1.0, t); return
    if scene == "friends":
        bg_court(c, t); throne(c, 430, 760, t); crowd(c, t, "happy", (250, 90, 1650, 1800)); raja(c, 700, 1000, 1.25, t, talk=tk("raja"), mood="happy", wave=True); tenali(c, 1220, 1000, 1.2, t, mood="happy", face=-1, wave=True); hearts(c, 960, 520, t); sparkles(c, 960, 420, t, n=10, spread=320); return
    if scene == "song":
        bg_court(c, t); throne(c, W / 2, 760, t); crowd(c, t, "happy", (120, 270, 1650, 1800)); m = .4 + .4 * math.sin(t * 7)
        raja(c, 580, 1000, 1.2, t, talk=m, mood="happy", wave=True); tenali(c, 1340, 1000, 1.2, t, talk=.4 + .4 * math.sin(t * 7 + 1.5), mood="happy", face=-1, wave=True); matka(c, W / 2, 765, 105, t); frog(c, W / 2, 658, 1.0, t, croak=max(0, math.sin(t * 7)))
        notes(c, 680, 520, t, 260, -330); notes(c, 1240, 520, t + 1.3, -200, -330); confetti(c, t, T + .4, W / 2, 420, seed=k); return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); tenali(c, 270, 1090, 1.35, t, mood="happy", wave=True); raja(c, 1650, 1090, 1.3, t, mood="happy", face=-1, wave=True); frog(c, 960, 1000, 1.3, t, croak=max(0, math.sin(t * 5)))
        text(c, LB["moral"], 170, 120, (1, .9, .3)); text(c, LB["moral_text"], 350, 82, (1, 1, 1), maxw=950); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
    raise ValueError(scene)
