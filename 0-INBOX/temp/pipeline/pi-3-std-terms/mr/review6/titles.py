import sys, re, unicodedata
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6')
import blk
S = blk.S
def norm(s):
    s = re.sub(r'\[[^\]]*\]', '', s).lower()
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z]', '', s).replace('nn', 'n')
# pi-1 pali + marathi by block
def blocks(path):
    out = {}; buf = []
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n'); m = blk.IDRX.search(line)
        if m:
            buf.append(line[:m.start()]); out[m.group(1)] = [x for x in buf if x.strip()]; buf = []
        else: buf.append(line)
    return out
PP = blocks(f'{S}/p1pi/1-matika.md'); PM = blocks(f'{S}/p1/1-matika.md')
T = {}
for r, pl in PP.items():
    if r not in PM: continue
    pis = [l for l in pl if re.match(r'\((Ka|Kha|Ga)\)', l)]
    mrs = [l for l in PM[r] if re.match(r'\((क|ख|ग)\)', l)]
    if len(pis) != len(mrs): continue
    for p, m in zip(pis, mrs):
        p = re.sub(r'^\(\w+\)\s*', '', p); m = re.sub(r'^\(\S+\)\s*', '', m)
        key = norm(re.sub(r"dhamm[aā]\.?(\s|$)", " ", re.sub(r"\[[^]]*\]", "", p)))
        T[key] = (r, m)
import pickle; pickle.dump(T, open(f'{S}/p1titles.pkl', 'wb'))
print(len(T))
