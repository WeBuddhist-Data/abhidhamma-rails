import sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from r4_lib import *
from collections import Counter
print('--- external / nutriment / temperature')
for ch in CH:
    for (i, p), (j, v) in zip(segs(PA, ch), segs(VI, ch)):
        for x, y in zip(p, v):
            for m in re.finditer(r'(Bāhiraṃ|bāhiraṃ|[Āā]hārasamuṭṭhānaṃ|naāhārapaccayā – utusamuṭṭhānaṃ)', x):
                if m.group(0).lower().startswith('āhāra') and re.search(r'[Bb]āhiraṃ…[^–]{0,4}$', x[:m.start()].rstrip() + ' '):
                    continue
            if re.search(r'[Bb]āhiraṃ|āhārasamuṭṭhānaṃ|utusamuṭṭhānaṃ', x, re.I):
                a = [x[m.start():m.start() + 150] for m in re.finditer(r'utusamuṭṭhānaṃ', x)]
                b = [y[max(0, m.start() - 95):m.start() + 120] for m in re.finditer(r'do thời tiết sinh ra', y)]
                for s, t in zip(a, b):
                    s2 = s.split('paccayā')[0][:110]
                    print(i, '|', s2, '|', t)
                if len(a) != len(b):
                    print('   N', i, len(a), len(b))
print('--- drop words')
for ch in CH:
    for (i, p), (j, v) in zip(segs(PA, ch), segs(VI, ch)):
        for x, y in zip(p, v):
            if re.search(r'pahātabb|vajjetabb|vajjit|chijj', x, re.I):
                print(i, x[:150], '|', y[:200])
            for m, n in zip(re.findall(r'\(([^)]*natthi[^)]*)\)', x), re.findall(r'\(([^)]*không có[^)]*)\)', y)):
                print('   ', i, m, '|', n)
print('--- misc')
C = Counter()
for ch in CH:
    for (i, p), (j, v) in zip(segs(PA, ch), segs(VI, ch)):
        for x, y in zip(p, v):
            if x.startswith('#'):
                continue
            if y[-1] not in '.?…' and not re.search(r'\(\d+\)$', y):
                print('END', i, y[-50:], '|', x[-30:])
            if re.search(r'\(\d\)$', y) and not re.search(r'[.…)]\s*\(\d\)$', y):
                print('END(n)', i, y[-40:], '|', x[-30:])
            if re.search(r'mūlak', x):
                print('MULA', i, re.findall(r'.{0,25}mūlak\w*', x)[:1], [w for w in ('chuỗi khởi đầu', 'phần khởi đầu', 'câu hỏi khởi đầu') if w in y])
            if 'patthayamān' in x:
                print('PATTH', i, len(re.findall(r'patthayamān', x)), 'thì bố thí', y.count('thì bố thí'), 'mà bố thí', y.count('mà bố thí'))
            if re.search(r'[Vv]atthuṃ…? ?[^.–]{0,60}aniccato', x) or re.search(r'phoṭṭhabbe…? aniccato|āhāraṃ… aniccato', x):
                m = re.search(r'(.{0,90})là vô thường', y)
                print('VIPASS', i, '|', m.group(0)[-110:] if m else None)
            if re.search(r'sinh ra sau –|Sinh ra sau –', y):
                C['Sinh ra sau label'] += 1
            for m in re.finditer(r'(có đối tượng [^,.…]*?), (thuộc quá khứ|thuộc tương lai|thuộc hiện tại|ở nơi bản thân|ở bên ngoài bản thân)', y):
                print('DOUBLE', i, m.group(0)[-60:])
            for m in re.finditer(r'bao quát tâm (có đối tượng)', y):
                print('CETO', i)
print(C)
