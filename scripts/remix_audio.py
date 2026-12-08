"""Rebuild a HyperFrames composition's audio from its <audio> tags and put it on an existing render — no re-render.

Use when only the sound changes ("remove the music", "lower the whoosh", "swap the bed"): edit the <audio> tags in
index.html (or pass --exclude), then:

    python -I scripts/remix_audio.py <project>/index.html --video <project>/renders/raw.mp4 --out "<project>/renders/Final.mp4"
    python -I scripts/remix_audio.py index.html --exclude music --wav work/mix.wav      # audio only
    then: bash scripts/master_social.sh "<project>/renders/Final.mp4" "<project>/renders/Final -14.mp4"

Reads data-start, data-duration, data-volume and (if present) data-media-start / data-offset (seconds into the file).
Relative src paths resolve against the html's folder. A 65 s screenshot-heavy render took 33 min; this takes seconds.
"""
import argparse
import html.parser
import os
import subprocess
import sys


class AudioTags(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        if tag == "audio":
            self.tags.append(dict(attrs))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--exclude", default="", help="comma-separated <audio> ids to leave out")
    ap.add_argument("--video", help="existing render to put the new audio on (video stream is copied)")
    ap.add_argument("--out", help="output video (needs --video)")
    ap.add_argument("--wav", help="also/only write the mix as WAV")
    ap.add_argument("--duration", type=float, help="mix length (default: video length or last tag end)")
    a = ap.parse_args()

    base = os.path.dirname(os.path.abspath(a.html))
    p = AudioTags()
    p.feed(open(a.html, encoding="utf-8").read())
    skip = {s.strip() for s in a.exclude.split(",") if s.strip()}
    tags = [t for t in p.tags if t.get("id") not in skip and t.get("src")]
    if not tags:
        sys.exit("no <audio> tags left to mix")

    dur = a.duration
    if dur is None and a.video:
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video],
                                   capture_output=True, text=True, check=True).stdout.strip())
    if dur is None:
        dur = max(float(t.get("data-start", 0)) + float(t.get("data-duration", 0)) for t in tags)

    args = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y"]
    filt = []
    for i, t in enumerate(tags):
        src = t["src"] if os.path.isabs(t["src"]) else os.path.join(base, t["src"])
        off = float(t.get("data-media-start", t.get("data-offset", 0)) or 0)
        if off:
            args += ["-ss", str(off)]
        args += ["-i", src]
        st = float(t.get("data-start", 0))
        du = float(t.get("data-duration", dur - st))
        vol = float(t.get("data-volume", 1))
        ms = int(round(st * 1000))
        filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{du},volume={vol},adelay={ms}|{ms}[a{i}]")
        print(f"  {t.get('id', '?'):<16} {st:7.2f}s +{du:5.2f}s  vol {vol:<5} {t['src']}")
    n = len(tags)
    filt.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0:duration=longest,apad=whole_dur={dur},atrim=0:{dur}[mix]")
    fc = ";".join(filt)

    if a.wav:
        subprocess.run(args + ["-filter_complex", fc, "-map", "[mix]", "-c:a", "pcm_s16le", a.wav], check=True)
        print("wav:", a.wav)
    if a.video and a.out:
        vi = n  # the video is the next input
        subprocess.run(args + ["-i", a.video, "-filter_complex", fc, "-map", f"{vi}:v:0", "-map", "[mix]",
                               "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", a.out], check=True)
        print("video:", a.out)
    elif not a.wav:
        sys.exit("nothing to write: pass --wav and/or --video + --out")
    print(f"{n} tracks mixed, {dur:.2f}s. Master it next (scripts/master_social.sh).")


if __name__ == "__main__":
    main()
