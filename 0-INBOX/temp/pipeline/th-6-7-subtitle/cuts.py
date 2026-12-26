"""From parts/sent.json: give every stretch of Thai its Pali subtitle piece, cutting inside long sentences at a space
where the Pali cuts. usage (repo root): python -I -X utf8 -B .../cuts.py  -> parts/output.json (th-4 output format)"""
import json, math, re, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import blocks, strip, PALI, PSUB, TH, BOOK, OUT  # noqa: E402
from sent import plain, skp, skt, gr, lenp, lent, clean  # noqa: E402
H = Path(__file__).parent
al = json.loads((OUT / "sent.json").read_text(encoding="utf-8"))
for x in al: x["p"] = [[u[0], t, i] for u in x["p"] for i, t in u[1]]
TX = {i: plain(t) for i, t in blocks(TH).items() if not t.startswith("#")}
allt = "\n".join(TX.values())
nos = lambda s: re.sub(r"\s+", "", s)

# --- word lexicon learned from the matched sentences: Pali stem -> Thai 4-grams
stem = lambda w: re.sub(r"(ñca|pi|ti|nti|ssa|ānaṃ|assa|ena|aṃ|ṃ|ā|o|e|i|a|ī|u|ū)$", "", w.lower())[:7]
STOP = set()
def stems(t): return [s for s in (stem(w) for w in re.findall(r"[A-Za-zāīūṭḍṇñṅṃḷ]+", t)) if len(s) >= 2]
g4 = lambda t: {t[i:i + 4] for i in range(len(t) - 3)}
fp, ft, co, n = Counter(), Counter(), defaultdict(Counter), 0
for x in al:
    if not (x["p"] and x["t"]) or x["p"][0][0] != "S" or x["s"] < 0 or len(x["p"]) > 9: continue
    a = set(stems(" ".join(u[1] for u in x["p"]))); b = g4(nos(" ".join(u[1] for u in x["t"])))
    n += 1; ft.update(b)
    for w in a: fp[w] += 1; co[w].update(b)
LEX = {}
for w, c in co.items():
    if fp[w] < 2: continue
    q = []
    for g, k in c.items():
        if k < 2: continue
        q.append((2 * k / (fp[w] + ft[g]) , g))
    q.sort(reverse=True)
    if q and q[0][0] >= 0.35: LEX[w] = [(g, d) for d, g in q[:6] if d >= 0.6 * q[0][0]]
idf = {w: math.log(1 + n / fp[w]) for w in fp}
print("lexicon", len(LEX), {w: [g for g, _ in LEX[w][:3]] for w in ("arah", "puggal", "atīt", "bhagavat", "vattabb", "bhikkhav") if w in LEX})

