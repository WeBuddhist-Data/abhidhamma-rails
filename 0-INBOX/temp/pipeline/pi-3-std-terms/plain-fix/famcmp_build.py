"""famcmp.tsv: each family of the pi-3 Hindi swap with the plain pi-3 form, the std form, pi-1's and pi-2's (block counts
from famcmp-raw.tsv, forms read with lk.py), the proposed form, its count in out-pi1 (log-pi1.tsv; for a dropped family
the blocks where the plain wording stays), and «choice» where a verdict had to be made (pi-1 and pi-2 differ, pi-1 lacks
the term, the plain pi-3 sense differs). D30 user = the D30 method words back to pi-1 / pi-2 (user 2026-12-06)."""
import csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent
raw = {r["key"]: r for r in csv.DictReader(open(HERE / "famcmp-raw.tsv", encoding="utf-8"), delimiter="\t")}
log = {}
for r in csv.reader(open(HERE / "log-pi1.tsv", encoding="utf-8"), delimiter="\t"):
    if r[0] == "swap-family": log[r[1]] = r[2]
P1, P2 = "pi-1", "pi-2"
# key: (proposed, source, choice / D30 / "", note)
V = {
 "Dhātukathā (D31)": ("तत्वों पर चर्चा (the title in use, unchanged)", "title in use", "choice", "std «धातुकथा (धातुओं पर चर्चा)» is a bracket gloss; pi-1 / pi-2 keep their plain titles («धम्मों की गणना», «विस्तृत विश्लेषण»); alternative «धातुओं पर चर्चा» (धातु as in the text)"),
 "naya (D34)": ("पहली … चौदहवीं विधि (plain); विधियों की मूल सूची", P1, "", "pi-1 nayo = विधि («चार-चार की विधि»), mātikā = मूल सूची"),
 "naya: esa nayo (D34)": ("यह विधि भली-भाँति समझी गई है (plain)", P1, "", "pi-1 nayo = विधि"),
 "nayamukha (D34)": ("दृष्टिकोणों की मूल सूची", "plain + pi-1 मूल सूची", "choice", "pi-1 / pi-2 lack nayamukha; std «नयमुखों की मूल सूची»"),
 "mātikā": ("मूल सूची", P1, "", ""),
 "dhammasaṅgaṇī": ("“धम्मों की गणना”", P1, "", "pi-1's title; fix6 minor 6 «धम्मसंगणी (धम्मों की गणना)» dropped (no bracket gloss)"),
 "kāmabhava": ("इन्द्रिय-सुखों के लोक का / के भव", P2, "choice", "pi-1 lacks; pi-2 ^2-234 (one block); std «कामलोक में भव»"),
 "rūpabhava / arūpabhava": ("सूक्ष्म भौतिक / अभौतिक लोक का / के भव", P2, "choice", "pi-1 lacks; pi-2 ^2-234; std «… लोक में भव»"),
 "nevasaññānāsaññābhava": ("न संज्ञा, न असंज्ञा वाला / वाले भव", P2, "choice", "pi-2 ^2-234 for the bhava; pi-2 elsewhere «न संज्ञा वाला, न संज्ञा से रहित» (45×, the std form)"),
 "vokāra (review #7)": ("एक समूह वाला भव, चार / पाँच समूहों वाला भव", P2, "choice", "pi-1 lacks; pi-2 ^2-234 «समूह»; std «वोकार» (review #7); plain «घटक»"),
 "kammabhava": ("कम्म रूपी भव", P2, "", "pi-1 lacks"), "upapattibhava": ("पुनर्जन्म रूपी भव", P2, "", "pi-1 lacks"),
 "asaññābhava": ("संज्ञा से रहित भव", P2, "", ""), "saññābhava": ("संज्ञा वाला भव", P2, "", ""),
 "saḷāyatana": ("षडायतन", P2, "", "pi-1 lacks"), "nāmarūpa": ("नामरूप", P2, "", "pi-1 lacks"),
 "paccaya": ("के प्रत्यय से", P2, "", "pi-1 प्रत्यय"), "paccayākāra (review #11)": ("प्रत्ययाकार (std kept)", "std", "choice", "pi-1 / pi-2 lack it; plain «कारणों की शृंखला»"),
 "upādinna": ("कम्म से उत्पन्न", P1, "", "pi-1 upādiṇṇa (Pāli spelling ṇṇ, so the raw count is 0)"),
 "rūpakkhandha": ("रूप का / के स्कन्ध", P1, "", "pi-1 «रूप का स्कन्ध»"),
 "indriya (named)": ("वीर्य- / स्मृति- / समाधि- / उपेक्षा- / प्रसन्नता- / उदासी- … -इन्द्रिय", P1, "", "pi-1 X-इन्द्रिय; प्रसन्नता / उदासी stay (pi-1, pi-2), not the std सौमनस्य / दौर्मनस्य"),
 "manoviññāṇa": ("मन से होने वाला / वाले विज्ञान", P1, "", ""),
 "sammappadhāna": ("सम्यक प्रधान", P2, "", "pi-1 lacks; as pi-2's verdict (colleague's form kept)"),
 "satipaṭṭhāna": ("स्मृतिप्रस्थान", P2, "", "pi-1 lacks"), "iddhipāda": ("ऋद्धिपाद", P2, "", "pi-1 lacks"), "appamaññā": ("अप्रमाण", P2, "", "pi-1 lacks"),
 "samudaya": ("उत्पत्ति (plain); «उत्पत्ति का सत्य»", P2, "choice", "pi-2 «उत्पत्ति का सत्य» for samudayasacca; the plain «दुःख की उत्पत्ति का सत्य» shortened (rework)"),
 "nirodha": ("अंत (plain); «अंत का सत्य»", P2, "choice", "pi-2 «अंत का सत्य»; the plain «दुःख के अंत का सत्य» shortened"),
 "maggasacca": ("«मार्ग का सत्य»", P2, "choice", "pi-2 «मार्ग का सत्य»; plain «दुःख के अंत के मार्ग का सत्य», std «दुःख के निरोध के मार्ग»"),
 "somanassa": ("प्रसन्नता (plain)", P1, "", ""), "domanassa": ("उदासी (plain)", P1, "", ""),
 "paridevo": ("विलाप (plain)", P1, "", ""), "upāyāsa": ("निराशा (plain)", P1, "", ""),
 "citta": ("चित्त (मन kept in «मन से होने वाला विज्ञान»)", P1, "", ""),
 "upādā": ("उपादाय (the category); «चार महाभूतों से व्युत्पन्न» kept", P1, "", ""),
 "dhātu": ("धातु (the title «तत्वों पर चर्चा» left)", P1, "", ""),
}
# the D30 method words: back to the plain pi-1 / pi-2 forms (user 2026-12-06, plain-approval.md item 1; d30.py, counted
# per block against the Pāli; counts from d30_expected.py); the counting, kehici and Natthi formulas keep their structure
U = "D30 user"
D30 = {
 "saṅgaha / asaṅgaha (noun)": ("वर्गीकृत होना और अवर्गीकृत होना (oblique «वर्गीकृत होने और अवर्गीकृत होने»)", "pi-2 वर्गीकृत", U, "saṅgaha noun",
                               "pi-2 ^2-3 / pi-1 ^1-1044 «… के अंतर्गत वर्गीकृत»; the negated form made the same way"),
 "sampayoga / vippayoga (noun)": ("जुड़ा होना और अलग होना (oblique «जुड़े होने और अलग होने»)", "pi-1 / pi-2", U, "sampayoga noun", "as the plain pi-3"),
 "saṅgahaṃ gatā (review #15)": ("में वर्गीकृत हैं", "pi-2 वर्गीकृत", U, None, "counted with saṅgahita"),
 "saṅgahena (khandha-, āyatana-, dhātu-)": ("के हिसाब से (plain pi-3)", "plain", U, "saṅgahena", "pi-1 / pi-2 lack this sense"),
 "kehici (meaning fix 1)": ("«… में से किन्हीं से जुड़ा / अलग» (structure kept)", "D30", U, None, "the method words as sampayutta / vippayutta"),
 "sampayutta": ("जुड़ा / जुड़ी / जुड़े (agreement with the subject; जुड़े before धम्म)", "pi-1 / pi-2", U, "sampayutta", ""),
 "vippayutta": ("अलग", "pi-1 / pi-2", U, "vippayutta", ""),
 "asaṅgahita": ("अवर्गीकृत", "pi-2 वर्गीकृत, negated", U, "asaṅgahita", "pi-1 / pi-2 lack the negated form"),
 "saṅgahita": ("वर्गीकृत", "pi-2 वर्गीकृत", U, "saṅgahita", "pi-2 ^2-3, pi-1 ^1-1044"),
}
_E = {}; exec((HERE / "d30_expected.py").read_text(encoding="utf-8"), _E)
for k, (prop, src, mark, dk, note) in D30.items():
    V[k] = (prop, src, mark, note)
    if dk: log[k] = str(_E["EXP"][dk])
