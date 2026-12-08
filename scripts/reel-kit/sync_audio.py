"""Align two recordings of the same moment by cross-correlating their loudness envelopes.

usage:
  python -I sync_audio.py <reference> <other> [--ref-from S --ref-to S]
prints: offset so that  reference_time = other_time + offset , the score, and the runner-up.

Use it for:
  * an external voice memo (reference) vs. the camera clip (other) -> where clip t=0 sits in the memo
  * a new high-quality file vs. the old low-res copy -> are they the same take, and the shift
Read the score: same take ≈ 0.7–1.0 with a clear gap to the runner-up (e.g. 0.72 vs 0.26,
or 0.997 vs 0.92). A score near 0.3–0.4 with a runner-up close behind means "different take /
no shared audio" — do NOT trust the offset; compare frames visually and ask the user.
"""
import subprocess, sys, numpy as np

SR = 8000


def env(path, a=None, b=None):
    cmd = ["ffmpeg", "-nostdin", "-loglevel", "error"]
    if a is not None:
        cmd += ["-ss", str(a)]
    if a is not None and b is not None:
        cmd += ["-t", str(b - a)]
    cmd += ["-i", path, "-map", "0:a:0", "-vn", "-ac", "1", "-ar", str(SR), "-af", "highpass=f=150", "-f", "s16le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype=np.int16).astype(float)
    k = int(SR * 0.02)
    e = np.convolve(np.abs(x), np.ones(k) / k, "same")[::80]  # 10 ms steps
    return (e - e.mean()) / (e.std() + 1e-9)


def main(argv):
    ref, oth = argv[0], argv[1]
    a = b = None
    if "--ref-from" in argv:
        a = float(argv[argv.index("--ref-from") + 1])
    if "--ref-to" in argv:
        b = float(argv[argv.index("--ref-to") + 1])
    R, O = env(ref, a, b), env(oth)
    res = []
    for d in range(-len(O) + 300, len(R) - 300):
        i0, i1 = max(0, d), min(len(R), d + len(O))
        if i1 - i0 < 300:
            continue
        x, y = R[i0:i1], O[i0 - d:i1 - d]
        x, y = x - x.mean(), y - y.mean()
        res.append((float(np.dot(x, y) / np.sqrt((x ** 2).sum() * (y ** 2).sum() + 1e-9)), d))
    res.sort(reverse=True)
    best = res[0]
    runner = next(r for r in res if abs(r[1] - best[1]) > 50)
    base = a or 0.0
    print(f"offset {base + best[1] / 100:.3f} s   (reference_time = other_time + offset)")
    print(f"score {best[0]:.3f}   runner-up {runner[0]:.3f} at offset {base + runner[1] / 100:.3f}")
    print("verdict:", "SAME TAKE / reliable" if best[0] > 0.6 and best[0] - runner[0] > 0.15 else "UNRELIABLE — verify visually, ask the user")


if __name__ == "__main__":
    main(sys.argv[1:])
