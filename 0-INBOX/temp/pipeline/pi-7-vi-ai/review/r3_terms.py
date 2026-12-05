import sys, re
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r3_lib import *
T = ['hiểu biết bao quát tâm', 'bao quát tâm', 'các loại thần thông', 'chuyển đổi dòng dõi', 'phàm phu', 'còn đang tu học', 'dòng sống tiềm tàng', 'ngày trai giới', 'hành hạ', 'sự tìm cầu', 'hiểu biết thông suốt về ý nghĩa', 'tài ứng đáp', 'không thể xảy ra', 'thức ăn trong vai trò dưỡng chất', 'dưỡng chất dạng', 'thiên nhãn', 'thiên nhĩ', 'chia rẽ Tăng', 'lấy của không được cho', 'theo nghiệp của mình', 'nhớ lại các đời sống trước', 'phần tương lai', 'không phải tự ngã', 'trân trọng', 'thỏa thích', 'vui thích', 'chi phần của tầng thiền', 'năng lực sống thuộc vật chất', 'tham đắm', 'sự xả bỏ', 'sự học hỏi', 'sự mong ước', 'thành tựu thiền thuộc thành quả', 'lấy cùng đối tượng', 'sự dễ chịu nơi thân', 'ở cõi không hình sắc', 'phàm phu', 'việc ấy']
for t in T:
    r = []
    for n in range(1, 7):
        s = open(R + rf'\AI_translation\vietnamese\pi-{n}-vietnamese-plain.md', encoding='utf-8').read()
        r.append(s.lower().count(t.lower()))
    m = sum(y.lower().count(t.lower()) for c in CH for _, y in pair(c)[1])
    print(t, r, 'mine', m)
pat = {'S+item': r'có sự hướng tâm và sự duy trì tâm và (?:sự|chỗ|các)|có sự hướng tâm và sự duy trì tâm, sự hướng tâm và',
       'M/A+item': r'sự duy trì tâm và (?:chỗ dựa|các yếu tố)', 'M+vicara': 'chỉ có sự duy trì tâm và sự duy trì tâm',
       'KKTS': '(?i)khoảnh khắc kết nối tái sinh', 'vaoKKTS': '(?i)vào khoảnh khắc kết nối', 'viec ay': 'việc ấy',
       'doi voi..kgl': 'đối với [^.;,]* do điều kiện không gắn liền'}
for k, p in pat.items():
    print(k, [(sum(1 for _, y in pair(c)[1] if re.search(p, y)), sum(len(re.findall(p, y)) for _, y in pair(c)[1])) for c in CH])
# viec ay: lines by chapter
for n, c in enumerate(CH):
    a, b = pair(c)
    print(n, [k for k, y in enumerate(b) if 'việc ấy' in y[1]])
s = open(R + r'\AI_translation\vietnamese\pi-1-vietnamese-plain.md', encoding='utf-8').read()
for m in list(re.finditer(r'kabaḷ|vật thực|thức ăn', s))[:6]:
    print(s[max(0, m.start()-60):m.end()+60].replace('\n', ' '))
import os
D = V
tot = {}
for f in sorted(os.listdir(D)):
    t = open(os.path.join(D, f), encoding='utf-8').read()
    x = len(re.findall('lấy việc ấy', t)); y = len(re.findall('lấy điều ấy', t)); z = len(re.findall(r'(?i)vào khoảnh khắc kết nối', t)); w = len(re.findall('phần phi vật chất|cõi không hình sắc', t))
    if x or y: tot[f[:4]] = (x, y, z)
print(tot)
