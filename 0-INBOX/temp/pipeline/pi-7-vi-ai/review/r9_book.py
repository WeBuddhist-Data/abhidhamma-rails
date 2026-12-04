import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from r9_lib import *
# book-wide: lines whose Pali matches argv[1]; print clipped window around the match and the Vietnamese window
pat = re.compile(sys.argv[1]); vpat = re.compile(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != '-' else None
cap = int(sys.argv[3]) if len(sys.argv) > 3 else 15
k = 0; tot = 0
for ch, i, n, p, v in pairs(all_ch()):
    m = pat.search(p)
    if not m: continue
    tot += 1
    if k >= cap: continue
    mv = vpat.search(v) if vpat else None
    if vpat and mv and '-miss' in sys.argv: continue
    k += 1
    print(ch[:4], i, n, '|', p[max(0, m.start() - 60):m.end() + 60], '|', (v[max(0, mv.start() - 60):mv.end() + 80] if mv else v[-200:]))
print('TOTAL', tot)
