"""Sentence-level alignment of th-6/th-7 with the Pali subtitle pieces (monotone DP between shared headings).
usage: BOOK=6 python -X utf8 -B sent.py   -> parts-6/sent.json"""
import bisect, json, math, re, sys, time
from collections import Counter
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import blocks, strip, th_links, BOOK, OUT, PSUB, TH  # noqa: E402
clean = lambda s: re.sub(r"\[\^\w+\]", "", s)
plain = lambda t: re.sub(r" ?↩️", "", strip(t))
lenp = lambda t: len(re.sub(r"\W", "", t))
lent = lambda t: len(re.sub(r"\s", "", t))
NUMS = "ekūnavīsa=19 ekavīsa=21 bāvīsa=22 dvāvīsa=22 tevīsa=23 catuvīsa=24 pañcavīsa=25 chabbīsa=26 sattavīsa=27 aṭṭhavīsa=28 ekūnatiṃsa=29 tiṃsa=30 vīsa=20 ekādasa=11 bārasa=12 dvādasa=12 terasa=13 cuddasa=14 pannarasa=15 pañcadasa=15 soḷasa=16 sattarasa=17 aṭṭhārasa=18 dasa=10 ekaṃ=1 eko=1 ekā=1 ekā=1 dve=2 dvinnaṃ=2 tīṇi=3 tayo=3 tisso=3 tiṇṇaṃ=3 cattāri=4 cattāro=4 catasso=4 pañca=5 cha=6 satta=7 aṭṭha=8 nava=9".split()
NUM = {a: b for a, b in (x.split("=") for x in NUMS)}
CNT = r"(?:%s)" % "|".join(NUM)
CU = re.compile(r"(\w+(?:e|ā|o|añca|aṃ)|sabbattha)\s+" + CNT + r"\b")

def pali_sents():
    """[(type, [[piece id, text]...], block)]; whole sentences, each with the subtitle pieces it runs over"""
    out = []; cur = None; buf = []
    def flush():
        if not buf: return
        full = "\0".join(t for _, t in buf); ids = [i for i, _ in buf]
        t = re.sub(r"\s*\n\s*", lambda m: "\n", full)
        ends = set()
        for m in re.finditer(r"\n|(?<=[.?!–;])(?:\s*\(\d+\))?(?=[\s\0])|(?<=\?)\s", t):
            ends.add(m.end())
        for m in re.finditer(r"…pe…\.?(?=[\s\0]*(?:[A-ZĀĪŪÑṬḌ(]|$))", t): ends.add(m.end())
        # count lists: one unit for each condition
        for m in re.finditer(r"[^\n.?;]+", t):
            if len(CU.findall(m.group(0))) >= 2:
                for c in re.finditer(r",(?=[\s\0])|…pe…", m.group(0)): ends.add(m.start() + c.end())
        ends = sorted(e for e in ends if 0 < e < len(t)) ; k = 0; us = []
        for a, b in zip([0] + ends, ends + [len(t)]):
            s = t[a:b]; parts = s.split("\0"); u = []
            for q, x in enumerate(parts):
                if re.search(r"\w", re.sub(r"\(?\d+\)?|\((?:Ka|Kha|ka|kha)\)", "", x)): u.append([ids[k], x.strip()])
                if q < len(parts) - 1: k += 1
            if u: us.append(u)
        for u in us:
            x = " ".join(z[1] for z in u); y = re.sub(r"^[\W\d]*(?:\(K(?:a|ha)\)\s*)?", "", x)
            ty = "A" if re.match(r"Āmantā", y) else "N" if re.match(r"Natthi\W*$", y) else "C" if CU.search(y) and lenp(y) < 70 and BOOK == "7" and not re.search(r"khandh|mahābhūt|dhamm[oa]", y) else "U" if re.match(r"\(?(Saṃkhittaṃ|Yathā|Evaṃ)|^saṃkhittaṃ", x.strip()) else "K" if re.search(r"(niṭṭhit\w+|vāro|yamakaṃ|ttikaṃ|dukaṃ|\bAnulomaṃ|Paccanīyaṃ)\W*$", y) and lenp(y) < 60 else "S"
            out.append((ty, u, cur))
        buf.clear()
    for i, t in blocks(PSUB).items():
        if t.startswith("#"): flush(); out.append(("H", [[i, strip(t).lstrip("# ")]], i)); continue
        b = re.sub(r"(?<=\d)[a-z]+$", "", i)
        if b != cur: flush(); cur = b
        buf.append([i, clean(strip(t))])
    flush(); return out

