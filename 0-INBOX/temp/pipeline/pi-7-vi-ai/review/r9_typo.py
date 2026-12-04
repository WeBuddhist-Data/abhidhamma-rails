import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from r9_lib import *
import unicodedata
segn = set(); lines = 0
for ch, i, n, p, v in pairs():
    segn.add((ch, i)); lines += 1
    if p.count('–') != v.count('–') or '—' in v: print('DASH', i)
    if re.sub('…pe…', '…', p).count('…') != v.count('…'): print('ELL', i, n)
    if '….' in v or '  ' in v or ' ,' in v or ' .' in v: print('PUNCT', i, n, v[:80])
    if unicodedata.normalize('NFC', v) != v: print('NFC', i)
    if not v.startswith('#') and not re.search(r'[.)…?]$', v): print('END', i, n, v[-60:])
    if not v.startswith('#') and v.endswith(')') and not re.search(r'[.)…]\s*\([^()]*\)$', v) and not p.endswith(')'): print('END2', i, n, v[-60:])
    if not v.startswith('#') and re.search(r'[^.) ]\s*\(\d\)$', v) and not re.search(r'[.…)]\s*\(\d\)$', v): print('NODOT', i, n, v[-60:], '|', p[-30:])
    if p.count('(') != v.count('('): print('PAR', i)
    if re.search(r'[a-z]*[āīūṭḍṇḷṅṃ]', v): print('LATIN', i, v[:60])
print(len(segn), lines)