# --- how good a cut is at a space: is the same place written without the space elsewhere?
flat = re.sub(r"[ \n]+", " ", allt)
joined = Counter(); spaced = Counter()
for m in re.finditer(r"(?=([ก-๙]{6}))", flat): joined[m.group(1)] += 1
for m in re.finditer(r"([ก-๙]{3}) ([ก-๙]{3})", flat): spaced[m.group(1) + m.group(2)] += 1
START = re.compile(r"(ว่า|แต่|และ|ก็|ที่|ซึ่ง|ด้วย|โดย|เพราะ|ดูกร|พระ|สภาวะ|เป็น|มี|ย่อม|ไม่|เมื่อ|เพื่อ|จึง|ใน|แม้|บุคคล|ท่าน|ข้าพเจ้า|นี้|อัน|ภิกษุ|หาก|ถ้า|เหล่า|เขา|เธอ|ผู้|ทั้ง|ความ|การ|ดังนี้|อนึ่ง|ส่วน|คือ|พึง|จัก)")
BADEND = re.compile(r"(การ|ความ|ที่|ซึ่ง|อัน|และ|หรือ|แต่|ว่าไม่|ไม่|เป็น|มี|โดย|ด้วย|ใน|แห่ง|ของ|ผู้|พระ|เพราะ|ก็|ได้แก่|ทั้ง|จะ|จัก|พึง|ย่อม|นั้นๆ และ|ให้|จาก|แก่|เมื่อ|คำ|เหล่า|ชื่อ|อย่าง|สิ่ง|มิ|หา|คือ|ด้วย\s?เหตุ\s?นั้น)$")
def bq(t, k):
    """t[:k] ends with whitespace; bonus of a cut there"""
    a = t[:k]; b = t[k:]
    ws = re.search(r"\s+$", a).group(0); l = a.rstrip(); 
    if re.search(r"(^|\s)(\[[๐-๙]+\]|ส\.|ป\.|สก\.|ปร\.|สกวาที|ปรวาที)$", l): return -9
    if "\n" in ws: return 0.9
    if re.search(r"(ฯลฯ|[,;:.?”\"])$", l): return 0.7
    v = 0.0
    key = l[-3:] + b[:3]
    if len(key) == 6: v -= min(1.3, 0.45 * math.log((joined[key] + 1) / (spaced[key] + 1) + 1)) if joined[key] else -0.1
    if BADEND.search(l): v -= 0.9
    if START.match(b): v += 0.35
    if len(ws) > 1: v += 0.3
    if re.match(r"หรือ\s*\??|(นะ|น่ะ)\s?สิ|ได้\s?หรือ|ฯล\s?ฯ|นั้น|นี้|ๆ|\?", b): v -= 1.5
    if not re.match(r"[ก-ฮเแโใไ\[(\"“‘]", b): v -= 2
    if re.search(r"(ฯ|ๆ)$", l): v += 0.2
    if b.startswith("ฯลฯ") or b.startswith("ฯ"): v -= 0.9
    return v

W = lambda w: r"\s?".join(w)  # a space of the PDF may stand inside a word
if BOOK == "6":
    ANCH = [(r"[Nn]o ca\b", W("แต่")), (r"vā pana", W("หรือว่า")), (r"…[Pp]e…", W("ฯลฯ")), (r"\?", r"หรือ\s?\??(?!ว่า)"), (r"[Aa]vases", W("เหลือ")), (r"[Ii]taresaṃ|[Ii]tare", W("นอกนี้"))]
    OPEN = [(r"\W*[Nn]o ca\b", W("แต่")), (r"\W*(?:\(Kha\)\s*)?\w+ (?:yattha )?vā pana", W("หรือว่า")), (r"\W*[Aa]vases", r"\S*" + W("ที่เหลือ"))]
else:
    ANCH = [(r"…[Pp]e…", W("ฯลฯ")), (r"paccayena paccayo", W("เป็นปัจจัย")), (r"uppajjati?", W("เกิดขึ้น")), (r"\w+aṃ paṭicca", W("อาศัย")), (r"[Pp]aṭisandhikkhaṇe", W("ปฏิสนธิขณะ")), (r"asaññasattānaṃ", W("อสัญญสัตว์"))]
    OPEN = [(r"\W*[Pp]aṭisandhikkhaṇe", W("ในปฏิสนธิขณะ")), (r"\W*[Aa]saññasattānaṃ", W("สำหรับพวกอสัญญ")), (r"\W*[Aa]hetukapaṭisandhi", W("ในอเหตุกปฏิสนธิ"))]

