import sys, re
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6')
import blk
N, o = blk.load('now'); P, _ = blk.load('pi')
PN = [('ekādasa', 11), ('dvādasa', 12), ('soḷasa', 16), ('sattarasa', 17), ('aṭṭhārasa', 18), ('ekena', 1), ('ekāya', 1), ('dvīh', 2), ('tīh', 3), ('catūh', 4), ('pañcah', 5), ('chah', 6), ('sattah', 7), ('aṭṭhah', 8), ('navah', 9), ('dasah', 10), ('dasāyatan', 10), ('terasah', 13)]
MN = [('अकरा', 11), ('बारा', 12), ('सोळा', 16), ('सतरा', 17), ('अठरा', 18), ('एका', 1), ('एक', 1), ('दोन', 2), ('तीन', 3), ('चार', 4), ('पाच', 5), ('सहा', 6), ('सात', 7), ('आठ', 8), ('नऊ', 9), ('दहा', 10), ('तेरा', 13)]
def pseq(t):
    import unicodedata
    t = unicodedata.normalize("NFC", t.split('\n')[0]); t = re.sub(r'\[[^\]]*\]', '', t)
    def nd(s): return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    toks = [nd(x) for x in re.findall(r"[^\s.,;?!…()]+", t)]; out = []
    for i, w in enumerate(toks):
        w = w.lower(); nxt = toks[i+1].lower() if i+1 < len(toks) else ''
        for k, v in PN:
            if w.startswith(nd(k)):
                if 'yatan' in w or re.match(r'(khandh|ayatan|dhat)', nxt): out.append(v)
                break
    return out
def mseq(t):
    t = t.split('\n')[0]; t = re.sub(r'\[[^\]]*\]', '', t); out = []
    for m in re.finditer(r'(?<!\S)(अकरा|बारा|सोळा|सतरा|अठरा|एका|एक|दोन|तीन|चार|पाच|सहा|सात|आठ|नऊ|दहा|तेरा)(?=\s+(स्कन्ध|आयतन|धातू|धातूत|धातूंत|धातूंपासून|धातूपासून))', t):
        out.append(dict(MN)[m.group(1)])
    return out
bad = 0; tot = 0
for r in o:
    a = pseq(P[r][1]); b = mseq(N[r][1])
    tot += len(a)
    if a != b:
        bad += 1
        if bad <= 25: print(r, 'PI', a, '\n      MR', b)
print('blocks', len(o), 'pali numerals', tot, 'blocks differing', bad)
