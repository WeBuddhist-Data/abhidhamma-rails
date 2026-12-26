"""Sentence-level alignment of th-5 with the Pali subtitle pieces (monotone DP per chunk between shared headings).
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/th-5-subtitle/sent.py   -> parts/sent.json"""
import json, math, re, sys, bisect
from collections import Counter
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import blocks, strip, PALI, PSUB, TH  # noqa: E402
H = Path(__file__).parent
clean = lambda s: re.sub(r"\[\^\w+\]", "", s)
A, N, K, S = "ANKS"
HEADS = []

def pali_units():
    """[(type, text, piece id, ends_piece)] ; a unit never crosses a piece boundary"""
    out = []; cur, udd = None, False
    for i, t in blocks(PSUB).items():
        if t.startswith("#"): out.append(("H", strip(t).lstrip("# "), i, True)); continue
        t = clean(strip(t))
        t = re.sub(r"(Āmantā(?:…pe…)?[.]?)", r"\1\0", re.sub(r"\s*(?=\bĀmantā)", "\0", t))
        t = re.sub(r"\s*(?=\b[Nn]a hevaṃ vattabb)", "\0", t)
        t = re.sub(r"([Nn]a hevaṃ vattabb\w+(?:…pe…)?[.]*)", r"\1\0", t)
        t = re.sub(r"([.?!][\"”’']*(?:ti)?[.?!]?)\s", r"\1\0", t).replace("\n", "\0")
        us = [u.strip() for u in t.split("\0") if re.search(r"\w", u)]
        blk = re.sub(r"(?<=\d)[a-z]+$", "", i)
        if blk != cur: cur, udd = blk, False
        for k, u in enumerate(us):
            udd = udd or bool(re.search(r"uddānaṃ", u))
            ty = "U" if udd or re.match(r"\(Saṃkhittaṃ\)", u) else K if re.search(r"(niṭṭhitā|niṭṭhitaṃ|niggaho)\.$", u) and len(u) < 110 and "?" not in u and not re.search(r"ti\b.*vattabb", u) else K if re.fullmatch(r"\w+(yogo|yutti|vaggo|naṃ|kaṃ|nā|ṇā)\.", u) and u[0].isupper() and len(u) > 9 else K if re.search(r"(vaggo|vaggo \w+|paṇṇāsako)\.$", u) and len(u) < 50 else A if u.startswith("Āmantā") else N if re.match(r"[Nn]a hevaṃ vattabb", u) else K if re.search(r"niṭṭhit|(kaṃ|kathā|naṃ|ṇaṃ|nā|dhikā)\.$", u) and len(u) < 60 and " " not in u.replace(" niṭṭhitā", "").replace(" niṭṭhitaṃ", "") else S
            out.append((ty, u, i, k == len(us) - 1))
    return out

def thai_units():
    """[(type, text, block id, start, end)] ; offsets in the block's text without markers"""
    out = []
    for i, t in blocks(TH).items():
        if t.startswith("#"): out.append(("H", strip(t).lstrip("# "), i, 0, 0)); continue
        t = plain(t)
        cuts = {0, len(t)} | {m.end() for m in re.finditer(r"\n", t)} | {m.end() for m in re.finditer(r"\?\s*(?=\S)", t)}
        cuts |= {m.start() for m in re.finditer(r"(?<=\s)(?:\S+กถา|(?![๐-๙])\S+)\s+จบ\s*\.?\s*(?=\n|$)", t) if re.search(r"ส\.|ป\.|วาที|หรือ|ฯลฯ|\?", t[t.rfind("\n", 0, m.start()) + 1:m.start()])}
        cuts |= {m.start() for m in re.finditer(r"(?<=\s)(?<!\] )(?<!\]  )(?:ป\.|ส\.|สก\.|ปร\.) ", t)}
        cuts |= {m.start() for m in re.finditer(r"(?<=\s)วรรคที่|(?<=\s)วรรค ๒๒|(?<=\s)ปัณณาสก์ที่", t)}
        cuts |= {m.end() for m in re.finditer(r"(?:ส\.|ป\.|สกวาที|ปรวาที)\s+ถูก\s?แล้ว\s+(?=[ก-ฮเแโใไ])", t)}
        cuts |= {m.end() for m in re.finditer(r"(?:ส\.|ป\.)\s+ไม่\s?พึง\s?กล่าว\s?อย่าง\s?นั้น\s+(?:ฯลฯ\s+)?(?=[ก-ฮเแโใไ])", t)}
        cs = sorted(cuts); us = []; pend = None
        for a, b in zip(cs, cs[1:]):
            u = t[a:b]
            if not re.search(r"[ก-ฮ]", re.sub(r"\[[๐-๙]+\]", "", u)) and not re.search(r"\[[๐-๙]+\]", u): 
                if us: us[-1][1] = b
                continue
            if pend is not None: a, pend = pend, None
            if not re.search(r"[ก-ฮ]", re.sub(r"\[[๐-๙]+\]", "", u)): pend = a; continue
            us.append([a, b])
        for a, b in us:
            u = re.sub(r"\*\*|\[[๐-๙]+\]", "", t[a:b]).strip()
            v = re.sub(r"^(ส\.|ป\.|สก\.|ปร\.|สกวาที|ปรวาที)\s*", "", u)
            bold = t[a:b].strip().startswith("**") and t[a:b].strip().endswith("**")
            ty = "B" if bold else A if re.match(r"ถูก\s?แล้ว", v) else N if re.match(r"(ไม่|ก็ไม่|ข้อนั้นไม่|ท่านไม่)\s?(พึง|ควร)\s?กล่าว\s?อย่าง\s?นั้น", v) else K if re.search(r"จบ\s*\.?$", v) and len(v) < 90 and not re.search(r"หรือ|ฯลฯ|ถ้า|หาก", v) or re.match(r"วรรคที่|วรรค ๒๒|ปัณณาสก์ที่", v) else S
            if ty == S and u == v and len(v) < 45 and not re.search(r"หรือ|ฯลฯ|\?|ถูกแล้ว|พึงให้พิสดาร", v) and (a == 0 or t[a - 1] == "\n") and (b == len(t) or t[b - 1] == "\n"): ty = "B"; HEADS.append((i, v))
            out.append((ty, v, i, a, b))
    return out

