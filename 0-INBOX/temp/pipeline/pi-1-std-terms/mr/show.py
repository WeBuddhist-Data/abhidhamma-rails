"""show.py ID...: the block after agree.py, the Pāli, and (with H=1) the Hindi std text."""
import sys, pathlib, re, os
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import agree
data = load(STAGE2); agree.run(data)
M = {i: t for _, bl, _ in data for i, t in bl}
P = pali_raw()
H = {i: c for _, bl, _ in load(REPO / "AI_translation/hindi/pi-1-hindi-plain-rails_split_chapters") for i, c in bl} if os.environ.get("H") else {}
for i in sys.argv[1:]:
    print("=== ", i); print("P:", P[i]); print("M:", M[i].strip())
    if H: print("H:", H[i].strip())
