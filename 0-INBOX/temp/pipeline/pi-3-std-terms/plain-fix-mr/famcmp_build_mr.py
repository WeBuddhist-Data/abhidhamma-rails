"""famcmp.tsv (Marathi): each family of the pi-3 Marathi swap with the plain pi-3 form, the std form, Marathi pi-1's and
pi-2's (block counts from famcmp-raw.tsv, forms read with lk_mr.py), the proposed form, its count in out-pi1 (log-pi1.tsv;
for a dropped family the blocks where the plain wording stays), and «choice» where a verdict had to be made (pi-1 and
pi-2 differ, pi-1 lacks the term and pi-2 differs from std, the plain pi-3 sense differs). D30 user = the D30 method words back to pi-1 / pi-2 (user 2026-12-06).
Adapted from ../plain-fix/famcmp_build.py (Hindi)."""
import csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent
raw = {r["key"]: r for r in csv.DictReader(open(HERE / "famcmp-raw.tsv", encoding="utf-8"), delimiter="\t")}
log = {}
for r in csv.reader(open(HERE / "log-pi1.tsv", encoding="utf-8"), delimiter="\t"):
    if r[0] == "swap-family": log[r[1]] = r[2]
P1, P2 = "pi-1", "pi-2"
V = {
 "Dhātukathā (D31)": ("तत्त्वांवरील चर्चा (the title in use, unchanged)", "title in use", "choice", "std «धातुकथा (धातूंवरील चर्चा)» is a bracket gloss; pi-1 / pi-2 have no D31 form (as Hindi)"),
 "naya (D34)": ("पहिली … चौदावी पद्धत, «ही पद्धत नीट समजलेली आहे» (plain); पद्धतींची मूळ यादी", P1, "", "pi-1 nayo = पद्धत; mātikā «मूळ यादी» (pi-1)"),
 "nayamukha (D34)": ("दृष्टिकोनांची मूळ यादी", "plain + pi-1 मूळ यादी", "choice", "pi-1 / pi-2 lack nayamukha; std «नयमुखांची मूळ यादी»"),
 "dhammasaṅgaṇī": ("“धम्मांची गणना”", P1, "", "pi-1's title; std «“धम्मसंगणी (धम्मांची गणना)”» (no bracket gloss)"),
 "indriya (named)": ("आनंद- / खिन्नता- / वीर्य- / स्मृती- / समाधी- / उपेक्षा- … -इन्द्रिय", P1, "", "pi-1 X-इन्द्रिय; std सौमनस्य- / दौर्मनस्य- not used"),
 "manoviññāṇa": ("मनाद्वारे होणारे / होणाऱ्या विज्ञान", P1, "", "pi-1 «मनाद्वारे होणाऱ्या विज्ञानाचा धातू», pi-2 «मनाद्वारे होणारे विज्ञान»"),
 "sadda": ("आवाज (plain)", P1, "", "pi-1 «आवाजाचे आयतन»; std ध्वनी"),
 "bala": ("बळे (plain)", P1, "", "pi-1 बळे; std बले"),
 "kammabhava": ("कम्माचा / कम्माच्या भव", P2, "choice", "pi-1 lacks; pi-2 ^2-234 «कम्माचा भव»; std «कम्माच्या रूपातील भव»"),
 "upapattibhava": ("नव्या जन्माचा / जन्माच्या भव", P2, "choice", "pi-1 lacks; pi-2 ^2-234; std «पुनर्जन्माच्या रूपातील भव»"),
 "kāmabhava": ("इन्द्रियसुखांच्या लोकातील भव", P2, "choice", "pi-1 lacks; pi-2 ^2-234 (one block); std «कामलोकातील भव»"),
 "rūpabhava / arūpabhava": ("सूक्ष्म भौतिक / अभौतिक लोकातील भव (= std)", P2, "", "pi-2 ^2-234"),
 "nevasaññānāsaññābhava": ("नैवसंज्ञानासंज्ञा भव", P2, "choice", "pi-1 lacks the bhava (pi-1 नैवसंज्ञानासंज्ञायतन); pi-2 ^2-234; std «संज्ञाही नसलेला आणि संज्ञेचा अभावही नसलेला भव»; now all 6 blocks (the colleague's row took 2)"),
 "asaññābhava": ("संज्ञा नसलेला भव (= std)", P2, "", "pi-2 ^2-234"), "saññābhava": ("संज्ञा असलेला भव (= std)", P2, "", "pi-2 ^2-234"),
 "vokāra (review #7)": ("एक / चार / पाच समूह असलेला भव", P2, "choice", "pi-1 lacks; pi-2 ^2-234 «समूह»; std «वोकार» (review #7)"),
 "paccaya (the chain)": ("X-च्या प्रत्ययाने होणारा / होणारी / होणारे Y; «… होणारी नाम आणि रूप», «नाम आणि रूप यांच्या प्रत्ययाने होणारी सहा आयतने», «सहा आयतनांच्या प्रत्ययाने होणारा स्पर्श»", P2, "", "pi-1 lacks the chain; pi-2's forms"),
 "saḷāyatana": ("सहा आयतने", "pi-1 / pi-2", "", "std षडायतन"), "nāmarūpa": ("नाम आणि रूप", "pi-1 / pi-2", "", "std नामरूप"),
 "bojjhaṅga": ("सात बोध्यंगे (= std)", P1, "", "pi-1 «सातही बोध्यंगे»; pi-2 «सात बोध्यंग»"),
 "samudaya": ("उत्पत्ती (plain); «उत्पत्तीचे सत्य»", P2, "choice", "pi-2 «उत्पत्तीचे सत्य»; the plain «दुःखाच्या उत्पत्तीचे सत्य» shortened; std समुदय"),
 "nirodha": ("अंत (plain); «अंताचे सत्य»", P2, "choice", "pi-2 «अंताचे सत्य»; the plain «दुःखाच्या अंताचे सत्य» shortened; std निरोध"),
 "maggasacca": ("«मार्गाचे सत्य»", P2, "choice", "pi-2 «मार्गाचे सत्य»; plain «दुःखाच्या अंताकडे नेणाऱ्या मार्गाचे सत्य», std «दुःखाच्या निरोधाकडे नेणाऱ्या …»"),
 "somanassa": ("आनंद (plain)", P1, "", ""), "domanassa": ("खिन्नता (plain)", P1, "", ""),
 "parideva": ("विलाप (plain)", P1, "", ""), "upāyāsa": ("निराशा (plain)", P1, "", ""),
 "citta": ("चित्त (मन kept in «मनाद्वारे होणारे विज्ञान»)", P1, "", ""),
 "dhātu": ("धातू (the title «तत्त्वांवरील चर्चा» left)", P1, "", ""),
 "bāhiramātikā titles (pi-1)": ("pi-1's approved mātikā titles (titles.tsv; ^3-146 rework below)", P1, "", "../mr/titles_check.py on out-pi1: same 193, D30 only 0, pi-1 nikkhepa text 8, diff 0"),
 "khandha": ("स्कन्ध (= std; «समूह असलेला भव» left)", P1, "", ""),
}
# the D30 method words: back to the plain pi-1 / pi-2 forms (user 2026-12-06, plain-approval.md item 1; ../plain-fix/d30.py,
# counted per block against the Pāli; counts from d30_expected.py); the counting, kehici and Natthi formulas keep their structure
U = "D30 user"
D30 = {
 "saṅgaha / asaṅgaha (noun)": ("समाविष्ट असणे आणि असमाविष्ट असणे («यांचे» → «समाविष्ट असण्याचे आणि असमाविष्ट असण्याचे»)", "pi-2 समाविष्ट", U,
                               "saṅgaha noun", "pi-2 «“X” या भागात समाविष्ट असते»; the negated form made the same way"),
 "sampayoga / vippayoga (noun)": ("जोडलेले असणे आणि वेगळे असणे (… असण्याचे); «कशाशीही जोडलेली आढळत नाहीत»", "pi-1 / pi-2", U, "sampayoga noun", "as the plain pi-3"),
 "saṅgahaṃ gatā (review #15)": ("समाविष्ट आहेत", "pi-2 समाविष्ट", U, None, "counted with saṅgahita"),
 "saṅgahena (khandha-, āyatana-, dhātu-)": ("च्या दृष्टीने (plain pi-3)", "plain", U, "saṅgahena", "pi-1 / pi-2 lack this sense"),
 "kehici (meaning fix 1)": ("«… काहींशी जोडलेले / काहींपासून वेगळे» (structure kept)", "D30", U, None, "the method words as sampayutta / vippayutta"),
 "sampayutta": ("जोडलेला / जोडलेली / जोडलेले / जोडलेल्या (agreement with the subject)", "pi-1 / pi-2", U, "sampayutta", ""),
 "vippayutta": ("वेगळा / वेगळी / वेगळे / वेगळ्या (agreement with the subject)", "pi-1 / pi-2", U, "vippayutta", ""),
 "asaṅgahita": ("असमाविष्ट", "pi-2 समाविष्ट, negated", U, "asaṅgahita", "pi-1 / pi-2 lack the negated form"),
 "saṅgahita": ("समाविष्ट", "pi-2 समाविष्ट", U, "saṅgahita", ""),
}
_E = {}; exec((HERE / "d30_expected.py").read_text(encoding="utf-8"), _E)
for k, (prop, src, mark, dk, note) in D30.items():
    V[k] = (prop, src, mark, note)
    if dk: log[k] = str(_E["EXP"][dk])
