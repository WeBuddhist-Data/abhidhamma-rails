"""English pi-2: place the ↩️ markers so that each piece holds the same CONTENT as its Pāli piece.

The subtitle-markers aligner places cuts by length. This text follows the Pāli line by line and item by item, so the
cuts can follow the meaning: a word-translation table is learned from the text itself (IBM model 1 with a diagonal
prior), and for every segment dynamic programming picks the cuts that keep each English word in the piece whose Pāli
words it renders. Cut rules (never mid-word, never before punctuation, clause ends preferred) are the skill's own.
usage: align_markers_en.py <marked-root.md> <unmarked-translation.md> <out.md>"""
import re, sys, math, collections, json
MARK, MK = ' ↩️', '↩️'
root, src, dst = sys.argv[1:4]
FN = re.compile(r'\[\^[^\]]+\]')
SID = re.compile(r'\s*\^([A-Za-z0-9-]+)\s*$')
INLINE = re.compile(r'^\[variant')
STOP = set('the a an of to and or in on at by for with from as is are that which who its their this these not no nor both either neither into one being'.split())
read = lambda p: open(p, encoding='utf-8').read().split('\n')


def segs(lines):
    infm = False; cur = []
    for i, l in enumerate(lines):
        if i == 0 and l == '---': infm = True; continue
        if infm:
            if l == '---': infm = False
            continue
        if l.startswith('[^') or l.startswith('![[') or not l.strip(): continue
        if l.startswith('#'): cur = []; continue
        cur.append(i); m = SID.search(l)
        if m: yield m.group(1), cur; cur = []


norm = lambda t: re.sub(r'^[^\w…]+|[^\w…]+$', '', FN.sub('', t).lower())


def words(tok):
    """a token may hold several words: hoti…pe…avikkhepo"""
    t = FN.sub('', tok).lower()
    return [w for w in (norm(x) for x in re.split(r'(…pe…)|[-–—/]', t) if x) if w]


P, T = read(root), read(src)
pseg = dict(segs(P)); tseg = dict(segs(T))
assert list(pseg) == list(tseg)
body = lambda L, i: SID.sub('', L[i])

# ------------------------------------------------------------- word table, learned from the parallel lines
pairs = set()
for s in pseg:
    for a, b in zip(pseg[s], tseg[s], strict=True):
        x, y = body(P, a).replace(MARK, ''), body(T, b)
        sx, sy = re.split(r'(?<=[.?–;])\s+', x), re.split(r'(?<=[.?–;])\s+', y)
        for u, v in (zip(sx, sy) if len(sx) == len(sy) else [(x, y)]):
            u = tuple(w for t in u.split(' ') for w in words(t)); v = tuple(w for t in v.split(' ') for w in words(t))
            if u and v and len(u) < 140: pairs.add((u, v))
# the builders' own word lists, so that rare words in the long synonym strings are known one by one
import pathlib
RAILS = pathlib.Path(__file__).resolve().parents[1] / 'rails'; lex = set()
for f in sorted(RAILS.glob('build_*_en.py')):
    lex |= set(re.findall(r'"([^"\n]+)": "([^"\n]+)"', f.read_text('utf-8')))
for f in sorted(RAILS.glob('en-rails-formulas*.md')):
    lex |= {tuple(x) for x in (l.split(' = ', 1) for l in f.read_text('utf-8').split('\n')) if len(x) == 2}
NEW = dict(pihanā='yearning', anunayo='attraction', anurodho='fondness', gedho='greediness', paligedho='intense greediness', maññanā='being conceited',
           maññitattaṃ='the state of being conceited', paṇḍaraṃ='purity', āmakagandho='the smell of raw food', parimaṇḍalaṃ='oval', caturaṃsaṃ='four-sided',
           setughāto='destroying the bridge to it', asārāgo='non-passion', okappanā='firm trust', vevicchaṃ='wanting all kinds of things', bherisaddo='the sound of drums', mudiṅgasaddo='the sound of tabors', saṅkhasaddo='the sound of conches',
           paṇavasaddo='the sound of tom-toms', vātasaddo='the sound of wind', udakasaddo='the sound of water', manussasaddo='the sound of humans',
           uppajjati='arises', uppajjissati='will arise', uppajje='would arise', uppajji='has arisen')
