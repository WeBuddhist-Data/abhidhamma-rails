import sys, re, unicodedata, collections
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6')
import blk
from brk3 import nd
rows = [l.rstrip('\n').split('\t') for l in open('../../brackets.tsv', encoding='utf-8')][1:]
N, o = blk.load('now'); P, _ = blk.load('pi')
ch = collections.OrderedDict()
for r in o:
    if not r.endswith('-0'): ch.setdefault(N[r][0], []).append(r)
for f, rs in ch.items():
    out = []
    for row in rows:
        pali, pcs, mr = row[0], row[1], row[3]
        if any('(' + pcs + ')' in N[r][1] for r in rs): continue
        stem = mr[:-1] if mr[-1] in 'ीूा' else mr
        pw = nd(pali)
        for r in rs:
            words = re.findall(r'[a-zāīūṃṅñṭḍṇḷ]+', nd(re.sub(r'\[[^\]]*\]', '', P[r][1])))
            # standalone Pāli word starting with the form (inflected), not a compound with another member
            if any(w.startswith(pw[:-1]) and len(w) <= len(pw) + 4 for w in words) and re.search(r'(?<![ऀ-ॿ])' + re.escape(stem), N[r][1]):
                out.append(f'{mr}({pcs}) first-standalone at {r}'); break
    if out: print('##', f, '; '.join(out))
