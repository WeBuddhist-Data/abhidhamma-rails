import sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from r4_lib import *
import glob
mode = sys.argv[1]
chs = CH if mode != 'all' else sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(VI, '*.md')))
lim = int(sys.argv[2]) if len(sys.argv) > 2 else 200
n = 0
for ch in chs:
    cnt = 0
    for (i, p), (j, v) in zip(segs(PA, ch), segs(VI, ch)):
        for x, y in zip(p, v):
            # V clause whose basis phrase contains an ellipsis before its "mà có" / "làm điều kiện mà"
            for m in re.finditer(r'([Tt]ùy thuộc vào|[Ll]ấy|[Hh]òa lẫn với|[Nn]ương tựa vào) ((?:(?!mà có|mà làm|mà sinh|tùy thuộc vào|[Ll]ấy |\. ).)*?do thời tiết sinh ra(?:(?!tùy thuộc vào|[Ll]ấy |\. ).)*?)(mà có|làm điều kiện)', y):
                cnt += 1
                if mode != 'all' and n < lim:
                    k = x.find('utusamuṭṭhān')
                    print(i, '| P:', x[max(0, k - 70):k + 130], '| V:', m.group(0)[:260])
                    n += 1
    if mode == 'all' and cnt:
        print(ch, cnt)
