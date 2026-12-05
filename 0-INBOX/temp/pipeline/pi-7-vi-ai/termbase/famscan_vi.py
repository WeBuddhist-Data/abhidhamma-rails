"""Family scan for the pi-7 Vietnamese termbase (read-only; prints to the console).

Groups every sense by its English tag with the grammar label "(...)" stripped, and lists the groups
whose chosen terms (decision, else the single candidate) differ. Use: python -I -X utf8 -B famscan_vi.py
"""
import collections, importlib.util, pathlib, re, sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("tb", HERE / "tb_tool_vi.py")
tb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tb)

ss, dec = tb.senses(), tb.decisions()
groups = collections.defaultdict(list)
for hw, s in ss:
    for i, (tag, cands) in enumerate(s):
        key = f"{hw}|{i}"
        term = dec[key][0] if key in dec else cands[0]
        g = re.sub(r"\s*\([^()]*\)\s*$", "", tag).strip()
        groups[g].append((hw, i, term))
n = 0
for g, items in sorted(groups.items()):
    terms = {t for _, _, t in items}
    if len(terms) > 1:
        n += 1
        print(f"## {g}")
        for hw, i, t in items:
            print(f"    {hw}|{i}\t{t}")
print(f"{n} tag groups with more than one term")
