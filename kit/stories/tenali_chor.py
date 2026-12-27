# Scenes for "Tenali Raman and the Thieves" (तेनालीराम और चोर).
# Scene names: title, dry, dry_sad, night_hide, night_think, night_loud, thieves_hear, stones, trunk_well,
# thieves_sneak, thieves_plan, pull, flow, peek, tired, morning_trunk, morning_stones, thanks, sorry, bloom, moral, end.
# Speakers: tenali, thief, none.
# Reusable: tenali(), wife(), thief(), well(), trunk(), plant(), bg_garden(night 0..1).
from kbstyle import *

ROBES.setdefault("tenali", "#ff8a1f"); ROBES.setdefault("wife", "#e0287f")
ROBES.setdefault("thief1", "#3f6fd8"); ROBES.setdefault("thief2", "#2fa39a")

def lbl(c, s, x, y, size=58, rgbf=(1, .9, .3), maxw=900):
    im, h = textimg(s, size, rgbf, maxw); c.set_source_surface(im, x - W / 2, y - h / 2); c.paint()

# ---------------- characters (built on person()) ----------------
def _pos(x, y, s, t, bob):
    yb = y - 75 + (math.sin(t * 2.2 + x) * 5 if bob else 0); return yb, yb - 305 * s

def tenali(c, x, y, s, t, talk=0.0, mood="smile", face=1, wave=False, bob=True, arms=True):
    yb, hy = _pos(x, y, s, t, bob)
    # hair knot at the back of the head
    col(c, "#22130c"); ell(c, x - face * 38 * s, hy - 84 * s, 24 * s, 20 * s); c.fill()
    person(c, x, y, s, "tenali", t, talk=talk, mood=mood, face=face, wave_arm=wave, bob=bob, arms=arms)
    # hair cap
    c.move_to(x - 74 * s, hy - 14 * s); c.curve_to(x - 82 * s, hy - 104 * s, x + 82 * s, hy - 104 * s, x + 74 * s, hy - 14 * s)
    c.curve_to(x + 58 * s, hy - 62 * s, x - 58 * s, hy - 62 * s, x - 74 * s, hy - 14 * s); c.close_path()
    fill_outline(c, vgrad(c, hy - 90 * s, hy - 14 * s, [(0, "#4a2c1c"), (1, "#22130c")]), lw=2 * s)
    # moustache
    col(c, "#2a1a10")
    for sg in (-1, 1):
        c.move_to(x, hy + 21 * s); c.curve_to(x + sg * 18 * s, hy + 11 * s, x + sg * 34 * s, hy + 17 * s, x + sg * 44 * s, hy + 8 * s)
        c.curve_to(x + sg * 36 * s, hy + 30 * s, x + sg * 14 * s, hy + 29 * s, x, hy + 27 * s)
    c.fill()
    # cream shawl with a gold border
    c.move_to(x - 62 * s, yb - 218 * s); c.line_to(x - 22 * s, yb - 233 * s); c.line_to(x + 88 * s, yb - 60 * s); c.line_to(x + 92 * s, yb - 8 * s); c.close_path()
    fill_outline(c, vgrad(c, yb - 230 * s, yb, [(0, "#fffbe8"), (1, "#ffe3a0")]), lw=3 * s)
    c.set_source_rgb(*hx("#d6224a")); c.set_line_width(6 * s); c.move_to(x - 26 * s, yb - 226 * s); c.line_to(x + 84 * s, yb - 56 * s); c.stroke()

def wife(c, x, y, s, t, talk=0.0, mood="smile", face=-1, bob=True):
    yb, hy = _pos(x, y, s, t, bob)
    col(c, "#22130c"); c.arc(x, hy - 6 * s, 86 * s, 0, TAU); c.fill(); c.arc(x - face * 70 * s, hy - 40 * s, 40 * s, 0, TAU); c.fill()
    for i in range(7):
        a = i * TAU / 7; col(c, "#ffffff" if i % 2 else "#ffd23f"); c.arc(x - face * 70 * s + 36 * s * math.cos(a), hy - 40 * s + 36 * s * math.sin(a), 9 * s, 0, TAU); c.fill()
    person(c, x, y, s, "wife", t, talk=talk, mood=mood, face=face, bob=bob)
    c.move_to(x - 76 * s, hy + 8 * s); c.curve_to(x - 88 * s, hy - 104 * s, x + 88 * s, hy - 104 * s, x + 76 * s, hy + 8 * s)
    c.curve_to(x + 66 * s, hy - 40 * s, x + 26 * s, hy - 56 * s, x, hy - 64 * s); c.curve_to(x - 26 * s, hy - 56 * s, x - 66 * s, hy - 40 * s, x - 76 * s, hy + 8 * s); c.close_path()
    fill_outline(c, vgrad(c, hy - 90 * s, hy, [(0, "#4a2c1c"), (1, "#22130c")]), lw=2 * s)
    col(c, "#e01440"); c.arc(x + 5 * face * s, hy - 42 * s, 7 * s, 0, TAU); c.fill()
    for sg in (-1, 1): col(c, "#ffd23f"); c.arc(x + sg * 74 * s, hy + 26 * s, 9 * s, 0, TAU); c.fill()
    # sari drape
    c.move_to(x + 62 * s, yb - 218 * s); c.line_to(x + 14 * s, yb - 235 * s); c.line_to(x - 90 * s, yb - 70 * s); c.line_to(x - 96 * s, yb - 6 * s); c.close_path()
    fill_outline(c, vgrad(c, yb - 230 * s, yb, [(0, "#7fe07a"), (1, "#1fa35c")]), lw=3 * s)
    c.set_source_rgb(*hx("#ffd23f")); c.set_line_width(7 * s); c.move_to(x + 16 * s, yb - 228 * s); c.line_to(x - 86 * s, yb - 66 * s); c.stroke()

