import sys, glob
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from r4_lib import *
from r4_check import CAT
from collections import Counter
allch = sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(VI, '*.md')))
pats = ['chuỗi khởi đầu', 'phần khởi đầu bằng', 'câu hỏi khởi đầu bằng', 'trong khi mong ước', 'mà bố thí', 'sự phân loại vật chất theo nhóm ba', 'sự thấu suốt', 'yếu tố chủ đạo']
for q in pats:
    print(q, {ch[:4]: n for ch in allch if (n := sum(l.count(q) for l in lines(VI, ch)))})
print('vatthuṃ aniccato: verb first / verb last')
for ch in allch:
    a = b = 0
    for l in lines(VI, ch):
        a += len(re.findall(r'nhìn thấy rõ mắt[^.–]*?chỗ dựa', l, re.I))
        b += len(re.findall(r'(?<!rõ )(?<!rõ tai… )mắt[^.–]{0,40}…[^.–]{0,60}nhìn thấy rõ (chỗ dựa|các khối)', l, re.I))
    if a or b:
        print('  ', ch[:4], a, b)
for ch in allch:
    for (i, p), (j, v) in zip(segs(PA, ch), segs(VI, ch)):
        for x, y in zip(p, v):
            if re.search(r'patthayamāno dānaṃ', x) and ch not in CH:
                print('PATTH', i, [m for m in re.findall(r'(?:thì|mà) bố thí', y)])
            if 'tividhar' in x:
                print('TIV', i, x[-70:], '|', y[-70:])
            if 'con đường thì con đường' in y:
                print('THI', i)
p1 = open(os.path.join(ROOT, 'AI_translation', 'vietnamese', 'pi-1-vietnamese-plain.md'), encoding='utf-8').read()
for c in CAT:
    print(c, [(v, p1.lower().count(v)) for s, v in CAT[c]])
