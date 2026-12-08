# "Make one like this" — remaking a reference reel for our brand

Most NYXON reels started from a reel by another page dropped into a folder (`<topic>/<id>.mp4`) with
"یکی مثل این بساز، مناسب خودمون، فارسی". The goal is the same *idea and rhythm*, not a copy: our own layout,
colours, mascot/marks, Persian text, our outro. Never reuse their logo, characters, music or exact artwork.

## 1. Study the reference (10 minutes, saves hours)

```bash
ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of compact ref.mp4
ffmpeg -i ref.mp4 -vf "fps=2,scale=270:-2,tile=6x5" -frames:v 1 work/ref-sheet.jpg            # 15 s at 2 fps
ffmpeg -i ref.mp4 -vf "select='gt(scene,0.25)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"   # cut times
```
Write down: total length, beats and their times, what moves and how fast, how text appears, is there narration,
is it a loop, where the hook is, how it ends. If it has speech, transcribe it (`scripts/transcribe.py`).

## 2. Adapt

- **Length:** keep the reference's length unless the user says otherwise (10 s stays 10 s; 21 s stays 21 s).
- **Mirror for RTL:** flows right → left, the first item top-right, sender on the right.
- **Language:** Persian narrative/captions, English code and protocol names, Persian digits in Persian text.
- **Truth:** if the reference simulates something (pointers, packets, layers), run the real algorithm and animate
  its trace; numbers from one state table.
- **Brand:** our palette (dark navy + lavender `#a6a6ff`, or the topic's own colours), our X mark instead of their
  "VS"/badges, our own mascot instead of theirs, our outro (X assembles + CTA + URL).
- **Improve one thing** the reference lacks: readability (slower steps), a clearer hook, a save/comment CTA.

## 3. Build → check → deliver

Pick the matching house style ([house-styles.md](house-styles.md)) and its recipe; render; compare your contact
sheet with the reference sheet side by side (rhythm and density, not pixels). Deliver to `renders/` **and** copy
the final into the reference folder as `<Topic> - nyxon.mp4`.

## Shipped remakes

| Reference | Ours | What changed |
|---|---|---|
| "How Load Balancer Works" + a DDoS explainer | Load balancer + Cloudflare, 40 s | merged two references, news-style Persian narration |
| "How Rate Limiting Works", 22 s | Rate limit, 31 s | real token-bucket simulation, per-IP chapter |
| algomaster batch vs stream, 10 s loop | Batch یا Stream؟ 10 s | X badge for VS, RTL flow |
| algomaster 15 networking concepts, 8 s | ۱۵ مفهوم شبکه, 10 s | RTL grid, DNS tile resolves our domain |
| StackFrame OSI, 21 s | مدل OSI, 21.5 s | mirrored columns, «سلام» capsule |
| StackFrame cycle detection, 10 s | تشخیص حلقه, 16.5 s | slower steps after feedback, code card |
| "1 billion rows" DB explainer, 40 s | ۱ میلیارد ردیف, 46.5 s | canvas grid, SQL pills, playbook ending |
| "DevOps به زبان ساده" (robot mascot) | داکر به زبان ساده, 65.5 s | own mascot, user's own voice, no music |
| fast-cut "unzoom" reel | office + gym unzoom reels | same cut times and song section |
| portfolio strobe reel | Nyxon transition post | our screenshots, negative frames, purple accent |
