"""famcmp-<lg>.tsv: one row per term family of the pi-5 plain re-run (rules_<lg>.py), written for pi-5 (2026-12-07; the
pi-4 famcmp_build.py read a std chain that pi-5 lacks). Same file in ../plain-fix-mr/ (the language from common.LG).
Columns: the plain pi-5 form and the proposed form (the family's first substitution, regex shown plainly), how often each
appears in the approved plain books pi-1 / pi-2 / pi-3 / pi-4 (plain / proposed), the source, the count applied in out-pi1
(log-pi1.tsv), «choice» where a verdict had to be made, and one sample (block, before -> after). Then the rows for the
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
        [INB / f"pi-{k}-std-terms/plain-out/3-TRANSFORMATIONS/Translations/{NAME[0]}/pi-{k}-{NAME[1]}-plain.md" for k in (3, 4)]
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
    "sotāpatti": "pi-1 lacks; pi-2 / pi-4 form (pi-4 settled)", "sotāpanna": "pi-4 settled", "sakadāgāmī": "pi-4 settled",
    "anāgāmī": "pi-4 settled", "uddhaṃsota": "pi-4 settled (approved NEW in pi-4)", "kāyasakkhī": "pi-4 settled (approved)",
    "jarāmaraṇa": "pi-1 lacks; pi-2's", "satipaṭṭhāna": "pi-1 lacks; pi-2's", "nāmarūpa": "pi-1 lacks; pi-2's «नाम … रूप»",
    "saḷāyatana": "pi-1 lacks; pi-2's", "kāmadhātu": "pi-1 lacks; pi-2's", "rūpa: the fine": "the spheres: pi-2 / pi-3",
    "arūpa: the": "the spheres: pi-2 / pi-3", "ākāsānañcāyatana": "pi-2's", "ākiñcaññāyatana": "pi-2's",
    "nevasaññānāsaññāyatana (pi-2)": "pi-2's", "vedayita: saññā": "pi-2's", "saṅkhāra: abhi": "pi-2's",
    "brahmacariya": "pi-1 / pi-2 differ; pi-4 approved", "kamma": "the profile: कम्म everywhere (also in compounds)",
    "dhamma: the Teaching": "sense split (Teaching / phenomenon / mind-object), as pi-4", "dhamma: the mind": "sense split",
    "micchā": "the debate frame's «wrong» stays", "paccaya": "Marathi: «आधार» / «कारण» changed only where the Hindi has प्रत्यय",
    "cetasika": "pi-1 / pi-2 «चेतसिक धम्म»", "muditā": "added after the footnote check", "alobha": "added after the footnote check",
    "lokuttara": "added after the footnote check", "lokiya": "added after the footnote check",
    "mahābhūta": "added after the footnote check", "paṭigha (pi-1)": "Marathi: added after the footnote check",
    "kiriya": "added after the footnote check", "upādāna": "Marathi «आसक्ती» is rāga: «धरून ठेवणे» changed",
}
OVR = {"hi": {"sakkāyadiṭṭhi": ("स्थायी आत्मा की ग़लत दृष्टि", "सत्कायदृष्टि"),
              "alobha": ("लोभ / द्वेष / मोह का अभाव", "अलोभ / अद्वेष / अमोह"),
              "kāmadhātu": ("इंद्रिय-सुखों का तत्व", "इंद्रिय-सुखों का लोक"),
              "ākāsānañcāyatana": ("अनंत आकाश का क्षेत्र", "आकाशानन्त्यायतन"),
              "viññāṇañcāyatana": ("अनंत चेतना का क्षेत्र", "विज्ञानानन्त्यायतन"),
              "ākiñcaññāyatana": ("कुछ भी न होने का क्षेत्र", "आकिंचन्यायतन"),
              "nevasaññānāsaññāyatana": ("न पहचान न अ-पहचान का क्षेत्र", "नैवसंज्ञानासंज्ञायतन"),
              "saṅkhāra: abhi": ("पुण्य / अपुण्य की कर्म-रचना; शरीर की रचना", "पुण्य का अभिसंस्कार; शरीर का संस्कार"),
              "diṭṭhi (pi-1; after": ("ग़लत दृष्टि (bare diṭṭhi)", "दृष्टि")},
       "mr": {"alobha": ("लोभाचा / द्वेषाचा / मोहाचा अभाव", "अलोभ / अद्वेष / अमोह"),
              "diṭṭhi (pi-1; after": ("चुकीची दृष्टी (bare diṭṭhi)", "दृष्टी")}}[LG]
rows = [["kind", "family", "plain_pi5", "proposed", "plain in pi-1/2/3/4", "proposed in pi-1/2/3/4", "source", "count_out_pi1",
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
    ("book title (as in use)", "चर्चा के विषय", "चर्चा के विषय", "title in use; no bracket gloss (brief)"),
    ("vāda (the debate)", "वाद / कथन", "kept plain", "no pi-1..pi-4 precedent"),
    ("sakavāda / paravāda (notes only)", "हमारे / दूसरे मत के पक्षधर", "kept plain", "only in the notes"),
    ("niggaha", "खंडन", "kept plain", "no precedent"), ("paṭikamma", "जवाबी खंडन", "kept plain", "no precedent"),
    ("laddhi", "(1, in a note)", "kept plain", "1 occurrence"),
    ("the schools' names", "-", "-", "none in the root text or the plain"),
    ("paññatti", "नामकरण", "नामकरण (pi-1 8, pi-2 21)", "pi-4 had विवरण; NEW footnote rewording pi-4 f1"),
    ("kathā chapter titles", "… के विषय में चर्चा (समाप्त)", "kept", "the plain pattern, as in use"),
    ("diṭṭhippatta / saddhāvimutta …", "plain", "kept plain", "2 blocks; no family"),
    ("nirodha", "समाप्ति", "kept", "pi-1 / pi-2 usage"), ("sāsana", "शिक्षा", "kept", ""),
    ("vibhavataṇhā", "अनस्तित्व की तृष्णा", "kept", ""), ("abhijjhālu", "लोभी", "kept", ""),
    ("cetanā as a verb «इरादा करना»", "इरादा करना", "kept", "the verb, not the noun"),
], "mr": [
    ("book title (as in use)", "चर्चेचे विषय", "चर्चेचे विषय", "title in use; no bracket gloss (brief)"),
    ("vāda (the debate)", "वाद / बोलणे", "kept plain", "no pi-1..pi-4 precedent"),
    ("sakavāda / paravāda (notes only)", "आपल्या / विरोधी पक्ष…", "kept plain", "only in the notes"),
    ("niggaha", "खंडन", "kept plain", "no precedent"), ("paṭikamma", "उलट खंडन", "kept plain", "no precedent"),
    ("laddhi", "(1, in a note)", "kept plain", "1 occurrence"),
    ("the schools' names", "-", "-", "none in the root text or the plain"),
    ("paññatti", "वर्णन", "वर्णन (pi-1, pi-2, pi-4)", "pi-4 f1 note reused"),
    ("kathā chapter titles", "…विषयी चर्चा (समाप्त)", "kept", "the plain pattern, as in use"),
    ("sakadāgāmī / anāgāmī", "एकदा परतणारा / पुन्हा न परतणारा", "kept", "as Marathi pi-1 / pi-2 / pi-4 (Hindi: सकृदागामी / अनागामी)"),
    ("diṭṭhippatta / saddhāvimutta …", "plain", "kept plain", "2 blocks; no family"),
    ("brahmacariya", "पवित्र जीवन", "kept", "as Marathi pi-1 / pi-2 / pi-4"), ("ahirika", "निर्लज्जपणा", "kept", ""),
    ("the spheres", "सूक्ष्म भौतिक लोक / अभौतिक लोक", "kept", "as Marathi pi-2 / pi-3"),
    ("vokāra", "समूह असलेला भव", "kept", ""), ("parāmāsa", "चुकीची धारणा", "kept", "as the Hindi"),
    ("vibhavataṇhā", "अस्तित्वाच्या अभावाची तृष्णा", "kept", "as the Hindi"),
    ("-iya adjectives", "X चा विषय होणारा", "kept", "pi-2"), ("rāga", "आसक्ती", "kept", "Marathi pi-1 termbase: आसक्ती"),
]}[LG]
for k, plain, prop, note in DECIDE:
    rows.append(["decision", k, plain, prop, "", "", "", "", "", "choice", note, ""])
p = HERE / f"famcmp-{LG}.tsv"
with open(p, "w", encoding="utf-8", newline="") as fh:
    csv.writer(fh, delimiter="\t", lineterminator="\n").writerows(rows)
print(p.name, len(rows) - 1, "rows;", sum(1 for r in rows[1:] if r[0] == "family"), "families;",
      sum(1 for r in rows[1:] if r[9] == "choice"), "marked; no sample:", [r[1] for r in rows[1:] if r[0] == "family" and not r[11]])
