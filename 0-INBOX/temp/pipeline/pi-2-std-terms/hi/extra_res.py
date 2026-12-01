"""Mismatch resolutions for swap_rules.py (Hindi pi-2), per rule: block -> (action, reason), as in
../../pi-1-std-terms/hi/extra_res.py: ok = counts differ but every Hindi match is the term (apply);
apply = the Pāli lacks the word but the Hindi renders it implicitly; skip = leave the block; custom = own subs.
Every entry was settled by reading the Pāli block next to the Hindi (ctx.py / mm.py)."""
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

# ---------------- dhamma: mind-object
group("dhamma: mind-object", "ok", "the six-object formula (rūpārammaṇaṃ vā …pe… dhammārammaṇaṃ vā): the Hindi «मन का विषय» recurs per member; every one is the mind-object", "2-328 2-331 2-353 2-744")
group("dhamma: mind-object", "ok", "dhammā loke piyarūpaṃ (and dhammasaññā, -sañcetanā, -taṇhā, -vitakka, -vicāra) in the second truth: every «मन के विषय(ों)» is the mind-object", "2-203 2-204")
group("dhamma: mind-object", "ok", "the twelve-base list and the anicca lines: «मन के विषय(ों)» is dhammāyatana / dhammā (the mind-objects)", "2-154 2-184 2-U64 2-U65 2-U66")

# ---------------- citta
group("citta", "ok", "the dosa / vicikicchā synonym lists (cittassa āghāto … anattamanatā cittassa, cittassa byāpatti): every unprotected मन is citta (manopadosa «मन का गहरा द्वेष» and manovilekha «मन की खरोंच» are protected as mano)", "2-542 2-557")

# ---------------- the sense organs (D15b)
group("kāya (organ)", "ok", "the kāyāyatana definition (yaṃ kāyo … yamhi kāyena …): every शरीर in the block is the sense organ", "2-160")
group("kāya (organ)", "skip", "kāyo here is the physical body in narrative (satipaṭṭhāna: ayameva kāyo loko; ujuṃ kāyaṃ), which keeps शरीर (D15b, profile)", "2-362 2-536")
custom("kāya (organ)", "2-905", "kāyena phoṭṭhabbaṃ phusitvā is the sense organ; «शरीर सुडौल बनाने» (maṇḍana, the physical body) keeps शरीर",
       [("शरीर से स्पर्श", "काय से स्पर्श")])
group("citta", "ok", "the citta synonym list, repeated per consciousness element (cittaṃ mano mānasaṃ …): the Hindi spells out a list the Pāli gives once more; every unprotected मन is citta", "2-184")
group("rūpa", "ok", "the speculative-view formula (rūpī … arūpī … attā): the Hindi «भौतिक रूप…» spells out the list per view; every one is rūpa", "2-974 2-976")
custom("citta", "2-467", "pītimanassa «जिसका मन उल्लास से भरा» (mana-, a bahubbīhi of mano) keeps मन; cittampi passambhati, cittaṃ samādhiyati, samāhitaṃ cittaṃ are citta",
       [("मन भी शांत", "चित्त भी शांत"), ("का मन एकाग्र", "का चित्त एकाग्र"), ("हुए मन को", "हुए चित्त को")])
group("citta", "ok", "cetopharaṇatā «मन से व्याप्त होना» (ceto), paracitte, cetaso ekodibhāvaṃ: every मन here is citta", "2-804")
custom("citta", "2-891", "anattamanatā cittassa is citta; «मन में जमाए रखना» is the plain idiom for another word (kept)", [("मन की अप्रसन्नता", "चित्त की अप्रसन्नता")])
custom("citta", "2-936", "cittassa āvaṭṭanā is citta; ābhogo «मन लगाना» and samannāhāro «मन को उस ओर ले जाना» are idioms for other words (kept)", [("मन का मुड़ना", "चित्त का मुड़ना")])

