import sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from r4_lib import *
from r4_check import NUM, VNM, LOC
from collections import Counter
NUM = dict(NUM)
W = r'\wāīūṃṅñṭḍṇḷ'
EXTRA = {'ekaṃ', 'tisso', 'tissopi', 'tayo', 'dve', 'dvepi', 'eko', 'ekā', 'ekañca'}
NUM.update({'tayo': 3, 'tisso': 3, 'eko': 1, 'ekā': 1, 'tissopi': 3, 'dvepi': 2, 'tīṇipi': 3, 'tayopi': 3, 'ekañca': 1, 'terasa': 13,
            'tiṃsa': 30, 'ekūnavīsa': 19, 'bāvīsa': 22, 'tevīsa': 23, 'ekavīsā': 21, 'nava': 9, 'dvepañhā': 2, 'ekampi': 1, 'tiṇṇaṃ': 3, 'dvinnaṃ': 2, 'ekissā': 1, 'ekassa': 1, 'ekakkhattuṃ': 1})
tot = 0
for ch in CH:
    for (i, p), (j, v) in zip(segs(PA, ch), segs(VI, ch)):
        for x, y in zip(p, v):
            a = [NUM[w] for w in re.findall('[' + W + ']+', re.sub(r'\{[^}]*\}', '', x.lower())) if w in NUM]
            t = y.lower().replace('không', 'khong')
            t = re.sub(r'bộ ba', 'BO3', t).replace('bộ đôi', 'BO2')
            t = re.sub(r'\bthứ (hai|ba)\b', 'TH', t)
            b = []
            toks = re.findall(r'[\w]+', t)
            k = 0
            while k < len(toks):
                if k + 1 < len(toks) and toks[k] + ' ' + toks[k + 1] in VNM:
                    b.append(VNM[toks[k] + ' ' + toks[k + 1]]); k += 2
                    continue
                if k + 1 < len(toks) and toks[k] + ' ' + toks[k+1] in ('hai mươi',):
                    b.append(20); k += 2; continue
                if toks[k] in VNM and toks[k] != 'không':
                    b.append(VNM[toks[k]])
                k += 1
            tot += 1
            if a != b:
                print(i, a, b, 'SAMESET' if Counter(a) == Counter(b) else 'DIFF', '-', dict(Counter(a) - Counter(b)), '+', dict(Counter(b) - Counter(a)))
            for m in re.finditer(r'paṭicca(?!v)', x.lower()):
                pass
            n1 = len(re.findall(r'(?<![' + W + '])paṭicca(?![' + W + '])', x.lower()))
            n2 = len(re.findall(r'tùy thuộc vào', y.lower()))
            if n1 != n2:
                print('   PATICCA', i, n1, n2)
            for pal, vie in (('paccayā', 'làm điều kiện'), ('nissāya', 'nương tựa vào'), ('saṃsaṭṭh', 'hòa lẫn'), ('sampayuttak', 'các khối gắn liền'),
                             ('khandh', 'khối'), ('mahābhūt', 'yếu tố cơ bản'), ('cittasamuṭṭhān', 'do tâm sinh ra'), ('kaṭattā', 'do nghiệp đã tạo sinh ra'),
                             ('upādārūp', 'vật chất phái sinh'), ('paṭisandhikkhaṇ', 'khoảnh khắc kết nối tái sinh'), ('vatthu', 'chỗ dựa'), ('cetan', 'chủ ý'),
                             ('moh', 'sự si mê'), ('vicikicch', 'sự hoài nghi'), ('uddhacc', 'sự xao động'), ('ahetuk', 'không có gốc rễ'),
                             ('vuṭṭhān', 'sự xuất khỏi'), ('bhavaṅg', 'hữu phần'), ('anulom', 'thuận'), ('gotrabhu', 'chuyển'), ('asaññ', 'vô tưởng'), ('upekkh', 'bình thản')):
                if pal == 'paccayā':
                    n1 = len(re.findall(r'(?<![' + W + '])paccayā(?![' + W + '])', x.lower()))
                    n2 = len(re.findall('làm điều kiện(?! bằng| \w+ cho)', y.lower()))
                    if n1 != n2 and n1:
                        print('   paccayā', i, n1, n2)
                    continue
                n1 = x.lower().count(pal); n2 = y.lower().count(vie)
                if n1 != n2:
                    print('   ', pal, i, n1, n2)
print(tot)
