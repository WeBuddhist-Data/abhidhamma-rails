"""After align_markers_en.py: moves a cut to a neighbouring clause end when that puts more words into the piece that holds their Pāli.
A word list item cut one place too early or late is the usual case. Only the place of ' ↩️' changes.
usage: refine_markers_en.py <marked-root.md> <marked-translation.md> <out.md> [report]"""
import collections, pathlib, re, sys
MARK, MK = ' ↩️', '↩️'
R = pathlib.Path(__file__).resolve().parents[5]
root, src, dst = sys.argv[1:4]
SID = re.compile(r'\s*\^([A-Za-z0-9-]+)\s*$')
FN = re.compile(r'\[\^[^\]]+\]')
MAXMOVE = 75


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
        if m: yield m[1], cur; cur = []


wl = lambda s: re.findall(r"[^\W\d_]+", FN.sub('', s).lower())
inv = collections.defaultdict(set)
for l in (R / 'AI_translation/english/pi-7-pali-english-termbase-plain.md').read_text('utf-8').splitlines():
    m = re.match(r'([^:{]+): \{(.*)\}$', l)
    if not m or ' ' in m[1]: continue
    v = {s.rsplit(': ', 1)[-1].lower() for s in m[2].split('; ')}
    if len(v) == 1 and len(next(iter(v))) > 3: inv[next(iter(v))].add(m[1].lower())
inv = {tuple(wl(k)): v for k, v in inv.items()}
P = open(root, encoding='utf-8').read().replace('\r', '').split('\n')
T = open(src, encoding='utf-8').read().split('\n')
pseg, tseg = dict(segs(P)), dict(segs(T))
assert list(pseg) == list(tseg)
strip = lambda l: SID.sub('', l)


def cnt(hay, nd):
    n = len(nd); return sum(tuple(hay[i:i + n]) == nd for i in range(len(hay) - n + 1))


def pieces(text): return text.split(MK)


def score(pw, ew, vals):
    return sum(max(0, sum(w in ps for w in p) - cnt(e, nd)) for nd, ps in vals for p, e in zip(pw, ew))


out = list(T); tot0 = tot1 = checked = moved = 0; rep = []
for s in pseg:
    pt = '\n'.join(strip(P[i]) for i in pseg[s]); tt = '\n'.join(strip(T[i]) for i in tseg[s])
    if MK not in pt: continue
    pw = [wl(x) for x in pieces(pt)]; allp = {w for x in pw for w in x}
    ew = [wl(x) for x in pieces(tt)]; flat = [w for x in ew for w in x]
    vals = [(nd, ps) for nd, ps in inv.items() if ps & allp and sum(w in ps for x in pw for w in x) == cnt(flat, nd)]
    checked += sum(sum(w in ps for x in pw for w in x) for nd, ps in vals)
    base = score(pw, ew, vals); tot0 += base
    pl = [len(x) for x in pieces(pt)]
    def off(x, pl=pl):
        e = [len(y) for y in pieces(FN.sub('', x))]
        return max(abs(u / sum(pl) - v / sum(e)) for u, v in zip(pl, e))
    while base:
        cuts = [m.start() for m in re.finditer(re.escape(MARK), tt)]; best = None
        for c in cuts:
            if tt[c + len(MARK):c + len(MARK) + 1] == '\n': continue          # a cut at the end of a line stays
            lo = max([tt.rfind('\n', 0, c) + 1] + [x + len(MARK) for x in cuts if x < c]); hi = min([len(tt)] + [x for x in [tt.find('\n', c)] + cuts if x > c])
            rest = tt[:c] + tt[c + len(MARK):]
            for m in re.finditer(r'(?<=[,;:.?–…"])(?= )', rest[:hi - len(MARK)] if hi < len(tt) else rest):
                p = m.start()
                if p == c or p < lo + 12 or p > hi - len(MARK) - 12 or abs(p - c) > MAXMOVE: continue
                if re.match(r' [–…]', rest[p:p + 2]) or re.match(r' \[', rest[p:p + 2]): continue
                n = rest[:p] + MARK + rest[p:]
                # a piece may not get much further from the length of its Pāli piece
                if off(n) > off(tt) + 0.045: continue
                v = score(pw, [wl(x) for x in pieces(n)], vals)
                if v < base and (best is None or (v, abs(p - c)) < best[:2]): best = (v, abs(p - c), n, rest[min(p, c):max(p, c)], p > c)
        if not best: break
        base, _, tt, chunk, later = best; moved += 1
        rep.append(f'{s}: {"later" if later else "earlier"} by {chunk.strip()!r}')
    tot1 += base
    for i, x in zip(tseg[s], tt.split('\n'), strict=True):
        m = SID.search(T[i]); out[i] = x + (T[i][m.start():] if m else '')
res = '\n'.join(out)
assert res.replace(MARK, '') == '\n'.join(T).replace(MARK, ''), 'the text changed'
assert res.count(MK) == '\n'.join(T).count(MK)
open(dst, 'w', encoding='utf-8', newline='\n').write(res)
print(f'words checked {checked}, outside their piece: before {tot0} ({tot0 / checked:.1%}), after {tot1} ({tot1 / checked:.1%}); cuts moved {moved}')
if len(sys.argv) > 4: open(sys.argv[4], 'w', encoding='utf-8', newline='\n').write('\n'.join(rep) + '\n')
