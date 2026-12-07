"""Read only: every variant note of a Russian book next to the Pāli root's durchen in the same segment. usage: inventory.py <N>"""
import re, sys
N = sys.argv[1]
rd = lambda f: open(f, encoding='utf-8').read().replace('\r\n', '\n').split('\n---\n', 1)[1]
ID = re.compile(r'\s\^([\w-]+)\s*$')
def segs(t):
    o, b = {}, []
    for l in t.split('\n'):
        if not l.strip() or l.startswith('![[') or re.match(r'\[\^\w+\]:', l): continue
        b.append(l.replace(' ↩️', '')); m = ID.search(l)
        if m: o[m[1]] = ID.sub('', '\n'.join(b)); b = []
    return o
P = rd(f'1-SOURCES/Text/pi-{N}.md'); D = dict(re.findall(r'(?m)^\[\^d(\d+)\]: (.*)$', P)); p = segs(P); r = segs(rd(f'AI_translation/russian/pi-{N}-russian-plain.md'))
NOTE = re.compile(r' ?\[вариант[^\[\]]*\]')
c = lambda s: re.sub(r'\[\^d\d+\]', '', NOTE.sub('', s)).replace('\n', ' ⏎ ')
for k in p:
    ds = list(re.finditer(r'\[\^d(\d+)\]', p[k])); ns = list(NOTE.finditer(r[k])); hb = re.findall(r'\[[^\]^]*\]', p[k]) if k.endswith('-0') else []
    if not (ds or ns): continue
    print(f'## {k}' + ('' if len(ds) == len(ns) else f'  !! Pāli {len(ds)} Russian {len(ns)}'))
    for d in ds: print(f' d{d[1]}: {D[d[1]]}   | P …{c(p[k][max(0, d.start() - 55):d.start()])}')
    for m in ns: print(f'    R …{c(r[k][max(0, m.start() - 80):m.start()])} ●{m[0].strip()[1:-1]}● {c(r[k][m.end():m.end() + 25])}')
