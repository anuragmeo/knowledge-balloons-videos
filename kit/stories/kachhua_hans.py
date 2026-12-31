# Scenes for the Panchatantra tale "The Chatty Tortoise" (बातूनी कछुआ और दो हंस).
# Scene names: title, lake, chatter, friends, dry, worry, cry, think, idea, warn, promise, takeoff, view, itch, village,
# laugh, cross, open, fall, hay, come, sorry, again, wise, moral, end.  Speakers: gappu (tortoise), heera, moti (swans), log, none.
# Reusable: tortoise() (upright, arm poses, spin, hang from a stick), swan() (standing/swimming), swan_fly() (flying, can hold a stick),
# trio() (both swans carrying the tortoise), bg_high() (sky with scrolling fields far below), haystack().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from kabootar_chuha import cloud, hills, flowers, bush_tree, sky_grad, text_at, hearts
from haathi_khargosh import bg_lake, bg_dry, dust, ease, drop_sweat, rabbit, FAMILY
from bandar_magar import bubble, title_card, splash
from nandi_vishal import bg_village, villager, hut
from neela_siyar import bg_pond, ripples, notes, puddle

GL = (.1, .24, .1); SW = (.2, .2, .42)
ARM = {"down": (.45, .45), "up": (2.5, 2.5), "wave": (.45, 2.5), "offer": (.45, 1.5), "sorry": (-.75, -.75), "think": (.45, 2.9), "hip": (.95, .95)}

