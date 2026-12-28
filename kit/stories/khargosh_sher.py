# Scenes for the Jataka tale "The Timid Rabbit" (डरपोक खरगोश - क्या आसमान गिर रहा है?).
# Scene names: title, forest, nap, wonder, thud, run, run_rabbits, run_monkey, run_deer, run_elephant, stampede,
# lion_see, lion_stop, ask_ele, ask_chain, ask_chintu, kind, ride, find, another, laugh, tell, party, moral, end.
# Speakers: chintu (rabbit), sher (lion king), hathi, hiran, bandar, none.
# Reusable: lion() (big mane, crown, roar, rider), deer() (spots, antlers, gallop), bel_fruit(), palm_leaf(),
# falling_sky() (thought picture), backgrounds bg_bel() (wood-apple tree), bg_run() (scrolling forest), bg_rock() (lion's rock).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from kabootar_chuha import cloud, hills, flowers, bush_tree, sky_grad, text_at, hearts
from haathi_khargosh import elephant, rabbit, dust, ease, palm, drop_sweat, FAMILY
from bandar_magar import monkey, bubble

LN = (.32, .14, .05)

# ---------------- characters ----------------
def shadow(c, r):
    c.save(); c.scale(1, .16); g = cairo.RadialGradient(0, 0, 0, 0, 0, r); g.add_color_stop_rgba(0, 0, 0, .1, .4); g.add_color_stop_rgba(1, 0, 0, .1, 0); c.set_source(g); c.arc(0, 0, r, 0, TAU); c.fill(); c.restore()

