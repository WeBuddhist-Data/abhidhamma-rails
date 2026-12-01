"""Build the standard-term Marathi pi-2: step 2 (swap) from the backup of the plain chapters.
usage: make.py [--show=KEY,..|ALL] [--stage2] [--freeze] [--errs=N]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import engine, swap as SR


def build(show=()):
    data = load(SRC)
    P = pali_index()
    Pd = {i: BR.sub(" ", IDRE.sub("", c)) for _, b, _ in load(PALI) for i, c in b}
    rows, mm, errors = engine.run(SR.RULES, data, P, show=show, Pd=Pd)
    return data, rows, mm, errors


if __name__ == "__main__":
    import re as _re
    opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
    show = set(opts.get("show", "").split(",")) - {""}
    data, rows, mm, errors = build(show)
    for kind, key, n, exp, tp, ok in rows:
        print(f"{'OK ' if ok else 'BAD'} {kind:6} {key[:60]:60} {n:5d} / {exp}  pāli {tp}")
    print("mismatch rows", len(mm), "errors", len(errors))
    real = [e for e in errors if not _re.search(r"(?:applied )?\d+ != (?:expected )?(?:\d+|None)$", e)]
    for e in real[:int(opts.get("errs", 60))]: print("  ERR", e)
    if "freeze" in opts and not real:
        with open(HERE / "expected.py", "w", encoding="utf-8") as f:
            f.write('"""Expected change counts of swap.RULES (frozen after every mismatch was resolved; make.py stops if one differs)."""\n')
            f.write("EXPECTED = {\n" + "".join(f"    {k!r}: {n},\n" for _, k, n, _, _, _ in rows) + "}\n")
        print("frozen", len(rows))
    if "stage2" in opts:
        if errors: sys.exit("not written")
        save(data, STAGE2); print("written", STAGE2)
