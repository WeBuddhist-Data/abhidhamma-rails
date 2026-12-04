import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r6_lib import *
# usage: r6_show.py <chapter prefix> <from seg index> <to seg index>   (content only, headings separately)
pre, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ch = [c for c in CH if c.startswith(pre)][0]
n = -1
last = None
for i, k, p, v in pairs(ch):
    if i != last:
        n += 1
        last = i
    if not (a <= n < b): continue
    if p.startswith('#'):
        print(i, '|', p.lstrip('# '), '|', v.lstrip('# '))
    else:
        print('%s.%d P %s' % (i, k, p))
        print('   V', v)
