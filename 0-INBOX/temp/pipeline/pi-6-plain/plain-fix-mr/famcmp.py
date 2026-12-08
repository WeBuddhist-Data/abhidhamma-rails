"""famcmp-<lg>.tsv: one row per term family of the pi-6 plain re-run (rules_<lg>.py). pi-6 copy (2026-12-07) of
../../pi-5-plain/plain-fix/famcmp.py with pi-5's approved plain book added to the counts and the pi-6 choices / decisions.
Same file in ../plain-fix-mr/ (the language from common.LG).
Columns: the plain pi-6 form and the proposed form (the family's first substitution, regex shown plainly), how often each
appears in the approved plain books pi-1 / pi-2 / pi-3 / pi-4 / pi-5 (plain / proposed), the source, the count applied in
out-pi1 (log-pi1.tsv), «choice» where a verdict had to be made, and one sample (block, before -> after). Then the rows for the
decisions without a family (DECIDE below). usage: famcmp.py"""
import sys, re, csv, pathlib, unicodedata
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import LG, load, SRC, pali_index, REPO   # noqa
rules = __import__("rules_" + LG)
P = pali_index()
NAME = {"hi": ("hi-Contemporary-Hindi-Abhidhamma", "hindi"), "mr": ("mr-Contemporary-Marathi-Abhidhamma", "marathi")}[LG]
INB = REPO / "0-INBOX/temp/pipeline"
BOOKS = [REPO / f"3-TRANSFORMATIONS/Translations/{NAME[0]}/pi-{k}-{NAME[1]}-plain.md" for k in (1, 2)] + \
        [INB / f"pi-{k}-std-terms/plain-out/3-TRANSFORMATIONS/Translations/{NAME[0]}/pi-{k}-{NAME[1]}-plain.md" for k in (3, 4)] + \
        [INB / f"pi-5-plain/plain-out/3-TRANSFORMATIONS/Translations/{NAME[0]}/pi-5-{NAME[1]}-plain.md"]
nfc = lambda s: unicodedata.normalize("NFC", s)
TXT = [nfc(b.read_text(encoding="utf-8")) for b in BOOKS]


def show(rx):
    """a regex pattern as a readable form"""
    s = rx.pattern if hasattr(rx, "pattern") else rx
    s = re.sub(r"\(\?<?[=!](?:[^()]|\([^()]*\))*\)", "", s)        # lookarounds
    s = re.sub(r"\(\?:([^()|]*)\)\?", r"(\1)", s)
    s = re.sub(r"\(\?:", "(", s).replace("\\S+", "X").replace("\\", "")
    return nfc(s)


def probe(form):
    """a plain string to count in the books: the form without regex parts and backrefs"""
    f = re.sub(r"\([^()]*\)\??|\\\d|[\[\]?*+]", "", form).strip(" -")
    return f if len(f) >= 2 else None


def cnt(s):
    return "/".join(str(t.count(s)) for t in TXT) if s else "-"


log = {r["rule"]: r for r in csv.DictReader(open(HERE / "log-pi1.tsv", encoding="utf-8"), delimiter="\t") if r["kind"] == "family"}
src = {}
for _, bl, _ in load(SRC):
    for i, t in bl:
        src[i] = nfc(t)
out = {}
for _, bl, _ in load(HERE / "out-pi1"):
    for i, t in bl:
        out[i] = nfc(t)

