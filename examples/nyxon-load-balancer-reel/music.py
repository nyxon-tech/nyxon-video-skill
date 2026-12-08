"""Original score for "How a load balancer works" (Nyxon reel), synthesized offline, no samples.

120 BPM -> beat 0.5 s, bar 2.0 s. Every story beat lands on a downbeat:
  0-4   calm: pad + soft arp            (one server copes)
  4-8   pressure: kick, 16th hats, riser, dissonant pulse  (server overloads)
  8-10  pull-back: sub drop, pad only   (servers added, nobody distributes)
  10-12 build: snare roll + riser       (load balancer arrives)
  12-18 full groove, bright arp         (round robin, all green)
  18-20 break: filtered, kick + drone   (server 2 down)
  20-24 groove returns                  (traffic rerouted)
  24-30 outro: pad + arp, chord hit at 26 on the logo, fade
Run:  python music.py   -> assets/music/bed.wav (+ bed.mp3 via ffmpeg)
"""
import os
import subprocess
import wave

import numpy as np
from scipy.signal import butter, lfilter

SR = 44100
DUR = 40.0
BEAT = 0.5
BAR = 2.0
N = int(DUR * SR)
rng = np.random.default_rng(2026)
L = np.zeros(N)
R = np.zeros(N)

PROG = [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [48, 52, 55]), (55, [55, 59, 62])]  # Am F C G


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def filt(x, fc, kind="low", order=2):
    b, a = butter(order, min(max(fc, 20), SR * 0.45) / (SR / 2), kind)
    return lfilter(b, a, x)


def tv(n):
    return np.arange(n) / SR


def saw(f, n, maxf=8000.0):
    t = tv(n)
    out = np.zeros(n)
    k = 1
    while k * f < maxf and k < 50:
        out += np.sin(2 * np.pi * k * f * t) / k
        k += 1
    return out * (2 / np.pi)


def env(n, a, tau, rel=0.03):
    t = tv(n)
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / tau)
    r = int(rel * SR)
    if n > r > 0:
        e[-r:] *= np.linspace(1, 0, r)
    return e


def put(t0, sig, gain=1.0, pan=0.0):
    i = int(round(t0 * SR))
    if i >= N:
        return
    sig = sig[: N - i]
    L[i : i + len(sig)] += sig * gain * np.sqrt(0.5 * (1 - pan))
    R[i : i + len(sig)] += sig * gain * np.sqrt(0.5 * (1 + pan))


