# review6: Pāli brackets. For each bracket form of brackets.tsv in each chapter: (1) more than one per chapter,
# (2) the line's Pāli lacks the form, (3) an earlier line in the chapter has the term AND its Pāli has the form (late).
# usage: brk.py
import sys, re, csv
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from blk import load, S
rows = list(csv.DictReader(open(f'{S}/in/brackets.tsv', encoding='utf-8'), delimiter='\t'))
N, order = load('now'); P, _ = load('pali')
def stem(p):
    p = p.lower().split()[0]
    return p[:-1] if p[-1] in 'aāiīuūoeṃ' else p
lines = []   # (chapter, ref, i, text, pali)
for r, c in order:
    if '-0' == r[-2:] or r.count('-') > 1 and r.endswith('-0'): continue
    for i, ln in enumerate(N[r]):
        pl = P.get(r, [])
        lines.append((c, r, i, ln, pl[i].lower() if i < len(pl) else ' '.join(pl).lower()))
for row in rows:
    br = '(' + row['pali_cs'] + ')'
    term = row['term_mr']; st = stem(row['pali'])
    tstem = term[:-1] if term[-1] in 'ाीूेै' else term
    seen = {}
    for c, r, i, ln, pl in lines:
        if br in ln:
            seen.setdefault(c, []).append((r, i, st in pl))
    for c, L in seen.items():
        if len(L) > 1: print(f'{c}\tDUP\t{br}\t' + ' '.join(f'^{r}.{i}' for r, i, _ in L))
        r0, i0, ok = L[0]
        if not ok: print(f'{c}\tNOPALI\t{br}\t^{r0}.{i0}\t(stem {st})')
        # earlier eligible occurrence
        for c2, r, i, ln, pl in lines:
            if c2 != c: continue
            if (r, i) == (r0, i0): break
            if re.search(r'(?<![ऀ-ॿ])' + re.escape(tstem), ln) and st in pl and br not in ln:
                print(f'{c}\tLATE\t{br}\t^{r}.{i} before ^{r0}.{i0}'); break
