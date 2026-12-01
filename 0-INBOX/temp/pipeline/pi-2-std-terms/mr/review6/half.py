# review6: half-done agreement. In each sentence, if the rework changed some participle/genitive/verb endings
# (e.g. -लेली -> -लेला) but left other words of the same class with the OLD ending, flag the sentence.
# usage: half.py            -> TSV: ref.line, chapter, from>to, untouched words, sentence (now)
import sys, re, difflib
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from blk import load
CLASSES = [('लेला', 'लेली', 'लेले'), ('णारा', 'णारी', 'णारे'), ('ाचा', 'ाची', 'ाचे'), ('असतो', 'असते'), ('होतो', 'होते'),
           ('झाला', 'झाली', 'झाले'), ('गेला', 'गेली', 'गेले')]
def cls(w):
    w = w.strip(',.;:?“”"()[]')
    for k, C in enumerate(CLASSES):
        for e in C:
            if w.endswith(e): return k, e, w[:-len(e)]
    return None
SENT = re.compile(r'[.?;]|–')

def sentences(words):
    out, cur = [], []
    for j, w in enumerate(words):
        cur.append(j)
        if SENT.search(w): out.append(cur); cur = []
    if cur: out.append(cur)
    return out

if __name__ == '__main__':
    B, _ = load('bak'); N, order = load('now'); n = 0
    for r, c in order:
        if r not in B: continue
        for i, (b, nw) in enumerate(zip(B[r], N[r])):
            bw, ww = b.split(' '), nw.split(' ')
            sm = difflib.SequenceMatcher(None, bw, ww, autojunk=False)
            changed = {}   # now-index -> (class, from, to)
            same = set()
            for op, a1, a2, b1, b2 in sm.get_opcodes():
                if op == 'equal':
                    same.update(range(b1, b2))
                elif op == 'replace' and a2 - a1 == b2 - b1:
                    for x, y in zip(range(a1, a2), range(b1, b2)):
                        cx, cy = cls(bw[x]), cls(ww[y])
                        if cx and cy and cx[0] == cy[0] and cx[1] != cy[1] and cx[2] == cy[2]:
                            changed[y] = (cx[0], cx[1], cy[1])
            if not changed: continue
            for S in sentences(ww):
                ch = [changed[j] for j in S if j in changed]
                if not ch: continue
                froms = {(k, f) for k, f, t in ch}
                miss = [ww[j] for j in S if j in same and cls(ww[j]) and (cls(ww[j])[0], cls(ww[j])[1]) in froms]
                if miss:
                    n += 1
                    sent = ' '.join(ww[j] for j in S)
                    print(f'^{r}.{i}\t{c}\t{",".join(sorted({f+">"+t for k,f,t in ch}))}\t{" ".join(miss)}\t{sent[:400]}')
    print('hits', n, file=sys.stderr)
