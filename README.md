<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="NYXON Video Skill: any video, any format, any topic, made and edited by your AI agent. A 16:9 booth video, a 9:16 photo reel and an edit timeline with a waveform">
</p>

<h1 align="center">NYXON Video Skill</h1>

<p align="center">
  The video-production skill for Claude Code and other AI agents:<br>
  give it a brief, a folder of clips or a recording, and get a finished reel, Short, YouTube episode or motion-graphics piece.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.2.0-a8b2ff?style=flat-square&labelColor=161a33" alt="Version 1.2.0">
  <img src="https://img.shields.io/badge/Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20any%20agent-a8b2ff?style=flat-square&labelColor=161a33" alt="Claude Code, Codex and any agent">
  <img src="https://img.shields.io/badge/engine-HyperFrames%20%2B%20FFmpeg-7d78ff?style=flat-square&labelColor=161a33" alt="Engine: HyperFrames and FFmpeg">
  <img src="https://img.shields.io/badge/language-English%20%C2%B7%20%D9%81%D8%A7%D8%B1%D8%B3%DB%8C-3ddc97?style=flat-square&labelColor=161a33" alt="English and Persian">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-f3f0e8?style=flat-square&labelColor=161a33" alt="MIT license"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README.fa.md">فارسی</a>
</p>

<p align="center">
  <a href="#what">What it is</a> ·
  <a href="#make">What you can make</a> ·
  <a href="#how">How it works</a> ·
  <a href="#showcase">Showcase</a> ·
  <a href="#start">Quick start</a> ·
  <a href="#prompts">Prompts</a> ·
  <a href="#footage">Editing your footage</a> ·
  <a href="#needs">What it installs</a> ·
  <a href="#tools">Tools and references</a> ·
  <a href="#map">Where things are</a> ·
  <a href="#license">License</a>
</p>

> **Free to use, change and share** under the [MIT license](LICENSE). The house styles are the ones the Nyxon team
> really works with; swap the brand kit for your own.

## <a name="what"></a>What it is

Making a good short video takes a dozen tools and a hundred small decisions: which seconds of which clip, where
to cut on the music, how big the captions, how loud the voice, whether the text sits under Instagram's buttons.

**NYXON Video Skill** gives your AI agent that whole playbook plus the scripts to execute it. You talk; the agent
looks at your footage, writes a timeline, builds it, renders an MP4, checks it (loudness, black frames, a contact
sheet it actually looks at) and changes exactly what you ask. It works like a hosted AI editor such as ChatCut,
but **locally, with your brand kit, in Persian or English, and your footage stays on your machine**. One optional
step, a second opinion from GPT, sends the question and a contact sheet to OpenAI through your own Codex sign-in.

It is not tied to one brand or topic: colours, logo, font and handles live in swappable **brand kits**. Under the
hood it uses [HyperFrames](https://github.com/heygen-com/hyperframes) (HTML + GSAP rendered frame-exactly to
video), FFmpeg, Whisper and a small set of Python/Node tools, all installed by one script.

## <a name="make"></a>What you can make

| | |
| --- | --- |
| **From your footage** | Instagram reels and stories, TikToks, YouTube Shorts, event recaps, before/after, photo reels with Ken Burns motion, stories turned into a reel. Beat-synced cuts, one colour grade across phone/drone/camera clips, captions, titles, end card. |
| **From a recording** | YouTube episodes, podcasts, interviews, talking heads, tutorials: pauses and «اِم / um» removed automatically from the transcript, punch-ins to hide jump cuts, word-by-word captions, lower thirds, chapter cards, Shorts clipped from the long version. |
| **From a brief** | Product launches, explainers, ads and offers, event invites, data and chart videos, kinetic typography, lyric videos, logo stings, website showcases, 60–90 s seamless booth loops. |
| **Any size** | 9:16, 4:5, 1:1, 16:9, 4K, cinema, LED walls (any `[W, H]`). One edit list rebuilds in several formats. |
| **Any language** | Persian done right (RTL, Vazirmatn, Persian digits, ZWNJ, mixed-direction lines) and English. |

The structure, pacing and numbers for every type are in [references/video-types.md](references/video-types.md).

## <a name="how"></a>How it works

