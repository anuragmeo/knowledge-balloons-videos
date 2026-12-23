# Knowledge Balloons renderer (colourful storybook style).
#
#   python render.py story.json out.mp4 audio_dir            -> 16:9 story video (1920x1080)
#   python render.py short.json out.mp4 audio_dir --short    -> 9:16 Short (1080x1920)
#
# story.json: {"scenes": "stories/akbar_birbal.py", "font": "...ttf", "title": "...",
#              "labels": {...}, "lines": [[scene, speaker, caption_text, (optional focus_x)], ...]}
# audio_dir: 0.wav .. N.wav (one per line) and voice.wav (all lines joined, GAP s silence after each).
# The scenes file defines draw(c, scene, t, lt, d, speaker, k, R) and draws on a 1920x1080 canvas.
# In --short mode a 1080-wide window of that canvas (centred on focus_x, default 960) is shown
# in the middle of a tall frame, over a blurred copy, with the title on top and captions below.
# KB_RANGE=300,600 renders only frames 300..599 to a silent mp4 (used by render_fast.py).
# KB_FRAMES=30,400 renders only those frames as PNGs (out.mp4_00030.png) for quick checks.
import sys, os, json, wave, subprocess, importlib.util
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kbstyle as K
import cairocffi as cairo

cfg_path, OUT, AUD = sys.argv[1], sys.argv[2], sys.argv[3]
SHORT = "--short" in sys.argv
CFG = json.load(open(cfg_path))
if CFG.get("font"): K.FONT = CFG["font"]
lines = CFG["lines"]; GAP = 0.35 if SHORT else 0.45; FPS = K.FPS; W, H = K.W, K.H

spec = importlib.util.spec_from_file_location("scenes", os.path.join(HERE, CFG["scenes"]) if not os.path.isabs(CFG["scenes"]) else CFG["scenes"])
S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)

durs, env = [], []
for i in range(len(lines)):
    with wave.open(f"{AUD}/{i}.wav") as w:
        n_ = w.getnframes(); sr = w.getframerate(); a = np.frombuffer(w.readframes(n_), dtype=np.int16).astype(np.float32)
    durs.append(n_ / sr + GAP)
    hop = sr // FPS; n = len(a) // hop
    e = np.array([np.abs(a[k * hop:(k + 1) * hop]).mean() for k in range(n)]) if n else np.zeros(1)
    env.append(e / (e.max() + 1e-6))
starts = [sum(durs[:i]) for i in range(len(durs))]
TOTAL = sum(durs) + (0.8 if SHORT else 1.0)

class R: pass
R.cfg = CFG; R.starts = starts; R.env = env; R.short = SHORT

OW, OH = (1080, 1920) if SHORT else (W, H)
scene_surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
out_surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
tall = cairo.ImageSurface(cairo.FORMAT_RGB24, OW, OH) if SHORT else None

def short_overlay(c, k):
    # title banner on top, caption box at the bottom
    K.rrect(c, 60, 120, OW - 120, 230, 50)
    c.set_source(K.vgrad(c, 120, 350, [(0, "#ff5d8f"), (1, "#b0287a")])); c.fill_preserve(); c.set_source_rgba(*K.hx("#ffd23f"), 1); c.set_line_width(6); c.stroke()
    im, h = K.textimg(CFG["title"], 64, (1, 1, 1), OW - 200); c.set_source_surface(im, (OW - W) / 2, 235 - h / 2); c.paint()
    K.rrect(c, 50, 1520, OW - 100, 300, 50)
    c.set_source(K.vgrad(c, 1520, 1820, [(0, "#5a1f8a"), (1, "#2a0f5a")])); c.fill_preserve(); c.set_source_rgba(*K.hx("#ffd23f"), .95); c.set_line_width(6); c.stroke()
    im, h = K.textimg(lines[k][2], 54, (1, 1, 1), OW - 180); c.set_source_surface(im, (OW - W) / 2, 1670 - h / 2); c.paint()

want = set(int(v) for v in os.environ["KB_FRAMES"].split(",")) if os.environ.get("KB_FRAMES") else None
rng = tuple(int(v) for v in os.environ["KB_RANGE"].split(",")) if os.environ.get("KB_RANGE") else None
ff = None
if rng:
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
elif not want:
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                           "-i", f"{AUD}/voice.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                           "-shortest", OUT], stdin=subprocess.PIPE)
focus_prev = 960.0
for f in range(int(TOTAL * FPS)):
    if want and f not in want: continue
    if rng and not rng[0] <= f < rng[1]: continue
    t = f / FPS
    k = max(i for i in range(len(starts)) if starts[i] <= t); lt = t - starts[k]; scene, speaker = lines[k][0], lines[k][1]
    R.tk = (lambda who, k=k, lt=lt, speaker=speaker: float(env[k][min(int(lt * FPS), len(env[k]) - 1)]) if speaker == who and lt * FPS < len(env[k]) else 0.0)
    sc = cairo.Context(scene_surf); sc.set_source_rgb(0, 0, 0); sc.paint()
    S.draw(sc, scene, t, lt, durs[k], speaker, k, R)
    p = min(lt / durs[k], 1); z = 1.0 + 0.06 * p; dx = (1 if k % 2 else -1) * 30 * p
    oc = cairo.Context(out_surf); oc.translate(W / 2 + dx, H / 2); oc.scale(z, z); oc.translate(-W / 2, -H / 2)
    oc.set_source_surface(scene_surf); oc.paint()
    oc = cairo.Context(out_surf)
    if not SHORT and scene not in ("title", "moral", "end"): K.caption(oc, lines[k][2])
    if lt < 0.35:
        q = lt / 0.35; oc.set_source_rgba(1, .97, .9, (1 - q) * 0.85); oc.paint()
        if k > 0: K.sparkles(oc, W / 2, H / 2, t, n=18, spread=800, seed=k)
    out_surf.flush()
    rgb = np.ndarray((H, W, 4), np.uint8, out_surf.get_data())[..., 2::-1].copy()
    if SHORT:
        fx = float(lines[k][3]) if len(lines[k]) > 3 else 960.0
        if k > 0 and lt < 0.6:
            pf = float(lines[k - 1][3]) if len(lines[k - 1]) > 3 else 960.0; fx = pf + (fx - pf) * (lt / 0.6)
        x0 = int(min(max(fx - 540, 0), W - 1080))
        win = Image.fromarray(rgb[:, x0:x0 + 1080])
        bg = win.resize((1080 // 6, 1080 // 6)).filter(ImageFilter.GaussianBlur(6)).resize((OW, OH), Image.BILINEAR)
        bg = Image.eval(bg, lambda v: v * 7 // 10)
        bg.paste(win, (0, 400))
        buf = np.zeros((OH, OW, 4), np.uint8); buf[..., 0:3] = np.asarray(bg)[..., ::-1]
        ba = bytearray(buf.tobytes())
        tsurf = cairo.ImageSurface.create_for_data(ba, cairo.FORMAT_RGB24, OW, OH)
        short_overlay(cairo.Context(tsurf), k); tsurf.flush()
        frame = K.post_any(np.frombuffer(ba, np.uint8).reshape(OH, OW, 4)[..., 2::-1].copy())
    else:
        frame = K.post(rgb)
    if want: Image.fromarray(frame).save(f"{OUT}_{f:05d}.png")
    else:
        try: ff.stdin.write(frame.tobytes())
        except BrokenPipeError: break
if ff:
    try: ff.stdin.close()
    except BrokenPipeError: pass
    ff.wait()
print("dur", round(TOTAL, 2))
