"""Per substitution of each pi-4 Hindi swap family: in pi-1 / pi-2 / pi-3 plain (famcmp.refs), blocks whose Pāli has the
term: how many have the std word (replacement) and how many the plain wording (pattern). -> famsub.tsv"""
import sys, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hi")); sys.path.insert(0, str(HERE))
import swap_rules as SR
from famcmp import refs, CTL
from common import load, SRC, pali_index
PP = refs()
P4 = pali_index(); D4 = {i: c for _, bl, _ in load(SRC) for i, c in bl}
out = ["key\tsub\tplain_rx\tstd\tpi4_plain\tpi1 std/plain\tpi2 std/plain\tpi3 std/plain"]
for r in SR.RULES:
    if r.kind != "family": continue
    for j, (rx, rep) in enumerate(r.subs):
        std = re.sub(r"\\\d", "", CTL.sub("", rep)).strip() if isinstance(rep, str) else "(fn)"
        cells = []
        for k, (P, T) in [("4", (P4, D4))] + [(k, PP[k]) for k in "123"]:
            ids = [i for i, p in P.items() if i in T and r.pali.count(p) > 0]
            s = sum(1 for i in ids if std and std in T[i]); p = sum(1 for i in ids if rx.search(T[i]))
            cells.append(str(p) if k == "4" else f"{s}/{p}")
        out.append(f"{r.key}\t{j}\t{rx.pattern[-40:]}\t{std}\t" + "\t".join(cells))
(HERE / "famsub.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) - 1)
