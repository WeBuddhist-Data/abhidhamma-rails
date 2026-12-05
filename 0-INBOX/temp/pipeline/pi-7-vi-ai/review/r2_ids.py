import sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r2_tpl import *


def sid(v, i):
    while not v[i][0]:
        i += 1
    return v[i][0]


want = {'0': [51, 53, 203, 205], '1': [40, 97, 212, 376, 120, 240, 250, 417, 491, 493, 534], '2': [5, 25, 63, 81, 195, 275, 323, 325, 328, 331, 363, 419, 424, 427, 428, 361, 416], '3': [49, 58, 72], '4': [16, 37, 46, 47, 83, 87, 88, 89, 90, 152]}
for n, l in want.items():
    v = load(V, CH[int(n)])
    print(n, {i: sid(v, i) for i in l})
for pat in (r'đối với (chỗ dựa|các khối)', r'(?<![Vv]ào )[Kk]hoảnh khắc kết nối', r'[Vv]ào khoảnh khắc', r'(bốn|năm) loại thức đi kèm', r'chỗ dựa, các khối;', r'[Vv]ới tâm [^.;–]{5,120}? sau khi bố thí', r'(dưỡng chất|thân này|cho thân) (do nghiệp tạo ra và là đối tượng của sự bám víu và không do|không do nghiệp tạo ra nhưng là đối tượng của sự bám víu và do)', r'quen khởi lên'):
    tot = 0
    ids = []
    for ch in CH:
        v = load(V, ch)
        for i, (a, d) in enumerate(v):
            k = len(re.findall(pat, d, flags=re.I if 'đối' in pat else 0))
            if k:
                tot += k
                s = sid(v, i)
                if s not in ids:
                    ids.append(s)
    print(pat, tot, len(ids), ids if len(ids) < 45 else ids[:5])
tot = 0
for f in sorted(os.listdir(V)):
    if f.endswith('.md'):
        t = open(os.path.join(V, f), encoding='utf-8').read()
        tot += len(re.findall(r'(?<![Vv]ào )[Kk]hoảnh khắc kết nối', t))
print('book-wide bare', tot)
