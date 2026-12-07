"""Calm night-tech lo-fi bed for the NYXON expo story (15 s, 44.1 kHz stereo WAV).

Pure Python (no numpy). Deterministic (seeded noise).
Layers: shimmer riser (0-2s) -> pads + pluck arpeggio + soft kick/hat (2-12.5s) -> held resolve (12.5-15s).
"""
import math, random, struct, sys, wave

SR = 44100
DUR = 15.6  # a little tail; trimmed/faded in ffmpeg
N = int(SR * DUR)
BPM = 90.0
BEAT = 60.0 / BPM
random.seed(13)

def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)

L = [0.0] * N
R = [0.0] * N

def add(buf, i, v):
    if 0 <= i < N:
        buf[i] += v

# ---- chord plan (time in seconds) -------------------------------------
# Fmaj9 / Am7 / Dm9 / Bbmaj7 / Fmaj9(resolve)
CH = [
    (0.0,  [53, 60, 64, 67, 69]),      # F2 C4 E4 G4 A4  (Fmaj9 colour)
    (2.67, [57, 60, 64, 67, 71]),      # Am7(9)
    (5.33, [50, 57, 60, 64, 65]),      # Dm9
    (8.0,  [46, 57, 62, 65, 69]),      # Bbmaj7
    (10.67,[48, 55, 60, 64, 67]),      # C (sus colour) -> lift
    (12.5, [53, 60, 64, 67, 72]),      # Fmaj9 resolve
]

def chord_at(t):
    cur = CH[0][1]
    for start, notes in CH:
        if t >= start:
            cur = notes
    return cur

# ---- pad: additive soft saw, slow attack per chord, gentle LFO ---------------
def pad():
    lp_l = lp_r = 0.0
    phases = {}
    for i in range(N):
        t = i / SR
        # chord envelope crossfade (0.6s) handled by per-note gain smoothing
        notes = chord_at(t)
        # find chord start
        st = max(s for s, _ in CH if s <= t)
        a = min(1.0, (t - st) / 0.9)
        prev = chord_at(st - 0.001) if st > 0 else notes
        sl = sr = 0.0
        for idx, (setn, g) in enumerate(((notes, a), (prev, 1.0 - a))):
            if g <= 0:
                continue
            for k, m in enumerate(setn):
                f = midi(m)
                for det, side in ((-0.09, 0), (0.09, 1)):
                    key = (m, det, idx)
                    ph = phases.get(key, random.random()) + f * (1 + det / 100.0) / SR
                    ph -= int(ph)
                    phases[key] = ph
                    # 4-harmonic soft saw
                    s = (math.sin(2 * math.pi * ph) + 0.35 * math.sin(4 * math.pi * ph)
                         + 0.15 * math.sin(6 * math.pi * ph) + 0.06 * math.sin(8 * math.pi * ph))
                    w = g * (0.5 if k == 0 else 0.32)
                    if side == 0:
                        sl += s * w
                    else:
                        sr += s * w
        # global swell: fade in over the intro, slight breathing
        env = min(1.0, t / 1.6) * (0.85 + 0.15 * math.sin(2 * math.pi * 0.11 * t))
        # one-pole lowpass with slowly opening cutoff
        cut = 900 + 1400 * min(1.0, t / 6.0)
        k = 1 - math.exp(-2 * math.pi * cut / SR)
        lp_l += k * (sl - lp_l)
        lp_r += k * (sr - lp_r)
        L[i] += lp_l * env * 0.055
        R[i] += lp_r * env * 0.055

# ---- pluck arpeggio (8ths) from 2.0s to 12.5s, last note rings ------------------
def pluck(t0, m, vel, pan):
    f = midi(m)
    n = int(SR * 1.6)
    s0 = int(t0 * SR)
    for j in range(n):
        tt = j / SR
        env = math.exp(-tt * 3.2) * min(1.0, tt / 0.004)
        v = (math.sin(2 * math.pi * f * tt) + 0.3 * math.sin(4 * math.pi * f * tt) * math.exp(-tt * 6)) * env * vel
        add(L, s0 + j, v * (1 - pan))
        add(R, s0 + j, v * pan)

