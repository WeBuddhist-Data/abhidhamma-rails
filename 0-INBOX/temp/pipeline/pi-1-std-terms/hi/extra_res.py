"""Mismatch resolutions for the extra rules (swap_rules.py), per rule: block -> (action, reason), as in
../../pi-1-hi-practitioners/res_tables.py: ok = counts differ but every Hindi match is the term (apply);
apply = the Pāli lacks the word but the Hindi renders it implicitly; skip = leave the block; custom = own subs."""
R = {}
HONLY = {}


def group(rule, action, reason, ids):
    d = R.setdefault(rule, {})
    for i in ids.split():
        d[i] = (action, reason)


def custom(rule, block, reason, subs):
    R.setdefault(rule, {})[block] = ("custom", reason, subs)


def get(rule):
    return R.get(rule, {})


FORMLESS = [("अनंत आकाश (?:का|के) आयतन", "आकाशानन्त्यायतन"), ("अनंत विज्ञान (?:का|के) आयतन", "विज्ञानानन्त्यायतन"),
            ("कुछ भी न होने (?:का|के) आयतन", "आकिंचन्यायतन"), ("न संज्ञा, न संज्ञा के अभाव (?:का|के) आयतन", "नैवसंज्ञानासंज्ञायतन")]

HONLY["sampajañña"] = "«स्पष्ट समझ रखते हुए» renders the adjective sampajāno (termbase: kept), not sampajañña"
HONLY["byāpāda"] = "the Hindi दुर्भावना here renders byāpatti / byāpajjanā (dosa synonyms), not byāpāda"
HONLY["bhava"] = "«अस्तित्व के लोकों में (न) समाए हुए» renders (a)pariyāpanna (termbase: kept), not bhava"

group("macchariya", "ok", "maccharino (stingy persons) is the adjective «कंजूस», kept as the termbase has it", "1-1333")
group("sañcetanā", "ok", "manosañcetanāhāro is «मानसिक चेतना रूपी आहार» (termbase manosañcetanā: मानसिक चेतना), not the verbal noun", "1-70 1-126")
group("sañcetanā", "ok", "two manosañcetanāhāro («मानसिक चेतना रूपी आहार») and one sañcetanā («इरादा करना»); only the latter changes", "1-72")
group("paṭigha", "ok", "paṭighasaññā is the perception of sensory impingement («टकराव की संज्ञाओं»), not aversion; nothing to change",
      "1-265 1-273 1-501 1-579")
group("nāma", "ok", "nāmaṃ nāmakammaṃ nāmadheyyaṃ here is 'name, designation' («नाम, नामकरण …»), not nāma (mentality); nothing to change",
      "1-1313 1-1314 1-1315")
custom("sambojjhaṅga", "1-1361", "«Sattapi bojjhaṅgā»: the plain «जागृति के सातों अंग» becomes «सातों बोध्यंग»",
       [("जागृति के सातों अंग", "सातों बोध्यंग")])

group("macchariya", "ok", "maccheraṃ («इस प्रकार की जो कंजूसी») is the term without the macchar- spelling; the verbal nouns maccharāyanā, maccharāyitattaṃ keep «कंजूसी करना / कंजूसी से भरा होना» (termbase)", "1-1127")