def thief(c, x, y, s, t, n=1, talk=0.0, mood="smile", face=1, wave=False, bob=True):
    kind = "thief%d" % n; yb, hy = _pos(x, y, s, t, bob)
    person(c, x, y, s, kind, t, talk=talk, mood=mood, face=face, wave_arm=wave, bob=bob)
    # striped shirt
    c.save(); c.move_to(x - 92 * s, yb - 4 * s); c.curve_to(x - 84 * s, yb - 168 * s, x - 58 * s, yb - 226 * s, x, yb - 230 * s)
    c.curve_to(x + 58 * s, yb - 226 * s, x + 84 * s, yb - 168 * s, x + 92 * s, yb - 4 * s); c.close_path(); c.clip()
    col(c, "#fff6e0", .8)
    for k in range(5): c.rectangle(x - 100 * s, yb - 210 * s + k * 46 * s, 200 * s, 17 * s)
    c.fill(); c.restore()
    # mask, then eyes again on top
    rrect(c, x - 73 * s, hy - 36 * s, 146 * s, 52 * s, 24 * s); fill_outline(c, hx("#3a2a5a"), lw=2 * s)
    blink = (int(t * 10 + x) % 41) in (0, 1)
    if blink: c.set_source_rgb(1, 1, 1)
    for dx in (-28, 28):
        if blink: c.set_source_rgb(1, 1, 1); c.set_line_width(4 * s); c.new_path(); c.arc(x + (dx + 5 * face) * s, hy - 12 * s, 13 * s, .3, math.pi - .3); c.stroke()
        else: eye(c, x + (dx + 5 * face) * s, hy - 10 * s, .88 * s, face, False)
    # head scarf
    cc = ("#ff4d6d", "#ffc23d")[n - 1]
    c.move_to(x - 78 * s, hy - 30 * s); c.curve_to(x - 76 * s, hy - 112 * s, x + 76 * s, hy - 112 * s, x + 78 * s, hy - 30 * s); c.curve_to(x + 40 * s, hy - 54 * s, x - 40 * s, hy - 54 * s, x - 78 * s, hy - 30 * s); c.close_path()
    fill_outline(c, hx(cc), lw=3 * s)
    for dy in (-6, 18): c.move_to(x - face * 74 * s, hy - 36 * s); c.line_to(x - face * 118 * s, hy + (dy - 34) * s); c.line_to(x - face * 108 * s, hy + (dy - 10) * s); c.close_path(); fill_outline(c, hx(cc), lw=2 * s)
    col(c, "#ffffff", .9)
    for dx, dy in ((-40, -62), (0, -74), (40, -62), (-20, -84), (20, -84)): c.arc(x + dx * s, hy + dy * s, 5 * s, 0, TAU); c.fill()

