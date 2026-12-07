"""Layer 2: replace our rendering of named compounds with the official term.

python -I -X utf8 apply_l2.py <in_dir> <out_dir> <report.tsv>
For each stem in l2_terms.T, our rendering = the most common value of the
entries whose key is exactly that compound (any case ending). That string is
then replaced inside every entry whose key contains the stem. Longest stems
first, so ..viññāṇadhātu is done before ..viññāṇa.
"""
import collections
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from translit import parse_termbase  # noqa: E402
from find_l2 import key_stem  # noqa: E402
from l2_terms import T  # noqa: E402

ENTRY = re.compile(r"^(.+?): \{(.*)\}(\s*)$")
NAME = "pi-%d-pali-burmese-termbase-plain.md"


def main():
    src, dst, rep = sys.argv[1:4]
    os.makedirs(dst, exist_ok=True)
    alltext = "\n".join(open(os.path.join(HERE, "text", f), encoding="utf-8").read()
                        for f in os.listdir(os.path.join(HERE, "text")) if f.endswith(".my.txt"))
    rows = []
    for b in range(1, 8):
        for ln, key, senses, line in parse_termbase(os.path.join(src, NAME % b)):
            rows.append((b, key, senses))
    ours = {}
    log = open(os.path.join(HERE, "l2-ours.tsv"), "w", encoding="utf-8")
    log.write("stem\tofficial\tofficial_count\tours\tfrom_entries\n")
    for t in T:
        stem, off = t[0], t[1]
        vals = collections.Counter()
        for b, key, senses in rows:
            if len(senses) == 1 and key_stem(key.strip()) == stem.rstrip("aāiīuūeoṃ"):
                vals[senses[0][1]] += 1
        n_off = alltext.count(off)
        cands = [v for v, n in vals.most_common() if v != off and not v.endswith("…")]
        o = t[2] if len(t) > 2 else (cands[0] if cands else "")
        log.write(f"{stem}\t{off}\t{n_off}\t{o}\t{dict(vals)}\n")
        if o and n_off > 0:
            ours[stem] = (o, off)
    order = sorted(ours, key=len, reverse=True)
    out = open(rep, "w", encoding="utf-8")
    out.write("book\tline\tkey\tstems\told\tnew\n")
    total = 0
    for b in range(1, 8):
        lines = open(os.path.join(src, NAME % b), encoding="utf-8").read().split("\n")
        for i, line in enumerate(lines):
            m = ENTRY.match(line)
            if not m:
                continue
            key, body, tail = m.groups()
            k = key.lower()
            new, hit = body, []
            for stem in order:
                if stem in k:
                    o, off = ours[stem]
                    nb = new.replace(o, off)
                    if nb != new:
                        hit.append(stem)
                        new = nb
            if new != body:
                total += 1
                out.write(f"{b}\t{i+1}\t{key}\t{','.join(hit)}\t{body}\t{new}\n")
                lines[i] = f"{key}: {{{new}}}{tail}"
        open(os.path.join(dst, NAME % b), "w", encoding="utf-8").write("\n".join(lines))
    print("L2 changed entries:", total)


if __name__ == "__main__":
    main()
