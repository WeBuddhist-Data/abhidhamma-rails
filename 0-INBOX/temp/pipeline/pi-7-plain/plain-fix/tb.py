"""Termbase look-up (pi-7 Phase A; copied from ../../pi-6-plain/plain-fix/tb.py): the renderings of Pāli keys (regex on the key) in the plain termbases of
pi-1 / pi-2 (3-TRANSFORMATIONS), pi-3 / pi-4 / pi-5, pi-6 (their plain-out, the plain profile as approved) and pi-7 (in use), read
from the scratch copies made from those files (REF below). usage: tb.py REGEX [n] [hi|mr]"""
import sys, re, os, pathlib
REF = pathlib.Path(os.environ.get("PI7_REF", "/private/tmp/claude-501/s/842602543702/scratchpad/ref7"))
def tbs(lg):
    nm = {"hi": "hindi", "mr": "marathi"}[lg]
    return {k: REF / lg / f"pi-{k}-pali-{nm}-termbase-plain.md" for k in "1234567"}
def entries(p):
    out = {}
    for l in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"([^:{]+): \{(.*)\}\s*$", l)
        if m: out[m.group(1).strip()] = m.group(2)
    return out
if __name__ == "__main__":
    rx = re.compile(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    lg = sys.argv[3] if len(sys.argv) > 3 else "hi"
    for k, p in tbs(lg).items():
        e = entries(p); hits = [(a, b) for a, b in e.items() if rx.search(a)]
        for a, b in hits[:n]:
            print(f"{k} {a}: {b[:200]}")
        if len(hits) > n: print(f"{k}   … {len(hits)} keys")
