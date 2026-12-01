# review6: inventory of every backup -> now word-diff segment (whole text), with counts and one example ref.
# usage: inv.py > inventory.tsv
import sys, difflib, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from blk import load
B, _ = load('bak'); N, order = load('now')
cnt = collections.Counter(); ex = {}
nb = 0
for r, c in order:
    if r not in B: print('MISSING in backup', r, file=sys.stderr); continue
    if len(B[r]) != len(N[r]): print('LINECOUNT', r, len(B[r]), len(N[r]), file=sys.stderr)
    nb += 1
    for b, n in zip(B[r], N[r]):
        bw, nw = b.split(' '), n.split(' ')
        for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, bw, nw, autojunk=False).get_opcodes():
            if op != 'equal':
                k = (' '.join(bw[a1:a2]), ' '.join(nw[b1:b2]))
                cnt[k] += 1; ex.setdefault(k, r)
print('blocks', nb, 'segments', sum(cnt.values()), 'distinct', len(cnt), file=sys.stderr)
for (a, b), k in cnt.most_common():
    print(f'{k}\t^{ex[(a, b)]}\t{a}\t{b}')
