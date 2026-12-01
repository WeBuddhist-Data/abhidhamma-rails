"""Mismatch resolutions for swap.py (Marathi pi-2), per rule: block -> (action, reason), as ../../pi-1-std-terms/mr/res.py:
ok = counts differ but every Marathi match is the term (apply); apply = the Pāli lacks the word but the Marathi renders it
implicitly; skip = leave the block; custom = own subs. HONLY: why Marathi-only matches are left unchanged. Every entry was
settled by reading the Pāli block next to the Marathi (mm.py / show.py --pali)."""
R = {}
HONLY = {}


def group(rule, action, reason, ids):
    d = R.setdefault(rule, {})
    for i in ids.split():
        assert i not in d, (rule, i)
        d[i] = (action, reason)


def custom(rule, block, reason, subs):
    R.setdefault(rule, {})[block] = ("custom", reason, subs)


def get(rule):
    return R.get(rule, {})

# ---------------- the sense organs (D15b)
group("kāya (organ)", "skip", "kāyo here is the physical body in narrative (satipaṭṭhāna: sveva kāyo loko; ujuṃ kāyaṃ paṇidhāya), which keeps शरीर (D15b, profile)", "2-362 2-536")
group("kāya (organ)", "skip", "kāyo here is the mental body (saññākkhandho, saṅkhārakkhandho, viññāṇakkhandho – ayaṃ vuccati kāyo; sukhañca kāyena paṭisaṃvedeti): काया, set in rework.py", "2-587")

# ---------------- citta
group("citta", "ok", "the citta synonym list, repeated per consciousness element (cittaṃ mano mānasaṃ …), and cittasampayutta «…शी जोडलेला»: every unprotected मन is citta", "2-184")
group("citta", "ok", "cittiddhipāda «मन हा सिद्धीचा आधार» (the Pāli count leaves the compound out): its मन is citta, as every other unprotected मन here (no cittaṃ, cittasampayutta …)", "2-460 2-465")
group("citta", "ok", "cetopariyañāṇa «इतरांचे मन जाणण्याचे ज्ञान» and cetasā ceto paricca: ceto is citta; every मन here is citta (sarāgaṃ vā cittaṃ …)", "2-796")
group("citta", "ok", "cetopharaṇatā «मनाचा प्रसार», paracitte, cetaso ekodibhāvaṃ «मनाची एकरूपता»: every मन here is citta", "2-804")
custom("citta", "2-467", "pītimanassa «उल्हासाने भरलेल्या मनाच्या» (mano, a bahubbīhi) and «उत्साह सुरू केलेल्याच्या मनात» (no Pāli word) keep मन; cittampi passambhati, cittaṃ samādhiyati, samāhitaṃ cittaṃ are citta",
       [("मनही शांत", "चित्तही शांत"), ("असलेल्याचे मन एकाग्र", "असलेल्याचे चित्त एकाग्र"), ("झालेले मन नीट", "झालेले चित्त नीट")])
custom("citta", "2-809", "paduṭṭhena cittena «दुष्ट मनाने» is citta; the मन of manoduccarita «मनाच्या दुराचार…» is mano (kept)", [("दुष्ट मनाने", "दुष्ट चित्ताने")])
custom("citta", "2-891", "anattamanatā cittassa «मनाची अप्रसन्नता» is citta; «मनात रुजवून ठेवणे» is the plain idiom for upanayhanā (kept)", [("मनाची अप्रसन्नता", "चित्ताची अप्रसन्नता")])
custom("citta", "2-941", "cetokhilā «मनाचे पाच खुंट» and āhatacitto «मनाने दुखावलेला» are citta; anattamano «मनाने अप्रसन्न» is mano and «मन कठोर झालेला» renders khilajāto (kept)",
       [("मनाचे पाच खुंट", "चित्ताचे पाच खुंट"), ("मनाने दुखावलेला", "चित्ताने दुखावलेला")])
group("ārammaṇa", "ok", "the jhāna pañhāpucchaka (parittārammaṇa … appamāṇārammaṇa, repeated with na vattabbā): every विषय here is ārammaṇa", "2-640")
group("citta", "ok", "cittassa vossaggo vossaggānuppadānaṃ «मनाला मोकळे सोडणे, मनाला मोकळे सोडत राहणे»: both मन are citta (manoduccarita «मनाच्या दुराचरणात» is protected as mano)", "2-846 2-U14 2-U15 2-U19 2-U23")
custom("citta", "2-936", "cittassa āvaṭṭanā «मनाचे मन वळवणे»: citta; the verb becomes the noun of turning («चित्ताचे वळणे»), so the clause does not read 'the citta's turning of the mind'; «मन पुन्हा वळवणे» (anāvaṭṭanā) keeps the idiom",
       [("मनाचे मन वळवणे", "चित्ताचे वळणे")])
