"""90 s night-tech lo-fi bed for the NYXON booth loop (numpy/scipy, deterministic).

Run:  uv run --with numpy --with scipy python -I tools/synth_booth.py out.wav
Sections follow the video: intro 0-9.5 (pads + sparkle), groove 9.5-155 with
risers into 48 / 101 / 145, outro 155-168 back to bare pads so the loop seam is soft.
"""
import sys, wave
import numpy as np
from scipy.signal import lfilter, butter

SR = 44100
DUR = 90.0
N = int(SR * DUR)
BPM = 90.0
BEAT = 60.0 / BPM
BAR = BEAT * 4
rng = np.random.default_rng(1405)
L = np.zeros(N); R = np.zeros(N)

def midi(m): return 440.0 * 2 ** ((m - 69) / 12.0)

PROG = [
    [53, 60, 64, 67, 69],   # Fmaj9
    [57, 60, 64, 67, 71],   # Am7(9)
    [50, 57, 60, 64, 65],   # Dm9
    [46, 57, 62, 65, 69],   # Bbmaj7
]
CH_LEN = 2 * BAR  # 5.333 s per chord
def chord_idx(t): return int(t // CH_LEN) % len(PROG)
def chord_at(t): return PROG[chord_idx(t)]

def add(buf, start, sig):
    s = int(start * SR)
    if s >= N: return
    e = min(N, s + len(sig))
    if s < 0:
        sig = sig[-s:]; s = 0
    buf[s:e] += sig[: e - s]

def addst(start, sig, pan=None):
    """pan=None -> full level both sides (drums/bass); else equal-sum pan like the story synth."""
    if pan is None:
        add(L, start, sig); add(R, start, sig)
    else:
        add(L, start, sig * (1 - pan)); add(R, start, sig * pan)

# ---------------- pads ----------------
padL = np.zeros(N); padR = np.zeros(N)
n_ch = int(np.ceil(DUR / CH_LEN))
for c in range(n_ch):
    s = c * CH_LEN
    notes = PROG[c % 4]
    seg_len = CH_LEN + 1.8
    tt = np.arange(int(seg_len * SR)) / SR
    env = np.minimum(1.0, tt / 1.1) * np.where(tt < CH_LEN, 1.0, np.exp(-(tt - CH_LEN) * 2.2))
    for k, m in enumerate(notes):
        f = midi(m)
        for det, side in ((-0.09, 0), (0.09, 1)):
            ph = rng.random() + f * (1 + det / 100) * tt
            w = 2 * np.pi * ph
            sig = np.sin(w) + 0.35 * np.sin(2 * w) + 0.15 * np.sin(3 * w) + 0.06 * np.sin(4 * w)
            sig *= env * (0.5 if k == 0 else 0.32)
            add(padL if side == 0 else padR, s, sig)
b, a = butter(2, 1800 / (SR / 2))
padL = lfilter(b, a, padL); padR = lfilter(b, a, padR)
t_all = np.arange(N) / SR
breath = 0.85 + 0.15 * np.sin(2 * np.pi * 0.11 * t_all)
L += padL * breath * 0.055; R += padR * breath * 0.055

# ---------------- sub bass (groove only) ----------------
def bass_note(t0, m, dur):
    f = midi(m)
    tt = np.arange(int((dur + 0.3) * SR)) / SR
    env = np.minimum(1, tt / 0.01) * np.where(tt < dur, 1.0, np.exp(-(tt - dur) * 14)) * np.exp(-tt * 0.6)
    sig = (np.sin(2 * np.pi * f * tt) + 0.18 * np.sin(4 * np.pi * f * tt)) * env * 0.12
    addst(t0, sig)

# ---------------- pluck ----------------
def pluck_sig(m, vel, decay=3.2):
    f = midi(m)
    tt = np.arange(int(SR * 1.6)) / SR
    env = np.exp(-tt * decay) * np.minimum(1, tt / 0.004)
    return (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 6)) * env * vel

# ---------------- drums ----------------
duck = np.ones(N)
def kick(t0):
    tt = np.arange(int(SR * 0.45)) / SR
    f = 48 + 70 * np.exp(-tt * 28)
    ph = np.cumsum(f) / SR
    addst(t0, np.sin(2 * np.pi * ph) * np.exp(-tt * 7.5) * 0.34)
    s = int(t0 * SR); n = int(SR * 0.32); e = min(N, s + n)
    if s < N:
        duck[s:e] = np.minimum(duck[s:e], 0.55 + 0.45 * (np.arange(e - s) / n))

hp_b, hp_a = butter(2, 6000 / (SR / 2), "high")
def hat(t0, vel, pan=0.55):
    n = int(SR * 0.06)
    x = lfilter(hp_b, hp_a, rng.uniform(-1, 1, n))
    add(L, t0, x * np.exp(-np.arange(n) / SR * 70) * vel * 1.4 * 0.8 * (1.2 - pan)); add(R, t0, x * np.exp(-np.arange(n) / SR * 70) * vel * 1.4 * (0.2 + pan))

