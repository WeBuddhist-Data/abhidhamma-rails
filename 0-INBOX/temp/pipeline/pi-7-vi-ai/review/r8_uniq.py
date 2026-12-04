import re, sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r8_show import pi, vi
def ids():
    out = [None]*len(pi); cur = None
    for i in range(len(pi)-1, -1, -1):
        m = re.search(r'\^([\w-]+)$', pi[i])
        if m: cur = m.group(1)
        out[i] = cur
    return out
ID = ids()
def strip(l):
    return re.sub(r'\s*\^[\w-]+$', '', l)
def split(l):
    l = re.sub(r'\s*…pe…\s*', '… ', l)
    l = re.sub(r'\{[^}]*\}|\[[^\]]*\]', lambda m: m.group().replace('.', '·').replace(',', '¸'), l)
    return [x for x in re.split(r'(?<=[.;?–…])\s*', l) if x.strip(' .')]
if __name__ == '__main__':
    mode = sys.argv[1]; a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; b = int(sys.argv[3]) if len(sys.argv) > 3 else 99999
    if mode == 'head':
        d = collections.OrderedDict()
        for i in range(len(pi)):
            if pi[i].startswith('#'): d.setdefault((strip(pi[i]), strip(vi[i])), []).append(ID[i])
        for (p, v), s in d.items(): print(p, '|', v, '|', len(s), s[0])
    if mode == 'mis':
        for i in range(len(pi)):
            x, y = split(strip(pi[i])), split(strip(vi[i]))
            if len(x) != len(y): print(ID[i], len(x), len(y)); print('  ', x, '\n  ', y)
    if mode == 'cl':
        d = collections.OrderedDict()
        mis = 0
        for i in range(len(pi)):
            if pi[i].startswith('#'): continue
            x, y = split(strip(pi[i])), split(strip(vi[i]))
            if len(x) != len(y): mis += 1; x, y = [strip(pi[i])], [strip(vi[i])]
            for p, v in zip(x, y):
                p = re.sub(r'\(\d+\)\.?\s*', '', p).strip(); v = re.sub(r'\(\d+\)\.?\s*', '', v).strip()
                d.setdefault(p, collections.OrderedDict()).setdefault(v, []).append(ID[i])
        k = list(d.items())
        print('unique clauses', len(k), 'mis lines', mis, 'chars', sum(len(p)+sum(len(v) for v in s) for p, s in k))
        for n, (p, s) in enumerate(k[a:b], a):
            f = list(s.values())
            print(n, f[0][0], 'x%d' % sum(map(len, f)), '\n P', p)
            for v, idl in s.items(): print(' V', v, ('' if len(s) == 1 else idl[:6]))
