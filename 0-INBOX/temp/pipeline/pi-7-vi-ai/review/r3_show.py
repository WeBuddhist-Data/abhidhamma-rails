import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r3_lib import *
from r3_clauses import mark, VC, PC
# r3_show.py n k1,k2,a-b ...   marked print
n = int(sys.argv[1])
a, b = pair(CH[n])
ids = [x[0] for x in a]


def nid(k):
    for j in range(k, len(ids)):
        if ids[j]:
            return ids[j]


for part in sys.argv[2].split(','):
    if '-' in part:
        f, t = map(int, part.split('-'))
    else:
        f = t = int(part)
    for k in range(f, min(t + 1, len(a))):
        v = mark(b[k][1], VC[n], False)
        v = v.replace('tùy thuộc vào', 'ttv').replace('Tùy thuộc vào', 'Ttv').replace('hiện tượng ‹', 'h‹').replace('Hiện tượng ‹', 'H‹').replace('làm điều kiện bằng điều kiện', 'lđkbđk').replace('trường hợp điều kiện', 'th đk').replace('Trường hợp điều kiện', 'Th đk').replace('trường hợp không do điều kiện', 'th kđk').replace('Trường hợp không do điều kiện', 'Th kđk').replace('Khoảnh khắc kết nối tái sinh', 'KKTS').replace('khoảnh khắc kết nối tái sinh', 'kkts').replace('vật chất do tâm sinh ra', 'CITTR').replace('vật chất do nghiệp đã tạo sinh ra', 'KATR').replace('yếu tố cơ bản', 'ytcb').replace('làm điều kiện', 'lđk').replace('sinh khởi', 'sk').replace('điều kiện', 'đk')
        p = mark(a[k][1], PC[n], True).replace('cittasamuṭṭhān', 'cittsam').replace('paṭisandhikkhaṇe', 'ptskh').replace('Paṭisandhikkhaṇe', 'Ptskh')
        print(f'[{k}] {a[k][0] or "("+str(nid(k))+")"} P: {p}\n  V: {v}')
