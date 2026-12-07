"""Look at a pile of footage and photos before editing: one manifest + one contact sheet per file.

    python3 -I scripts/ingest.py ~/Desktop/trip-footage  work/manifest.json
    python3 -I scripts/ingest.py clip1.mov clip2.mp4 photos/  work/manifest.json --scenes

Writes:
  manifest.json   every file: kind (video/photo/audio), duration, size, orientation, fps, codec,
                  has_audio, loudness, scene cuts (with --scenes), needs_proxy (HEVC/ProRes/4K/odd fps)
  sheets/<name>.jpg  6 frames with timestamps per video (photos: a small copy) — the agent must LOOK at
                  these to pick the good moments, the focus point for 9:16 crops and what to cut.
Only ffmpeg/ffprobe are needed. Nothing is modified; originals are never touched.
"""
import json, os, re, subprocess, sys

VIDEO = {".mp4", ".mov", ".m4v", ".mkv", ".webm", ".avi", ".mts", ".3gp"}
PHOTO = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif", ".avif", ".bmp", ".tif", ".tiff"}
AUDIO = {".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg", ".opus"}
CHROME_OK = {"h264", "vp8", "vp9", "av1"}

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def probe(p):
    r = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", p])
    return json.loads(r.stdout or "{}")

def rotation(st):
    for sd in st.get("side_data_list", []) or []:
        if "rotation" in sd:
            return int(sd["rotation"])
    return int((st.get("tags") or {}).get("rotate", 0) or 0)

def loudness(p):
    r = run(["ffmpeg", "-v", "info", "-i", p, "-vn", "-af", "volumedetect", "-f", "null", "-"])
    m = re.search(r"mean_volume: ([-\d.]+) dB", r.stderr)
    return float(m.group(1)) if m else None

def scenes(p, thr=0.32):
    r = run(["ffmpeg", "-v", "info", "-i", p, "-vf", f"select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"])
    return [round(float(x), 2) for x in re.findall(r"pts_time:([\d.]+)", r.stderr)]

def sheet(p, out, dur, w, h):
    n = 6
    ts = [round(dur * (i + 0.5) / n, 2) for i in range(n)]
    args, filt = [], ""
    for i, t in enumerate(ts):
        args += ["-ss", str(t), "-i", p]
        filt += f"[{i}:v]scale=-2:300,drawtext=text='{t}s':x=8:y=8:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6[f{i}];"
    filt += "".join(f"[f{i}]" for i in range(n)) + f"hstack=inputs={n}"
    r = run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", filt, "-frames:v", "1", out])
    if r.returncode != 0:  # fallback for odd files
        run(["ffmpeg", "-v", "error", "-y", "-i", p, "-vf", f"fps={n}/{max(dur,0.1)},scale=-2:300,tile={n}x1", "-frames:v", "1", out])

def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) < 2:
        print(__doc__); sys.exit(2)
    want_scenes = "--scenes" in sys.argv
    out = os.path.abspath(a[-1]); srcs = a[:-1]
    files = []
    for s in srcs:
        if os.path.isdir(s):
            for root, _, fs in os.walk(s):
                files += [os.path.join(root, f) for f in sorted(fs) if not f.startswith(".")]
        else:
            files.append(s)
    sheets = os.path.join(os.path.dirname(out), "sheets"); os.makedirs(sheets, exist_ok=True)
    items = []
    for f in files:
        ext = os.path.splitext(f)[1].lower()
        kind = "video" if ext in VIDEO else "photo" if ext in PHOTO else "audio" if ext in AUDIO else None
        if not kind:
            continue
        d = probe(f); fmt = d.get("format", {})
        vs = next((s for s in d.get("streams", []) if s.get("codec_type") == "video" and not (s.get("disposition") or {}).get("attached_pic")), None)
        aus = next((s for s in d.get("streams", []) if s.get("codec_type") == "audio"), None)
        it = {"id": f"m{len(items)+1:02d}", "path": os.path.abspath(f), "name": os.path.basename(f), "kind": kind,
              "bytes": int(fmt.get("size", 0) or 0)}
        if vs:
            w, h = int(vs.get("width", 0)), int(vs.get("height", 0)); rot = rotation(vs)
            if abs(rot) in (90, 270): w, h = h, w
            it.update(width=w, height=h, orientation="portrait" if h > w else "landscape" if w > h else "square")
        if kind == "video":
            dur = float(fmt.get("duration", 0) or vs.get("duration", 0) or 0)
            num, _, den = (vs.get("avg_frame_rate") or "0/1").partition("/")
            fps = round(float(num) / float(den or 1), 2) if float(den or 1) else 0
            codec = vs.get("codec_name")
            it.update(duration=round(dur, 2), fps=fps, codec=codec, has_audio=bool(aus),
                      needs_proxy=codec not in CHROME_OK or max(it["width"], it["height"]) > 2200 or fps > 61 or ext in {".mkv", ".avi", ".mts"})
            if aus: it["mean_db"] = loudness(f)
            if want_scenes: it["scene_cuts"] = scenes(f)
            sp = os.path.join(sheets, f"{it['id']}-{os.path.splitext(it['name'])[0]}.jpg"); sheet(f, sp, dur, it["width"], it["height"]); it["sheet"] = sp
        elif kind == "photo":
            it["needs_convert"] = ext in {".heic", ".heif", ".avif", ".tif", ".tiff", ".bmp"}
            sp = os.path.join(sheets, f"{it['id']}-{os.path.splitext(it['name'])[0]}.jpg")
            run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf", "scale=-2:400", "-frames:v", "1", sp]); it["sheet"] = sp
        elif kind == "audio":
            it.update(duration=round(float(fmt.get("duration", 0) or 0), 2), mean_db=loudness(f))
        items.append(it)
        print(f"{it['id']}  {kind:5}  {it['name'][:40]:40}  {it.get('duration','')}{'s' if 'duration' in it else ''}  {it.get('orientation','')}  {'PROXY' if it.get('needs_proxy') else ''}")
    total = round(sum(i.get("duration", 0) for i in items if i["kind"] == "video"), 1)
    json.dump({"items": items, "video_seconds": total}, open(out, "w"), ensure_ascii=False, indent=2)
    print(f"\n{len(items)} files · {total}s of video · manifest {out} · sheets {sheets}/")

if __name__ == "__main__":
    main()
