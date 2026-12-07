"""Speech to text with word timings (for captions, picking quotes, cutting silences). Persian works.

    uv run --with faster-whisper python -I scripts/transcribe.py talk.mp4 work/talk.words.json --lang fa
    uv run --with faster-whisper python -I scripts/transcribe.py talk.mp4 work/talk.words.json --model large-v3

Writes {"language", "segments":[{start,end,text,words:[{start,end,word}]}]} and an .srt next to it.
Models: tiny/base (fast, rough) · small · medium (good default) · large-v3 (best for Persian, slow).
The first run downloads the model from Hugging Face (needs internet; set HF_ENDPOINT to a mirror if blocked).
Always read the transcript and fix names/brands before burning captions in.
"""
import argparse, json, os
from faster_whisper import WhisperModel

ap = argparse.ArgumentParser()
ap.add_argument("media"); ap.add_argument("out")
ap.add_argument("--lang", default=None, help="fa, en, ar… (auto if omitted)")
ap.add_argument("--model", default="medium")
A = ap.parse_args()

# decode with ffmpeg ourselves (16 kHz mono float) — avoids PyAV version breakage and reads any container
import subprocess
import numpy as np
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", A.media, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
audio = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
model = WhisperModel(A.model, device="auto", compute_type="int8")
segs, info = model.transcribe(audio, language=A.lang, word_timestamps=True, vad_filter=True)
out = {"language": info.language, "duration": round(info.duration, 2), "segments": []}
for s in segs:
    out["segments"].append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
                            "words": [{"start": round(w.start, 2), "end": round(w.end, 2), "word": w.word.strip()} for w in (s.words or [])]})
json.dump(out, open(A.out, "w"), ensure_ascii=False, indent=1)

def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
with open(os.path.splitext(A.out)[0] + ".srt", "w") as f:
    for i, s in enumerate(out["segments"], 1):
        f.write(f"{i}\n{ts(s['start'])} --> {ts(s['end'])}\n{s['text']}\n\n")
print(f"{info.language} · {len(out['segments'])} segments · {A.out}")
