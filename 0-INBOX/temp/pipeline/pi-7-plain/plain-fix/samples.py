"""8 before / after samples for the report (written for pi-5, IDS for pi-6, 2026-12-07): for each block, a window of words around the
first changes (source = the backup plain chapters, after = out-pi1-fn/). Same file in ../plain-fix-mr/. usage: samples.py"""
import sys, re, pathlib, unicodedata, difflib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import LG, load, SRC   # noqa
nfc = lambda s: unicodedata.normalize("NFC", s)
IDS = ["7-U1", "7-1-2", "7-2-427", "7-8-29", "7-28-1", "7-30-1", "7-32-144", "7-33-1"]   # pi-7: paccaya list, frame, nānākkhaṇikā, bhavaṅga, gantha, nīvaraṇa, cittavippayutta, upādāna
A = {i: nfc(t) for _, bl, _ in load(SRC) for i, t in bl}
B = {i: nfc(t) for _, bl, _ in load(HERE / "out-pi1-fn") for i, t in bl}
out = []
for i in IDS:
    a, b = A[i].split(), B[i].split()
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    ops = [o for o in sm.get_opcodes() if o[0] != "equal"]
    if not ops:
        continue
    s = max(0, ops[0][1] - 6); e = min(len(a), s + 34)
    s2 = max(0, ops[0][3] - 6); e2 = min(len(b), s2 + 34 + (len(b) - len(a)) // 4)
    out += [f"- ^{i}", f"  - before: …{' '.join(a[s:e])}…", f"  - after: …{' '.join(b[s2:e2])}…"]
(HERE / f"samples-{LG}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) // 3, "samples ->", f"samples-{LG}.txt")
