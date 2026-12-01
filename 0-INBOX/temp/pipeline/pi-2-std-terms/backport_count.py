"""Counts for pi1-backport-proposal.md and the step-3 notes (2026-11-30). Reads only; writes backport-counts.tsv here.

For each decision of 2026-11-30 (build_std.DEC_HR / DEC_MR) and each review fix that pi-1 shares:
  - pi-1 entries: the approved pi-1 std termbase entries (../pi-1-std-terms/pi-1-pali-*-termbase-std.md) that the same
    rule changes (the decision rules run on every pi-1 sense, as on pi-2's), or whose rendering has the old form;
  - pi-1 text: occurrences of the old form in the approved pi-1 text (AI_translation/{hindi,marathi}/pi-1-*-plain.md);
  - pi-2 text: occurrences of the plain form in the pi-2 plain text (AI_translation/…/pi-2-*-plain.md): the size of the
    step-3 change.
The text counts are counts of the old wording, not Pāli-anchored: an upper bound where the word has other uses
(noted in the proposal).

usage: python3 -I -X utf8 backport_count.py
"""
import re, sys, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(HERE))
import build_std as B

P1 = REPO / "0-INBOX/temp/pipeline/pi-1-std-terms"
TB1 = {"hi": P1 / "pi-1-pali-hindi-termbase-std.md", "mr": P1 / "pi-1-pali-marathi-termbase-std.md"}
TX1 = {"hi": REPO / "AI_translation/hindi/pi-1-hindi-plain.md", "mr": REPO / "AI_translation/marathi/pi-1-marathi-plain.md"}
TX2 = {"hi": REPO / "AI_translation/hindi/pi-2-hindi-plain.md", "mr": REPO / "AI_translation/marathi/pi-2-marathi-plain.md"}
L = "ऀ-ॣॱ-ॿ"
W, E = "(?<![" + L + "])", "(?![" + L + "])"

