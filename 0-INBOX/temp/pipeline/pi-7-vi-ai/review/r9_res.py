import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from r9_lib import *
from r9_cat import PREL, VREL, COND
from r9_counts import LOC
from collections import OrderedDict
ca = '|'.join(sorted(COND.values(), key=len, reverse=True))
la = '|'.join(sorted(LOC, key=len, reverse=True)); na = 'ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava|dasa'
def P(p):
    p = re.sub(r'\((?:[^()]{0,400})\)', '()', p) if '-k' not in sys.argv else p
    p = PREL.sub('[S]', p)
    p = re.sub(r'(?i)\b(?:na|no)?(?:%s) (?:%s)\b' % (la, na), '[C]', p)
    p = re.sub(r"[A-ZĀĪŪṬḌṆṢÑ][^.()…–]*? dhamm(?:o|ā) [^.()…–]*?dhammassa [a-zāīūṭḍṇḷñṅṃ]+paccayena paccayo", '[Q]', p)
    p = re.sub(r'[a-zāīūṭḍṇḷñṅṃ]+paccayena paccayo', '[q]', p)
    p = re.sub(r'(?i)(\b(?:na|no)?(?:%s)paccayā\b)' % '|'.join(COND), '[c]', p)
    p = re.sub(r'(?:\[C\], )+\[C\]', '[C]', p)
    p = re.sub(r'(?:\[(S)\]\. )+\[S\]', '[S]', p); p = re.sub(r'(?:\[Q\]\. )+\[Q\]', '[Q]', p)
    p = re.sub(r'\b(%s)\b' % na, 'N', p)
    return p.replace('…pe…', '…')
def V(v):
    v = re.sub(r'\((?:[^()]{0,600})\)', '()', v) if '-k' not in sys.argv else v
    v = VREL.sub('[S]', v)
    v = re.sub(r'[Tt]rường hợp (?:không do )?điều kiện (?:%s) có (?:một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)' % ca, '[C]', v)
    v = re.sub(r'Hiện tượng [^.()…–]*? làm điều kiện bằng điều kiện (?:%s) cho hiện tượng [^.()…–]*?(?=…| –|\.| \(|$)' % ca, '[Q]', v)
    v = re.sub(r'Hiện tượng [^.()…–]*? làm điều kiện bằng điều kiện (?:%s)((?:… làm điều kiện bằng điều kiện (?:%s))+) cho hiện tượng [^.()…–]*?(?=…| –|\.| \(|$)' % (ca, ca), lambda m: '[Q]' + '… [q]' * m.group(1).count('…'), v)
    v = re.sub(r'làm điều kiện bằng điều kiện (?:%s)' % ca, '[q]', v)
    v = re.sub(r'(?i)(?:không )?do điều kiện (?:%s)' % ca, '[c]', v)
    v = re.sub(r'(?:\[C\], )+\[C\]', '[C]', v)
    v = re.sub(r'(?:\[(S)\]\. )+\[S\]', '[S]', v); v = re.sub(r'(?:\[Q\]\. )+\[Q\]', '[Q]', v)
    v = re.sub(r'\bcó (?:một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)\b', 'N', v)
    return v
d = OrderedDict()
for ch, i, n, p, v in pairs():
    if p.startswith('#'): continue
    d.setdefault((P(p), V(v)), []).append(i)
for k, ids in d.items(): print(k[0], '\n    =>', k[1], '|', len(ids), ' '.join(ids[:3]))