def split_group(segs, t):
    """segs: Pali texts of the pieces (in order); t: Thai text. -> list of cut offsets (len(segs)-1) and a score"""
    K = len(segs); pos = [0] + [m.end() for m in re.finditer(r"\s+", t) if 0 < m.end() < len(t)] + [len(t)]
    if len(pos) - 1 < K: return None, 0
    raw = nos(t); acc = []; c = 0; j = 0
    # offsets in the no-space text
    idx = {}; c = 0
    for q, ch in enumerate(t):
        idx[q] = c; c += not ch.isspace()
    idx[len(t)] = c
    np_ = [idx[p] for p in pos]; tot = c
    sl = [lenp(s) + 3 for s in segs]; r = tot / sum(sl)
    gt = [gr(skt(t[a:b])) for a, b in zip(pos, pos[1:])]
    N = len(pos) - 1
    # stem hits: prefix counts over positions
    sw = [Counter(stems(s)) for s in segs]; words = set().union(*sw); hit = {}
    allc = Counter(); [allc.update(x) for x in sw]
    for w in words:
        if w in LEX:
            h = [0] * (tot + 1); any_ = 0
            hs = defaultdict(float)
            for g, d in LEX[w]:
                p = raw.find(g)
                while p >= 0: hs[p] += d; p = raw.find(g, p + 1)
            z = sum(d for _, d in LEX[w])
            pre = [0.0]
            for q in range(tot): pre.append(pre[-1] + hs.get(q, 0) / z)
            if pre[-1] > 0.3: hit[w] = pre
    skel = [gr(skp(s)) for s in segs]
    anch = []
    for pr, tr in ANCH:
        cp = [len(re.findall(pr, s)) for s in segs]
        if not sum(cp): continue
        st_ = {idx[m.start()] for m in re.finditer(tr, t)}
        if len(st_) != sum(cp): continue
        pre = [0]
        for q in range(tot): pre.append(pre[-1] + (q in st_))
        anch.append((cp, pre))
    pre_g = [Counter()]; 
    def seg(k, a, b):
        L = np_[b] - np_[a]
        if L <= 0: return -9
        v = -1.6 * abs(math.log((L + 12) / (sl[k] * r + 12))) ** 1.2
        s = z = 0
        for w, c in sw[k].items():
            if w in hit:
                # density: share of this word's hits that falls here against the share the Pali puts here
                sh = (hit[w][np_[b]] - hit[w][np_[a]]) / hit[w][-1]; want = c / allc[w]
                iw = idf.get(w, 1); s += iw * (1 - min(1, abs(sh - want) / want)); z += iw
        for w in hit:
            if w not in sw[k]:
                sh = (hit[w][np_[b]] - hit[w][np_[a]]) / hit[w][-1]
                s -= 0.5 * idf.get(w, 1) * sh; 
        v += 2.2 * s / (z + 4)
        for cp, pre in anch: v -= 1.1 * abs(cp[k] - (pre[np_[b]] - pre[np_[a]]))
        g = Counter()
        for q in range(a, b): g.update(gt[q])
        num = sum(min(c, g[x]) for x, c in skel[k].items() if x in g); v += 1.2 * num / (math.sqrt(sum(skel[k].values()) * sum(g.values())) or 1)
        return v
    b_ = [0] + [bq(t, p) for p in pos[1:-1]] + [0]
    nxt = [next((re.compile(tr) for pr, tr in OPEN if re.match(pr, s)), None) for s in segs[1:]] + [None]
    says = [bool(re.match(r"คือ|ได้แก่", t[p:])) for p in pos]; dash = [s.rstrip().endswith("–") for s in segs]
    best = [{0: 0.0}]; back = []
    cum = 0
    for k in range(K):
        cum += sl[k]; nb = {}; bk = {}
        tgt = cum * r; w = max(110, 0.10 * tot + 0.9 * max(sl) * r)
        ends = [N] if k == K - 1 else [e for e in range(k + 1, N - (K - k - 1) + 1) if abs(np_[e] - tgt) <= w]
        for e in ends:
            bv = None
            for a, v0 in best[-1].items():
                if a >= e or np_[e] - np_[a] > 3.2 * sl[k] * r + 60: continue
                v = v0 + seg(k, a, e) + b_[e] + (1.0 if dash[k] and says[e] else 0) + (1.2 if nxt[k] and nxt[k].match(t, pos[e]) else 0)
                if bv is None or v > bv: bv = v; bk[e] = a
            if bv is not None: nb[e] = bv
        if not nb: return None, 0
        best.append(nb); back.append(bk)
    e = N; cuts = []
    for k in range(K - 1, 0, -1): e = back[k][e]; cuts.append(pos[e])
    return cuts[::-1], best[-1][N] / K