# the old wording in the text, per decision: (pi-1 approved text form, pi-2 plain text form), per language
OLD = {
    "D5b sasaṅkhāra": {"hi": ("प्रेरणा सहित|प्रेरणा से", "प्रेरणा सहित|प्रेरणा से"), "mr": ("प्रयासासह|प्रयासाने", "प्रयासासह|प्रयासाने")},
    "D15a paṭipadā": {"hi": (W + "प्रगति", W + "प्रगति"), "mr": (W + "वाटचाल", W + "वाटचाल")},
    "D15a abhiññā": {"hi": ("उच्च ज्ञान", "उच्च ज्ञान"), "mr": ("उच्च ज्ञान", "उच्च ज्ञान")},
    "D15b sense names": {"hi": (W + "(?:आँख|कान|नाक|जीभ)" + E, W + "(?:आँख|कान|नाक|जीभ)" + E),
                         "mr": (W + "(?:डोळ|कान|नाक|जीभ|जिभे)", W + "(?:डोळ|कान|नाक|जीभ|जिभे)")},
    "D15b kāya (sense uses)": {"hi": ("शरीर(?:-इन्द्रिय| का आयतन| की धातु| से होने वाल| का स्पर्श| के स्पर्श)",
                                      "शरीर(?:-इंद्रिय| का इंद्रिय-क्षेत्र| का तत्व| की चेतना| का संपर्क| के संपर्क)"),
                               "mr": ("शरीर(?:-इन्द्रिय|ाचे आयतन|ाचा धातू|ाद्वारे होणार|ाचा स्पर्श|ाच्या स्पर्श)",
                                      "शरीर(?:-इंद्रिय|ाचे इंद्रिय-क्षेत्र|ाचे तत्त्व|ाची चेतना|ाचा संपर्क|ाच्या संपर्क)")},
    "D16 title": {"hi": ("धम्मसंगणी", "विस्तृत विश्लेषण"), "mr": ("धम्मसंगणी", "ग्रंथ समाप्त|^# .*विश्लेषण")},
    "D17 vāyāma": {"hi": ("सम्यक प्रयास", "सही प्रयास"), "mr": ("सम्यक प्रयत्न", "योग्य प्रयत्न")},
    "D20 cetovimutti": {"hi": ("चित्त की विमुक्ति|मन की मुक्ति", "मन की मुक्ति"), "mr": ("चित्ताची विमुक्ती|मनाची मुक्ती", "मनाची मुक्ती")},
    "D20 māna": {"hi": ("अहंकार", "अहंकार"), "mr": ("अहंकार", "अहंकार")},
    "D21 chanda": {"hi": (W + "चाह" + E, W + "चाह" + E), "mr": (W + "इच्छ", W + "इच्छ")},
    "D21 kāma": {"hi": ("इन्द्रिय-सुख", "इंद्रिय-सुख"), "mr": ("इन्द्रियसुख", "इंद्रियसुख")},
    "D22 somanassa": {"hi": ("प्रसन्नता", "प्रसन्नता"), "mr": (W + "आनंद", W + "आनंद")},
    "D22 domanassa": {"hi": (W + "उदासी", W + "उदासी"), "mr": ("खिन्नत", "खिन्नत")},
    "D23 bhavataṇhā": {"hi": ("अस्तित्व की तृष्णा", "अस्तित्व की तृष्णा"), "mr": ("अस्तित्वाची तृष्णा", "अस्तित्वाची तृष्णा")},
    "D23 vibhava": {"hi": ("अनस्तित्व", "अनस्तित्व"), "mr": ("भव नष्ट हो|अस्तित्व नष्ट", "अस्तित्व नष्ट")},
    "D25 agati": {"hi": ("अनुचित मार्ग", "ग़लत राह|ग़लत राह"), "mr": ("अयोग्य मार्ग", "चुकीच्या वाटे|चुकीची वाट")},
    "D26 paṭiccasamuppāda links": {"hi": ("नाम और रूप|छह आयतन|बुढ़ाप[ाे] और मृत्यु|" + W + "विलाप|निराशा",
                                          "नाम और रूप|छह आयतन|बुढ़ाप[ाे] और मृत्यु|" + W + "विलाप|निराशा"),
                                   "mr": ("नाम आणि रूप|सहा आयतन|वार्धक्य|" + W + "विलाप|निराशा",
                                          "नाम आणि रूप|सहा आयतन|वार्धक्य|" + W + "विलाप|निराशा")},
    "D27 kodha": {"mr": (W + "राग" + E, W + "राग" + E)},
    "D28 sato, satimā": {"hi": (W + "सजग" + E, W + "सजग" + E), "mr": (W + "सजग" + E, W + "सजग" + E)},
    "D28 sampajāno": {"hi": ("स्पष्ट समझ रख", "स्पष्ट समझ रख"), "mr": ("स्पष्ट जाणीव असलेला", "स्पष्ट जाणीव असलेला")},
    "D28 samāhita": {"hi": (W + "एकाग्र" + E + "|एकाग्रता से रहित", W + "एकाग्र" + E + "|एकाग्रता से रहित"),
                     "mr": (W + "एकाग्र" + E + "|एकाग्र नसलेल", W + "एकाग्र" + E + "|एकाग्र नसलेल")},
    "D28 aṭṭhaṅgika": {"hi": ("आठ अंगों वाल", "आठ अंगों वाल"), "mr": ("आठ अंगांच", "आठ अंगांच")},
    "D29 dhammavicaya": {"hi": ("छानबीन[^।\n]{0,12}(?:सम्बोध्यंग|संबोध्यंग|जागृति)", "छानबीन[^।\n]{0,12}(?:सम्बोध्यंग|संबोध्यंग|जागृति)"),
                         "mr": ("छाननी[^.\n]{0,12}(?:सम्बोध्यंग|संबोध्यंग|जागृती)", "छाननी[^.\n]{0,12}(?:सम्बोध्यंग|संबोध्यंग|जागृती)")},
    "review #19 micchācāra": {"hi": ("दुराचार", "दुराचार"), "mr": ("गैरवर्तन", "गैरवर्तन")},
}
# the review fixes pi-1 shares (Pāli key regex, old pi-1 rendering regex, old text form)
REVIEW = [
    ("#13 rūpī", "mr", r"^rūpī$", r"^भौतिक$", None),
    ("#28 an implicit citta", "hi", r"kusalato|kusalābyākate", r"कुशल मन|अव्याकृत मन", "कुशल मन|अव्याकृत मन"),
    ("#29 cuti", "hi", r"^cuti$|^cavanatā$|^cuto$", r"मरना|मृत्यु|च्युत हो", None),
    ("#29 cuti", "mr", r"^cuti$|^cavanatā$|^cuto$", r"मृत्यू", None),
    ("#33 diṭṭhigata", "mr", r"diṭṭhigat", r"चुकीच", "चुकीचे मत|चुकीची मते"),
    ("#34 manosañcetanā", "hi", r"manosañcetan", r"मानसिक चेतना", "मानसिक चेतना"),
    ("#34 manosañcetanā", "mr", r"manosañcetan", r"मानसिक चेतन", "मानसिक चेतन"),
    ("#42 apariyāpanna", "hi", r"apariyāpann", r"न समाई हुई", None),
    ("#2 ceto", "hi", r"\bcetas(?!ik)|\bceto(?!samphass|vimutt)", r"(?<![ऀ-ॣ])मन(?![ऀ-ॣ])", None),
    ("#2 ceto", "mr", r"\bcetas(?!ik)|\bceto(?!samphass|vimutt)", r"(?<![ऀ-ॣ])मन(?=[ाे]|(?![ऀ-ॣ]))", None),
    ("#41 abbhutadhamma, asaddhamma", "hi", r"abbhutadhamm|asaddhamm", r"घटना|गुण", None),
    ("#41 abbhutadhamma, asaddhamma", "mr", r"abbhutadhamm|asaddhamm", r"घटना|शिकवण|गोष्टी", None),
    ("#36 asaññasatta", "hi", r"asaññasatt", r"रहित", None),
    ("#36 asaññasatta", "mr", r"asaññasatt", r"नसलेल", None),
]


