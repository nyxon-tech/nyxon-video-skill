"""NYXON house music bed: calm night-tech lo-fi, generated locally (no licensing, no internet).

    uv run --with numpy --with scipy python -I scripts/synth_bgm.py out.wav --duration 30
    uv run --with numpy --with scipy python -I scripts/synth_bgm.py out.wav --duration 90 \
        --hits 12.2,46.4,52.4 --breaks 45.1-46.4,51.1-52.4 --loop

Then master it:  bash scripts/master_audio.sh out.wav assets/audio/bgm.mp3 90

  --duration  length in seconds (match the video exactly)
  --hits      scene changes: each gets a noise riser into it and a soft boom on it, and the
              arpeggio pattern changes there. Put your scene start times here.
  --breaks    drum drop-outs "a-b" (seconds), e.g. right before a big reveal
  --bpm       default 90 (the house tempo). 8th-note arp, kick on 1, snap on 3.
  --loop      shape the end to fade back to bare pads so a looping booth video has a soft seam
  --seed      change for a different but still deterministic variation

Fmaj9 / Am7(9) / Dm9 / Bbmaj7, two bars each. Pads + pluck arpeggio + soft kick/hat/snap +
sub bass + vinyl crackle. Peak normalised to -1 dBFS; loudness is set by master_audio.sh.
"""
import argparse, wave
import numpy as np
from scipy.signal import lfilter, butter

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("--duration", type=float, required=True)
ap.add_argument("--bpm", type=float, default=90.0)
ap.add_argument("--hits", default="")
ap.add_argument("--breaks", default="")
ap.add_argument("--loop", action="store_true")
ap.add_argument("--seed", type=int, default=1405)
A = ap.parse_args()

SR = 44100
DUR = A.duration
N = int(SR * DUR)
BEAT = 60.0 / A.bpm
BAR = BEAT * 4
rng = np.random.default_rng(A.seed)
L = np.zeros(N); R = np.zeros(N)
HITS = sorted(float(x) for x in A.hits.split(",") if x.strip())
BREAKS = [tuple(float(v) for v in b.split("-")) for b in A.breaks.split(",") if b.strip()]

def midi(m): return 440.0 * 2 ** ((m - 69) / 12.0)

