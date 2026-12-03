"""For each family of the colleague's Marathi swap (../mr/swap.py): in Marathi pi-1 (the approved track), in blocks whose
Pāli has the term, how often the std (replacement) wording vs the plain (pattern) wording occurs. -> famcmp.tsv"""
import sys, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "mr"))
import swap as SR
from pi1 import segs_dir, segs_track, REPO
P = {i: re.sub(r"\[[^\]]*\]", " ", p).lower() for i, p in segs_dir(REPO / "AI_translation/pali/pi-1_split_chapters").items()}
T = segs_track(REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain.md")
CTL = re.compile(r"[\ue000-\uf8ff\u2060-\u206f\u200b-\u200f]")
out = ["key\tpali_blocks\tstd_hits\tplain_hits\tstd_words\tplain_example"]
for r in SR.RULES:
    if r.kind != "family": continue
    subs = list(r.subs) + list(getattr(r, "gsubs", []) or [])
    reps = [CTL.sub("", x) for _, x in subs if isinstance(x, str)]
    reps = [re.sub(r"\\d", "", x).strip() for x in reps if re.sub(r"\\d", "", x).strip()]
    ids = [i for i, p in P.items() if i in T and r.pali.count(p) > 0]
    sh = ph = 0; pex = ""
    for i in ids:
        t = T[i]
        if any(x in t for x in reps): sh += 1
        for rx, _ in subs:
            m = rx.search(t)
            if m:
                ph += 1; pex = pex or m.group(0); break
    out.append(f"{r.key}\t{len(ids)}\t{sh}\t{ph}\t{' | '.join(sorted(set(reps))[:4])}\t{pex}")
(HERE / "famcmp.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) - 1, "families")