<p align="center">
  <img src="./assets/readme/pipeline.svg" width="100%" alt="Your input goes to the agent with this skill, which builds with ffmpeg, renders with HyperFrames and runs QA, producing reels, TikToks, Shorts, stories, feed posts, square, YouTube, 4K and booth loops">
</p>

- **Look before cutting.** Every clip becomes a contact sheet of timestamped frames; the agent picks moments from
  what it sees, not by guessing.
- **One written timeline.** Footage edits live in `edit.json`; every revision ("shorter", "drop the third clip",
  "bigger title") is a small, reviewable change to it, then a rebuild.
- **Deterministic renders.** One paused GSAP timeline, seeded randomness, local assets only: the same project renders
  the same video every time, even offline.
- **Checked before you see it.** `qa.sh` measures duration, black frames, silences and loudness (≈ −16 LUFS) and writes
  a 12-frame contact sheet that the agent opens before telling you it's done.

## <a name="showcase"></a>Showcase

<p align="center">
  <img src="./assets/readme/showcase.svg" width="100%" alt="Frames from real videos made with this skill: an event story, a story with live footage, two photo reels, a story template, a 90-second booth loop, product scenes and a 16:9 template">
</p>

## <a name="styles"></a>House styles

Nine edit models shipped on the NYXON Instagram page are kept as recipes, so "make it like the previous ones" works:

| Style | Example | Length |
| --- | --- | --- |
| Tech explainer diagram | load balancer, CDN, DNS, rate limit, HTTP codes, database at 1B rows | 30–46 s |
| Algorithm / concept loop | cycle detection, OSI model, 15 networking concepts, batch vs stream | 10–22 s |
| Faceless voice explainer | «داکر به زبان ساده» — mascot + karaoke captions on the user's voice | 65 s |
| Talking head ↔ full-screen scenes | «۱۰ روز ۱۰ شغل» days 1–5 (gold shop, salon, real estate, dentist, bookshop) | 60–92 s |
| Talking head + overlay cards | «۱۰ روز ۱۰ شغل» days 6–10 (car, mobile, boutique, gym, spare parts) | 63–70 s |
| Beat montage (unzoom) | office and gym unzoom reels | 6–9 s |
| Strobe transition post | portfolio flash reel | 7.6 s |
| Brand promos | camera board, 30 years of web, wrong-vs-right pairs | 20–51 s |
| Brand overlays & language versions | logo/URL on a finished video, Turkish teaser | any |

Recipes: [`references/house-styles.md`](references/house-styles.md) · team feedback rules:
[`references/owner-preferences.md`](references/owner-preferences.md) · remaking someone's reel:
[`references/reference-remake.md`](references/reference-remake.md). New starters: `new-project.sh <dir> explainer`
and `new-project.sh <dir> talking-head`.

## <a name="start"></a>Quick start

**1. Get it:**

```bash
git clone https://github.com/nyxon-tech/nyxon-video-skill.git ~/nyxon-video-skill
```

**2. Install everything** (Node 22+, FFmpeg, Python, uv, headless Chrome, HyperFrames skills, Vazirmatn) and link
the skill into Claude Code:

```bash
bash ~/nyxon-video-skill/scripts/install-macos.sh      # or install-linux.sh
```
```powershell
powershell -ExecutionPolicy Bypass -File $HOME\nyxon-video-skill\scripts\install-windows.ps1
```

**3. Check:**

```bash
bash ~/nyxon-video-skill/scripts/doctor.sh
```

**4. Ask** Claude Code, in any folder:

```text
Use the nyxon-video skill. Make a 20-second reel from the clips in ~/Desktop/opening,
cut on the beat, hook title "Our second branch is open", logo at the end.
```

Total beginner? Follow [docs/getting-started.md](docs/getting-started.md) step by step
([فارسی](docs/getting-started.fa.md)). Other agents (Codex, Cursor, …): point them at [`SKILL.md`](SKILL.md); it is
plain Markdown and scripts.

## <a name="prompts"></a>Prompts

```text
Edit ~/Desktop/talk.mov for TikTok: remove pauses and ums, punch in on every other cut, captions, max 60 s.
Edit ~/Desktop/episode12.mp4 for YouTube: chapters, captions, my name as a lower third, subscribe end card.
Turn these 10 photos into a 15 s reel with the dish name and price on each, calm music, address at the end.
Find three 30–45 s Shorts in this 40-minute podcast and build them vertical with captions.
A 20 s 9:16 launch video for our app: problem → solution → 3 features → "try it free". Screenshot our site.
A 60 s seamless loop for our booth TV: company intro, 4 products, phone number and QR.
```

