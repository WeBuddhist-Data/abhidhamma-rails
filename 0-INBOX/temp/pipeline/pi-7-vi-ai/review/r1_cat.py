# r1: categories per line, ordered for basis-type lines, multiset otherwise; condition polarity for non-count lines; khandha numbers
import sys, re, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r1_show import load, P, V
ch = sys.argv[1]
p, v = load(P, ch), load(V, ch)
idre = re.compile(r'\s*\^(\S+)$')
pc = re.compile(r'(a?kusal|abyākat|vipākābyākat|kiriyābyākat)', re.I)
vc = re.compile(r'(bất thiện|(?<!bất )thiện(?! nhãn| nhĩ)|không xác định về mặt đạo đức thuộc quả của nghiệp|không xác định về mặt đạo đức mang tính chức năng|mang tính chức năng|không xác định về mặt đạo đức)', re.I)
mp = {'kusal': 'K', 'akusal': 'A', 'abyākat': 'B', 'vipākābyākat': 'V', 'kiriyābyākat': 'R'}


def pcat(s):
    out = []
    for m in re.finditer(r'(vipākābyākat|kiriyābyākat|akusal|kusal|abyākat|kiriya(?!byā))', s, re.I):
        w = m.group(1).lower()
        out.append({'kiriya': 'R'}.get(w) or mp[w])
    return out


def vcat(s):
    out = []
    for m in vc.finditer(s.lower()):
        w = m.group(1)
        out.append({'bất thiện': 'A', 'thiện': 'K', 'không xác định về mặt đạo đức thuộc quả của nghiệp': 'V',
                    'không xác định về mặt đạo đức mang tính chức năng': 'R', 'mang tính chức năng': 'R', 'không xác định về mặt đạo đức': 'B'}[w])
    return out


bad = tot = 0
for i, (a, b) in enumerate(zip(p, v)):
    a, b = idre.sub('', a), idre.sub('', b)
    if a.startswith('#'):
        continue
    x, y = pcat(a), vcat(b)
    if not x and not y:
        continue
    tot += 1
    ok = x == y
    if 'paccayena paccayo' in a:
        ok = collections.Counter(x) == collections.Counter(y)
        # sentence-wise check of statement: X ... Y
        sa = re.findall(r'(?:^|[.] )((?:A?[Kk]usal|Abyākat)[^.–…]*?dhamm\S+ [^.–…]*?)paccayena paccayo', a)
    if not ok:
        bad += 1
        print(i, ''.join(x), '|', ''.join(y), '\n   ', a[:200], '\n   ', b[:300])
    # khandha and mahabhuta numbers (ordered)
    kn = re.findall(r'(ek|tayo|tiṇṇannaṃ|dve|dvinnaṃ)\w* (khandh|mahābhūt)', a.lower())
    vn = re.findall(r'(một|ba|hai) (khối|yếu tố cơ bản)', b.lower())
    t = {'ek': 'một', 'tayo': 'ba', 'tiṇṇannaṃ': 'ba', 'dve': 'hai', 'dvinnaṃ': 'hai'}
    kk = [(t[m], 'khối' if n == 'khandh' else 'yếu tố cơ bản') for m, n in kn]
    if kk != vn:
        print('NUM', i, kk, vn, a[:150])
print(tot, bad)
