import re, collections
from r8_show import pi, vi
def strip(l):
    return re.sub(r'\s*\^[\w-]+$', '', l)
P = [strip(l) for l in pi]; V = [strip(l) for l in vi]
# basic
for i, (a, b) in enumerate(zip(pi, vi)):
    ia = re.search(r'\^[\w-]+$', a); ib = re.search(r'\^[\w-]+$', b)
    if (ia and ia.group()) != (ib and ib.group()): print('ID', i, a[-30:], b[-30:])
    for ch, d in (('–', '–'), ('…pe…', '…'), ('?', '?'), ('(', '('), ('{', '[')):
        ca, cb = a.count(ch), b.count(d)
        if ch == '…pe…':
            cb = len(re.findall('…', b)); ca = len(re.findall('…', a.replace('…pe…', '…')))
        if ca != cb and ch != '?': print(ch, i, ca, cb, ia and ia.group())
    if '—' in b or '….' in b or '  ' in b or ' .' in b or ' ,' in b or ',,' in b or '..' in b: print('typo', i, b[:200])
    if re.search(r'\((\d+)\)', a):
        if re.findall(r'\(\d+\)', a) != re.findall(r'\(\d+\)', b): print('nums', i, a, b)
    if a.startswith('#') and re.match('#+', a).group() != (re.match('#+', b) or re.match('', '')).group(): print('head', i)
print('chars', sum(map(len, P)), sum(map(len, V)))
H = [i for i, l in enumerate(P) if l.startswith('#')]
print('headings', len(H), 'unique', len({P[i] for i in H}))
print('unique lines', len(set(P)))
m = collections.defaultdict(set); r = collections.defaultdict(set)
for a, b in zip(P, V): m[a].add(b); r[b].add(a)
print('1->many');
for a, s in m.items():
    if len(s) > 1: print(a, '\n   ', '\n    '.join(s))
print('many->1')
for b, s in r.items():
    if len(s) > 1: print(b, '\n   ', '\n    '.join(s))
