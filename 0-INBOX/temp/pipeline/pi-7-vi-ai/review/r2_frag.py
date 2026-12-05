import sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r2_tpl import *
CATS[2] = [('anupādinnaanupādāniy', 'không do nghiệp tạo ra và không phải là đối tượng của sự bám víu'), ('anupādinnupādāniy', 'không do nghiệp tạo ra nhưng là đối tượng của sự bám víu'), ('upādinnupādāniy', 'do nghiệp tạo ra và là đối tượng của sự bám víu')]
CATS[3] = [('asaṃkiliṭṭhaasaṃkilesik', 'không bị phiền não làm vẩn đục và không phải là đối tượng của phiền não'), ('asaṃkiliṭṭhasaṃkilesik', 'không bị phiền não làm vẩn đục nhưng là đối tượng của phiền não'), ('saṃkiliṭṭhasaṃkilesik', 'bị phiền não làm vẩn đục và là đối tượng của phiền não')]
CK = sorted(CONDV, key=lambda k: -len(CONDV[k]))
PK = sorted(PAC, key=lambda k: -len(k))
VLOC = sorted(CONDV.values(), key=lambda s: -len(s))


def norm(pf, vf, n):
    cats = CATS[n]
    p = pf
    # conditions
    def cp(m):
        s = PAC[m.group(0).lower()]
        neg = s.startswith('không')
        c = s.split('điều kiện ')[1]
        return ('⟦N' if neg else '⟦') + c + '⟧'
    p = re.sub(r'\b(' + '|'.join(PK) + r')\b', cp, p, flags=re.I)

    def cq(m):
        s = m.group(0).lower().replace('paccayena', 'paccayā')
        if s in PAC:
            return '⟪' + PAC[s].split('điều kiện ')[1] + '⟫'
        return m.group(0)
    p = re.sub(r'\b\w+paccayena\b', cq, p, flags=re.I)
    v = vf
    v = re.sub(r'bằng điều kiện (' + '|'.join(VLOC) + r')', lambda m: '⟪' + m.group(1) + '⟫', v, flags=re.I)
    v = re.sub(r'(không )?do điều kiện (' + '|'.join(VLOC) + r')', lambda m: ('⟦N' if m.group(1) else '⟦') + m.group(2) + '⟧', v, flags=re.I)
    for k, (a, b) in enumerate(cats):
        tag = 'QRSTU'[k] + '~'
        if k + 1 and a == 'nevavipākanavipākadhamm':
            tag = 'Q~'
        if n == 1:
            tag = {'nevavipākanavipākadhammadhamm': 'Q~', 'nevavipākanavipākadhamm': 'Q~', 'vipākadhammadhamm': 'R~', 'vipāk': 'S~'}[a]
            if a == 'nevavipākanavipākadhammadhamm':
                p = re.sub(a, 'Q~dhamm', p, flags=re.I); continue
        if a == 'vipāk':
            p = re.sub(r'\bvipāk(?=(aṃ|o|ā|e|assa|ānaṃ|añca|ehi|esu)\b)', tag, p, flags=re.I)
            p = re.sub(r'S~ānaṃ\b', 'S~ānaṃ', p)
        else:
            p = re.sub(a, tag, p, flags=re.I)
    for k, (a, b) in enumerate(cats):
        tag = 'QRSTU'[k] + '~'
        if n == 1:
            tag = {'nevavipākanavipākadhammadhamm': 'Q~', 'nevavipākanavipākadhamm': 'Q~', 'vipākadhammadhamm': 'R~', 'vipāk': 'S~'}[a]
        v = re.sub(b, tag, v, flags=re.I)
    # canonical renaming by order in Pali
    for pat, names in ((r'[QRSTU]~', 'ABCDE'), (r'⟦N?[^⟧]+⟧|⟪[^⟫]+⟫', None)):
        order = []
        for m in re.findall(pat, p):
            if m not in order:
                order.append(m)
        for j, m in enumerate(order):
            if names:
                new = names[j] + '°'
            else:
                new = ('N' if m.startswith('⟦N') else '') + ('K' if m[0] == '⟦' else 'E') + str(j + 1)
            p = p.replace(m, new); v = v.replace(m, new)
    return p, v


def split(s):
    s = re.sub(r'\s*…\s*pe\s*…', ' …', s)
    s = re.sub(r'…\.', '…', s)
    parts = re.split(r'\s*(?:(?<=[.;?])\s+|–|\s(?=\(\d+\)))\s*', s)
    return [x.strip(' .;') for x in parts if x.strip(' .;')]


if __name__ == '__main__':
    T = collections.OrderedDict()
    bad = 0
    sel = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else range(5)
    start = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    end = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
    for n, ch in enumerate(CH):
        p, v = load(P, ch), load(V, ch)
        pos = 0
        for i, ((a, b), (c, d)) in enumerate(zip(p, v)):
            if b.startswith('#'):
                continue
            rc = render_counts(b)
            if rc and rc.lower() == d.lower().strip():
                continue
            x, y = split(b), split(d)
            if len(x) != len(y):
                bad += 1
                x, y = [b], [d]
                print('SPLIT', ch, i) if len(sys.argv) > 4 else 0
            for q, r in zip(x, y):
                if n in (0, 1, 2, 3, 4):
                    s, t = norm(q, r, n)
                    key = (s.lower(), t.lower())
                    T.setdefault(key[0], collections.OrderedDict()).setdefault(key[1], []).append((n, i))
    print('bad split', bad, 'uniq P', len(T), 'uniq pairs', sum(len(x) for x in T.values()))
    if len(sys.argv) > 2 and sys.argv[2] == 'incons':
        pass
    mode = sys.argv[4] if len(sys.argv) > 4 else 'all'
    k = 0
    for s, c in T.items():
        locs = [l for ll in c.values() for l in ll]
        if mode == 'incons':
            if len(c) > 1:
                print('P', s)
                for t, l in c.items():
                    print('   V', t, len(l), l[:6])
            continue
        if not (locs[0][0] in sel):
            continue
        k += 1
        if not (start <= k < end):
            continue
        print(f'{locs[0][0]}/{locs[0][1]} x{len(locs)} {s}')
        for t, l in c.items():
            print('   = ' + t)
