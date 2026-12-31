# Scenes for two "Why? How?" Shorts with Gubbu (render with --short; keep content in x 470..1440).
# How fireworks get colours: fw_intro, fw_shell, fw_hot, fw_colours, fw_boom, fw_safe
# Why ducks stay dry:        dk_intro, dk_oil, dk_preen, dk_roll, dk_zip, dk_down
# Shared: end.  Speakers: gubbu, none.  Labels: brand, sub, stars, hot, red, yellow, green, blue, light, sound, boom, ny, oil, water, zip, down.
# Reusable: bloom() (one big firework burst), shell() (cut-open firework), pellet() (smiling ball), duck() (green-headed, swim/stand/preen/oil), duckling(), feather().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kbstyle import *
from gubbu_winter import gubbu, lbl, lens, kid, stars
from gubbu_sky_snow import ease, grad_bg
from gubbu_rainbow_sea import rain, drop, dark_cloud
from gubbu_fish_birds import bg_lake2
from gubbu_year_firefly import bg_party, party_static, fireworks
from gubbu_popcorn_ears import face
from kabootar_chuha import hearts

DK = (.12, .12, .28)
FC = ("#ff3b4e", "#ffd42e", "#4ae86a", "#3a9aff")

# ---------------- fireworks ----------------
def bloom(c, x, y, r, q, cc, n=22, seed=0):
    """A round burst; q 0..1 opens it, 1..2 lets it droop and fade."""
    if q <= 0 or q >= 2: return
    e = 1 - (1 - min(q, 1)) ** 3; a = 1 if q < 1 else 2 - q; dr = 50 * max(0, q - .5) ** 2; glow(c, x, y, r * 1.35 * e + 8, cc, .55 * a); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for ring, k in ((1, n), (.62, n * 2 // 3)):
        for i in range(k):
            an = i * TAU / k + seed + ring; rr = r * e * ring; px, py = x + rr * math.cos(an), y + rr * math.sin(an) + dr; c.set_source_rgba(*hx(cc), .85 * a); c.set_line_width(r * .035)
            c.move_to(x + rr * .45 * math.cos(an), y + rr * .45 * math.sin(an) + dr * .5); c.line_to(px, py); c.stroke(); col(c, cc, a); c.arc(px, py, r * .045, 0, TAU); c.fill(); col(c, "#ffffff", a * (.6 + .4 * math.sin(q * 40 + i))); c.arc(px, py, r * .024, 0, TAU); c.fill()
    col(c, "#ffffff", a * .9); c.arc(x, y, r * .07, 0, TAU); c.fill(); c.set_line_cap(cairo.LINE_CAP_BUTT)

def night(c, t):
    c.set_source(vgrad(c, 0, H, [(0, "#0c0a3e"), (.6, "#3a2390"), (1, "#a04ab8")])); c.paint(); stars(c, t, 60, y1=900)

def city(c, t): c.set_source_surface(cached("ny_party", party_static)); c.paint(); stars(c, t, 40, y1=420)

def pellet(c, x, y, r, cc, hot=0.0, mood="smile"):
    if hot: glow(c, x, y, r * (2.1 + .4 * hot), cc, .8 * hot)
    g = cairo.RadialGradient(x - r * .3, y - r * .4, r * .1, x, y, r * 1.1); base = tuple(u * (.55 + .45 * hot) + .12 * (1 - hot) for u in hx(cc)); g.add_color_stop_rgb(0, *(min(1, v + .45) for v in base)); g.add_color_stop_rgb(1, *base); c.arc(x, y, r, 0, TAU); fill_outline(c, g, line=DK, lw=max(3, r * .06)); face(c, x, y, r * .8, mood, cc="#2a1030")

def shell(c, x, y, s, t, open_=1.0):
    """Paper ball with a tail; open_ 0..1 fades in a window with the coloured balls."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(.04 * math.sin(t * 2)); c.set_source_rgb(*hx("#e8b45a")); c.set_line_width(14); c.move_to(0, -290); c.curve_to(20, -350, 70, -330, 80, -390); c.stroke()
    rrect(c, -55, -330, 110, 70, 16); fill_outline(c, hx("#ffd23f"), line=DK, lw=7); c.arc(0, 0, 290, 0, TAU); fill_outline(c, vgrad(c, -290, 290, [(0, "#ff7ab0"), (1, "#c8246a")]), line=DK, lw=9)
    c.save(); c.arc(0, 0, 286, 0, TAU); c.clip(); c.set_line_width(30); c.set_source_rgb(*hx("#ffd23f"))
    for yy in (-190, 190): c.move_to(-300, yy); c.curve_to(-100, yy + 40, 100, yy + 40, 300, yy); c.stroke()
    c.restore()
    if open_ < 1: face(c, 0, 0, 170)
    if open_ > 0:
        c.save(); c.scale(max(.02, open_), max(.02, open_)); c.arc(0, 0, 238, 0, TAU); fill_outline(c, vgrad(c, -238, 238, [(0, "#4a2a8a"), (1, "#1f1050")]), line=(1, .9, .4), lw=10)
        for i in range(12): a = i * TAU / 12 + .1 * math.sin(t); pellet(c, 180 * math.cos(a), 180 * math.sin(a), 43, FC[i % 4], .35)
        for i in range(6): a = i * TAU / 6 + .5; pellet(c, 90 * math.cos(a), 90 * math.sin(a), 41, FC[(i + 1) % 4], .35)
        pellet(c, 0, 0, 40, FC[0], .35); c.restore()
    c.restore()

# ---------------- ducks ----------------
def duck(c, x, y, s, t, seed=0, face_=1, swim=True, preen=0.0, oil=0.0, mood="smile", talk=0.0, gland=0.0):
    """Big-headed duck, about 380*s x 370*s, waterline or ground at y. preen 1 = beak at the tail; oil 0..1 = golden shine; gland = glowing spot by the tail."""
    c.save(); c.translate(x, y + (6 * math.sin(t * 2 + seed) if swim else 0)); c.scale(face_ * s, s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); up = 0 if swim else -50
    if not swim:
        ell(c, 0, 4, 140, 15); c.set_source_rgba(0, .1, .1, .25); c.fill()
        for lx in (-25, 35):
            for w, src in ((22, DK), (13, hx("#ff8a1f"))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(lx, -60); c.line_to(lx, -5); c.line_to(lx + 34, -3); c.stroke()
    c.save(); c.translate(0, up)
    if swim: c.rectangle(-400, -600, 800, 602); c.clip()
    def body(): c.move_to(-185, -128); c.curve_to(-150, -92, -70, -118, 20, -112); c.curve_to(140, -110, 175, -20, 105, 24); c.line_to(-85, 24); c.curve_to(-150, -10, -165, -70, -185, -128); c.close_path()
    body(); fill_outline(c, vgrad(c, -128, 24, [(0, "#fff4dc"), (1, "#d8c4a8")]), line=DK, lw=6); c.save(); body(); c.clip(); ell(c, 115, -45, 85, 95); col(c, "#b0602f"); c.fill(); c.restore()
    c.set_source_rgb(*DK); c.set_line_width(9); c.move_to(-172, -120); c.curve_to(-200, -150, -170, -175, -155, -152); c.stroke()
    c.move_to(-130, -98); c.curve_to(-60, -112, 45, -108, 70, -62); c.curve_to(30, -14, -65, -10, -130, -98); c.close_path(); fill_outline(c, vgrad(c, -110, -14, [(0, "#d0a878"), (1, "#9a6e46")]), line=DK, lw=5)
    c.save(); c.translate(-28, -40); c.rotate(.1); rrect(c, -45, -14, 90, 26, 10); c.restore(); fill_outline(c, hx("#3a7aff"), line=(1, 1, 1), lw=6)
    if oil > 0:
        glow(c, -20, -60, 200, "#ffd84a", .5 * oil)
        for i in range(7): star4(c, -130 + i * 38, -92 + 38 * math.sin(i * 2.1), 17 * (.6 + .4 * math.sin(t * 5 + i)), oil, "#fff0a0")
    if gland > 0: glow(c, -140, -98, 90, "#ffd23f", gland); c.arc(-140, -96, 17 + 3 * math.sin(t * 6), 0, TAU); col(c, "#ffc21f", gland); c.fill_preserve(); c.set_source_rgba(1, 1, 1, gland); c.set_line_width(5); c.stroke()
    m = preen; X, Y, f = 95 - 125 * m, -235 + 48 * m + (10 * m * math.sin(t * 8)), (1 if m < .5 else -1)
    for w, src in ((92, DK), (80, hx("#1f9a5a"))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(88, -92); c.curve_to(112, -140, 96 - 40 * m, -180, X, Y + 20); c.stroke()
    c.set_source_rgb(1, 1, 1); c.set_line_width(17); c.move_to(48, -118); c.curve_to(70, -100, 110, -100, 136, -122); c.stroke()
    c.restore(); c.translate(X, Y + up); c.scale(f, 1); c.rotate(.5 * m)
    g = cairo.RadialGradient(-20, -28, 5, 0, 0, 90); g.add_color_stop_rgb(0, *hx("#6ff0a0")); g.add_color_stop_rgb(1, *hx("#12874e")); ell(c, 0, 0, 80, 74); fill_outline(c, g, line=DK, lw=6); op = max(talk, .4 if mood == "happy" else 0) * 24
    c.move_to(52, 12); c.curve_to(80, 26 + op, 110, 34 + op, 128, 28 + op); c.curve_to(110, 48 + op, 70, 48 + op * .6, 46, 34); c.close_path(); fill_outline(c, hx("#e87a14"), line=DK, lw=4)
    c.move_to(56, -14); c.curve_to(84, -14, 110, 4, 138, 8); c.curve_to(146, 24, 128, 32, 108, 30); c.curve_to(82, 30, 62, 26, 48, 22); c.close_path(); fill_outline(c, vgrad(c, -14, 32, [(0, "#ffe05a"), (1, "#ffa51f")]), line=DK, lw=5)
    glow(c, 14, 34, 24, "#ff5d7a", .7); bl = (int(t * 10 + seed * 11) % 41) in (0, 1); eye(c, 22, -16, 1.35, 1, bl, iris="#5a3418"); c.set_source_rgb(*DK); c.set_line_width(6); c.new_sub_path(); c.arc(22, -42, 22, math.pi * 1.2, math.pi * 1.75); c.stroke()
    c.restore()
    if swim:
        for i in range(2): q = (t * .5 + i / 2 + seed * .2) % 1; c.set_source_rgba(1, 1, 1, .8 * (1 - q)); c.set_line_width(6); ell(c, x, y + 3, (135 + 70 * q) * s, (10 + 16 * q) * s); c.stroke()

def duckling(c, x, y, s, t, seed=0, face_=1):
    c.save(); c.translate(x, y + 5 * math.sin(t * 2.6 + seed)); c.scale(face_ * s, s); c.save(); c.rectangle(-300, -400, 600, 402); c.clip(); ell(c, -10, -28, 82, 52); fill_outline(c, vgrad(c, -80, 24, [(0, "#fff08a"), (1, "#ffc82e")]), line=(.45, .28, .05), lw=5); c.restore(); ell(c, -22, -34, 36, 20); fill_outline(c, hx("#ffd84a"), line=(.45, .28, .05), lw=4)
    ell(c, 42, -108, 58, 54); fill_outline(c, vgrad(c, -160, -50, [(0, "#fff6a8"), (1, "#ffd23f")]), line=(.45, .28, .05), lw=5); c.move_to(90, -116); c.line_to(130, -100); c.line_to(90, -86); c.close_path(); fill_outline(c, hx("#ff8a1f"), line=(.45, .28, .05), lw=4); eye(c, 58, -118, 1.0, 1, (int(t * 10 + seed * 7) % 41) in (0, 1)); glow(c, 48, -86, 18, "#ff5d7a", .7); c.restore()

def feather(c, x, y, L, s=1.0, rot=0.0, a="#d0a878", b="#8a5e38"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.move_to(0, 0); c.curve_to(L * .2, -L * .2, L * .8, -L * .2, L, 0); c.curve_to(L * .8, L * .2, L * .2, L * .2, 0, 0); c.close_path(); fill_outline(c, vgrad(c, -L * .16, L * .16, [(0, a), (1, b)]), line=DK, lw=5)
    c.set_source_rgba(1, .95, .8, .55); c.set_line_width(4)
    for i in range(1, 14): u = i / 14; h = .15 * L * math.sin(math.pi * u) ** .6; [(c.move_to(L * u, 0), c.line_to(L * u + 26, sg * h), c.stroke()) for sg in (-1, 1)]
    c.set_source_rgb(*hx("#fff0d0")); c.set_line_width(9); c.move_to(-40, 0); c.line_to(L * .96, 0); c.stroke(); c.restore()

def tiles(c, oil, t):
    """Overlapping feathers like roof tiles, seen close up, sloping down to the right."""
    c.set_source(vgrad(c, 0, H, [(0, "#8a5e38"), (1, "#5a3a20")])); c.paint()
    for r in range(8):
        for i in range(7): feather(c, 240 + i * 250 - (r % 2) * 125, 40 + r * 145, 330, rot=.42, a=("#e0b888", "#d0a070")[(i + r) % 2])
    if oil: c.set_source_rgba(1, .85, .25, .2 * oil); c.paint(); [star4(c, 480 + (i * 211) % 960, 60 + (i * 157) % 940, 16 + 8 * math.sin(t * 4 + i), oil * .9, "#fff3a8") for i in range(12)]

# ---------------- scenes ----------------
def draw(c, scene, t, lt, d, speaker, k, R):
    LB = R.cfg.get("labels", {}); T = R.starts[k]; p = min(lt / d, 1); g = R.tk("gubbu"); gb = lambda x, y, r, **kw: gubbu(c, x, y, r, t, **{"hat": False, "talk": g, **kw})
    if scene == "fw_intro":
        city(c, t); [bloom(c, x, y, r, ((t + o) / 1.3) % 2.3, cc, seed=i) for i, (x, y, r, cc, o) in enumerate(((590, 230, 170, FC[1], .4), (1330, 220, 190, FC[3], 1.3), (1290, 610, 150, FC[2], 2.2), (620, 650, 140, "#c86aff", 1.8)))]; gb(960, 560, 200); lbl(c, "?", 1010, 190, 190); return
    if scene == "fw_shell":
        night(c, t); q = ease((lt - d * .22) / .6); shell(c, 960, 520, 1.25, t, q); gb(590, 170, 95, look=1)
        if q > .5: lbl(c, LB["stars"], 960, 975, 92, maxw=1000); sparkles(c, 960, 500, t, n=10, spread=430)
        return
    if scene == "fw_hot":
        grad_bg(c, t, [(0, "#2a0a4a"), (.6, "#a81f4a"), (1, "#ff7a1f")]); q = ease((lt - d * .15) / (d * .45)); [fire(c, x, 1050, 1.1, t + i) for i, x in enumerate((620, 850, 1080, 1310))]
        for i, (x, y) in enumerate(((735, 390), (1185, 390), (735, 680), (1185, 680))): sh = 5 * q * math.sin(t * 40 + i); pellet(c, x + sh, y, 118 + 8 * q * math.sin(t * 6 + i), FC[i], q, "oh" if .2 < q < .8 else "smile"); q > .7 and sparkles(c, x, y, t, n=4, spread=150, seed=i)
        gb(960, 165, 92); lbl(c, LB["hot"], 1290, 160, 88, (1, .8, .4), maxw=400) if q > .3 else None; return
    if scene == "fw_colours":
        night(c, t); u = (.06, .32, .55, .76)
        for i, (x, y) in enumerate(((710, 260), (1210, 260), (710, 730), (1210, 730))):
            q = (lt - d * u[i]) / .55
            if q <= 0: c.set_source_rgba(1, 1, 1, .8); c.set_line_width(6); yy = y + 260 - 200 * min(1, max(0, 1 + q * .6)); c.arc(x, yy, 8, 0, TAU); c.fill(); continue
            v = q if q < 1 else 1 + .12 * math.sin((q - 1) * 3); bloom(c, x, y, 205, v, FC[i], seed=i); lbl(c, LB[("red", "yellow", "green", "blue")[i]], x, y + 235, 84, tuple(min(1, z + .25) for z in hx(FC[i])), maxw=460)
        gb(960, 495, 80); return
    if scene == "fw_boom":
        city(c, t); bloom(c, 1180, 260, 230, .35 + ((lt / 1.6) if lt < 1.0 else .62 + .1 * math.sin(lt * 3)), FC[0], seed=2); kid(c, 690, 1010, 1.15, t, mood="happy", face=1); q1, q2 = min(1, lt / (d * .22)), min(1, max(0, lt - d * .1) / (d * .72))
        ax, ay, bx, by = 1080, 370, 800, 560; c.set_line_cap(cairo.LINE_CAP_ROUND)
        for w, cc, a in ((44, "#fff6a0", .4), (20, "#ffe02e", 1)): c.set_source_rgba(*hx(cc), a); c.set_line_width(w); c.move_to(ax, ay); c.line_to(ax + (bx - ax) * q1, ay + (by - ay) * q1); c.stroke()
        lbl(c, LB["light"], 780, 330, 82, (1, .95, .4), maxw=460)
        for i in range(4):  # slow sound rings
            r = 90 + (620 * q2) - i * 60
            if r > 60: c.set_source_rgba(.5, .9, 1, .9 - .2 * i); c.set_line_width(15 - 2 * i); c.new_sub_path(); c.arc(1180, 260, r, math.pi * .52, math.pi * .86); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT); lbl(c, LB["sound"] if q2 < .8 else LB["boom"], 1190, 700, 86 if q2 < .8 else 130, (.6, .95, 1), maxw=560); gb(1300, 890, 92, look=-1); return
    if scene == "fw_safe":
        bg_party(c, t); ROBES.setdefault("mama", "#ff8a1f"); from tenali_chor import wife; wife(c, 1240, 1020, 1.15, t, mood="happy", face=-1); kid(c, 720, 1030, 1.0, t, mood="happy", face=1); gb(970, 560, 125, mood="happy"); lbl(c, LB["ny"], 960, 250, 100, maxw=980); confetti(c, t, T + .3, 700, 420, seed=k); confetti(c, t, T + d * .55, 1200, 420, seed=k + 3); hearts(c, 960, 480, t, n=5); return
    # ---------- ducks ----------
    if scene == "dk_intro":
        bg_lake2(c, t); dark_cloud(c, 640, 90, 1.5); dark_cloud(c, 1290, 80, 1.6); rain(c, t, 460, 1460, 120, 1040, n=60); duck(c, 1060, 860, 1.35, t, mood="happy"); duckling(c, 610, 900, .95, t, 1); gb(650, 400, 135, look=1); lbl(c, "?", 1330, 330, 180); return
    if scene == "dk_oil":
        bg_lake2(c, t); q = ease((lt - d * .3) / .5); duck(c, 1000, 890, 1.75, t, gland=q); gb(1320, 230, 105, look=-1)
        if q > .3:
            c.set_source_rgb(*hx("#ffffff")); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(700, 460); c.line_to(745, 660); c.move_to(715, 622); c.line_to(746, 664); c.line_to(768, 616); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT); lbl(c, LB["oil"], 690, 370, 130, maxw=440)
        return
    if scene == "dk_preen":
        bg_lake2(c, t); q = ease(lt / .5); duck(c, 1000, 890, 1.75, t, preen=q, oil=ease((lt - d * .3) / (d * .5)), gland=.9 * q); gb(1320, 230, 105, look=-1, mood="happy"); sparkles(c, 950, 700, t, n=8, spread=330, seed=4); return
    if scene == "dk_roll":
        tiles(c, 1, t)
        for i in range(7):  # drops slide down the slope
            q = (t * .33 + i / 7) % 1; x = 380 + 1150 * q; y = 40 + 480 * q + (i * 151) % 520; r = 54 + 10 * (i % 3); c.save(); c.translate(x, y); c.rotate(-.9); drop(c, 0, 0, r, t, a=.96); c.restore()
        gb(600, 880, 105, look=1, mood="happy"); return
    if scene == "dk_zip":
        grad_bg(c, t, [(0, "#1f5ad8"), (.6, "#4ac0e8"), (1, "#c8f6e0")]); q = ease((lt - d * .15) / (d * .4)); gap = 95 * (1 - q)
        def comb():
            c.set_source(vgrad(c, 120, 900, [(0, "#ffe6b8"), (1, "#f0b87a")])); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for i in range(11):
                y = 150 + i * 72
                for sg in (-1, 1):
                    x0, yy = 960 + sg * (330 + gap * .4), y + (36 if sg > 0 else 0); x1 = 960 - sg * 34 + sg * gap
                    for w, src in ((44, DK), (33, hx(("#b8794a", "#d89a5c")[sg > 0]))): c.set_source_rgb(*src); c.set_line_width(w); c.move_to(x0 + sg * 260, yy); c.line_to(x1, yy); c.stroke()
            c.set_line_cap(cairo.LINE_CAP_BUTT)
        lens(c, 960, 500, 390, t, comb)
        for i in range(4):  # drops bounce off
            u = (t * .55 + i / 4) % 1; x = 690 + i * 180; drop(c, x + (120 * (u - .5) if u > .5 else 0) * (1 if i > 1 else -1), 160 + 190 * (1 - abs(2 * u - 1)) - 40, 34, t, a=1 if q > .6 else 0) if q > .6 else None
        lbl(c, LB["zip"], 960, 975, 80, maxw=1000); gb(570, 170, 90, look=1); return
    if scene == "dk_down":
        bg_lake2(c, t); duck(c, 1090, 870, 1.45, t, mood="happy", oil=.6); duckling(c, 600, 960, .85, t, 1); duckling(c, 780, 1010, .8, t, 2); glow(c, 700, 330, 330, "#ffb84a", .6)
        def fluff():
            c.set_source(vgrad(c, 100, 560, [(0, "#ffe9c8"), (1, "#ffc890")])); c.paint(); rnd = random.Random(4)
            for i in range(46): x, y = 700 + rnd.uniform(-230, 230), 340 + rnd.uniform(-230, 230); r = rnd.uniform(34, 62); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(5); [(c.move_to(x, y), c.curve_to(x + r * .5 * math.cos(a), y + r * .5 * math.sin(a), x + r * math.cos(a + .3), y + r * math.sin(a + .3), x + r * math.cos(a + .5 + .1 * math.sin(t * 2 + i)), y + r * math.sin(a + .5)), c.stroke()) for a in (j * TAU / 7 for j in range(7))]
            face(c, 700, 340, 110)
        lens(c, 700, 320, 205, t, fluff); lbl(c, LB["down"], 720, 590, 74, maxw=560); gb(1300, 230, 105, look=-1, mood="happy"); hearts(c, 1090, 520, t, n=5); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a"); gubbu(c, 960, 330, 130, t, mood="happy", hat=False)
        for j, (cc, x) in enumerate((("#3da5ff", 640), ("#ffc23d", 1280))): balloon(c, x, 380 + math.sin(t * 2 + j) * 18, 75, cc, t)
        text(c, LB["brand"], 640, 84, (1, .88, .3), maxw=1000); text(c, LB["sub"], 800, 70, maxw=1000); return
    raise ValueError(scene)
