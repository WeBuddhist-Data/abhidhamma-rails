import re, sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r8_show import pi, vi
from r8_uniq import ID, strip, split
def low(s): return s[:1].lower() + s[1:]
M = {k: collections.OrderedDict() for k in ('s1', 's2', 'c', 'cat')}
def add(k, p, v, i): M[k].setdefault(p, collections.OrderedDict()).setdefault(v, []).append(ID[i])
pairs = []
for i in range(len(pi)):
    if pi[i].startswith('#'): continue
    x, y = split(strip(pi[i])), split(strip(vi[i]))
    if len(x) != len(y): continue
    for p, v in zip(x, y): pairs.append((i, p, v))
VERB = {'paṭicca': 'tùy thuộc vào', 'paccayā': 'lấy', 'nissāya': 'nương tựa vào', 'saṃsaṭṭho': 'hòa lẫn với', 'sampayutto': 'gắn liền với', 'saṃsaṭṭhā': 'hòa lẫn với', 'sahajāto': 'cùng sinh với'}
used = set()
PR = re.compile(r'^(.+? dhamma(?:ṃ|ñca)(?: .+? dhammañca)?) (paṭicca|paccayā|nissāya|saṃsaṭṭho|saṃsaṭṭhā|sahajāto|sampayutto) (.+?) (uppajjati|uppajjanti|uppajjeyya) (.+?)(?:( \(saṃkhittaṃ\)))?( –|…|\.|;)?$')
VR = re.compile(r'^(tùy thuộc vào|nương tựa vào|hòa lẫn với|gắn liền với|cùng sinh với|lấy) (.+?) mà (.+?) sinh khởi(?: cùng nhau)? (?:(do|không do) (.+?))(?: \(đã được tóm lược\))?( –|…|\.|;)?$')
VR2 = re.compile(r'^(lấy) (.+?) làm điều kiện mà (.+?) sinh khởi (do|không do) (.+?)(?: \(đã được tóm lược\))?( –|…|\.|;)?$')
PN = re.compile(r'^(.+? (?:dhammo|dhammā)) (.+? (?:dhammassa|dhammānaṃ)) (.+paccayena) paccayo(.*)$')
VN = re.compile(r'^(.+?) làm điều kiện bằng (.+?) cho (.+?)( –|…|\.|;| \(.*)?$')
bad = []
n = 0
for idx, (i, p, v) in enumerate(pairs):
    if not re.search('dhamm', p): continue
    q = re.sub(r'\(\d+\)\.?', '', p).strip(); w = re.sub(r'\(\d+\)\.?', '', v).strip()
    q, w = low(q), low(w)
    a = PR.match(q)
    if a:
        b = (VR2 if a.group(2) == 'paccayā' else VR).match(w)
        if b and VERB[a.group(2)] == b.group(1):
            add('s1', a.group(1), b.group(2), i); add('s2', a.group(3), b.group(3), i)
            add('c', a.group(5), b.group(4) + ' ' + b.group(5), i); n += 1; used.add(idx); continue
        bad.append((i, p, v)); used.add(idx); continue
    a = PN.match(q)
    if a:
        b = VN.match(w)
        if b:
            add('s1', a.group(1), b.group(1), i); add('s2', a.group(2), b.group(3), i); add('c', a.group(3), b.group(2), i); n += 1; used.add(idx); continue
        bad.append((i, p, v)); used.add(idx)
if __name__ == '__main__':
    print(n, 'framed;', len(bad), 'bad')
    if sys.argv[1] == 'bad':
        seen = set()
        for i, p, v in bad:
            if p in seen: continue
            seen.add(p); print(ID[i], '\n P', p, '\n V', v)
    else:
        for k in sys.argv[1:]:
            print('==', k)
            for p, s in sorted(M[k].items()):
                print(p, '=>', ' || '.join('%s x%d%s' % (v, len(l), '' if len(s) == 1 else ' ' + ','.join(l[:4])) for v, l in s.items()))