# by hand: (block, words the stretch starts with, which occurrence, Pali piece); "" = until here only
HAND = json.loads((H / "hand.json").read_text(encoding="utf-8")) if (H / "hand.json").exists() else []

def work(job):
    return split_group(*job)

def main():
    from multiprocessing import Pool
    spans = []  # [block, start, end, [piece...], conf, group index]
    jobs, where = [], []
    order = [i for i, t in blocks(PSUB).items() if not t.startswith("#")]; pos = {i: k for k, i in enumerate(order)}
    pend = []
    for gi, x in enumerate(al):
        if not x["t"]: continue
        # consecutive Thai units of one block form one stretch
        st = []
        for u in x["t"]:
            if st and st[-1][0] == u[2]: st[-1][2] = u[4]
            else: st.append([u[2], u[3], u[4]])
        if not x["p"]: 
            for b, a, e in st: spans.append([b, a, e, None, x["t"][0][0], gi])
            continue
        segs = []
        for u in x["p"]:
            if segs and segs[-1][0] == u[2]: segs[-1][1] += " " + u[1]
            else: segs.append([u[2], u[1]])
        # a piece that holds only the first or last word of a sentence gets no Thai of that sentence
        while len(segs) > 1 and lenp(segs[0][1]) <= 9 and x["p"][0][0] == "S": segs.pop(0)
        while len(segs) > 1 and lenp(segs[-1][1]) <= 6: segs.pop()
        if len(segs) == 1:
            for b, a, e in st: spans.append([b, a, e, segs[0][0], 9, gi])
        elif len(st) == 1:
            b, a, e = st[0]; jobs.append(([s for _, s in segs], TX[b][a:e])); where.append((len(spans), [s for s, _ in segs])); spans.append([b, a, e, "JOB", 0, gi])
        else:  # crosses a Thai block: whole units, by length
            print("group over two Thai blocks", gi, [s for s, _ in segs], st); 
            for q, (b, a, e) in enumerate(st): spans.append([b, a, e, segs[min(q, len(segs) - 1)][0], -9, gi])
    print("long groups", len(jobs), "cuts inside", sum(len(j[0]) - 1 for j in jobs))
    with Pool(8) as p: res = p.map(work, jobs, chunksize=25)
    rep = {}
    for (k, ids), (c, s), (_, t) in zip(where, res, jobs): rep[k] = (ids, c, s, t)
    out = []; fail = []
    for k, sp in enumerate(spans):
        if k not in rep: out.append(sp); continue
        ids, c, s, t = rep[k]; b, a, e, _, _, gi = sp
        if c is None: fail.append((ids, t[:80])); out.append([b, a, e, ids[0], -8, gi]); continue
        z = [0] + c + [len(t)]
        for i, (q, w) in zip(ids, zip(z, z[1:])): out.append([b, a + q, a + w, i, round(s, 2), gi])
    print("could not cut", len(fail), fail[:12])
    # stretches placed by hand: from each start to the next start (or the end mark "-") of the same block
    for b in dict.fromkeys(h[0] for h in HAND):
        t = TX[b]; pts = []
        for _, w, k, pid in (h for h in HAND if h[0] == b):
            q = -1
            for _ in range(k): q = t.index(w, q + 1)
            pts.append((q, pid))
        assert pts == sorted(pts, key=lambda x: x[0]), b
        lo, hi = pts[0][0], len(t) if pts[-1][1] != "-" else pts[-1][0]
        k0 = next(k for k, o in enumerate(out) if o[0] == b); keep = [o for o in out if o[0] == b]; out = [o for o in out if o[0] != b]
        new = []
        for o in keep:
            if o[1] < lo: new.append([b, o[1], min(o[2], lo), *o[3:]])
        for (q, pid), z in zip(pts, [p[0] for p in pts[1:]] + [len(t)]):
            if pid != "-": new.append([b, q, z, pid, 8, "x"])
        for o in keep:
            if hi < len(t) and o[2] > hi: new.append([b, max(o[1], hi), o[2], *o[3:]])
        out[k0:k0] = new
    # Thai questions with no Pali of their own: their own piece, linked to the Pali piece before
    for k, sp in enumerate(out):
        if sp[3] is None and sp[4] == "S" and sp[2] - sp[1] > 25 and not re.search(r"จบ[\s.]*$", TX[sp[0]][sp[1]:sp[2]]): sp[5] = "x"
    # unmatched Thai: headings to the next stretch in the block, the rest to the one before
    FIX = None
    if BOOK == "2":  # every Pali block has its fixed Thai start: unmatched Thai stays inside its own Pali block
        import bisect; A2 = json.loads((OUT / "anchors.json").read_text(encoding="utf-8"))["at"]; rk = {b: n for n, b in enumerate(TX)}; ky = [(rk[b], o) for b, o in A2.values()]; vl = list(A2); fst = {}
        for i in order: fst.setdefault(re.sub(r"(?<=\d)[a-z]+$", "", i), i)
        FIX = lambda sp: vl[max(0, bisect.bisect_right(ky, (rk[sp[0]], sp[1] + 1)) - 1)]; base = lambda i: re.sub(r"(?<=\d)[a-z]+$", "", i)
        for k, sp in enumerate(out):
            if sp[3] is None:
                w = FIX(sp); nx = next((o for o in out[k + 1:k + 60] if o[3] is not None), None); pv = next((o for o in reversed(out[max(0, k - 60):k]) if o[3] is not None), None)
                nx = nx if nx and base(nx[3]) == w else None; pv = pv if pv and base(pv[3]) == w else None
                sp[3] = (nx if nx and (sp[4] == "B" or not pv) else pv or nx or [0, 0, 0, fst[w]])[3]; sp[4] = -5
            elif base(sp[3]) != FIX(sp): print("NOT ITS BLOCK", sp, FIX(sp))
    for k, sp in enumerate(out):
        if sp[3] is None:
            nx = next((o for o in out[k + 1:] if o[3] is not None), None); pv = next((o for o in reversed(out[:k]) if o[3] is not None), None)
            fwd = nx is not None and nx[0] == sp[0] and (sp[4] == "B" or pv is None or pv[0] != sp[0])
            sp[3] = (nx if fwd else pv)[3] if (nx or pv) else None; sp[4] = -5
    by = defaultdict(list)
    for sp in out:
        L = by[sp[0]]
        if L and L[-1][3] == sp[3] and (sp[5] != "x" or sp[2] - sp[1] < 12): L[-1][2] = sp[2]; L[-1][4] = min(L[-1][4], sp[4])
        else: L.append(list(sp))
    seen = set(); last = -1; res_ = []; back_ = 0
    for b, t in TX.items():
        L = by[b]; assert L, b
        L[0][1] = 0; L[-1][2] = len(t)
        for p_, q_ in zip(L, L[1:]): p_[2] = q_[1]
        res_.append({"id": b, "pieces": [{"text": t[a:e].strip(), "pali": [i], "s": s} for _, a, e, i, s, _ in L]})
        for x in L:
            if pos[x[3]] < last: back_ += 1
            last = max(last, pos[x[3]]); seen.add(x[3])
    print("Thai pieces", sum(len(b["pieces"]) for b in res_), "links backwards", back_, "Pali pieces without Thai", len(set(order) - seen))
    (OUT / "output.json").write_text(json.dumps({"blocks": res_, "unlinked": [i for i in order if i not in seen]}, ensure_ascii=False, indent=0), encoding="utf-8")
if __name__ == "__main__": main()
