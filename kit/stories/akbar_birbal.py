# Scenes for Akbar-Birbal stories (court, river, yard, moral, end).
# Scene names used in the story json: title, court*, river*, yard*, moral, end.
from kbstyle import *

def draw(c, scene, t, lt, d, speaker, k, R):
    tk = R.tk; CFG = R.cfg; LB = R.cfg.get("labels", {}); starts = R.starts
    if scene == "title":
        bg_court(c, t); throne(c, W / 2, 760, t)
        person(c, 560, 1000, 1.25, "akbar", t, mood="happy", wave_arm=True); person(c, 1360, 1000, 1.25, "birbal", t, mood="happy", face=-1, wave_arm=True)
        sparkles(c, W / 2, 180, t, n=14, spread=500, seed=5)
        sc = max(0.02, min(1, lt / 0.5)); bounce = 1 + 0.12 * math.sin(min(lt, 1) * math.pi * 3) * (1 - min(lt, 1))
        c.save(); c.translate(W / 2, 200); c.scale(sc * bounce, sc * bounce); c.translate(-W / 2, -200)
        text(c, CFG["title"], 110, 130, (1, .9, .3)); c.restore(); confetti(c, t, 0.3, W / 2, 260); return
    if scene.startswith("court"):
        bg_court(c, t); throne(c, 520, 760, t)
        if scene == "court_river":
            bg_river(c, t * 0.7); return
        if scene == "court_empty":
            person(c, 520, 1000, 1.2, "akbar", t, mood="neutral")
            pot(c, 1300, 720, 0.9, t); sparkles(c, 1300, 640, t, n=5, spread=120, seed=6); return
        akm = {"court_beggar_angry": "angry", "court_wait": "neutral", "court_beggar_sad": "neutral", "court_happy": "happy"}.get(scene, "smile")
        person(c, 520, 1000, 1.2, "akbar", t, talk=tk("akbar"), mood=akm)
        if scene in ("court", "court_birbal_think", "court_reward", "court_happy", "court_beggar", "court_beggar_angry", "court_beggar_sad"):
            person(c, 860, 1010, 1.05, "birbal", t, talk=tk("birbal"), mood="neutral" if scene == "court_birbal_think" else ("happy" if scene == "court_happy" else "smile"), face=-1)
        if scene == "court_birbal_think": think_bubble(c, 1050, 330, t)
        if scene in ("court_beggar", "court_beggar_angry", "court_reward"):
            person(c, 1420, 1010, 1.05, "beggar", t, talk=tk("beggar"), mood="happy" if scene == "court_reward" else ("sad" if scene == "court_beggar_angry" else "neutral"), face=-1)
        if scene == "court_beggar_sad":
            p = min(lt / d, 1); person(c, 1420 + 500 * p, 1010, 1.05, "beggar", t, mood="sad", face=1)
        if scene == "court_reward": coins(c, 1180, 860, t); sparkles(c, 1420, 620, t, n=10, spread=200); confetti(c, t, starts[k] + 0.2, 1420, 500, seed=k)
        if scene == "court_happy": sparkles(c, 700, 600, t, n=12, spread=300); confetti(c, t, starts[k] + 0.2, 700, 400, seed=k)
        return
    if scene.startswith("river"):
        dawn = min(lt / d * 1.5, 1) if scene == "river_dawn" else 0
        bg_river(c, t, dawn)
        lamp(c, 1560, 395, 0.9, t)
        beggar_in_water(c, 620, 760, 1.15, t, shiver=scene != "river_dawn")
        if scene == "river_lamp":
            for i in range(14):  # dotted golden path of the gaze
                p = ((i / 14) + t * 0.25) % 1; star4(c, 680 + 860 * p, 430 - 40 * p, 8, 0.8)
        if scene == "river_dawn": sparkles(c, 620, 400, t, n=8, spread=200)
        return
    if scene.startswith("yard"):
        bg_yard(c, t)
        pot(c, 1100, 260, 1.0, t); fire(c, 1100, 870, 1.3, t)
        c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(5); c.set_dash([16, 12]); c.move_to(1270, 360); c.line_to(1270, 780); c.stroke(); c.set_dash([])
        for yy, sg in ((360, 1), (780, -1)): c.move_to(1270, yy); c.line_to(1253, yy + 22 * sg); c.move_to(1270, yy); c.line_to(1287, yy + 22 * sg); c.stroke()
        am = "happy" if scene == "yard_understand" else "smile"
        person(c, 400, 1030, 1.1, "akbar", t, talk=tk("akbar"), mood=am)
        person(c, 1600, 1030, 1.1, "birbal", t, talk=tk("birbal"), mood="smile", face=-1)
        if scene == "yard_understand": think_bubble(c, 520, 260, t)
        return
    if scene == "moral":
        magic_bg(c, t); sparkles(c, W / 2, 300, t, n=12, spread=300); lamp(c, W / 2, 330, 1.8, t)
        text(c, LB["moral"], 440, 120, (1, .9, .3)); text(c, LB["moral_text"], 610, 86, (1, 1, 1)); return
    if scene == "end":
        magic_bg(c, t, "#0d1b5e", "#5a1f8a")
        for j, (cc, x) in enumerate((("#ff4d6d", 700), ("#3da5ff", 960), ("#ffc23d", 1220))):
            balloon(c, x, 330 + math.sin(t * 2 + j) * 18, 95, cc, t)
        text(c, LB["brand"], 620, 116, (1, .88, .3)); text(c, LB["sub"], 790, 74); return

