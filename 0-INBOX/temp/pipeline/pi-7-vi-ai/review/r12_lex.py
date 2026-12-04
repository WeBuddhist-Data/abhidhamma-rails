import sys
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r12_lib import *
from collections import defaultdict, Counter
mode = sys.argv[1]      # lex | cond | num | rest
ci = int(sys.argv[2])
SQ = re.compile(r"(?<=[.?!])\s+|(?<=…)(?!\.)\s*")
SP = re.compile(r"(?<=[.?!])\s+")
def low(s): return s[:1].lower() + s[1:]
def stem(w):
    w = w.strip()
    w = re.sub(r"ñca$", "ṃ", w)
    parts = w.split(" ")
    parts[-1] = re.sub(r"(ṃ|o|assa|e|ā)$", "a", parts[-1])
    if parts[0][:1].isupper(): parts[0] = low(parts[0])
    return " ".join(parts)
def pmem(s):
    s = s.strip()
    s = re.sub(r"ñca(?=\s|$)", "ṃ ca", s)
    ms = [m for m in re.split(r"\s+ca(?:\s+|$)", s) if m]
    ms = [re.sub(r"\s*dhamma(ṃ|ssa)$", "", m) for m in ms]
    return [stem(m) for m in ms]
def vmem(s):
    s = low(s.strip())
    if not s.startswith("hiện tượng "): return None
    return [m.strip() for m in re.split(r"(?: và|,) hiện tượng ", s[len("hiện tượng "):])]
A = re.compile(r"^(.+?)(?: dhammaṃ)? (paṭicca|paccayā|nissāya) (.+?) dhamm(?:o|ā) uppajja(?:ti|nti) ((?:na)?\w+?)paccayā$")
AV = re.compile(r"^(Tùy thuộc vào|Lấy|Nương tựa vào) (.+?)( làm điều kiện)? mà (hiện tượng .+) sinh khởi (không )?do điều kiện (.+)$", re.I)
S = re.compile(r"^(.+?)(?: dhammaṃ)? (saṃsaṭṭh|sampayutt|sahajāt)(?:o|ā) (.+?) dhamm(?:o|ā) uppajja(?:ti|nti) ((?:na)?\w+?)paccayā$")
B = re.compile(r"^(.+?) dhamm(?:o|ā) (.+?) dhammassa ((?:\w+?paccayena(?: |$))+)paccayo$")
BV = re.compile(r"^(hiện tượng .+) làm điều kiện bằng (.+?) cho (hiện tượng .+)$", re.I)
C = re.compile(r"^((?:na|no)?\w+?)(?:iyā|yā|e|ā) (\w+)$")
lex = defaultdict(Counter); cond = defaultdict(Counter); num = defaultdict(Counter); frame = Counter()
rest = {}; first = {}
def clauses(x, y):
    x1 = IDR.sub("", x).strip().replace("…pe…", "…"); y1 = IDR.sub("", y).strip()
    sx, sy = SQ.split(x1), SQ.split(y1)
    if len(sx) != len(sy): sx, sy = SP.split(x1), SP.split(y1)
    if len(sx) != len(sy): return [(x1, y1)]
    out = []
    for p, v in zip(sx, sy):
        tail = lambda t: (re.search(r"[….?!\s]*$", t).group(0))
        if tail(p).strip() != tail(v).strip() and not re.search(r"\(\d+\)", p): out.append((p, v)); continue
        ps, vs = re.split(r"\s–\s", p), re.split(r"\s–\s", v)
        if len(ps) == len(vs): out += list(zip(ps, vs))
        else: out.append((p, v))
    return out
def addl(ms, vs, slot, id_):
    if vs is None or len(ms) != len(vs): return False
    for m, v in zip(ms, vs): lex[m][v] += 1; first.setdefault((m, v), id_)
    return True
def addc(p, v, id_): cond[p.lower()][v.lower()] += 1; first.setdefault((p.lower(), v.lower()), id_)
for k, ch in enumerate(CH):
    if ci >= 0 and k != ci: continue
    a, b = pairs(ch)
    ids = [bid(x) for x in a]
    for i in range(len(ids) - 2, -1, -1):
        if not ids[i]: ids[i] = ids[i + 1]
    for i, (x, y) in enumerate(zip(a, b)):
        if x.startswith("#"):
            rest.setdefault((x, y), []).append(ids[i]); continue
        for p0, v0 in clauses(x, y):
            p, v = p0.strip(" .…"), v0.strip(" .…")
            if re.fullmatch(r"\(\d+\)", p) and p == v: continue
            if not p and not v: continue
            m, n = A.match(p), AV.match(v)
            ok = False
            if m and n:
                fr = {"paṭicca": "tùy", "paccayā": "lấy", "nissāya": "nươ"}[m.group(2)] == n.group(1).lower()[:3]
                neg = m.group(4).lower().startswith("na") and m.group(4).lower() != "natthi"
                fr = fr and (neg == bool(n.group(5)))
                fr = fr and (m.group(2) == "paccayā") == bool(n.group(3))
                if fr and addl(pmem(m.group(1)), vmem(n.group(2)), 1, ids[i]) and addl(pmem(m.group(3)), vmem(n.group(4)), 2, ids[i]):
                    addc(m.group(4), n.group(6) if not neg else "KHÔNG " + n.group(6), ids[i]); ok = True; frame[m.group(2)] += 1
            if not ok:
                m, n = B.match(p), BV.match(v)
                if m and n:
                    if addl(pmem(m.group(1)), vmem(n.group(1)), 1, ids[i]) and addl(pmem(m.group(2)), vmem(n.group(3)), 2, ids[i]):
                        addc(m.group(3).strip(), n.group(2), ids[i]); ok = True; frame["pañhā"] += 1
            if not ok:
                q = [t.strip() for t in p.split(",")]; w = [t.strip() for t in v.split(",")]
                if len(q) == len(w) and all(C.match(t) for t in q):
                    z = [re.match(r"^(trường hợp (?:không )?do điều kiện .+?|trường hợp điều kiện .+?) có (.+)$", t, re.I) for t in w]
                    if all(z):
                        for t, zz in zip(q, z):
                            c = C.match(t); addc("LOC " + c.group(1), zz.group(1), ids[i]); num[c.group(2)][zz.group(2)] += 1
                            first.setdefault((c.group(2), zz.group(2)), ids[i])
                        ok = True; frame["count"] += 1
            if not ok: rest.setdefault((p0, v0), []).append(ids[i])
def dump(d):
    for m in sorted(d):
        if len(d[m]) == 1:
            v = next(iter(d[m])); print(f"{m} > {v} x{d[m][v]}")
        else:
            print("!!", m)
            for v, n in d[m].most_common(): print(f"     {v} x{n} {first.get((m, v))}")
if mode == "lex": print(frame); dump(lex)
if mode == "cond": dump(cond)
if mode == "num": dump(num)
if mode == "rest":
    lo, hi = int(sys.argv[3]), int(sys.argv[4]); t = 0
    for (p, v), ii in rest.items():
        s = f"[{ii[0]}{'+%d' % (len(ii)-1) if len(ii) > 1 else ''}] {p}\n > {v}"
        t += len(s)
        if lo <= t < hi: print(s)
    print("TOTAL", t, frame)