# ---------------- characters ----------------
def tortoise(c, x, y, s, t, face=1, talk=0.0, mood="smile", arms="down", seed=0, hang=False, rot=0.0, shadow=True, hop=0.0):
    """Upright tortoise, about 260*s wide and 330*s tall. (x, y) = ground; with hang=True it is the mouth, clamped on a stick."""
    c.save(); bob = 0 if hang else 4 * math.sin(t * 2.4 + seed); y -= 40 * hop * abs(math.sin(t * 6))
    c.translate(x, y)
    if hang: c.rotate(.1 * math.sin(t * 2.6)); c.translate(0, 200 * s)
    if rot: c.translate(0, -150 * s); c.rotate(rot); c.translate(0, 150 * s)
    c.scale(face * s, s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if shadow and not hang and not rot: ell(c, 0, 4, 130, 16); c.set_source_rgba(0, .1, .05, .28); c.fill()
    A, B = "#b4ec6a", "#6cc23f"
    # legs
    for sg in (-1, 1):
        a = (.18 * math.sin(t * 5 + sg) if hang or rot else 0); c.save(); c.translate(sg * 48, -48); c.rotate(-sg * .1 + a); rrect(c, -27, -8, 54, 56 + (14 if hang else 0), 24); fill_outline(c, hx(B), line=GL, lw=5)
        ell(c, 5, 44 + (14 if hang else 0), 34, 16); fill_outline(c, hx(A), line=GL, lw=5); c.restore()
    c.translate(0, -bob)
    # shell behind, with a patterned rim
    ell(c, -18, -122, 128, 112); fill_outline(c, vgrad(c, -234, -10, [(0, "#ffb347"), (.5, "#d9742a"), (1, "#8f4216")]), line=(.3, .13, .05), lw=7)
    for i in range(12): a = math.pi * (.62 + i * .115); c.save(); c.translate(-18 + 108 * math.cos(a), -122 + 93 * math.sin(a)); c.rotate(a); ell(c, 0, 0, 13, 19); c.restore(); fill_outline(c, hx(("#ffe08a", "#ffc24a")[i % 2]), line=(.4, .18, .06), lw=3)
    # belly plate
    ell(c, 10, -112, 92, 92); fill_outline(c, vgrad(c, -200, -20, [(0, "#fff6c0"), (1, "#f5cf74")]), line=(.4, .2, .08), lw=5)
    c.set_source_rgba(.75, .5, .15, .6); c.set_line_width(4)
    for yy, w in ((-142, 80), (-108, 88), (-72, 78)): c.move_to(10 - w, yy); c.curve_to(10 - w * .4, yy + 12, 10 + w * .4, yy + 12, 10 + w, yy); c.stroke()
    c.move_to(10, -196); c.line_to(10, -24); c.stroke()
    # neck and head
    X, Y = 12, -262
    rrect(c, X - 30, -220, 60, 58, 24); fill_outline(c, hx(B), line=GL, lw=5)
    c.move_to(X - 48, -186); c.curve_to(X - 20, -160, X + 20, -160, X + 48, -186); c.set_source_rgb(*hx("#ff4d7d")); c.set_line_width(20); c.stroke()   # red scarf
    g = cairo.RadialGradient(X - 26, Y - 34, 8, X, Y, 96); g.add_color_stop_rgb(0, *hx("#dcff9a")); g.add_color_stop_rgb(1, *hx(B)); ell(c, X, Y, 88, 78); fill_outline(c, g, line=GL, lw=6)
    for dx, dy, r in ((-40, -56, 9), (-10, -66, 11), (24, -62, 8)): col(c, "#4fa030", .6); c.arc(X + dx, Y + dy, r, 0, TAU); c.fill()
    for sg in (-1, 1): glow(c, X + sg * 58, Y + 24, 24, "#ff5d6a", .65)
    bl = (int(t * 10 + seed * 9) % 43) in (0, 1) and mood != "shock"
    for sg in (-1, 1): eye(c, X + 5 + sg * 34, Y - 14, 1.25 if mood != "shock" else 1.45, 1 if mood != "shock" else 0, bl, iris="#7a3a12")
    c.set_source_rgb(*GL); c.set_line_width(7)
    for sg in (-1, 1):
        bx = X + 5 + sg * 34
        if mood == "sad": c.move_to(bx - sg * 16, Y - 60); c.line_to(bx + sg * 14, Y - 48)
        elif mood == "angry": c.move_to(bx - sg * 18, Y - 42); c.line_to(bx + sg * 16, Y - 58)
        else: c.new_sub_path(); c.arc(bx, Y - 38 - (8 if mood == "shock" else 0), 20, math.pi * 1.22, math.pi * 1.78)
        c.stroke()
    m = "#8a1a3a"
    if hang: c.set_source_rgb(*hx(m)); c.set_line_width(6); c.move_to(X - 34, Y + 44); c.curve_to(X - 16, Y + 32, X + 24, Y + 32, X + 42, Y + 44); c.stroke()
    elif talk > .05 or mood in ("happy", "shock"):
        op = max(talk, .5); c.save(); c.translate(X + 5, Y + 28); c.scale(1, .4 + op)
        if mood == "shock": c.arc(0, 14, 22, 0, TAU)
        else: c.arc(0, 0, 30, 0, math.pi); c.close_path()
        c.restore(); fill_outline(c, hx(m), line=GL, lw=4); ell(c, X + 5, Y + 28 + 19 * (.4 + op), 14, 6); col(c, "#ff7a8a"); c.fill()
    elif mood in ("sad", "angry"): c.set_source_rgb(*hx(m)); c.set_line_width(6); c.new_sub_path(); c.arc_negative(X + 5, Y + 54, 20, -.5, -math.pi + .5); c.stroke()
    else: c.set_source_rgb(*hx(m)); c.set_line_width(6); c.new_sub_path(); c.arc(X + 5, Y + 18, 26, .45, math.pi - .45); c.stroke()
    if mood == "sad": q = (t * .8) % 1; col(c, "#6fd0ff", 1 - q * .6); ell(c, X + 54, Y + 14 + 44 * q, 8, 12); c.fill()
    # arms last, in front of the body
    al, ar = ARM[arms]; w = .22 * math.sin(t * 7) if arms in ("wave", "up") else .06 * math.sin(t * 2.4)
    if hang: al = ar = .5; w = .3 * math.sin(t * 4)
    if rot: al = ar = 2.2; w = .5 * math.sin(t * 16)
    for sg, a in ((-1, al), (1, ar)):
        c.save(); c.translate(10 + sg * 82, -168); c.rotate(-sg * (a + w)); rrect(c, -20, -12, 40, 88, 20); fill_outline(c, hx(A), line=GL, lw=5); c.restore()
    c.restore()

def _shead(c, X, Y, t, seed, talk, mood, sc, tilt=0.0, hold=False):
    """Swan head and orange beak; sc = scarf colour (also tints the crest)."""
    c.save(); c.translate(X, Y); c.rotate(tilt)
    c.set_source_rgb(*hx(sc)); c.set_line_width(9)
    for a in (-2.3, -2.0, -1.7): c.move_to(34 * math.cos(a), 34 * math.sin(a)); c.line_to(72 * math.cos(a - .1), 72 * math.sin(a - .1)); c.stroke()
    g = cairo.RadialGradient(-14, -18, 4, 0, 0, 60); g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *hx("#dfe6ff")); ell(c, 0, 0, 54, 50); fill_outline(c, g, line=SW, lw=5)
    op = 0 if hold else max(talk, .45 if mood in ("happy", "shock") else 0) * 20
    c.move_to(36, 6); c.line_to(82, 14 + op); c.curve_to(68, 28 + op, 46, 28 + op * .5, 32, 22); c.close_path(); fill_outline(c, hx("#e86a14"), line=SW, lw=4)
    c.move_to(38, -16); c.curve_to(66, -14, 90, -4, 96, 10); c.curve_to(78, 16, 50, 15, 34, 12); c.close_path(); fill_outline(c, vgrad(c, -16, 16, [(0, "#ffc23d"), (1, "#ff8a1f")]), line=SW, lw=4)
    glow(c, 12, 24, 17, "#ff5d7a", .7); bl = (int(t * 10 + seed * 13) % 41) in (0, 1)
    eye(c, 16, -10, 1.0, 1, bl, iris="#2a4ac8")
    c.set_source_rgb(*SW); c.set_line_width(5)
    if mood == "sad": c.move_to(4, -36); c.line_to(30, -46)
    else: c.new_sub_path(); c.arc(16, -28, 18, math.pi * 1.2, math.pi * 1.75)
    c.stroke(); c.restore()