for s, o in (("cakkhu", "आँख"), ("sota", "कान"), ("ghāna", "नाक"), ("jivhā", "जीभ"), ("kāya", "शरीर")):
    V[f"{s} (organ)"] = (f"{o} (plain)", P1, "", "")
    V[f"{s}viññāṇa"] = (f"{o} से होने वाला / वाले विज्ञान", P1, "", "")
    V[f"{s}indriya"] = (f"{o}-इन्द्रिय", P1, "", "")
out = ["family\tplain_pi3\tstd\tpi1 (blocks: std/plain)\tpi2 (blocks: std/plain)\tproposed\tsource\tcount_out_pi1\tmark\tnote"]
nch = 0
for k, r in raw.items():
    prop, src, mark, note = V.get(k, (None, None, "", ""))
    if prop is None:
        prop = r["std_words"] + " (= std)"
    if src is None:
        src = P1 if int(r["pi1_std"]) > 0 else P2 if int(r["pi2_std"]) > 0 else "std"
        if src == "std": mark = "choice"; note = note or "pi-1 / pi-2 lack it: std kept"
    cnt = log.get(k, f"{r['pi3_plain_hits']} blocks plain kept")
    nch += mark == "choice"
    out.append(f"{k}\t{r['plain_ex']}\t{r['std_words']}\t{r['pi1_blocks']}: {r['pi1_std']}/{r['pi1_plain']}\t{r['pi2_blocks']}: {r['pi2_std']}/{r['pi2_plain']}\t{prop}\t{src}\t{cnt}\t{mark}\t{note}")
extra = [("aṭṭhaṅgika (rework)", "अष्टांगिक", "अष्टांगिक", "आठ अंगों वाला मार्ग", "pi-1", "11", "", "pi-1-differences-hi.tsv line 31; the plain pi-3 had the std word"),
         ("antara (rework)", "बड़े / छोटे बीच वाले दो-दो के", "=", "बीच के बड़े / छोटे दो-दो के वर्गीकरण", "pi-1", "5", "", "pi-1's mātikā headings; the verse «बड़े बीच वालों में» left"),
         ("anaññātaññassāmītindriya (rework)", "“जो अब तक नहीं जाना, उसे …”", "=", "no comma", "pi-1", "11", "", ""),
         ("viññāṇa agreement (rework)", "से होने वाली विज्ञान", "–", "से होने वाले विज्ञान", "pi-1", "14", "", "the dhātu swap's agreement")]
for k, a, b, prop, src, cnt, mark, note in extra:
    out.append(f"{k}\t{a}\t{b}\t\t\t{prop}\t{src}\t{cnt}\t{mark}\t{note}")
(HERE / "famcmp.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) - 1, "rows", nch, "choice", sum(1 for x in out if "\tD30 user\t" in x), "D30 user")