The full library, grouped by video type and industry, with revision phrases:
**[prompts/prompts.en.md](prompts/prompts.en.md)** · **[prompts/prompts.fa.md](prompts/prompts.fa.md)**.

## <a name="footage"></a>Editing your footage

```bash
python3 -I scripts/ingest.py ~/Desktop/footage work/manifest.json --scenes          # contact sheets per clip
uv run --with librosa python -I scripts/beats.py song.mp3 work/beats.json             # cut points
uv run --with faster-whisper python -I scripts/transcribe.py talk.mp4 work/talk.words.json --lang fa
python3 -I scripts/autocut.py work/talk.words.json talk.mp4 work/edit.json --format youtube   # speech: cut pauses
uv run --with pillow --with pillow-heif python -I scripts/build_edit.py work/edit.json ~/videos/my-reel
bash scripts/render.sh ~/videos/my-reel My-Reel                                       # render + QA
```

```json
{
  "format": "reel", "brand": "neutral", "grade": "punchy", "beats": "beats.json",
  "music": { "src": "song.mp3", "start": 32, "duck": 0.3 },
  "clips": [
    { "src": "IMG_0412.MOV", "in": 4.2, "out": 6.4, "focus": [0.5, 0.35], "zoom": "in" },
    { "src": "shop.jpg", "duration": 1.4, "motion": "left", "text": "شعبهٔ جدید" },
    { "src": "owner.mp4", "in": 8.5, "out": 14, "audio": true }
  ],
  "titles": [{ "start": 0.1, "end": 2.4, "text": "افتتاحیهٔ شعبهٔ دوم", "style": "hook" }],
  "captions": { "words": "owner.words.json", "media": "owner.mp4" },
  "end_card": { "cta": "آدرس در پروفایل" }
}
```

iPhone HEVC, 4K, 60 fps, rotated clips and HEIC photos are converted automatically; originals are never touched.
Every key is documented in [references/footage-editing.md](references/footage-editing.md).

## <a name="needs"></a>What it installs

