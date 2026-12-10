"""Pick English subtitle pieces at about 120/150/180/210 columns from the uploaded subtitle copies, for checking in
the player how long a piece can be (subtitle-markers review, 2026-12-10). Columns = non-space characters without
combining marks; footnote labels not counted. Also gives the Pāḷi and Hindi piece of the same block.
usage: python -I -X utf8 pick_pieces.py > check-list.md"""
import sys, re, random, unicodedata
sys.path.insert(0, '4-SYSTEM/Skills/subtitle-markers/scripts')
from verify_lib import units
FN = re.compile(r'\[\^[^\]]+\]'); SID = re.compile(r'\s*\^([A-Za-z0-9-]+)\s*$')
T = '3-TRANSFORMATIONS/Translations/'
def blocks(f):
    L = open(f, encoding='utf-8').read().split('\n')
    return {s: FN.sub('', ' '.join(SID.sub('', L[i]) for i in ix)).strip() for s, ix, _ in units(L)}
col = lambda t: sum(1 for c in t if c != ' ' and not unicodedata.category(c).startswith('M'))
books = [('pi-2', T + 'en-Contemporary-English-Abhidhamma/pi-2-english-plain-subtitle.md', '1-SOURCES/Text/pi-2-subtitle.md',
          T + 'hi-Contemporary-Hindi-Abhidhamma/pi-2-hindi-plain-subtitle.md', 2),
         ('pi-1', T + 'en-Contemporary-English-Abhidhamma/en-dhammasangani-ai-subtitle.md', '1-SOURCES/Text/pi-1-subtitle.md',
          T + 'hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain-subtitle.md', 1)]
random.seed(20261210)
print('| size | block | book | English cols (chars with spaces) | Pāḷi cols | Hindi cols | English piece |\n|---|---|---|---|---|---|---|')
for target in (120, 150, 180, 210):
    for name, en, pi, hi, n in books:
        E, P, H = blocks(en), blocks(pi), blocks(hi)
        # a real piece (id ends in a letter), prose (few digits), with Pāḷi and Hindi pieces of the same id
        c = [s for s, t in E.items() if re.search(r'[a-z]$', s) and abs(col(t) - target) <= 4 and s in P and s in H
             and sum(ch.isdigit() for ch in t) < 4]
        for s in random.sample(c, min(n, len(c))):
            print(f'| {target} | `^{s}` | {name} | {col(E[s])} ({len(E[s])}) | {col(P[s])} | {col(H[s])} | {E[s]} |')