# ---------------- props ----------------
def well(c, x, y, t, drop=0.0, bucket=True, turn=0.0):
    """Stone well, base centre (x, y). drop 0 = bucket at the top, 1 = down inside."""
    for sg in (-1, 1): rrect(c, x + sg * 135 - 12, y - 420, 24, 330, 6); fill_outline(c, vgrad(c, y - 420, y - 90, [(0, "#b07a42"), (1, "#7a4a22")]), lw=3)
    col(c, "#1a1038"); ell(c, x, y - 130, 150, 36); c.fill()
    by = y - 270 + drop * 150
    c.set_source_rgb(*hx("#e8c48a")); c.set_line_width(6); c.move_to(x, y - 380); c.line_to(x, by - 40); c.stroke()
    if bucket:
        c.save(); c.rectangle(x - 200, 0, 400, y - 118); c.clip()
        c.set_source_rgb(*hx("#6a7a90")); c.set_line_width(5); c.arc(x, by, 34, math.pi, TAU); c.stroke()
        c.move_to(x - 38, by); c.line_to(x + 38, by); c.line_to(x + 28, by + 62); c.line_to(x - 28, by + 62); c.close_path(); fill_outline(c, vgrad(c, by, by + 62, [(0, "#d3dcea"), (1, "#7f8ea6")]), lw=3)
        col(c, "#5fc8ff"); ell(c, x, by, 36, 9); c.fill(); c.restore()
    rrect(c, x - 150, y - 392, 300, 24, 10); fill_outline(c, hx("#c98f52"), lw=3)
    c.save(); c.translate(x + 158, y - 380); c.rotate(turn); c.set_source_rgb(*hx("#7a4a22")); c.set_line_width(10); c.move_to(0, 0); c.line_to(0, 46); c.line_to(26, 46); c.stroke(); c.restore()
    # front wall
    c.move_to(x - 155, y - 130); c.curve_to(x - 150, y - 84, x + 150, y - 84, x + 155, y - 130); c.line_to(x + 160, y - 14); c.curve_to(x + 130, y + 28, x - 130, y + 28, x - 160, y - 14); c.close_path()
    fill_outline(c, vgrad(c, y - 130, y + 20, [(0, "#d9cfe6"), (1, "#8e7fa8")]), lw=5)
    c.set_source_rgba(.3, .22, .42, .55); c.set_line_width(4)
    for r in range(2): yy = y - 66 + r * 40; c.move_to(x - 157, yy - 14); c.curve_to(x - 130, yy + 22, x + 130, yy + 22, x + 157, yy - 14); c.stroke()
    for r in range(3):
        for i in range(5): xx = x - 120 + i * 58 + (r % 2) * 28; c.move_to(xx, y - 92 + r * 40); c.line_to(xx, y - 58 + r * 40)
    c.stroke()
    # little roof
    c.move_to(x - 195, y - 415); c.line_to(x, y - 520); c.line_to(x + 195, y - 415); c.close_path(); fill_outline(c, vgrad(c, y - 520, y - 415, [(0, "#ff8a5a"), (1, "#c9382b")]), lw=5)
    c.set_source_rgba(1, .85, .6, .6); c.set_line_width(4)
    for k in (-2, -1, 0, 1, 2): c.move_to(x + k * 22, y - 505 + abs(k) * 12); c.line_to(x + k * 72, y - 420); c.stroke()

def rock(c, x, y, r, k=0):
    cc = ("#b9b3c9", "#9a93b0", "#cfc6d6")[k % 3]
    c.move_to(x - r, y); c.curve_to(x - r * 1.05, y - r * .9, x - r * .2, y - r * 1.1, x + r * .3, y - r * .9); c.curve_to(x + r, y - r * .7, x + r * 1.1, y - r * .1, x + r * .9, y); c.close_path()
    fill_outline(c, hx(cc), lw=3); col(c, "#ffffff", .4); ell(c, x - r * .3, y - r * .65, r * .25, r * .14); c.fill()

def trunk(c, x, y, s, open_=0.0, stones=False, wet=False, t=0.0):
    if open_ > 0:
        c.save(); c.translate(x, y - 100 * s); c.scale(1, open_)
        rrect(c, -120 * s, -95 * s, 240 * s, 100 * s, 30 * s); c.restore(); fill_outline(c, hx("#8a3a1a"), lw=4 * s)
        col(c, "#2a120a"); c.rectangle(x - 112 * s, y - 112 * s, 224 * s, 26 * s); c.fill()
    if stones:
        for i, (dx, dy, r) in enumerate(((-72, -92, 36), (-15, -98, 42), (50, -92, 38), (88, -90, 24), (-40, -122, 30), (28, -128, 32))): rock(c, x + dx * s, y + dy * s, r * s, i)
    rrect(c, x - 120 * s, y - 100 * s, 240 * s, 100 * s, 12 * s); fill_outline(c, vgrad(c, y - 100 * s, y, [(0, "#e0813a"), (1, "#8a3f1a")]), lw=4 * s)
    if open_ <= 0:
        c.move_to(x - 122 * s, y - 98 * s); c.curve_to(x - 122 * s, y - 175 * s, x + 122 * s, y - 175 * s, x + 122 * s, y - 98 * s); c.close_path(); fill_outline(c, vgrad(c, y - 160 * s, y - 98 * s, [(0, "#ffa85a"), (1, "#c2642a")]), lw=4 * s)
    for dx in (-88, 72): col(c, "#ffd23f"); c.rectangle(x + dx * s, y - 98 * s, 16 * s, 96 * s); c.fill()
    glow(c, x, y - 80 * s, 40 * s, "#ffe58a", .6); rrect(c, x - 18 * s, y - 104 * s, 36 * s, 42 * s, 8 * s); fill_outline(c, hx("#ffd23f"), lw=3 * s); col(c, "#6a3a10"); c.arc(x, y - 84 * s, 6 * s, 0, TAU); c.fill()
    if wet:
        for i in range(8):
            q = (t * .8 + i / 8) % 1; col(c, "#6fd0ff", 1 - q); ell(c, x + (-110 + i * 31) * s, y - 60 * s + q * 70 * s, 5 * s, 9 * s); c.fill()

def _mix(a, b, q):
    A, B = hx(a), hx(b); return tuple(A[i] + (B[i] - A[i]) * q for i in range(3))

