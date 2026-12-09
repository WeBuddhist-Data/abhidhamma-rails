"""famcmp-<lg>.tsv: one row per term family of the pi-7 plain re-run (rules_<lg>.py). pi-7 copy (2026-12-08) of
../../pi-6-plain/plain-fix/famcmp.py with pi-6's approved plain book added to the counts and the pi-7 choices / decisions
(the 24 paccaya names and their case frames, the seven vāras, the four orders, the tika / duka titles, the chapter titles).
Same file in ../plain-fix-mr/ (the language from common.LG).
Columns: the plain pi-7 form and the proposed form (the family's first substitution, regex shown plainly), how often each
appears in the approved plain books pi-1 … pi-6 (plain / proposed), the source, the count applied in out-pi1 (log-pi1.tsv),
«choice» where a verdict had to be made, and one sample (block, before -> after). Then the rows for the decisions without a
family (DECIDE, the paccaya names read from the uddesa ^7-U1 of the source and of out-pi1). usage: famcmp.py"""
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
        [INB / f"pi-{k}-plain/plain-out/3-TRANSFORMATIONS/Translations/{NAME[0]}/pi-{k}-{NAME[1]}-plain.md" for k in (5, 6)]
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
    "paccaya (pi-1)": "the 24 names (DECIDE rows): Hindi «X-प्रत्यय» (X as pi-1 for hetu, ārammaṇa, kamma, vipāka, indriya, the plain's X for the rest); Marathi «X-चा प्रत्यय» / «X-च्या रूपाने प्रत्यय» (pi-5 approved); paccayā «X के कारण» / «X-च्या आधाराने» after a noun kept",
    "hetu": "Marathi: «मूळ» -> «हेतू» (n -> m), every मूळ of the Paṭṭhāna is hetu (also nahetu, sahetu-, hetādhipati, dassanahetu); Hindi already «हेतु», the «मूल-प्रत्यय» of the ghaṭanā lists -> «हेतु-प्रत्यय»",
    "ārammaṇa": "Marathi «विषय» -> «आलम्बन», not ārabbha «…ला विषय करून» nor -niya «…चा विषय होणारा» (both kept, as the Hindi «विषय बनाकर / का विषय बनने वाला»)",
    "dhamma (pi-1)": "«परिघटना / घटना» -> «धम्म»; Marathi f -> m (the frames, the chains of qualifiers, the saṃsaṭṭha / sampayutta participles)",
    "dhamma: the Teaching": "sense split (Teaching / phenomenon / mind-object), as pi-4", "dhamma: the mind": "sense split",
    "upādā": "NEW in pi-7: pi-1 / pi-2 «उपादाय» (the plain «व्युत्पन्न» / «मूळ भौतिक घटकांवर (न) आधारलेले»)",
    "parāmāsa": "pi-1 «परामर्श»; Marathi f -> m (also the pronoun «तिचा विषय» -> «त्याचा»)",
    "cetasika": "Marathi: «मनाचे सहचर असलेली» -> «चेतसिक असलेला» (pi-1)",
    "mahābhūta": "Marathi: «मूळ भौतिक घटक» -> «महाभूत» (pi-1)",
    "sekkha": "Marathi «शैक्षांच्या»; pi-2 spells «शैक्षंची» (a spelling to settle)",
    "kāmāvacara": "Marathi NEW (titles check against pi-1's mātikā ^1-M2-93): «इन्द्रियसुखांच्या लोकाशी संबंधित» -> «कामावचर», = the Hindi family",
    "rūpāvacara": "Marathi NEW (^1-M2-94), = the Hindi family", "arūpāvacara": "Marathi NEW (^1-M2-95), = the Hindi family",
    "saṃkilesika": "Marathi NEW (^1-M1-5, ^1-M2-76 …): «क्लेशांकडे नेणारा» -> «क्लेशांचा विषय होणारा» (pi-1; the Hindi «क्लेशों का विषय बनने वाला»)",
    "kenaciviññeyya": "Marathi NEW (^1-M2-13): «कोणत्यातरी चेतनेने» -> «विज्ञानाने» (pi-1)",
    "vīriya": "Hindi: as pi-6 «उत्साह» -> «वीर्य»",
    "bhava": "not «अस्तित्व» = atthi (the atthipaccaya «अस्तित्वाचा प्रत्यय»: HONLY, left) nor pariyāpanna «अस्तित्व के लोकों में (न) समाए»",
    "citta": "not mano (मन का आयतन / मनाचे आयतन, मन की धातु / मनाचा धातू, मन-इन्द्रिय)",
    "diṭṭhi": "Marathi only: «चुकीची दृष्टी» -> «दृष्टी» (pi-1, pi-5)",
}
OVR = {"hi": {"indriya": ("X की क्षमता", "X-इन्द्रिय"), "viññāṇa": ("आँख की चेतना; चेतना", "आँख से होने वाला विज्ञान; विज्ञान"),
              "dhātu": ("आँख का तत्व; तत्व", "आँख की धातु; धातु")},
       "mr": {"indriya": ("डोळ्याची क्षमता", "डोळा-इन्द्रिय"), "viññāṇa": ("डोळ्याची चेतना; चेतना", "डोळ्याद्वारे होणारे विज्ञान; विज्ञान"),
              "hetu (pi-1)": ("मूळ (n)", "हेतू (m)"), "saṃkilesika": ("क्लेशांकडे नेणारा", "क्लेशांचा विषय होणारा"),
              "paccaya (pi-1)": ("X-चा आधार; X-च्या रूपाने आधार", "X-चा प्रत्यय; X-च्या रूपाने प्रत्यय"),
              "diṭṭhi (pi-1; after": ("चुकीची दृष्टी (bare diṭṭhi)", "दृष्टी")}}[LG]
