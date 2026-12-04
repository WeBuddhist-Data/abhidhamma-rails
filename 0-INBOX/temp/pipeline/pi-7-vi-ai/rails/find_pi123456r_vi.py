# pi-7 copy (2026-11-28) of pi-6-vi-ai/rails/find_pi12345r_vi.py, books pi-1 … pi-6; reads only Pāli and approved Vietnamese RAILS
"""Helper: find a Pāli regex in the pi-1 … pi-6 Pāli split chapters and print the same non-empty line of the
approved Vietnamese RAILS (never the zero-shot, never the reference).

usage: python -I -X utf8 -B find_pi123456r_vi.py <regex> [books: any of 1..6, e.g. 123456] [max_hits] [maxchars]
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails")
BOOKS = {
    b: (ROOT / f"AI_translation/pali/pi-{b}_split_chapters",
        ROOT / f"AI_translation/vietnamese/pi-{b}-vietnamese-plain-rails_split_chapters")
    for b in "123456"
}


def lines(p):
    return [ln for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]


def main():
    pat = re.compile(sys.argv[1])
    books = sys.argv[2] if len(sys.argv) > 2 else "123456"
    maxhits = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    maxc = int(sys.argv[4]) if len(sys.argv) > 4 else 600
    hits = 0
    for b in books:
        pdir, vdir = BOOKS[b]
        for pf in sorted(pdir.glob("*.md")):
            vf = vdir / pf.name
            if not vf.exists():
                continue
            pl, vl = lines(pf), lines(vf)
            for i, ln in enumerate(pl):
                m = pat.search(ln)
                if not m:
                    continue
                s = max(0, m.start() - 120)
                print(f"[pi-{b} {pf.name} line {i + 1}]")
                print("  PI:", ln[s:s + 360])
                v = vl[i] if i < len(vl) else "<missing>"
                print("  VI:", v[:maxc])
                hits += 1
                if hits >= maxhits:
                    return


if __name__ == "__main__":
    main()
