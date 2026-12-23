# Render one or more videos in 300-frame chunks, one worker per CPU core, then join and add the narration.
#   python render_fast.py out_dir audio_root name1 name2 ...
# name = kit/stories/<name>.json with narration in audio_root/<name>/ ; names starting "short-" render 9:16.
import sys, os, json, wave, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); out, aud, names = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(out, exist_ok=True); tmp = tempfile.mkdtemp(); jobs = []; parts = {}
for n in names:
    short = n.startswith("short"); N = len(json.load(open(f"{HERE}/stories/{n}.json"))["lines"]); T = .8 if short else 1.0
    for i in range(N):
        with wave.open(f"{aud}/{n}/{i}.wav") as w: T += w.getnframes() / w.getframerate() + (.35 if short else .45)
    parts[n] = []
    for j, a in enumerate(range(0, int(T * 30), 300)):
        p = f"{tmp}/{n}_{j:03d}.mp4"; parts[n].append(p); jobs.append((n, short, a, p))
def one(job):
    n, short, a, p = job
    subprocess.run([sys.executable, f"{HERE}/render.py", f"{HERE}/stories/{n}.json", p, f"{aud}/{n}"] + ["--short"] * short,
                   env=dict(os.environ, KB_RANGE=f"{a},{a + 300}", OMP_NUM_THREADS="1"), check=True, stdout=subprocess.DEVNULL)
    print("done", n, a, flush=True)
with ThreadPoolExecutor(os.cpu_count()) as ex: list(ex.map(one, jobs))
for n in names:
    open(f"{tmp}/{n}.txt", "w").write("".join(f"file '{p}'\n" for p in parts[n]))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/{n}.txt", "-i", f"{aud}/{n}/voice.wav",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "apad", "-shortest", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", f"{out}/{n}.mp4"], check=True)
    print("joined", n, flush=True)
