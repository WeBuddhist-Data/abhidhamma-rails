import sys, glob, os
sys.path.insert(0, 'D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-7-vi-ai/review')
from r7_lib import *
# print-only: how the rest of pi-7 (Vietnamese) renders a few frames
for pat in ['vòng xoay', 'hướng đi thứ nhất', 'cho tâm là quả của nghiệp', 'cho quả của nghiệp, cho tâm', 'nhìn thấy rõ mắt…', 'mắt… nhìn thấy rõ chỗ dựa',
            'hay do dưỡng chất sinh ra', 'bên ngoài do dưỡng chất', 'bên ngoài, do dưỡng chất', 'bên ngoài… do dưỡng chất', 'đối tượng được trân trọng', 'đã được tóm lược',
            'nương tựa vào thời tiết', 'thời tiết, nương tựa vào', 'hai khối và…', 'hai khối…', 'vừa hòa lẫn với tâm vừa do tâm sinh ra',
            'lấy một khối có thức qua thân đi kèm… ']:
    c = {}
    for f in sorted(glob.glob(VI + '*.md')):
        n = open(f, encoding='utf-8').read().count(pat)
        if n:
            c[os.path.basename(f)[:5]] = n
    print(pat, '::', sum(c.values()), dict(list(c.items())[:14]))
pal = {}
for f in sorted(glob.glob(PA + '*.md')):
    t = open(f, encoding='utf-8').read()
    n = t.count('vipākassa cittassa')
    if n:
        pal[os.path.basename(f)[:5]] = n
print('vipākassa cittassa', pal)
for pat in ['(cakkaṃ)', 'cakkaṃ', 'gamanasadis']:
    for f in sorted(glob.glob(PA + '*.md')):
        a, b = lines(f), lines(VI + os.path.basename(f))
        k = 0
        for x, y in zip(a, b):
            if pat in x and k < 1:
                k += 1
                q = x.index(pat)
                print(pat, os.path.basename(f)[:5], x[max(0, q - 60):q + 40], '>', [m.group(0) for m in re.finditer(r'\([^)]*(vòng|hướng đi|cách)[^)]*\)', y)][:1])
