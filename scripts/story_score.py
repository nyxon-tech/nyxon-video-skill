"""Original score that follows a video's STORY — every section of the plot gets its own mood, every reveal a hit.

This is the generic form of the music.py written for each Nyxon explainer reel (load balancer, CDN, DNS, rate limit,
HTTP codes, OSI, cycle detection, database, batch-vs-stream …). Synthesised offline (numpy + scipy), seeded, licence-
free, deterministic. Use synth_bgm.py for a calm uniform bed; use this when the picture has chapters.

    uv run --with numpy --with scipy python -I scripts/story_score.py plan.json work/score.wav
    ffmpeg -i work/score.wav -c:a libmp3lame -b:a 256k assets/music/bed.mp3      (master the FINAL video, not the bed)

plan.json
{
  "duration": 31, "bpm": 120, "seed": 2026,
  "progression": "Am F C G",            # one chord per bar; any triads: C Cm D# Ebm F#m G7 Bdim …
  "sections": [                          # from/to in seconds; snap them to bars (bar = 240/bpm s) for a tight feel
    {"from": 0,  "to": 4,  "mood": "calm"},
    {"from": 4,  "to": 8,  "mood": "pressure"},
    {"from": 8,  "to": 10, "mood": "drop"},
    {"from": 10, "to": 12, "mood": "build"},
    {"from": 12, "to": 24, "mood": "groove", "bell": true},
    {"from": 24, "to": 26, "mood": "break"},
    {"from": 26, "to": 31, "mood": "outro"}
  ],
  "hits": [12.0, 26.0],                  # impacts (boom + noise crash) on reveals / logo lands; a riser precedes each
  "rewind": [3.0],                       # tape-stop into silence at these times (the "⏪ rewind" hook trick)
  "fade_out": 1.5
}
Moods: calm (pad + soft arp) · pressure (4/4 kick, 16th hats, dissonant pulse) · drop (sub drop, pad only) ·
build (snare roll + riser into the next section) · groove (kick, clap, hats, bass, bright arp) · break (filtered drone +
kick) · dark (minor drone, low pulse — errors, attacks) · glitch (stutter hits — crashes, 500s) · outro (pad + arp,
gentle) · silence. Per section you can add "bell": true (pentatonic hook) and "chords": "Am Dm Am E" (override).
Peak-normalised to -1 dBFS. Loudness is set on the finished video by master_social.sh.
"""
import json
import sys
import wave

import numpy as np
from scipy.signal import butter, lfilter

SR = 44100
NOTE = {"C": 0, "C#": 1, "DB": 1, "D": 2, "D#": 3, "EB": 3, "E": 4, "F": 5, "F#": 6, "GB": 6, "G": 7, "G#": 8,
        "AB": 8, "A": 9, "A#": 10, "BB": 10, "B": 11}


def chord_notes(name):
    """'Am' -> (root midi, [triad midi]); roots sit between E3 and D#4."""
    n = name.strip()
    root, qual = (n[:2], n[2:]) if len(n) > 1 and n[1] in "#b" else (n[:1], n[1:])
    key = root[0].upper() + {"#": "#", "b": "B"}.get(root[1:], "")
    if key not in NOTE:
        raise ValueError(f"unknown chord {name!r}")
    r = 52 + (NOTE[key] - 4) % 12
    if qual.startswith("dim"):
        tri = [r, r + 3, r + 6]
    elif qual.startswith("m") and not qual.startswith("maj"):
        tri = [r, r + 3, r + 7]
    else:
        tri = [r, r + 4, r + 7]
    if "7" in qual:
        tri.append(r + (11 if "maj7" in qual else 10))
    return r, tri


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


