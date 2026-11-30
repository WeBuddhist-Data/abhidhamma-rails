"""termbase6.py: the step-6 changes to the approved Marathi termbase (pi-1-pali-marathi-termbase-std.md), approved by the
user on 2026-11-30 ("Yes, apply all", mr/fix6-brief.md): the proposals of mr/report.md plus the entries the step-6 text
corrections changed. Each edit replaces one rendering inside one entry line, and stops if the entry or the old rendering
is not found exactly once (so it runs only once). usage: termbase6.py [--write]
"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
TB = HERE.parent / "pi-1-pali-marathi-termbase-std.md"

# (group, key, old rendering text inside the entry, new text)
EDITS = [
    # --- lagging entries (as the Hindi step-6 re-approval)
    ("lagging", "ānañca", "as in ākāsānañca (compound member): अनंत", "as in ākāsānañca (compound member): आकाशानन्त्य"),
    ("lagging", "ānañcāyatana", "(compound member): अनंत", "(compound member): आकाशानन्त्यायतन"),
    ("lagging", "ānañcāyatanaṃ", "(nominative/accusative sg.): अनंत", "(nominative/accusative sg.): आकाशानन्त्यायतन"),
    ("lagging", "apaccavekkhaṇā", ": पुन्हा तपासून न पाहणे", ": प्रत्यवेक्षण न करणे"),
    ("lagging", "samuppāda", "(compound final): उत्पत्ती", "(compound final): समुत्पाद"),
    ("lagging", "sambuddhassa", ": जागृत बुद्ध", ": सम्बुद्ध"),
    ("lagging", "sambojjha", "(compound member): जागृती", "(compound member): सम्बोधी"),
    ("lagging", "patho", "path, way, in micchāpatho 'wrong path' and in dvedhāpatho 'forked path', a synonym of doubt "
     "(compound final): वाट", "way, in micchāpatho 'wrong path' (compound final): मार्ग; path, in dvedhāpatho 'forked path', "
     "a synonym of doubt (compound final): वाट"),
    # --- the meaning fixes (mr/rework-log.tsv, kind meaning)
    ("meaning", "saṃkilesikaṃ", ": क्लेशांकडे नेणारा", ": क्लेशांचा विषय होणारा"),
    ("meaning", "saṃkilesikameva", ": क्लेशांकडे नेणारेच", ": क्लेशांचा विषय होणारेच"),
    ("meaning", "saṃkilesikā", ": क्लेशांकडे नेणारा", ": क्लेशांचा विषय होणारा"),
    ("meaning", "dhammā saṃkilesikā", ": क्लेशांकडे नेणारे धम्म", ": क्लेशांचा विषय होणारे धम्म"),
    ("meaning", "saṃkilesikā dhammā", ": क्लेशांकडे नेणारे धम्म", ": क्लेशांचा विषय होणारे धम्म"),
    ("meaning", "dhammā asaṃkilesikā", ": क्लेशांकडे न नेणारे धम्म", ": क्लेशांचा विषय न होणारे धम्म"),
    ("meaning", "Asaṃkilesikā dhammā", ": क्लेशांकडे न नेणारे धम्म", ": क्लेशांचा विषय न होणारे धम्म"),
    ("meaning", "kilesavippayuttā saṃkilesikā", ": क्लेशांपासून वेगळा क्लेशांकडे नेणारा", ": क्लेशांपासून वेगळा, क्लेशांचा विषय होणारा"),
    ("meaning", "assutavā", ": न ऐकलेला", ": उपदेशाशी अनोळखी"),
    ("meaning", "amanussa", ": अमानवी जीव", ": मनुष्येतर"),
    ("meaning", "amanussasaddo", ": अमानवी जीवांचा आवाज", ": मनुष्येतर आवाज"),
    ("meaning", "āsevanā", ": सेवन", ": सतत आचरण"),
    ("meaning", "kadariyaṃ", ": कद्रूपणा", ": कृपणता"),
    ("meaning", "māyā", ": माया", ": कपट"),
    ("meaning", "khandhassa", "of an aggregate (genitive sg.): स्कन्ध",
     "of an aggregate (genitive sg.): स्कन्ध; of a mass, in dukkhakkhandhassa at ^1-1343 (genitive sg.): पुंज"),
    ("meaning", "pahātabbahetukā", "(nominative pl.): सोडले जाणारे हेतू असलेला",
     "(nominative pl.): सोडले जाणारे हेतू असलेला; in neva dassanena na bhāvanāya pahātabbahetukā, without roots to be "
     "abandoned by either (aṭṭhakathā on ^1-M1-9) (nominative pl.): सोडल्या जाणाऱ्या हेतूंपासूनही रहित"),
    # --- the citta member entries → चित्त (and their matrix siblings, made to match the text)
    ("citta", "Lokuttarakusalaṃ", ": लोकोत्तर कुशल मन", ": लोकोत्तर कुशल चित्त"),
    ("citta", "vipākaabyākataṃ", ": विपाक अव्याकृत मन", ": विपाक अव्याकृत चित्त"),
    ("citta", "kiriyāabyākataṃ", ": क्रिया अव्याकृत मन", ": क्रिया अव्याकृत चित्त"),
    ("citta", "abhiniropanā", ": मनाला विषयाकडे नेऊन ठेवणे", ": चित्ताला विषयाकडे नेऊन ठेवणे"),
    ("citta", "anusandhānatā", ": मनाचे विषयाशी सांधलेले असणे", ": चित्ताचे विषयाशी सांधलेले असणे"),
    ("citta", "anuparivatti", ": मनाला अनुसरणारा", ": चित्ताला अनुसरणारा"),
    ("citta", "anuparivattino", ": मनाला अनुसरणारा", ": चित्ताला अनुसरणारा"),
    ("citta", "saṃsaṭṭhā", ": मनाशी मिसळलेला", ": चित्ताशी मिसळलेला"),
    ("citta", "saṃsaṭṭha", ": मनाशी मिसळलेला", ": चित्ताशी मिसळलेला"),
    ("citta", "sahabhuno", ": मनासोबत अस्तित्वात असणारा", ": चित्तासोबत अस्तित्वात असणारा"),
    ("citta", "saṃsaṭṭhā dhammā", ": मनाशी मिसळलेले धम्म", ": चित्ताशी मिसळलेले धम्म"),
    ("citta", "visaṃsaṭṭhā dhammā", ": मनाशी न मिसळलेले धम्म", ": चित्ताशी न मिसळलेले धम्म"),
    ("citta", "samuṭṭhānā dhammā", ": मनातून उद्भवलेले धम्म", ": चित्तातून उद्भवलेले धम्म"),
    ("citta", "anuparivattino dhammā", ": मनाला अनुसरणारे धम्म", ": चित्ताला अनुसरणारे धम्म"),
    ("citta", "saṃsaṭṭhasamuṭṭhānā dhammā", ": मनाशी मिसळलेल्या व मनातून उद्भवलेले धम्म",
     ": चित्ताशी मिसळलेले व चित्तातून उद्भवलेले धम्म"),
    ("citta", "saṃsaṭṭhasamuṭṭhānasahabhuno dhammā", ": मनाशी मिसळलेल्या मनातून उद्भवलेल्या व मनासोबत अस्तित्वात असणारे धम्म",
     ": चित्ताशी मिसळलेले, चित्तातून उद्भवलेले व चित्तासोबत अस्तित्वात असणारे धम्म"),
    ("citta", "saṃsaṭṭhasamuṭṭhānānuparivattino dhammā", ": मनाशी मिसळलेल्या मनातून उद्भवलेल्या व मनाला अनुसरणारे धम्म",
     ": चित्ताशी मिसळलेले, चित्तातून उद्भवलेले व चित्ताला अनुसरणारे धम्म"),
    ("citta", "cittasaṃsaṭṭhasamuṭṭhānānuparivattino", ": चित्ताशी मिसळलेला आणि चित्तातून उद्भवलेला व चित्ताला अनुसरणारा",
     ": चित्ताशी मिसळलेला, चित्तातून उद्भवलेला व चित्ताला अनुसरणारा"),
    ("citta", "dhammā cittasaṃsaṭṭhasamuṭṭhānā", ": चित्ताशी मिसळलेल्या व चित्तातून उद्भवलेले धम्म",
     ": चित्ताशी मिसळलेले व चित्तातून उद्भवलेले धम्म"),
    ("citta", "dhammā no cittasaṃsaṭṭhasamuṭṭhānā", ": चित्ताशी मिसळलेल्या व चित्तातून उद्भवलेल्यांपैकी नसलेले धम्म",
     ": चित्ताशी मिसळलेले व चित्तातून उद्भवलेल्यांपैकी नसलेले धम्म"),
    ("citta", "no cittasaṃsaṭṭhasamuṭṭhānā dhammā", ": चित्ताशी मिसळलेल्या व चित्तातून उद्भवलेल्यांपैकी नसलेले धम्म",
     ": चित्ताशी मिसळलेले व चित्तातून उद्भवलेल्यांपैकी नसलेले धम्म"),
    ("citta", "dhammā cittasaṃsaṭṭhasamuṭṭhānasahabhuno",
     ": चित्ताशी मिसळलेल्या आणि चित्तातून उद्भवलेल्या व चित्तासोबत अस्तित्वात असणारे धम्म",
     ": चित्ताशी मिसळलेले, चित्तातून उद्भवलेले व चित्तासोबत अस्तित्वात असणारे धम्म"),
    ("citta", "dhammā no cittasaṃsaṭṭhasamuṭṭhānasahabhuno",
     ": चित्ताशी मिसळलेल्या आणि चित्तातून उद्भवलेल्या व चित्तासोबत अस्तित्वात असणाऱ्यांपैकी नसलेले धम्म",
     ": चित्ताशी मिसळलेले, चित्तातून उद्भवलेले व चित्तासोबत अस्तित्वात असणाऱ्यांपैकी नसलेले धम्म"),
    ("citta", "no cittasaṃsaṭṭhasamuṭṭhānasahabhuno dhammā",
     ": चित्ताशी मिसळलेल्या आणि चित्तातून उद्भवलेल्या व चित्तासोबत अस्तित्वात असणाऱ्यांपैकी नसलेले धम्म",
     ": चित्ताशी मिसळलेले, चित्तातून उद्भवलेले व चित्तासोबत अस्तित्वात असणाऱ्यांपैकी नसलेले धम्म"),
    ("citta", "dhammā cittasaṃsaṭṭhasamuṭṭhānānuparivattino",
     ": चित्ताशी मिसळलेल्या आणि चित्तातून उद्भवलेल्या व चित्ताला अनुसरणारे धम्म",
     ": चित्ताशी मिसळलेले, चित्तातून उद्भवलेले व चित्ताला अनुसरणारे धम्म"),
    ("citta", "dhammā no cittasaṃsaṭṭhasamuṭṭhānānuparivattino",
     ": चित्ताशी मिसळलेल्या आणि चित्तातून उद्भवलेल्या व चित्ताला अनुसरणाऱ्यांपैकी नसलेले धम्म",
     ": चित्ताशी मिसळलेले, चित्तातून उद्भवलेले व चित्ताला अनुसरणाऱ्यांपैकी नसलेले धम्म"),
    ("citta", "no cittasaṃsaṭṭhasamuṭṭhānānuparivattino dhammā",
     ": चित्ताशी मिसळलेल्या आणि चित्तातून उद्भवलेल्या व चित्ताला अनुसरणाऱ्यांपैकी नसलेले धम्म",
     ": चित्ताशी मिसळलेले, चित्तातून उद्भवलेले व चित्ताला अनुसरणाऱ्यांपैकी नसलेले धम्म"),
    # --- the compound-member entries, made to match the text
    ("compound", "kāma", "sensual pleasure, the sense sphere (compound member, as in kāmāvacara): इन्द्रियसुख",
     "the sense sphere, first member of kāmāvacara (compound member): काम; sensual pleasure (compound member, as in "
     "kāmacchanda, kāmarāga and kāmāsava): इन्द्रियसुख"),
    ("compound", "avacara", "(stem): लोकाशी संबंधित",
     "(stem), in kāmāvacara: कामावचर; in rūpāvacara: रूपावचर; in arūpāvacara: अरूपावचर"),
    ("compound", "avacaraṃ", "(neuter sg.): लोकाशी संबंधित",
     "(neuter sg.), in kāmāvacara: कामावचर; in rūpāvacara: रूपावचर; in arūpāvacara: अरूपावचर"),
    ("compound", "avacarā", "(feminine or pl.): लोकाशी संबंधित",
     "(feminine or pl.), in kāmāvacara: कामावचर; in rūpāvacara: रूपावचर; in arūpāvacara: अरूपावचर"),
    ("compound", "avacare", "(locative): लोकाशी संबंधित",
     "(locative), in kāmāvacara: कामावचर; in rūpāvacara: रूपावचर; in arūpāvacara: अरूपावचर"),
    ("compound", "avacarassa", "(genitive sg.): लोकाशी संबंधित",
     "(genitive sg.), in kāmāvacara: कामावचर; in rūpāvacara: रूपावचर; in arūpāvacara: अरूपावचर"),
    ("compound", "avacarameva", "(neuter sg.): लोकाशी संबंधित",
     "(neuter sg.), in kāmāvacara: कामावचर; in rūpāvacara: रूपावचर; in arūpāvacara: अरूपावचर"),
    ("compound", "Arūpa", "the immaterial sphere (compound member, as in arūpāvacara and arūpūpapatti): अभौतिक",
     "the immaterial sphere, first member of arūpāvacara (compound member): अरूप; immaterial (compound member, as in "
     "arūpajjhāna): अभौतिक"),
    ("compound", "bhūtā", "(nominative pl.): मूळ भौतिक घटक", "(nominative pl.): महाभूत"),
    ("compound", "bhūtaṃ", "(neuter sg.): मूळ भौतिक घटक", "(neuter sg.): महाभूत"),
    ("compound", "bhūtānaṃ", "(genitive pl.): मूळ भौतिक घटक", "(genitive pl.): महाभूत"),
    ("compound", "bhūtehi", "(instrumental): मूळ भौतिक घटक", "(instrumental): महाभूत"),
    ("compound", "uttarā", "(compound final): पलीकडील", "(compound final): लोकोत्तर"),
    ("compound", "samuppannā", "come into being (nominative pl. participle): उत्पन्न झालेला",
     "come into being, fully arisen, in the list of synonyms for uppanna (nominative pl. participle): उत्पन्न झालेला; "
     "arisen, in paṭiccasamuppannā (nominative pl. participle): समुत्पन्न"),
    ("compound", "samuppannā arūpino", ": उत्पन्न झालेला … अभौतिक", ": समुत्पन्न … अभौतिक"),
    ("compound", "samuppannā arūpino dhammā", ": उत्पन्न झालेल्या … अभौतिक धम्म", ": समुत्पन्न … अभौतिक धम्म"),
    ("compound", "samuppannesu", "come into being (locative pl. participle): उत्पन्न झालेला",
     "arisen, in paṭiccasamuppannesu (locative pl. participle): समुत्पन्न"),
    ("compound", "samuppannesu dhammesu", ": उत्पन्न झालेले धम्म", ": समुत्पन्न धम्म"),
    # --- the entries the step-6 text corrections changed
    ("text6", "kāya", "the group of mental factors (in kāyapassaddhi and similar): मनाचे सहचर",
     "the group of mental factors (in kāyapassaddhi and similar): मानसिक काया"),
    ("text6", "kāyassa", "the definition of torpor): मनाचे सहचर", "the definition of torpor): मानसिक काया"),
    ("text6", "Sāsavā kusalākusalā dhammā", ": आस्रवांचा विषय होणाऱ्या कुशल व अकुशल धम्म", ": आस्रवांचा विषय होणारे कुशल व अकुशल धम्म"),
    ("text6", "Sāsavā kusalābyākatā dhammā", ": आस्रवांचा विषय होणाऱ्या कुशल व अव्याकृत धम्म",
     ": आस्रवांचा विषय होणारे कुशल व अव्याकृत धम्म"),
    ("text6", "Sāsavā kusalākusalābyākatā dhammā", ": आस्रवांचा विषय होणाऱ्या कुशल अकुशल व अव्याकृत धम्म",
     ": आस्रवांचा विषय होणारे कुशल, अकुशल व अव्याकृत धम्म"),
]
# --- a new entry, after the sammā entry
NEW_AFTER = ("sammā", "sammākammanto: {right action, abstaining from the three kinds of bodily misconduct, a path factor "
             "(nominative sg., masculine in Marathi): सम्यक कर्मान्त}")


def main():
    text = TB.read_text(encoding="utf-8")
    assert "\r" not in text and text.endswith("\n")
    lines = text.split("\n")
    idx = {}
    for i, l in enumerate(lines):
        k = l.split(": {", 1)[0]
        if ": {" in l: idx.setdefault(k, []).append(i)
    errors = []; done = []
    for grp, key, old, new in EDITS:
        hits = idx.get(key, [])
        if len(hits) != 1:
            errors.append(f"{key}: {len(hits)} entries"); continue
        l = lines[hits[0]]
        if l.count(old) != 1:
            errors.append(f"{key}: old rendering found {l.count(old)} times"); continue
        lines[hits[0]] = l.replace(old, new); done.append((grp, key))
    k, new_line = NEW_AFTER
    if any(l.startswith("sammākammanto: {") for l in lines):
        errors.append("sammākammanto already present")
    elif len(idx.get(k, [])) != 1:
        errors.append(f"{k}: not found once")
    else:
        lines.insert(idx[k][0] + 1, new_line); done.append(("new", "sammākammanto"))
    for e in errors: print("ERR", e)
    import collections
    print(dict(collections.Counter(g for g, _ in done)), "edits", len(done), "of", len(EDITS) + 1)
    if "--write" in sys.argv:
        if errors: sys.exit("errors: nothing written")
        TB.write_text("\n".join(lines), encoding="utf-8", newline="\n")
        print("written", TB.name)


if __name__ == "__main__":
    main()