def plant(c, x, y, s, h, t, k=0, fruit=False):
    """h 0 = dry and drooping, 1 = green and in bloom."""
    sway = math.sin(t * 1.4 + x) * 6 * s; droop = (1 - h) * 60 * s; hgt = (105 + 45 * h) * s
    tx, ty = x + sway + droop * .7, y - hgt + droop * .3
    c.set_source_rgb(*_mix("#b08a4a", "#2f9a4c", h)); c.set_line_width(9 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x, y); c.curve_to(x, y - hgt * .6, x + sway * .5, y - hgt * 1.05, tx, ty); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    for i, (q, sg) in enumerate(((.3, -1), (.45, 1), (.65, -1), (.78, 1))):
        lx, ly = x + sway * q * .5, y - hgt * q
        c.save(); c.translate(lx, ly); c.rotate((sg * (-.45 + (1 - h) * 1.2)) if sg > 0 else (.45 - (1 - h) * 1.2)); c.scale(sg, 1)
        c.move_to(0, 0); c.curve_to(18 * s, -22 * s, 48 * s, -18 * s, 60 * s, 0); c.curve_to(46 * s, 14 * s, 16 * s, 12 * s, 0, 0); c.restore()
        fill_outline(c, _mix("#cfa35a", ("#4fc65c", "#38b066")[i % 2], h), line=(.2, .25, .1), lw=2 * s)
    b = max(0, (h - .35) / .65); cc = ["#ff4d8f", "#ffd23f", "#ff7b2e", "#b07bff", "#ffffff"][k % 5]
    if b > 0.02:
        glow(c, tx, ty, 60 * s * b, cc, .35)
        for i in range(6):
            a = i * TAU / 6 + .3; col(c, cc); ell(c, tx + 20 * s * b * math.cos(a), ty + 20 * s * b * math.sin(a), 15 * s * b, 15 * s * b); c.fill()
        col(c, "#ff9a1f" if cc != "#ff7b2e" else "#ffe27a"); c.arc(tx, ty, 13 * s * b, 0, TAU); c.fill()
    else:
        c.set_source_rgb(*hx("#a87838")); ell(c, tx, ty, 11 * s, 15 * s); c.fill()

# ---------------- background ----------------
def house(c, night):
    c.set_source(vgrad(c, 380, 860, [(0, "#fff0c9"), (1, "#ffc98a")])); c.rectangle(0, 400, 400, 450); c.fill_preserve(); c.set_source_rgba(.4, .2, .1, .8); c.set_line_width(5); c.stroke()
    c.move_to(-40, 420); c.line_to(150, 235); c.line_to(455, 420); c.close_path(); fill_outline(c, vgrad(c, 235, 420, [(0, "#ff8a5a"), (1, "#c9382b")]), lw=5)
    c.set_source_rgba(1, .8, .55, .5); c.set_line_width(4)
    for k in range(5): c.move_to(40 + k * 60 - k * 8, 340 + abs(k - 2) * 6); c.line_to(20 + k * 85, 418); c.stroke()
    rrect(c, 30, 580, 120, 272, 14); fill_outline(c, vgrad(c, 580, 850, [(0, "#3da5c9"), (1, "#1f6a8a")]), lw=5); col(c, "#ffd23f"); c.arc(130, 720, 8, 0, TAU); c.fill()
    rrect(c, 200, 500, 170, 170, 12); fill_outline(c, vgrad(c, 500, 670, [(0, "#ffe27a"), (1, "#ffb347")]) if night else vgrad(c, 500, 670, [(0, "#7fc8e8"), (1, "#c9efff")]), lw=9)
    for i in range(6):  # painted border
        for a in range(5): col(c, ["#e0287f", "#1fa35c"][i % 2]); c.arc(40 + i * 65 + 9 * math.cos(a * TAU / 5), 810 + 9 * math.sin(a * TAU / 5), 6, 0, TAU); c.fill()

def tree(c, x, y, s, cols):
    col(c, "#6b4a2b"); c.move_to(x - 18 * s, y); c.line_to(x - 10 * s, y - 200 * s); c.line_to(x + 10 * s, y - 200 * s); c.line_to(x + 18 * s, y); c.fill()
    for dx, dy, r, k in ((0, -230, 110, 0), (-85, -190, 80, 0), (85, -190, 80, 1), (-30, -290, 78, 1), (40, -280, 62, 2)): col(c, cols[k]); c.arc(x + dx * s, y + dy * s, r * s, 0, TAU); c.fill()

