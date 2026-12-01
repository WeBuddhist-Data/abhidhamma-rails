# Final-scan fixes applied to the written Marathi pi-2 chapters (after finish.py --write).
# Each rule: (chapter glob, old, new, expected count, Pāli anchor / std entry). Logs to postfix-log.tsv.
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
CH = HERE.parents[4] / "AI_translation/marathi/pi-2-marathi-plain-rails_split_chapters"
RULES = [
    ("15-*", "##### हितकारकांचा विभाग", "##### कुशलांचा विभाग", 1, "Kusalavāro ^2-15-2-1-0; kusala = कुशल"),
    ("15-*", "##### हानिकारकांचा विभाग", "##### अकुशलांचा विभाग", 1, "Akusalavāro ^2-15-2-2-0; akusala = अकुशल"),
    ("15-*", "कामावचर हितकारकातून", "कामावचर कुशलातून", 1, "kāmāvacarakusalato; kusalato = कुशल"),
    ("*", "चुकीच्या दृष्टीचा अनुशय", "मिथ्या दृष्टीचा अनुशय", 2, "diṭṭhānusayo = मिथ्या दृष्टीचा अनुशय"),
    ("16-*", "संज्ञा व अनुभूतीचा निरोध", "संज्ञा व अनुभवाचा निरोध", 1, "saññāvedayitanirodha; vedayita = अनुभव"),
    ("16-*", "संज्ञा व अनुभूतीच्या निरोध", "संज्ञा व अनुभवाच्या निरोध", 2, "saññāvedayitanirodha; vedayita = अनुभव"),
    ("16-*", "न दुःखद न सुखद अनुभूतीसह", "न दुःखद न सुखद अनुभवासह", 1, "Adukkhamasukhasahagatā; as «न दुःखद न सुखद अनुभव» elsewhere"),
    ("6-*", "संज्ञा आणि ओळखीचा अभाव या दोन्हींच्या पलीकडील भव", "नैवसंज्ञानासंज्ञा भव", 1, "nevasaññānāsaññābhavo; member = नैवसंज्ञानासंज्ञा"),
    ("18-*", "सर्व इन्द्रियसुखांनी समृद्ध", "सर्व कामांनी समृद्ध", 1, "sabbakāmasamiddhino; kāma = काम (as Hindi)"),
]
log, bad = [], 0
for glob, old, new, exp, why in RULES:
    n = 0
    for f in sorted(CH.glob(glob + ".md")):
        t = f.read_text(encoding="utf-8")
        c = t.count(old)
        if c:
            n += c
            if "--write" in sys.argv:
                f.write_text(t.replace(old, new), encoding="utf-8")
    log.append(f"{n}\t{exp}\t{old}\t{new}\t{why}")
    if n != exp:
        bad += 1
        print("COUNT", n, "!=", exp, old)
(HERE / "postfix-log.tsv").write_text("found\texpected\told\tnew\twhy\n" + "\n".join(log) + "\n", encoding="utf-8")
print("rules", len(RULES), "count errors", bad, "written" if "--write" in sys.argv else "dry")
