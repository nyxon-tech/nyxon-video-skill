"""Convert source-clip word times into timeline seconds/frames for overlay timing.

usage:
  python -I map_times.py <cut.json> <file> <src_s> [<src_s> ...]
  python -I map_times.py <cut.json> --table          # print the cut as a readable table

cut.json is the same file composite_qa.mjs reads. Word times come from
inspect_asset(transcriptRangesMs) / find_transcript(includeWordTimestamps) on the SOURCE asset.
A source time that falls in a removed range prints "CUT" — don't animate on words that are gone.
"""
import json, sys


def main(argv):
    cut = json.load(open(argv[0], encoding="utf-8"))
    fps = cut.get("fps", 30)
    items = cut["items"]
    if argv[1] == "--table":
        for it in items:
            d = (it["to"] - it["from"]) / fps
            print(f'[{it["from"]:5d},{it["to"]:5d})  {it["from"]/fps:7.2f}-{it["to"]/fps:7.2f}s  {it["file"]:<24} src {it["src"]:.2f}-{it["src"]+d:.2f}')
        return
    f = argv[1]
    for s in map(float, argv[2:]):
        hit = None
        for it in items:
            d = (it["to"] - it["from"]) / fps
            if it["file"] == f and it["src"] <= s < it["src"] + d:
                hit = it["from"] / fps + (s - it["src"])
        print(f"{s:8.3f} -> " + (f"{hit:8.3f}s  frame {round(hit * fps)}" if hit is not None else "CUT"))


if __name__ == "__main__":
    main(sys.argv[1:])