def chord_at(t):
    return PROG[int(t // BAR) % 4]


# ---------- instruments
def kick(t0, g=1.0):
    n = int(0.42 * SR)
    t = tv(n)
    f = 46 + 110 * np.exp(-t / 0.035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    put(t0, np.sin(ph) * env(n, 0.001, 0.16), 0.95 * g)


def hat(t0, g=0.18, open_=False):
    n = int((0.22 if open_ else 0.05) * SR)
    x = filt(rng.standard_normal(n), 7000, "high") * env(n, 0.001, 0.08 if open_ else 0.014)
    put(t0, x, g, pan=0.25)


def clap(t0, g=0.32):
    n = int(0.25 * SR)
    x = filt(rng.standard_normal(n), 1500, "high")
    e = np.zeros(n)
    for o in (0, 0.012, 0.024):
        i = int(o * SR)
        e[i:] += env(n - i, 0.001, 0.06)
    put(t0, x * e * 0.6, g, pan=-0.1)


def snare(t0, g=0.25):
    n = int(0.16 * SR)
    x = filt(rng.standard_normal(n), 900, "high") * env(n, 0.001, 0.05)
    x += np.sin(2 * np.pi * 190 * tv(n)) * env(n, 0.001, 0.04) * 0.5
    put(t0, x, g)


def bass(t0, note, dur, g=0.32, fc=600):
    n = int(dur * SR)
    f = midi(note - 24)
    x = saw(f, n, 3000) * 0.6 + np.sin(2 * np.pi * f * tv(n)) * 0.7
    put(t0, filt(x, fc) * env(n, 0.005, dur * 0.9, 0.02), g)


def pluck(t0, note, g=0.13, fc=3200, pan=0.0):
    n = int(0.45 * SR)
    f = midi(note)
    x = saw(f, n, 9000) + saw(f * 1.004, n, 9000) * 0.6
    put(t0, filt(x, fc) * env(n, 0.002, 0.11), g, pan)


def pad(t0, notes, dur, g=0.09, fc=1200):
    n = int(dur * SR)
    x = np.zeros(n)
    for k, m in enumerate(notes):
        for det in (0.997, 1.0, 1.003):
            x += saw(midi(m) * det, n, 5000) * (0.8 if k else 1.0)
    e = np.minimum(1, tv(n) / 0.35) * np.minimum(1, (dur - tv(n)) / 0.35).clip(0, 1)
    put(t0, filt(x, fc) * e, g / len(notes))


def riser(t0, dur, g=0.12):
    n = int(dur * SR)
    x = rng.standard_normal(n)
    out = np.zeros(n)
    seg = int(0.05 * SR)
    for i in range(0, n, seg):
        fc = 300 + 7000 * (i / n) ** 2
        out[i : i + seg] = filt(x[i : i + seg], fc)
    put(t0, out * np.linspace(0, 1, n) ** 2, g)


def sub_drop(t0, g=0.6):
    n = int(1.4 * SR)
    t = tv(n)
    f = 70 * np.exp(-t / 0.6) + 32
    put(t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.005, 0.7), g)


def drone(t0, dur, note=45, g=0.12):
    n = int(dur * SR)
    x = saw(midi(note), n, 1500) + saw(midi(note + 1) * 1.0, n, 1500) * 0.4  # tense minor 2nd
    put(t0, filt(x, 500) * np.minimum(1, tv(n) / 0.2) * np.minimum(1, (dur - tv(n)) / 0.3).clip(0, 1), g)


# ---------- arrangement
GROOVE = lambda t: (12 <= t < 16) or (18 <= t < 22) or (26 <= t < 34)
for bar in range(20):
    t = bar * BAR
    root, notes = chord_at(t)
    if not (16 <= t < 18):
        fc = 900 if t < 4 else 1500 if t < 12 else 1100 if 22 <= t < 26 else 2800 if t < 34 else 1400
        pad(t, [n + 12 for n in notes], BAR + 0.3, 0.10, fc)

    for b in range(4):
        tb = t + b * BEAT
        for h in range(2):
            ta = tb + h * BEAT / 2
            idx = (b * 2 + h) % 4
            nn = (notes + [notes[0] + 12])[idx] + 12
            pn = 0.3 if h else -0.3
            if t < 4:
                pluck(ta, nn, 0.08, 1800, pn)
            elif t < 8:
                pluck(ta, nn, 0.09, 2600, pn)
            elif GROOVE(t):
                pluck(ta, nn + (12 if 26 <= t < 32 and h else 0), 0.11, 4600 if t >= 26 else 4000, pn)
            elif 22 <= t < 26:
                pluck(ta, nn - 12, 0.08, 1500, pn)
            elif t >= 34:
                pluck(ta, nn, 0.08 * max(0.0, 1 - (ta - 34) / 6.0), 2400, pn)

        if 4 <= t < 8:
            kick(tb)
            for s in range(4):
                hat(tb + s * BEAT / 4, 0.08 + 0.05 * ((t - 4) / 4))
            bass(tb, root, BEAT * 0.45, 0.28, 500)
            bass(tb + BEAT / 2, root, BEAT * 0.45, 0.24, 500)
        elif 22 <= t < 26:
            kick(tb, 1.05)
            if b in (1, 3):
                clap(tb, 0.28)
            for s in range(4):
                hat(tb + s * BEAT / 4, 0.12)
            for s in range(4):
                bass(tb + s * BEAT / 4, root - 12 if s % 2 == 0 else root, BEAT * 0.22, 0.30, 1400)
        elif GROOVE(t):
            kick(tb)
            hat(tb + BEAT / 2, 0.16, open_=True)
            hat(tb + BEAT / 4, 0.07)
            hat(tb + 3 * BEAT / 4, 0.07)
            if b in (1, 3):
                clap(tb)
            bass(tb + BEAT / 2, root, BEAT * 0.45, 0.32, 900)
            bass(tb + 3 * BEAT / 4, root + 12 if b == 3 else root, BEAT * 0.22, 0.2, 900)
        elif 16 <= t < 18:
            kick(tb, 0.8)
        elif 0 <= t < 4 and b % 2 == 1:
            hat(tb + BEAT / 2, 0.06)
        elif 34 <= t < 36:
            kick(tb, 0.6 * (1 - (tb - 34) / 2))

# pressure while the single server buckles
for i in range(16):
    pluck(6.0 + i * BEAT / 4, 70, 0.05 + 0.03 * i / 16, 2000)
riser(4.0, 4.0, 0.10)
sub_drop(8.0, 0.55)
for i in range(8):
    hat(8.0 + i * BEAT / 2, 0.07)
# build into the load balancer (lands at 10.6)
riser(10.0, 2.0, 0.10)
for i in range(16):
    snare(11.0 + i * BEAT / 8, 0.08 + 0.18 * i / 16)
sub_drop(12.0, 0.4)
# server 2 down
drone(16.0, 2.1, 45, 0.14)
riser(17.0, 1.0, 0.07)
# botnet attack: alarm pulses + riser into the Cloudflare hit at 26.3
for i in range(8):
    tb = 22.0 + i * BAR / 2
    for f in (82, 81):
        pluck(tb, f, 0.06, 2600)
for i in range(32):
    pluck(24.0 + i * BEAT / 4, 70 + (i % 2), 0.04 + 0.04 * i / 32, 2400)
riser(24.2, 2.1, 0.13)
sub_drop(26.0, 0.6)
for m in (57, 64, 69, 72):
    n = int(2.0 * SR)
    put(26.0, filt(saw(midi(m), n, 6000), 3000) * env(n, 0.005, 0.8), 0.05)
# logo chord at 34.4
for m in (57, 64, 69, 72, 76):
    n = int(5.0 * SR)
    put(34.4, filt(saw(midi(m), n, 6000), 2500) * env(n, 0.005, 1.6), 0.05)
sub_drop(34.4, 0.45)

# ---------- master
mix = np.stack([L, R])
mix = np.tanh(mix * 1.6) / np.tanh(1.6)
fade = np.ones(N)
fn = int(1.2 * SR)
fade[-fn:] = np.linspace(1, 0, fn)
mix *= fade
mix /= np.max(np.abs(mix)) + 1e-9
mix *= 0.89

os.makedirs("assets/music", exist_ok=True)
out = "assets/music/bed.wav"
with wave.open(out, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix.T * 32767).astype(np.int16).tobytes())
ff = os.path.expanduser("~/.chatcut/cache/ffmpeg/8.1/win32-x64/ffmpeg.exe")
subprocess.run([ff, "-v", "error", "-y", "-i", out, "-b:a", "192k", "assets/music/bed.mp3"], check=True)
print("wrote", out, "and bed.mp3")