for s, po, o in (("cakkhu", "डोळ्या", "डोळा"), ("sota", "काना", "कान"), ("ghāna", "नाका", "नाक"), ("jivhā", "जिभे", "जीभ"), ("kāya", "शरीरा", "शरीर")):
    V[f"{s} (organ)"] = (f"{o} (plain)", P1, "", "")
    V[f"{s}viññāṇa"] = (f"{po}द्वारे होणारे / होणाऱ्या विज्ञान", P1, "", "")
    V[f"{s}indriya"] = (f"{o}-इन्द्रिय", P1, "", "")
out = ["family\tplain_pi3\tstd\tpi1 (blocks: std/plain)\tpi2 (blocks: std/plain)\tproposed\tsource\tcount_out_pi1\tmark\tnote"]
for k, r in raw.items():
    prop, src, mark, note = V.get(k, (None, None, "", ""))
    if prop is None:
        prop = r["std_words"] + " (= std)"
    if src is None:
        src = P1 if int(r["pi1_std"]) > 0 else P2 if int(r["pi2_std"]) > 0 else "std"
        if src == "std": mark = "choice"; note = note or "pi-1 / pi-2 lack it: std kept"
        elif src == P2: note = note or "pi-1 lacks"
    cnt = log.get(k, f"{r['pi3_plain_hits']} blocks plain kept")
    out.append(f"{k}\t{r['plain_ex']}\t{r['std_words']}\t{r['pi1_blocks']}: {r['pi1_std']}/{r['pi1_plain']}\t{r['pi2_blocks']}: {r['pi2_std']}/{r['pi2_plain']}\t{prop}\t{src}\t{cnt}\t{mark}\t{note}")
