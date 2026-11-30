"""Build the standard-term Hindi pi-1 chapters: step 2 (swap) and the scripted agreement, from the backup of the
plain chapters. usage: make_std.py [--show=KEY,..|ALL] [--stage2]   (--stage2 writes hi/stage2/)
The manual rework (step 3: rework.py, brackets, footnotes) runs on top of this in finish.py."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import engine, swap_rules as SR


def build(show=(), quiet=False):
    data = load(SRC)
    P = pali_index()
    Pd = {i: PB.BR.sub(" ", PB.IDRE.sub("", c)) for _, b, _ in load(PALI) for i, c in b}
    rows, mm, errors = engine.run(SR.RULES, data, P, show=show, Pd=Pd)
    return data, rows, mm, errors


if __name__ == "__main__":
    opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
    show = set(opts.get("show", "").split(",")) - {""}
    data, rows, mm, errors = build(show)
    for kind, key, n, exp, tp, ok in rows:
        print(f"{'OK ' if ok else 'BAD'} {kind:6} {key[:60]:60} {n:5d} / {exp}  pāli {tp}")
    print("mismatch blocks", len(mm), "errors", len(errors))
    for e in errors[:int(opts.get("errs", 60))]: print("  ERR", e)
    if "freeze" in opts and not errors:
        with open(pathlib.Path(__file__).resolve().parent / "expected.py", "w", encoding="utf-8") as f:
            f.write(SR.EXPECTED_DOC if hasattr(SR, "EXPECTED_DOC") else '"""Expected change counts of swap_rules.RULES (frozen; make_std.py stops if one differs)."""\n')
            f.write("EXPECTED = {\n" + "".join(f"    {k!r}: {n},\n" for _, k, n, _, _, _ in rows) + "}\n")
        print("frozen", len(rows))
    if SR.MISSING:
        print("rules without a frozen count:", SR.MISSING)
        if "stage2" in opts: sys.exit("not written")
    if "stage2" in opts:
        save(data, STAGE2); print("written", STAGE2)
