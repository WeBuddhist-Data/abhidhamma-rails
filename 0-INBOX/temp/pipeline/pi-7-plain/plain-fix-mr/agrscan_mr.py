"""(pi-7 copy, 2026-12-08: «परामर्श» f->m and «महाभूत» m->n added.) (pi-6 copy, 2026-12-07: «नाम» f->n and the X-इन्द्रिय compounds added.) Marathi pi-5 plain: agreement scan around the nouns whose gender changed (written for pi-5). For every direct
occurrence of a new noun: the variable word right before it, and the predicate words after it up to the boundary or the
first finite verb, whose ending is that of the OLD gender and not of the new one (mgswap tables). A hit is a place to read,
not an error (the word may agree with another noun). usage: agrscan_mr.py [DIR] [--ctx]"""
import sys, re, pathlib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import load, mask
import mgswap as g
D = pathlib.Path([a for a in sys.argv[1:] if not a.startswith("--")][0]) if [a for a in sys.argv[1:] if not a.startswith("--")] else pathlib.Path(__file__).resolve().parent / "out-pi1"
L = g.L
NOUNS = {  # new noun (direct form) -> (old gender, new gender)
    "धम्म": "fm", "विज्ञान": "fn", "संस्कार": "fm", "इन्द्रिय": "fn", "उपेक्षा": "mf", "चेतना": "mf", "प्रीती": "mf",
    "विचिकित्सा": "mf", "स्त्यान": "mn", "औद्धत्य": "fn", "योग": "nm", "ग्रन्थ": "fm", "नीवरण": "mn", "नीवरणे": "mn",
    "आलम्बन": "mn", "धातू": "nm", "अविद्या": "nf", "भव": "nm", "हेतू": "nm", "व्यापाद": "fm", "शील": "mn",
    "पृथग्जन": "fm", "प्रतीत्यसमुत्पाद": "fm", "स्प्रष्टव्य": "mn", "कौकृत्य": "mn", "अनपत्राप्य": "fn",
    "शीलव्रतपरामर्श": "nm", "विज्ञाने": "fn", "नाम": "fn", "परामर्श": "fm", "महाभूत": "mn"}
rx = re.compile(r"(?<![%s\-])(?:[%s]+-(?=इन्द्रिय))?(%s)(?:ही)?(?![%s\-])" % (L, L, "|".join(sorted(NOUNS, key=len, reverse=True)), L))
hits = collections.Counter(); ex = {}
for ch, bl, _ in load(D):
    for i, t in bl:
        m_, _r = mask(t)
        for m in rx.finditer(m_):
            go, gn = NOUNS[m.group(1)]
            after = m_[m.end():]
            if g.SEPPOST.match(after): continue
            b = re.search(g.BOUND, after); lim = b.start() if b else len(after)
            f = re.search(g.FIN, after[:lim]); lim = f.end() if f else lim
            ws = [("post", w) for w in g.WORD.findall(after[:lim])]
            bw = g.WORD.findall(m_[max(0, m.start() - 40):m.start()])
            if bw and not m_[:m.start()].endswith(("“", "”", ",", "…")): ws.append(("pre", bw[-1]))
            for side, w in ws:
                if side == "post" and (w.endswith(("चा", "ची", "चे", "च्या")) or w in g.SAI or w.startswith(("अस", "अश")) and len(w) <= 3):
                    continue
                if g.agree(w, go, gn, gen=(side == "pre")) and not g.agree(w, gn, go, gen=(side == "pre")):
                    k = (m.group(1), side, w); hits[k] += 1
                    ex.setdefault(k, (i, m_[max(0, m.start() - 45):m.end() + 50].replace("\n", " ")))
print(sum(hits.values()), "hits,", len(hits), "distinct")
for k, v in hits.most_common():
    print(v, *k, "|", ex[k][0], ex[k][1] if "--ctx" in sys.argv else "")
