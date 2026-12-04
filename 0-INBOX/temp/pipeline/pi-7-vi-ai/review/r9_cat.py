import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from r9_lib import *
from collections import OrderedDict, Counter
VERBS = r'(paṭicca|paccayā|nissāya|sahajāto|saṃsaṭṭho|sampayutto)'
PREL = re.compile(r"((?:[A-ZĀĪŪṬḌṆṢÑ])[^.()…–]*?) paṭicca ([^.()…–]*?) uppajja(?:n?)ti((?: [a-zāīūṭḍṇḷñṅṃ-]+paccayā)?)")
VREL = re.compile(r"Tùy thuộc vào ([^.()…–]*?) mà ([^.()…–]*?) sinh khởi( (?:không )?do điều kiện [^.()…–,]*)?")
PP = re.compile(r"([A-ZĀĪŪṬḌṆṢÑ][^.()…–]*?) ((?:[a-zāīūṭḍṇḷñṅṃ]+)(?:ssa|ssa ca|ānaṃ|ya|ṃ)[^.()…–]*?) dhamma(?:ssa|ānaṃ) ([a-zāīū ṭḍṇḷñṅṃ]+?)paccayena paccayo")
W = r'[a-zāīūṭḍṇḷñṅṃ]+'

def lem(w):
    w = w.lower()
    for a, b in (('assa', 'a'), ('issa', 'i'), ('ussa', 'u'), ('ino', 'i'), ('aṃ', 'a'), ('iṃ', 'i'), ('uṃ', 'u'), ('o', 'a'), ('ī', 'i'), ('ā', 'a'), ('ū','u')):
        if w.endswith(a): return w[:-len(a)] + b
    return w
def psplit(x):
    x = x.strip()
    x = re.sub(r'ñca\b', 'ṃ ca', x)
    parts = re.split(r' ca\b', x) if ' ca' in x else [x]
    out = []
    for q in parts:
        q = q.strip()
        ws = [w for w in q.split() if w not in ('dhammaṃ', 'dhammo', 'dhammā', 'dhammassa', 'dhammānaṃ', 'dhamme')]
        ws = [re.sub(r'(vipākadhamma)dhamm(aṃ|o|assa)$', r'\1', w) for w in ws]
        if ws: out.append(' '.join(lem(w) for w in ws))
    return out
def vsplit(x):
    return [q.strip() for q in re.split(r'(?:^| và )(?=[Hh]iện tượng)', x) if q.strip()]
COND = {'hetu':'gốc rễ','ārammaṇa':'đối tượng','adhipati':'chủ đạo','anantara':'kế cận','samanantara':'kế cận liền ngay','sahajāta':'cùng sinh','aññamañña':'lẫn nhau','nissaya':'nương tựa','upanissaya':'nương tựa mạnh mẽ','purejāta':'sinh trước','pacchājāta':'sinh sau','āsevana':'thực hành','kamma':'nghiệp','vipāka':'quả của nghiệp','āhāra':'dưỡng chất','indriya':'năng lực','jhāna':'tầng thiền','magga':'con đường','sampayutta':'gắn liền','vippayutta':'không gắn liền','atthi':'hiện diện','natthi':'vắng mặt','vigata':'đã mất đi','avigata':'chưa mất đi'}
def condp(c):
    c = c.strip()
    if c.endswith('paccayā'): c = c[:-7]
    if c in COND: return 'do điều kiện ' + COND[c]
    for pre in ('na', 'no'):
        if c.startswith(pre) and c[2:] in COND: return 'không do điều kiện ' + COND[c[2:]]
    return '?' + c
M = OrderedDict()
if __name__ == '__main__':
    tot = 0; cov = Counter()
    for ch, i, n, p, v in pairs():
        if p.startswith('#'): continue
        a = PREL.findall(p); b = VREL.findall(v)
        np = p.count('paṭicca') - p.count('paṭiccav')
        if len(a) != len(b) or len(a) != np:
            print('CNT', i, n, len(a), len(b), np)
            if len(a) != len(b): continue
        for (x, y, c), (X, Y, C) in zip(a, b):
            tot += 1
            if c.strip():
                e = condp(c)
                if e != C.strip(): print('COND', i, e, '|', C)
            elif C.strip(): print('COND+', i, C)
            for s, S in ((x, X), (y, Y)):
                ps, vs = psplit(s), vsplit(S)
                if len(ps) != len(vs): print('SLOT', i, ps, vs); continue
                for q, Q in zip(ps, vs): M.setdefault(q, Counter())[re.sub('^[Hh]iện tượng ', '', Q)] += 1; M[q].__dict__.setdefault('id', {}).setdefault(re.sub('^[Hh]iện tượng ', '', Q), i)
    print(tot)
    for k, c in M.items():
        print(k, '=>', ' || '.join(f'{x} ({m}) {c.__dict__["id"][x]}' for x, m in c.items()))
