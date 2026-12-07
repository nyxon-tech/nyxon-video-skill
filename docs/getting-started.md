# Getting started — from zero to your first video

No video or coding experience needed. You talk to Claude Code; it uses this skill to do the work.

## 1. Install Claude Code

Use whichever you like:
- **Desktop app** (easiest): download Claude from <https://claude.com/download>, sign in, open the **Code** tab.
- **Terminal:** follow <https://docs.claude.com/en/docs/claude-code/setup>.

## 2. Get this skill

This repository is private: you need access to the `nyxon-tech` organisation on GitHub.

```bash
gh auth login                                   # once, if you use the GitHub CLI
gh repo clone nyxon-tech/nyxon-video-skill ~/nyxon-video-skill
```
(or `git clone https://github.com/nyxon-tech/nyxon-video-skill.git ~/nyxon-video-skill`)

## 3. Install everything it needs (one command)

**macOS** (needs [Homebrew](https://brew.sh)):
```bash
bash ~/nyxon-video-skill/scripts/install-macos.sh
```
**Ubuntu / Debian:**
```bash
bash ~/nyxon-video-skill/scripts/install-linux.sh
```
**Windows** (PowerShell as your user; then use Git Bash for the `.sh` scripts):
```powershell
powershell -ExecutionPolicy Bypass -File $HOME\nyxon-video-skill\scripts\install-windows.ps1
```

The installer adds: Node.js 22+, FFmpeg, Python 3, uv, Git, GitHub CLI, a headless Chrome for rendering,
the HyperFrames agent skills, the Vazirmatn font, and links this skill into `~/.claude/skills/nyxon-video`.
It ends by running the doctor:

```bash
bash ~/nyxon-video-skill/scripts/doctor.sh
```
Everything should say `ok`. Anything `missing` comes with the command that fixes it.

> Slow or filtered internet? See [troubleshooting](../references/troubleshooting.md) — rendering can use a locally
> installed Chrome, and GSAP and the fonts are already bundled.

## 4. Make your first video

Open Claude Code in any folder (e.g. `~/videos`) and say, in Persian or English:

```
Use the nyxon-video skill. Make a 15-second Instagram story for my café "Bean & Leaf":
today's offer is 20% off all lattes, address: 12 Park Street. Colours: dark green and cream.
```

Claude will: create a brand kit, start a project, write the scenes, generate music, check, render and show you
`renders/….mp4` plus a contact sheet. Then just say what to change: "bigger title", "slower ending",
"square version too".

### From your own clips

```
Use the nyxon-video skill. Edit the videos and photos in ~/Desktop/opening into a 20-second reel,
beat-synced, with a hook title and our logo at the end.
```

### From a talking-head recording (YouTube / TikTok)

```
Use the nyxon-video skill. Edit ~/Desktop/episode.mp4 for YouTube: remove pauses and ums,
add captions, my name as a lower third, chapter titles, and a subscribe end card.
```

More: [prompts (English)](../prompts/prompts.en.md) · [پرامپت‌ها (فارسی)](../prompts/prompts.fa.md).

## 5. Where things are

- Your project folder: `index.html` (the video as a web page), `assets/` (media), `renders/` (the MP4s).
- Watch/edit in the browser: `npx hyperframes preview` inside the project.
- Re-render after changes: `bash ~/nyxon-video-skill/scripts/render.sh . MyVideo`.

## 6. Update the skill

```bash
cd ~/nyxon-video-skill && git pull && bash scripts/doctor.sh
npx hyperframes skills update      # newest HyperFrames skills
```
