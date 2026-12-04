import sys, re
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r3_lib import *
from collections import Counter
def nid(a, k):
    for j in range(k, len(a)):
        if a[j][0]: return a[j][0]
H = {}
for n in range(4):
    a, b = pair(CH[n])
    for k, (x, y) in enumerate(zip(a, b)):
        p, v = x[1], y[1]
        if p.startswith('#'):
            H.setdefault(re.sub('#', '', p).strip(), Counter())[re.sub('#', '', v).strip()] += 1
            if p.count('#') != v.count('#'): print('LEVEL', n, k)
            continue
        t = (n, k, nid(a, k))
        if p.count('–') != v.count('–'): print('DASH', t)
        if len(re.findall(r'…pe…|…', p)) != v.count('…'): print('ELL', t, len(re.findall(r'…pe…|…', p)), v.count('…'))
        if re.search(r'…[,.;:]', v): print('ELLP', t, re.findall(r'.{20}…[,.;:].{10}', v)[:3])
        if re.search(r' [,.;:?!)]|\( |  ', v): print('SP', t)
        if not re.search(r'[.…?]\)?(\s\(\d+\))?$', v) : print('END', t, v[-40:], '| P', p[-25:])
        if re.search(r'mà có không|mà có do|mà có thuộc|mà có ở|mà có là', v): print('MACO', t, re.findall(r'mà có (?:không|do|thuộc|ở|là).{40}', v)[:2])
        if re.search(r'mà…|mà\.\s|mà, ', v): print('MA', t, re.findall(r'.{30}mà[….,].{0,10}', v)[:2])
        if re.search(r'(?<!lấy )(?<!Lấy )thuộc phần bên ngoài', v):
            m = re.findall(r'(?:tùy thuộc vào|lấy) (?:các|hai|chỗ)[^…;]{0,20}thuộc phần bên ngoài', v, re.I)
            if m: print('BAH', t, m)
        nums = re.findall(r'\((\d+)\)', p); nv = re.findall(r'\((\d+)\)', v)
        if nums != nv: print('NUM', t, nums, nv)
        if p.count('(') != v.count('('): print('PAR', t)
        if re.match(r'Hiện tượng', v) and re.search(r'^\S+( nabhāvanāya)?( pahātabb\w+)?aṃ?( |…)', p) and not re.search('dhammo', p.split(' – ')[0]): print('ACC', t, p[:70], '||', v[:90])
for p, c in H.items():
    print('H', p, '=>', dict(c))