class Score:
    def __init__(self, plan):
        self.p = plan
        self.dur = float(plan["duration"])
        self.n = int(self.dur * SR)
        self.L = np.zeros(self.n)
        self.R = np.zeros(self.n)
        self.beat = 60.0 / float(plan.get("bpm", 120))
        self.bar = self.beat * 4
        self.rng = np.random.default_rng(int(plan.get("seed", 1405)))
        self.prog = [chord_notes(c) for c in plan.get("progression", "Am F C G").split()]

    # ---------- primitives
    def tv(self, n):
        return np.arange(n) / SR

    def filt(self, x, fc, kind="low", order=2):
        b, a = butter(order, min(max(fc, 20), SR * 0.45) / (SR / 2), kind)
        return lfilter(b, a, x)

    def saw(self, f, n, maxf=8000.0):
        t = self.tv(n)
        out = np.zeros(n)
        k = 1
        while k * f < maxf and k < 40:
            out += np.sin(2 * np.pi * k * f * t) / k
            k += 1
        return out * (2 / np.pi)

    def env(self, n, a, tau, rel=0.03):
        t = self.tv(n)
        e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / tau)
        r = int(rel * SR)
        if n > r > 0:
            e[-r:] *= np.linspace(1, 0, r)
        return e

    def put(self, t0, sig, gain=1.0, pan=0.0):
        i = int(round(t0 * SR))
        if i >= self.n or i + len(sig) <= 0:
            return
        if i < 0:
            sig, i = sig[-i:], 0
        sig = sig[: self.n - i]
        self.L[i: i + len(sig)] += sig * gain * np.sqrt(0.5 * (1 - pan))
        self.R[i: i + len(sig)] += sig * gain * np.sqrt(0.5 * (1 + pan))

    def chord_at(self, t, sec):
        prog = sec.get("_prog") or self.prog
        return prog[int(t // self.bar) % len(prog)]

    # ---------- instruments
    def kick(self, t0, g=1.0):
        n = int(0.42 * SR)
        f = 46 + 110 * np.exp(-self.tv(n) / 0.035)
        self.put(t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * self.env(n, 0.001, 0.16), 0.9 * g)

    def hat(self, t0, g=0.16, open_=False):
        n = int((0.22 if open_ else 0.05) * SR)
        x = self.filt(self.rng.standard_normal(n), 7000, "high") * self.env(n, 0.001, 0.08 if open_ else 0.014)
        self.put(t0, x, g, pan=0.25)

    def clap(self, t0, g=0.3):
        n = int(0.25 * SR)
        x = self.filt(self.rng.standard_normal(n), 1500, "high")
        e = np.zeros(n)
        for o in (0, 0.012, 0.024):
            i = int(o * SR)
            e[i:] += self.env(n - i, 0.001, 0.06)
        self.put(t0, x * e * 0.6, g, pan=-0.1)

    def snare(self, t0, g=0.22):
        n = int(0.16 * SR)
        x = self.filt(self.rng.standard_normal(n), 900, "high") * self.env(n, 0.001, 0.05)
        x += np.sin(2 * np.pi * 190 * self.tv(n)) * self.env(n, 0.001, 0.04) * 0.5
        self.put(t0, x, g)

    def bass(self, t0, note, dur, g=0.3, fc=600):
        n = int(dur * SR)
        f = midi(note - 24)
        x = self.saw(f, n, 3000) * 0.6 + np.sin(2 * np.pi * f * self.tv(n)) * 0.7
        self.put(t0, self.filt(x, fc) * self.env(n, 0.005, dur * 0.9, 0.02), g)

    def pluck(self, t0, note, g=0.12, fc=3200, pan=0.0):
        n = int(0.45 * SR)
        f = midi(note)
        x = self.saw(f, n, 9000) + self.saw(f * 1.004, n, 9000) * 0.6
        self.put(t0, self.filt(x, fc) * self.env(n, 0.002, 0.11), g, pan)

    def bell(self, t0, note, g=0.09):
        n = int(1.2 * SR)
        f = midi(note + 12)
        t = self.tv(n)
        x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.2)
        self.put(t0, x * self.env(n, 0.002, 0.45), g, pan=0.15)

    def pad(self, t0, notes, dur, g=0.09, fc=1200):
        n = int(dur * SR)
        if n <= 0:
            return
        x = np.zeros(n)
        for k, m in enumerate(notes):
            for det in (0.997, 1.0, 1.003):
                x += self.saw(midi(m) * det, n, 5000) * (0.8 if k else 1.0)
        t = self.tv(n)
        e = np.minimum(1, t / 0.35) * np.clip((dur - t) / 0.35, 0, 1)
        self.put(t0, self.filt(x, fc) * e, g / len(notes))

    def drone(self, t0, note, dur, g=0.12, fc=500):
        n = int(dur * SR)
        if n <= 0:
            return
        f = midi(note - 12)
        x = self.saw(f, n, 2000) + self.saw(f * 1.5 * 1.003, n, 2000) * 0.5
        t = self.tv(n)
        e = np.minimum(1, t / 0.6) * np.clip((dur - t) / 0.4, 0, 1) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.25 * t))
        self.put(t0, self.filt(x, fc) * e, g)

    def riser(self, t_end, dur=1.0, g=0.1):
        n = int(dur * SR)
        x = self.rng.standard_normal(n)
        out = np.zeros(n)
        seg = int(0.05 * SR)
        for i in range(0, n, seg):
            out[i: i + seg] = self.filt(x[i: i + seg], 300 + 7000 * (i / n) ** 2)
        self.put(t_end - dur, out * np.linspace(0, 1, n) ** 2, g)

    def sub_drop(self, t0, g=0.55):
        n = int(1.4 * SR)
        f = 70 * np.exp(-self.tv(n) / 0.6) + 32
        self.put(t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * self.env(n, 0.005, 0.7), g)

    def impact(self, t0, g=0.5):
        self.sub_drop(t0, g)
        n = int(1.6 * SR)
        x = self.filt(self.rng.standard_normal(n), 2500, "high") * self.env(n, 0.001, 0.35)
        self.put(t0, x, 0.18, pan=0.1)
        self.kick(t0, 1.1)

    def stutter(self, t0, note, g=0.12):
        for k in range(6):
            self.pluck(t0 + k * self.beat / 8, note + (12 if k % 2 else 0), g * (1 - k / 8), fc=5000)

    # ---------- moods
    def section(self, s):
        a, b = float(s["from"]), min(float(s["to"]), self.dur)
        if s.get("chords"):
            s["_prog"] = [chord_notes(c) for c in s["chords"].split()]
        mood = s.get("mood", "calm")
        beat, bar = self.beat, self.bar
        first_bar = np.ceil(a / bar - 1e-6) * bar
        # pads follow the chords bar by bar
        if mood not in ("silence",):
            t = np.floor(a / bar) * bar
            while t < b:
                t0, t1 = max(t, a), min(t + bar, b)
                root, tri = self.chord_at(t0 + 1e-3, s)
                if mood in ("dark", "break"):
                    self.drone(t0, root, t1 - t0, 0.11 if mood == "dark" else 0.08, 420 if mood == "break" else 600)
                elif mood != "glitch":
                    fc = {"calm": 1100, "pressure": 1500, "drop": 900, "build": 1700, "groove": 2200, "outro": 1300}.get(mood, 1200)
                    self.pad(t0, tri, t1 - t0 + 0.05, 0.1 if mood in ("calm", "outro", "drop") else 0.08, fc)
                t += bar
        steps = np.arange(np.ceil(a / (beat / 4) - 1e-6) * (beat / 4), b - 1e-6, beat / 4)
        for k, t in enumerate(steps):
            pos = int(round((t % bar) / (beat / 4)))  # 0..15 within the bar
            root, tri = self.chord_at(t + 1e-3, s)
            arp = tri + [tri[0] + 12]
            if mood == "calm" and pos % 4 == 0:
                self.pluck(t, arp[(pos // 4) % len(arp)] + 12, 0.07, 2200, pan=-0.2 + 0.1 * (pos // 4))
            elif mood == "pressure":
                if pos % 4 == 0:
                    self.kick(t, 0.85)
                self.hat(t, 0.1 if pos % 2 else 0.14)
                if pos % 2 == 0:
                    self.pluck(t, tri[0] + (1 if pos % 8 == 6 else 0), 0.06, 1800)  # minor-second rub = tension
            elif mood == "build":
                rel = (t - a) / max(b - a, 1e-3)
                div = 4 if rel < 0.5 else (2 if rel < 0.85 else 1)
                if pos % div == 0:
                    self.snare(t, 0.08 + 0.2 * rel)
                if pos % 4 == 0:
                    self.kick(t, 0.6)
            elif mood == "groove":
                if pos % 4 == 0:
                    self.kick(t)
                if pos in (4, 12):
                    self.clap(t)
                self.hat(t, 0.12 if pos % 2 else 0.17, open_=(pos == 14))
                if pos % 2 == 0:
                    self.pluck(t, arp[(pos // 2) % len(arp)] + 12, 0.1, 3600, pan=0.3 if pos % 4 else -0.3)
                if pos in (0, 6, 8, 14):
                    self.bass(t, root, beat * (0.9 if pos in (0, 8) else 0.45))
            elif mood == "break":
                if pos == 0:
                    self.kick(t, 0.7)
            elif mood == "dark":
                if pos in (0, 10):
                    self.kick(t, 0.75)
                if pos % 8 == 4:
                    self.pluck(t, root - 12, 0.08, 900)
            elif mood == "glitch":
                if pos % 8 == 0:
                    self.stutter(t, tri[k % 3], 0.1)
                if pos % 4 == 2:
                    self.hat(t, 0.2)
            elif mood == "outro" and pos % 4 == 0:
                self.pluck(t, arp[(pos // 4) % len(arp)] + 12, 0.06, 2000)
            if s.get("bell") and pos in (0, 3, 6, 10) and int(t // bar) % 2 == 0:
                pent = [0, 3, 5, 7, 10]
                self.bell(t, tri[0] + pent[(pos + int(t // bar)) % 5])
        if mood == "drop":
            self.sub_drop(a)
        if mood == "build":
            self.riser(b, min(b - a, 2.0), 0.12)

    def rewind(self, t0):
        """Tape-stop: pitch the last 0.5 s down into silence, then mute 0.35 s."""
        i0, i1 = int((t0 - 0.5) * SR), int(t0 * SR)
        if i0 < 0:
            return
        for ch in (self.L, self.R):
            seg = ch[i0:i1].copy()
            idx = np.cumsum(np.linspace(1, 0.05, len(seg)))
            idx = np.clip(idx.astype(int), 0, len(seg) - 1)
            ch[i0:i1] = seg[idx] * np.linspace(1, 0, len(seg))
            ch[i1: i1 + int(0.35 * SR)] = 0

    def render(self):
        for s in sorted(self.p["sections"], key=lambda s: s["from"]):
            self.section(s)
        for h in self.p.get("hits", []):
            self.riser(h, 1.0, 0.09)
            self.impact(h)
        for r in self.p.get("rewind", []):
            self.rewind(float(r))
        fo = float(self.p.get("fade_out", 1.5))
        k = int(fo * SR)
        if k:
            self.L[-k:] *= np.linspace(1, 0, k)
            self.R[-k:] *= np.linspace(1, 0, k)
        m = max(np.abs(self.L).max(), np.abs(self.R).max(), 1e-9)
        g = 10 ** (-1 / 20) / m
        return np.stack([self.L * g, self.R * g], axis=1)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    plan = json.load(open(sys.argv[1], encoding="utf-8"))
    st = Score(plan).render()
    with wave.open(sys.argv[2], "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())
    print(f"{sys.argv[2]}: {plan['duration']}s, {len(plan['sections'])} sections, {len(plan.get('hits', []))} hits")


if __name__ == "__main__":
    main()