plain = lambda t: re.sub(r" ?↩️", "", strip(t))
TM = {}
for cs, r in (("กขฃคฅฆ", "k"), ("จฉชฌ", "c"), ("ฎฏฐฑฒดตถทธ", "t"), ("บปผพภฟฝ", "p"), ("งญณน", "n"), ("ม", "m"), ("ย", "y"), ("ร", "r"), ("ลฬ", "l"), ("ว", "v"), ("สศษซ", "s"), ("หฮ", "h"), ("ํ", "n")):
    for c in cs: TM[c] = r
PM = {}
for cs, r in (("kg", "k"), ("cj", "c"), ("ṭḍtd", "t"), ("pb", "p"), ("ṅñṇn", "n"), ("m", "m"), ("y", "y"), ("r", "r"), ("lḷ", "l"), ("v", "v"), ("s", "s"), ("ṃ", "n")):
    for c in cs: PM[c] = r
ds = lambda s: re.sub(r"(.)\1+", r"\1", s)
def skp(s):
    s = re.sub(r"(?<=[kgcjṭḍtdpb])h", "", s.lower())
    return [ds("".join(PM.get(c, "h" if c == "h" else "") for c in w)) for w in re.findall(r"\w+", s)]
def skt(s):
    s = re.sub(r".์", "", s)
    s = s.replace("รร", "ร")
    return [ds("".join(TM.get(c, "") for c in w)) for w in s.split()]
gr = lambda ws: Counter(w[i:i + 3] for w in ws for i in range(len(w) - 2))

def lenp(t): return len(re.sub(r"\W", "", t))
def lent(t): return len(re.sub(r"\s", "", t))

def solve(args):
    P, T, idf, ratio = args
    n, m = len(P), len(T)
    gp = [gr(skp(u[1])) for u in P]; gt = [gr(skt(u[1])) for u in T]
    lp = [lenp(u[1]) * ratio for u in P]; lt = [lent(u[1]) for u in T]
    def sim(a, b):
        x = sum(min(c, b[g]) * idf.get(g, 0) for g, c in a.items() if g in b)
        d = math.sqrt(sum(c * idf.get(g, 0) for g, c in a.items()) * sum(c * idf.get(g, 0) for g, c in b.items()))
        return x / d if d else 0
    INF = -1e9
    best = [dict() for _ in range(n + 1)]; back = [dict() for _ in range(n + 1)]
    best[0][0] = 0.0
    cp = [0]; 
    for x in lp: cp.append(cp[-1] + x + 8)
    ct = [0]
    for x in lt: ct.append(ct[-1] + x + 8)
    W = max(60, abs(n - m) + 40)
    def push(i, j, v, b):
        if v > best[i].get(j, INF): best[i][j] = v; back[i][j] = b
    for i in range(n + 1):
        c = bisect.bisect(ct, cp[i] * ct[-1] / cp[-1]) - 1
        for j in range(max(0, c - W), min(m, c + W) + 1):
            v = best[i].get(j)
            if v is None: continue
            if i < n: push(i + 1, j, v - (0.02 if P[i][0] == "U" else 0.9 if P[i][0] in "AN" else 0.3 if P[i][0] == K else 0.5 + min(lp[i], 200) / 150), (i, j))
            if j < m: push(i, j + 1, v - (0.05 if T[j][0] == "B" else 0.9 if T[j][0] in "AN" else 0.3 if T[j][0] == K else 0.5 + min(lt[j], 200) / 150), (i, j))
            if i == n or j == m: continue
            a, b = P[i][0], T[j][0]
            if a in "ANKU" or b in "ANKB":
                if a == b: push(i + 1, j + 1, v + (0.8 if a != K else 1.0), (i, j))
                elif a == A and b == N or a == N and b == A: push(i + 1, j + 1, v - 0.8, (i, j))
                continue
            ga, la = Counter(), 0
            for x in range(1, 41):
                if i + x > n or P[i + x - 1][0] != S: break
                ga = ga + gp[i + x - 1]; la += lp[i + x - 1]
                gb, lb = Counter(), 0
                for y in range(1, 7 if x < 4 else 3):
                    if j + y > m or T[j + y - 1][0] != S: break
                    if x > 1 and y > 1 and x + y > 6: break
                    gb = gb + gt[j + y - 1]; lb += lt[j + y - 1]
                    if la > 3 * lb + 60: continue
                    d = abs(math.log((la + 15) / (lb + 15)))
                    push(i + x, j + y, v + 2.2 * sim(ga, gb) - 0.9 * d + 0.35 - 0.12 * (x + y - 2) * (0.35 if y == 1 else 1), (i, j))
                if la > 4000: break
    i, j = n, m; out = []
    if m not in best[n]: return None
    while (i, j) != (0, 0):
        a, b = back[i][j]; out.append((a, i, b, j, round(best[i][j] - best[a][b], 2))); i, j = a, b
    return out[::-1]