lex = {(u, v) for u, v in lex if u not in NEW and '…' not in u + v and len(u.split()) < 5} | set(NEW.items())
lex = {(tuple(w for t in u.split(' ') for w in words(t)), tuple(w for t in v.split(' ') for w in words(t))) for u, v in lex}
lex = {(u, v) for u, v in lex if u and v}
pairs = sorted(pairs) + sorted(lex) * 6
t = collections.defaultdict(lambda: 1e-3); first = True
for it in range(8):
    c = collections.defaultdict(float); z = collections.defaultdict(float)
    for u, v in pairs:
        n, m = len(u), len(v)
        for j, e in enumerate(v):
            w = [(0.15 if first else t[e, None]) * 0.05] + [t[e, p] * math.exp(-5 * abs(i / n - j / m)) for i, p in enumerate(u)]
            s = sum(w)
            for p, x in zip((None,) + u, w): c[e, p] += x / s; z[p] += x / s
    t = collections.defaultdict(lambda: 1e-6, {k: x / z[k[1]] for k, x in c.items() if x / z[k[1]] > 1e-5}); first = False
print('parallel parts', len(pairs), 'table', len(t))


QUOTES = chr(34) + chr(39) + "”’)"
def btype(tok):
    x = FN.sub('', tok)
    if x.endswith('…'): return 'E'
    if re.search(r'[.?!]["”’\')]*$', x): return 'S'
    if x.rstrip(QUOTES).endswith((";", ":", "ः")): return ";"
    if x.endswith(('–', '—')): return 'D'
    return "," if x.rstrip(QUOTES).endswith(",") else "W"


def cutcost(tok, nxt):
    if not nxt or re.match(r'^[–—…]', nxt) or re.match(r'^[,.;:!?)]', nxt) or re.match(r'^\(?\w\)$', tok): return None
    b = btype(tok)
    return {'S': 0, ';': 1, 'D': 1, 'E': 1, ',': 1.5}.get(b, 40 if FN.sub('', tok).lower() in STOP else 22)


def clauses(toks):
    """for every token of a line: (sentence no., commas so far in it, semicolons so far in it), counted after the token; and the totals per sentence"""
    res = []; sn = cm = sc = 0; tot = []
    for tok in toks:
        b = btype(tok)
        cm += b == ','; sc += b == ';' and not FN.sub('', tok).rstrip(QUOTES).endswith((':', 'ः'))
        res.append((sn, cm, sc))
        if b == 'S': tot.append((cm, sc)); sn += 1; cm = sc = 0
    tot.append((cm, sc))
    return res, tot