def garden_static(night):
    def f(c):
        if night: c.set_source(vgrad(c, 0, 700, [(0, "#141052"), (.6, "#3a2a8e"), (1, "#8a4fae")]))
        else: c.set_source(vgrad(c, 0, 700, [(0, "#3aa6ff"), (.6, "#9fdcff"), (1, "#fff0c4")]))
        c.paint()
        hc = ("#4a3a9a", "#3a3f8e") if night else ("#a8e6a0", "#7fd68a")
        for k, cc in enumerate(hc):
            col(c, cc); c.move_to(0, H)
            for x in range(0, W + 60, 60): c.line_to(x, 560 + k * 60 - 50 * math.sin(x / 290 + k * 2) - 22 * math.sin(x / 110 + k))
            c.line_to(W, H); c.close_path(); c.fill()
        # palace of Vijayanagara far away
        pc = "#6a4aa8" if night else "#f2b98a"; col(c, pc); c.rectangle(720, 480, 260, 90); c.fill()
        for k, (px, ph) in enumerate(((760, 60), (850, 110), (940, 60))):
            for r in range(4): c.rectangle(px - 40 + r * 8, 480 - (r + 1) * ph / 4, 80 - r * 16, ph / 4 + 1); c.fill()
        for wx in (750, 810, 870, 930): col(c, "#ffd76a", .95 if night else .5); rrect(c, wx, 510, 18, 30, 9); c.fill()
        tc = ("#1f5a6a", "#2a7070", "#3a8a80") if night else ("#2f9a5c", "#3fb56c", "#6fd88f")
        for i, (x, s) in enumerate(((560, .8), (1060, .75), (1480, .9), (1800, 1.15))): tree(c, x, 730, s, tc)
        c.set_source(vgrad(c, 700, H, [(0, "#3f8a78"), (1, "#1f4a5a")]) if night else vgrad(c, 700, H, [(0, "#b6e07a"), (1, "#5aae4a")])); c.rectangle(0, 715, W, H - 715); c.fill()
        # garden bed
        col(c, "#5a3a4a" if night else "#b57a45"); rrect(c, 430, 780, 600, 100, 45); c.fill()
        col(c, "#6f4a58" if night else "#cf9560")
        for k in range(3): rrect(c, 455, 792 + k * 30, 550, 12, 6); c.fill()
        house(c, night)
        for i in range(26):
            rnd = random.Random(i + 40); x, y = rnd.uniform(1050, W), rnd.uniform(860, 1060)
            for a in range(5): col(c, ["#ff5d8f", "#ffd23f", "#ffffff"][i % 3], .6 if night else 1); c.arc(x + 8 * math.cos(a * TAU / 5), y + 8 * math.sin(a * TAU / 5), 6, 0, TAU); c.fill()
    return f

def bg_garden(c, t, night=1.0):
    c.set_source_surface(cached("gard_d", garden_static(False))); c.paint()
    if night > 0: c.set_source_surface(cached("gard_n", garden_static(True))); c.paint_with_alpha(min(night, 1))
    if night > .3:
        a = (night - .3) / .7; rnd = random.Random(5)
        for i in range(70):
            x, y, ph = rnd.uniform(0, W), rnd.uniform(0, 400), rnd.uniform(0, TAU); tw = .5 + .5 * math.sin(t * 2.5 + ph)
            if x < 460 and y > 230: continue
            if i % 7 == 0: star4(c, x, y, 9 + 6 * tw, a * tw)
            else: c.set_source_rgba(1, 1, .9, a * (.3 + .7 * tw)); c.arc(x, y, 2.6, 0, TAU); c.fill()
        glow(c, 1680, 170, 260, "#cfe0ff", .5 * a); col(c, "#fff8de", a); c.arc(1680, 170, 78, 0, TAU); c.fill()
        col(c, "#e8dcb8", .6 * a)
        for mx, my, mr in ((1655, 150, 15), (1710, 195, 11), (1700, 140, 8)): c.arc(mx, my, mr, 0, TAU); c.fill()
        glow(c, 285, 585, 260, "#ffcf5a", .4 * a)
        motes(c, t, 26, seed=21, rgbh="#d8ff7a", area=(420, 480, W, 900), up=8)
    else:
        a = 1 - night / .3
        glow(c, 1680, 170, 380, "#fff3a8", .6 * a); col(c, "#fff8d0", a); c.arc(1680, 170, 72, 0, TAU); c.fill()
        light_shafts(c, t, (1100, 1450, 1750), top=0, bottom=900, width=170, slant=-320, rgbh="#fff6c8", a=.12 * a)
        for k, cc in enumerate(("#ff6fa8", "#ffd23f", "#7fd0ff")): butterfly(c, 620 + k * 260 + 90 * math.sin(t * .6 + k), 560 + 50 * math.sin(t * 1.1 + k * 2), t + k, cc)
        motes(c, t, 22, seed=31, area=(0, 100, W, 820))

