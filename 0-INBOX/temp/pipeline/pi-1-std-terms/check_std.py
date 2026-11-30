"""Checks for the corrected std termbases (2026-11-30).

1. Parse check: every line is 'key: {gloss: rendering; …}' as build_std.py reads it, every sense has ': ' as the
   adherence parsers (hindi_termbase_adherence.py, marathi_termbase_adherence.py) need, every rendering has Devanāgarī,
   and the keys are the plain termbase's keys in the same order.
2. Agreement scan: in every entry that differs from the plain termbase, the gender of the words around each standard
   term (genitive before it, participle or adjective before it, the verb after it) against the term's gender.
3. Leftover scan: forms the corrections remove (धर्म, कर्म, ग़लत, the anusvāra spellings, पुद्गल …).

usage: python3 -I -X utf8 check_std.py   (writes check-results.txt)
"""
import re, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
L = "ऀ-ॣॱ-ॿ"
LINE = re.compile(r"^(.*?): \{(.*)\}\s*$")
PAIRS = {"hi": (REPO / "AI_translation/hindi/pi-1-pali-hindi-termbase-plain.md", HERE / "pi-1-pali-hindi-termbase-std.md"),
         "mr": (REPO / "AI_translation/marathi/pi-1-pali-marathi-termbase-plain.md", HERE / "pi-1-pali-marathi-termbase-std.md")}

G = {
    "hi": {"m": "धम्म कम्म संस्कार मानस सम्प्रजन्य अपत्राप्य अनपत्राप्य व्यापाद अव्यापाद शमथ ग्रन्थ कायग्रन्थ ओघ योग नीवरण उपादान "
                "परामर्श शीलव्रतपरामर्श शीलव्रतोपादान औद्धत्य कौकृत्य स्त्यान मिद्ध मात्सर्य प्रतिघ प्रतीत्यसमुत्पाद स्पर्श स्प्रष्टव्य वितर्क विचार "
                "वीर्य मनस्कार विपाक आलम्बन भव हेतु आस्रव संयोजन क्लेश स्कन्ध आयतन विज्ञान चित्त कौशल अलोभ अद्वेष अमोह नाम शील "
                "बोध्यंग सम्बोध्यंग मिथ्यात्व सम्यक्त्व विज्ञानानन्त्यायतन".split(),
           "f": "वेदना संज्ञा चेतना प्रीति उपेक्षा समाधि स्मृति इन्द्रिय अभिध्या अनभिध्या मुदिता विपश्यना अविद्या विचिकित्सा धातु "
                "विज्ञप्ति प्रश्रब्धि संचेतना एकाग्रता सत्कायदृष्टि जीवितेन्द्रिय".split()},
    "mr": {"m": "धम्म संस्कार व्यापाद अव्यापाद शमथ ग्रन्थ कायग्रन्थ परामर्श शीलव्रतपरामर्श प्रतीत्यसमुत्पाद भव हेतू योग धातू स्पर्श वितर्क "
                "विचार विपाक आस्रव क्लेश स्कन्ध प्रतिघ मनस्कार ओघ प्रत्यय".split(),
           "f": "चेतना प्रीती उपेक्षा अभिध्या अनभिध्या मुदिता विचिकित्सा अविद्या वेदना संज्ञा समाधी स्मृती एकाग्रता विज्ञप्ती प्रश्रब्धी "
                "संचेतना विपश्यना सत्कायदृष्टी आसक्ती".split(),
           "n": "विज्ञान इन्द्रिय सम्प्रजन्य अपत्राप्य अनपत्राप्य औद्धत्य मिद्ध नाम वीर्य आलम्बन नीवरण कौकृत्य स्त्यान मात्सर्य महाभूत चित्त "
                "कम्म उपादान शीलव्रतोपादान संयोजन आयतन शील बोध्यंग सम्बोध्यंग कौशल्य स्प्रष्टव्य जीवितेन्द्रिय मिथ्यात्व सम्यक्त्व".split()},
}
# what is wrong before / after a term of each gender
HI_BAD = {"m": [r"(?:^|\s)की\s+$", r"वाली\s+$", r"(?:हुई|गई|चुकी)\s+$"],
          "f": [r"(?:^|\s)(?:का|के)\s+$", r"वाला\s+$", r"(?:हुआ|गया|चुका)\s+$"]}
HI_BAD_AFTER = {"m": [r"^\s+(?:कही जाती|होती|उत्पन्न होती)"], "f": [r"^\s+(?:कहा जाता|होता|उत्पन्न होता)"]}
MR_BAD = {"m": [r"(?:^|[" + L + r"])ची\s+$", r"(?:ली|णारी)\s+$"],
          "f": [r"(?:^|[" + L + r"])(?:चा|चे)\s+$", r"(?:ला|णारा)\s+$"],
          "n": [r"(?:^|[" + L + r"])चा\s+$", r"(?:लेला|णारा)\s+$"]}


PART = {"hi": re.compile(r"(?<![" + L + r"])(?:वाल|हु|गय|चुक)(ा|ी|े|आ|ई|ए)(?![" + L + r"])"),
        "mr": re.compile(r"(?<![" + L + r"])[" + L + r"]*(?:लेल|णार|णाऱ)(ा|ी|े|्या)(?![" + L + r"])")}
GENW = {"hi": r"का|के|की", "mr": r"[" + L + r"]+(?:चा|ची|चे|च्या)"}


def _badp_hi(g, end, plural):
    return (g == "f" and end in ("ा", "आ")) or (g == "m" and end in ("ी", "ई"))


