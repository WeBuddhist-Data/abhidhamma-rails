"""Cuts of a marked track that fall mid-phrase (the word before ↩️ ends without punctuation) where the Pāli piece with
the same index ends a clause. usage: midcheck.py <track> [<old track>]"""
import re, sys
P = "।॥.,;:?!–”’\"')»…"
M = " ↩️"
def segs(f):
    t = open(f, encoding="utf-8").read().split("\n---\n", 1)[1]
    d = {}
    for p in t.split("\n\n"):
        m = re.search(r" \^([\w-]+)$", p)
        if m and not p.startswith(("#", "![[", "[^")):
            d[m.group(1)] = p
    return d
def ends(p):
    return [re.sub(r"\[\^[^\]]+\]", "", re.findall(r"\S+$", x)[0]) for x in p.split(M)[:-1]]
def clause(w):
    return w[-1:] in P or w.endswith("पे०…")
pali = segs("1-SOURCES/Text/pi-3.md")
def bad(f):
    out = []
    for i, p in segs(f).items():
        if M not in p: continue
        for k, (a, b) in enumerate(zip(ends(pali[i]), ends(p))):
            if clause(a) and not clause(b):
                out.append((i, k, a, b))
    return out
if __name__ == "__main__":
    new = bad(sys.argv[1])
    print(len(new), "cuts mid-phrase where the Pāli piece ends a clause")
    if len(sys.argv) > 2:
        old = bad(sys.argv[2]); print("old track:", len(old))
    for x in new[:int(sys.argv[3]) if len(sys.argv) > 3 else 60]:
        print("  ", *x)
