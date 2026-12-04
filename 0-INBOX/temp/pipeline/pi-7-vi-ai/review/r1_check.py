# r1: token checks for kusalattika: conditions (order, polarity), dashes, ellipses, counts, sentence ends, piece consistency
import sys, re, collections
sys.path.insert(0, __file__.rsplit('\\', 1)[0].rsplit('/', 1)[0])
from r1_show import load
ch = sys.argv[1]
what = sys.argv[2]
P, V = load_p, load_v = load.__globals__['P'], load.__globals__['V']
p, v = load(P, ch), load(V, ch)
idre = re.compile(r'\s*\^(\S+)$')
CV = {'hetu': 'gốc rễ', 'ārammaṇa': 'đối tượng', 'adhipati': 'chủ đạo', 'anantara': 'kế cận', 'samanantara': 'kế cận liền ngay',
      'sahajāta': 'cùng sinh', 'aññamañña': 'lẫn nhau', 'nissaya': 'nương tựa', 'upanissaya': 'nương tựa mạnh mẽ',
      'purejāta': 'sinh trước', 'pacchājāta': 'sinh sau', 'āsevana': 'thực hành', 'kamma': 'nghiệp', 'vipāka': 'quả của nghiệp',
      'āhāra': 'dưỡng chất', 'indriya': 'năng lực', 'jhāna': 'tầng thiền', 'magga': 'con đường', 'sampayutta': 'gắn liền',
      'vippayutta': 'không gắn liền', 'atthi': 'hiện diện', 'natthi': 'vắng mặt', 'vigata': 'đã mất đi', 'avigata': 'chưa mất đi'}
NUM = {'ekaṃ': 'một', 'ekā': 'một', 'dve': 'hai', 'tīṇi': 'ba', 'cattāri': 'bốn', 'pañca': 'năm', 'cha': 'sáu', 'satta': 'bảy', 'aṭṭha': 'tám',
       'nava': 'chín', 'dasa': 'mười', 'ekādasa': 'mười một', 'dvādasa': 'mười hai', 'bārasa': 'mười hai', 'terasa': 'mười ba',
       'cuddasa': 'mười bốn', 'pannarasa': 'mười lăm', 'soḷasa': 'mười sáu', 'sattarasa': 'mười bảy', 'ekavīsa': 'hai mươi mốt'}
names = sorted(CV, key=len, reverse=True)
cpat = re.compile(r'(?<![a-zāīūṃñṅṭḍṇḷ])(na|no)?(%s)(paccay|adhipati|ūpanissay|jātapacc)?' % '|'.join(names))
vnames = sorted(CV.values(), key=len, reverse=True)


def strip(s):
    return idre.sub('', s)


def bid(i):
    m = idre.search(v[i])
    j = i
    while not m and j + 1 < len(v):
        j += 1
        m = idre.search(v[j])
    return m.group(1) if m else '?'


def piconds(s):
    # only words ending in -paccay-
    out = []
    for m in re.finditer(r'(?<![a-zāīūṃñṅṭḍṇḷ])(na|no)?(%s)paccay' % '|'.join(names), s.lower()):
        out.append(('N' if m.group(1) else '') + m.group(2))
    return out


def viconds(s):
    out = []
    for m in re.finditer(r'(không do )?điều kiện (không phải )?(%s)' % '|'.join(vnames), s.lower()):
        k = [a for a, b in CV.items() if b == m.group(3)][0]
        out.append(('N' if m.group(1) else '') + k)
    return out


if what == 'basic':
    for i, (a, b) in enumerate(zip(p, v)):
        a, b = strip(a), strip(b)
        for c in '–—':
            if a.count(c) != b.count(c):
                print('DASH', i, bid(i), a.count(c), b.count(c))
        if a.count('…pe…') + len(re.findall('…', a.replace('…pe…', ''))) != b.count('…'):
            print('ELL', i, bid(i), a[:120], '|', b[:120])
        if '….' in b or ' .' in b or '..' in b.replace('…', ''):
            print('TYPO', i, bid(i), b[-80:])
        if not a.startswith('#') and not re.search(r'[.?:;!,)…]$', b):
            print('END', i, bid(i), a[-40:], '|', b[-60:])
        if re.search(r'[a-zA-Z]*(paccay|āṃ)', b) and '[' not in b:
            print('LATIN', i, b[:80])
        if a.startswith('#') != b.startswith('#') or (a.startswith('#') and a.split()[0] != b.split()[0]):
            print('HEAD', i)
        if '?' in b and not re.search('siyā|kati|Kati|Siyā', a):
            print('QST', i, bid(i), a[:80])
        if re.search('siyā |Siyā ', a) and '?' not in b:
            print('NOQ', i, bid(i), a[:80])
elif what == 'cond':
    n = 0
    for i, (a, b) in enumerate(zip(p, v)):
        a, b = strip(a), strip(b)
        x, y = piconds(a), viconds(b)
        if x != y:
            n += 1
            print(i, bid(i), '\n   P', a[:260], '\n   V', b[:420], '\n   ', x, '\n   ', y)
    print(n)
elif what == 'heads':
    seen = collections.OrderedDict()
    for i, (a, b) in enumerate(zip(p, v)):
        if a.startswith('#'):
            seen.setdefault((strip(a), strip(b)), []).append(bid(i))
    for (a, b), l in seen.items():
        print(len(l), l[0], a.lstrip('# '), '=>', b.lstrip('# '))
elif what == 'paren':
    seen = collections.OrderedDict()
    for i, (a, b) in enumerate(zip(p, v)):
        a, b = strip(a), strip(b)
        if not a.startswith('#') and re.search(r'\([^)]{4,}\)|\{|\[', a):
            seen.setdefault((a, b), []).append(bid(i))
    for (a, b), l in seen.items():
        print(l, '\n  P', a, '\n  V', b)