def _badp_mr(g, end, plural):
    if end == "्या":
        return False
    if g == "f":
        return end in ("ा", "े")
    if g == "m":
        return end == "ी" or (end == "े" and not plural)
    return end == "ा" or (end == "ी" and not plural)


BADP = {"hi": _badp_hi, "mr": _badp_mr}


def entries(path):
    out = []
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = LINE.match(line)
        out.append((i, line, m))
    return out


def main():
    rep = []
    for lang, (plain, std) in PAIRS.items():
        P, S = entries(plain), entries(std)
        errs = []
        if len(P) != len(S):
            errs.append(f"line count {len(P)} != {len(S)}")
        for (i, pl, pm), (_, sl, sm) in zip(P, S):
            if not sm:
                errs.append(f"{i}: no 'key: {{…}}'"); continue
            if pm and pm.group(1) != sm.group(1):
                errs.append(f"{i}: key {sm.group(1)} != plain {pm.group(1)}")
            body = sl.split(": {", 1)[1][:-1]
            for s in body.split("; "):
                if ": " not in s:
                    errs.append(f"{i}: sense without ': ' «{s[:60]}»")
                elif not re.search("[" + L + "]", s.rsplit(": ", 1)[1]):
                    errs.append(f"{i}: rendering without Devanāgarī «{s[-60:]}»")
        rep.append(f"[{lang}] parse check: {len(S)} lines, {len(errs)} errors")
        rep += ["   " + e for e in errs]

        # agreement
        gender = {w: g for g, ws in G[lang].items() for w in ws}
        TERM = re.compile(r"(?<![" + L + r"-])(" + "|".join(sorted(map(re.escape, gender), key=len, reverse=True)) + r")(?![" + L + r"])")
        flagged, checked = [], 0
        for (i, pl, pm), (_, sl, sm) in zip(P, S):
            if pl == sl or not sm:
                continue
            for s in sm.group(2).split("; "):
                if ": " not in s:
                    continue
                h = s.rsplit(": ", 1)[1]
                for m in TERM.finditer(h):
                    checked += 1
                    t, g = m.group(1), gender[m.group(1)]
                    before = re.sub(r"(?:… |\([^)]*\) )$", "", h[:m.start()])
                    after = h[m.end():]
                    bad = HI_BAD if lang == "hi" else MR_BAD
                    hit = [p for p in bad.get(g, []) if re.search(p, before)]
                    if lang == "hi":
                        hit += [p for p in HI_BAD_AFTER.get(g, []) if re.search(p, after)]
                    if hit:
                        flagged.append(f"{i} {sm.group(1)}: «{h}» ({t} {g})")
                # the head noun at the end of the phrase and the participles that belong to it
                hm = re.search(r"(?<![" + L + r"-])(" + "|".join(sorted(map(re.escape, gender), key=len, reverse=True)) + r")$", h)
                if hm:
                    t, g = hm.group(1), gender[hm.group(1)]
                    gl = s.rsplit(": ", 1)[0]
                    plural = " pl" in gl and " sg" not in gl
                    if re.search(r" (?:और|व|आणि|तथा) \S+$", h[:hm.start()] + "x"):
                        plural = True   # two coordinated nouns: the participle is plural
                    for pm_ in PART[lang].finditer(h[:hm.start()]):
                        rest = h[pm_.end():hm.start()]
                        if re.match(r"^ (?:\S+ ){0,2}?\S*(?:" + GENW[lang] + r")(?: |$)", rest) and not PART[lang].search(
                                rest.split(" ")[1] if len(rest.split(" ")) > 1 else ""):
                            continue   # belongs to the noun of a genitive before the head
                        end = pm_.group(1)
                        if BADP[lang](g, end, plural):
                            flagged.append(f"{i} {sm.group(1)}: «{h}» (head {t} {g}, participle …{pm_.group(0)})")
                            break
        rep.append(f"[{lang}] agreement scan: {checked} term occurrences in changed entries, {len(flagged)} flagged")
        rep += ["   " + f for f in flagged]

        # leftovers of the forms the corrections remove
        LEFT = {"hi": ["धर्म", "कर्म", "ग़लत", "ग़लत", "पुद्गल", "अपत्रपा", "स्कंध", "आलंबन", "इंद्रिय", "संप्रजन्य", "शीलव्रत-उपादान",
                       "जीवन-इन्द्रिय", "प्रशांति", "परिघटना", "शिक्षा", "मन का विषय", "मन के विषय", "इरादा", "सही"],
                "mr": ["धर्म", "कर्म", "पुद्गल", "ईर्ष्या", "अपत्रपा", "स्कंध", "आलंबन", "इंद्रिय", "संप्रजन्य", "ग्रंथ", "शीलव्रत-उपादान",
                       "जीवन-इन्द्रिय", "प्रशांती", "शिकवण", "मनाच्या विषय", "मनाचे विषय(?!ाशी)", "हेतुपूर्वक", "चिकटून राहण्या"]}[lang]
        cnt = collections.Counter()
        for (_, sl, sm) in S:
            if not sm:
                continue
            for s in sm.group(2).split("; "):
                if ": " in s:
                    h = s.rsplit(": ", 1)[1]
                    for w in LEFT:
                        if re.search(r"(?<![" + L + r"])" + w, h):
                            cnt[w] += 1
        rep.append(f"[{lang}] leftover forms: " + (", ".join(f"{w} {n}" for w, n in cnt.items()) or "none"))
    (HERE / "check-results.txt").write_text("\n".join(rep) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
