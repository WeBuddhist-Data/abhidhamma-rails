"""Look up Marathi pi-1 / pi-2 (approved tracks) or pi-3 plain wording for a Pāli word.
usage: lk.py <pali regex> [hindi regex] [n] [--pi2|--pi3]   (W=width)"""
import sys, re, os, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "plain-fix")); from famcmp import segs_track, segs_dir, REPO
TR = REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
prx = re.compile(args[0]); hrx = re.compile(args[1]) if len(args) > 1 and args[1] else None
n = int(args[2]) if len(args) > 2 else 6; w = int(os.environ.get("W", "90"))
k_ = "2" if "--pi2" in sys.argv else "3" if "--pi3" in sys.argv else "1"
P = segs_dir(REPO / f"AI_translation/pali/pi-{k_}_split_chapters")
T = segs_dir(HERE.parent / "backup-mr-text/pi-3-marathi-plain-rails_split_chapters") if k_ == "3" else segs_track(TR / f"pi-{k_}-marathi-plain.md")
k = 0
for i, p in P.items():
    pl = re.sub(r"\[[^\]]*\]", " ", p).lower()
    pm = prx.search(pl)
    if pm and i in T and (hrx is None or hrx.search(T[i])):
        print(f"^{i} P …{pl[max(0,pm.start()-50):pm.end()+50]}…".replace("\n", " "))
        t = T[i]
        if hrx:
            mm = hrx.search(t); print("   H …" + t[max(0, mm.start()-w):mm.end()+w].replace("\n", " ") + "…")
        else:
            print("   H " + t[:2*w].replace("\n", " "))
        k += 1
        if k >= n: break
print("shown", k)
