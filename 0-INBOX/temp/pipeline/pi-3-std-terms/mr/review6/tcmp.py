import sys, re, pickle
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6')
import blk
from titles import norm
T = pickle.load(open(f'{blk.S}/p1titles.pkl', 'rb'))
N, o = blk.load('now'); P, _ = blk.load('pi')
def clean(s):
    s = re.sub(r'\[\^\d+\]', '', s); s = re.sub(r'\[लेखनभेद[^\]]*\]', '', s); s = re.sub(r'\[[^\]]*\]', '', s)
    s = re.sub(r'\s*\([^)]*\)', '', s)  # pali brackets
    return re.sub(r'\s+', ' ', s).strip(' .,')
st = {'same': 0, 'diff': 0, 'nokey': 0, 'mismatch': 0}
start = o.index('3-77'); end = o.index('3-170')
for r in o[start:end+1]:
    p = P[r][1]; m = N[r][1]
    p0 = re.split(r'\bKatihi\b|\bkatihi\b', p)[0]
    m0 = re.split(r'किती', m)[0]
    ps = [x for x in p0.split('…') if x.strip()]
    ms = [x for x in m0.split('…') if x.strip()]
    if len(ps) != len(ms):
        st['mismatch'] += 1; print('MISMATCH', r, len(ps), len(ms)); continue
    for a, b in zip(ps, ms):
        ka = re.split(r"[.?]", a)[0]; ka = re.split(r" (ekena|dvīhi|tīhi|catūhi|pañcahi|na kehici|ekādasahi|asaṅkhataṃ)", ka)[0]; key = norm(re.sub(r"dhamm[aā](\s|$)", " ", re.sub(r"\[[^]]*\]", "", ka)))
        mt = clean(b.split(' धम्म')[0]) if ' धम्म' in b else clean(b)
        if key not in T: st['nokey'] += 1; print('NOKEY', r, ka[:50], '|', mt[:80]); continue
        ref1, t1 = T[key]; t1c = clean(t1.split(' धम्म')[0]) if ' धम्म' in t1 else clean(t1)
        if t1c == mt: st['same'] += 1
        else: st['diff'] += 1; print('DIFF', r, ka.strip()[:45], '\n   pi1', ref1, t1c, '\n   pi3', mt)
print(st)