def lion(c, x, y, s, t, face=1, talk=0.0, mood="smile", walk=0.0, seed=0, rider=None):
    """x, y = ground point under the body. About 430*s wide and 470*s tall. rider() is drawn on the back (origin = seat)."""
    bob = 4 * math.sin(t * 2.2 + seed) + abs(math.sin(t * 5 + seed)) * 10 * walk; A, B, M = "#ffcf6a", "#f0a030", "#fff0cc"
    c.save(); c.translate(x, y); c.scale(face * s, s); shadow(c, 250); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def leg(lx, far, ph):
        dx = 28 * math.sin(t * 5 + seed + ph) * walk; up = max(0, math.cos(t * 5 + seed + ph)) * 16 * walk
        rrect(c, lx + dx - 32, -165 - up, 64, 165, 26); fill_outline(c, shade(B, .8) if far else hx(A), line=LN, lw=5); ell(c, lx + dx + 10, -14 - up, 42, 18); fill_outline(c, shade(B, .85) if far else hx(M), line=LN, lw=5)
    leg(-95, True, math.pi); leg(90, True, 0)
    c.translate(0, -bob); w = 26 * math.sin(t * 2.4 + seed)  # tail with a tuft
    for lw, src in ((27, LN), (18, hx(B))): c.set_source_rgb(*src); c.set_line_width(lw); c.move_to(-170, -210); c.curve_to(-270, -200, -290 + w, -290, -262 + w, -350); c.stroke()
    c.save(); c.translate(-262 + w, -362); c.rotate(.2); ell(c, 0, 0, 30, 40); c.restore(); fill_outline(c, hx("#b8501a"), line=LN, lw=5)
    c.translate(0, bob); leg(-145, False, 0); leg(45, False, math.pi); c.translate(0, -bob)
    ell(c, -45, -205, 170, 100); fill_outline(c, vgrad(c, -305, -105, [(0, "#ffe08a"), (.5, A), (1, B)]), line=LN, lw=5)
    if rider: c.save(); c.translate(-95, -290); rider(); c.restore()
    X, Y = 130, -290  # mane: two rings of locks, then the face
    for r, rr, n, cc in ((128, 46, 15, "#b8501a"), (102, 44, 13, "#e8752a")):
        for i in range(n):
            a = i * TAU / n + .03 * math.sin(t * 2 + i) + r; c.arc(X + r * math.cos(a), Y + r * math.sin(a), rr, 0, TAU); fill_outline(c, hx(cc), line=LN, lw=5)
        c.arc(X, Y, r, 0, TAU); col(c, cc); c.fill()
    for sg in (-1, 1): c.arc(X + sg * 78, Y - 78, 30, 0, TAU); fill_outline(c, hx(A), line=LN, lw=5); c.arc(X + sg * 78, Y - 76, 16, 0, TAU); col(c, "#ff9f8a"); c.fill()
    g = cairo.RadialGradient(X - 28, Y - 35, 8, X, Y, 105); g.add_color_stop_rgb(0, *hx("#ffe9a8")); g.add_color_stop_rgb(1, *hx(A)); ell(c, X, Y, 100, 94); fill_outline(c, g, line=LN, lw=5)
    for sg in (-1, 1): glow(c, X + sg * 66, Y + 24, 28, "#ff5d6a", .6)
    op = max(talk, .4 if mood == "happy" else 0)
    if op > .05: c.save(); c.translate(X + 4, Y + 48); c.scale(1, .35 + op); c.arc(0, 0, 32, 0, math.pi); c.close_path(); c.restore(); fill_outline(c, hx("#8a1a3a"), line=LN, lw=4); ell(c, X + 4, Y + 48 + 24 * (.35 + op), 17, 7); col(c, "#ff7a8a"); c.fill()
    for sg in (-1, 1): ell(c, X + 4 + sg * 25, Y + 36, 31, 24); col(c, M); c.fill()
    c.set_source_rgb(*LN); c.set_line_width(5)
    for sg in (-1, 1): c.new_sub_path(); c.arc(X + 4 + sg * 19, Y + 40, 19, .15, math.pi - .15); c.stroke()
    c.set_line_width(3)
    for sg in (-1, 1):
        for k in (-1, 0, 1): c.move_to(X + 4 + sg * 40, Y + 36 + k * 7); c.line_to(X + 4 + sg * 92, Y + 32 + k * 15); c.stroke()
    c.move_to(X - 16, Y + 8); c.curve_to(X - 8, Y + 2, X + 16, Y + 2, X + 24, Y + 8); c.curve_to(X + 18, Y + 26, X - 10, Y + 26, X - 16, Y + 8); c.close_path(); fill_outline(c, hx("#8a3a2a"), line=LN, lw=3)
    blink = (int(t * 10 + seed * 9) % 43) in (0, 1)
    for sg in (-1, 1): eye(c, X + 4 + sg * 38, Y - 20, 1.12, 1, blink, iris="#3a7a2a")
    c.set_source_rgb(*hx("#8a3a14")); c.set_line_width(8)
    for sg in (-1, 1): c.new_sub_path(); c.arc(X + 4 + sg * 38, Y - 46, 22, math.pi * 1.22, math.pi * 1.78); c.stroke()
    cy = Y - 104; c.move_to(X - 60, cy + 16)  # crown
    for px, py in ((-68, -46), (-32, -14), (0, -68), (32, -14), (68, -46), (60, 16)): c.line_to(X + px, cy + py)
    c.close_path(); fill_outline(c, vgrad(c, cy - 66, cy + 16, [(0, "#fff3a0"), (1, "#f2a516")]), line=(.55, .32, .05), lw=5)
    for px, py, jc in ((-68, -46, "#3dd6ff"), (0, -68, "#ff2d5e"), (68, -46, "#3dd6ff"), (0, -2, "#ff2d5e")): col(c, jc); c.arc(X + px, cy + py, 11, 0, TAU); c.fill()
    c.restore()

