"""Layer 2 candidates: termbase keys that are named compounds the official
translation uses as one standard term (bare in running text, >= MIN times).

python -I -X utf8 find_l2.py <termbase_dir> <out.tsv>
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translit import my2pi, parse_termbase  # noqa: E402

MIN = 10
HERE = os.path.dirname(os.path.abspath(__file__))
outside = open(os.path.join(HERE, "text/official_outside_quotes.txt"), encoding="utf-8").read()
alltext = "\n".join(open(os.path.join(HERE, "text", f), encoding="utf-8").read()
                    for f in os.listdir(os.path.join(HERE, "text")) if f.endswith(".my.txt"))

ENDINGS = sorted(["aṃ", "ā", "o", "ena", "assa", "ānaṃ", "esu", "ehi", "āya", "āni", "āyo",
                  "ānī", "e", "a", "i", "iṃ", "iyā", "īnaṃ", "u", "uṃ", "unā", "ussa", "ūnaṃ",
                  "uyo", "ūhi", "ī", "inā", "issa", "āhi", "ato", "ehī", "esū", "ūsu", "isu"],
                 key=len, reverse=True)
VOW = "aāiīuūeoṃ"


def key_stem(k):
    k = k.lower()
    for e in ENDINGS:
        if k.endswith(e) and len(k) - len(e) >= 3:
            k = k[: -len(e)]
            break
    return k.rstrip(VOW)


def off_stem(r):
    r = r.lower()
    r = re.sub(r"indre$", "indriy", r)
    r = re.sub(r"ndre$", "ndriy", r)
    return r.rstrip(VOW)


def main():
    tbdir, out = sys.argv[1], sys.argv[2]
    # official compound terms (Burmese) with bare count
    words = collections.Counter(re.findall(r"[က-႟]+", alltext))
    cand = {}
    for w, n in words.items():
        if n < MIN or len(w) < 4:
            continue
        bare = len(re.findall(r"(?<![က-႟])" + re.escape(w) + r"(?![က-႟])", outside))
        if bare < MIN:
            continue
        st = off_stem(my2pi(w))
        if len(st) < 6:
            continue
        cand.setdefault(st, []).append((bare, w))
    best = {st: max(v) for st, v in cand.items()}
    rows = []
    for b in range(1, 8):
        for ln, key, senses, line in parse_termbase(os.path.join(tbdir, "pi-%d-pali-burmese-termbase-plain.md" % b)):
            if " " in key.strip():
                continue
            st = key_stem(key.strip())
            if st in best:
                bare, w = best[st]
                cur = " | ".join(v for g, v in senses)
                if w not in [v for g, v in senses]:
                    rows.append((b, ln, key, w, bare, len(senses), cur))
    with open(out, "w", encoding="utf-8") as f:
        f.write("book\tline\tkey\tofficial\tbare\tsenses\tours\n")
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")
    print(len(rows), "entries;", len({r[3] for r in rows}), "terms")


if __name__ == "__main__":
    main()
