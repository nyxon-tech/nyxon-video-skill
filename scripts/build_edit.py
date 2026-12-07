"""Turn an edit list (edit.json) into a ready-to-render HyperFrames project.

This is the "ChatCut-style" engine of the skill: the user talks, the agent edits edit.json, this script
rebuilds the timeline. Footage is cut + reframed by ffmpeg first (so phone HEVC/4K/rotated clips just work and
rendering stays fast); photos get Ken Burns motion; text, captions, transitions, music and an end card are added.

    uv run --with pillow --with pillow-heif python -I scripts/build_edit.py work/edit.json ~/videos/my-reel
    bash scripts/render.sh ~/videos/my-reel My-Reel

Schema (full reference with examples: references/footage-editing.md):
{
  "format": "reel",                 # reel|story|tiktok|shorts 1080x1920 · portrait 1080x1350 · square 1080x1080
                                    # landscape|youtube 1920x1080 · 4k 3840x2160 · or "size": [W, H] for anything else
  "brand": "neutral",               # brands/<kit>: colours, font, logo, handle
  "transition": "cut",              # default: cut | fade (crossfade) | zoom (punch-in) | flash | slide
  "grade": "none",                  # none | punchy | warm | cool | mono
  "beats": "work/beats.json",       # optional, from beats.py — clip lengths snap to beats
  "beat_every": 2,                  # cut every Nth beat when snapping
  "music": {"src": "song.mp3", "start": 0, "volume": 0.9, "duck": 0.3}   # or {"generate": true} or omit
  "clips": [
    {"src": "a.mov", "in": 3.2, "out": 5.8, "focus": [0.5, 0.4], "fit": "cover", "audio": false,
     "zoom": "in", "transition": "zoom", "text": "متن روی این شات", "text_style": "hook", "text_pos": "top"},
    {"src": "photo.heic", "duration": 2.2, "motion": "in", "focus": [0.5, 0.5], "fit": "blur"}
  ],
  "titles":   [{"start": 0, "end": 2.6, "text": "عنوان قلاب", "style": "hook", "pos": "top"}],
  "captions": {"words": "work/a.words.json", "media": "a.mov", "max_words": 3},   # or [{"start","end","text"}]
  "end_card": {"duration": 2.4, "cta": "برای سفارش دایرکت بدهید"}
}
Paths are relative to edit.json. Times in seconds. fit: cover (crop to fill, use focus) | blur (whole frame on a
blurred copy) | contain (letterbox on brand background).
"""
import json, math, os, shutil, subprocess, sys, tempfile

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORMATS = {"reel": (1080, 1920), "story": (1080, 1920), "vertical": (1080, 1920), "tiktok": (1080, 1920), "shorts": (1080, 1920),
           "portrait": (1080, 1350), "feed": (1080, 1350), "square": (1080, 1080), "landscape": (1920, 1080), "wide": (1920, 1080),
           "youtube": (1920, 1080), "4k": (3840, 2160), "youtube-4k": (3840, 2160), "cinema": (1920, 816), "ultrawide": (2560, 1080)}
PHOTO_EXT = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif", ".avif", ".bmp", ".tif", ".tiff"}
GRADES = {"none": "", "punchy": "eq=contrast=1.08:saturation=1.18:gamma=0.98",
          "warm": "colorbalance=rs=0.06:gs=0.02:bs=-0.06,eq=saturation=1.08",
          "cool": "colorbalance=rs=-0.05:bs=0.07,eq=saturation=1.04", "mono": "hue=s=0,eq=contrast=1.1"}
FPS = 30

def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(cmd[:8])}…\n{r.stderr[-1500:]}")
    return r

