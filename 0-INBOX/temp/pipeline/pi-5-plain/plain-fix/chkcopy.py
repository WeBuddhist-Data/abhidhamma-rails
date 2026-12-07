"""pi-5 copy (2026-12-07, unchanged) of ../../pi-4-std-terms/plain-fix/chkcopy.py. Footnote-free copy of a draft for the check scripts (unchanged): «[^fN]» markers and «[^fN]: …» definitions removed,
«…पे०…» folded back to «…» (check_text / align_check count «…» against the Pāli «…pe…»). usage: chkcopy.py SRC DST"""
import sys, re, pathlib
src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); dst.mkdir(parents=True, exist_ok=True)
n_m = n_d = n_pe = 0
for p in sorted(src.glob("*.md")):
    t = p.read_text(encoding="utf-8")
    t, k = re.subn(r"(?m)^\[\^f\d+\]: .*\n?", "", t); n_d += k
    t, k = re.subn(r"\[\^f\d+\]", "", t); n_m += k
    n_pe += t.count("…पे०…"); t = t.replace("…पे०…", "…")
    t = re.sub(r"\n{3,}", "\n\n", t).rstrip("\n") + "\n"
    (dst / p.name).write_text(t, encoding="utf-8")
print(dst.name, "markers", n_m, "definitions", n_d, "…पे०… folded", n_pe)