SAY = r"[๐-๙]"; import os; FAR = float(os.environ.get("FAR", 0))
def thai_units():
    out = []
    for i, t in blocks(TH).items():
        if t.startswith("#"): out.append(("H", strip(t).lstrip("# "), i, 0, 0)); continue
        t = plain(t)
        cuts = {0, len(t)} | {m.end() for m in re.finditer(r"\n", t)} | {m.end() for m in re.finditer(r"\?\s*(?=\S)", t)}
        if BOOK == "6":
            cuts |= {m.end() for m in re.finditer(r"หรือ\s+(?!ว่า|\?|ฯล)(?=[ก-ฮเแโใไ\[])", t)} | {m.start() for m in re.finditer(r"(?<=\s)หรือว่า", t)} | {m.end() for m in re.finditer(r"ถูกแล้ว\.?\s+(?=[ก-ฮเแโใไ\[])", t)}
        cuts |= {m.start() for m in re.finditer(r"(?<=\s)\[[๐-๙]+\]", t)}
        cs = sorted(cuts); us = []; pend = None
        for a, b in zip(cs, cs[1:]):
            if pend is not None: a, pend = pend, None
            u = re.sub(r"\[[๐-๙]+\]", "", t[a:b])
            if not re.search(r"[ก-ฮ]", u):
                if re.search(r"\[[๐-๙]+\]", t[a:b]) and b < len(t): pend = a
                elif us: us[-1][1] = b
                else: pend = a
                continue
            us.append([a, b])
        if pend is not None and us: us[-1][1] = len(t)
        for a, b in us:
            v = re.sub(r"\*\*|\[[๐-๙]+\]", "", t[a:b]).strip(); s = re.sub(r"\s", "", v)
            ty = "A" if re.match(r"ถูกแล้ว", s) else "N" if re.fullmatch(r"ไม่มี\.?", s) else "C" if BOOK == "7" and re.search(r"มี(?:วาระ|\"|”|“|'')?[\"”“]?(?:วาระ)?" + SAY, s) and (s.startswith(("ใน", '"', "“", "”", "มีวาระ")) or len(s) < 45) and len(s) < 130 else "K" if re.search(r"จบ\.?$", s) and len(s) < 70 else "B" if t[a:b].strip().startswith("**") else "S"
            out.append((ty, v, i, a, b))
    return out

TM = {}
for cs, r in (("กขฃคฅฆ", "k"), ("จฉชฌ", "c"), ("ฎฏฐฑฒดตถทธ", "t"), ("บปผพภฟฝ", "p"), ("งญณน", "n"), ("ม", "m"), ("ย", "y"), ("ร", "r"), ("ลฬ", "l"), ("ว", "v"), ("สศษซ", "s"), ("หฮ", "h"), ("ํ", "n"), ("อ", "@")):
    for c in cs: TM[c] = r
PM = {}
for cs, r in (("kg", "k"), ("cj", "c"), ("ṭḍtd", "t"), ("pb", "p"), ("ṅñṇn", "n"), ("m", "m"), ("y", "y"), ("r", "r"), ("lḷ", "l"), ("v", "v"), ("s", "s"), ("ṃ", "n"), ("@", "@")):
    for c in cs: PM[c] = r
ds = lambda s: re.sub(r"(.)\1+", r"\1", s)
def skp(s):
    s = re.sub(r"(?<=[kgcjṭḍtdpb])h", "", s.lower())
    s = re.sub(r"\b([aāiīuūeo])", r"@\1", s)
    return [ds("".join(PM.get(c, "h" if c == "h" else "") for c in w)) for w in re.findall(r"[\w@]+", s)]
def skt(s):
    s = re.sub(r".์", "", s).replace("รร", "ร").replace("ือ", "").replace("ปัจจัย", "ปัจจัย ")
    return [ds("".join(TM.get(c, "") for c in w)) for w in s.split()]