def entries(path):
    out = []
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = B.LINE.match(line)
        if m:
            out.append((i, m.group(1), [s.rsplit(": ", 1) for s in m.group(2).split("; ") if ": " in s]))
    return out


def tcount(rx, path):
    t = path.read_text(encoding="utf-8")
    t = t.split("\n---\n", 1)[1] if t.startswith("---\n") else t     # the text, not the front matter
    return len(re.findall(rx, t, re.M))


def main():
    rows = ["item\tlang\tpi-1 entries\tpi-1 entry keys (first 12)\tpi-1 text occurrences of the old form\t"
            "pi-2 plain text occurrences"]
    for lang in ("hi", "mr"):
        changed = collections.defaultdict(list)
        for i, key, ss in entries(TB1[lang]):
            for g, h in ss:
                fired = set()
                h2 = B.convert(lang, key, h, collections.Counter(), fired, dec=True)
                if h2 != h:
                    for n in fired:
                        if key not in changed[n]:
                            changed[n].append(key)
        names = [n for n, *_ in (B.DEC_HR if lang == "hi" else B.DEC_MR)]
        seen = set()
        for n in names + [k for k in OLD if k not in names]:
            if n in seen:
                continue
            seen.add(n)
            keys = changed.get(n, [])
            o = OLD.get(n, {}).get(lang)
            spec = dict((r[0], r[1]) for r in (B.DEC_HR if lang == "hi" else B.DEC_MR)).get(n)
            if o and spec:   # also the pi-1 entries that have the old form under the rule's Pāli (a different pi-1 wording)
                pal = B.Pali(spec)
                for i, key, ss in entries(TB1[lang]):
                    if key not in keys and pal.count(key.lower()) and any(re.search(o[0], h) for g, h in ss):
                        keys.append(key)
            t1 = tcount(o[0], TX1[lang]) if o else ""
            t2 = tcount(o[1], TX2[lang]) if o else ""
            if not keys and not t1 and not t2:
                continue
            rows.append(f"{n}\t{lang}\t{len(keys)}\t{', '.join(keys[:12])}\t{t1}\t{t2}")
        for name, lg, kp, rp, tx in REVIEW:
            if lg != lang:
                continue
            keys = [key for i, key, ss in entries(TB1[lang]) if re.search(kp, key.lower()) and any(re.search(rp, h) for g, h in ss)]
            rows.append(f"review {name}\t{lang}\t{len(keys)}\t{', '.join(keys[:12])}\t{tcount(tx, TX1[lang]) if tx else ''}\t")
        # the footnote and the pi-1 back-port of the new terms (backport-*.tsv, built by build_std.py)
        bp = [l.split("\t")[0] for l in (HERE / f"backport-{lang}.tsv").read_text(encoding="utf-8").splitlines()[1:] if l]
        rows.append(f"new pi-2 terms in senses pi-1 left plain (D20, backport-{lang}.tsv)\t{lang}\t{len(set(bp))}\t"
                    f"{', '.join(sorted(set(bp))[:12])}\t\t")
    rows.append(f"review #31 the मात्सर्य footnote\tboth\t1 footnote row per language\tmacchariya\t"
                f"hi {tcount('मात्सर्य', TX1['hi'])}, mr {tcount('मात्सर्य', TX1['mr'])} (term occurrences)\t")
    (HERE / "backport-counts.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(rows))


if __name__ == "__main__":
    main()
