"""Apply standard-term rules to the 7 Burmese termbases.

python -I -X utf8 apply_rules.py <in_dir> <out_dir> <report.tsv> l1 [l2]
Only the Burmese side of an entry changes; keys and English glosses stay.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules_l1 import R as R1  # noqa: E402

ENTRY = re.compile(r"^(.+?): \{(.*)\}(\s*)$")
NAME = "pi-%d-pali-burmese-termbase-plain.md"


def load_l2():
    from rules_l2 import L2
    return L2


def main():
    src, dst, rep = sys.argv[1], sys.argv[2], sys.argv[3]
    layers = sys.argv[4:]
    os.makedirs(dst, exist_ok=True)
    rules = []
    if "l1" in layers:
        for cid, krx, kex, subs in R1:
            rules.append((cid, re.compile(krx), re.compile(kex) if kex else None,
                          [(re.compile(a), b) for a, b in subs]))
    l2 = load_l2() if "l2" in layers else {}
    out_rep = open(rep, "w", encoding="utf-8")
    out_rep.write("book\tline\tkey\tconcept\told\tnew\n")
    total = 0
    for b in range(1, 8):
        lines = open(os.path.join(src, NAME % b), encoding="utf-8").read().split("\n")
        for i, line in enumerate(lines):
            m = ENTRY.match(line)
            if not m:
                continue
            key, body, tail = m.groups()
            k = key.strip().lower()
            new = body
            hit = []
            # layer 2 first: a whole entry that is a named standard compound
            if (b, key) in l2 or key in l2:
                tgt = l2.get((b, key), l2.get(key))
                new = re.sub(r"(: )([^;:{}]*?)$", lambda mm: mm.group(1) + tgt, new) \
                    if ";" not in new else new
                if new != body:
                    hit.append("L2")
            for cid, krx, kex, subs in rules:
                if not krx.search(k) or (kex and kex.search(k)):
                    continue
                before = new
                for a, rep_ in subs:
                    new = a.sub(rep_, new)
                if new != before:
                    hit.append(cid)
            if new != body:
                total += 1
                out_rep.write(f"{b}\t{i+1}\t{key}\t{','.join(hit)}\t{body}\t{new}\n")
                lines[i] = f"{key}: {{{new}}}{tail}"
        open(os.path.join(dst, NAME % b), "w", encoding="utf-8").write("\n".join(lines))
    print("changed entries:", total)


if __name__ == "__main__":
    main()