gr = lambda ws: Counter(w[i:i + 3] for w in ws for i in range(len(w) - 2))
TAG6 = [("up", r"uppajj", r"เกิดขึ้น"), ("ni", r"nirujjh", r"ดับ"), ("fu", r"iss(?:a|ā|u)", r"จัก\s?(?!ข)"), ("pa", r"itth(?:a|ā)", r"เคย"), ("na", r"\bn[ao]\b|\bnu(?=ppajj)|\bnā", r"ไม่"),
        ("s", r"\b(?:yassa|tassa|tesaṃ)\b", r"(?:สัตว์|บุคคล)\s*(?:ใด|นั้น|เหล่า)"), ("w", r"\b(?:yattha|tattha)\b", r"ภูมิ\s*(?:ใด|นั้น)"), ("vp", r"vā pana", r"หรือว่า"), ("no", r"\bno ca\b", r"ก็หาไม่|มิใช่|แต่"),
        ("cu", r"cavant", r"จุติ"), ("ub", r"upapajj", r"กำลัง\s?เกิด|เข้าถึง"), ("pj", r"pajah|pahīn", r"ละ(?!\S*ฆาน)"), ("pr", r"parijān|pariññ", r"กำหนดรู้|รอบรู้"), ("an", r"anuse", r"นอนเนื่อง"), ("sb", r"[Ss]abbe", r"ทั้งหมด|ทั้งปวง"), ("av", r"[Aa]vases", r"เหลือ"), ("pe", r"…pe…", r"ฯลฯ"), ("mu", r"mūl", r"มูล"), ("nr", r"niranusay", r"ไม่มีความ\s*นอน|ไม่\s?นอนเนื่อง"), ("sa", r"\bsānusay", r"(?<!ไม่)(?<!ไม่ )มีความ\s*นอน"), ("yc", r"\b[yt]aṃ (?:vā pana )?cittaṃ", r"จิต\s?(?:ใด|นั้น)"), ("un", r"uppann", r"(?<!เคย)เกิดขึ้น\s?แล้ว"), ("um", r"uppajjamān|nirujjhamān", r"(?:เกิดขึ้น|ดับ)\s?อยู่|กำลัง")]
TAG7 = [("ps", r"paṭicc", r"อาศัย"), ("pc", r"paccayena paccayo", r"เป็นปัจจัย"), ("up", r"uppajj", r"เกิดขึ้น"), ("kh", r"khandh", r"ขันธ์"), ("ru", r"rūp", r"รูป"), ("nx", r"\bn[ao]\w+(?:paccay|e\b|iyā|uyā|aṃ\b)|\bna\b", r"ไม่ใช่|ไม่"), ("pe", r"…pe…", r"ฯลฯ"), ("ca", r"\bca\b|ñca\b", r"และ"),
        ("vi", r"vitthār|vibhaj|kātabb|sadis|yathā", r"พิสดาร|จำแนก|เหมือน|พึง"), ("bh", r"bhūt", r"ภูต"), ("vt", r"vatth", r"วัตถุ"), ("sm", r"saṃsaṭṭh", r"เจือ|ระคน|สังสัฏฐ"), ("sg", r"sahagat", r"สหรคต"), ("pt", r"paṭisandhi", r"ปฏิสนธิ"), ("mg", r"magg", r"มรรค|มัคค"), ("ph", r"phal", r"ผล"), ("la", r"pacchim", r"หลังๆ|เกิดหลัง"), ("fi", r"purim", r"ก่อนๆ|เกิดก่อน"), ("vo", r"jānant|jānāti|paccavekkh", r"พิจารณา|รู้"), ("di", r"dān", r"ทาน"), ("pas", r"passa", r"เห็น")]
KEY6 = [("cakkh", "จักข"), ("sot", "โสต"), ("ghān", "ฆาน"), ("jivh", "ชิวห"), ("mano|man(?:ā|i)", "มนา|มนิ|มโน|มนะ"), ("dhammāyat|dhammadh", "ธัมมา|ธัมมธ"), ("itth(?:ī|i[nyv])", "อิตถ"), ("puris", "ปุริส"), ("jīvit", "ชีวิต"), ("(?<!do)(?<!Do)[Ss]omanass|sukh", "โสมนัส|สุข"), ("[Dd]omanass", "โทมนัส"), ("[Uu]pekkh", "อุเปก|อุเบก"), ("[Ss]addh", "สัทธ"), ("[Pp]aññ", "ปัญญ|ปัญญา"),
        ("[Rr]ūp", "รูป"), ("vedan", "เวทนา"), ("saññ(?!ojan)", "สัญญ"), ("saṅkhār", "สังขาร"), ("viññāṇ", "วิญญาณ"), ("[Kk]āmarāg", "กามราค"), ("[Pp]aṭigh", "ปฏิฆ"), ("[Mm]ānānus", "มานานุ"), ("[Dd]iṭṭhānus", "ทิฏฐานุ"), ("[Vv]icikicch", "วิจิกิจฉ"), ("[Bb]havarāg", "ภวราค"), ("[Aa]vijj", "อวิชช"), ("\\b[Kk]usal", "(?<!อ)กุศล"), ("\\b[Aa]kusal", "อกุศล"), ("[Aa]byākat", "อัพยากต"), ("[Dd]ukkh", "ทุกข"), ("[Ss]amuday", "สมุทย|สมุทัย"), ("[Nn]irodhas", "นิโรธส"), ("[Mm]agga", "มัคค|มรรค")]