def arps():
    pattern = [0, 2, 1, 3, 4, 3, 1, 2]
    step = BEAT / 2
    t = 2.0
    k = 0
    while t < 12.45:
        notes = chord_at(t)
        upper = sorted(notes[1:])
        m = upper[pattern[k % len(pattern)] % len(upper)] + 12
        vel = 0.06 if k % 2 == 0 else 0.042
        pan = 0.35 if k % 2 == 0 else 0.65
        pluck(t, m, vel, pan)
        t += step
        k += 1
    # resolve bell at 12.5
    for m, d in ((72, 0.0), (79, 0.09), (84, 0.18)):
        pluck(12.5 + d, m, 0.07, 0.5)

# ---- drums: soft lo-fi kick + hat, 2.0 -> 12.5 ----------------------------------
duck = [1.0] * N

def kick(t0):
    s0 = int(t0 * SR)
    n = int(SR * 0.45)
    ph = 0.0
    for j in range(n):
        tt = j / SR
        f = 48 + 70 * math.exp(-tt * 28)
        ph += f / SR
        v = math.sin(2 * math.pi * ph) * math.exp(-tt * 7.5) * 0.34
        add(L, s0 + j, v)
        add(R, s0 + j, v)
    # sidechain duck (pads/plucks)
    for j in range(int(SR * 0.32)):
        if 0 <= s0 + j < N:
            duck[s0 + j] = min(duck[s0 + j], 0.55 + 0.45 * (j / (SR * 0.32)))

def hat(t0, vel):
    s0 = int(t0 * SR)
    n = int(SR * 0.06)
    hp = prev = 0.0
    for j in range(n):
        x = random.uniform(-1, 1)
        hp = 0.85 * (hp + x - prev)
        prev = x
        v = hp * math.exp(-j / SR * 70) * vel
        add(L, s0 + j, v * 0.8)
        add(R, s0 + j, v)

def snap(t0):
    s0 = int(t0 * SR)
    n = int(SR * 0.18)
    lp = 0.0
    for j in range(n):
        x = random.uniform(-1, 1)
        lp += 0.35 * (x - lp)
        v = lp * math.exp(-j / SR * 22) * 0.12
        add(L, s0 + j, v)
        add(R, s0 + j, v)

def drums():
    t = 2.0
    b = 0
    while t < 12.45:
        if b % 4 in (0,):
            kick(t)
        if b % 4 == 2:
            kick(t + BEAT * 0.5) if b % 8 == 6 else None
            snap(t)
        hat(t + BEAT / 2, 0.05)
        if b % 2 == 1:
            hat(t + BEAT * 0.75, 0.025)
        t += BEAT
        b += 1

# ---- intro shimmer riser 0 -> 2.0s, sparkle "twinkles" ---------------------------
def intro():
    lp = 0.0
    for i in range(int(SR * 2.1)):
        t = i / SR
        x = random.uniform(-1, 1)
        cut = 300 + 5000 * (t / 2.1) ** 2
        k = 1 - math.exp(-2 * math.pi * cut / SR)
        lp += k * (x - lp)
        v = lp * (t / 2.1) ** 2 * 0.07
        L[i] += v
        R[i] += v
    for t0, m in ((0.25, 96), (0.6, 91), (0.95, 100), (1.3, 93), (1.62, 98), (1.9, 103)):
        pluck(t0, m, 0.03, random.uniform(0.2, 0.8))

# ---- vinyl crackle bed ------------------------------------------------------
def crackle():
    for i in range(N):
        if random.random() < 0.00035:
            a = random.uniform(0.01, 0.035)
            for j in range(40):
                add(L if random.random() < 0.5 else R, i + j, a * math.exp(-j / 6) * random.uniform(-1, 1))

print("pad", file=sys.stderr); pad()
for i in range(N):  # sidechain applies to pads only (drums added after)
    pass
print("arp", file=sys.stderr); arps()
print("drums", file=sys.stderr); drums()
# apply duck to whole mix lightly (gives lo-fi pump)
for i in range(N):
    L[i] *= 0.6 + 0.4 * duck[i]
    R[i] *= 0.6 + 0.4 * duck[i]
print("intro", file=sys.stderr); intro()
crackle()

# normalize to -1 dBFS peak
peak = max(max(abs(x) for x in L), max(abs(x) for x in R)) or 1.0
g = 0.89 / peak
out = sys.argv[1]
with wave.open(out, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    frames = bytearray()
    for i in range(N):
        frames += struct.pack("<hh", int(max(-1, min(1, L[i] * g)) * 32767), int(max(-1, min(1, R[i] * g)) * 32767))
    w.writeframes(bytes(frames))
print("wrote", out, file=sys.stderr)
