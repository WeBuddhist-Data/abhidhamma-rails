"""Independent check of a marked translation (subtitle-markers skill, step 3). Fails unless: removing every ' ↩️'
gives the original byte for byte; each unit has (covered Pāḷi pieces − 1) markers, or 0; every marker follows a
word at a space or line end; no marker outside unit text. usage: python3 -I verify.py <marked-root.md> <original.md> <marked.md>"""
import re, sys, json
MARK = ' ↩️'; MK = '↩️'
SID = re.compile(r'\s*\^([A-Za-z0-9-]+)\s*$')
EMB = re.compile(r'^!\[\[([^#\]]+)#\^([A-Za-z0-9-]+)\]\]\s*$')

def units(lines):
    """yield (id, [line idx], [embedded ids]) for content blocks"""
    infm = False; cur = []; emb = []
    for i, l in enumerate(lines):
        if i == 0 and l == '---': infm = True; continue
        if infm:
            if l == '---': infm = False
            continue
        m = EMB.match(l)
        if m: emb.append(m.group(2)); continue
        if l.startswith('[^') or l.startswith('![[') or not l.strip(): continue
        if l.startswith('#'): cur = []; emb = []; continue
        cur.append(i)
        m = SID.search(l)
        if m: yield m.group(1), cur, emb; cur = []; emb = []

pi, orig, out = sys.argv[1:4]
P = open(pi, encoding='utf-8').read().split('\n')
pieces = {}
for s, ix, _ in units(P):
    pieces[s] = sum(P[i].count(MK) for i in ix) + 1
O = open(orig, encoding='utf-8').read()
R = open(out, encoding='utf-8').read()
res = {'roundtrip': R.replace(MARK, '') == O}
# markers only at existing spaces / line ends; not inside word; not doubled
bad_pos = []
for m in re.finditer(re.escape(MARK), R):
    a, b = m.start(), m.end()
    before = R[a-1] if a else '\n'
    after = R[b] if b < len(R) else '\n'
    if before in ' \n' or after not in ' \n':
        bad_pos.append(R[max(0, a-20):b+20])
res['bad_positions'] = len(bad_pos)
# marker in non-unit lines
RL = R.split('\n'); OL = O.split('\n')
unit_lines = set()
cnt_ok = cnt_short = cnt_bad = 0; badu = []; shortu = []; split = 0; nunits = 0
for s, ix, emb in units(RL):
    nunits += 1
    unit_lines.update(ix)
    cover = emb if emb else [s]
    req = sum(pieces.get(c, 1) - 1 for c in cover) + (len([c for c in cover if c in pieces]) - 1 if cover else 0)
    req = max(req, 0)
    have = sum(RL[i].count(MK) for i in ix)
    # also: marker must not sit right before the ^id tail
    if have == req:
        cnt_ok += 1
        if req > 0: split += 1
    elif have == 0:
        cnt_short += 1; shortu.append((s, req))
    else:
        cnt_bad += 1; badu.append((s, req, have))
stray = [i for i, l in enumerate(RL) if MK in l and i not in unit_lines]
endmark = [s for s, ix, _ in units(RL) if re.search(re.escape(MARK) + r'\s*\^[A-Za-z0-9-]+\s*$', RL[ix[-1]])]
res.update(units=nunits, split=split, markers=R.count(MK), zero_req_or_ok=cnt_ok, short=cnt_short,
           wrong_count=cnt_bad, stray_lines=len(stray), marker_before_id=len(endmark),
           bad_examples=bad_pos[:3], wrong_examples=badu[:5], short_ids=[x[0] for x in shortu if x[1] > 0])
print(json.dumps(res, ensure_ascii=False))