group("sammappadhāna", "ok", "sammappadhānaṃ / sammappadhānasampayuttā: «योग्य प्रयत्न(ा)» per member, the Marathi repeats the noun of the closing formula; every one is sammappadhāna", "2-414 2-416 2-418 2-425 2-426")
group("manoviññāṇa", "ok", "manoviññeyyaṃ «मनाच्या चेतनेने जाणता येणारे» (the knower is mind-consciousness) and manoviññāṇadhātuviññeyyaṃ: every match is manoviññāṇa", "2-33")
group("sota (organ)", "ok", "the sotadhātu definition and sotañca paṭicca «कान व आवाज यांवर अवलंबून»: every कान here is the sense organ", "2-184")
group("kāya (organ)", "ok", "the kāyāyatana definition (yo kāyo … yamhi kāyena …): every शरीर in the block is the sense organ", "2-160")
group("akusala", "ok", "akusalamūlaṃ in the avijjā definition, repeated: every हानिकारक here is akusala", "2-277")
custom("sañcetanā", "2-913", "akusalā kāyasañcetanā / vacīsañcetanā / manosañcetanā: «शारीरिक / वाचिक हेतुपूर्वक ठरवणे» → संचेतना; manosañcetanā «मनःसंचेतना» (summary.md)",
       [("शारीरिक हेतुपूर्वक ठरवणे", "शारीरिक संचेतना"), ("वाचिक हेतुपूर्वक ठरवणे", "वाचिक संचेतना"), ("मानसिक हेतुपूर्वक ठरवणे", "मनःसंचेतना")])
custom("cetanā", "2-226", "kusalā / akusalā cetanā «… इरादा» → चेतना; kāyasañcetanā, vacīsañcetanā «शरीराद्वारे / वाणीद्वारे होणारा इरादा» → «… होणारी संचेतना», manosañcetanā «मनःसंचेतना» (summary.md)",
       [("(?<=कुशल )इरादा", "चेतना"), ("(शरीरा|वाणी)द्वारे होणारा इरादा", "\\1द्वारे होणारी संचेतना"), ("मनाद्वारे होणारा इरादा", "मनःसंचेतना")])
custom("saṃyojana", "2-836", "pañcorambhāgiyāni / pañcuddhambhāgiyāni saṃyojanāni «… जोडणारी पाच बंधने» are saṃyojana; «चित्ताला बांधणारी पाच बंधने» is cetaso vinibandhā (kept)",
       [("(?<=जोडणारी )पाच बंधने", "पाच संयोजने")])
group("thīna", "ok", "vigatathinamiddho «आळस व सुस्तीविना», thinamiddhaṃ: every आळस here is thina", "2-508 2-547")
group("sīla", "ok", "dānamayā / sīlamayā, adhisīle «उच्च सदाचारातील»: every सदाचार here is sīla", "2-753")
group("padhāna", "ok", "padhānaṃ / iminā padhānena «निकराचा प्रयत्न / निकराच्या प्रयत्नाने»: every one is padhāna", "2-396 2-402 2-404 2-407")
group("agati", "ok", "chandāgatiṃ gacchati … bhayāgatiṃ gacchati, agati agatigamanaṃ: «चुकीची वाट» per member; every one is agati", "2-U40")
group("sammā", "ok", "sammādiṭṭhisampanno puggalo, repeated per case by the Marathi where the Pāli abbreviates; sammādiṭṭhi among the powers: sammā", "2-809")
group("dhamma: Teaching", "ok", "dhamme ñāṇaṃ «शिकवणीविषयीचे ज्ञान» and iminā dhammena «… शिकवणीच्या आधारे»: every शिकवण here is the dhamma", "2-796")
custom("chanda", "2-914", "kāmesu kāmacchando / bhavesu bhavacchando «जी कामां- / भवाविषयीची इच्छा»: छन्द (m), with its determiner", [("जी (कामां|भवा)विषयीची इच्छा", "जो \\1विषयीचा छन्द")])
custom("chanda", "2-919", "as ^2-914", [("जी (कामां|भवा)विषयीची इच्छा", "जो \\1विषयीचा छन्द")])
group("paccaya", "skip", "tannidānaṃ tappaccayā «त्यामुळे, त्याच्या आधाराने» and ṭhānāṭhāna «हेतू व आधार असतात»: the ordinary 'on that account' / 'cause and condition' (the hetu note's step-6 lesson), not the paccaya term; left as the plain has it", "2-809")