def deer(c, x, y, s, t, face=1, talk=0.0, mood="smile", walk=0.0, seed=0):
    """x, y = ground point. About 330*s wide and 430*s tall with antlers."""
    bob = 3 * math.sin(t * 2.4 + seed) + abs(math.sin(t * 6 + seed)) * 26 * walk; A, B = "#f0a868", "#c87038"; L = (.3, .14, .08)
    c.save(); c.translate(x, y); c.scale(face * s, s); shadow(c, 170); c.set_line_cap(cairo.LINE_CAP_ROUND)
    def leg(lx, far, ph):
        a = .55 * math.sin(t * 6 + seed + ph) * walk; c.save(); c.translate(lx, -165 - bob); c.rotate(-a); h = 165 + bob * (1 if walk < .1 else .3)
        rrect(c, -14, -10, 28, h + 10, 12); fill_outline(c, shade(B, .85) if far else hx(A), line=L, lw=4); rrect(c, -16, h - 24, 34, 24, 8); fill_outline(c, hx("#5a3020"), line=L, lw=4); c.restore()
    leg(-80, True, 2.4); leg(62, True, .6); leg(-105, False, 1.8); leg(38, False, 0); c.translate(0, -bob)
    c.save(); c.translate(-142, -232); c.rotate(-.6 + .15 * math.sin(t * 6)); ell(c, 0, -12, 15, 28); c.restore(); fill_outline(c, hx("#fff4e0"), line=L, lw=4)
    ell(c, -30, -205, 122, 66); fill_outline(c, vgrad(c, -271, -139, [(0, "#ffc488"), (.55, A), (1, B)]), line=L, lw=5)
    for i, (px, py) in enumerate(((-110, -225), (-75, -245), (-40, -225), (-5, -248), (-80, -200), (-15, -205), (25, -225))): ell(c, px, py, 11, 9); col(c, "#fff4e0"); c.fill()
    c.move_to(35, -225); c.curve_to(60, -270, 70, -300, 75, -330); c.line_to(135, -320); c.curve_to(130, -260, 110, -200, 75, -170); c.close_path(); fill_outline(c, vgrad(c, -330, -170, [(0, "#ffc488"), (1, A)]), line=L, lw=5)
    X, Y = 110, -345
    for lw, src in ((19, L), (11, hx("#c89a6a"))):  # antlers
        c.set_source_rgb(*src); c.set_line_width(lw)
        for sg in (-1, 1): c.move_to(X + sg * 22, Y - 45); c.curve_to(X + sg * 30, Y - 90, X + sg * 75, Y - 95, X + sg * 70, Y - 145); c.stroke(); c.move_to(X + sg * 44, Y - 88); c.line_to(X + sg * 28, Y - 128); c.stroke()
    for sg in (-1, 1): c.save(); c.translate(X + sg * 60, Y - 22); c.rotate(sg * (1.15 + .1 * math.sin(t * 3 + sg))); ell(c, 0, -30, 18, 36); c.restore(); fill_outline(c, hx(A), line=L, lw=4)
    ell(c, X, Y, 60, 58); fill_outline(c, vgrad(c, Y - 58, Y + 58, [(0, "#ffc488"), (1, A)]), line=L, lw=4.5); ell(c, X + 5, Y + 28, 38, 28); col(c, "#fff4e0"); c.fill()
    for sg in (-1, 1): glow(c, X + sg * 40, Y + 16, 17, "#ff5d7a", .6)
    for sg in (-1, 1): eye(c, X + 4 + sg * 27, Y - 10, .9, 1, (int(t * 10 + seed * 5) % 41) in (0, 1), iris="#5a2a14")
    c.set_source_rgb(*L); c.set_line_width(4.5)
    for sg in (-1, 1):
        if mood == "sad": c.move_to(X + 4 + sg * 14, Y - 46); c.line_to(X + 4 + sg * 38, Y - 37)
        else: c.new_sub_path(); c.arc(X + 4 + sg * 27, Y - 30, 15, math.pi * 1.2, math.pi * 1.8)
        c.stroke()
    ell(c, X + 5, Y + 15, 11, 8); fill_outline(c, hx("#4a2418"), line=L, lw=2)
    if talk > .05 or mood in ("happy", "sad"): op = max(talk, .4); c.save(); c.translate(X + 5, Y + 28); c.scale(1, .4 + op); c.arc(0, 0, 15, 0, math.pi); c.close_path(); c.restore(); col(c, "#8a1a3a"); c.fill()
    else: c.set_source_rgb(*hx("#8a1a3a")); c.set_line_width(4); c.arc(X + 5, Y + 24, 14, .4, math.pi - .4); c.stroke()
    c.restore()

def bel_fruit(c, x, y, r, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); g = cairo.RadialGradient(-r * .35, -r * .4, r * .1, 0, 0, r * 1.1); g.add_color_stop_rgb(0, *hx("#f8ffa0")); g.add_color_stop_rgb(.5, *hx("#c2d83a")); g.add_color_stop_rgb(1, *hx("#7a9a1f"))
    c.arc(0, 0, r, 0, TAU); fill_outline(c, g, line=(.2, .28, .05), lw=max(2.5, r * .08)); rrect(c, -r * .1, -r * 1.25, r * .2, r * .36, r * .08); fill_outline(c, hx("#8a5a2a"), line=(.2, .12, .05), lw=2)
    for dx, dy in ((.3, .1), (-.1, .5), (.45, -.35)): col(c, "#6a8a1a", .5); c.arc(dx * r, dy * r, r * .07, 0, TAU); c.fill()
    c.restore()