KEYS = [(re.compile(a), re.compile(r"\s?".join(b) if "|" not in b and "(" not in b else b)) for a, b in KEY6] if BOOK == "6" else []
TAGS = [(k, re.compile(a), re.compile(b)) for k, a, b in (TAG6 if BOOK == "6" else TAG7)]
TD = str.maketrans("๐๑๒๓๔๕๖๗๘๙", "0123456789")
def fp(t):
    c = gr(skp(re.sub(r"(…pe…|\((?:Ka|Kha)\)|\bdhamm\w*)", " ", t)))
    for k, a, _ in TAGS:
        n = len(a.findall(t))
        if n: c["#" + k] += min(n, 6)
    for k, (a, _) in enumerate(KEYS):
        n = len(a.findall(t))
        if n: c["#k%d" % k] = 2 * min(n, 5)
    if BOOK == "7":
        for w in re.findall(r"\w+", t.lower()):
            if w in NUM: c["#n" + NUM[w]] += 1
    if re.search(r"\?", t): c["#Q"] += 1
    return c
def ft(t):
    c = gr(skt(t))
    for k, _, b in TAGS:
        n = len(b.findall(t))
        if n: c["#" + k] += min(n, 6)
    for k, (_, b) in enumerate(KEYS):
        n = len(b.findall(t))
        if n: c["#k%d" % k] = 2 * min(n, 5)
    if BOOK == "7":
        for w in re.findall(r"[๐-๙]+", t): c["#n" + w.translate(TD)] += 1
    if re.search(r"หรือ\s*\??\s*$|\?\s*$", t) or t.startswith("หรือว่า"): c["#Q"] += 1
    return c

SK = {"C": .22, "U": .05, "K": .15, "A": .6, "N": .6, "B": .1}
def coarse(P, T, idf):
    """exact best 1:1 path over all sentences (gaps cheap) -> for each Pali sentence the span of Thai units to look at"""
    import numpy as np
    n, m = len(P), len(T); post = {}
    nz = lambda c: math.sqrt(sum(x * x * idf[g] for g, x in c.items() if g in idf)) or 1
    for k, u in enumerate(T):
        z = nz(u[5])
        for g, x in u[5].items():
            if g in idf: post.setdefault(g, ([], [])); post[g][0].append(k); post[g][1].append(x * idf[g] / z)
    post = {g: (np.array(a), np.array(b, "f4")) for g, (a, b) in post.items()}
    def row(c):
        M = np.zeros(m, "f4"); z = nz(c)
        for g, x in c.items():
            if g in post: a, b = post[g]; M[a] += b * (x / z)
        return M
    ty = np.array([u[0] for u in T]); g = .07; J = np.arange(m + 1) * g
    D = -J.astype("f4"); bk = np.zeros((n, m + 1), "u1")
    for i in range(n):
        if 1:
            t = P[i][0]; sc = -1.0 if t in "AN" else 2.4 * row(P[i][3]) - 1.0
            if t in "AN": sc = np.where(ty == t, .12, -9)
            elif t == "C": sc = np.where((ty == "C") | (ty == "S"), sc, -9)
            else: sc = np.where((ty == "A") | (ty == "N"), -9, sc)
            up = D - g; di = np.concatenate(([-9e9], D[:-1] + sc)); E = np.maximum(up, di); c = (di > up).astype("u1")
            F = np.maximum.accumulate(E + J) - J; c[F > E + 1e-6] = 2; bk[i] = c; D = F.astype("f4")
    i, j = n, m; mt = [None] * n
    while i > 0:
        c = bk[i - 1][j]
        if c == 1: mt[i - 1] = j - 1; i -= 1; j -= 1
        elif c == 0: i -= 1
        else: j -= 1
    pts = [(-1, -1)] + [(i, j) for i, j in enumerate(mt) if j is not None] + [(n, m)]
    lo, hi = [0] * (n + 1), [m] * (n + 1); k = 0; X = 7
    at = [q[0] for q in pts]
    for i in range(n + 1):
        a = bisect.bisect_right(at, i) - 1; p0, p1 = pts[max(0, a - X)], pts[min(len(pts) - 1, a + X)]
        lo[i], hi[i] = max(0, p0[1]), min(m, p1[1] + 1)
    lo[0] = 0; hi[n] = m
    return lo, hi
