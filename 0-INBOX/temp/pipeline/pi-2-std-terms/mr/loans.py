"""The Urdu-Persian and English loans in the Marathi pi-2 (summary.md: सुरू, बदल-, आजार-, बरोबरी-; the pi-1 set where pi-2
has it), replaced with the established literary word that fits the Pāli of the block (tipitaka-practitioner.md, word
stock); where the Hindi has a tatsama for the same Pāli word, the Marathi takes the same one. Adapted from
../../pi-1-std-terms/mr/loans.py. Each rule: (kind, description, pattern, replacement, Pāli anchor or None, expected),
applied to the masked block text after the rework and before the brackets and footnotes (finish.py). A block where the
pattern matches but whose Pāli lacks the anchor stops the build; so does a count that differs from the frozen one.
"""
import re
from common import L, mask
try:
    from frozen import FROZEN
except ImportError:
    FROZEN = {}
from engine import Pali

W = r"(?<![" + L + r"])"
E = r"(?![" + L + r"])"
RULES = [
    # kind, description, pattern, replacement, Pāli anchor, expected (frozen after the first reading)
    ("loan", "sadda: आवाज (Pers., m) → ध्वनी (m), as pi-1 and the Hindi ध्वनि; oblique «आवाजा- / आवाजां-» → «ध्वनी- / ध्वनीं-»",
     W + "आवाजां(?=[" + L + "])", "ध्वनीं", r"sadd(?!h)", None),
    ("loan", "sadda: oblique sg", W + "आवाजा(?=[" + L + "])", "ध्वनी", r"sadd(?!h)", None),
    ("loan", "sadda: direct", W + "आवाज" + E, "ध्वनी", r"sadd(?!h)", None),
    ("loan", "dovacassatā: सल्ला (Ar.) → उपदेश (m, as सल्ला; pi-1)", W + "सल्ला" + E, "उपदेश", r"vacass|vacassat", None),
    ("loan", "maccheraṃ maccharāyanā maccharāyitattaṃ: «अशा प्रकारची जी कंजुषी, मात्सर्य करणे, कंजुषी केलेली स्थिती» → «अशा प्रकारचे जे मात्सर्य, "
     "मात्सर्य करणे, मात्सर्य केलेली स्थिती» (pi-1)", r"अशा प्रकारची जी कंजुषी, मात्सर्य करणे, कंजुषी केलेली स्थिती",
     "अशा प्रकारचे जे मात्सर्य, मात्सर्य करणे, मात्सर्य केलेली स्थिती", r"maccharāy", None),
    ("loan", "appassutā: «कमी शिकलेला / कमी शिकलेली / कमी शिकलेल्या» (कमी, Pers.) → अल्पश्रुत (pi-1)", r"कमी शिकलेल(?:ा|ी|े|्या)", "अल्पश्रुत",
     r"appassut", None),
    ("loan", "bhavadiṭṭhi / vibhavadiṭṭhi (D23, «भवाची दृष्टी» / «विभवाची दृष्टी»; कायम, Ar.): «अस्तित्व कायम राहते ही दृष्टी» → «भवाची दृष्टी», "
     "«… या दृष्टीवर» → «भवाच्या दृष्टीवर», «अस्तित्व नष्ट होते या दृष्टीवर» → «विभवाच्या दृष्टीवर»",
     r"अस्तित्व कायम राहते ही दृष्टी|अस्तित्व कायम राहते या दृष्टीवर|अस्तित्व नष्ट होते या दृष्टीवर|“अस्तित्व कायम राहते",
     lambda m: {"अस्तित्व कायम राहते ही दृष्टी": "भवाची दृष्टी", "अस्तित्व कायम राहते या दृष्टीवर": "भवाच्या दृष्टीवर",
                "अस्तित्व नष्ट होते या दृष्टीवर": "विभवाच्या दृष्टीवर", "“अस्तित्व कायम राहते": "“भव टिकून राहतो"}[m.group(0)], r"bhav", None),
    ("loan", "mañjiṭṭhaka: किरमिजी (Ar.) → «मंजिष्ठ रंगाचे» (pi-1)", W + "किरमिजी" + E, "मंजिष्ठ रंगाचे", r"mañjiṭṭh", None),
    ("loan", "dhura (anikkhittadhuratā, dhuranikkhepo): जबाबदारी (Ar., f) → धुरा (f; pi-1)", W + "जबाबदारी" + E, "धुरा", r"dhur", None),
    ("loan", "bhūmi (^2-173): जमीन (Pers.) → भूमी", W + "जमीन" + E, "भूमी", r"bhūmi", None),
    ("loan", "khippaṃ: जलदपणे (Pers. jald) → शीघ्रपणे (the term list's शीघ्र)", W + "जलदपणे" + E, "शीघ्रपणे", r"khipp", None),
    ("loan", "adhimattā vātā (^2-176): «जोरदार वारे» (Pers. zōr) → «तीव्र वारे»", r"जोरदार वारे", "तीव्र वारे", r"adhimatt", None),
    ("loan", "aṅgaṇa (tīṇi aṅgaṇāni, the approved termbase): डाग (Pers.) → मल (m)", W + "डाग" + E, "मल", r"aṅgaṇ|\bmal", None),
    ("loan", "ādāsamaṇḍala: «तबकडीची झळाळी» (Ar.) → «मंडलाची झळाळी» (pi-1)", r"तबकडीची झळाळी", "मंडलाची झळाळी", r"maṇḍal", None),
    ("loan", "thāmo: ताकद (Ar., f) → शक्ती (f; pi-1)", W + "ताकद" + E, "शक्ती", r"thām", None),
    ("loan", "ussāho: हुरूप → उत्साह (m; pi-1)", W + "हुरूप" + E, "उत्साह", r"ussāh", None),
    ("loan", "etasmiṃ antare: «या दरम्यान» (Pers.) → «या अंतरात» (pi-1)", r"या दरम्यान", "या अंतरात", r"antar", None),
    ("loan", "surāmeraya (the approved termbase): दारू (Pers.) → सुरा", W + "दारू" + E, "सुरा", r"surā", None),
    ("loan", "manussarāhaseyyaka: «नजरेआड» (Ar. nazar) → «दृष्टीआड»", W + "नजरेआड" + E, "दृष्टीआड", r"rāhass?eyy", None),
    ("loan", "anatthaṃ (me carati …): नुकसान (Ar., n) → अहित (n; pi-1)", W + "नुकसान" + E + "(?= कर| केले)", "अहित", r"anatth", None),
    ("loan", "byasana (ñāti-, bhoga-, roga-, sīla-, diṭṭhibyasana): नुकसान → हानी (f, as ^2-907 «दृष्टीची हानी»)", W + "नुकसान" + E, "हानी", r"byasan", None),
    ("loan", "vipariṇata: «बदलून गेलेले / गेलेली / गेलेल्या» (बदल, Ar.) → «परिवर्तित झालेले …» (pi-1)", r"बदलून गेलेल(ा|ी|े|्या)", r"परिवर्तित झालेल\1",
     r"vipariṇat", None),
    ("loan", "vipariṇāmadhamma: «बदल पावणाऱ्या स्वभावाचे», «बदल पावणारे» → «परिवर्तन पावणाऱ्या …», «परिवर्तन पावणारे»", r"बदल पावणा(?=र|ऱ)", "परिवर्तन पावणा",
     r"vipariṇām", None),
    ("loan", "avipariṇāmadhamma / vipariṇāma: «बदलाचा स्वभाव», «बदलण्याने» → «परिवर्तनाचा स्वभाव», «परिवर्तनाने»", r"बदलाचा स्वभाव|बदलण्याने",
     lambda m: {"बदलाचा स्वभाव": "परिवर्तनाचा स्वभाव", "बदलण्याने": "परिवर्तनाने"}[m.group(0)], r"vipariṇām", None),
    ("loan", "sadisa / sadisamāna (मान family): «बरोबरीचा / बरोबरीची / बरोबरीचे» (Pers.) → समान; yugaggāha «बरोबरीची चढाओढ», «बरोबरीचा हट्ट» → «समानतेची …» "
     "(the approved termbase: बरोबरी → समानता)", r"बरोबरीची चढाओढ|बरोबरीचा हट्ट|बरोबरीच(?:ा|ी|े)(?= )",
     lambda m: {"बरोबरीची चढाओढ": "समानतेची चढाओढ", "बरोबरीचा हट्ट": "समानतेचा हट्ट"}.get(m.group(0), "समान"), r"sadis|yugaggāh|paḷās|palās", None),
    ("loan", "nipuṇa / anubyañjana: «बारकाईने» → «सूक्ष्मपणे», «बारकावे» → «अनुव्यंजने» (pi-1)", r"बारकाईने|बारकावे",
     lambda m: {"बारकाईने": "सूक्ष्मपणे", "बारकावे": "अनुव्यंजने"}[m.group(0)], r"anubyañjan|nipuṇ|upaparikkh|pavicay|vicay", None),
    ("loan", "asādu: बेचव (Pers. be-) → अरुचकर (pi-1)", W + "बेचव" + E, "अरुचकर", r"asādu", None),
    ("loan", "davāya / madāya: मौजेसाठी (Ar.) → क्रीडेसाठी, मस्तीसाठी (Pers.) → मदासाठी (pi-1)", r"मौजेसाठी|मस्तीसाठी",
     lambda m: {"मौजेसाठी": "क्रीडेसाठी", "मस्तीसाठी": "मदासाठी"}[m.group(0)], r"davāya|madāya", None),
    ("loan", "pucchañjikatā: लाचारी (Pers.) → चाटुकारिता (pi-1)", W + "लाचारी" + E, "चाटुकारिता", r"pucchañjik|puñcikat", None),
    ("loan", "sādhukamyatā / kattukamyatā: हौस (Ar., f) → कामना (f; pi-1)", W + "हौस" + E, "कामना", r"kamyat", None),
    ("loan", "anavasesa: «शिल्लक न» (Ar.) → «शेष न» (pi-1)", r"शिल्लक न", "शेष न", r"avases|asesa", None),
    ("loan", "diṭṭhivisūkāyika: «मतांची कसरत» (Ar.) → «मतांची विकृती» (pi-1)", r"मतांची कसरत", "मतांची विकृती", r"visūk", None),
    ("loan", "vīriyaṃ ārabhati (and āraddhavīriya): «वीर्य सुरू करतो / करत», «वीर्याला सुरू करतो, पूर्णपणे सुरू करतो», «वीर्य सुरू केलेल्याच्या» (सुरू, Ar.) "
     "→ «वीर्याचा आरंभ करतो …» (pi-1)", r"वीर्याला सुरू करतो, पूर्णपणे सुरू करतो|वीर्य सुरू केलेल्याच्या|वीर्य सुरू कर(तो|त)",
     lambda m: "वीर्याचा आरंभ करतो, पूर्णपणे आरंभ करतो" if m.group(0).startswith("वीर्याला") else ("वीर्याचा आरंभ केलेल्याच्या" if "केलेल्याच्या" in m.group(0) else "वीर्याचा आरंभ कर" + m.group(1)),
     r"ārabh|āraddh", None),
    ("loan", "āraddhaṃ hoti vīriyaṃ (^2-467): «वीर्य सुरू झालेले असते» → «वीर्य आरंभिलेले असते»", r"वीर्य सुरू झालेले असते", "वीर्य आरंभिलेले असते", r"āraddh", None),
    ("loan", "kāyakammaṃ vacīkammaṃ paṭṭhapeti (^2-751, ^2-766): «कम्म सुरू केले जाते» → «कम्म आरंभिले जाते»", r"कम्म सुरू केले जाते", "कम्म आरंभिले जाते",
     r"paṭṭhap", None),
    ("loan", "ālapanā (^2-862 …): «बोलणे सुरू करणे» → «बोलणे आरंभिणे»", r"बोलणे सुरू करणे", "बोलणे आरंभिणे", r"ālapan", None),
    ("loan", "viññatti (the approved termbase): «सूचक इशारे देणे» (Pers.) → «संकेत करणे»", r"सूचक इशारे देणे", "संकेत करणे", r"viññatt|nemittik", None),
    ("loan", "gilāna / byādhi / ābādha: आजार (Pers., m) → रोग (m): «आजारातून», «आजाराची भीती», «थोडासा आजार», «आजारपणातील» → «रोगकाळातील», "
     "«आजारी असल्यासारखे» → «रोगी असल्यासारखे»", r"आजारपणातील|आजारी|आजार(?=[" + L + r"]| )",
     lambda m: {"आजारपणातील": "रोगकाळातील", "आजारी": "रोगी"}.get(m.group(0), "रोग"), r"gilān|byādh|ābādh", None),
    ("loan", "sahassa: हजार (Pers.) → सहस्र (the approved termbase)", W + "हजार" + E, "सहस्र", r"sahass", None),
    ("loan", "parikkhāra (^2-513 …): सामान (Pers., n) → सामग्री (f), with its genitive", r"(?:(\S+)चे )?सामान" + E,
     lambda m: ((m.group(1) + "ची ") if m.group(1) else "") + "सामग्री", r"parikkhār|upakaraṇ|bhaṇḍ", None),
]


def apply(data, P, log):
    errors = []
    for kind, desc, pat, rep, anchor, exp in RULES:
        exp = exp if exp is not None else FROZEN.get("loan:" + desc)
        rx = re.compile(pat); pr = Pali(anchor) if anchor else None; n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                m, restore = mask(b[1])
                if not rx.search(m):
                    continue
                if pr and pr.count(P[b[0]]) == 0:
                    errors.append(f"loan {desc[:50]}: {b[0]} matches but its Pāli lacks {anchor}")
                    continue
                m2, k = rx.subn(rep, m); n += k; ids.append(b[0]); b[1] = restore(m2)
        log.append(("", kind, desc, n, exp, ids))
        if exp is not None and n != exp:
            errors.append(f"loan {desc[:60]}: {n} != {exp}")
    return errors