PROG = [[53, 60, 64, 67, 69], [57, 60, 64, 67, 71], [50, 57, 60, 64, 65], [46, 57, 62, 65, 69]]
CH_LEN = 2 * BAR
def chord_at(t): return PROG[int(t // CH_LEN) % 4]

def add(buf, start, sig):
    s = int(start * SR)
    if s >= N: return
    if s < 0: sig = sig[-s:]; s = 0
    e = min(N, s + len(sig)); buf[s:e] += sig[: e - s]

def addst(start, sig, pan=None):
    if pan is None: add(L, start, sig); add(R, start, sig)
    else: add(L, start, sig * (1 - pan)); add(R, start, sig * pan)

# groove window: starts after a 2-bar intro, ends ~1.5 bars before the end
GROOVE_A = min(2 * BAR, DUR * 0.25)
GROOVE_B = max(GROOVE_A, DUR - (2.0 * BAR if A.loop else 1.0 * BAR))
ARP_END = DUR - (1.6 * BAR if A.loop else 0.6 * BAR)

# ---------- pads ----------
padL = np.zeros(N); padR = np.zeros(N)
for c in range(int(np.ceil(DUR / CH_LEN))):
    s = c * CH_LEN; notes = PROG[c % 4]
    tt = np.arange(int((CH_LEN + 1.8) * SR)) / SR
    env = np.minimum(1.0, tt / 1.1) * np.where(tt < CH_LEN, 1.0, np.exp(-(tt - CH_LEN) * 2.2))
    for k, m in enumerate(notes):
        for det, side in ((-0.09, 0), (0.09, 1)):
            w = 2 * np.pi * (rng.random() + midi(m) * (1 + det / 100) * tt)
            sig = (np.sin(w) + 0.35 * np.sin(2 * w) + 0.15 * np.sin(3 * w) + 0.06 * np.sin(4 * w)) * env * (0.5 if k == 0 else 0.32)
            add(padL if side == 0 else padR, s, sig)
b, a = butter(2, 1800 / (SR / 2)); padL = lfilter(b, a, padL); padR = lfilter(b, a, padR)
t_all = np.arange(N) / SR
breath = (0.85 + 0.15 * np.sin(2 * np.pi * 0.11 * t_all)) * np.minimum(1, t_all / 1.6)
L += padL * breath * 0.055; R += padR * breath * 0.055

# ---------- voices ----------
def pluck_sig(m, vel, decay=3.2):
    tt = np.arange(int(SR * 1.6)) / SR; f = midi(m)
    env = np.exp(-tt * decay) * np.minimum(1, tt / 0.004)
    return (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 6)) * env * vel

def bass_note(t0, m, dur):
    tt = np.arange(int((dur + 0.3) * SR)) / SR; f = midi(m)
    env = np.minimum(1, tt / 0.01) * np.where(tt < dur, 1.0, np.exp(-(tt - dur) * 14)) * np.exp(-tt * 0.6)
    addst(t0, (np.sin(2 * np.pi * f * tt) + 0.18 * np.sin(4 * np.pi * f * tt)) * env * 0.12)

duck = np.ones(N)
def kick(t0):
    tt = np.arange(int(SR * 0.45)) / SR
    addst(t0, np.sin(2 * np.pi * np.cumsum(48 + 70 * np.exp(-tt * 28)) / SR) * np.exp(-tt * 7.5) * 0.34)
    s = int(t0 * SR); n = int(SR * 0.32); e = min(N, s + n)
    if s < N: duck[s:e] = np.minimum(duck[s:e], 0.55 + 0.45 * (np.arange(e - s) / n))

hp_b, hp_a = butter(2, 6000 / (SR / 2), "high")
def hat(t0, vel, pan=0.55):
    n = int(SR * 0.06); x = lfilter(hp_b, hp_a, rng.uniform(-1, 1, n)) * np.exp(-np.arange(n) / SR * 70) * vel * 1.4
    add(L, t0, x * 0.8 * (1.2 - pan)); add(R, t0, x * (0.2 + pan))

lp_b, lp_a = butter(2, 2500 / (SR / 2))
def snap(t0):
    n = int(SR * 0.2); addst(t0, lfilter(lp_b, lp_a, rng.uniform(-1, 1, n)) * np.exp(-np.arange(n) / SR * 20) * 0.22)

def riser(t_end, length=2.0, gain=0.06):
    n = int(length * SR); x = rng.uniform(-1, 1, n); out = np.zeros(n); lp = 0.0; tt = np.arange(n) / n
    for i in range(0, n, 256):
        k = 1 - np.exp(-2 * np.pi * (300 + 6000 * tt[i] ** 2) / SR)
        seg, _ = lfilter([k], [1, -(1 - k)], x[i:i + 256], zi=[lp * (1 - k)]); out[i:i + 256] = seg; lp = seg[-1]
    addst(t_end - length, out * tt ** 2 * gain)

def boom(t0):
    tt = np.arange(int(SR * 1.6)) / SR
    addst(t0, np.sin(2 * np.pi * np.cumsum(40 + 30 * np.exp(-tt * 6)) / SR) * np.exp(-tt * 2.6) * 0.22)

def in_break(t): return any(x <= t < y for x, y in BREAKS)

# ---------- arpeggio (pattern changes at each hit) ----------
PATS = [[0, 2, 1, 3, 4, 3, 1, 2], [0, 3, 1, 4, 2, 4, 1, 3], [4, 2, 3, 1, 2, 0, 1, 3]]
def section(t): return sum(1 for h in HITS if t >= h) % len(PATS)
t = min(2.0, DUR * 0.1); k = 0; step = BEAT / 2; t_arp0 = t
while t < ARP_END:
    upper = sorted(chord_at(t)[1:]); pat = PATS[section(t)]
    m = upper[pat[k % 8] % len(upper)] + 12
    v = (0.055 if k % 2 == 0 else 0.0385)
    if t < GROOVE_A: v *= 0.6 + 0.4 * (t - t_arp0) / max(0.1, GROOVE_A - t_arp0)
    if t > ARP_END - 4: v *= max(0, (ARP_END - t) / 4)
    addst(t, pluck_sig(m, v), 0.35 if k % 2 == 0 else 0.65)
    t += step; k += 1

bt = GROOVE_A; bi = 0
while bt < GROOVE_B:
    if not in_break(bt):
        if bi % 4 == 0: kick(bt)
        if bi % 8 == 6: kick(bt + BEAT * 0.5)
        if bi % 4 == 2: snap(bt)
        hat(bt + BEAT / 2, 0.05)
        if bi % 2 == 1: hat(bt + BEAT * 0.75, 0.025, 0.4)
        if bi % 2 == 0:
            root = chord_at(bt + 0.01)[0]
            bass_note(bt, root - 12 if root > 47 else root, BEAT * 1.6)
    bt += BEAT; bi += 1

for h in HITS:
    if 2.0 < h < DUR: riser(h, 2.0, 0.06); boom(h)
riser(GROOVE_A, min(1.2, GROOVE_A), 0.04)
L *= 0.6 + 0.4 * duck; R *= 0.6 + 0.4 * duck

# intro sparkle + resolve bell near the end
for t0, m in ((0.4, 96), (0.9, 91), (1.4, 100), (1.9, 93), (2.4, 98), (2.9, 103)):
    if t0 < DUR: addst(t0, pluck_sig(m, 0.028), rng.uniform(0.2, 0.8))
bell = max(0.0, DUR - (7.6 if A.loop else 3.0))
for m, d in ((72, 0.0), (79, 0.09), (84, 0.18)): addst(bell + d, pluck_sig(m, 0.06, 1.6), 0.5)

# vinyl crackle
for i in np.nonzero(rng.random(N) < 0.00035)[0]:
    seg = np.exp(-np.arange(40) / 6) * rng.uniform(-1, 1, 40) * rng.uniform(0.01, 0.03); e = min(N, i + 40)
    (L if rng.random() < 0.5 else R)[i:e] += seg[: e - i]

g = 0.89 / max(np.abs(L).max(), np.abs(R).max())
pcm = (np.clip(np.stack([L * g, R * g], axis=1), -1, 1) * 32767).astype("<i2")
with wave.open(A.out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print(f"wrote {A.out} ({DUR}s, hits={HITS}, breaks={BREAKS}, loop={A.loop})")