if LG == "hi":
    OVR["paccaya (pi-1)"] = ("X-कारण", "X-प्रत्यय")
rows = [["kind", "family", "plain_pi7", "proposed", "plain in pi-1/2/3/4/5/6", "proposed in pi-1/2/3/4/5/6", "source", "count_out_pi1",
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

# the 24 names, read from the paccayuddesa ^7-U1 (source = the plain, out-pi1 = proposed)
def _names(t):
    xs = [x.strip() for x in re.split(r",", re.sub(r"\^\S+|↩️|\[[^\]]*\]", "", t))]
    if xs:
        xs[0] = xs[0].split("\n")[-1].strip(); xs[-1] = re.split(r"[।.]|\n", xs[-1])[0].strip()
        xs[-1] = re.sub(r"ti$", "", xs[-1])
    return [x.strip(" .।") for x in xs]
PU0 = [x.strip(" .।") for x in re.split(r",", re.sub(r"\^\S+|↩️|\[[^\]]*\]", "", P.get("7-U1", "")))]
SU = [x.strip(" .।") for x in re.split(r",", re.sub(r"\^\S+|↩️|\[[^\]]*\]", "", src.get("7-U1", "")))]
OU = [x.strip(" .।") for x in re.split(r",", re.sub(r"\^\S+|↩️|\[[^\]]*\]", "", out.get("7-U1", "")))]
PU, SU, OU = _names(P.get("7-U1", "")), _names(src.get("7-U1", "")), _names(out.get("7-U1", ""))
NAMES = [(f"paccaya name {n + 1:02d}: {PU[n]}", SU[n] if n < len(SU) else "?", OU[n] if n < len(OU) else "?",
          "pi-1 term" if any(PU[n].lower().startswith(k) for k in ("hetu", "ārammaṇ", "kamma", "vipāk", "indriy")) else "the plain's word kept")
         for n in range(min(24, len(PU)))]
DECIDE = NAMES + {"hi": [
    ("instrumental (pañhāvāra) X-paccayena paccayo", "X-कारण के रूप में कारण होता है", "X-प्रत्यय के रूप में प्रत्यय होता है", "the frame; the subject's gender (धम्म m)"),
    ("ablative (paṭiccavāra …) X-paccayā / naX-paccayā", "X-कारण से / X-कारण के बिना", "X-प्रत्यय से / X-प्रत्यय के बिना उत्पन्न होता है", ""),
    ("locative number lines X-e / X-yā N, naX-e N", "X-कारण में N / X-कारण के अभाव में N", "X-प्रत्यय में N / X-प्रत्यय के अभाव में N", ""),
    ("paccayā after a noun (paccayavāra)", "X के कारण", "kept", "the Marathi «X-च्या आधाराने»"),
    ("the seven vāras", "निर्भरता / सह-उत्पत्ति / प्रत्यय / आश्रय / घुले-मिले होने / जुड़ाव / प्रश्नों का खंड", "kept («… का खंड»)", "paccayavāra «कारण का खंड» -> «प्रत्यय का खंड» via the paccaya family"),
    ("anuloma / paccanīya / anulomapaccanīya / paccanīyānuloma", "सकारात्मक / नकारात्मक / सकारात्मक-नकारात्मक / नकारात्मक-सकारात्मक क्रम", "kept", "the Paṭṭhāna's four methods (paccaya- and dhamma-)"),
    ("tika / duka titles", "X वाला तीन / दो का वर्गीकरण", "kept, with the family terms", "checked against pi-1's mātikā (titles-check.txt)"),
    ("gocchaka / antaraduka", "X का वर्ग / बीच के छोटे / बड़े दो-दो के वर्गीकरण", "kept", ""),
    ("chapter titles (X-paṭṭhāna)", "धम्मों का सकारात्मक क्रम: … के वर्गीकरणों के कारण-संबंध", "kept", "paṭṭhāna = «कारण-संबंध» as the book title"),
    ("counting headings (Suddhaṃ, Tikaṃ …, Sabhāgaṃ, Ekamūlakaṃ, Paccanīyuddhāro)", "अकेले-अकेले कारण, N कारणों का मेल, साथी कारण, एक कारण वाली शृंखला, कारणों की छँटाई", "… प्रत्यय / प्रत्ययों …", "the Pāli names no paccaya; the plain «कारण» is the paccaya word (703)"),
    ("book title (as in use)", "कारण-संबंध", "कारण-संबंध", "title in use (brief); no bracket gloss"),
    ("ārabbha", "उसे विषय बनाकर", "kept", ""), ("garuṃ katvā", "महत्व देकर", "kept", ""),
    ("assādeti abhinandati", "रस लेता है, उसमें आनंद लेता है", "kept", ""),
    ("upanissāya / upanissaya", "… के प्रबल आश्रय से / प्रबल आश्रय (आलम्बन रूपी, निकटता रूपी, स्वाभाविक)", "kept", ""),
    ("rāga", "राग", "kept", "pi-1"),
    ("the time qualifiers (atīta …) in the tika-duka chains", "अतीत की, … परिघटना", "अतीत का, … धम्म", "agreement with धम्म (84)"),
], "mr": [
    ("instrumental (pañhāvāra) X-paccayena paccayo", "X-च्या रूपाने आधार असते", "X-च्या रूपाने प्रत्यय असतो", "pi-5 approved; the subject's gender (धम्म m)"),
    ("ablative (paṭiccavāra …) X-paccayā / naX-paccayā", "X-च्या आधाराने / X-चा आधार नसताना", "X-च्या प्रत्ययाने / X-चा प्रत्यय नसताना उत्पन्न होतो", ""),
    ("locative number lines X-e / X-yā N, naX-e N", "X-च्या आधारात N / X-चा आधार नसताना N", "X-च्या प्रत्ययात N / X-चा प्रत्यय नसताना N", ""),
    ("paccayā after a noun (paccayavāra)", "X-च्या आधाराने", "kept", "the Hindi «X के कारण»"),
    ("the seven vāras", "अवलंबून असण्याचा / एकत्र उत्पन्न होण्याचा / आधाराचा / आश्रयाचा / मिसळलेले असण्याचा / जोडलेले असण्याचा / प्रश्नांचा विभाग", "kept («…चा विभाग»; आधाराचा -> प्रत्ययाचा)", ""),
    ("anuloma / paccanīya / anulomapaccanīya / paccanīyānuloma", "होकारार्थी / नकारार्थी / होकारार्थी-नकारार्थी / नकारार्थी-होकारार्थी क्रम", "kept", ""),
    ("tika / duka titles", "X इत्यादींचा तिहेरी गट / X धम्मांचा दुहेरी गट", "kept, with the family terms", "checked against pi-1's mātikā (titles-check.txt): सततचा विचार -> विचार, चेतनेने -> विज्ञानाने, the spheres, saṃkilesika"),
    ("gocchaka / antaraduka", "X-चा गुच्छ / लहान / मोठे मधले दुहेरी गट", "kept", "pi-1 mātikā headings"),
    ("chapter titles (X-paṭṭhāna)", "धम्मांच्या होकारार्थी क्रमात … गटांचे कारण-संबंध", "kept", ""),
    ("counting headings", "एकेकटे, तिघांचा गट …, सोबत येणारे, एक / दोन आधार असलेले", "… एक / दोन प्रत्यय असलेले", "only the two with the paccaya word"),
    ("book title (as in use)", "कारण-संबंध", "कारण-संबंध", "title in use (brief); no bracket gloss"),
    ("ārabbha", "त्याला विषय करून", "kept", ""), ("garuṃ katvā", "महत्त्व देऊन", "kept", ""),
    ("assādeti abhinandati", "आस्वाद घेतो, त्यात आनंद मानतो", "kept", ""),
    ("upanissāya / upanissaya", "प्रबळ आश्रय (आलम्बनाच्या रूपातील, लगेच नंतर येण्याच्या रूपातील, नैसर्गिक)", "kept", ""),
    ("rāga", "आसक्ती", "kept", "Marathi pi-1 termbase: आसक्ती"),
    ("the editor's notes {…}", "मुळाच्या आधारात आठ?; हानिकारक …; या जगाशी संबंधित नसलेली … घटना", "the text's terms", "three notes, scoped rework"),
]}[LG]
for k, plain, prop, note in DECIDE:
    rows.append(["decision", k, plain, prop, "", "", "", "", "", "choice", note, ""])
p = HERE / f"famcmp-{LG}.tsv"
with open(p, "w", encoding="utf-8", newline="") as fh:
    csv.writer(fh, delimiter="\t", lineterminator="\n").writerows(rows)
print(p.name, len(rows) - 1, "rows;", sum(1 for r in rows[1:] if r[0] == "family"), "families;",
      sum(1 for r in rows[1:] if r[9] == "choice"), "marked; no sample:", [r[1] for r in rows[1:] if r[0] == "family" and not r[11]])
