"""Look-up (pi-7 Phase A; copied from ../../pi-6-plain/plain-fix/lk.py): blocks of book K (1-6: the approved plain books, scratch copies; 7: the pi-7 plain
chapters, dev copy; d: a draft folder of this work, DIR env) whose Pāli matches a regex, with the window of the target text that
matches a second regex (or the block start). usage: lk.py LG K PALI_RX [TARGET_RX] [n]   (W=width)"""
import sys, re, os, pathlib
S = pathlib.Path("/private/tmp/claude-501/s/842602543702/scratchpad")
NM = {"hi": "hindi", "mr": "marathi"}
def segs_text(t):
    d, buf = {}, []
    for l in t.split("\n"):
        if not l.strip() or l.startswith("![[") or l.startswith("[^"):
            continue
        l = l.replace(" ↩️", "").replace("↩️", "")
        m = re.search(r" \^(\S+)\s*$", l)
        if m: d[m.group(1)] = "\n".join(buf + [l]); buf = []
        else: buf.append(l)
    return d
def segs_dir(folder):
    d = {}
    for f in sorted(pathlib.Path(folder).glob("*.md")):
        d.update(segs_text(f.read_text(encoding="utf-8")))
    return d
def book(lg, k):
    if k == "7": return segs_dir(S / "pi7dev" / lg), segs_dir(S / "pi7dev" / "pa")
    if k == "d": return segs_dir(os.environ["DIR"]), segs_dir(S / "pi7dev" / "pa")
    t = (S / "ref7" / lg / f"pi-{k}-{NM[lg]}-plain.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]
    return segs_text(t), segs_dir(S / "ref7" / f"pa{k}")
if __name__ == "__main__":
    a = [x for x in sys.argv[1:]]
    lg, k, prx = a[0], a[1], re.compile(a[2], re.I)
    hrx = re.compile(a[3]) if len(a) > 3 and a[3] else None
    n = int(a[4]) if len(a) > 4 else 6; w = int(os.environ.get("W", "70"))
    T, P = book(lg, k); shown = tot = 0
    for i, p in P.items():
        pl = re.sub(r"\[[^\]]*\]", " ", p)
        pm = prx.search(pl)
        if not pm or i not in T: continue
        t = T[i]
        hm = hrx.search(t) if hrx else None
        if hrx and not hm: continue
        tot += 1
        if shown >= n: continue
        shown += 1
        print(f"^{i} P …{pl[max(0, pm.start()-w):pm.end()+w]}…".replace("\n", " "))
        print("    T …" + (t[max(0, hm.start()-w):hm.end()+w] if hm else t[:2*w]).replace("\n", " ") + "…")
    print("shown", shown, "of", tot)
