"""Marathi termbase look-up: renderings of Pāli keys (regex, start of key) in the pi-1 / pi-2 plain termbases (AI_translation),
the pi-3 plain-profile termbase (../../pi-3-std-terms/plain-out), pi-4 plain (backup) and pi-4 std. usage: tbl.py REGEX [n]"""
import sys, re, pathlib
H = pathlib.Path(__file__).resolve().parent.parent; R = H.parents[3]
TB = {"1": R / "AI_translation/marathi/pi-1-pali-marathi-termbase-plain.md",
      "2": R / "AI_translation/marathi/pi-2-pali-marathi-termbase-plain.md",
      "3": H.parent / "pi-3-std-terms/plain-out/AI_translation/marathi/pi-3-pali-marathi-termbase-plain.md",
      "4p": H / "backup-mr-plain/pi-4-pali-marathi-termbase-plain.md", "4s": H / "pi-4-pali-marathi-termbase-std.md"}
if __name__ == "__main__":
    rx = re.compile(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    for k, p in TB.items():
        hits = [l for l in p.read_text(encoding="utf-8").splitlines() if rx.match(l)]
        for l in hits[:n]:
            print(f"{k:2} {l[:170]}")
