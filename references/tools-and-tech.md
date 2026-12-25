# Tools, technologies and references — the catalog

What to reach for, by job. ★ = used by this skill's own pipeline. Open-source entries link to their GitHub repo
(all checked when this catalog was written); hosted products link to their own site. Prices and limits change —
check before recommending a paid plan. Prefer local/open tools when the user's footage is private.

> **Picking quickly:** designed video from text → HyperFrames ★ (or Remotion if the team writes React).
> Edit the user's footage → this skill's footage pipeline ★, or ChatCut / CapCut / Descript if they want to click.
> Something that must be filmed or a person who must talk → an AI video/avatar tool, then edit the result here.

## 1. Video engines you drive with code

| Tool | What it is | When |
|---|---|---|
| ★ [HyperFrames](https://github.com/heygen-com/hyperframes) | HTML + CSS + GSAP rendered frame-accurately to MP4 by HeyGen. CLI: `npx hyperframes`. Needs Node 22.19+ and FFmpeg. | Default engine: motion graphics, promos, captions, loops, overlays on footage. Agent-friendly (plain HTML). |
| [HyperFrames community skills](https://github.com/heygen-com/hyperframes-community-skills) | Extra community skills/workflows for HyperFrames. | Browse for styles before building from scratch. |
| [HyperFrames Studio](https://hyperframes.studio) | Hosted editor/app for HyperFrames projects. | Visual timeline tweaks, sharing. |
| [Remotion](https://github.com/remotion-dev/remotion) | Videos as React components; render locally or on Lambda. Check its licence (companies above a size need a paid licence). | React teams, data-driven batches, programmatic personalised video. |
| [Remotion agent skills](https://github.com/remotion-dev/skills) | Official Remotion skills for coding agents (`npx skills add remotion-dev/skills`). | When the project is Remotion. |
| [Remotion prompt-to-motion-graphics template](https://github.com/remotion-dev/template-prompt-to-motion-graphics-saas) | Starter SaaS that turns prompts into motion graphics. | Building your own prompt→video product. |
| [Motion Canvas](https://github.com/motion-canvas/motion-canvas) | TypeScript, generator-based animation with an editor. | Explainers, code/diagram animation. |
| [Revideo](https://github.com/midrender/revideo) | Motion Canvas fork focused on rendering via API. | Programmatic templated renders. |
| [Manim (community)](https://github.com/ManimCommunity/manim) · [3b1b/manim](https://github.com/3b1b/manim) | Python maths animation engine. | Maths, physics, algorithm explainers. |
| [Theatre.js](https://github.com/theatre-js/theatre) | Keyframe editor for web animation and three.js. | Hand-tuned 3D/web motion. |
| [Blender](https://github.com/blender/blender) | Full 3D suite with a Python API and its own video editor. | 3D product shots, logo reveals, camera moves. |

## 2. Animation and graphics libraries (inside a composition)

| Library | Use for |
|---|---|
| ★ [GSAP](https://github.com/greensock/GSAP) | The timeline HyperFrames seeks. Free (incl. plugins) since 2025. Bundled at `assets/vendor/gsap.min.js`. |
| [Lottie web](https://github.com/airbnb/lottie-web) · [dotLottie web](https://github.com/LottieFiles/dotlottie-web) | After Effects animations exported as JSON/.lottie; huge free library on LottieFiles. |
| [Rive](https://github.com/rive-app/rive-wasm) | Interactive vector animations with state machines. |
| [three.js](https://github.com/mrdoob/three.js) | 3D scenes, globes, particles (drive from the GSAP time, not `requestAnimationFrame`). |
| [PixiJS](https://github.com/pixijs/pixijs) | Fast 2D WebGL sprites and particles. |
| [p5.js](https://github.com/processing/p5.js) | Generative art backgrounds. |
| [anime.js](https://github.com/juliangarnier/anime) · [Motion](https://github.com/motiondivision/motion) · [Animate.css](https://github.com/animate-css/animate.css) | Other web animation libraries — useful as references; in HyperFrames, port the motion to GSAP. |
| Icons: [Lucide](https://github.com/lucide-icons/lucide) · [Tabler](https://github.com/tabler/tabler-icons) · [Iconify](https://github.com/iconify/iconify) · [Simple Icons](https://github.com/simple-icons/simple-icons) (brand logos — trademark rules apply) | Inline SVG icons. |
| Fonts: ★ [Vazirmatn](https://github.com/rastikerdar/vazirmatn) · [Google Fonts](https://github.com/google/fonts) · [fontTools](https://github.com/fonttools/fonttools) (subsetting) | Persian default; subset fonts for SVG/README art. |

## 3. Footage editing, conversion, pipelines

| Tool | What it is | When |
|---|---|---|
| ★ [FFmpeg](https://github.com/FFmpeg/FFmpeg) ([Windows builds](https://github.com/FFmpeg-Builds/FFmpeg-Builds)) | Everything: cut, scale, crop, grade, mix, loudness, QA. | Always. This skill's `build_edit.py`, `master_audio.sh`, `qa.sh` are FFmpeg. |
| [ffmpeg-python](https://github.com/kkroening/ffmpeg-python) | Python bindings for building filter graphs. | Complex graphs in Python. |
| [MoviePy](https://github.com/Zulko/moviepy) | Python video editing. | Quick scripted edits, batch jobs. |
| [editly](https://github.com/mifi/editly) | Declarative JSON → video (Node). | Simple slideshows/edits from JSON. |
| [LosslessCut](https://github.com/mifi/lossless-cut) | Desktop app for instant lossless trims. | Trim huge recordings before ingesting. |
| [PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | Shot/scene boundary detection. | Long footage, finding cuts. (`ingest.py --scenes` uses FFmpeg's detector.) |
| [OBS Studio](https://github.com/obsproject/obs-studio) | Screen and camera recording/streaming. | Recording demos, talking heads. |
| [Kdenlive](https://github.com/KDE/kdenlive) · [Shotcut](https://github.com/mltframework/shotcut) · [OpenShot](https://github.com/OpenShot/openshot-qt) | Free desktop NLEs. | When a human wants to finish by hand. |
| [DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve) | Pro editing, colour, Fairlight audio (free tier). | Colour-critical or long-form work. |
| [Adobe Premiere Pro](https://www.adobe.com/products/premiere.html) · [After Effects](https://www.adobe.com/products/aftereffects.html) | Industry NLE and motion design. | Teams already on Adobe. |
| [Aegisub](https://github.com/Aegisub/Aegisub) | Subtitle timing/styling editor. | Hand-fixing .srt/.ass captions. |

## 4. Click-to-edit AI editors (no code) — "ChatCut and friends"

| Tool | What it does | Relation to this skill |
|---|---|---|
| [ChatCut](https://chatcut.io) | Browser editor you talk to: cuts, captions, motion graphics, voiceover; also a ChatGPT app. | Same idea as this skill's footage pipeline — here it runs locally, with your brand kit, Persian captions and no upload. Use ChatCut when the user wants a hosted UI. |
| [CapCut](https://www.capcut.com) | Mobile/desktop editor with templates, auto-captions, effects. | Fast social edits by hand; export our renders into it for trending audio. |
| [Descript](https://www.descript.com) | Edit video by editing the transcript; filler-word removal, Studio Sound. | Podcasts/interviews. Our `transcribe.py` + `edit.json` does the transcript-driven cut locally. |
| [Opus Clip](https://www.opus.pro) | Auto-cuts long videos into short clips. | Repurposing webinars/podcasts. |
| [Canva video](https://www.canva.com/video-editor/) | Template-based design and video. | Non-designers making quick posts. |
| [HyperFrames connector for Claude](https://claude.com/connectors/hyperframes-heygen) | Use HyperFrames/HeyGen from Claude without a local setup. | When the user can't install Node/FFmpeg. |

## 5. Speech → text (captions, transcript-driven edits)

| Tool | Notes |
|---|---|
| ★ [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | What `transcribe.py` uses: fast, word timestamps, VAD. Persian works (`large-v3` best). |
| [OpenAI Whisper](https://github.com/openai/whisper) | Reference implementation. |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | C/C++ port; fast on Apple Silicon, no Python. |
| [WhisperX](https://github.com/m-bain/whisperX) | Better word alignment + speaker diarisation. |

## 6. Text → speech and voice

| Tool | Notes |
|---|---|
| [ElevenLabs](https://elevenlabs.io) ([Python SDK](https://github.com/elevenlabs/elevenlabs-python)) | Best-sounding hosted voices, multilingual incl. Persian; voice cloning (only with consent). |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | Fast local TTS (successor to the archived rhasspy/piper); check for a Persian voice model. |
| [Kokoro](https://github.com/hexgrad/kokoro) | Small, high-quality local TTS (English-first). |
| [F5-TTS](https://github.com/SWivid/F5-TTS) · [Chatterbox](https://github.com/resemble-ai/chatterbox) · [Fish Speech](https://github.com/fishaudio/fish-speech) · [OpenVoice](https://github.com/myshell-ai/OpenVoice) · [ChatTTS](https://github.com/2noise/ChatTTS) · [Coqui TTS](https://github.com/coqui-ai/TTS) | Open voice models/cloning; quality and language support vary — test Persian first. |
| HeyGen/HyperFrames `media-use` skill | Voiceover + avatars from inside the HyperFrames workflow. |

## 7. Music and sound

| Tool | Notes |
|---|---|
| ★ `scripts/synth_bgm.py` | Licence-free generated bed (numpy/scipy), risers and hits on your scene times, loopable. |
| ★ [librosa](https://github.com/librosa/librosa) | Beat tracking in `beats.py`. |
| [Suno](https://suno.com) · [Udio](https://www.udio.com) | Full songs from prompts — check the plan's commercial-use terms. |
| [Google Lyria / MusicFX](https://deepmind.google/models/lyria/) | Instrumental generation. |
| [Stable Audio](https://stableaudio.com) · [stable-audio-tools](https://github.com/Stability-AI/stable-audio-tools) | Music/SFX generation, hosted or local. |
| [AudioCraft / MusicGen](https://github.com/facebookresearch/audiocraft) · [ACE-Step](https://github.com/ACE-Music/ACE-Step-1.5) | Local music generation models. |
| Stock: [Pixabay Music](https://pixabay.com/music/) · [Mixkit](https://mixkit.co) · [Freesound](https://freesound.org) (check each file's CC licence) · [YouTube Audio Library](https://studio.youtube.com) | Free music and SFX. |

## 8. AI video, image and avatars (for what can't be built in HTML)

| Tool | Notes |
|---|---|
| Hosted video: [Google Veo](https://deepmind.google/models/veo/) · [Runway](https://runwayml.com) · [Kling](https://klingai.com) · [Luma Dream Machine](https://lumalabs.ai) · [Pika](https://pika.art) · [Seedance (ByteDance)](https://seed.bytedance.com) · [Hailuo (MiniMax)](https://hailuoai.video) | B-roll, establishing shots, product-in-scene. Generate 5–10 s shots from a start frame ([gpt-codirector.md](gpt-codirector.md)), then cut them in `edit.json` like any footage. OpenAI Sora closed in 2026 (app 26 April, API 24 September); ChatGPT makes the frames, not the video. |
| Open video models: [Wan 2.1](https://github.com/Wan-Video/Wan2.1) · [LTX-Video](https://github.com/Lightricks/LTX-Video) · [HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo) · [CogVideo](https://github.com/zai-org/CogVideo) · [Open-Sora](https://github.com/hpcaitech/Open-Sora) · [FramePack](https://github.com/lllyasviel/FramePack) | Local generation (needs a strong GPU). |
| UIs: [ComfyUI](https://github.com/Comfy-Org/ComfyUI) (+ [WanVideoWrapper](https://github.com/kijai/ComfyUI-WanVideoWrapper)) · [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) | Node-graph pipelines for image/video models. |
| Images: [FLUX](https://github.com/black-forest-labs/flux) · Midjourney · GPT-image · Imagen · [Ideogram](https://ideogram.ai) (good at text) | Backgrounds, product scenes, illustrations. Never fake real people or real customers. |
| Avatars / talking heads: [HeyGen](https://www.heygen.com) · [Synthesia](https://www.synthesia.io) · open: [LivePortrait](https://github.com/KlingAIResearch/LivePortrait) · [SadTalker](https://github.com/OpenTalker/SadTalker) · [Hallo](https://github.com/fudan-generative-vision/hallo) · [EchoMimic v2](https://github.com/antgroup/echomimic_v2) | Presenter videos. Only with the person's consent; label as AI where required. |
| Lip-sync: [Wav2Lip](https://github.com/Rudrabha/Wav2Lip) · [LatentSync](https://github.com/bytedance/LatentSync) | Dubbing a filmed person into another language (consent!). |
| Cleanup: [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) (upscale) · [rembg](https://github.com/danielgatis/rembg) (cut-outs) · [RIFE](https://github.com/hzwer/ECCV2022-RIFE) / [Flowframes](https://github.com/n00mkrad/flowframes) (slow-motion / frame interpolation) | Fix low-res photos, product cut-outs, smooth slow-mo. |
| Stock footage/photos: [Pexels](https://www.pexels.com) · [Pixabay](https://pixabay.com) · [Unsplash](https://unsplash.com) · [Mixkit](https://mixkit.co) · [Coverr](https://coverr.co) | Free B-roll. Credit when asked; no trademarked products in shot unless it's the client's. |

## 9. Capture and automation

| Tool | Notes |
|---|---|
| ★ [Puppeteer](https://github.com/puppeteer/puppeteer) | `screenshot.mjs` and `capture_webgl.mjs` (deterministic frame capture of live sites/WebGL). |
| [Playwright](https://github.com/microsoft/playwright) | Alternative browser automation; good for scripted UI demos. |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Download media **only** where the user owns it or the site's terms allow. |
| [GitHub Unwrapped](https://github.com/remotion-dev/github-unwrapped) | Example of large-scale personalised video (Remotion). |

## 10. Agent skills, plugins and awesome lists (for Claude Code and other agents)

| Repo | What |
|---|---|
| ★ [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) skills | `/hyperframes`, `/hyperframes-cli`, `/hyperframes-registry` (≈450 blocks), `/media-use`, `/product-launch-video`, `/embedded-captions`, `/talking-head-recut`, `/music-to-video`, `/slideshow`, … Install: `npx hyperframes skills update` or `claude plugin marketplace add heygen-com/hyperframes && claude plugin install hyperframes@hyperframes`. |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | Remotion best practices for agents. |
| [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | Open agentic video-production system (research → script → assets → edit). |
| [agent-video-toolkit](https://github.com/digitalsamba/agent-video-toolkit) | Claude Code toolkit for making videos (Remotion, TTS, music). |
| [Claude-Code-Video-Toolkit](https://github.com/wilwaldon/Claude-Code-Video-Toolkit) | Curated list of video tools/skills for Claude Code. |
| [motion-graphics-skills](https://github.com/charlie947/motion-graphics-skills) · [motion-skills](https://github.com/iart-ai/motion-skills) | Community motion-design skills. |
| [anthropics/skills](https://github.com/anthropics/skills) | Official example skills and the skill format. |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | The `npx skills` installer used by many skill repos. |
| [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) · [awesome-claude-skills (travisvn)](https://github.com/travisvn/awesome-claude-skills) · [awesome-claude-skills (Composio)](https://github.com/ComposioHQ/awesome-claude-skills) | Discover more skills, hooks, MCP servers. |

## 11. Runtime and tooling this skill installs

| Tool | Why |
|---|---|
| [Node.js 22.19+](https://nodejs.org) | HyperFrames CLI and capture scripts. |
| [uv](https://github.com/astral-sh/uv) | Runs the Python tools with their libraries on demand (`uv run --with librosa …`), no venv setup. |
| Python 3.10+ | `ingest.py`, `build_edit.py`, `synth_bgm.py`, `beats.py`, `transcribe.py`. |
| [Git](https://git-scm.com) + [GitHub CLI](https://cli.github.com) | Getting and updating this skill. |
| [Claude Code](https://claude.com/claude-code) | The agent that reads this skill (works in the desktop app, terminal, IDE). |

## Learning

- HyperFrames docs and examples: the repo README and `npx hyperframes --help`; the `/hyperframes` skill is the living manual.
- GSAP docs: <https://gsap.com/docs/v3/> — eases, timelines, stagger.
- Remotion docs: <https://www.remotion.dev/docs/>.
- FFmpeg filters: <https://ffmpeg.org/ffmpeg-filters.html>.
- Loudness: EBU R128 / −14 to −16 LUFS for social platforms.
- Motion design principles: timing, easing, anticipation, overlap (Disney's 12 principles applied to UI motion).
