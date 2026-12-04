import re, sys, io, contextlib, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r8_show import pi, vi
from r8_uniq import ID, strip, split
import r8_frames as F
from r8_frames import pairs, used
NUMW = 'ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava|terasa|sattarasa|ekādasa'
def iscount(a):
    return re.search(r'\b\w+(e|iyā) (ekaṃ|dve|tīṇi|cattāri|pañca|cha|nava|satta)', a) and 'khandh' not in a and 'dhamm' not in a and '–' not in a
d = collections.OrderedDict()
for k, (i, p, v) in enumerate(pairs):
    if k in used or iscount(strip(pi[i])): continue
    p = re.sub(r'\(\d+\)\.?', '', p).strip(); v = re.sub(r'\(\d+\)\.?', '', v).strip()
    if not p: continue
    d.setdefault(p, (ID[i], v))
L = list(d.items())
tot = sum(len(p) + len(v[1]) for p, v in L)
if __name__ == '__main__':
    print(len(L), tot)
    if len(sys.argv) > 2:
        for n in range(int(sys.argv[1]), min(len(L), int(sys.argv[2]))):
            p, (i, v) = L[n]
            print(i + ' ' + p + '\n  ' + v)