def palm_leaf(c, x, y, s):
    """Big dry leaf lying on the ground."""
    c.save(); c.translate(x, y); c.scale(s, s * .42)
    for i in range(13): c.save(); c.rotate(-math.pi * (.02 + i * .08)); c.move_to(0, -12); c.curve_to(80, -26, 170, -20, 235, 0); c.curve_to(170, 20, 80, 26, 0, 12); c.close_path(); fill_outline(c, hx(("#e8b45a", "#d89a40")[i % 2]), line=(.42, .24, .06), lw=4); c.restore()
    c.restore(); c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -12, -10, 24, 46, 10); fill_outline(c, hx("#b87a30"), line=(.42, .24, .06), lw=4); c.restore()

# ---------------- backgrounds ----------------
def bel_static(c):
    sky_grad(c, 700)
    for cx, cy, s in ((1120, 130, 1.0), (1430, 290, .7)): cloud(c, cx, cy, s)
    hills(c, 540, ("#9be6b4", "#74d68a"))
    for i in range(9): bush_tree(c, 820 + i * 140, 700 + (i % 2) * 14, .72 + .16 * (i % 3))
    c.set_source(vgrad(c, 700, H, [(0, "#a0e676"), (1, "#3f9a45")])); c.rectangle(0, 712, W, H); c.fill(); flowers(c, 770, 1060, 46, seed=5)
    g = cairo.LinearGradient(300, 0, 500, 0); g.add_color_stop_rgb(0, *hx("#7a4a26")); g.add_color_stop_rgb(.4, *hx("#c08850")); g.add_color_stop_rgb(1, *hx("#5f381c"))
    c.move_to(255, 860); c.curve_to(330, 780, 335, 600, 325, 300); c.line_to(475, 300); c.curve_to(468, 600, 480, 780, 555, 860); c.curve_to(460, 838, 350, 838, 255, 860); c.close_path(); fill_outline(c, g, line=LN, lw=5)
    c.set_line_width(30); c.set_source_rgb(*hx("#8f5c32")); c.move_to(450, 420); c.curve_to(560, 380, 640, 330, 720, 250); c.stroke()
    rnd = random.Random(6)
    for cc, n, y1, rr in (("#1f8a4a", 24, 330, 105), ("#34b05e", 24, 260, 88), ("#66d880", 20, 180, 62)):
        for i in range(n): x = -40 + (i + rnd.random()) * 900 / n; col(c, cc); c.arc(x, rnd.uniform(-20, y1) * (1 - .3 * max(0, (x - 550) / 350)), rr, 0, TAU); c.fill()
    for i in range(80): c.save(); c.translate(rnd.uniform(0, 860), rnd.uniform(0, 270)); c.rotate(rnd.uniform(0, 3)); ell(c, 0, 0, 20, 8); c.restore(); col(c, "#b8f7a0", .45); c.fill()

FRUITS = ((90, 330), (215, 250), (330, 370), (520, 330), (600, 230), (690, 345), (780, 240), (430, 170))
SPOT = (690, 838)  # where fruit lands on the dry leaf
def bg_bel(c, t, leaf=True, fruit=False, skip=()):
    c.set_source_surface(cached("ks_bel", bel_static)); c.paint(); light_shafts(c, t, (1000, 1400), bottom=900, width=190, slant=-300, rgbh="#fff6c8", a=.12)
    for i, (x, y) in enumerate(FRUITS):
        if i in skip: continue
        a = .05 * math.sin(t * 1.5 + i); c.set_source_rgb(*hx("#5a8a2a")); c.set_line_width(6); c.move_to(x, y - 75); c.line_to(x + a * 60, y - 34); c.stroke(); bel_fruit(c, x + a * 60, y, 33, a)
    if leaf: palm_leaf(c, SPOT[0], 872, 1.05)
    if fruit: bel_fruit(c, SPOT[0], SPOT[1], 38, .5)
    for k, cc in enumerate(("#ff6fa8", "#ffd23f", "#7fd0ff")): butterfly(c, 980 + k * 300 + 100 * math.sin(t * .6 + k), 560 + 50 * math.sin(t * 1.1 + k * 2), t + k, cc)
    motes(c, t, 24, seed=31, area=(0, 100, W, 860))