def solve(args):
    P, T, idf, ratio = args; n, m = len(P), len(T); lo, hi = coarse(P, T, idf)
    gp = [u[3] for u in P]; gt = [u[5] for u in T]; lp = [u[4] * ratio for u in P]; lt = [u[6] for u in T]
    def zz(a): return sum(c * c * idf.get(g, 0) for g, c in a.items())
    def sim(a, b):
        x = sum(c * b[g] * idf.get(g, 0) for g, c in a.items() if g in b)
        return x / (math.sqrt(zz(a) * zz(b)) or 1)
    best = [dict() for _ in range(n + 1)]; back = [dict() for _ in range(n + 1)]; best[0][0] = 0.0
    cp, ct = [0], [0]
    for x in lp: cp.append(cp[-1] + x + 8)
    for x in lt: ct.append(ct[-1] + x + 8)
    def push(i, j, v, b):
        if v > best[i].get(j, -1e9): best[i][j] = v; back[i][j] = b
    memo = {}
    for i in range(n + 1):
        for j in range(lo[i], hi[i] + 1):
            v = best[i].get(j)
            if v is None: continue
            if i < n: push(i + 1, j, v - SK.get(P[i][0], .45 + min(lp[i], 200) / 170), (i, j))
            if j < m: push(i, j + 1, v - SK.get(T[j][0], .45 + min(lt[j], 200) / 170), (i, j))
            if i == n or j == m: continue
            a, b = P[i][0], T[j][0]; fr = FAR * min(max(0, abs(P[i][5] - T[j][7]) - 1), 12)
            if a in "ANKC" or b in "ANKC":
                if a == b:
                    if a == "C":
                        k = (i, j)
                        s = sim(gp[i], gt[j]); push(i + 1, j + 1, v + 1.5 * s - .45 - fr, (i, j))
                    else: push(i + 1, j + 1, v - fr + (.9 if a != "K" else .4 + .8 * sim(gp[i], gt[j])), (i, j))
                    continue
                if "C" in (a, b) and (a + b).strip("CSU") == "":
                    s = sim(gp[i], gt[j]); push(i + 1, j + 1, v + 1.5 * s - .75, (i, j))
                elif {a, b} == {"K", "S"}: push(i + 1, j + 1, v + 1.5 * sim(gp[i], gt[j]) - .7, (i, j))
                if a != "S" or b != "S": 
                    if a in "ANKC": continue
                    if b in "ANKC": continue
            ga, la = Counter(), 0
            for x in range(1, 13):
                if i + x > n or P[i + x - 1][0] in "ANKC": break
                ga = ga + gp[i + x - 1]; la += lp[i + x - 1]
                gb, lb = Counter(), 0
                for y in range(1, 5 if x < 3 else 2):
                    if j + y > m or T[j + y - 1][0] not in "SB": break
                    gb = gb + gt[j + y - 1]; lb += lt[j + y - 1]
                    if la > 3 * lb + 60 or lb > 4 * la + 90: continue
                    d = abs(math.log((la + 15) / (lb + 15))); same = P[i][5] == T[j][7]; far = abs(P[i][5] - T[j][7])
                    push(i + x, j + y, v + 2.4 * sim(ga, gb) - 0.7 * d - .25 - 0.16 * (x + y - 2) * (.5 if y == 1 else 1) + (.12 if same else 0) - (FAR * min(far, 12) if far > 1 else 0), (i, j))
                if la > 3 * max(lt[j:j + 4], default=0) + 400: break
    i, j = n, m; out = []
    if m not in best[n]: return None
    while (i, j) != (0, 0):
        a, b = back[i][j]; out.append((a, i, b, j, round(best[i][j] - best[a][b], 2))); i, j = a, b
    return out[::-1]

