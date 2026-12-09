"""Print pi-1/2/3 rows (book, pali, term, rx, excl, note) whose term matches any of the given substrings. Scratch."""
import importlib.util, sys
P = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/"
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
keys = sys.argv[1:]
for b in (1, 2, 3):
    mod = load(f"b{b}", P + f"pi-{b}-vi-std-footnotes/build_list.py")
    for r in mod.R:
        if any(k in r["term"] or k in r["pali"] for k in keys):
            print(f"pi-{b} | {r['pali']} | {r['term']} | rx={r['rx']} | excl={r['excl']} | {r['fn']}")