out = list(T); cuts = 0; mid = []; free = []
for s in pseg:
    pl = [body(P, i).split(' ') for i in pseg[s]]; pieces = [[]]; info = []   # info: (line, pe's before, ends a line, type)
    pe = 0
    for li, toks in enumerate(pl):
        for k, tok in enumerate(toks):
            if tok == MK:
                last = k == len(toks) - 1
                info.append((li, pe, last, btype(toks[k - 1]))); pieces.append([]); continue
            ws = words(tok); pieces[-1] += ws; pe += ws.count('…pe…')
    k = len(pieces) - 1
    if not k: continue
    tl = [body(T, i).split(' ') for i in tseg[s]]
    E = [(li, j, tok, j == len(x) - 1) for li, x in enumerate(tl) for j, tok in enumerate(x)]
    n = len(E); W = [words(x[2]) for x in E]
    pcl = [clauses([x for x in toks if x != MK]) for toks in pl]; tcl = [clauses(x) for x in tl]
    goal = []                                                # per cut: what its sentence / clause number has to be, where both lines count alike
    for li, toks in enumerate(pl):
        at = -1
        for tok in toks:
            if tok != MK: at += 1; last = tok; continue
            (sn, cm, sc), tot_p, tot_t = pcl[li][0][at], pcl[li][1], tcl[li][1]
            g = None
            if len(tot_p) == len(tot_t):
                a = tot_p[sn]; b = tot_t[sn]
                # which Pāli delimiters correspond to which English ones: the first pair that counts alike
                fp = {'c': lambda v: v[-2], 's': lambda v: v[-1], 'b': lambda v: v[-2] + v[-1]}
                kind = next(((x, y) for x, y in ('bs', 'cs', 'ss', 'bb', 'cc') if fp[x](a) and fp[x](a) == fp[y](b)), None)
                at_end = btype(FN.sub('', last)) in {'c': ',', 's': ';', 'b': ',;'}[kind[0]] if kind else False
                g = (sn, fp[kind[0]]((cm, sc)) if kind else 0, kind, fp[kind[1]] if kind else None, at_end, fp[kind[0]](a) if kind else 0)
            goal.append(g)
    pre = []                                                 # pre[i][j]: how well the first j English tokens fit piece i
    for pc in pieces:
        S = set(pc); a = [0.0]
        for ws in W:
            a.append(a[-1] + sum(max(-5.0, math.log(max([t[w, p] for p in S] or [0]) + 1e-3)) for w in ws))
        pre.append(a)
    peb = []; q = 0
    for ws in W: q += ws.count('…pe…'); peb.append(q)
    vis = [len(FN.sub('', x[2])) for x in E]; tot = sum(vis); acc = []; q = 0
    for x in vis: q += x; acc.append(q / tot)
    pv = [sum(len(w) for w in x) for x in pieces]; pf = []; q = 0
    for x in pv[:-1]: q += x; pf.append(q / sum(pv))
    INF = float('inf')

    def legal(i, j, strict):
        li, jj, tok, eol = E[j]; pli, ppe, plast, pt = info[i]
        if strict and (li != pli or eol != plast): return None
        base = 0 if eol else cutcost(tok, E[j + 1][2])
        if base is None: return None
        g = goal[i]
        if g and li == pli:
            x = tcl[li][0][jj]
            base += 6 * abs(x[0] - g[0])
            if g[2] and x[0] == g[0]:
                w = 25 if g[2][1] == 's' and g[5] >= 3 else 2.5            # semicolons are the surer sign
                base += w * abs(g[3](x) - g[1])
                if g[4] and btype(tok) not in {'c': ',', 's': ';', 'b': ',;'}[g[2][1]]: base += w
        return base + 6 * abs(peb[j] - ppe) - (1.5 if btype(tok) == pt else 0) + 120 * (acc[j] - pf[i]) ** 2

    for strict in (True, False):
        best = [[INF] * n for _ in range(k)]; back = [[-1] * n for _ in range(k)]
        for i in range(k):
            run, arg = (0.0, -1) if i == 0 else (INF, -1)
            for j in range(n - 1):
                if i and best[i - 1][j - 1] < INF and j:
                    v = best[i - 1][j - 1] + pre[i][j]          # previous cut after token j-1; pre[i][j] = tokens before j
                    if v < run: run, arg = v, j - 1
                if run == INF: continue
                c_ = legal(i, j, strict)
                if c_ is None: continue
                best[i][j] = run - pre[i][j + 1] + c_; back[i][j] = arg
        end = [best[k - 1][j] + pre[k][j + 1] - pre[k][n] for j in range(n)]
        j = min(range(n), key=end.__getitem__)
        if end[j] < INF: break
        free.append(s)
    assert end[j] < INF, s
    sel = []
    for i in range(k - 1, -1, -1): sel.append(j); j = back[i][j]
    assert len(sel) == k and sel == sorted(set(sel), reverse=True), (s, sel)
    for j in sel:
        li, jj, tok, eol = E[j]; tl[li][jj] += MARK; cuts += 1
        if not eol and btype(tok) == 'W': mid.append(s)
    for x, i in zip(tl, tseg[s]):
        m = SID.search(T[i]); out[i] = ' '.join(x) + (T[i][m.start():] if m else '')
# cuts set by hand: the words each piece ends with (all pieces but the last)
HAND = {}
for s, ends in HAND.items():
    i, = tseg[s]; m = SID.search(T[i]); x = T[i][:m.start()]; at = 0; new = ''
    assert len(ends) == out[i].count(MK), s
    for e in ends:
        k = x.index(e, at) + len(e); new += x[at:k] + MARK; at = k
    out[i] = new + x[at:] + T[i][m.start():]
res = '\n'.join(out)
assert res.replace(MARK, '') == '\n'.join(T)
open(dst, 'w', encoding='utf-8', newline='\n').write(res)
print(json.dumps(dict(markers=cuts, mid_phrase=len(mid), not_line_bound=free[:20]), ensure_ascii=False))
