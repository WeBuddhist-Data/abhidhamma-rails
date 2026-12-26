"""Termbase check: does each Pāli keyword's locked term stand in its block's English?

usage: python -I -X utf8 -B adherence_en.py <english.md> [max lines]
Matches word by word (plural and verb endings ignored, articles skipped); " … " in a term may hold other words.
A miss is a prompt to look, not always an error: the Pāli may leave a word to the sentence frame.
"""
import collections
import pathlib
import re
import sys

R = pathlib.Path(__file__).resolve().parents[5]
TB = {}
for l in (R / "AI_translation/english/pi-7-pali-english-termbase-plain.md").read_text(encoding="utf-8").splitlines():
    h, b = l.rstrip("}").split(": {", 1)
    TB[h] = [s.split(": ", 1)[1] for s in b.split("; ")]
KW = {}
for l in (R / "AI_translation/pali/pi-7-keywords-by-reference-pali-plain.md").read_text(encoding="utf-8").splitlines():
    i, r = l.split("] ", 1)
    KW[i[1:]] = list(dict.fromkeys(r.split(", ")))
IRR = {"arise": "arose arisen", "give": "gave given", "take": "took taken", "undertake": "undertook undertaken", "break": "broke broken",
       "speak": "spoke spoken", "go": "went gone", "see": "saw seen", "know": "knew known", "tell": "told", "draw": "drew drawn", "lie": "lies lying",
       "person": "people", "this": "these", "foster": "fosters"}


def toks(t):
    t = re.sub(r"\[variant[^\]]*\]", " ", t.lower()).replace("-", " ")
    return [w for w in re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)?", t) if w not in ("the", "a", "an")]


def same(w, t):
    return (t in (w, w + "s", w + "es", w + "d", w + "ed", w + "ing", w + "'s", w + "s'") or t in IRR.get(w, "").split()
            or (w.endswith("y") and t == w[:-1] + "ies") or (w.endswith("e") and t == w[:-1] + "ing") or (w[-1:] == "n" and t == w[:-1]))


def present(term, tk):
    pos = 0
    for piece in term.split(" … "):
        ws = toks(piece)
        pos = next((i + len(ws) for i in range(pos, len(tk) - len(ws) + 1) if all(same(w, tk[i + j]) for j, w in enumerate(ws))), -1)
        if pos < 0:
            return False
    return True


text, buf = {}, []
for line in open(sys.argv[1], encoding="utf-8-sig").read().splitlines():
    if line.strip():
        buf.append(line)
        m = re.search(r"\^([0-9A-Za-z-]+)\s*$", line)
        if m:
            text[m[1]] = toks(" ".join(buf)[: -len(m[0])])
            buf = []
n, miss = 0, collections.OrderedDict()
for i, tk in text.items():
    for kw in KW.get(i, []):
        terms = TB.get(kw.lower())
        if not terms:
            continue
        n += 1
        if not any(present(t, tk) or all(any(same(w, x) for x in tk) for w in toks(t.replace("…", " "))) for t in terms):
            miss.setdefault((kw.lower(), " / ".join(terms)), []).append(i)
print(f"keywords checked {n}, terms not found {sum(map(len, miss.values()))} ({len(miss)} different)")
for (k, t), ids in list(miss.items())[: int(sys.argv[2]) if len(sys.argv) > 2 else 60]:
    print(f"  {k} = {t}: {len(ids)}x, e.g. ^{ids[0]}")
