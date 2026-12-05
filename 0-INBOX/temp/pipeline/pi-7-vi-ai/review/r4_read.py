import sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from r4_lib import *
from r4_check import CAT, LOC, COND
# compact reader: skips headings, pure count lines, and lines whose fragments were all seen before
seen = set()
W = r'\wāīūṃṅñṭḍṇḷ'
AB = [('làm điều kiện bằng điều kiện', 'LĐB'), ('trường hợp không do điều kiện', 'TH-'), ('trường hợp điều kiện', 'TH'),
      ('Trường hợp không do điều kiện', 'TH-'), ('Trường hợp điều kiện', 'TH'),
      ('tùy thuộc vào', 'ttv'), ('Tùy thuộc vào', 'Ttv'), ('không do điều kiện', 'kdđk'), ('do điều kiện', 'dđk'),
      ('vật chất do tâm sinh ra', 'VCT'), ('vật chất do nghiệp đã tạo sinh ra', 'VCN'), ('yếu tố cơ bản', 'YTCB'),
      ('khoảnh khắc kết nối tái sinh', 'kkKN'), ('Khoảnh khắc kết nối tái sinh', 'KkKN'),
      ('là vô thường, là khổ đau, là cái không phải tự ngã', 'VTKĐVN'), ('sinh khởi', 'SK'), ('hiện tượng', 'HT'), ('Hiện tượng', 'HT'),
      ('các khối gắn liền', 'cácKGL'), ('các mùi… các vị… các vật xúc chạm', 'mùi-vị-xúc'), ('lấy việc ấy làm đối tượng mà', 'taṃārabbha'),
      ('sự hướng đến', 'SHĐ'), ('hiểu biết', 'HB'), ('cảm giác', 'CG')]


def ab(c, s):
    for k, (st, vi) in enumerate(sorted(CAT[c], key=lambda x: -len(x[1]))):
        s = s.replace(vi, 'X' + str([q for q, _ in CAT[c]].index(st)))
        s = s.replace(vi[0].upper() + vi[1:], 'X' + str([q for q, _ in CAT[c]].index(st)))
    for a, b in AB:
        s = s.replace(a, b)
    return s


def tpl(c, s):
    t = s.lower()
    for k, (st, vi) in enumerate(CAT[c]):
        t = re.sub(r'(?<![' + W + '])' + st, 'X%d~' % k, t)
    stems = '|'.join(a for a, _ in COND)
    t = re.sub(r'(?<![' + W + r'])(na|no)?(?:' + stems + r')(paccay)', r'\1C\2', t)
    return t


def norm(t):
    # canonicalise category numbering by first appearance
    m = {}
    def f(x):
        m.setdefault(x.group(1), 'Y%d' % len(m))
        return m[x.group(1)]
    return re.sub(r'(X\d)~', f, t)


sel = sys.argv[1]
lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
hi = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
for ch in CH:
    c = ch[:4]
    show = c == sel
    k = 0
    for (i, p), (j, v) in zip(segs(PA, ch), segs(VI, ch)):
        k += 1
        for x, y in zip(p, v):
            if x.startswith('#'):
                continue
            z = re.sub(r'[,.…;() ]', ' ', x.lower())
            words = [w for w in z.split() if w]
            if all(re.sub('^(na|no)', '', w) in LOC or w in LOC or w in ('evaṃ', 'gaṇetabbaṃ', 'saṃkhittaṃ', 'pe', 'tīṇi', 'ekaṃ', 'nava', 'pañca', 'dve', 'cha', 'satta', 'cattāri', 'aṭṭha', 'terasa', 'ekādasa', 'dasa', 'anulomaṃ', 'paccanīyaṃ') or re.sub('^(na|no)', '', w).endswith('paccayā') for w in words):
                continue
            t = norm(tpl(c, x))
            if t in seen:
                continue
            seen.add(t)
            if show and lo <= k <= hi:
                print(i)
                print('P', x)
                print('V', ab(c, y))
    if show:
        break