def fall(c, t, lt, t0):
    """A fruit drops from the tree and lands on the leaf at t0 + .55 s, with a bounce."""
    x, y0 = FRUITS[5]; q = lt - t0
    if q < 0: bel_fruit(c, x + 4 * math.sin(t * 30) * (q > -.6), y0, 33); return
    y = min(SPOT[1], y0 + 1630 * q * q)
    if q > .55: b = q - .55; y = SPOT[1] - 70 * abs(math.sin(b * 9)) * math.exp(-4 * b)
    bel_fruit(c, SPOT[0], y, 38, min(q, 1.2) * .6)
    if .55 < q < 1.5:
        z = (q - .55) / .95; dust(c, SPOT[0], 860, t, 9, 3)
        c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(9): a = math.pi * (1.06 + i * .11); r = 90 + 130 * z; c.set_source_rgba(1, .92, .3, 1 - z); c.move_to(SPOT[0] + r * math.cos(a), 830 + r * math.sin(a)); c.line_to(SPOT[0] + (r + 50) * math.cos(a), 830 + (r + 50) * math.sin(a)); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)

def run_static(c):
    sky_grad(c, 700); [cloud(c, *q) for q in ((300, 130, 1.0), (850, 210, .8), (1250, 110, .9))]; hills(c, 520, ("#a6ecb8", "#7edb92"))

def bg_run(c, t, scroll):
    """Forest sliding past: far trees, near trees and grass at different speeds."""
    c.set_source_surface(cached("ks_run", run_static)); c.paint()
    for n, gap, sp, y, s in ((12, 190, .35, 690, .7), (7, 340, .7, 735, 1.15)):
        for i in range(n): bush_tree(c, (i * gap - scroll * sp) % (n * gap) - 150, y, s * (1 + .15 * (i % 3)), ("#2f9a5c", "#3fb56c", "#7be094") if n == 7 else ("#4fb87a", "#66cc8a", "#94e6a8"))
    c.set_source(vgrad(c, 715, H, [(0, "#a6ea78"), (1, "#3f9a45")])); c.rectangle(0, 722, W, H); c.fill(); c.set_source(vgrad(c, 800, 960, [(0, "#ffe0a0"), (1, "#e0a860")])); c.rectangle(0, 800, W, 150); c.fill()
    for i in range(26):
        x = (i * 97 - scroll) % 2520 - 100; y = 770 + (i % 3) * 8; cc = ("#ff5d8f", "#ffd23f", "#ffffff")[i % 3]
        for v in range(5): col(c, cc); c.arc(x + 12 * math.cos(v * TAU / 5), y + 12 * math.sin(v * TAU / 5), 9, 0, TAU); c.fill()
        col(c, "#ffb627"); c.arc(x, y, 7, 0, TAU); c.fill()
    c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(10): x = (i * 260 - scroll * 1.3) % 2600 - 200; y = 200 + (i * 137) % 560; c.set_source_rgba(1, 1, 1, .5); c.move_to(x, y); c.line_to(x + 130, y); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT); light_shafts(c, t, (900, 1400), bottom=900, width=190, slant=-300, rgbh="#fff6c8", a=.1); motes(c, t, 18, seed=33, area=(0, 100, W, 860))

def rock_static(c):
    sky_grad(c, 700); [cloud(c, *q) for q in ((820, 130, 1.0), (1250, 220, .8))]; hills(c, 540, ("#9be6b4", "#74d68a"))
    for i in range(12): bush_tree(c, 30 + i * 170, 700 + (i % 2) * 14, .72 + .16 * (i % 3))
    c.set_source(vgrad(c, 700, H, [(0, "#a0e676"), (1, "#3f9a45")])); c.rectangle(0, 712, W, H); c.fill(); flowers(c, 770, 1060, 46, seed=9)
    c.move_to(-40, 900); c.line_to(-40, 560); c.curve_to(60, 520, 180, 505, 300, 505); c.line_to(600, 512); c.curve_to(690, 530, 720, 620, 730, 700); c.curve_to(745, 790, 800, 850, 860, 900); c.close_path(); fill_outline(c, vgrad(c, 500, 900, [(0, "#ffdca0"), (.4, "#e8a868"), (1, "#a8683a")]), line=LN, lw=6)
    col(c, "#fff0c8", .8); ell(c, 330, 522, 300, 16); c.fill(); c.set_source_rgba(.45, .22, .08, .5); c.set_line_width(6)
    for a in ((120, 620, 170, 720), (560, 600, 600, 720), (330, 700, 390, 820)): c.move_to(a[0], a[1]); c.line_to((a[0] + a[2]) / 2 + 18, (a[1] + a[3]) / 2); c.line_to(a[2], a[3]); c.stroke()