extra = [("aṭṭhaṅgika (rework)", "अष्टांगिक मार्ग", "अष्टांगिक मार्ग", "आठ अंगांचा / अंगांच्या मार्ग", "pi-1", "11", "", "the plain pi-3 had the std word"),
         ("paccayākāra (rework ^3-190)", "प्रतीत्यसमुत्पादाच्या साखळीतील पदे", "प्रत्ययाकारातील पदे", "प्रत्ययाकारातील पदे (std kept)", "std", "1", "choice", "pi-1 / pi-2 lack it (as Hindi)"),
         ("nāmarūpa / saḷāyatana number (rework ^3-64/65)", "… आहेत", "… आहे", "… आहेत (plain kept)", "pi-1 / pi-2", "6 kept", "", "«नाम आणि रूप», «सहा आयतने» are plural"),
         ("mātikā titles ^3-146 (rework)", "चित्ताशी मिसळलेले, चित्तातून उद्भवलेले व …पैकी नसलेले", "=", "चित्ताशी मिसळलेल्या, चित्तातून उद्भवलेल्या व …", "pi-1", "5", "", "pi-1's mātikā as approved now (changed 2026-12-03, after the colleague's titles check)"),
         ("^3-112 variant note (rework raw)", "“विश्लेषण” ग्रंथाच्या दोन-दोन गटांच्या", "“विभङ्ग” ग्रंथाच्या दुहेरी गटांच्या", "“विश्लेषण” ग्रंथाच्या दुहेरी गटांच्या", "pi-2 / pi-1", "1", "", "pi-2's Vibhaṅga title «विश्लेषण», pi-1's duka label")]
for k, a, b, prop, src, cnt, mark, note in extra:
    out.append(f"{k}\t{a}\t{b}\t\t\t{prop}\t{src}\t{cnt}\t{mark}\t{note}")
(HERE / "famcmp.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) - 1, "rows", sum(1 for x in out if "\tchoice\t" in x), "choice", sum(1 for x in out if "\tD30 user\t" in x), "D30 user")