CHOICE = {   # families where a verdict was made (key prefix -> why)
    "anāgāmī": "pi-4 settled (Hindi; the Marathi keeps «पुन्हा न परतणारा» as Marathi pi-1 / pi-2 / pi-4)",
    "nāma": "pi-1 / pi-2 «नाम»; Marathi: «मानसिक घटना» = nāmaṃ (sg) -> «नाम», the adjective -> «नामाचा …»",
    "paṇṇatti": "Hindi: pi-1 «नामकरण» (pi-5 approved; the plain «शब्दावली»); Marathi keeps «वर्णन» (pi-1 .. pi-5)",
    "vokāra": "pi-5 approved «… समूह(ों) वाला भव» / «… समूह असलेला भव» (khandha stays «समूह» in the vokāra)",
    "saṅkhāra: the three": "pi-2 «संस्कार»; Hindi «शरीर / वाणी / चित्त का संस्कार» (pi-2); Marathi keeps the plain's sense «…ला घडवणारा संस्कार» (pi-2 had «…द्वारे घडणारा संस्कार», the paṭiccasamuppāda sense)",
    "saṅkhāra (pi-1)": "pi-1 संस्कार; the bare «रचना» of the saṅkhārayamaka too",
    "indriya": "pi-1 X-इन्द्रिय; the three lokuttara «… की इन्द्रिय» / «…चे इन्द्रिय» (pi-1 / pi-2; pi-5 Hindi had «पूर्ण ज्ञान-इन्द्रिय»)",
    "bhava": "not «अस्तित्व के लोकों में (न) समाए» / «अस्तित्वात समाविष्ट» (pariyāpanna, as pi-2); katici bhave «कुछ / काही भव»",
    "citta": "not mano (मन का आयतन / मनाचे आयतन, मन की धातु / मनाचा धातू, मन-इन्द्रिय, «मन म्हणजे»)",
    "dhamma (pi-1)": "HONLY-APPLY: the plain adds «परिघटना / घटना» where the Pāli leaves dhammā implied",
    "dhamma: the Teaching": "sense split (Teaching / phenomenon / mind-object), as pi-4", "dhamma: the mind": "sense split",
    "hetu": "Marathi only: «कारण» -> «हेतू» (pi-1), as the Hindi plain «हेतु»; mūla stays मूल / मूळ",
    "diṭṭhi": "Marathi only: «चुकीची दृष्टी» -> «दृष्टी» (pi-1, pi-5; the Hindi plain has «दृष्टि»)",
    "jīvitindriya": "Marathi only (the Hindi indriya family has «जीवितेन्द्रिय»)",
}
OVR = {"hi": {"indriya": ("X की क्षमता; पूर्ण ज्ञान की क्षमता", "X-इन्द्रिय; पूर्ण ज्ञान की इन्द्रिय"),
              "saṅkhāra: the three": ("शरीर / वाणी / मन की रचना", "शरीर / वाणी / चित्त का संस्कार"),
              "viññāṇa": ("आँख की चेतना; चेतना", "आँख से होने वाला विज्ञान; विज्ञान"),
              "dhātu": ("आँख का तत्व; तत्व", "आँख की धातु; धातु")},
       "mr": {"indriya": ("डोळ्याची क्षमता; पूर्ण ज्ञानाची क्षमता", "डोळा-इन्द्रिय; पूर्ण ज्ञानाचे इन्द्रिय"),
              "saṅkhāra: the three": ("शरीराला / वाणीला / मनाला घडवणारी रचना", "शरीराला / वाणीला / चित्ताला घडवणारा संस्कार"),
              "nāma": ("मानसिक घटना; मानसिक मुळे", "नाम; नामाची मुळे"),
              "viññāṇa": ("डोळ्याची चेतना; चेतना", "डोळ्याद्वारे होणारे विज्ञान; विज्ञान"),
              "diṭṭhi (pi-1; after": ("चुकीची दृष्टी (bare diṭṭhi)", "दृष्टी")}}[LG]
rows = [["kind", "family", "plain_pi6", "proposed", "plain in pi-1/2/3/4/5", "proposed in pi-1/2/3/4/5", "source", "count_out_pi1",
         "pali", "mark", "note", "sample"]]
for f in rules.FAMILIES:
    if not f.subs:
        continue
    def tot(s):
        s = probe(s)
        return sum(x.count(s) for x in TXT) if s else -1
    # the substitution whose proposed form the approved books use most (the noun forms differ only by case)
    rx, rep = max(f.subs, key=lambda sr: tot(nfc(re.sub(r"\\\d", "", sr[1]))) if isinstance(sr[1], str) else -2)
    old, new = show(rx), nfc(rep if isinstance(rep, str) else "")
    new_s = re.sub(r"\\\d", "", new)
    o = next((v for k, v in OVR.items() if f.key.startswith(k)), None)
    if o:                       # a replacement written as a function or with a group: shown by hand
        old, new_s = o
    src_ = re.search(r"\((pi-[^)]*)\)", f.key)
    why = next((v for k, v in CHOICE.items() if f.key.startswith(k)), None)
    if LG == "hi" and why and why.startswith("Marathi"):
        why = None
    smp = ""
    prx = f.pali.pos
    for i in out:
        if smp or not (i in src and prx.search(P.get(i, "")) and src[i] != out[i]):
            continue
        s_ = unicodedata.normalize("NFD", src[i]) if LG == "hi" else src[i]
        for rx2, rep2 in f.subs:
            m = rx2.search(s_)
            r2 = nfc(re.sub(r"\\\d", "", rep2)) if isinstance(rep2, str) and not o else nfc(new_s.split(" / ")[0].split(";")[0].strip())
            j = out[i].find(r2) if r2 else -1
            if m and j >= 0:
                a = nfc(m.string[max(0, m.start() - 25):m.end() + 20]).replace("\n", " ")
                b = out[i][max(0, j - 25):j + len(r2) + 20].replace("\n", " ")
                smp = f"^{i}: «{a}» -> «{b}»"
                break
    lg = log.get(f.key, {})
    rows.append(["family", f.key, old, new_s, cnt(probe(old)), cnt(probe(new_s.split(" / ")[0].split(";")[0])), src_.group(1) if src_ else "",
                 lg.get("count", ""), lg.get("pali", ""), "choice" if why is not None else "", why or "", smp])

