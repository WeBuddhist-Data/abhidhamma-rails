"""Part 10 helper (console only): for each part-10 headword, print the decision lines of the
sample and parts 1-9 whose headword shares its stem (na / no prefixes and the case ending removed)."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ENDINGS = ['ñceva', 'ñca', 'ssa', 'ṃ', 'o', 'ā', 'e', 'a', 'i', 'ī', 'u', 'ū']


def stem(w):
    s = w.lower()
    for _ in range(3):
        if s.startswith('no') and len(s) > 5:
            s = s[2:]
        elif s.startswith('na') and len(s) > 5:
            s = s[2:]
    for e in ENDINGS:
        if s.endswith(e) and len(s) - len(e) >= 4:
            s = s[: -len(e)]
            break
    return s


def main():
    names = ['decisions-sample.txt'] + ['decisions-part%d.txt' % k for k in range(1, 10)]
    lines = []
    for n in names:
        p = os.path.join(HERE, n)
        if not os.path.exists(p):
            continue
        with open(p, encoding='utf-8') as f:
            for ln in f:
                if ln.startswith('#') or ':' not in ln:
                    continue
                hw = ln.split(':', 1)[0]
                lines.append((n.replace('decisions-', '').replace('.txt', ''), hw, ln.rstrip('\n')))
    with open(os.path.join(HERE, 'agg-part10.tsv'), encoding='utf-8') as f:
        hws = [ln.split('\t')[0] for ln in f if ln.strip()]
    lo = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    hi = int(sys.argv[2]) if len(sys.argv) > 2 else len(hws)
    for i, hw in enumerate(hws[lo:hi], start=lo + 1):
        st = stem(hw)
        hits = []
        seen = set()
        for src, h, ln in lines:
            hs = stem(h)
            if hs == st and ln not in seen:
                seen.add(ln)
                hits.append('   [%s] %s' % (src, ln))
        print('== %d %s (stem %s)' % (i, hw, st))
        for x in hits[:5]:
            print(x)


if __name__ == '__main__':
    main()
