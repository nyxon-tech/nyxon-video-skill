"""Find where speech really starts/ends in each clip (ASR word times are too coarse for cuts).

usage:
  python -I speech_bounds.py <clip> [<clip> ...]            # first/last speech + gaps > 0.4 s + ascii map
  python -I speech_bounds.py --fine <clip> <from_s> <to_s>  # 25 ms loudness listing to place one cut
  options: --thr -38 (dB speech threshold; raise to -36/-34 for noisy rooms like gyms)
           --gap 0.4 (report silences longer than this)

Cut rule (verified in this series): start = first onset - 0.10..0.20 s,
end = last speech + 0.15..0.25 s. A 4-frame crossfade sits on every cut, so a head
trimmed right at the onset loses the first consonant.
"""
import subprocess, sys, numpy as np

SR = 16000


def load(path, start=None, dur=None):
    cmd = ["ffmpeg", "-nostdin", "-loglevel", "error"]
    if start is not None:
        cmd += ["-ss", str(start)]
    if dur is not None:
        cmd += ["-t", str(dur)]
    cmd += ["-i", path, "-vn", "-ac", "1", "-ar", str(SR),
            "-af", "highpass=f=100,lowpass=f=4000", "-f", "s16le", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(float) / 32768.0


def rms_db(x, win):
    k = int(SR * win)
    x = x[: len(x) // k * k].reshape(-1, k)
    return 20 * np.log10(np.sqrt((x ** 2).mean(1)) + 1e-9)


def main(argv):
    thr, gap = -38.0, 0.4
    if "--thr" in argv:
        i = argv.index("--thr"); thr = float(argv[i + 1]); del argv[i:i + 2]
    if "--gap" in argv:
        i = argv.index("--gap"); gap = float(argv[i + 1]); del argv[i:i + 2]
    if argv and argv[0] == "--fine":
        path, a, b = argv[1], float(argv[2]), float(argv[3])
        e = rms_db(load(path, a, b - a), 0.025)
        print(" ".join(f"{a + i * 0.025:.3f}:{v:.0f}" for i, v in enumerate(e)))
        return
    for path in argv:
        e = rms_db(load(path), 0.05)
        sp = np.where(e > thr)[0]
        print(f"== {path}")
        if not len(sp):
            print("  no speech above threshold (noisy room? try --thr -34)"); continue
        first, last = sp[0] * 0.05, (sp[-1] + 1) * 0.05
        for p, q in zip(sp[:-1], sp[1:]):
            g = (q - p - 1) * 0.05
            if g > gap:
                print(f"  gap {(p + 1) * 0.05:.2f}-{q * 0.05:.2f} ({g:.2f}s)")
        print(f"  first {first:.2f}  last {last:.2f}  -> suggested src start {max(0, first - 0.15):.2f}, end {last + 0.2:.2f}")
        row = "".join("#" if v > thr else "." for v in e)
        for i in range(0, len(row), 20):
            print("  " + row[i:i + 20], f"{(i + 20) // 20}s")


if __name__ == "__main__":
    main(sys.argv[1:])