DECIDE = {"hi": [
    ("book title (as in use)", "प्रश्नों के जोड़े", "प्रश्नों के जोड़े", "title in use; no bracket gloss (brief)"),
    ("the ten yamaka names", "X पर प्रश्नों के जोड़े", "kept, with the family terms (मूलों / स्कन्धों / आयतनों / धातुओं / सत्यों / संस्कारों / सुप्त प्रवृत्तियों / चित्त / धम्मों / इन्द्रियों)", "the chapter titles as in use"),
    ("anuloma / paccanīka", "सकारात्मक / नकारात्मक", "kept", "the Yamaka sense (positive / negative question); pi-5 «सीधा / उलटा क्रम» was the Kathāvatthu sense"),
    ("paṭiloma (anusaya)", "विपरीत", "kept", "the Marathi has «नकारार्थी» (= paccanīka) here"),
    ("paṇṇattivāra / pavattivāra / pariññāvāra", "नामकरण का खंड / प्रक्रिया का खंड / पूरी तरह समझने का खंड", "kept (नामकरण via the paṇṇatti family)", ""),
    ("uddesa / niddesa", "सूची / व्याख्या", "kept", ""), ("padasodhana(mūlacakka)", "शब्दों की जाँच (पर आधारित चक्र)", "kept", ""),
    ("anusaya / anuseti", "सुप्त प्रवृत्ति / सोई रहना", "kept", "pi-2"), ("kāmarāga", "इन्द्रिय-सुखों का राग", "kept", "pi-1"),
    ("māna", "अहंकार", "kept", ""), ("bhavarāga", "भव का राग", "via bhava", "pi-1"),
    ("the four truths", "दुःख / उत्पत्ति / अंत / मार्ग का सत्य", "kept", "pi-2"),
    ("asaññasatta", "संज्ञा-रहित प्राणी", "via saññā", "as pi-5; pi-2 mixes असंज्ञसत्त्व / संज्ञा-रहित देवता"),
    ("nirodhasamāpanna", "plain", "kept", ""), ("mūla", "मूल", "kept", "hetu stays हेतु (the plain)"),
    ("pariññā", "पूरी तरह समझना", "kept", ""), ("tenses", "उत्पन्न होता है / हुआ था / होगा; होता हुआ; हो चुका", "kept", "read: distinct for uppajjati / uppajjittha / uppajjissati / uppajjamāna / uppanna"),
], "mr": [
    ("book title (as in use)", "जोड्या", "जोड्या", "title in use; no bracket gloss (brief)"),
    ("the ten yamaka names", "X-च्या जोड्या", "kept, with the family terms (मुळांच्या / स्कन्धांच्या / आयतनांच्या / धातूंच्या / सत्यांच्या / संस्कारांच्या / सुप्त प्रवृत्तींच्या / चित्ताच्या / धम्मांच्या / इन्द्रियांच्या)", "the chapter titles as in use"),
    ("anuloma / paccanīka", "होकारार्थी / नकारार्थी", "kept", "the Yamaka sense, as the Hindi"),
    ("paṭiloma (anusaya)", "नकारार्थी", "kept", "the Hindi has «विपरीत»"),
    ("paṇṇattivāra / pavattivāra / pariññāvāra", "वर्णनाचा विभाग / प्रक्रियेचा विभाग / पूर्ण आकलनाचा विभाग", "kept", "paññatti वर्णन as Marathi pi-1 .. pi-5"),
    ("uddesa / niddesa", "रूपरेषा / स्पष्टीकरण", "kept", ""), ("padasodhana(mūlacakka)", "शब्द तपासणे (…वर आधारित चक्राकार)", "kept", ""),
    ("anusaya / anuseti", "सुप्त प्रवृत्ती / दडलेली असणे", "kept", "pi-2"), ("kāmarāga", "इन्द्रियसुखांची आसक्ती", "kept", "rāga «आसक्ती» (Marathi pi-1 termbase)"),
    ("māna", "अहंकार", "kept", ""), ("the four truths", "दुःखाचे / उत्पत्तीचे / अंताचे / मार्गाचे सत्य", "kept", "pi-2"),
    ("asaññasatta", "संज्ञा नसलेले प्राणी", "via saññā", ""), ("sakadāgāmī / anāgāmī", "एकदा परतणारा / पुन्हा न परतणारा", "kept", "as Marathi pi-1 / pi-2 / pi-4 (Hindi: अनागामी)"),
    ("uppajjittha vs uppanna", "उत्पन्न झाले आहे / उत्पन्न झालेले आहे", "kept (flag)", "close forms; the Hindi «हुआ था / हो चुका है» keeps them further apart"),
    ("pariññā", "पूर्ण आकलन", "kept", ""), ("rāga", "आसक्ती", "kept", "Marathi pi-1 termbase: आसक्ती"),
]}[LG]
for k, plain, prop, note in DECIDE:
    rows.append(["decision", k, plain, prop, "", "", "", "", "", "choice", note, ""])
p = HERE / f"famcmp-{LG}.tsv"
with open(p, "w", encoding="utf-8", newline="") as fh:
    csv.writer(fh, delimiter="\t", lineterminator="\n").writerows(rows)
print(p.name, len(rows) - 1, "rows;", sum(1 for r in rows[1:] if r[0] == "family"), "families;",
      sum(1 for r in rows[1:] if r[9] == "choice"), "marked; no sample:", [r[1] for r in rows[1:] if r[0] == "family" and not r[11]])