def main():
    t0 = time.time(); P, T = pali_sents(), thai_units()
    hp = {u[2]: k for k, u in enumerate(P) if u[0] == "H"}; ht = {u[2]: k for k, u in enumerate(T) if u[0] == "H"}
    grp = {}; tix = {b: k for k, b in enumerate(blocks(TH))}
    for b, l in th_links().items():
        for x in l: grp[x] = tix[b]
    P = [(ty, u, b, fp(" ".join(z[1] for z in u)), lenp(re.sub(r"\((?:Ka|Kha)\)", "", " ".join(z[1] for z in u))), grp.get(b, 0)) for ty, u, b in P]
    T = [(*u, ft(u[1]), lent(u[1]), tix[u[2]]) for u in T]
    lpc = [0]; ltc = [0]
    for u in P: lpc.append(lpc[-1] + (u[4] if u[0] != "H" else 0))
    for u in T: ltc.append(ltc[-1] + (u[6] if u[0] != "H" else 0))
    ratio = ltc[-1] / lpc[-1]; hs = [(0, 0)]
    for h in hp:
        if BOOK == '6' and not re.fullmatch(r'6-\d+-0', h): continue  # lower headings of the Thai carry wrong ids in chapter 7
        if BOOK == '7':  # only the triads and dyads, and only when the two titles say the same
            a_, b_ = strip(P[hp[h]][1][0][1]).strip('* '), strip(T[ht[h]][1]) if h in ht else ''
            x_, y_ = gr(skp(a_)), gr(skt(b_))
            if not re.search(r'(tikaṃ|dukaṃ)$', a_) or not re.search(r'(ติกะ|ทุกะ)$', b_) or sum((x_ & y_).values()) < .6 * max(1, min(sum(x_.values()), sum(y_.values()))): continue
        if h == '7-1-1-1-4-0': continue  # the Thai puts this title before the questions part, the Pali after it
        if h in ht and ht[h] > hs[-1][1]: hs.append((hp[h], ht[h]))
    hs.append((len(P), len(T))); keep = [hs[0]]; bad = []
    for (a, b) in hs[1:]:
        x, y = (lpc[a] - lpc[keep[-1][0]]) * ratio, ltc[b] - ltc[keep[-1][1]]
        if (a, b) == hs[-1]: keep.append((a, b)); break
        if x > 1500 and y > 1500 and (.6 if BOOK == '6' else .3) < x / y < (1.65 if BOOK == '6' else 3.3) or re.fullmatch(r'\d-\d+-0', P[a][2]): keep.append((a, b))
    st = lambda us, a, b: [u for u in us[a:b] if u[0] != "H"]
    df = Counter(g for u in P for g in u[3]); n = len(P); idf = {g: math.log(1 + n / c) for g, c in df.items()}
    jobs = [(st(P, a, c), st(T, b, d), idf, ratio) for (a, b), (c, d) in zip(keep, keep[1:])]
    order = sorted(range(len(jobs)), key=lambda k: -len(jobs[k][0]) * len(jobs[k][1]))
    print("sentences", len(P), "Thai units", len(T), Counter(u[0] for u in P), Counter(u[0] for u in T), "chunks", len(jobs), "largest", [(len(jobs[k][0]), len(jobs[k][1])) for k in order[:5]], round(time.time() - t0), "s", flush=True)
    with Pool(int(os.environ.get('N', 8))) as p: rr = p.map(solve, [jobs[k] for k in order], chunksize=1)
    res = [None] * len(jobs)
    for k, r in zip(order, rr): res[k] = r
    al = []
    for (Pk, Tk, _, _), r in zip(jobs, res):
        if not r: print("NO PATH", Pk[0][2], len(Pk), len(Tk)); al.append({"p": [], "t": [u[:5] for u in Tk], "s": 0}); continue
        al += [{"p": [u[:3] for u in Pk[a:b]], "t": [u[:5] for u in Tk[c:d]], "s": s} for a, b, c, d, s in r]
    OUT.mkdir(exist_ok=True); (OUT / os.environ.get("SO", "sent.json")).write_text(json.dumps(al, ensure_ascii=False), encoding="utf-8")
    print("moves", sorted(Counter((min(len(x["p"]), 4), min(len(x["t"]), 4)) for x in al).items()))
    print("left out: Thai", Counter(u[0] for x in al if not x["p"] for u in x["t"]), "Pali", Counter(u[0] for x in al if not x["t"] for u in x["p"]))
    q = sorted(x["s"] for x in al if x["p"] and x["t"] and x["p"][0][0] == "S"); print("text groups", len(q), "score deciles", [q[int(len(q) * d / 10)] for d in range(10)], round(time.time() - t0), "s")
if __name__ == "__main__": main()
