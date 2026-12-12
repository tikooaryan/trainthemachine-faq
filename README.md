<p align="center"><img src="docs/banner.jpg" alt="Train the Machine FAQ: questions parents and teachers ask about AI" width="100%"></p>

# Train the Machine · FAQ

**An FAQ that teaches while it answers.** Eleven questions parents, teachers, schools and students ask about [Train the Machine](https://trainthemachine.com), a browser-based AI-literacy platform for Classes 6–8 (CBSE and ICSE). Every answer comes with a short narrated video, and nine come with a live 3D scene you can play with.

**Live preview:** https://trainthemachine-faq.vercel.app  
**Status:** draft for review by Train the Machine. Its final home is `trainthemachine.com/faq/`.

---

## What's on the page

<p align="center"><img src="docs/live-hero.jpg" alt="Top of the page with the 3D bias lab" width="49%"> <img src="docs/live-answer-video.jpg" alt="An open answer with its video" width="49%"></p>

<p align="center"><img src="docs/live-mobile.jpg" alt="On a phone: the top of the page, and a live 3D scene inside an answer" width="62%"><br><sub>On a phone: the top of the page, and a live 3D scene inside an answer.</sub></p>

- **A bias lab at the top.** Train a tiny model on happy yellow faces and sad blue faces, then show it a blue smiling face. It says "sad", very sure. The model and test face are clay 3D; the face nods when the model is right and shakes its head when it's wrong.
- **Eleven answers**, each built the same way:

<p align="center"><img src="docs/diagram-answer.png" alt="How each answer is built: question, lead line, narrated video, full answer, live 3D scene, pause and reflect, button to trainthemachine.com" width="72%"></p>

| # | Question | For | Video | 3D scene |
|---|---|---|---|---|
| 1 | My child already uses ChatGPT. Why does she need to learn how AI works? | Parents | 1:34 | — |
| 2 | How should I talk to my child about AI? | Parents | 1:01 | Dinner-table question cards that flip |
| 3 | We already have AI textbooks. Why would we need this? | Teachers | 1:43 | — |
| 4 | I'm not an AI expert. Can I still teach this? | Teachers | 1:09 | The lesson kit, tap each item |
| 5 | Does my child need to know coding or advanced maths? | Parents | 1:11 | Taxi-fare model that learns rush hour |
| 6 | How does it fit CBSE, ICSE and the new CBSE AI curriculum? | Schools | 1:26 | Courses landing on Classes 6, 7, 8 |
| 7 | Will my child actually understand how tools like ChatGPT work? | Parents | 1:20 | Next-word prediction towers |
| 8 | What will I actually do in a lesson? | Students | 1:05 | An agent learning to cross a river |
| 9 | Will this make my child even more hooked on screens? | Parents | 1:15 | Endless feed vs a lesson that ends |
| 10 | My child gets excited at first, then loses interest. How do you keep the spark alive? | Parents | 1:18 | A spark that grows with each surprise |
| 11 | How is it different from free tools like Teachable Machine or Code.org? | Schools | 1:09 | One island vs a journey |

## The 3D scenes

<p align="center">
<img src="docs/scene-next-word.gif" alt="Next-word towers: tap a word, the AI predicts again" width="32%">
<img src="docs/scene-river-agent.gif" alt="River agent: falls with little training, crosses with more" width="32%">
<img src="docs/scene-journey.gif" alt="One island becomes a journey of islands" width="32%">
</p>

<p align="center"><img src="docs/scenes.png" alt="All nine 3D scenes" width="100%"></p>

They look like clay because of how they're drawn, not because of models or textures:

<p align="center"><img src="docs/diagram-3d.png" alt="How the clay look is made: scene described as maths, graphics chip traces one ray per pixel, soft shadows and contact shading, canvas, with web-text labels pinned on top" width="100%"></p>

- **No libraries, about 52 KB of source** for the engine and all scenes. Sharp on any screen, because nothing is a picture.
- **Light on phones.** A scene runs only while its answer is open and it's on or near the screen; it redraws only while something moves; it lowers its own resolution if a device is slow. It respects "reduce motion".
- **Self-healing.** If the browser takes the graphics away (low memory, sleep, driver reset), the scene rebuilds itself; if it can't, it restarts with a fresh canvas. If the bias lab's 3D fails, it falls back to a flat version, so nothing is ever blank.
- Words and numbers are real HTML on top of the canvas, so they stay crisp and screen readers can read them.

<p align="center"><img src="docs/live-3d-scene.jpg" alt="The taxi-fare scene on the live page, with its time slider and switch" width="80%"><br><sub>On the live page: with "Teach it the time of day" switched on, the AI guesses ₹329 for a 6:30 pm ride that really costs ₹325.</sub></p>

## The videos

<p align="center"><img src="docs/videos.png" alt="Frames from the nine newer explainer videos" width="100%"></p>

Eleven narrated explainers, 1–1.75 minutes each, 1080p, with phrase subtitles. Each script is drawn from the approved written answer.

<p align="center"><img src="docs/diagram-video.png" alt="How the videos are made: script from the approved answer, AI voice, scene timing from the voice, frames drawn in Python, ffmpeg, voice plus soft music, MP4 with subtitles" width="100%"></p>

Videos load only when someone taps play, so the page itself stays light (128 KB of HTML, CSS and JavaScript).

## Built for search and AI answers

- **All eleven answers are in the HTML itself**, so Google and AI crawlers (Gemini, ChatGPT, AI Overviews) can read them without running JavaScript.
- **FAQPage structured data** (JSON-LD), meta description, Open Graph and Twitter tags, and a link-preview image for WhatsApp, LinkedIn and X.
- The **Vercel preview is `noindex`** on purpose, so it never competes with the real page on trainthemachine.com. The drop-in version carries a canonical link to `trainthemachine.com/faq/`.

## How it's delivered

<p align="center"><img src="docs/diagram-deploy.png" alt="How the site is delivered: source page, release build, this repo, Vercel on every push to main, and a drop-in folder for trainthemachine.com/faq/" width="100%"></p>

## What's in this repo

```
index.html            the whole page: answers, styles, 3D engine and scenes, in one file
media/                11 videos (.mp4) and their cover images (.jpg)
og.jpg                link-preview image (1200×630)
favicon.svg/.ico, apple-touch-icon.png
404.html              branded "page not found"
vercel.json           caching and security headers
docs/                 the images and GIFs in this README
source/               the 3D engine, the video scripts and the build scripts (see source/README.md)
```

## Run it locally

```bash
git clone https://github.com/tikooaryan/trainthemachine-faq.git
cd trainthemachine-faq
python3 -m http.server 8000
# open http://localhost:8000
```

## Put it on trainthemachine.com

1. Upload the drop-in `faq/` folder so the page lives at `https://trainthemachine.com/faq/`.
2. Add `/faq/` to `sitemap.xml` and link to it from the menu or footer.
3. In Google Search Console: URL Inspection → paste the URL → Request indexing.
4. Test the structured data at https://search.google.com/test/rich-results

## Open items

- Q7 says students learn the ideas behind ChatGPT. Train the Machine to confirm the course covers how chatbots and language models work, before this goes live on its own site.
- The page collects no personal data. There's no sign-up, and it uses no cookies or analytics.

## Credits

Project by **Aryan Tikoo** (IISc Bangalore) for **Train the Machine**.  
Fonts: Fraunces, Work Sans and Caveat (SIL Open Font License). Voice: Kokoro TTS (Apache 2.0).

Content, brand and course material © Train the Machine. Shared for review; please ask before reusing.
