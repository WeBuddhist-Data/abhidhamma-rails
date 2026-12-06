"""pi-3 Hindi back to the plain profile with pi-1's renderings (pi-2's where pi-1 lacks the term), as changes to the
colleague's pi-3 swap rules (../hi/swap_rules.py) and rework (../hi/rework.py), run by rerun.py --pi1 from the plain
chapters (../backup-hi-text/). Adapted from ../../pi-2-std-terms/plain-fix/pi1_rules.py (copied, not imported).
DRAFT (Phase A, 2026-12-05): the verdicts marked «choice» in famcmp.tsv wait for the user's approval.

DROP: the family is not run, so the plain wording stays; for these the plain wording IS pi-1's (pi-2's) rendering:
आँख / कान / नाक / जीभ / शरीर, प्रसन्नता, उदासी, विलाप, निराशा, उत्पत्ति, अंत (pi-1 / pi-2); विधि for *naya* (pi-1 *nayo*
विधि, «चार-चार की विधि»); the book title «तत्वों पर चर्चा» (the title in use, unchanged; no bracket gloss).
REWRITE: the family runs with pi-1's (pi-2's) form instead of the colleague's.
"""
import re
import swap_rules as SR
import gswap
from common import W, E, L

DROP = {
    "Dhātukathā (D31)", "naya: esa nayo (D34)",
    "cakkhu (organ)", "sota (organ)", "ghāna (organ)", "jivhā (organ)", "kāya (organ)",
    "somanassa", "domanassa", "paridevo", "upāyāsa", "samudaya", "nirodha", "maggasacca",
}
SENSE = {"cakkhu": "आँख", "sota": "कान", "ghāna": "नाक", "jivhā": "जीभ", "kāya": "शरीर"}
CHANGED = []   # families whose count differs from the colleague's frozen count (expected None, reported)
IND_PI1 = {"उत्साह": "वीर्य", "सजगता": "स्मृति", "एकाग्रता": "समाधि", "समभाव": "उपेक्षा"}   # प्रसन्नता / उदासी stay (pi-1, pi-2)


def _viññāṇa(org):
    """«आँख की चेतना» -> «आँख से होने वाला विज्ञान» (m; वाले before a postposition), as pi-1"""
    def sg(m):
        return org + (" से होने वाले विज्ञान" if gswap.POSTP.match(m.string[m.end():]) else " से होने वाला विज्ञान")
    return [(W + org + " की चेतनाओं", org + " से होने वाले विज्ञानों"), (W + org + " की चेतना" + E, sg)]


def _ka(m):
    """«X लोक का भव» (pi-2); «के» before a postposition («अभौतिक लोक के भव से»)"""
    return "के" if gswap.POSTP.match(m.string[m.end():]) else "का"


def _gendered(r, change):
    r.func = gswap.from_subs(r.subs, change); r.gsubs = r.subs; r.subs = []
    return r


def _new(r, subs, gender=None):
    n = SR.Fam(r.key, r.pali.pos.pattern + "".join(" MINUS " + x.pattern for x in r.pali.neg), subs)
    n.res = r.res; n.auto = r.auto; n.honly = r.honly; n.expected = r.expected
    return _gendered(n, gender) if gender else n


def patch(rules):
    out = []
    for r in rules:
        k = r.key
        if k in DROP:
            continue
        if k.endswith("viññāṇa") and k[:-len("viññāṇa")] in SENSE or k == "manoviññāṇa":
            org = SENSE.get(k[:-len("viññāṇa")], "मन")
            r = _new(r, _viññāṇa(org), "f2m")
        elif k.endswith("indriya") and k[:-len("indriya")] in SENSE:
            org = SENSE[k[:-len("indriya")]]
            r = _new(r, [(W + org + " की क्षमता" + E, org + "-इन्द्रिय")])
        elif k == "indriya (named)":
            rx, _ = r.subs[0]
            r.subs[0] = (rx, lambda m: IND_PI1.get(m.group(1), m.group(1)) + "-इन्द्रिय")
        elif k == "naya (D34)":
            # pi-1 nayo = विधि: the headings «पहली विधि» stay; only the nayamātikā title takes pi-1's mātikā «मूल सूची»
            r = _new(r, [(W + "विधियों की सूची", "विधियों की मूल सूची")]); r.expected = None; CHANGED.append(k)
        elif k == "nayamukha (D34)":
            # pi-1 / pi-2 lack nayamukha: the plain «दृष्टिकोण» stays, mātikā = «मूल सूची» (pi-1)
            r = _new(r, [(W + "दृष्टिकोणों की सूची", "दृष्टिकोणों की मूल सूची")])
        elif k == "kāmabhava":          # pi-2 ^2-234
            r = _new(r, [("इंद्रिय-सुखों के लोक में अस्तित्व", lambda m: "इन्द्रिय-सुखों के लोक " + _ka(m) + " भव")])
        elif k == "rūpabhava / arūpabhava":   # pi-2 ^2-234
            r = _new(r, [("(सूक्ष्म भौतिक|अभौतिक) लोक में अस्तित्व", lambda m: m.group(1) + " लोक " + _ka(m) + " भव")])
        elif k == "nevasaññānāsaññābhava":    # pi-2 ^2-234 «न संज्ञा, न असंज्ञा वाला भव»
            r = _new(r, [("न पहचान वाल([ाे]), न पहचान-रहित अस्तित्व", r"न संज्ञा, न असंज्ञा वाल\1 भव")])
        elif k == "vokāra (review #7)":       # pi-2 ^2-234 «एक समूह वाला भव, चार समूहों वाला भव»
            def vk(m):
                return m.group(1) + (" समूह" if m.group(1) == "एक" else " समूहों") + " वाल" + m.group(2) + " भव"
            r = _new(r, [(W + "(एक|चार|पाँच) घटक(?:ों)? वाल([ाे]) अस्तित्व", vk)])
        elif k == "citta":
            # «मन से होने वाला विज्ञान» is manoviññāṇa (pi-1), not citta
            r.subs = [(re.compile(rx.pattern.replace(W + "मन" + E, W + "मन" + E + "(?! से होने वाल)", 1)
                                  .replace(W + "मन(?=", W + "मन(?! से होने वाल)(?=", 1)), rep) for rx, rep in r.subs]
        elif k == "upādā":
            # pi-1: the absolutive «चार महाभूतों से व्युत्पन्न»; उपादाय only for the category (upādā rūpa / dhammā)
            r.subs = [(re.compile("(?<!महाभूतों से )" + rx.pattern), rep) for rx, rep in r.subs]
        elif k == "khandha":
            # pi-2's vokāra «एक समूह वाला भव» (made by the vokāra row above) is not khandha
            r.subs = [(re.compile(rx.pattern + "(?! वाल[ाे] भव)"), rep) for rx, rep in r.subs]
        elif k == "dhātu":
            # the book title «तत्वों पर चर्चा» (Dhātukathā) is kept as in use: the family leaves it
            r.subs = [(re.compile(rx.pattern + "(?! पर चर्चा)"), rep) for rx, rep in r.subs]
            r.func = gswap.from_subs(r.subs, "m2f")
        out.append(r)
    return out


