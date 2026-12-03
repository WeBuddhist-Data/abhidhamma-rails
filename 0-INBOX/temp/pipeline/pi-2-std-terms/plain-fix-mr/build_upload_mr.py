"""DRAFT build step for the uploaded Marathi pi-2 (as ../plain-fix/build_upload_hi.py and ../../pi-1-hi-review/build_upload_mr.py),
to run on the track copy 3-TRANSFORMATIONS/.../pi-2-marathi-plain.md once it is rebuilt (AI_translation/marathi keeps every
note inline):
  • the 7 reading variants (पाठभेद) become durchens [^dN]: «<Marathi lemma> ༼<editions in Marathi>༽ <the other reading in
    Marathi>», " | " between editions, the marker right after the lemma; definitions at the end, after the footnotes and a
    blank line;
  • the spelling notes (लेखनभेद) are dropped, with the space before them.
Footnote labels in the find strings are matched loosely (the final numbering may differ). With --check FILE_OR_DIR it only
checks that every find string occurs once there (the staged out-pi1-final/). usage: build_upload_mr.py [--check PATH] [--write]"""
import re, sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[5]
P = REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-2-marathi-plain.md"
SL, TH, KA, ALL = "श्रीलंकन आवृत्ती", "थाई आवृत्ती", "कंबोडियन आवृत्ती", "सर्व आवृत्त्या"
F = r"(?:\[\^f\d+\])?"     # a footnote marker that may stand inside the lemma
# (find regex, replacement with «@» for the marker, durchen)
D = [
    (r"खारट \[पाठभेद \(Sī\.\): lapilakaṃ; \(Ka\., Sī\.\): lampikaṃ\]", "खारट@",
     f"खारट ༼{SL}༽ लपिलक ༼{KA} | {SL}༽ लम्पिक"),
    (r"पेंढ्याची आग \[पाठभेद \(सर्व आवृत्त्यांमध्ये\): sakalikaggi\]", "पेंढ्याची आग@", f"पेंढ्याची आग ༼{ALL}༽ ढलप्यांची आग"),
    (r"“(प्रतीत्यसमुत्पादाचे" + F + r") विश्लेषण” \[पाठभेद \(Sī\., Syā\.\): paccayākāravibhaṅgo\]", r"“\1 विश्लेषण@”",
     f"प्रतीत्यसमुत्पादाचे विश्लेषण ༼{SL} | {TH}༽ प्रत्ययांच्या प्रकाराचे विश्लेषण"),
    (r"इतरांचे मन जाणण्याचे ज्ञान \[पाठभेद \(सर्व आवृत्त्यांमध्ये\): paricce; दीघ निकाय पाहा\]", "इतरांचे मन जाणण्याचे ज्ञान@",
     f"इतरांचे मन जाणण्याचे ज्ञान ༼{ALL}༽ इतरांच्या मनाला वेढून जाणण्याचे ज्ञान"),
    (r"साधनांचा वापर या नावाखाली \[पाठभेद \(Sī\.\): paccayapaṭisedhanasaṅkhātena\]", "साधनांचा वापर या नावाखाली@",
     f"साधनांचा वापर या नावाखाली ༼{SL}༽ साधने नाकारणे या नावाखाली"),
    (r"चित्ताचे घट्ट धरून ठेवणे \[पाठभेद \(Sī\., Ka\.\): paggahitattaṃ; धम्मांची गणना 1127\]", "चित्ताचे घट्ट धरून ठेवणे@",
     f"चित्ताचे घट्ट धरून ठेवणे ༼{SL} | {KA}༽ चित्ताला ताणून धरून ठेवणे"),
    (r"सम्यक मार्गाने गेलेले \[पाठभेद \(Ka\.\): samaggatā\]", "सम्यक मार्गाने गेलेले@", f"सम्यक मार्गाने गेलेले ༼{KA}༽ एकजूट असलेले"),
]


def build(t):
    assert "[^d" not in t, "already built"
    for i, (find, repl, _) in enumerate(D):
        assert len(re.findall(find, t)) == 1, find
        t = re.sub(find, repl.replace("@", f"[^N{i}]"), t)
    n_sp = len(re.findall(r" ?\[लेखनभेद[^\]]*\]", t))
    t = re.sub(r" ?\[लेखनभेद[^\]]*\]", "", t)
    assert "[पाठभेद" not in t and "[लेखनभेद" not in t
    order = []
    def num(m):
        order.append(m.group(1)); return f"[^d{len(order)}]"
    t = re.sub(r"\[\^N(\d+)\]", num, t)
    defs = "\n".join(f"[^d{k + 1}]: {D[int(i)][2]}" for k, i in enumerate(order))
    t = t.rstrip("\n") + "\n\n" + defs + "\n"   # a blank line between the footnote and durchen definitions (user, 2026-12-02)
    return t, n_sp, defs


if "--check" in sys.argv:
    p = pathlib.Path(sys.argv[sys.argv.index("--check") + 1])
    t = "".join(f.read_text(encoding="utf-8") for f in sorted(p.glob("*.md"))) if p.is_dir() else p.read_text(encoding="utf-8")
    t2, n_sp, defs = build(t)
    print(f"check {p.name}: durchens {len(D)}, spelling notes dropped {n_sp}")
    for line in defs.split("\n"):
        print("  ", line)
elif "--write" in sys.argv:
    t2, n_sp, defs = build(P.read_text(encoding="utf-8"))
    P.write_text(t2, encoding="utf-8", newline="")
    print("written", P.relative_to(REPO), f"durchens {len(D)}, spelling notes dropped {n_sp}")