SC = ("#3a8aff", "#ff5da8")
def swan(c, x, y, s, t, face=1, talk=0.0, mood="smile", seed=0, swim=False, flap=0.0):
    """Standing on the ground at y (or swimming with y = waterline). seed 0 = Heera (blue scarf), 1 = Moti (pink). About 320*s x 400*s."""
    c.save(); c.translate(x, y + (4 * math.sin(t * 2 + seed) if swim else 0)); c.scale(face * s, s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); sc = SC[seed % 2]
    up = 0 if swim else -62; b = 4 * math.sin(t * 2.3 + seed * 2)
    if not swim:
        ell(c, 0, 4, 130, 15); c.set_source_rgba(0, .1, .05, .28); c.fill()
        for lx in (-26, 26):
            for w, src in ((19, SW), (11, hx("#ff9a2f"))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(lx, -72); c.line_to(lx, -6); c.line_to(lx + 32, -4); c.move_to(lx, -6); c.line_to(lx + 22, 6); c.stroke()
    c.save()
    if swim: c.rectangle(-400, -600, 800, 602); c.clip()
    c.translate(0, up)
    def neck(w): c.set_line_width(w); c.move_to(78, -60); c.curve_to(150, -120, 40, -175, 88, -250 + b); c.stroke()
    c.set_source_rgb(*SW); neck(58)
    if flap:  # far wing
        f = math.sin(t * 9) * 60; c.move_to(20, -90); c.curve_to(-20, -200 - f, -60, -260 - f, -150, -270 - f); c.curve_to(-110, -190, -90, -120, -60, -70); c.close_path(); fill_outline(c, hx("#c4cef4"), line=SW, lw=5)
    c.move_to(-170, -128); c.curve_to(-120, -98, -50, -118, 30, -112); c.curve_to(125, -104, 150, -20, 90, 20); c.line_to(-80, 20); c.curve_to(-140, -10, -150, -70, -170, -128); c.close_path(); fill_outline(c, vgrad(c, -125, 20, [(0, "#ffffff"), (1, "#ccd6ff")]), line=SW, lw=5)
    c.set_source_rgb(*hx("#f4f6ff")); neck(47)
    if flap: c.move_to(50, -86); c.curve_to(10, -190 - f, -30, -270 - f, -110, -300 - f); c.curve_to(-90, -200, -80, -110, -50, -50); c.close_path(); fill_outline(c, hx("#eef2ff"), line=SW, lw=5)
    else:
        c.move_to(-140, -102); c.curve_to(-70, -116, 30, -112, 56, -66); c.curve_to(26, -24, -70, -22, -140, -102); c.close_path(); fill_outline(c, vgrad(c, -110, -25, [(0, "#eef2ff"), (1, "#aebcf0")]), line=SW, lw=5)
        c.set_source_rgba(*SW, .45); c.set_line_width(4)
        for q in (0, 1): c.move_to(-95 + q * 24, -82 + q * 8); c.curve_to(-50 + q * 20, -56, -10, -52, 22 - q * 6, -62 + q * 4); c.stroke()
    c.set_source_rgb(*hx(sc)); c.set_line_width(20); c.move_to(48, -178); c.curve_to(66, -164, 88, -164, 104, -176); c.stroke()
    c.restore(); _shead(c, 90, up - 270 + b, t, seed, talk, mood, sc)
    if swim:
        for i in range(2): q = (t * .5 + i / 2 + seed * .2) % 1; c.set_source_rgba(1, 1, 1, .75 * (1 - q)); c.set_line_width(5); ell(c, 0, 2, 120 + 60 * q, 9 + 14 * q); c.stroke()
    c.restore()

def swan_fly(c, x, y, s, t, face=1, talk=0.0, mood="smile", seed=0, hold=False, rot=0.0):
    """Flying swan. (x, y) = body centre, or the beak tip when hold=True. About 500*s long."""
    f = math.sin(t * 6.5 + seed * 1.5); sc = SC[seed % 2]; c.save(); c.translate(x, y); c.scale(face * s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if hold: c.translate(-300, -72)
    c.rotate(rot); hy = 62 if hold else -42; dy = -9 * f
    def wing(dx, src):
        tip = -205 * f - 40; c.move_to(-66 + dx, -20 + dy); c.curve_to(-80 + dx, tip * .7, -120 + dx, tip, -178 + dx, tip * 1.05); c.curve_to(-70 + dx, tip * 1.05, 56 + dx, tip * .5, 74 + dx, -12 + dy); c.close_path(); fill_outline(c, src, line=SW, lw=5)
        c.set_source_rgba(*SW, .35); c.set_line_width(4)
        for q in (.35, .62): c.move_to(-40 + dx + 40 * q, -20 + dy); c.curve_to(-50 + dx, tip * .5, -90 + dx, tip * .8, -150 + dx + 70 * q, tip * (1 - .1 * q)); c.stroke()
    wing(32, hx("#b4c0f0"))
    c.move_to(-115, -16 + dy); c.line_to(-200, -34 + dy); c.line_to(-182, -4 + dy); c.line_to(-196, 24 + dy); c.line_to(-110, 20 + dy); c.close_path(); fill_outline(c, hx("#ffffff"), line=SW, lw=5)
    for k, lx in enumerate((-90, -70)):
        for w, src in ((15, SW), (8, hx("#ff9a2f"))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(lx, 34 + dy); c.line_to(lx - 82, 48 + dy + 8 * k); c.stroke()
    def neck(w): c.set_line_width(w); c.move_to(80, -4 + dy); c.curve_to(140, -20 + dy, 150, hy - 20, 196, hy); c.stroke()
    c.set_source_rgb(*SW); neck(54); ell(c, -15, dy, 128, 54); fill_outline(c, vgrad(c, -54, 54, [(0, "#ffffff"), (1, "#ccd6ff")]), line=SW, lw=5); c.set_source_rgb(*hx("#f4f6ff")); neck(43)
    c.set_source_rgb(*hx(sc)); c.set_line_width(18); mx, my = 142, (hy - 14 + dy) / 2 - 2; c.move_to(mx - 4, my - 22); c.line_to(mx + 4, my + 24); c.stroke()
    wing(0, vgrad(c, -260, 200, [(0, "#ffffff"), (1, "#b4c2f4")])); _shead(c, 205, hy, t, seed, talk, mood, sc, hold=hold); c.restore()

def stick(c, x0, y0, x1, y1, w=17):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ww, src in ((w + 9, (.28, .13, .05)), (w, hx("#c8843a")), (w * .3, hx("#ffd08a"))): c.set_source_rgb(*src); c.set_line_width(ww); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

def trio(c, x, y, s, t, mood="smile", who=True, m=("smile", "smile")):
    """Swans carrying a stick with the tortoise hanging from it; (x, y) = tortoise's mouth. Spans about x-800*s .. x+640*s."""
    y += 10 * math.sin(t * 2.2); c.save(); c.translate(x, y); c.scale(s, s)
    stick(c, 330, -4, 655, -4); swan_fly(c, 640, 0, .92, t, seed=0, hold=True, mood=m[0]); swan_fly(c, -330, 0, .92, t, seed=1, hold=True, mood=m[1])
    if who: tortoise(c, 0, 0, .95, t, mood=mood, hang=True)
    stick(c, -350, -4, 350, -4)
    if who:  # upper lip over the stick
        c.save(); c.rotate(.1 * math.sin(t * 2.6)); rrect(c, -22, -20, 60, 16, 8); fill_outline(c, hx("#8ed850"), line=GL, lw=4); c.restore()
    c.restore()

def haystack(c, x, y, s, squash=0.0):
    c.save(); c.translate(x, y); c.scale(s * (1 + .12 * squash), s * (1 - .22 * squash))
    c.move_to(-330, 0); c.curve_to(-330, -150, -190, -300, 0, -310); c.curve_to(190, -300, 330, -150, 330, 0); c.close_path(); fill_outline(c, vgrad(c, -310, 0, [(0, "#fff08a"), (.5, "#ffcf4a"), (1, "#d9962a")]), line=(.5, .3, .05), lw=6)
    rnd = random.Random(4); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(110):
        a = rnd.uniform(.05, math.pi - .05); r = math.sqrt(rnd.random()) * .93; px, py = 310 * r * math.cos(a), -290 * r * math.sin(a); col(c, ("#fff8b8", "#c8841f", "#ffe26a")[i % 3], .8); c.move_to(px, py); c.line_to(px + rnd.uniform(-26, 26), py + rnd.uniform(12, 30)); c.stroke()
    c.restore()

def straw(c, x, y, q, n=26, seed=3):
    if not 0 < q < 1.8: return
    rnd = random.Random(seed); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n): a = rnd.uniform(-2.8, -.3); v = rnd.uniform(260, 640); px, py = x + math.cos(a) * v * q, y + math.sin(a) * v * q + 420 * q * q; b = i + q * 6; col(c, ("#ffe26a", "#ffc23d", "#fff3a8")[i % 3], max(0, 1 - q / 1.8)); c.move_to(px, py); c.line_to(px + 34 * math.cos(b), py + 34 * math.sin(b)); c.stroke()

# ---------------- backgrounds ----------------
def high_static(c):
    c.set_source(vgrad(c, 0, 800, [(0, "#2f86ff"), (.6, "#8fd8ff"), (1, "#fff0c4")])); c.paint(); glow(c, 1650, 150, 420, "#fff3a8", .55); col(c, "#fff8d0"); c.arc(1650, 150, 70, 0, TAU); c.fill()

FIELD = ("#8fe06a", "#ffd84a", "#5cc874", "#c8ec6a", "#ffb84a", "#6ad8a0")
def bg_high(c, t, scroll=0.0, up=0.0):
    """High in the sky: toy-sized fields, trees, huts and a river far below. scroll moves right to left, up lowers the ground."""
    c.set_source_surface(cached("kh_high", high_static)); c.paint(); g = 700 + up
    for i in range(7): sp = .25 + .1 * (i % 3); cloud(c, (i * 340 - scroll * sp) % 2380 - 200, 110 + (i * 173) % 480, .8 + .25 * (i % 3), .9)
    c.save(); c.translate(0, g); hills(c, -40, ("#a8ecc0", "#8fe0a4")) if up < 300 else None
    for r, (y0, h, w) in enumerate(((0, 60, 210), (60, 80, 290), (140, 260, 400))):
        for i in range(12):
            x = (i * w - scroll * (.4 + .25 * r)) % (12 * w) - w; col(c, FIELD[(i * 2 + r) % 6]); c.move_to(x, y0); c.line_to(x + w + 2, y0); c.line_to(x + w - 40, y0 + h + 1); c.line_to(x - 42, y0 + h + 1); c.close_path(); c.fill()
            c.set_source_rgba(1, 1, 1, .35); c.set_line_width(3)
            for q in (.25, .5, .75): c.move_to(x + w * q, y0); c.line_to(x + w * q - 41, y0 + h); c.stroke()
    ox = -scroll * .65 % 2600 - 300; c.set_source_rgb(*hx("#4ab8ff")); c.set_line_width(56); c.move_to(ox + 260, 0); c.curve_to(ox + 60, 60, ox + 420, 110, ox + 180, 260); c.stroke(); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(6); c.move_to(ox + 262, 0); c.curve_to(ox + 66, 60, ox + 424, 110, ox + 186, 260); c.stroke()
    for i in range(14):
        x = (i * 190 - scroll * .65) % 2660 - 150; y = 70 + (i * 47) % 110
        hut(c, x, y + 20, .26) if i % 4 == 1 else bush_tree(c, x, y, .32 + .06 * (i % 3))
    c.restore(); light_shafts(c, t, (1000, 1400), bottom=900, width=190, slant=-300, rgbh="#fff6c8", a=.1); motes(c, t, 18, seed=33, area=(0, 60, W, 860))

def big_lake(c, t):
    bg_pond(c, t)
    for i in range(8): a = .5 + .5 * math.sin(t * 3 + i * 1.7); star4(c, 640 + i * 145, 790 + (i * 53) % 90, 13 * a + 3, a)

def burst(c, x, y, s, t):
    """Cartoon speech burst for the sound of landing."""
    c.save(); c.translate(x, y); c.rotate(.04 * math.sin(t * 9)); c.scale(s, s)
    for i in range(24): r = 200 if i % 2 else 150; a = i * TAU / 24; (c.line_to if i else c.move_to)(r * 1.35 * math.cos(a), r * .85 * math.sin(a))
    c.close_path(); fill_outline(c, vgrad(c, -170, 170, [(0, "#ff5d8f"), (1, "#ff8a1f")]), line=(1, 1, 1), lw=10); c.restore()

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g_, h_, m_ = R.tk("gappu"), R.tk("heera"), R.tk("moti")
    G = lambda x, y, s, **kw: tortoise(c, x, y, s, t, **{"talk": g_, **kw}); S1 = lambda x, y, s, **kw: swan(c, x, y, s, t, seed=0, **{"talk": h_, **kw}); S2 = lambda x, y, s, **kw: swan(c, x, y, s, t, seed=1, **{"talk": m_, **kw})
    if scene == "title":
        bg_high(c, t, t * 160); trio(c, 1000, 540, .92, t, mood="smile"); title_card(c, t, lt, LB); sparkles(c, 960, 260, t, n=12, spread=620, seed=5); confetti(c, t, .3, 960, 300); return
    if scene == "lake": bg_lake(c, t); G(960, 880, 1.45, mood="happy", arms="wave"); sparkles(c, 960, 520, t, n=9, spread=420, seed=3); return
    if scene == "chatter":
        bg_lake(c, t); G(760, 885, 1.45, talk=.35 + .35 * math.sin(t * 13), mood="happy", arms="up" if int(t * 1.2) % 2 else "offer")
        rabbit(c, 1330, 885, 1.05, t, face=-1, mood="smile", seed=2, cc=FAMILY[1]); rabbit(c, 1600, 885, .95, t, face=-1, mood="sad", seed=4)
        for i in range(5):  # words keep pouring out
            q = (t * .45 + i / 5) % 1; x, y = 900 + 640 * q, 440 - 190 * math.sin(q * 2.4) + 40 * math.sin(i * 2); z = .5 + .5 * q; a = min(1, 5 * q) * min(1, 4 * (1 - q)); rrect(c, x - 90 * z, y - 48 * z, 180 * z, 96 * z, 44 * z); col(c, ("#ff7ac8", "#ffd23f", "#6fe0ff", "#a8f07a", "#ffa85a")[i], a); c.fill(); [(col(c, "#ffffff", a), c.arc(x + j * 42 * z, y, 13 * z, 0, TAU), c.fill()) for j in (-1, 0, 1)]
        return
    if scene == "friends":
        bg_lake(c, t); S1(470, 885, 1.25, mood="happy"); S2(1450, 885, 1.25, face=-1, mood="happy"); G(960, 888, 1.35, mood="happy", arms="up"); hearts(c, 960, 430, t, 8); sparkles(c, 960, 420, t, n=9, spread=520, seed=4); return
    if scene == "dry": bg_dry(c, t); G(640, 885, 1.3, mood="sad"); S1(1050, 870, .95, mood="sad"); S2(1370, 870, .95, mood="sad"); [drop_sweat(c, 760 + 10 * i, 470 + i * 34 + 30 * ((t * .7 + i / 2) % 1), 1 - (t * .7 + i / 2) % 1) for i in range(2)]; return
    if scene == "worry":
        bg_dry(c, t); S1(560, 885, 1.35, mood="smile"); S2(1660, 880, 1.05, face=-1, mood="sad"); G(1310, 888, 1.2, face=-1, mood="sad"); c.save(); c.translate(1020, 330); c.scale(1.25, 1.25); c.translate(-1020, -330); bubble(c, 1020, 330, -1); puddle(c, 1020, 340, 118, 40, t); star4(c, 1080, 290, 20, .5 + .5 * math.sin(t * 4), "#ffd23f"); bush_tree(c, 960, 315, .34); bush_tree(c, 1050, 305, .3); c.restore(); return
    if scene == "cry": bg_dry(c, t); G(960, 888, 1.65, mood="sad", arms="sorry"); S1(430, 880, 1.1, mood="sad"); S2(1490, 880, 1.1, face=-1, mood="sad"); return
    if scene == "think":
        bg_dry(c, t); S1(450, 882, 1.15); S2(1470, 882, 1.15, face=-1); q = ease((lt - d * .55) / .4); G(960, 888, 1.4, mood="happy" if q > .5 else "smile", arms="up" if q > .5 else "think")
        if q > .1: c.save(); c.translate(960, 230); c.scale(q, q); c.translate(-960, -230); glow(c, 960, 230, 230, "#fff6a0", .8); think_bulb(c, 960, 230, t); c.restore(); sparkles(c, 960, 250, t, n=9, spread=220, seed=7)
        else: [text_at(c, "?", 640 + i * 320, 300 + 24 * math.sin(t * 3 + i), 120) for i in range(3)]
        return
    if scene == "idea":
        bg_dry(c, t); G(560, 888, 1.4, mood="happy", arms="offer"); c.save(); c.translate(1240, 400); c.scale(1.05, 1.05); col(c, "#ffffff", .96)
        for x, y, r in ((-420, 300, 16), (-385, 250, 26)): c.arc(x, y, r, 0, TAU); c.fill()
        rrect(c, -430, -260, 880, 470, 110); c.fill(); rrect(c, -405, -235, 830, 420, 95); c.clip(); c.set_source(vgrad(c, -240, 190, [(0, "#8fd8ff"), (1, "#fff0c4")])); c.paint(); cloud(c, -250, -150, .7); cloud(c, 250, 120, .7); trio(c, 40, -20, .52, t); c.restore(); return
    if scene == "warn": bg_dry(c, t); S2(1290, 885, 1.5, face=-1, mood="smile", flap=0); S1(1690, 880, 1.1, face=-1); G(650, 888, 1.4, mood="smile"); text_at(c, "!", 960, 330 + 14 * math.sin(t * 5), 190, (1, .4, .4)); return
    if scene == "promise": bg_dry(c, t); G(900, 888, 1.65, mood="happy", arms="hip" if lt < d * .5 else "up"); S1(380, 882, 1.05); S2(1520, 882, 1.05, face=-1, mood="happy"); sparkles(c, 900, 380, t, n=8, spread=330, seed=2); return
    if scene == "takeoff":
        bg_dry(c, t); e = ease(lt / (d * .9)); trio(c, 760 + 330 * e, 640 - 260 * e, .95, t, m=("happy", "happy")); dust(c, 780, 885, t, 12, 4); sparkles(c, 760 + 330 * e, 420 - 200 * e, t, n=9, spread=520, seed=6); return
    if scene == "view":
        bg_high(c, t, t * 200); trio(c, 1010, 380 + 12 * math.sin(t), .95, t, m=("happy", "happy")); sparkles(c, 960, 330, t, n=9, spread=640, seed=3); return
    if scene == "itch":
        bg_high(c, t, t * 200); trio(c, 860, 430, 1.05, t); x, y = 1330, 640
        c.save(); c.translate(-150, 0); [(col(c, "#ffffff", .95), c.arc(1180 + i * 40, 560 + i * 18, 10 + 7 * i, 0, TAU), c.fill()) for i in range(3)]; rrect(c, x - 60, y - 60, 380, 170, 80); col(c, "#ffffff", .97); c.fill(); [(col(c, ("#ff5d8f", "#ffb21a", "#3aa6ff")[j]), c.arc(x + 50 + j * 80, y + 25 - 18 * abs(math.sin(t * 5 + j)), 22, 0, TAU), c.fill()) for j in range(3)]; c.restore(); return
    if scene in ("village", "laugh"):
        bg_village(c, t); la = scene == "laugh"; trio(c, 760 + 420 * p if not la else 1010 + 60 * p, 235, .56, t, mood="smile" if not la else "angry")
        for i, x in enumerate((190, 480, 770, 1130, 1420, 1720)): j = abs(math.sin(t * 6 + i)) * (34 if la else 10); villager(c, i, x, 960 - j - (i % 2) * 26, .95, t + i, mood="happy", wave=True, face=1 if x < 960 else -1)
        if la: [text_at(c, LB["haha"], x, y + 12 * math.sin(t * 6 + x), 74, cc) for x, y, cc in ((330, 330, (1, .9, .3)), (1600, 390, (1, .75, .9)))]
        else: [text_at(c, "!", x, 440 + 10 * math.sin(t * 6 + x), 110) for x in (330, 1570)]
        return
    if scene == "cross":
        bg_high(c, t, t * 200); trio(c, 900, 400, 1.15, t, mood="angry")
        for i in range(3): q = (t * .8 + i / 3) % 1; [(c.set_source_rgba(1, 1, 1, .9 * (1 - q)), c.arc(900 + sg * (110 + 80 * q), 260 - 70 * q, 14 + 22 * q, 0, TAU), c.fill()) for sg in (-1, 1)]
        return
    if scene == "open":
        t1 = d * .62; q = max(0, lt - t1); bg_high(c, t, t * 200)
        if q <= 0: trio(c, 900, 380, 1.1, t, mood="angry", who=True)
        else: trio(c, 900, 300, 1.0, t, who=False, m=("shock", "shock")); tortoise(c, 900, 720 + 520 * q * q, 1.15, t, mood="shock", arms="up", rot=.001 + q * .8); text_at(c, "!", 1180, 640, 180, (1, .45, .4)) if q < 1.2 else None
        return
    if scene == "fall":
        bg_high(c, t, 300, up=max(0, 320 - 420 * p)); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(16): y = (i * 173 - t * 1500) % 1200 - 100; c.set_source_rgba(1, 1, 1, .6); x = 330 + (i * 311) % 1260; c.move_to(x, y); c.line_to(x, y + 130); c.stroke()
        tortoise(c, 960 + 60 * math.sin(t * 3), 640, 1.35, t, mood="shock", rot=t * 5.5); swan_fly(c, 380, 190, .55, t, seed=1, mood="shock", rot=.35); swan_fly(c, 1560, 170, .55, t, face=-1, seed=0, mood="shock", rot=.35); return
    if scene == "hay":
        bg_village(c, t); t1 = .55; q = lt - t1; sq = math.exp(-4 * q) * math.cos(q * 14) if q > 0 else 0; haystack(c, 960, 890, 1.25, max(-.5, sq))
        if q <= 0: tortoise(c, 960, -100 + 680 * (lt / t1) ** 2, 1.2, t, mood="shock", rot=t * 5)
        else:
            tortoise(c, 960, 610 + 40 * sq, 1.25, t, mood="shock" if q < 1.2 else "happy", arms="up", shadow=False); c.save(); c.rectangle(500, 578, 920, 400); c.clip(); haystack(c, 960, 890, 1.25, max(-.5, sq)); c.restore(); straw(c, 960, 560, q)
            c.save(); z = min(1, q / .2); burst(c, 1480, 330, z, t); c.restore(); text_at(c, LB["dhamm"], 1480, 335, 105) if z >= 1 else None
            [star4(c, 975 + 190 * math.cos(t * 4 + i * TAU / 4), 180 + 30 * math.sin(t * 4 + i * TAU / 4), 26, 1, "#ffd23f") for i in range(4)]
        return
    if scene in ("come", "sorry"):
        bg_village(c, t); haystack(c, 960, 890, 1.0); so = scene == "sorry"; G(960, 888, 1.35, mood="smile" if not so else ("happy" if lt < d * .25 else "smile"), arms="down" if not so else "sorry"); e = ease(lt / .9) if not so else 1
        S1(430 - 500 * (1 - e), 885 - 200 * (1 - e), 1.2, mood="sad" if not so else "smile", flap=1 if e < 1 else 0); S2(1490 + 500 * (1 - e), 885 - 200 * (1 - e), 1.2, face=-1, mood="sad" if not so else "smile", flap=1 if e < 1 else 0)
        if so: hearts(c, 960, 420, t, 6)
        return
    if scene == "again":
        bg_high(c, t, t * 220); trio(c, 780 + 330 * p, 390, .95, t, m=("happy", "happy")); sparkles(c, 960, 300, t, n=12, spread=640, seed=8); [star4(c, 200 + i * 300, 640 + 30 * math.sin(t * 2 + i), 18, .5 + .5 * math.sin(t * 4 + i)) for i in range(6)]; return
    if scene == "wise":
        big_lake(c, t); S1(700, 800, 1.0, swim=True, mood="happy"); S2(1620, 800, 1.0, face=-1, swim=True, mood="happy"); G(1160, 888, 1.4, mood="happy", arms="wave"); confetti(c, t, T + .4, 800, 420, seed=k); confetti(c, t, T + 2.2, 1300, 420, seed=k + 4); hearts(c, 1160, 420, t, 6); return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); tortoise(c, 320, 960, 1.35, t, mood="happy", arms="wave"); swan(c, 1610, 960, 1.25, t, face=-1, mood="happy", seed=1)
        text(c, LB["moral"], 200, 120, (1, .9, .3)); text(c, LB["moral_text"], 400, 70, (1, 1, 1), maxw=940); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
    raise ValueError(scene)

def think_bulb(c, x, y, t):
    c.arc(x, y - 15, 72, 0, TAU); fill_outline(c, vgrad(c, y - 90, y + 60, [(0, "#fffbd0"), (1, "#ffd23f")]), line=(.6, .4, .05), lw=6); rrect(c, x - 32, y + 50, 64, 46, 12); fill_outline(c, hx("#b8c0e0"), line=(.3, .3, .45), lw=5)
    c.set_source_rgb(*hx("#ff8a1f")); c.set_line_width(7); c.move_to(x - 24, y + 48); c.line_to(x - 14, y - 10); c.line_to(x, y + 12); c.line_to(x + 14, y - 10); c.line_to(x + 24, y + 48); c.stroke()
    c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(7): a = math.pi * (1 + i / 6); r = 105 + 8 * math.sin(t * 6); c.set_source_rgb(*hx("#ffe05a")); c.move_to(x + r * math.cos(a), y - 15 + r * math.sin(a)); c.line_to(x + (r + 34) * math.cos(a), y - 15 + (r + 34) * math.sin(a)); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
