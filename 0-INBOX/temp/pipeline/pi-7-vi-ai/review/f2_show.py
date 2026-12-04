"""F2: show segments (Pali / Vietnamese) or find lines. Console only.
usage: f2_show.py id  ^7-24-13 ^7-25-22 ...
       f2_show.py find [--pi RE] [--vi RE] [--ch 3-01,3-02 | --from 3-01 --to 4-01] [--max N] [--w N] [--o]"""
import argparse
import pathlib
import re
import sys

R = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation")
PI = R / "pali" / "pi-7_split_chapters"
VI = R / "vietnamese" / "pi-7-vietnamese-plain-rails_split_chapters"


def segs(p):
    out, cur = [], []
    for ln in p.read_text(encoding="utf-8").split("\n"):
        if not ln.strip():
            continue
        cur.append(ln)
        m = re.search(r" (\^\S+)$", ln)
        if m:
            out.append((m.group(1), cur))
            cur = []
    return out


def chapters(o):
    ns = sorted(x.name for x in VI.glob("*.md"))
    if o.ch:
        want = o.ch.split(",")
        return [n for n in ns if n[:4] in want]
    return [n for n in ns if o.fr <= n[:4] <= o.to]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode")
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--pi")
    ap.add_argument("--vi")
    ap.add_argument("--ch")
    ap.add_argument("--from", dest="fr", default="1-00")
    ap.add_argument("--to", default="5-20")
    ap.add_argument("--max", type=int, default=40)
    ap.add_argument("--w", type=int, default=90)
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--line", type=int, default=0)
    o = ap.parse_args()
    if o.mode == "id":
        want = [i.lstrip("^") for i in o.ids]
        for n in chapters(o):
            a, b = segs(PI / n), dict(segs(VI / n))
            for bid, pl in a:
                if bid.lstrip("^") in want:
                    print("==", n[:4], bid)
                    for k, (x, y) in enumerate(zip(pl, b[bid]), 1):
                        if o.line and k != o.line:
                            continue
                        print(f"P{k}", x)
                        print(f"V{k}", y)
        return
    cnt, per = 0, {}
    for n in chapters(o):
        a, b = segs(PI / n), dict(segs(VI / n))
        for bid, pl in a:
            for k, (x, y) in enumerate(zip(pl, b[bid]), 1):
                mp = re.search(o.pi, x) if o.pi else True
                mv = re.search(o.vi, y) if o.vi else True
                if mp and mv:
                    per[n[:4]] = per.get(n[:4], 0) + 1
                    cnt += 1
                    if cnt > o.max:
                        continue
                    print(n[:4], bid, k)

                    def cut(m, s):
                        if o.full:
                            return s
                        if m is True:
                            return s[:o.w * 2]
                        return s[max(0, m.start() - o.w):m.end() + o.w]
                    if o.pi or o.full:
                        print("   P", cut(mp, x))
                    print("   V", cut(mv, y))
    print(cnt, per)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
