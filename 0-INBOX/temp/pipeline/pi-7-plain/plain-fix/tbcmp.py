"""(pi-7 copy of ../../pi-6-plain/plain-fix/tbcmp.py) Compare the pi-7 plain termbase (in use) key by key with the plain termbases of pi-1 … pi-6 (tb.py):
-> tbcmp-<lg>.tsv (key, pi-6 renderings, pi-1 … pi-6 renderings, the first earlier book with the key, same/differs).
usage: tbcmp.py [hi|mr]"""
import sys, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from tb import tbs, entries
lg = sys.argv[1] if len(sys.argv) > 1 else "hi"
E = {k: entries(p) for k, p in tbs(lg).items()}
def rend(v):
    return sorted({x.rsplit(":", 1)[-1].strip() for x in re.split(r";\s+(?=[^;:]*:)", v) if ":" in x})
rows = ["key\tpi7\tpi1\tpi2\tpi3\tpi4\tpi5\tpi6\tfirst\tstatus"]
st = {}
for k, v in E["7"].items():
    r5 = rend(v); prev = {b: rend(E[b][k]) for b in "123456" if k in E[b]}
    first = next((b for b in "123456" if b in prev), "")
    s = "new" if not first else ("same" if set(r5) <= set(sum(prev.values(), [])) else "differs")
    st[s] = st.get(s, 0) + 1
    rows.append("\t".join([k, " | ".join(r5)] + [" | ".join(prev.get(b, [])) for b in "123456"] + [first, s]))
out = pathlib.Path(__file__).resolve().parent / f"tbcmp-{lg}.tsv"
if lg == "mr": out = out.parent.parent / "plain-fix-mr" / f"tbcmp-{lg}.tsv"
out.write_text("\n".join(rows) + "\n", encoding="utf-8")
print(lg, len(rows) - 1, st, out.name)
