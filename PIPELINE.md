# Knowledge Balloons video pipeline (colourful storybook style)

Everything needed to make a story or Short from scratch on a fresh Linux machine.

## Setup
    pip install cairocffi pillow numpy piper-tts
    apt-get install -y ffmpeg fonts-noto-core libcairo2

## Make a video
1. Write `kit/stories/<name>.json`:
   `{"scenes": "stories/<scenes>.py", "voice": "hi_IN-priyamvada-medium", "font": "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf",
     "title": "...", "labels": {"moral": "...", "moral_text": "...", "brand": "नॉलेज बैलून्स", "sub": "सब्सक्राइब करो!"},
     "lines": [[scene, speaker, caption_text, focus_x(optional, Shorts)], ...]}`
   No emoji in titles or captions (the font can't draw them).
2. Reuse a scenes file (`stories/akbar_birbal.py`: title, court*, river*, yard*, moral, end) or write a new one:
   `from kbstyle import *` and define `draw(c, scene, t, lt, d, speaker, k, R)` on a 1920x1080 canvas.
   Use the kit: `person()` (big-eyed characters, moods smile/happy/sad/angry/neutral, talk=R.tk(name)),
   `balloon()` (smiling mascot balloons), `bg_court/bg_river/bg_yard/magic_bg`, `light_shafts`, `motes`,
   `sparkles`, `star4`, `confetti`, `glow`, `lamp`, `fire`, `butterfly`, gradients `vgrad`, `cached()` for static layers.
   Keep it bright: saturated colours, a light source with glow, particles, and an effect on key moments.
   Keep characters above y=900 in stories (captions sit below).
3. `python kit/tts.py kit/stories/<name>.json /tmp/aud` (add `--short` for Shorts)
4. `python kit/render.py kit/stories/<name>.json out.mp4 /tmp/aud` (add `--short` for a 9:16 Short).
   Check a few stills first: `KB_FRAMES=30,600 python kit/render.py ...` writes PNGs.

5. Faster, several videos at once: put narration in `/tmp/w/<name>/`, then `python kit/render_fast.py /tmp/out /tmp/w name1 name2 ...`
   (300-frame chunks on every core; names starting `short-` render 9:16; about 8 min for 1 story + 4 Shorts on 4 cores).

Voices in `voices/`: Hindi `hi_IN-priyamvada-medium`, English `en_US-hfc_female-medium` (also `en_US-amy-medium`).
Speed: about 20 min for a 2.5-minute story, 5 min for a 30 s Short on 4 cores.

## Upload
Commit the mp4 under `videos/YYYY-MM-DD/`, push, and pass
`https://raw.githubusercontent.com/anuragmeo/knowledge-balloons-videos/main/videos/...mp4`
as the video file to Zapier YouTube "Upload Video" (made_for_kids true, privacy public).
