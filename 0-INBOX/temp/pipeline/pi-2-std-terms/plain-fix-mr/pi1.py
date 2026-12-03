"""Look up Marathi pi-1 (the approved track, bd35ac40) and pi-2 (plain backup / colleague std) wording for a Pāli word.
usage: pi1.py <pali regex> [marathi regex] [n] [--pi2] [--std]"""
import sys, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[4]
def segs_track(p):
    t = p.read_text(encoding="utf-8").split("\n---\n", 1)[1]
    d = {}
    for l in t.split("\n"):
        m = re.search(r" \^(\S+)$", l)
        if m and not l.startswith("![["): d[m.group(1)] = d.get(m.group(1), "") + l
    return d
def segs_dir(folder):
    d = {}
    for f in sorted(folder.glob("*.md")):
        for c in re.findall(r".*?\^[0-9A-Za-z-]+[ \t]*(?:\n|$)", f.read_text(encoding="utf-8"), re.S):
            m = re.search(r"\^([0-9A-Za-z-]+)[ \t]*\n?$", c); d[m.group(1)] = c.strip()
    return d
def main():
  args = [a for a in sys.argv[1:] if not a.startswith("--")]
  prx = re.compile(args[0]); mrx = re.compile(args[1]) if len(args) > 1 and args[1] else None
  n = int(args[2]) if len(args) > 2 else 6
  if "--pi2" in sys.argv or "--std" in sys.argv:
      P = segs_dir(REPO / "AI_translation/pali/pi-2_split_chapters")
      T = segs_dir(HERE.parent / "backup-mr-plain/pi-2-marathi-plain-rails_split_chapters") if "--pi2" in sys.argv else segs_dir(REPO / "AI_translation/marathi/pi-2-marathi-plain-rails_split_chapters")
  else:
      P = segs_dir(REPO / "AI_translation/pali/pi-1_split_chapters")
      T = segs_track(REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain.md")
  k = 0
  for i, p in P.items():
      if prx.search(p.lower()) and i in T and (mrx is None or mrx.search(T[i])):
          w = int(__import__("os").environ.get("W", "160"))
          pm = prx.search(p.lower()); print(f"^{i} PALI …{p[max(0,pm.start()-60):pm.end()+60]}…".replace("\n", " "))
          if mrx:
              mm = mrx.search(T[i]); print("   MR …" + T[i][max(0, mm.start()-w):mm.end()+w].replace("\n", " ") + "…")
          else:
              print("   MR " + T[i][:2*w].replace("\n", " "))
          k += 1
          if k >= n: break
  print("shown", k)

if __name__ == "__main__":
    main()
