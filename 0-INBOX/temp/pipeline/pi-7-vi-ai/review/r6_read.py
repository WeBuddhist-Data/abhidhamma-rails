import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r6_lib import *
# print only the part the scripts did not verify: after the dash, notes, special lines; dedupe
pre, part, size = sys.argv[1], int(sys.argv[2]), 28500
seen = {}
out = []
for ch in CH:
    for i, k, p, v in pairs(ch):
        if p.startswith('#'): continue
        if '(' not in p and '[' not in p and '–' not in p and 'dhamm' not in p and 'khandh' not in p and not re.search(r'paccay(ena|o)\b', p) and len(p) < 2000 and re.search(r'(Hetuyā|Nahetuyā|Hetupaccayā na|Nahetupaccayā ār)', p):
            continue
        if '–' in p and v.count('–') == p.count('–') and re.search(r'dhamm(o|ā) uppajj|paccayena paccayo', p.split('–')[0]) and '(' not in p.split('–')[0]:
            pt, vt = p.split('–', 1)[1].strip(), v.split('–', 1)[1].strip()
            h = re.search(r'([a-zāīūṃṅñṭḍṇḷ]+paccay(?:ā|ena))', p.split('–')[0])
            tag = h.group(1) if h else ''
            # short slot tag
            head = p.split('–')[0]
            head = re.sub(r'dhamm\w+', '', head)[:0]
        else:
            pt, vt, tag = p, v, ''
        if (pt, vt) in seen: continue
        seen[(pt, vt)] = 1
        if ch.startswith(pre): out.append('%s.%d [%s]\nP %s\nV %s' % (i, k, tag, pt, vt))
chunks = [[]]
n = 0
for o in out:
    b = len(o.encode('utf-8')) + 1
    if n + b > size and chunks[-1]:
        chunks.append([]); n = 0
    chunks[-1].append(o); n += b
print('chunk', part, 'of', len(chunks))
print('\n'.join(chunks[part]))
