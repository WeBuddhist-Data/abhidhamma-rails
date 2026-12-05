# r1: ordered event comparison: conditions (all forms), count numbers; per line
import sys, re
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r1_show import load, P, V
ch = sys.argv[1]
p, v = load(P, ch), load(V, ch)
idre = re.compile(r'\s*\^(\S+)$')
CV = {'hetu': 'gốc rễ', 'ārammaṇa': 'đối tượng', 'adhipati': 'chủ đạo', 'anantara': 'kế cận', 'samanantara': 'kế cận liền ngay',
      'sahajāta': 'cùng sinh', 'aññamañña': 'lẫn nhau', 'nissaya': 'nương tựa', 'upanissaya': 'nương tựa mạnh mẽ',
      'purejāta': 'sinh trước', 'pacchājāta': 'sinh sau', 'āsevana': 'thực hành', 'kamma': 'nghiệp', 'vipāka': 'quả của nghiệp',
      'āhāra': 'dưỡng chất', 'indriya': 'năng lực', 'jhāna': 'tầng thiền', 'magga': 'con đường', 'sampayutta': 'gắn liền',
      'vippayutta': 'không gắn liền', 'atthi': 'hiện diện', 'natthi': 'vắng mặt', 'vigata': 'đã mất đi', 'avigata': 'chưa mất đi'}
NUM = {'ekaṃ': 'một', 'dve': 'hai', 'tīṇi': 'ba', 'cattāri': 'bốn', 'pañca': 'năm', 'cha': 'sáu', 'satta': 'bảy', 'aṭṭha': 'tám',
       'nava': 'chín', 'dasa': 'mười', 'ekādasa': 'mười một', 'dvādasa': 'mười hai', 'bārasa': 'mười hai', 'terasa': 'mười ba',
       'cuddasa': 'mười bốn', 'pannarasa': 'mười lăm', 'soḷasa': 'mười sáu', 'sattarasa': 'mười bảy', 'aṭṭhārasa': 'mười tám'}
L = 'a-zāīūṃñṅṭḍṇḷ'
names = sorted(CV, key=len, reverse=True)
vn = sorted(CV.values(), key=len, reverse=True)
inv = {b: a for a, b in CV.items()}
numalt = '|'.join(sorted(NUM, key=len, reverse=True))
stems = {}
for c in names:
    stems[c] = c
    if c.endswith('a'):
        stems[c[:-1] + 'e'] = c
sl = sorted(stems, key=len, reverse=True)
ptok = re.compile(r'(?<![%s])(?P<neg>na ?|no)?(?P<c>%s)(?=paccay|-|yā\b|nti\b|yampi|mpi\b|[ ,;.…)]|$)|(?<![%s])(?P<n>%s)(?=[ ,.;…)]|pañhā|$)' % (L, '|'.join(sl), L, numalt))
vtok = re.compile(r'(?P<neg>không do )?(?:các )?điều kiện (?P<c>%s)|có (?P<n>%s)(?=[,.;…) ]|$)' % ('|'.join(vn), '|'.join(sorted(NUM.values(), key=len, reverse=True))))
# allow grouped lists: điều kiện A, B và C
def vi_events(s):
    s = s.lower()
    out = []
    i = 0
    grp = re.compile(r'(?:, | và )(?:điều kiện )?(%s)(?![%s])' % ('|'.join(vn), 'a-zà-ỹđ'))
    for m in vtok.finditer(s):
        if m.group('n'):
            out.append(m.group('n'))
        else:
            out.append(('N' if m.group('neg') else '') + inv[m.group('c')])
            j = m.end()
            while True:
                g = grp.match(s, j)
                if not g:
                    break
                if 'điều kiện' in g.group(0):
                    break
                out.append(('N' if m.group('neg') else '') + inv[g.group(1)])
                j = g.end()
    return out


def pi_events(s):
    s = s.lower()
    out = []
    # count context only for numbers: preceding token is a locative condition
    last_end = -9
    for m in ptok.finditer(s):
        if m.group('n'):
            out.append(NUM[m.group('n')])
        else:
            out.append(('N' if m.group('neg') else '') + stems[m.group('c')])
    return out


n = k = 0
for i, (a, b) in enumerate(zip(p, v)):
    a, b = idre.sub('', a), idre.sub('', b)
    if a.startswith('#'):
        continue
    cnt = re.search(r'(?<![%s])(hetuyā|ārammaṇe|adhipatiyā|nantare|sahajāte|aññamaññe|nissaye|upanissaye|āsevane|kamme|vipāke|āhāre|indriye|jhāne|magge|yutte|atthiyā|natthiyā|vigate|jāte)\b' % L, a) or re.search('(hetuyā|ārammaṇe|adhipatiyā|nantare|vigate|avigatanti) ', a)
    if not cnt:
        continue
    k += 1
    a2 = re.sub(r'\([^)]*\)', '', a.replace('etādhipati', 'etu-adhipati').replace('aññamaññanissaya', 'aññamañña-nissaya').replace('vipākaṃ-', 'vipāka-'))
    a2 = a2.replace('Nadhipati', 'Naadhipati').replace(' -', '-')

    def fix(m):
        w = m.group(0)
        if '-' not in w:
            return w
        w = w.replace('ādhipati', 'a-adhipati').replace('ūpanissaya', 'a-upanissaya')
        nn = [x for x in names if x not in ('hetu',)]
        for _ in range(3):
            w = re.sub(r'(?i)(%s)(?=(%s))' % ('|'.join(names), '|'.join(nn)), r'\1-', w)
        w = re.sub('up-anissaya', 'upanissaya', w)
        return re.sub('-+', '-', w)
    a2 = re.sub(r'[%s\-]+(?=[ .,;…]|$)' % (L + 'A-ZĀĪŪ'), fix, a2)
    b2 = re.sub(r'\([^)]*\)', '', b)
    x, y = pi_events(a2), vi_events(b2)
    if x != y:
        n += 1
        print(i, '\n  P', a[:400], '\n  V', b[:700])
        for d, (s, t) in enumerate(zip(x + ['-'] * 9, y + ['-'] * 9)):
            if s != t:
                print('   first diff', d, x[max(0, d - 2):d + 4], y[max(0, d - 2):d + 4], len(x), len(y))
                break
print('count lines', k, 'mismatch', n)
