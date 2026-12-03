import sys, re, unicodedata
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6')
import blk
def nd(s):
    s = unicodedata.normalize('NFD', s.lower()); return ''.join(c for c in s if not unicodedata.combining(c))
rows = [l.rstrip('\n').split('\t') for l in open('../../brackets.tsv', encoding='utf-8')][1:]
M = {r[1]: r[0] for r in rows}
N, o = blk.load('now'); P, _ = blk.load('pi')
n = 0
for r in o:
    pl = nd(re.sub(r'\[[^\]]*\]', '', P[r][1]))
    for b in re.findall(r'\(([^)]*)\)', re.sub(r'\[[^\]]*\]', '', N[r][1])):
        if b in M:
            n += 1
            key = nd(M[b])[:4]
            alt = {'sekkh': 'sekkh', 'sammā': 'samm', 'saṅga': 'saṅg', 'samma': 'samm'}
            if key not in pl and key.replace('kk', 'k') not in pl:
                print('NOT IN PALI', r, b, M[b])
print('checked', n)
