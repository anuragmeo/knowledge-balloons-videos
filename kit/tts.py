# Make narration for a story/Short json with Piper.
#   python tts.py story.json audio_dir [--short]
# Writes audio_dir/0.wav..N.wav (one per line, caption text spoken) and audio_dir/voice.wav
# (all lines joined, with the same gap render.py uses: 0.45 s for stories, 0.35 s for Shorts).
# Voice comes from the json "voice" key, e.g. "hi_IN-priyamvada-medium" or "en_US-hfc_female-medium";
# the .onnx files live in ../voices/. Optional "speak" as a 5th line element overrides the spoken text.
import sys, os, json, wave, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; short = "--short" in sys.argv
os.makedirs(out, exist_ok=True)
model = os.path.join(HERE, "..", "voices", cfg["voice"] + ".onnx")
gap = 0.35 if short else 0.45
parts, sr = [], 22050
for i, ln in enumerate(cfg["lines"]):
    txt = ln[4] if len(ln) > 4 else ln[2]
    subprocess.run([sys.executable, "-m", "piper", "-m", model, "-f", f"{out}/{i}.wav", "--length-scale", str(cfg.get("speed", 1.05))],
                   input=txt.encode(), check=True, stderr=subprocess.DEVNULL)
    with wave.open(f"{out}/{i}.wav") as w:
        sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    parts += [a, np.zeros(int(gap * sr), np.int16)]
with wave.open(f"{out}/voice.wav", "wb") as o:
    o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(np.concatenate(parts).tobytes())
print("lines", len(cfg["lines"]))
