import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r2_tpl import *
for arg in sys.argv[1:]:
    n, r = arg.split('/')
    p, v = load(P, CH[int(n)]), load(V, CH[int(n)])
    for x in r.split(','):
        if '-' in x:
            a, b = map(int, x.split('-'))
        else:
            a = b = int(x)
        for i in range(a, b + 1):
            print(f'{n}/{i}|{p[i][0]}\nP {p[i][1]}\nV {v[i][1]}')
