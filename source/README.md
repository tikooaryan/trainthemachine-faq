# Source

Everything that produced the page, the 3D scenes and the videos. The live page itself is a single self-contained file (`../index.html`); these are the pieces it was built from.

## `3d/` — the clay 3D engine and scenes

| File | What it does |
|---|---|
| `clay.js` | The engine (~8 KB). Each scene is described as maths (signed-distance functions: rounded boxes, spheres, capsules). A fragment shader traces one ray per pixel, adds soft shadows and contact shading, which is what gives the clay look. Handles resize, adaptive quality, 3D→screen projection for labels, and **recovers if the browser drops the graphics context** (fires `clayfail` if it can't). |
| `scenes.js` | Scenes for Q7 (next-word towers) and Q5 (taxi-fare model). |
| `scenes2.js` | Scenes for Q2, Q4, Q6, Q8, Q9, Q10, Q11, plus the 3D test face and network in the bias lab. |
| `scene.css` | Styles for scene labels, buttons, switches and cards. |

No libraries. WebGL 1, so it runs on older phones too. Each scene starts only when its answer is open **and** it is on or near the screen, and stops when scrolled away.

## `video/` — the narrated explainer videos

Every frame is drawn in Python (Pillow) at 1920×1080, 30 fps, piped to ffmpeg.

| File | What it does |
|---|---|
| `vkit.py` | Toolkit: voice generation (Kokoro TTS, voice `af_heart`, speed 0.84), timing from the real voice lengths, phrase subtitles, parallel scene rendering, music and final mix. |
| `vparts.py` | Reusable drawing: people, busts, icons, chips, taxi, clock, model card, title and end cards. |
| `v_*.py` | One script per video (Q2, Q4–Q11). Lines come from the approved answers. |
| `faq_video3.py`, `faq_parents.py` | The first two videos (Q3, Q1) and the shared drawing library. |
| `pad.py`, `mux.sh` | Soft pad music; voice + music mix with sidechain ducking, loudness to −16 LUFS. |
| `verify.py` | Samples frames and checks streams and loudness of a finished video. |

Run one video (needs ffmpeg, Pillow, `kokoro-onnx` with `kokoro-v1.0.onnx` + `voices-v1.0.bin`, and the Work Sans / Poppins font files referenced in `faq_video3.py`):

```bash
python3 v_talk.py info     # make the voice lines and print scene timings
python3 v_talk.py sheet    # contact sheet of key frames, to check layout before rendering
python3 v_talk.py all      # render every scene in parallel, mix, write the .mp4
```

Paths inside the scripts point to the build machine (`/home/claude/...`); change them to your own folders.

## `build/` — turning the source page into the release

| File | What it does |
|---|---|
| `build_test.py` | Joins `clay.js` + scenes into one script and builds a test page with every scene. |
| `embed.py` | Inlines that script and CSS into the source page. |
| `build.py` | Pre-renders all answers into the HTML (so search engines and AI crawlers read them without JavaScript), adds FAQPage structured data and meta tags, strips the internal review section. |
| `release.py` | Produces the two versions: the Vercel preview (noindex) and the drop-in folder for `trainthemachine.com/faq/` (canonical), with the link-preview image. The drop-in uses the site's own icons; the preview carries copies. |
