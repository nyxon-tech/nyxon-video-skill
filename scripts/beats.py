"""Find the beats of a music track so cuts land on them.

    uv run --with librosa python -I scripts/beats.py song.mp3 work/beats.json
    uv run --with librosa python -I scripts/beats.py song.mp3 work/beats.json --start 12.5 --duration 30

Writes {"bpm":…, "beats":[…], "downbeats":[…], "strong":[…]} in seconds, relative to --start
(the point in the song where the video starts). "strong" are the beats with the biggest onsets —
use them for big moments (title, drop, product reveal); use every 2nd or 4th beat for normal cuts.
"""
import argparse, json
import numpy as np
import librosa

ap = argparse.ArgumentParser()
ap.add_argument("audio"); ap.add_argument("out")
ap.add_argument("--start", type=float, default=0.0)
ap.add_argument("--duration", type=float, default=None)
A = ap.parse_args()

y, sr = librosa.load(A.audio, sr=22050, mono=True, offset=A.start, duration=A.duration)
onset = librosa.onset.onset_strength(y=y, sr=sr)
tempo, frames = librosa.beat.beat_track(onset_envelope=onset, sr=sr, units="frames")
times = librosa.frames_to_time(frames, sr=sr)
strength = onset[np.clip(frames, 0, len(onset) - 1)]
bpm = float(np.atleast_1d(tempo)[0])
# downbeats: assume 4/4 and pick the phase whose beats are loudest on average
phase = int(np.argmax([strength[p::4].mean() if len(strength[p::4]) else 0 for p in range(4)])) if len(times) >= 8 else 0
down = times[phase::4]
k = max(1, len(times) // 8)
strong = np.sort(times[np.argsort(strength)[-k:]])
res = {"bpm": round(bpm, 1), "start": A.start, "duration": round(len(y) / sr, 2),
       "beats": [round(float(t), 3) for t in times], "downbeats": [round(float(t), 3) for t in down],
       "strong": [round(float(t), 3) for t in strong]}
json.dump(res, open(A.out, "w"), indent=1)
print(f"bpm {res['bpm']} · {len(times)} beats · {len(down)} downbeats · first beats {res['beats'][:6]}")