def main():
    P, T = pali_units(), thai_units()
    hp = {u[2]: k for k, u in enumerate(P) if u[0] == "H"}; ht = {u[2]: k for k, u in enumerate(T) if u[0] == "H"}
    print("lines taken as headings", HEADS)
    sh = [h for h in hp if h in ht and h.count("-") <= 3]
    sh = [h for k, h in enumerate(sh)]
    # monotone heads only
    ch, lastt = [], -1
    for h in sh:
        if ht[h] > lastt: ch.append(h); lastt = ht[h]
    hs = [(0, 0)] + [(hp[h], ht[h]) for h in ch if h.endswith("-0") and h not in ("0",)] + [(len(P), len(T))]
    # keep chunks big enough and with a sane length ratio at both ends
    lpc = [0]; ltc = [0]
    for u in P: lpc.append(lpc[-1] + (lenp(u[1]) if u[0] != "H" else 0))
    for u in T: ltc.append(ltc[-1] + (lent(u[1]) if u[0] != "H" else 0))
    ratio = ltc[-1] / lpc[-1]
    keep = [hs[0]]
    for k, (a, b) in enumerate(hs[1:], 1):
        x, y = (lpc[a] - lpc[keep[-1][0]]) * ratio, ltc[b] - ltc[keep[-1][1]]
        if (a, b) == hs[-1]: keep.append((a, b)); break
        if x > 4000 and y > 4000 and 0.85 < x / y < 1.18: keep.append((a, b))
    strong = lambda us, a, b: [u for u in us[a:b] if u[0] != "H"]
    df = Counter(g for u in P if u[0] == S for g in set(gr(skp(u[1]))))
    n = len(P); idf = {g: math.log(n / c) for g, c in df.items()}
    jobs = [(strong(P, a, c), strong(T, b, d), idf, ratio) for (a, b), (c, d) in zip(keep, keep[1:])]
    print("units", len(P), len(T), "types", Counter(u[0] for u in P), Counter(u[0] for u in T), "chunks", len(jobs), [len(j[0]) for j in jobs])
    with Pool(6) as p: res = p.map(solve, sorted(jobs, key=lambda j: 0) , chunksize=1)
    al = []
    for (Pk, Tk, _, _), r in zip(jobs, res):
        assert r, "no path"
        al += [{"p": Pk[a:b], "t": Tk[c:d], "s": s} for a, b, c, d, s in r]
    (H / "parts").mkdir(exist_ok=True)
    (H / "parts" / "sent.json").write_text(json.dumps(al, ensure_ascii=False), encoding="utf-8")
    c = Counter((min(len(x["p"]), 3), min(len(x["t"]), 3)) for x in al); print("moves", c)
    print("skipped Pali", sum(len(x["p"]) for x in al if not x["t"]), "skipped Thai", sum(len(x["t"]) for x in al if not x["p"]), Counter(u[0] for x in al if not x["p"] for u in x["t"]), Counter(u[0] for x in al if not x["t"] for u in x["p"]))
    q = [x["s"] for x in al if x["p"] and x["t"] and x["p"][0][0] == S]; q.sort(); print("text groups", len(q), "score deciles", [q[int(len(q) * d / 10)] for d in range(10)])
if __name__ == "__main__": main()
