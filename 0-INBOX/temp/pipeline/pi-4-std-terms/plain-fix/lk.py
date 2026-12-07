"""Look up Hindi pi-1 / pi-2 / pi-3 plain (approved tracks) or pi-4 plain (backup) wording for a Pāli word.
usage: lk.py <pali regex> [hindi regex] [n] [--pi2|--pi3|--pi4]   (W=width; LANG_=mr for Marathi)"""
import sys, re, os, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from famcmp import segs_track, segs_dir, REPO, TR, NAME, LANG, track
args = [a for a in sys.argv[1:] if not a.startswith("--")]
prx = re.compile(args[0]); hrx = re.compile(args[1]) if len(args) > 1 and args[1] else None
n = int(args[2]) if len(args) > 2 else 6; w = int(os.environ.get("W", "90"))
k_ = "2" if "--pi2" in sys.argv else "3" if "--pi3" in sys.argv else "4" if "--pi4" in sys.argv else "1"
P = segs_dir(REPO / f"AI_translation/pali/pi-{k_}_split_chapters")
if k_ == "4":
    T = segs_dir(HERE.parent / f"backup-{LANG}-text/pi-4-{NAME}-plain-rails_split_chapters")
else:
    T = segs_track(track(k_))
k = tot = 0
for i, p in P.items():
    pl = re.sub(r"\[[^\]]*\]", " ", p).lower()
    pm = prx.search(pl)
    if pm and i in T and (hrx is None or hrx.search(T[i])):
        tot += 1
        if k >= n: continue
        print(f"^{i} P …{pl[max(0,pm.start()-50):pm.end()+50]}…".replace("\n", " "))
        t = T[i]
        if hrx:
            mm = hrx.search(t); print("   H …" + t[max(0, mm.start()-w):mm.end()+w].replace("\n", " ") + "…")
        else:
            print("   H " + t[:2*w].replace("\n", " "))
        k += 1
print("shown", k, "of", tot)
