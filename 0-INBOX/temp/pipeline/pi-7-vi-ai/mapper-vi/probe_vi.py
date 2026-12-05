"""Probe (read-only): Pāli, Vietnamese, keywords and the English values of keyword lines lo..hi of a part.

usage: python -I -X utf8 -B probe_vi.py PART lo hi [short]     (short: one line per segment, headings)
       python -I -X utf8 -B probe_vi.py find PART kw [n]       (the first n segments whose keywords contain kw)
"""
import pathlib
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import map_common_vi as M  # noqa: E402


def out(i, bid, kws, vi, pi, short):
    e = M.en(bid)
    if short:
        print(f"{i} [{bid}] PI: {pi.get(bid, '')} | VI: {vi.get(bid, '')} | KW: {', '.join(dict.fromkeys(kws))}"
              f" | EN: {[e.get(k) for k in dict.fromkeys(kws)]}")
    else:
        print(f"== {i} [{bid}]\n-- PI {pi.get(bid, '')}\n-- VI {vi.get(bid, '')}\n-- KW {kws}\n-- EN {e}")


if sys.argv[1] == "find":
    part, kw = sys.argv[2], sys.argv[3]
    n = int(sys.argv[4]) if sys.argv[4:] else 2
    vi, pi = M.read_vietnamese(part), M.read_pali(part)
    for i, (bid, kws) in enumerate(M.read_keywords(part)):
        if kw in kws:
            out(i, bid, kws, vi, pi, False)
            n -= 1
            if not n:
                break
else:
    part, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    short = "short" in sys.argv[4:]
    vi, pi = M.read_vietnamese(part), M.read_pali(part)
    for i, (bid, kws) in enumerate(M.read_keywords(part)):
        if lo <= i < hi:
            out(i, bid, kws, vi, pi, short)
