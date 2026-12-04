import sys, re, collections, unicodedata
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r10_show import load
import r10_frames as F
tot = 0; ids = 0
same = collections.defaultdict(lambda: collections.defaultdict(list))
for c in F.CH:
    f, rows = load(c)
    for i, (p, v) in enumerate(rows):
        tot += 1
        loc = '%s#%d' % (c, i)
        pid = re.search(r'\^\S+$', p); vid = re.search(r'\^\S+$', v)
        if pid: ids += 1
        if (pid and pid[0]) != (vid and vid[0]):
            print('ID', loc, p, v)
        a = re.sub(r' ?\^\S+$', '', p); b = re.sub(r' ?\^\S+$', '', v)
        same[a][b].append(loc)
        if re.findall(r'\d+', a) != re.findall(r'\d+', b): print('NUM', loc, a, '|', b)
        for ch in '–—?()[]{}“”‘’*#':
            if a.count(ch) != b.count(ch): print('CH', ch, loc, a, '|', b)
        ea = a.count('…pe…') + a.replace('…pe…', '').count('…')
        if ea != b.count('…'): print('ELL', loc, ea, b.count('…'), a, '|', b)
        if '….' in b or '  ' in b or re.search(r'\s[.,;:?!]', b): print('SP', loc, b)
        if not b.startswith('#') and not re.search(r'[.?…)]$', b): print('END', loc, a, '|', b)
        if not b.startswith('#') and a.rstrip()[-1:] in '.?' and b[-1:] not in '.?…': print('END2', loc, a, '|', b)
        if unicodedata.normalize('NFC', v) != v: print('NFC', loc)
        if re.search(r'[āīūṃṅñṭḍṇḷ]', b): print('PALI', loc, b)
print(tot, 'lines', ids, 'ids')
for a in same:
    if len(same[a]) > 1:
        print('INCONS', a)
        for b, l in same[a].items(): print('    ', len(l), b, l[:4])
