"""Termbase lookup: plain vs approved std rendering per key and sense. usage: tb.py KEYREGEX [--diff]"""
import sys, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
P = HERE.parent / "backup-hi-plain/pi-2-pali-hindi-termbase-plain.md"
S = HERE.parent / "pi-2-pali-hindi-termbase-std.md"
LINE = re.compile(r"^(.+?): \{(.*)\}\s*$")


def senses(body):
    out = []
    for part in re.split(r"; (?=[^;:]*?: )", body):
        g, _, r = part.rpartition(": ")
        out.append((g, r))
    return out


def parse(p):
    d = []
    for l in open(p, encoding="utf-8"):
        m = LINE.match(l)
        if m: d.append((m.group(1), m.group(2)))
    return d


PL, ST = parse(P), parse(S)
assert [k for k, _ in PL] == [k for k, _ in ST]
if __name__ == "__main__":
    rx = re.compile(sys.argv[1]); diff = "--diff" in sys.argv
    for (k, pb), (_, sb) in zip(PL, ST):
        if rx.search(k):
            ps, ss = senses(pb), senses(sb)
            for i, ((g, a), (_, b)) in enumerate(zip(ps, ss)):
                if diff and a == b: continue
                print(f"{k} [{i}] {a}  →  {b}   ({g[:60]})")
