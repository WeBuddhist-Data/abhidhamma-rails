"""Build the standard-term Marathi pi-1: step 2 (swap) from the backup of the plain chapters.
usage: make.py [--show=KEY,..|ALL] [--stage2] [--freeze] [--upto=KEY]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import engine, swap as SR
try:
    from expected import EXPECTED
except ImportError:
    EXPECTED = {}
for _r in SR.RULES:
    if _r.expected is None:
        _r.expected = EXPECTED.get(_r.key)


def build(show=(), rules=None):
    data = load(SRC)
    P = pali_index()
    Pd = {i: PB.BR.sub(" ", PB.IDRE.sub("", c)) for _, b, _ in load(PALI) for i, c in b}
    rows, mm, errors = engine.run(rules or SR.RULES, data, P, show=show, Pd=Pd)
    return data, rows, mm, errors


if __name__ == "__main__":
    opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
    show = set(opts.get("show", "").split(",")) - {""}
    data, rows, mm, errors = build(show)
    for kind, key, n, exp, tp, ok in rows:
        print(f"{'OK ' if ok else 'BAD'} {kind:6} {key[:60]:60} {n:5d} / {exp}  pāli {tp}")
    unres = {}
    for e in errors:
        k = e.split(" ")[0]; unres[k] = unres.get(k, 0) + 1
    print("mismatch blocks", len(mm), "errors", len(errors), unres)
    for e in errors[:int(opts.get("errs", 0))]: print("  ERR", e)
    with open(pathlib.Path(__file__).resolve().parent / "mismatches.tsv", "w", encoding="utf-8") as f:
        f.write("rule\tblock\tpali\tmarathi\taction\treason\n")
        for r in mm: f.write("\t".join(map(str, r)) + "\n")
    if "freeze" in opts and not errors:
        with open(pathlib.Path(__file__).resolve().parent / "expected.py", "w", encoding="utf-8") as f:
            f.write('"""Expected change counts of rules.RULES, frozen after every mismatch was resolved (make.py stops if one differs)."""\n')
            f.write("EXPECTED = {\n" + "".join(f"    {k!r}: {n},\n" for _, k, n, _, _, _ in rows) + "}\n")
        print("frozen", len(rows))
    if "stage2" in opts:
        if errors: sys.exit("errors: not written")
        save(data, STAGE2); print("written", STAGE2)