lp_b, lp_a = butter(2, 2500 / (SR / 2))
def snap(t0):
    n = int(SR * 0.2)
    x = lfilter(lp_b, lp_a, rng.uniform(-1, 1, n))
    addst(t0, x * np.exp(-np.arange(n) / SR * 20) * 0.22)

def riser(t_end, length=2.0, gain=0.07):
    n = int(length * SR)
    x = rng.uniform(-1, 1, n)
    out = np.zeros(n); lp = 0.0
    tt = np.arange(n) / n
    # time-varying one-pole (vectorised by blocks)
    blk = 256
    for i in range(0, n, blk):
        cut = 300 + 6000 * tt[i] ** 2
        k = 1 - np.exp(-2 * np.pi * cut / SR)
        bb, aa = [k], [1, -(1 - k)]
        seg, zf = lfilter(bb, aa, x[i:i + blk], zi=[lp * (1 - k)])
        out[i:i + blk] = seg; lp = seg[-1]
    out *= tt ** 2 * gain
    addst(t_end - length, out)

def boom(t0):
    tt = np.arange(int(SR * 1.6)) / SR
    f = 40 + 30 * np.exp(-tt * 6)
    addst(t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.6) * 0.22)

# ---------------- arrangement ----------------
GROOVE_A, GROOVE_B = 5.33, 82.67    # drums/bass on (bar-aligned)
BREAKS = [(45.1, 46.4), (51.1, 52.4)]
RISERS = [12.2, 46.4, 52.4]  # drums drop, risers
def in_break(t): return any(a <= t < b for a, b in BREAKS)

# arpeggio: varies per section
PATTERNS = {
    "a": ([0, 2, 1, 3, 4, 3, 1, 2], 12, 0.055),
    "b": ([0, 3, 1, 4, 2, 4, 1, 3], 12, 0.05),
    "c": ([4, 2, 3, 1, 2, 0, 1, 3], 12, 0.05),
}
def section(t):
    if t < 12.2: return "a"
    if t < 46.4: return "b"
    return "c"

step = BEAT / 2
t = 2.0; k = 0
while t < 84.0:
    notes = chord_at(t); upper = sorted(notes[1:])
    pat, octv, vel = PATTERNS[section(t)]
    m = upper[pat[k % 8] % len(upper)] + octv
    v = vel if k % 2 == 0 else vel * 0.7
    if t < 5.33: v *= 0.6 + 0.4 * (t - 2) / 3.33
    if t > 80: v *= max(0, (84 - t) / 4)
    addst(t, pluck_sig(m, v), 0.35 if k % 2 == 0 else 0.65)
    # sparkle octave on products section, every other bar's first 8th
    if section(t) == "b" and k % 16 == 0:
        addst(t + 0.01, pluck_sig(m + 12, 0.025, 2.0), 0.8)
    t += step; k += 1

# drums + bass
bt = GROOVE_A; bi = 0
while bt < GROOVE_B:
    if not in_break(bt):
        if bi % 4 == 0: kick(bt)
        if bi % 8 == 6: kick(bt + BEAT * 0.5)
        if bi % 4 == 2: snap(bt)
        hat(bt + BEAT / 2, 0.05)
        if bi % 2 == 1: hat(bt + BEAT * 0.75, 0.025, 0.4)
        if bi % 2 == 0:
            bass_note(bt, chord_at(bt + 0.01)[0] - 12 if chord_at(bt + 0.01)[0] > 47 else chord_at(bt + 0.01)[0], BEAT * 1.6)
    bt += BEAT; bi += 1

for b2 in RISERS:
    riser(b2, 2.0, 0.06)
    boom(b2)
riser(GROOVE_A, 1.2, 0.04)

L *= 0.6 + 0.4 * duck; R *= 0.6 + 0.4 * duck

# intro sparkle
for t0, m in ((0.4, 96), (0.9, 91), (1.4, 100), (1.9, 93), (2.4, 98), (2.9, 103), (83.0, 96), (83.8, 100), (84.8, 103)):
    addst(t0, pluck_sig(m, 0.028), rng.uniform(0.2, 0.8))
# outro bell resolve
for m, d in ((72, 0.0), (79, 0.09), (84, 0.18)):
    addst(82.4 + d, pluck_sig(m, 0.06, 1.6), 0.5)

# crackle
idx = np.nonzero(rng.random(N) < 0.00035)[0]
burst = np.exp(-np.arange(40) / 6)
for i in idx:
    amp = rng.uniform(0.01, 0.03)
    seg = burst * rng.uniform(-1, 1, 40) * amp
    e = min(N, i + 40)
    (L if rng.random() < 0.5 else R)[i:e] += seg[: e - i]

peak = max(np.abs(L).max(), np.abs(R).max())
g = 0.89 / peak
st = np.stack([L * g, R * g], axis=1)
pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("wrote", sys.argv[1], f"{DUR}s")
