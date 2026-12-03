"""show.py REF [REF ...] [--cur]: the Pāli, the Marathi backup (or --cur: stage dir in PI3_SHOW), the Hindi final, per block."""
import sys, os, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import load, SRC, PALI, IDRE
args = [a for a in sys.argv[1:] if not a.startswith("--")]
P = {i: c for _, bl, _ in load(PALI) for i, c in bl}
M = {i: c for _, bl, _ in load(SRC) for i, c in bl}
HD = pathlib.Path(os.environ.get("PI3_DEV", ".")) / "hi"
H = {i: c for _, bl, _ in load(HD) for i, c in bl} if HD.exists() else {}
C = {}
if os.environ.get("PI3_SHOW"):
    C = {i: c for _, bl, _ in load(pathlib.Path(os.environ["PI3_SHOW"])) for i, c in bl}
for r in args:
    r = r.lstrip("^")
    print(f"=== {r}")
    print("PA:", P.get(r, "-").strip()); print("MR:", M.get(r, "-").strip())
    if C: print("NW:", C.get(r, "-").strip())
    if "--hi" in sys.argv: print("HI:", H.get(r, "-").strip())
