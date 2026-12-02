"""Second look (2026-12-02): footnote first use (own word excluded), variant notes beside the Pāli durchen,
termbase use per block. usage: review2.py <translation.md> <root.md> <termbase.md>"""
import re, sys, pathlib, collections
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import importlib.util
tr_p, rt_p, tb_p = sys.argv[1:4]
def body(p):
    t = pathlib.Path(p).read_text(encoding="utf-8"); return t[t.index("\n---\n", 4) + 5:]
tr, rt = body(tr_p), body(rt_p)
BIDM = re.compile(r"\s\^([0-9A-Za-z][\w-]*)\s*$", re.M)
def blocks(t):
    out, acc = collections.OrderedDict(), []
    for line in t.split("\n"):
        if line.startswith("![[") or re.match(r"\[\^[fd]\d+\]: ", line): continue
        m = re.search(r"\s\^([0-9A-Za-z][\w-]*)\s*$", line)
        if m:
            acc.append(line[:m.start()]); out[m.group(1)] = "\n".join(x for x in acc if x.strip()); acc = []
        else: acc.append(line)
    return out
TB, RB = blocks(tr), blocks(rt)
defs = dict(re.findall(r"^\[\^f(\d+)\]: (.*)$", tr, re.M))
run = re.sub(r"^#.*$", lambda m: " " * len(m.group(0)), tr, flags=re.M)
run = re.sub(r"!\[\[[^\]]*\]\]", lambda m: " " * len(m.group(0)), run)
print("== footnoted term in running text before its marker (the marked word itself excluded)")
for k, d in defs.items():
    q = re.match(r"(?:यहाँ|येथे) “([^”]+)”", d)
    term = q.group(1) if q else None
    mpos = tr.find(f"[^f{k}]")
    ws = max(run.rfind(c, 0, mpos) for c in " \n(") + 1
    if not term:
        continue
    hit = re.search(r"(?<![\u0900-\u097F])" + re.escape(term), run[:ws])
    if hit:
        a = BIDM.search(tr, hit.start()).group(1); b = BIDM.search(tr, mpos).group(1)
        print(f"  f{k} «{term}»: first at ^{a} «…{tr[max(0,hit.start()-30):hit.end()+20]}…»; marker at ^{b} «…{tr[max(0,ws-20):mpos+6]}»".replace("\n", " "))
print("\n== variant notes beside the Pāli durchen")
NOTE = re.compile(r"\[((?:वर्तनी-भेद|पाठभेद|लेखनभेद)[^\]]*)\]")
rdefs = dict(re.findall(r"^\[\^d(\d+)\]: (.*)$", rt, re.M))
rows = []
for k, v in TB.items():
    notes = NOTE.findall(v)
    ds = [rdefs[x] for x in re.findall(r"\[\^d(\d+)\]", RB.get(k, ""))]
    if k == "1-1-3-1-0":
        ds = ["(heading, inline in the Pāli) " + re.search(r"\[[^\]]*\]", RB[k]).group(0)]
    for i, n in enumerate(notes):
        rows.append((k, n, ds[i] if i < len(ds) else "?"))
for k, n, d in rows:
    print(f"  ^{k}\t{n}\t||\t{d}")