def bed(c, t, h, water=0.0):
    """Two rows of plants; water 0..1 = how far the stream from the well has reached."""
    for i in range(6): plant(c, 480 + i * 100, 806, .95, h if water <= 0 else max(h, min(1, h + max(0, water - (5 - i) * .1) * .6)), t, i)
    if water > 0:
        x1 = 1130 - 690 * min(water * 1.3, 1)
        c.set_source(vgrad(c, 826, 862, [(0, "#a8ecff"), (1, "#2f8fe8")])); rrect(c, x1, 828, 1130 - x1, 32, 16); c.fill()
        c.set_source_rgba(1, 1, 1, .8); c.set_line_width(4)
        for i in range(9):
            q = (i / 9 + t * .25) % 1; xx = 1120 - q * 690
            if xx > x1 + 20: c.move_to(xx, 843 + 4 * math.sin(xx / 30)); c.line_to(max(xx - 34, x1 + 6), 843 + 4 * math.sin(xx / 30 + 1)); c.stroke()
        if water < .9: sparkles(c, x1, 830, t, n=4, spread=50, seed=3, pal=("#c2f0ff", "#ffffff"))
    for i in range(5): plant(c, 520 + i * 104, 888, .85, h if water <= 0 else max(h, min(1, h + max(0, water - (4 - i) * .12) * .6)), t + 2, i + 2)

def hide_bush(c, x, y, s=1.0):
    for dx, dy, r, cc in ((-110, -60, 80, "#1f6a5a"), (110, -60, 80, "#1f6a5a"), (0, -90, 105, "#2a8068"), (-60, -40, 80, "#33957a"), (65, -40, 85, "#33957a"), (0, -30, 80, "#3fae8c")):
        col(c, cc); c.arc(x + dx * s, y + dy * s, r * s, 0, TAU); c.fill()
    for i in range(14):
        rnd = random.Random(i); col(c, "#7fe0b0", .55); c.save(); c.translate(x + rnd.uniform(-140, 140) * s, y - rnd.uniform(10, 150) * s); c.rotate(rnd.uniform(-1, 1)); ell(c, 0, 0, 15 * s, 7 * s); c.restore(); c.fill()

def splash(c, x, y, q, t):
    if q <= 0 or q >= 1: return
    rnd = random.Random(3); glow(c, x, y, 220, "#bff0ff", .6 * (1 - q))
    for i in range(34):
        a = rnd.uniform(-math.pi * .92, -math.pi * .08); v = rnd.uniform(260, 620); px = x + math.cos(a) * v * q * .6; py = y + math.sin(a) * v * q * 1.1 + 520 * q * q
        col(c, ["#6fd0ff", "#c2f0ff", "#3da5ff"][i % 3], 1 - q); ell(c, px, py, 9, 14); c.fill()

def think(c, x, y, t):  # idea bubble with a trunk in it
    for i, r in enumerate((9, 15, 22)): col(c, "#ffffff", .95); c.arc(x - 110 + i * 26, y + 150 - i * 32, r, 0, TAU); c.fill()
    glow(c, x, y, 260, "#fff6c2", .45); c.new_path()
    for dx, dy, r in ((0, 0, 100), (95, 15, 78), (-95, 15, 78), (50, -55, 76), (-50, -55, 76), (0, 45, 80)): c.new_sub_path(); c.arc(x + dx, y + dy, r, 0, TAU)
    col(c, "#ffffff"); c.fill(); trunk(c, x, y + 72, .85); sparkles(c, x, y - 20, t, n=6, spread=130, seed=4)