def bg_rock(c, t):
    c.set_source_surface(cached("ks_rock", rock_static)); c.paint(); light_shafts(c, t, (1000, 1400), bottom=900, width=190, slant=-300, rgbh="#fff6c8", a=.12); motes(c, t, 24, seed=35, area=(0, 100, W, 860))

def falling_sky(c, x, y, t):
    """Thought picture: a piece of blue sky with a cloud and stars tumbling down."""
    bubble(c, x, y, -1); c.save(); c.translate(x, y - 25 + 14 * math.sin(t * 3)); c.rotate(.18 * math.sin(t * 2.2))
    c.move_to(-85, -45); c.line_to(80, -55); c.line_to(95, 5); c.line_to(50, 45); c.line_to(15, 18); c.line_to(-25, 50); c.line_to(-50, 15); c.line_to(-95, 30); c.close_path(); fill_outline(c, vgrad(c, -55, 50, [(0, "#2f8cff"), (1, "#8fdcff")]), line=(.1, .2, .5), lw=5); cloud(c, 5, -12, .4); c.restore()
    for i in range(3): star4(c, x - 60 + i * 60, y + 45 + (t * 40 + i * 13) % 34, 11, .9, "#ffd23f")

def sherbet(c, x, y, s):
    c.move_to(x - 34 * s, y - 95 * s); c.line_to(x + 34 * s, y - 95 * s); c.line_to(x + 26 * s, y); c.line_to(x - 26 * s, y); c.close_path(); fill_outline(c, vgrad(c, y - 95 * s, y, [(0, "#fff0a0"), (.25, "#ffb830"), (1, "#ff8a1f")]), line=(1, 1, 1), lw=6)
    c.set_source_rgb(*hx("#ff5d8f")); c.set_line_width(8 * s); c.move_to(x + 6 * s, y - 40 * s); c.line_to(x + 26 * s, y - 135 * s); c.stroke()

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); ch, sh = R.tk("chintu"), R.tk("sher")
    hero = lambda x, y, s, **kw: rabbit(c, x, y, s, t, hero=True, **{"talk": ch, **kw})
    if scene == "title":
        bg_run(c, t, t * 60); lion(c, 370, 890, .95, t, mood="happy"); hero(1000, 890, 1.35, mood="happy", wave=True); deer(c, 1330, 885, .8, t, face=-1, mood="happy"); elephant(c, 1690, 880, .75, t, face=-1, trunk="up", mood="happy")
        sparkles(c, 1150, 260, t, n=14, spread=480, seed=5); sc = max(.02, min(1, lt / .5)) * (1 + .12 * math.sin(min(lt, 1) * math.pi * 3) * (1 - min(lt, 1)))
        c.save(); c.translate(1080, 262); c.scale(sc, sc); c.translate(-960, -230)
        im, h = textimg(LB["t1"], 128, (1, .9, .3), 1300); c.set_source_surface(im, 0, 150 - h / 2); c.paint(); im, h = textimg(LB["t2"], 76, (1, 1, 1), 1200); c.set_source_surface(im, 0, 310 - h / 2); c.paint(); c.restore(); confetti(c, t, .3, 1080, 300); return
    if scene == "forest":
        bg_bel(c, t); hero(1150, 885, 1.45, mood="happy", wave=True, hop=.7); deer(c, 1640, 850, .7, t, face=-1, seed=2); sparkles(c, 1150, 520, t, n=9, spread=300, seed=3); return
    if scene in ("nap", "wonder"):
        bg_bel(c, t); w = scene == "wonder"; hero(1040, 885, 1.35 if not w else 1.55, mood="sad" if w else "smile"); falling_sky(c, 1430, 330, t) if w else None
        if not w: sparkles(c, 1040, 480, t, n=6, spread=200, seed=4)
        return
    if scene == "thud":
        t0 = max(.5, d * .35); q = lt - t0 - .55; s_ = 10 * math.exp(-5 * q) * math.sin(q * 60) if q > 0 else 0; c.save(); c.translate(0, s_); bg_bel(c, t, skip=(5,)); fall(c, t, lt, t0)
        j = 90 * math.sin(min(max(q, 0) / .45, 1) * math.pi); hero(1130, 885 - j, 1.4, mood="sad" if q > 0 else "smile"); text_at(c, "!", 1130, 420 - j, 150) if q > .1 else None; c.restore(); return
    if scene.startswith("run") or scene == "stampede":
        bg_run(c, t, t * 620); n = ("run", "run_rabbits", "run_monkey", "run_deer", "run_elephant", "stampede").index(scene); e = ease(lt / 1.4); kw = dict(mood="sad")
        if n == 5: e = 1
        new = lambda i, x: x if n > i else -350 + (x + 350) * e  # the newest runner catches up from the left
        X = {0: 960, 1: 1330, 2: 1450, 3: 1560, 4: 1690, 5: 1690}[n]
        if n >= 4: elephant(c, new(4, 330), 850, .92, t, trunk="up", mood="happy" if n < 5 else "sad", walk=1, seed=1)
        if n >= 3: deer(c, new(3, 830 if n > 3 else 620), 870, .95, t, walk=1, seed=2, **kw)
        if n >= 2: mx = new(2, {2: 700, 3: 990}.get(n, 1130)); monkey(c, mx, 885 - 45 * abs(math.sin(t * 6)), 1.05, t, mood="shock", arms="up", talk=R.tk("bandar"))
        if n >= 1:
            for i in range(3): x0 = X - (170 + i * 145) * (1 if n > 1 else 1.25); rabbit(c, new(1, x0), 885 - 14 * (i % 2), .95, t, mood="sad", hop=1, seed=i + 1, cc=FAMILY[i + 1]) if n < 3 or i < 2 else None
        hero(X, 890, 1.6 if n == 0 else 1.2, hop=1, wave=True, **kw); dust(c, X - 200 if n == 0 else 500, 895, t, 8, 2); dust(c, 1000, 895, t, 7, 4)
        if n == 0: falling_sky(c, 1430, 300, t)
        if n == 5: [text_at(c, "?", 330 + i * 330, 250 + 30 * math.sin(t * 3 + i) + 60 * (i % 2), 130) for i in range(5)]
        for i in range(3): q = (t * .9 + i / 3) % 1; drop_sweat(c, X - 90 - 90 * q, 640 + (i * 30) - 40 * q, 1 - q)
        return
    if scene == "lion_see":
        bg_rock(c, t); lion(c, 350, 520, .92, t)
        for i, x in enumerate((1700, 1540, 1400)): xx = x + 160 - 260 * p; (hero if i == 0 else lambda x, y, s, **kw: rabbit(c, x, y, s, t, **kw))(xx - 260, 885, .75, hop=1, face=-1, mood="sad", seed=i) if i < 2 else deer(c, xx + 90, 850, .55, t, face=-1, walk=1, mood="sad")
        elephant(c, 1850 - 260 * p, 850, .55, t, face=-1, walk=1, trunk="up", mood="sad"); dust(c, 1500, 880, t, 10, 2); sparkles(c, 420, 170, t, n=8, spread=260, seed=6); return
    if scene in ("lion_stop", "ask_ele", "ask_chain", "ask_chintu"):
        bg_rock(c, t); chn = scene == "ask_chain"; b = p > .5
        lion(c, 350, 520, .95, t, talk=R.tk("hathi") if scene == "ask_ele" and not b else sh); st = scene == "lion_stop"; m = "sad" if st else "smile"
        elephant(c, 1660, 850, .82, t, face=-1, mood=m, seed=1, talk=R.tk("hathi") if p > .5 else 0, trunk="salute" if scene == "ask_ele" and b else "down"); deer(c, 1370, 868, .8, t, face=-1, mood=m, seed=2, talk=R.tk("hiran") if not b else 0)
        monkey(c, 1165, 885, .9, t, face=-1, mood="shock" if st else "smile", arms="offer" if chn and b else "down", talk=R.tk("hiran") if b else 0); rabbit(c, 1040, 888, .75, t, face=-1, mood=m, seed=3, cc=FAMILY[1])
        hero(880, 890, 1.0 if scene != "ask_chintu" else 1.2, face=-1, mood="sad" if st or scene == "ask_chintu" else "smile")
        if st:
            c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for i in range(3): q = (t * 1.1 + i / 3) % 1; c.set_source_rgba(1, .95, .4, .9 * (1 - q)); c.new_sub_path(); c.arc(480, 260, 170 + 330 * q, -.45, .45); c.stroke()
            c.set_line_cap(cairo.LINE_CAP_BUTT)
        if scene == "ask_ele": text_at(c, "?", 700, 200, 150) if not b else None
        if chn: x = 1420 if not b else 1200; text_at(c, "?", x - 110, 420, 110)
        if scene == "ask_chintu": bubble(c, 1130, 330, -1); text_at(c, "!", 1130, 300, 130, (1, .45, .3))
        return
    if scene == "kind":
        bg_run(c, t, 0); lion(c, 640, 885, 1.3, t, talk=sh, mood="smile"); hero(1230, 890, 1.35, face=-1, mood="smile"); hearts(c, 1000, 480, t, 7); sparkles(c, 1000, 430, t, n=7, spread=300, seed=8); return
    if scene == "ride":
        bg_run(c, t, t * 180); lion(c, 900 + 60 * p, 885, 1.3, t, walk=1, mood="happy", rider=lambda: rabbit(c, 0, 14, .92, t, hero=True, mood="happy", wave=True)); sparkles(c, 900, 330, t, n=9, spread=420, seed=2); dust(c, 600, 890, t * .7, 5); return
    if scene in ("find", "another", "laugh"):
        an = scene == "another"; bg_bel(c, t, fruit=True, skip=(5,) if scene == "find" else (4, 5)); lion(c, 1480, 885, 1.08, t, face=-1, mood="happy" if scene == "laugh" else "smile")
        hero(1010, 888, 1.3, face=-1, mood={"find": "smile", "another": "smile", "laugh": "happy"}[scene], wave=scene != "find", hop=.6 if scene == "laugh" else 0)
        if scene == "find": star4(c, SPOT[0] + 30, 780, 40 + 12 * math.sin(t * 5), 1); sparkles(c, *SPOT, t, n=8, spread=170, seed=4); glow(c, *SPOT, 160, "#fff6a0", .5); bel_fruit(c, *SPOT, 44, .5)
        if an:  # second fruit lands beside the first
            t0 = max(.4, d * .3); q = lt - t0; y = min(842, 230 + 1630 * max(q, 0) ** 2); y -= 60 * abs(math.sin((q - .61) * 9)) * math.exp(-4 * (q - .61)) if q > .61 else 0; bel_fruit(c, 590, y, 40, max(0, min(q, 1.1)) * -.6); dust(c, 590, 865, t, 8, 5) if .61 < q < 1.5 else None; text_at(c, "!", 1010, 400, 140) if q > .6 else None
        if scene == "laugh": bel_fruit(c, 590, 842, 40, -.6); text_at(c, LB["haha"], 1010, 370 + 10 * math.sin(t * 6), 90); sparkles(c, 1010, 480, t, n=8, spread=240, seed=5)
        return
    if scene in ("tell", "party"):
        bg_rock(c, t) if scene == "tell" else bg_run(c, t, 0); pt = scene == "party"
        if not pt: lion(c, 350, 520, .92, t, mood="happy", rider=None); hero(870, 888, 1.3, mood="happy", wave=True)
        else: lion(c, 330, 880, .95, t, mood="happy"); hero(880, 890, 1.3, mood="happy", wave=True, hop=.8)
        elephant(c, 1660, 850, .82, t, face=-1, mood="happy", trunk="up", seed=1); deer(c, 1390, 868, .8, t, face=-1, mood="happy", seed=2); monkey(c, 1150, 885, .95, t, face=-1, mood="happy", arms="up")
        if pt: [sherbet(c, x, 897, .85) for x in (640, 750, 1020, 1275, 1490)]; confetti(c, t, T + .3, 700, 480, seed=k); confetti(c, t, T + 2.0, 1250, 480, seed=k + 5); sparkles(c, 960, 340, t, n=14, spread=600, seed=15)
        else: text_at(c, LB["haha"], 1250, 300 + 10 * math.sin(t * 6), 100); hearts(c, 1100, 450, t, 6); confetti(c, t, T + 1.5, 1100, 420, seed=k)
        return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); lion(c, 1690, 980, .8, t, face=-1, mood="happy"); rabbit(c, 270, 970, 1.7, t, hero=True, mood="happy", wave=True)
        text(c, LB["moral"], 200, 120, (1, .9, .3)); text(c, LB["moral_text"], 400, 70, (1, 1, 1), maxw=980); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))): balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return
    raise ValueError(scene)
