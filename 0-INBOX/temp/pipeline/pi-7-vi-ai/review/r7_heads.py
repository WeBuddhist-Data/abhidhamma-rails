import sys
sys.path.insert(0, 'D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-7-vi-ai/review')
from r7_lib import *
P = pairs()
# learned mapping of category slot strings
M = {}
CM = {}


def add(D, k, v, i):
    D.setdefault(k, {}).setdefault(v, []).append(nat(i))


def stem(s):
    s = s.lower().strip()
    s = re.sub(r'\bca\b', '', s)
    s = re.sub(r'\bdhamm\w+', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    out = []
    for w in s.split(' '):
        w = re.sub(r'ñca$', '', w)
        w = re.sub(r'(assa|aṃ|ā|o|a|ino|issa|iṃ|ī|i|uṃ|ū|uno|ussa|u|ī|iñ|uñ|e)$', '', w)
        out.append(w)
    return ' + '.join(out)


def vstem(s):
    s = s.strip().lower()
    s = re.sub(r'^(cho )', '', s)
    parts = re.split(r' và (?=(?:cho )?hiện tượng)', s)
    return ' + '.join(re.sub(r'^(cho )?hiện tượng ', '', x).strip() for x in parts)


H1 = re.compile(r'^(.*?dhammaṃ) (paṭicca|paccayā|nissāya|saṃsaṭṭho|sampayutto|sahajāto) (.*?)(?: dhammo| dhammā) (?:uppajjati|uppajjanti) (\w+paccayā)')
V1 = {'paṭicca': re.compile(r'^Tùy thuộc vào (hiện tượng.*?) mà (hiện tượng.*?) sinh khởi (không do|do) điều kiện (.*?)(?= –|…|\.| \(|;|,|$)'),
      'paccayā': re.compile(r'^Lấy (hiện tượng.*?) làm điều kiện mà (hiện tượng.*?) sinh khởi (không do|do) điều kiện (.*?)(?= –|…|\.| \(|;|,|$)'),
      'saṃsaṭṭho': re.compile(r'^Hòa lẫn với (hiện tượng.*?) mà (hiện tượng.*?) sinh khởi (không do|do) điều kiện (.*?)(?= –|…|\.| \(|;|,|$)')}
H2 = re.compile(r'^(.*?dhamm(?:o|ā)) (\S.*?dhammassa) (\w+)paccayena paccayo')
H2b = re.compile(r'^(.*?dhamm(?:o|ā)) (\S.*?dhammassa) ')
V2 = re.compile(r'^(Hiện tượng.*?) làm điều kiện bằng điều kiện (.*?) cho (hiện tượng.*?)(?= –|…|\.|,| \(|;|$)')
n1 = n2 = 0
un = []
for i, p, v in P:
    if p.startswith('#') or p.startswith('('):
        continue
    m = H1.match(p)
    if m:
        a, rel, b, c = m.groups()
        mv = V1[rel].match(v) if rel in V1 else None
        if not mv:
            un.append((i, p, v)); continue
        n1 += 1
        add(M, stem(a), vstem(mv.group(1)), i)
        add(M, stem(b), vstem(mv.group(2)), i)
        add(CM, re.sub('paccayā$', '', c.lower()), ('-' if mv.group(3) == 'không do' else '') + mv.group(4), i)
        continue
    m = H2.match(p)
    if m:
        a, b, c = m.groups()
        mv = V2.match(v)
        if not mv:
            un.append((i, p, v)); continue
        n2 += 1
        add(M, stem(a), vstem(mv.group(1)), i)
        add(M, stem(b), vstem(mv.group(3)), i)
        add(CM, c.lower(), mv.group(2), i)
        continue
    if re.search(r'dhamm', p):
        un.append((i, p, v))
print(n1, n2, 'unmatched', len(un))
for D in (CM, M):
    for k in sorted(D):
        d = D[k]
        print(k, '=>', {x: (len(y) if len(y) > 6 else y) for x, y in d.items()})
if len(sys.argv) > 1:
    for i, p, v in un:
        print(nat(i), p[:230], '\n   >', v[:260])