# ---------------- scenes ----------------
WX, WY = 1250, 850
def draw(c, scene, t, lt, d, speaker, k, R):
    tk = R.tk; CFG = R.cfg; LB = CFG.get("labels", {}); starts = R.starts; p = min(lt / d, 1); T = starts[k]
    if scene == "title":
        bg_garden(c, t, 1); bed(c, t, 1.0); well(c, WX, WY, t)
        thief(c, 1640, 990, .95, t, 1, face=-1, mood="happy"); thief(c, 1470, 1010, .85, t, 2, face=-1); tenali(c, 1010, 1010, 1.05, t, mood="happy", face=1, wave=True)
        sparkles(c, W / 2, 180, t, n=14, spread=500, seed=5)
        sc = max(.02, min(1, lt / .5)); b = 1 + .12 * math.sin(min(lt, 1) * math.pi * 3) * (1 - min(lt, 1))
        c.save(); c.translate(W / 2, 170); c.scale(sc * b, sc * b); c.translate(-W / 2, -170); text(c, CFG["title"], 70, 130, (1, .9, .3)); c.restore(); confetti(c, t, .3, W / 2, 260); return
    if scene in ("dry", "dry_sad"):
        bg_garden(c, t, 0); well(c, WX, WY, t); bed(c, t, 0.0)
        if scene == "dry_sad" and speaker == "none":
            glow(c, 740, 780, 380, "#ffb347", .25)
            for i in range(4):  # heat shimmer
                c.set_source_rgba(1, .95, .7, .45); c.set_line_width(6); xx = 560 + i * 120; c.move_to(xx, 640)
                for j in range(12): c.line_to(xx + 12 * math.sin(j * .9 + t * 4), 640 - j * 12)
                c.stroke()
        tenali(c, 1560, 1000, 1.15, t, talk=tk("tenali"), mood="smile" if scene == "dry" else "sad", face=-1, wave=scene == "dry")
        if scene == "dry": sparkles(c, 1560, 560, t, n=7, spread=200)
        return
    if scene in ("night_hide", "night_think", "night_loud", "thieves_hear"):
        bg_garden(c, t, 1); well(c, WX, WY, t); bed(c, t, 0.0)
        if scene == "thieves_hear":  # close-up on the thieves
            c.save(); c.translate(960, 640); c.scale(1.45, 1.45); c.translate(-1560, -690)
            thief(c, 1470, 960, .9, t, 1, talk=tk("thief"), mood="happy", face=1); thief(c, 1660, 960, .85, t, 2, talk=tk("thief") * .6, mood="happy", face=-1); hide_bush(c, 1565, 880, 1.05)
            coins(c, 1565, 455, t); c.restore(); return
        up = 30 * abs(math.sin(t * 1.5))
        thief(c, 1650, 960 - up, .8, t, 1, face=-1, bob=False); thief(c, 1780, 965 - 30 + up, .75, t, 2, face=-1, bob=False); hide_bush(c, 1715, 880, 1.15)
        if scene == "night_hide":
            tenali(c, 560, 1000, 1.1, t, mood="neutral", face=1)
            if lt > 1.0: sc = min((lt - 1) / .25, 1); c.save(); c.translate(700, 480); c.scale(sc, sc); c.translate(-700, -480); lbl(c, "!", 700, 480, 150); c.restore()
        elif scene == "night_think": tenali(c, 560, 1000, 1.1, t, mood="happy", face=1); think(c, 830, 380, t)
        else:
            tenali(c, 560, 1000, 1.1, t, talk=tk("tenali"), mood="happy", face=1); wife(c, 900, 1000, 1.02, t, mood="smile" if p < .6 else "happy", face=-1)
            if tk("tenali") > .05:
                for i in range(3): q = (t * 1.2 + i / 3) % 1; c.set_source_rgba(1, .95, .6, .9 * (1 - q)); c.set_line_width(7); c.arc(600, 640, 90 + q * 90, -.7, .1); c.stroke()
        return
    if scene == "stones":
        bg_garden(c, t, 1); bed(c, t, 0.0); well(c, WX + 420, WY, t)
        trunk(c, 960, 885, 1.5, open_=1, stones=p > .5, t=t)
        for i in range(5):  # stones hop into the trunk
            q = (lt * .7 - i * .42)
            if 0 < q < 1: rock(c, 640 + 320 * q, 760 - 330 * math.sin(q * math.pi) + 10 * q, 38, i)
        tenali(c, 560, 1000, 1.12, t, mood="happy", face=1, wave=True); wife(c, 1360, 1000, 1.05, t, mood="happy", face=-1); sparkles(c, 960, 600, t, n=8, spread=200); return
    if scene == "trunk_well":
        bg_garden(c, t, 1); bed(c, t, 0.0); well(c, WX, WY, t, bucket=False)
        q = min(max((lt - .8) / 1.3, 0), 1); tx, ty = 1090 + 160 * q, 700 - 90 * math.sin(q * math.pi) + 20 * q
        if q < 1:
            c.save()
            if q > .55: c.rectangle(0, 0, W, 735); c.clip()
            c.translate(tx, ty + (q > .5) * (q - .5) * 260); c.rotate(q * .5); trunk(c, 0, 0, .75); c.restore()
        splash(c, WX, 720, (lt - 2.0) / 1.3, t); splash(c, WX, 720, (lt - 2.35) / 1.3, t)
        if lt > 2.0: q2 = min((lt - 2) / .25, 1); c.save(); c.translate(WX, 240); c.scale(q2, q2); c.translate(-WX, -240); lbl(c, "छपाक!", WX, 240, 120, (.75, .95, 1)); c.restore()
        tenali(c, 960, 1000, 1.05, t, mood="happy", face=1, wave=True); wife(c, 1560, 1000, 1.0, t, mood="happy", face=-1); return
    if scene in ("thieves_sneak", "thieves_plan", "pull", "flow", "peek", "tired"):
        bg_garden(c, t, 1)
        w = {"flow": .15 + .85 * p, "peek": 1.0, "tired": 1.0, "pull": .12 * p}.get(scene, 0); h = {"peek": .45, "tired": .6}.get(scene, 0.0)
        act = scene in ("pull", "flow", "peek"); dr = .5 + .5 * math.sin(t * 3.2) if act else (0 if scene != "tired" else 1)
        well(c, WX, WY, t, drop=dr, turn=t * 5 if act else 0); bed(c, t, h, water=w)
        if scene == "peek":  # Tenali at the window
            c.save(); rrect(c, 206, 506, 158, 158, 8); c.clip(); glow(c, 285, 585, 160, "#fff1b0", .7); tenali(c, 285, 885, .72, t, mood="happy", face=1); c.restore()
            sparkles(c, 285, 520, t, n=6, spread=130, seed=9)
        if scene == "thieves_sneak":
            e = min(p * 1.4, 1); x1, x2 = 1760 - 260 * e, 1900 - 230 * e; hop = -abs(math.sin(lt * 6)) * 22 * (e < 1)
            c.save(); rrect(c, 206, 506, 158, 158, 8); c.clip(); tenali(c, 245, 855, .55, t, mood="smile"); wife(c, 330, 855, .5, t); c.restore()
            thief(c, x1, 1000 + hop, 1.0, t, 1, face=-1); thief(c, x2, 1000 - hop * .3, .95, t, 2, face=-1, mood="happy"); return
        if scene == "tired":
            thief(c, 1500, 1010 + 6 * math.sin(t * 3), 1.0, t, 1, mood="sad", face=-1, bob=False); thief(c, 1720, 1010 + 6 * math.sin(t * 3 + 1), .95, t, 2, mood="sad", face=-1, bob=False)
            for i in range(6): q = (t * .8 + i / 6) % 1; col(c, "#8fe0ff", 1 - q); ell(c, (1500, 1720)[i % 2] + (-95 if i % 4 < 2 else 95), 560 + q * 110, 8, 13); c.fill()
            return
        if act:
            j = 14 * math.sin(t * 6.4)
            thief(c, 1500, 1000 + j, 1.0, t, 1, mood="happy", face=-1, wave=True, bob=False); thief(c, 1720, 1000 - j, .95, t, 2, mood="smile", face=-1, wave=True, bob=False)
            # water poured out on the garden side of the well
            for i in range(16):
                q = (t * 1.3 + i / 16) % 1; col(c, ["#6fd0ff", "#c2f0ff"][i % 2], .95 - .4 * q); c.arc(1150 - 60 * q, 725 + 120 * q * q, 13 - 4 * q, 0, TAU); c.fill()
            if scene == "pull":
                n = LB["count"][min(int(max(p - .42, 0) / .195), 2)] if p > .42 else None
                if n: lbl(c, n, 760, 420, 130)
            return
        thief(c, 1500, 1000, 1.0, t, 1, talk=tk("thief"), mood="happy", face=-1); thief(c, 1720, 1000, .95, t, 2, mood="happy", face=-1); return
    if scene in ("morning_trunk", "morning_stones", "thanks", "sorry"):
        n = max(0, 1 - p * 1.3) if scene == "morning_trunk" else 0
        bg_garden(c, t, n); well(c, WX, WY, t, bucket=False); bed(c, t, .85 if scene != "morning_trunk" else .65 + .2 * p, water=1)
        op = 1 if scene != "morning_trunk" else (0 if p < .8 else (p - .8) / .2)
        if scene in ("morning_trunk", "morning_stones"):
            e = min(lt / 1.8, 1) if scene == "morning_trunk" else 1
            sad = scene == "morning_stones"
            thief(c, 1290, 1000, 1.05, t, 1, talk=tk("thief"), mood="sad" if sad else "happy", face=1); thief(c, 1790, 1000, 1.0, t, 2, mood="sad" if sad else "happy", face=-1)
            trunk(c, 1250 + 290 * e, 700 - 160 * math.sin(e * math.pi) + 185 * e, .8 + .5 * e, open_=op, stones=op > .3, wet=True, t=t)
            if sad:
                for i in range(3): lbl(c, "?", 1440 + i * 110, 470 + 20 * math.sin(t * 4 + i), 100)
            return
        trunk(c, 1560, 890, .9, open_=1, stones=True, wet=True, t=t)
        thief(c, 1370, 1005, 1.0, t, 1, talk=tk("thief"), mood="sad" if scene == "thanks" else "smile", face=-1); thief(c, 1740, 1005, .95, t, 2, mood="sad" if scene == "thanks" else "smile", face=-1)
        tenali(c, 800, 1000, 1.15, t, talk=tk("tenali"), mood="happy", face=1, wave=scene == "thanks")
        if scene == "thanks": confetti(c, t, T + 1.0, 800, 500, seed=k); sparkles(c, 700, 640, t, n=12, spread=300)
        else: sparkles(c, 1370, 560, t, n=8, spread=250)
        return
    if scene == "bloom":
        bg_garden(c, t, 0); well(c, WX, WY, t); bed(c, t, .6 + .4 * min(lt / 1.5, 1), water=1)
        for i in range(5): plant(c, 1480 + i * 95, 850 - (i % 2) * 20, 1.0, 1, t, i + 1)
        tenali(c, 1150, 1000, 1.05, t, mood="happy", face=-1, wave=True); wife(c, 1390, 1000, 1.0, t, mood="happy", face=-1)
        thief(c, 1620, 1010, .85, t, 1, mood="happy", face=-1, wave=True); thief(c, 1800, 1010, .85, t, 2, mood="happy", face=-1)
        confetti(c, t, T + .4, 800, 520, seed=k); sparkles(c, 760, 620, t, n=16, spread=350, seed=15); return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300)
        tenali(c, 270, 1090, 1.35, t, mood="happy", wave=True); 
        for i in range(4): plant(c, 1540 + i * 95, 1000, 1.7, 1, t, i)
        text(c, LB["moral"], 240, 120, (1, .9, .3)); text(c, LB["moral_text"], 430, 84, (1, 1, 1), maxw=950); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