def media_duration(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    try: return float(r.stdout.strip())
    except ValueError: return 0.0

def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    ep = os.path.abspath(sys.argv[1]); dest = os.path.abspath(sys.argv[2]); base = os.path.dirname(ep)
    E = json.load(open(ep, encoding="utf-8"))
    rel = lambda p: p if os.path.isabs(os.path.expanduser(p)) else os.path.join(base, p)
    if E.get("size"): W, H = (int(v) // 2 * 2 for v in E["size"])
    elif E.get("format", "reel") in FORMATS: W, H = FORMATS[E.get("format", "reel")]
    else: sys.exit(f"unknown format {E.get('format')} — use one of {', '.join(FORMATS)} or \"size\": [W, H]")
    k = W / 1080 if H >= W else H / 1080   # type scale
    brand = E.get("brand", "neutral"); kit = os.path.join(SKILL, "brands", brand)
    if not os.path.exists(os.path.join(kit, "theme.css")): sys.exit(f"no brand kit {brand}")
    B = json.load(open(os.path.join(kit, "brand.json"), encoding="utf-8"))
    grade = GRADES.get(E.get("grade", "none"), "")
    for d in ("assets/fonts", "assets/brand", "assets/video", "assets/img", "assets/audio", "assets/vendor", "renders"):
        os.makedirs(os.path.join(dest, d), exist_ok=True)
    for f in os.listdir(os.path.join(SKILL, "assets/fonts")):
        if f.endswith(".ttf"): shutil.copy(os.path.join(SKILL, "assets/fonts", f), os.path.join(dest, "assets/fonts", f))
    shutil.copy(os.path.join(SKILL, "assets/vendor/gsap.min.js"), os.path.join(dest, "assets/vendor/gsap.min.js"))
    for f in ("theme.css", "logo.svg"): shutil.copy(os.path.join(kit, f), os.path.join(dest, "assets/brand", f))

    # ---------- durations (+ beat snapping) ----------
    clips = E["clips"]
    for c in clips:
        c["_src"] = os.path.expanduser(rel(c["src"]))
        if not os.path.exists(c["_src"]): sys.exit(f"missing media: {c['src']}")
        c["_photo"] = os.path.splitext(c["_src"])[1].lower() in PHOTO_EXT
        if c["_photo"]: c["_dur"] = float(c.get("duration", 2.0))
        else:
            src_len = media_duration(c["_src"]); c["_srclen"] = src_len
            i = float(c.get("in", 0)); o = float(c.get("out", min(src_len, i + 3)))
            c["_in"] = i; c["_dur"] = max(0.4, min(o, src_len) - i)
    grid = None
    music = E.get("music") or {}
    if E.get("beats"):
        bj = json.load(open(rel(E["beats"]))); grid = bj["beats"][:: max(1, int(E.get("beat_every", 2)))]
    elif music.get("generate") and E.get("beat_sync", True):
        step = 60 / 90 * max(1, int(E.get("beat_every", 2))); grid = [round(i * step, 3) for i in range(1, 400)]
    xf = 0.35
    t = 0.0
    for idx, c in enumerate(clips):
        tr = c.get("transition", E.get("transition", "cut")) if idx > 0 else "cut"
        c["_tr"] = tr
        start = t - (xf if tr == "fade" else 0.0)
        end = start + c["_dur"]
        if grid:
            cands = [g for g in grid if g > start + 0.6]
            if cands:
                snapped = min(cands, key=lambda g: abs(g - end))
                maxlen = (c["_srclen"] - c["_in"]) if not c["_photo"] else 99
                if snapped - start <= maxlen + 1e-3: end = snapped
        c["_start"] = round(start, 3); c["_dur"] = round(end - start, 3); t = end
    ec = E.get("end_card")
    ec_start = t
    D = round(t + (float(ec.get("duration", 2.4)) if ec else 0.0), 3)

    # ---------- media: cut, reframe, grade ----------
    for n, c in enumerate(clips):
        fx, fy = c.get("focus", [0.5, 0.5]); fit = c.get("fit", "cover")
        if c["_photo"]:
            out = os.path.join(dest, f"assets/img/s{n:02d}.jpg"); photo(c["_src"], out, W, H, fx, fy, fit, E.get("grade", "none")); c["_file"] = os.path.relpath(out, dest)
            continue
        out = os.path.join(dest, f"assets/video/s{n:02d}.mp4")
        if fit == "blur":
            vf = (f"[0:v]fps={FPS},split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=28:4,eq=brightness=-0.10:saturation=1.1[bg];"
                  f"[b]scale={W}:{H}:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1")
        elif fit == "contain":
            vf = f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1"
        else:
            vf = f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy},setsar=1"
        if grade: vf += "," + grade
        vf += "[v]"
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(c["_in"]), "-i", c["_src"], "-t", str(c["_dur"] + 0.05), "-filter_complex", vf, "-map", "[v]",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-g", str(FPS), "-keyint_min", str(FPS), "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
        # short audio fades on every cut: jump cuts in speech never click
        afade = f"afade=t=in:st=0:d=0.02,afade=t=out:st={max(0, c['_dur'] - 0.03):.3f}:d=0.03"
        cmd += (["-map", "0:a:0?", "-af", afade, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"] if c.get("audio") else ["-an"])
        sh(cmd + [out]); c["_file"] = os.path.relpath(out, dest)
        print(f"  clip {n:02d}  {os.path.basename(c['_src'])}  {c['_in']:.2f}+{c['_dur']:.2f}s  -> {c['_file']}")

    # ---------- music ----------
    audio_tag = ""
    if music:
        speech = [(c["_start"], c["_start"] + c["_dur"]) for c in clips if c.get("audio")]
        out = os.path.join(dest, "assets/audio/music.mp3")
        tmp = tempfile.mkdtemp()
        if music.get("generate"):
            hits = sorted({round(c["_start"], 2) for i, c in enumerate(clips) if i % 4 == 0 and c["_start"] > 1} | ({round(ec_start, 2)} if ec else set()))
            src = os.path.join(tmp, "gen.wav")
            sh(["uv", "run", "--quiet", "--with", "numpy", "--with", "scipy", "python", "-I", os.path.join(SKILL, "scripts/synth_bgm.py"), src,
                "--duration", str(D), "--hits", ",".join(map(str, hits))])
            ss = 0.0
        else:
            src = rel(music["src"]); ss = float(music.get("start", 0))
        duck = float(music.get("duck", 0.3)); r = 0.25
        if speech:
            parts = [f"clip((t-{a - r:.3f})/{r},0,1)*clip(({b + r:.3f}-t)/{r},0,1)" for a, b in speech]
            m = parts[0]
            for p in parts[1:]: m = f"max({m},{p})"
            vol = f"volume='1-{1 - duck:.3f}*{m}':eval=frame,"
        else: vol = ""
        af = f"{vol}afade=t=in:st=0:d=0.15,afade=t=out:st={max(0, D - 1.6):.2f}:d=1.6,loudnorm=I=-16:TP=-1.5:LRA=11"
        sh(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", src, "-t", str(D), "-af", af, "-ar", "44100", "-ac", "2", "-c:a", "libmp3lame", "-b:a", "256k", out])
        shutil.rmtree(tmp, ignore_errors=True)
        audio_tag = f'<audio id="music" src="assets/audio/music.mp3" data-start="0" data-duration="{D}" data-track-index="9" data-volume="{music.get("volume", 0.9)}"></audio>'

    # ---------- captions ----------
    groups = []
    cap = E.get("captions")
    if isinstance(cap, list):
        groups = [{"s": float(g["start"]), "e": float(g["end"]), "w": [{"t": g["text"], "s": float(g["start"]), "e": float(g["end"])}]} for g in cap]
    srcs = []
    if isinstance(cap, dict): srcs = cap.get("sources") or [cap]
    for cs in srcs:
        words = [w for s in json.load(open(rel(cs["words"]), encoding="utf-8"))["segments"] for w in s.get("words", [])]
        media = os.path.abspath(os.path.expanduser(rel(cs["media"])))
        mw = int(cs.get("max_words", cap.get("max_words", 3 if H >= W else 6)))
        for c in clips:
            if c["_photo"] or os.path.abspath(c["_src"]) != media: continue
            inside = [w for w in words if c["_in"] <= w["start"] < c["_in"] + c["_dur"]]
            mapped = [{"t": w["word"], "s": round(c["_start"] + w["start"] - c["_in"], 3), "e": round(c["_start"] + min(w["end"], c["_in"] + c["_dur"]) - c["_in"], 3)} for w in inside]
            # break on pauses >= 0.5 s, sentence ends, commas before a pause, or max words / 2.5 s
            g = []
            for j, w in enumerate(mapped):
                g.append(w)
                nxt = mapped[j + 1] if j + 1 < len(mapped) else None
                gap = (nxt["s"] - w["e"]) if nxt else 9
                end_sent = w["t"].rstrip()[-1:] in ".!?؟…"
                comma = w["t"].rstrip()[-1:] in ",،;" and gap >= 0.25
                if not nxt or gap >= 0.5 or end_sent or comma or len(g) >= mw or (w["e"] - g[0]["s"] >= 2.5 and len(g) >= 2):
                    groups.append({"s": max(0, g[0]["s"] - 0.08), "e": g[-1]["e"] + 0.6, "w": g}); g = []
    groups.sort(key=lambda g: g["s"])
    for i in range(len(groups) - 1): groups[i]["e"] = min(groups[i]["e"], groups[i + 1]["s"] - 0.05)

    # ---------- text overlays ----------
    overlays = []
    for c in clips:
        if c.get("text"):
            overlays.append({"s": c["_start"] + 0.12, "e": c["_start"] + c["_dur"] - 0.1, "text": c["text"], "style": c.get("text_style", "label"), "pos": c.get("text_pos", "bottom")})
    for ti in E.get("titles", []):
        overlays.append({"s": float(ti["start"]), "e": float(ti["end"]), "text": ti["text"], "style": ti.get("style", "hook"), "pos": ti.get("pos", "top")})
    for lt in E.get("lower_thirds", []):   # name + role for interviews / YouTube
        overlays.append({"s": float(lt["start"]), "e": float(lt["end"]), "text": lt["name"] + "\n" + lt.get("role", ""), "style": "lower", "pos": "lower"})

    # ---------- HTML ----------
    shots_html = []
    for n, c in enumerate(clips):
        s, d = c["_start"], c["_dur"]
        if c["_photo"]:
            shots_html.append(f'<div id="shot{n}" class="shot clip" data-start="{s}" data-duration="{d}" data-track-index="1"><img id="m{n}" src="{c["_file"]}" alt="" /></div>')
        else:
            # a <video> must not sit inside another timed element: the wrapper is untimed (only for transitions)
            aud = f'data-has-audio="true" data-volume="{c.get("volume", 1.0)}"' if c.get("audio") else "muted"
            shots_html.append(f'<div id="shot{n}" class="shot"><video id="m{n}" class="clip" src="{c["_file"]}" data-start="{s}" data-duration="{d}" data-track-index="2" {aud} playsinline></video></div>')
    def ov_inner(o):
        if o["style"] == "lower":
            n_, _, r_ = o["text"].partition("\n")
            return f'<div class="lt"><b>{esc(n_)}</b>' + (f'<i>{esc(r_)}</i>' if r_ else "") + "</div>"
        return f'<span>{esc(o["text"]).replace(chr(10), "<br />")}</span>'
    ov_html = [f'<div id="ov{i}" class="ov {o["style"]} pos-{o["pos"]}" dir="auto">{ov_inner(o)}</div>' for i, o in enumerate(overlays)]
    cap_html = [f'<div id="cap{i}" class="cap" dir="auto"><span class="box">' + " ".join(f'<span id="cw{i}_{j}">{esc(w["t"])}</span>' for j, w in enumerate(g["w"])) + "</span></div>" for i, g in enumerate(groups)]
    end_html = ""
    if ec:
        end_html = (f'<div id="endcard" class="clip" data-start="{ec_start}" data-duration="{round(D - ec_start, 3)}" data-track-index="3">'
                    f'<div class="ec-wrap"><div class="ec-logo"><img src="assets/brand/logo.svg" alt="logo" /></div>'
                    f'<div class="ec-cta">{esc(ec.get("cta", ""))}</div><div class="ec-h">{esc(ec.get("handle", B.get("HANDLE", "")))}</div>'
                    f'<div class="ec-s">{esc(ec.get("site", B.get("SITE", "")))}</div></div></div>')
    data = {"D": D, "shots": [{"s": c["_start"], "d": c["_dur"], "photo": c["_photo"], "motion": c.get("motion", "in"), "zoom": c.get("zoom", "none"),
                               "tr": c["_tr"], "fx": c.get("focus", [0.5, 0.5])[0], "fy": c.get("focus", [0.5, 0.5])[1]} for c in clips],
            "ov": [{"s": o["s"], "e": o["e"], "style": o["style"]} for o in overlays],
            "cap": [{"s": g["s"], "e": g["e"], "w": [[w["s"], w["e"]] for w in g["w"]]} for g in groups],
            "ec": ec_start if ec else None, "xf": xf}
    pad = round(70 * k)
    html = TEMPLATE.format(W=W, H=H, D=D, k=k, pad=pad, top=round(H * 0.13), bottom=round(H * (0.22 if H > W else 0.12)),
                           shots="\n      ".join(shots_html), ov="\n      ".join(ov_html), cap="\n      ".join(cap_html),
                           end=end_html, audio=audio_tag, data=json.dumps(data, ensure_ascii=False))
    open(os.path.join(dest, "index.html"), "w", encoding="utf-8").write(html)
    name = os.path.basename(dest.rstrip("/"))
    hf = os.environ.get("HF_VERSION", "0.8.114")
    json.dump({"name": name, "private": True, "type": "module", "scripts": {s: f"npx --yes hyperframes@{hf} {s if s != 'dev' else 'preview'}" for s in ("dev", "check", "render", "snapshot")}},
              open(os.path.join(dest, "package.json"), "w"), indent=2)
    json.dump({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "paths": {"assets": "assets"}, "media": {"autoProxy": True}},
              open(os.path.join(dest, "hyperframes.json"), "w"), indent=2)
    json.dump({"id": name, "name": name}, open(os.path.join(dest, "meta.json"), "w"))
    open(os.path.join(dest, ".gitignore"), "w").write("renders/\nsnapshots/\n")
    shutil.copy(ep, os.path.join(dest, "edit.json"))
    # human-readable edit decision list
    lines = [f"{'#':>3}  {'time':>13}  {'source':28} {'in':>7}  text"]
    for n, c in enumerate(clips):
        src_in = "photo" if c["_photo"] else "%.2f" % c["_in"]
        lines.append("%3d  %6.2f-%6.2f  %-28s %7s  %s" % (n, c["_start"], c["_start"] + c["_dur"], os.path.basename(c["_src"])[:28], src_in, c.get("text", "")))
    if ec: lines.append(f"end  {ec_start:6.2f}-{D:6.2f}  end card · {ec.get('cta', '')}")
    open(os.path.join(dest, "EDL.txt"), "w", encoding="utf-8").write("\n".join(lines) + f"\n\ntotal {D}s · {W}x{H} · {len(groups)} caption groups\n")
    print("\n".join(lines)); print(f"\nbuilt {dest}/index.html · {W}x{H} · {D}s\nnext: bash {SKILL}/scripts/render.sh {dest} {name}")

def photo(src, out, W, H, fx, fy, fit, grade):
    from PIL import Image, ImageOps, ImageFilter, ImageEnhance
    try:
        import pillow_heif; pillow_heif.register_heif_opener()
    except Exception: pass
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    S = 1.2; TW, TH = int(W * S), int(H * S)
    def cover(img, tw, th, fx=0.5, fy=0.5):
        r = max(tw / img.width, th / img.height); img = img.resize((max(tw, round(img.width * r)), max(th, round(img.height * r))), Image.LANCZOS)
        x = int((img.width - tw) * fx); y = int((img.height - th) * fy); return img.crop((x, y, x + tw, y + th))
    if fit in ("blur", "contain"):
        bg = cover(im, TW, TH).filter(ImageFilter.GaussianBlur(40)) if fit == "blur" else Image.new("RGB", (TW, TH), (10, 12, 18))
        if fit == "blur": bg = ImageEnhance.Brightness(bg).enhance(0.85)
        r = min(TW / im.width, TH / im.height); fg = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        bg.paste(fg, ((TW - fg.width) // 2, (TH - fg.height) // 2)); im = bg
    else:
        im = cover(im, TW, TH, fx, fy)
    if grade == "punchy": im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.08)).enhance(1.18)
    elif grade == "warm": r_, g_, b_ = im.split(); im = Image.merge("RGB", (r_.point(lambda v: min(255, v * 1.06)), g_, b_.point(lambda v: v * 0.94)))
    elif grade == "cool": r_, g_, b_ = im.split(); im = Image.merge("RGB", (r_.point(lambda v: v * 0.95), g_, b_.point(lambda v: min(255, v * 1.07))))
    elif grade == "mono": im = ImageOps.grayscale(im).convert("RGB")
    im.save(out, "JPEG", quality=92)

TEMPLATE = """<!doctype html>
<html lang="fa">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>edit · {W}x{H}</title>
    <!-- GENERATED by scripts/build_edit.py from edit.json — change edit.json and rebuild instead of editing by hand. -->
    <script src="assets/vendor/gsap.min.js"></script>
    <link rel="stylesheet" href="assets/brand/theme.css" />
    <style>
      @font-face {{ font-family: "Vazirmatn"; src: url("assets/fonts/Vazirmatn-Medium.ttf") format("truetype"); font-weight: 500; }}
      @font-face {{ font-family: "Vazirmatn"; src: url("assets/fonts/Vazirmatn-Bold.ttf") format("truetype"); font-weight: 700; }}
      @font-face {{ font-family: "Vazirmatn"; src: url("assets/fonts/Vazirmatn-ExtraBold.ttf") format("truetype"); font-weight: 800; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#000; }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; background:var(--bg); color:#fff; font-family:var(--font); direction:rtl; }}
      .shot {{ position:absolute; inset:0; overflow:hidden; }}
      .shot video, .shot img {{ position:absolute; left:0; top:0; width:100%; height:100%; object-fit:cover; }}
      #flash {{ position:absolute; inset:0; background:#fff; opacity:0; }}
      .ov {{ position:absolute; left:{pad}px; right:{pad}px; display:flex; justify-content:center; text-align:center; opacity:0; }}
      .ov.pos-top {{ top:{top}px; }} .ov.pos-center {{ top:0; bottom:0; align-items:center; }} .ov.pos-bottom {{ bottom:{bottom}px; }}
      .ov span {{ display:inline; line-height:1.55; -webkit-box-decoration-break:clone; box-decoration-break:clone; }}
      .ov.hook span {{ font-weight:800; font-size:calc(84px*{k}); padding:.08em .32em; border-radius:.22em; background:var(--accent); color:#fff; box-shadow:0 10px 40px rgba(0,0,0,.35); }}
      .ov.title span {{ font-weight:800; font-size:calc(104px*{k}); line-height:1.3; color:#fff; text-shadow:0 6px 30px rgba(0,0,0,.7), 0 2px 4px rgba(0,0,0,.6); }}
      .ov.label span {{ font-weight:700; font-size:calc(46px*{k}); padding:.32em .8em; border-radius:999px; background:rgba(0,0,0,.62); color:#fff; border:2px solid rgba(var(--light-rgb),.45); }}
      .ov.pos-lower {{ bottom:{bottom}px; justify-content:flex-start; }}
      .ov .lt {{ display:flex; flex-direction:column; align-items:flex-start; gap:calc(6px*{k}); padding:calc(18px*{k}) calc(30px*{k}); border-radius:calc(18px*{k});
        background:rgba(0,0,0,.66); border-right:calc(8px*{k}) solid var(--accent); text-align:right; }}
      .ov .lt b {{ font-weight:800; font-size:calc(54px*{k}); color:#fff; line-height:1.3; }}
      .ov .lt i {{ font-style:normal; font-weight:500; font-size:calc(36px*{k}); color:var(--light); line-height:1.3; }}
      .ov.quote span {{ font-weight:700; font-size:calc(60px*{k}); color:#fff; text-shadow:0 4px 24px rgba(0,0,0,.8); }}
      .cap {{ position:absolute; left:{pad}px; right:{pad}px; bottom:calc({bottom}px + 140px*{k}); text-align:center; opacity:0;
        font-weight:800; font-size:calc(68px*{k}); line-height:1.35; color:#fff;
        text-shadow: 0 0 2px #000, 0 3px 0 rgba(0,0,0,.85), 0 8px 26px rgba(0,0,0,.6); }}
      .cap .box {{ display:inline; padding:.12em .45em; border-radius:.28em; background:rgba(0,0,0,.62); -webkit-box-decoration-break:clone; box-decoration-break:clone; }}
      .cap span.on {{ color:var(--light); }}
      #endcard {{ position:absolute; inset:0; background: radial-gradient(ellipse 110% 70% at 50% 45%, var(--bg-hi) 0%, var(--bg-mid) 50%, var(--bg) 85%); }}
      .ec-wrap {{ position:absolute; left:0; right:0; top:50%; transform:translateY(-50%); display:flex; flex-direction:column; align-items:center; text-align:center; }}
      .ec-logo {{ width:calc(560px*{k}); height:calc(123px*{k}); }} .ec-logo img {{ width:100%; height:100%; }}
      .ec-cta {{ margin-top:calc(60px*{k}); font-weight:800; font-size:calc(64px*{k}); color:var(--text); }}
      .ec-h {{ margin-top:calc(26px*{k}); direction:ltr; font-weight:800; font-size:calc(56px*{k}); color:var(--text); }}
      .ec-s {{ margin-top:calc(8px*{k}); direction:ltr; font-weight:700; font-size:calc(42px*{k}); color:var(--light); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="{W}" data-height="{H}">
      {shots}
      {end}
      <div id="flash"></div>
      {ov}
      {cap}
      {audio}
    </div>
    <script>
      const E = {data};
      const tl = gsap.timeline({{ paused: true }});
      E.shots.forEach((s, n) => {{
        const sel = "#m" + n, shot = "#shot" + n, end = s.s + s.d;
        gsap.set(sel, {{ transformOrigin: (s.fx * 100) + "% " + (s.fy * 100) + "%" }});
        if (s.photo) {{
          const mv = {{ in: [1.0, 1.12, 0, 0], out: [1.12, 1.0, 0, 0], left: [1.12, 1.12, 3, -3], right: [1.12, 1.12, -3, 3], up: [1.12, 1.12, 0, 0], down: [1.12, 1.12, 0, 0] }}[s.motion] || [1, 1.12, 0, 0];
          const yv = s.motion === "up" ? [3, -3] : s.motion === "down" ? [-3, 3] : [0, 0];
          tl.fromTo(sel, {{ scale: mv[0], xPercent: mv[2], yPercent: yv[0] }}, {{ scale: mv[1], xPercent: mv[3], yPercent: yv[1], duration: s.d, ease: "none" }}, s.s);
        }} else if (s.zoom === "punch") tl.set(sel, {{ scale: 1.12 }}, s.s);
        else if (s.zoom === "in") tl.fromTo(sel, {{ scale: 1 }}, {{ scale: 1.08, duration: s.d, ease: "none" }}, s.s);
        else if (s.zoom === "out") tl.fromTo(sel, {{ scale: 1.08 }}, {{ scale: 1, duration: s.d, ease: "none" }}, s.s);
        if (n > 0) {{
          if (s.tr === "fade") tl.fromTo(shot, {{ opacity: 0 }}, {{ opacity: 1, duration: E.xf, ease: "none" }}, s.s);
          else if (s.tr === "zoom") tl.fromTo(shot, {{ scale: 1.14 }}, {{ scale: 1, duration: 0.35, ease: "expo.out" }}, s.s);
          else if (s.tr === "slide") tl.fromTo(shot, {{ xPercent: -100 }}, {{ xPercent: 0, duration: 0.4, ease: "expo.out" }}, s.s);
          else if (s.tr === "flash") tl.fromTo("#flash", {{ opacity: 0.85 }}, {{ opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }}, s.s);
        }}
      }});
      if (E.ec !== null) tl.fromTo(".ec-wrap > *", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.7, stagger: 0.12, ease: "power3.out" }}, E.ec + 0.1);
      E.ov.forEach((o, i) => {{
        const sel = "#ov" + i;
        const from = o.style === "hook" ? {{ opacity: 0, scale: 0.86 }} : {{ opacity: 0, y: 30 }};
        tl.fromTo(sel, from, {{ opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(1.6)" }}, o.s);
        tl.to(sel, {{ opacity: 0, duration: 0.2, ease: "power2.in" }}, Math.max(o.s + 0.4, o.e - 0.2));
      }});
      E.cap.forEach((g, i) => {{
        tl.set("#cap" + i, {{ opacity: 1 }}, g.s); tl.set("#cap" + i, {{ opacity: 0 }}, g.e);
        g.w.forEach((w, j) => {{ tl.set("#cw" + i + "_" + j, {{ className: "on" }}, w[0]); tl.set("#cw" + i + "_" + j, {{ className: "" }}, Math.min(w[1], g.e)); }});
      }});
      tl.set({{}}, {{}}, E.D);
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""

if __name__ == "__main__":
    main()