| Need | Why | Installed by |
| --- | --- | --- |
| [Node.js 22.19+](https://nodejs.org) | HyperFrames CLI, capture scripts | installers (`brew` / NodeSource / `winget`) |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) with libx264 + libmp3lame | cutting, reframing, grading, mixing, QA | installers |
| Python 3 + [uv](https://github.com/astral-sh/uv) | ingest, edit builder, music, beats, transcripts — libraries fetched on demand | installers |
| [HyperFrames](https://github.com/heygen-com/hyperframes) + its agent skills | the render engine and its manual (`npx hyperframes skills update`) | installers |
| [GSAP](https://github.com/greensock/GSAP) 3.14 | animation timeline — **bundled** in `assets/vendor/` | already here |
| [Vazirmatn](https://github.com/rastikerdar/vazirmatn) | Persian + Latin font — **bundled** in `assets/fonts/` (OFL) | already here, also copied to your system fonts |
| headless Chrome + [puppeteer-core](https://github.com/puppeteer/puppeteer) | rendering fallback, screenshots, live WebGL capture | installers |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) · [librosa](https://github.com/librosa/librosa) · Pillow | captions and auto-cut · beat detection · photos/HEIC | `uv run --with …` on first use |
| Optional: [Codex CLI](https://github.com/openai/codex), signed in | art direction and a critique from GPT (`scripts/gpt.mjs`); without it the agent reviews the sheet itself | you: ChatGPT desktop app or `npm i -g @openai/codex`, then `codex login` |
| Git + [GitHub CLI](https://cli.github.com) | getting and updating this skill | installers |

`scripts/doctor.sh` checks all of it read-only and prints the fix for anything missing.

## <a name="tools"></a>Tools and references

The skill knows when to reach beyond itself. [references/tools-and-tech.md](references/tools-and-tech.md) is a
checked catalog of **100+ tools**, each with its link and when to use it:

| | |
| --- | --- |
| **Code video engines** | HyperFrames, Remotion (+ its agent skills), Motion Canvas, Revideo, Manim, Theatre.js, Blender |
| **Animation libraries** | GSAP, Lottie / dotLottie, Rive, three.js, PixiJS, p5.js, anime.js, Motion |
| **Click-to-edit AI editors** | ChatCut, CapCut, Descript, Opus Clip, Canva — and where this skill does the same locally |
| **Footage and pipelines** | FFmpeg, MoviePy, editly, LosslessCut, PySceneDetect, OBS, Kdenlive, Shotcut, DaVinci Resolve |
| **Speech, voice, music** | faster-whisper, whisper.cpp, WhisperX · ElevenLabs, Piper, Kokoro, F5-TTS · Suno, Udio, Lyria, Stable Audio, MusicGen |
| **AI video, image, avatars** | Veo, Runway, Kling, Luma, Pika, Seedance, Hailuo · Wan, LTX-Video, HunyuanVideo · ComfyUI · FLUX · HeyGen, Synthesia, LivePortrait · Real-ESRGAN, rembg, RIFE |
| **Agent skills and lists** | HyperFrames skills, Remotion skills, OpenMontage, agent-video-toolkit, motion-graphics skills, anthropics/skills, awesome-claude-code |
| **Stock and free assets** | Pexels, Pixabay, Unsplash, Mixkit, Freesound, Coverr, Lucide, Tabler, Simple Icons, Google Fonts |

Production lessons from the HyperFrames skills (captions grouping, seams, motion and mix numbers) are folded into
[references/craft.md](references/craft.md).

## <a name="map"></a>Where things are

| Path | What |
| --- | --- |
| [`SKILL.md`](SKILL.md) | The entry point the agent reads: routing, brief, build, check, deliver, hard rules. |
| [`references/`](references/README.md) | House styles (9 recipes in `styles/`), owner feedback rules, reference remakes, ad videos, GPT as co-director, ChatCut, iPhone HDR, Instagram delivery, video types, footage editing, motion graphics, craft numbers, formats, Persian RTL, audio, capture, render/QA, revisions, brand kits, troubleshooting, tools catalog. |
| [`scripts/`](scripts) | `doctor` · installers · `new-project` · `ingest` · `beats` · `transcribe` · `autocut` · `build_edit` · `synth_bgm` · `story_score` · `master_audio` · `master_social` · `safezone_check` · `remix_audio` · `screenshot` · `gpt` (ask GPT) · `capture_webgl` · `render` · `qa`; [`reel-kit/`](scripts/reel-kit) for talking heads, iPhone HDR and ChatCut. |
| [`templates/`](templates) | Brand-neutral `story-9x16` (15 s), `landscape-16x9` (20 s, loopable), `explainer-reel-9x16` (tech reel look) and `talking-head-overlay` (transparent series layer). |
| [`components/`](components) | X-assembly outro, word-by-word narration and karaoke captions. |
| [`brands/`](brands) | Brand kits: `neutral`, `nyxon`. Copy one to add a client. |
| [`prompts/`](prompts) | Ready prompts in Persian and English. |
| [`examples/`](examples) | Two shipped NYXON projects: a 15 s expo story and a 90 s booth loop. |
| [`docs/`](docs) | Beginner guides (English, Persian). |
| [`assets/`](assets) | Vazirmatn (OFL), bundled GSAP, README art and its generator. |

### Working rules

1. Never modify the user's original media; everything is cut into the project.
2. Only the user's media, generated music or properly licensed stock/AI output. No third-party logos or ads that
   weren't asked for; no downloading where a site forbids it; never bypass a CAPTCHA.
3. Revisions change only what was asked.
4. Look at the contact sheet before saying it's done, and report anything QA flagged.

## <a name="license"></a>License

[MIT](LICENSE) © 2026 NYXON: use it, change it, share it, also in paid work; keep the copyright notice.

Parts made by others keep their own licenses, listed in [`THIRD_PARTY.md`](THIRD_PARTY.md): Vazirmatn, GSAP and
HyperFrames. The license does not cover the NYXON name and logo (`brands/nyxon/`): put your own brand kit on your videos.

---

<p align="center">
  <a href="https://nyxon.tech"><img src="./assets/readme/built-by-nyxon.svg" width="250" alt="Built by Nyxon"></a>
</p>
