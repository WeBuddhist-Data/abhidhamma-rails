"""Termbase use per block (2026-12-02): for each one-sense termbase entry, the root blocks that contain the Pāli
form; does the Hindi block carry the rendering (every «…» part, its last letter dropped for inflection)?"""
import re, sys, pathlib, collections
tr_p, rt_p, tb_p = sys.argv[1:4]
def body(p):
    t = pathlib.Path(p).read_text(encoding="utf-8"); return t[t.index("\n---\n", 4) + 5:]
def blocks(t):
    out, acc = {}, []
    for line in t.split("\n"):
        if line.startswith("![[") or re.match(r"\[\^[fd]\d+\]: ", line): continue
        m = re.search(r"\s\^([0-9A-Za-z][\w-]*)\s*$", line)
        if m: acc.append(line[:m.start()]); out[m.group(1)] = " ".join(acc); acc = []
        else: acc.append(line)
    return out
TB, RB = blocks(body(tr_p)), blocks(body(rt_p))
RBl = {k: " " + re.sub(r"[^\wāīūṃṅñṭḍṇḷ]+", " ", v.lower()) + " " for k, v in RB.items()}
res = []
for line in pathlib.Path(tb_p).read_text(encoding="utf-8").split("\n"):
    m = re.match(r"^([^:{]+): \{(.*)\}\s*$", line)
    if not m: continue
    senses = m.group(2).split("; ")
    if len(senses) != 1: continue
    pali = m.group(1).strip().lower(); r = senses[0].rsplit(": ", 1)[-1].strip()
    parts = [p.strip() for p in r.split("…") if p.strip()]
    stems = [p[:-1] if len(p) > 3 else p for p in parts]
    hits = [k for k, v in RBl.items() if f" {pali} " in v]
    if len(hits) < 3: continue
    miss = [k for k in hits if not all(s in TB.get(k, "") for s in stems)]
    if len(miss) / len(hits) > 0.25:
        res.append((len(miss), len(hits), pali, r, miss[:6]))
res.sort(reverse=True)
print(f"one-sense entries whose rendering is missing in more than a quarter of the blocks: {len(res)}")
for x in res[:40]:
    print(f"  {x[0]}/{x[1]}  {x[2]} -> {x[3]}  e.g. {x[4]}")
