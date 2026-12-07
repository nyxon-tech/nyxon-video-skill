"""Talking-head / YouTube / podcast auto-cut: remove silences and filler words using the transcript.

Reads the word timestamps from transcribe.py and writes the "clips" of an edit.json: one clip per stretch of
speech, pauses longer than --gap removed, fillers (اِم، اوم، um, uh …) dropped, each cut padded so words are
never clipped. Alternate clips get a punch-in so jump cuts look intentional (YouTube style). Captions are wired up.

    uv run --with faster-whisper python -I scripts/transcribe.py talk.mp4 work/talk.words.json --lang fa
    python3 -I scripts/autocut.py work/talk.words.json talk.mp4 work/edit.json --format youtube
    python3 -I scripts/autocut.py work/talk.words.json talk.mp4 work/edit.json --format reel --from 30 --to 95
    uv run --with pillow --with pillow-heif python -I scripts/build_edit.py work/edit.json ~/videos/episode-12

If edit.json already exists, only "clips" and "captions" are replaced; titles, music, lower thirds, end card stay.
Options:
  --gap 0.45        pauses longer than this (s) are cut (0.3 = tight TikTok pace, 0.7 = relaxed interview)
  --pad 0.12        speech kept before/after each stretch (s)
  --min 0.5         drop stretches shorter than this (s) unless they contain real words
  --keep-fillers    don't remove filler words
  --remove "a-b,c-d"   also cut these source ranges (s) — false starts, mistakes, off-topic parts
  --from/--to       only use this part of the source
  --punch every|none   punch-in on alternate clips (default every)
  --format          reel|tiktok|shorts|youtube|square|… (only used when creating a new edit.json)
"""
import argparse, json, os, re, sys

FILLERS = {"اِم", "ام", "امم", "اممم", "اوم", "اوهوم", "ععع", "عه", "اِ", "ئه", "eh", "uh", "uhh", "um", "umm", "hmm", "mm",
           "erm", "er", "ah"}

ap = argparse.ArgumentParser(usage=__doc__)
ap.add_argument("words"); ap.add_argument("media"); ap.add_argument("edit")
ap.add_argument("--gap", type=float, default=0.45); ap.add_argument("--pad", type=float, default=0.12)
ap.add_argument("--min", type=float, default=0.5); ap.add_argument("--keep-fillers", action="store_true")
ap.add_argument("--remove", default=""); ap.add_argument("--from", dest="t0", type=float, default=0.0)
ap.add_argument("--to", dest="t1", type=float, default=1e9); ap.add_argument("--punch", default="every")
ap.add_argument("--format", default="youtube"); ap.add_argument("--max-words", type=int, default=0)
A = ap.parse_args()

W = [w for s in json.load(open(A.words, encoding="utf-8"))["segments"] for w in s.get("words", [])]
norm = lambda t: re.sub(r"[\s\.,،؟?!…\-]+", "", t).lower()
removed = [tuple(map(float, r.split("-"))) for r in A.remove.split(",") if r.strip()]
keep = []
for w in W:
    if w["start"] < A.t0 or w["end"] > A.t1: continue
    if any(a <= (w["start"] + w["end"]) / 2 <= b for a, b in removed): continue
    if not A.keep_fillers and norm(w["word"]) in FILLERS: continue
    keep.append(w)
if not keep: sys.exit("no words left — check the transcript, --from/--to and --remove")

# group words into stretches separated by pauses > gap
spans = [[keep[0]["start"], keep[0]["end"], 1]]
for w in keep[1:]:
    if w["start"] - spans[-1][1] > A.gap: spans.append([w["start"], w["end"], 1])
    else: spans[-1][1] = w["end"]; spans[-1][2] += 1
spans = [s for s in spans if s[1] - s[0] >= A.min or s[2] >= 2]
# pad, without overlapping neighbours or leaving the source range
out = []
for i, (a, b, n) in enumerate(spans):
    a = max(A.t0, a - A.pad, out[-1][1] if out else 0.0); b = min(A.t1, b + A.pad)
    if i + 1 < len(spans): b = min(b, (b + spans[i + 1][0]) / 2 + A.pad / 2)
    out.append((round(a, 3), round(b, 3)))

base = os.path.dirname(os.path.abspath(A.edit))
media_rel = os.path.relpath(os.path.abspath(A.media), base)
words_rel = os.path.relpath(os.path.abspath(A.words), base)
clips = []
for i, (a, b) in enumerate(out):
    c = {"src": media_rel, "in": a, "out": b, "audio": True}
    if A.punch == "every" and i % 2 == 1: c["zoom"] = "punch"
    clips.append(c)

E = json.load(open(A.edit, encoding="utf-8")) if os.path.exists(A.edit) else {
    "format": A.format, "brand": "neutral", "transition": "cut", "grade": "none",
    "music": {"generate": True, "volume": 0.5, "duck": 0.18}, "titles": [], "lower_thirds": [],
    "end_card": {"duration": 3.0, "cta": ""}}
E["beat_sync"] = False   # speech sets the rhythm, never snap speech cuts to music
E["clips"] = clips
cap = {"words": words_rel, "media": media_rel}
if A.max_words: cap["max_words"] = A.max_words
E["captions"] = cap
json.dump(E, open(A.edit, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

src_len = (min(A.t1, W[-1]["end"]) - max(A.t0, W[0]["start"]))
new_len = sum(b - a for a, b in out)
print(f"{len(out)} clips · {new_len:.1f}s kept of {src_len:.1f}s speech range "
      f"({100 * (1 - new_len / max(src_len, 0.01)):.0f}% removed: pauses > {A.gap}s"
      f"{', fillers' if not A.keep_fillers else ''}{', ' + str(len(removed)) + ' manual cuts' if removed else ''}) → {A.edit}")