# ---------------- dhamma: the Teaching, kāma
custom("dhamma: Teaching", "2-724", "dhammaṃ jānāti (suttaṃ geyyaṃ …) and abbhutadhammaṃ are the Teaching; «शिक्षा के अध्ययन का खंड» (pariyattivāro) has no dhamma and stays",
       [("शिक्षा को जानता", "धम्म को जानता"), ("अद्भुत घटनाओं के वर्णन", "अद्भुत धम्म")])
custom("dhamma: Teaching", "2-915", "ariyadhamme / sappurisadhamme akovido, dhamme kaṅkhati, ito bahiddhā: the Teaching (as pi-1)",
       [("(आर्यों|सज्जनों) की शिक्षा", r"\1 के धम्म"), ("शिक्षा के बारे में शंका", "धम्म के बारे में शंका"), ("इस शिक्षा से बाहर", "इस धम्म से बाहर")])
custom("kāma", "2-943", "pañcahi kāmaguṇehi, kāmā aniccā, vivicceva kāmehi in the annihilationist view: काम throughout",
       [("इंद्रिय-सुखों के पाँच भोगों", "पाँच कामगुणों"), ("इंद्रिय-सुखों से अलग", "कामों से अलग"), ("इंद्रिय-सुख अनित्य", "काम अनित्य")])
group("anusaya", "ok", "the seven anusayas (kāmarāgānusayo … avijjānusayo): «X की सुप्त प्रवृत्ति» per member; every one is anusaya", "2-816 2-949")
group("agati", "ok", "chandāgatiṃ gacchati … bhayāgatiṃ gacchati: «ग़लत राह» per member; every one is agati", "2-U40")
group("sīla", "ok", "dānamayā / sīlamayā, adhisīle; pāpakena sīlena: every सदाचार here is sīla", "2-753 2-884")
group("akusala", "ok", "akusalamūlaṃ in the avijjā definition, repeated: every हानिकर here is akusala", "2-277")
group("dhātu", "ok", "khandhadhātuāyatanā «स्कन्ध, तत्व और आयतन» and the six dhātus: every तत्व here is dhātu", "2-182")
group("jivhā (organ)", "ok", "the jivhāyatana definition (yā jivhā … yāya jivhāya …): every जीभ in the block is the sense organ", "2-159")
group("paccaya", "skip", "ṭhānāṭhāna: «जिन धम्मों के कारण और आधार» renders hetū paccayā as ordinary 'cause and condition' (the hetu note's step-6 lesson: not a term use)", "2-809")
group("rūpa", "ok", "the eight vimokkhas (rūpī rūpāni passati, ajjhattaṃ arūpasaññī, rūpasaññānaṃ samatikkamā): every «भौतिक रूप» is rūpa", "2-828")
group("sota (organ)", "ok", "the sotadhātu definition and sotañca paṭicca: every कान here is the sense organ", "2-184")
group("ārammaṇa", "ok", "the jhāna pañhāpucchaka (parittārammaṇa … appamāṇārammaṇa, repeated with na vattabbā): every विषय here is ārammaṇa", "2-640 2-751")
group("manasikāra", "ok", "nānattasaññānaṃ amanasikārā: the gloss repeats «मनोयोग» for the same word; every one is manasikāra", "2-604")
group("sappaccaya", "ok", "siyā sappaccayā siyā appaccayā: «कारणों पर निर्भर (न) रहने वाला» for both members", "2-188")
group("micchā", "ok", "diṭṭhigata / micchāsaṅkappo in the eel-wriggler definition: every ग़लत here is micchā", "2-887")
group("sammā", "ok", "sammādiṭṭhisampanno puggalo, repeated per case by the Hindi where the Pāli abbreviates; sammattaniyāmaṃ «सही निश्चित मार्ग»: sammā", "2-809 2-827")
group("sañcetanā", "ok", "kāyasañcetanā, vacīsañcetanā, manosañcetanā «शरीर / वाणी / मन से इरादा करना»: every «इरादा करना» is sañcetanā (→ «… से संचेतना»)", "2-226 2-913")