REWORK_DROP = (
    "minor 6:",                 # ^3-5 «धम्मसंगणी (धम्मों की गणना)»: pi-1's title is «धम्मों की गणना», no bracket gloss
)


def patch_rework(rework):
    out = []
    for ch, kind, desc, rx, rep, exp in rework.FIXES:
        if desc.startswith(REWORK_DROP):
            continue
        out.append((ch, kind, desc, rx, rep, exp))
    # the dhātu swap's agreement (gswap m2f, PRE) may turn «X से होने वाले विज्ञान की धातु» into «वाली»: विज्ञान is masculine
    out.append((None, "agr", "pi-1 2026-12-05: «से होने वाली विज्ञान» → «से होने वाले विज्ञान» (विज्ञान m; the dhātu swap's agreement reached it)",
                "से होने वाली विज्ञान(?![" + L + "])", "से होने वाले विज्ञान", None))
    # the truth names as pi-2 (samudaya- / nirodha- / maggasacca: «उत्पत्ति का सत्य», «अंत का सत्य», «मार्ग का सत्य»)
    out.append((None, "term", "pi-2 2026-12-05: «दुःख की उत्पत्ति / दुःख के अंत / दुःख के अंत के मार्ग के सत्य» → «उत्पत्ति / अंत / "
                "मार्ग के सत्य» (the Pāli samudaya- / nirodha- / maggasacca, as pi-2)",
                r"दुःख (?:की उत्पत्ति|के अंत(?: के मार्ग)?) (?=(?:का|के) सत्य)",
                lambda m: "उत्पत्ति " if "उत्पत्ति" in m.group(0) else "मार्ग " if "मार्ग" in m.group(0) else "अंत ", None))
    # pi-1 «“जो अब तक नहीं जाना उसे मैं जान लूँगा” की इन्द्रिय» (no comma)
    out.append((None, "term", "pi-1 2026-12-05: «“जो अब तक नहीं जाना, उसे मैं जान लूँगा”» → no comma (pi-1, pi-2)",
                "“जो अब तक नहीं जाना, उसे", "“जो अब तक नहीं जाना उसे", None))
    # pi-1 aṭṭhaṅgika «आठ अंगों वाला मार्ग» (pi-1-differences-hi.tsv line 31; the plain pi-3 had अष्टांगिक)
    out.append((None, "term", "pi-1 2026-12-05: «आर्य अष्टांगिक मार्ग» → «आर्य आठ अंगों वाला / वाले मार्ग» (pi-1, pi-2)",
                r"अष्टांगिक मार्ग(?=( (?:से|के|का|की|में|को)(?![" + L + r"]))?)",
                lambda m: "आठ अंगों वाले मार्ग" if m.group(1) else "आठ अंगों वाला मार्ग", None))
    # pi-1 headings «बीच के बड़े / छोटे दो-दो के वर्गीकरण» (mahantara- / cūḷantaraduka), in the summary verses
    out.append((None, "term", "pi-1 2026-12-05: «बड़े / छोटे बीच वाले दो-दो के वर्गीकरणों» → «बीच के बड़े / छोटे दो-दो के "
                "वर्गीकरणों» (pi-1's headings)", r"(बड़े|छोटे) बीच वाले दो-दो के", r"बीच के \1 दो-दो के", None))
    rework.FIXES[:] = out
