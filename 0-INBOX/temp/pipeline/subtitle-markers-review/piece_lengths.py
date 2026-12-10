"""Piece lengths per language in marked files (subtitle-markers review, 2026-12-09).
For every piece (text between ' ↩️' markers, or a whole unit): non-space characters, and 'columns' = non-space
characters that are not combining marks (category M*), a rough stand-in for how wide the piece is on screen.
usage: python -I -X utf8 piece_lengths.py <book N>"""
import sys, re, glob, unicodedata, statistics as st
sys.path.insert(0, '4-SYSTEM/Skills/subtitle-markers/scripts')
from verify_lib import units
FN = re.compile(r'\[\^[^\]]+\]'); SID = re.compile(r'\s*\^([A-Za-z0-9-]+)\s*$'); MK = ' ↩️'
N = sys.argv[1]
files = [f'1-SOURCES/Text/pi-{N}.md'] + sorted(f for f in glob.glob(f'3-TRANSFORMATIONS/Translations/*/pi-{N}-*-plain.md') if 'termbase' not in f) \
        + sorted(f for f in glob.glob(f'1-SOURCES/Translations/*/*-{N}-*.md') if 'subtitle' not in f)
def pieces(f):
    L = open(f, encoding='utf-8').read().split('\n'); out = []
    for s, ix, _ in units(L):
        t = ' '.join(SID.sub('', L[i]) for i in ix)
        if '↩️' not in t: continue                      # only units that are split
        out += [FN.sub('', p).strip() for p in t.split(MK)]
    return out
pal = None
print(f'{"file":44} {"pieces":>6} | non-space chars: {"med":>4} {"p90":>4} {"max":>4} | columns: {"med":>4} {"p90":>4} {"max":>4} | vs Pāli (cols)')
for f in files:
    P = pieces(f)
    if not P: continue
    ch = sorted(len(p.replace(' ', '')) for p in P)
    co = sorted(sum(1 for c in p if c != ' ' and not unicodedata.category(c).startswith('M')) for p in P)
    q = lambda a, x: a[min(len(a) - 1, int(len(a) * x))]
    if pal is None: pal = st.median(co)
    print(f'{f.split("/")[-1][:44]:44} {len(P):6} | {"":17}{st.median(ch):4.0f} {q(ch,.9):4} {ch[-1]:4} | {"":9}{st.median(co):4.0f} {q(co,.9):4} {co[-1]:4} | {st.median(co)/pal:4.2f}x')
