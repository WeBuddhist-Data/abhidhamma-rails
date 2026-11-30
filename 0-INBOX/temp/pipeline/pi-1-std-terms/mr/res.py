"""Mismatch resolutions for rules.py, per rule: block -> (action, reason). Each was settled by reading the Pāli and the
Marathi of the block together. action: ok = counts differ but every Marathi match is the term (apply);
apply = the Pāli lacks the word but the Marathi word renders it implicitly (apply); skip = leave the block;
custom = own subs. HONLY: why Marathi-only matches (Pāli lacks the term) are left unchanged.
auto_*: a class of mismatch settled by a stated test (logged per block in mismatches.tsv)."""
import re
R = {}
HONLY = {}
L = "ऀ-ॣॱ-ॿ"


def group(rule, action, reason, ids):
    d = R.setdefault(rule, {})
    for i in ids.split():
        assert i not in d, (rule, i)
        d[i] = (action, reason)


def custom(rule, block, reason, subs):
    R.setdefault(rule, {})[block] = ("custom", reason, subs)


def get(rule):
    return R.get(rule, {})


def auto_vinnana(i, pali, mr, p, h):
    return None


def auto_indriya(i, pali, mr, p, h):
    return None

HONLY["phoṭṭhabba"] = "the Marathi स्पर्श here renders phusanā / samphassa (the verbal nouns of phassa, «सुखद स्पर्श देणारे»), not phoṭṭhabba; it becomes phassa's word or stays"

# ---------------- viññāṇa, phassa, āyatana, indriya
group("viññāṇa", "ok", "chahi viññāṇehi viññeyyaṃ: one Marathi «सहा प्रकारच्या चेतनांनी जाणता येणारे» renders both words", "1-584 1-594")
group("phassa", "ok", "sukha-/dukkhasamphassa is already rendered «सुखद / दुःखद स्पर्श देणारे» (स्पर्श, the new word); nothing more to change",
      "1-590 1-647 1-648 1-649 1-650 1-974")
HONLY["āyatana"] = "«माराचे क्षेत्र» renders māravisaya (Māra's domain) in the taṇhā list, not āyatana"
group("āyatana", "ok", "titthāyatana (a sectarian 'ground') in the micchādiṭṭhi list is rendered by an ordinary word, not क्षेत्र; nothing to change",
      "1-381 1-392 1-1007 1-1009 1-1105 1-1122 1-1124 1-1143 1-1144 1-1181 1-1221 1-1222 1-1223 1-1240")
group("āyatana", "ok", "the formless spheres' «क्षेत्र» is left for the formless rule; the other āyatana words match", "1-266 1-267 1-274 1-275 1-502 1-503 1-580 1-581")
HONLY["āyatana:formless"] = ""
group("indriya", "ok", "indriyesu (a)guttadvāratā, indriyānaṃ paripāko and the restraint passage keep the plain इंद्रिय (the sense faculties; respelt इन्द्रिय later), not क्षमता",
      "1-M2-127 1-M2-128 1-643 1-738 1-874 1-1352 1-1354")
group("indriya", "ok", "anindriyabaddharūpa is rendered «इंद्रियांशी न बांधलेले रूप» (respelt later), not क्षमता", "1-1435")
group("āyatana", "ok", "āyatanānaṃ … āyatanakusalatā is rendered once («इंद्रिय-क्षेत्रांविषयीचे कौशल्य»); every other match is āyatana", "1-1342")

_IMPL = re.compile(r"(?:कुशल|अकुशल|अव्याकृत|विपाक|क्रिया|लोकोत्तर|कामावचर|रूपावचर|अरूपावचर|हितकारक|हानिकारक|परिणामरूप|क्रियात्मक) (?:मन|मने)(?=[,.;:?–… ]|$)")


def auto_citta(i, pali, mr, p, h):
    """Extra Marathi मन right after an adjective (कुशल मन, अकुशल मन, … क्रियात्मक मन) renders a citta the Pāli leaves
    implied (kusalaṃ, akusalaṃ, vipāko, kiriyā … agreeing with an unstated cittaṃ). Accept only if the remaining count
    then equals the Pāli count."""
    k = len(_IMPL.findall(mr))
    if h > p and h - min(k, h - p) == p:
        return ("apply" if p == 0 else "ok",
                "implied citta: the Marathi supplies मन after an adjective (कुशल/अकुशल/… मन) where the Pāli leaves cittaṃ unstated")
    return None

# ---------------- kilesa, khandha, vicāra, sati
group("kilesa", "ok", "upakkileso in the taṇhā list is «मनाचा कलंक» (no क्लेश); nothing to change", "1-1065 1-1141 1-1236")
group("khandha", "ok", "khandharaso is the taste of a plant's stem, rendered by an ordinary word; nothing to change", "1-628 1-629 1-630 1-631")
group("khandha", "ok", "āpattikkhandhā (classes of offences) is not rendered with समूह; nothing to change here (see the meaning fix «दोषांच्या श्रेणी»)", "1-1336")
group("vicāra", "ok", "cāro … anuvicāro upavicāro keep their own words («विषयात संचार», «मागोमाग / जवळून विचार»); only vicāro (सततचा विचार) changes",
      "1-8 1-85 1-284 1-372 1-462 1-476 1-491")
group("sati", "apply", "muṭṭhassacca «सजगता हरवणे»: सजगता renders the sati in it (Hindi «स्मृति»)", "1-M2-129")
group("sati", "ok", "satimā is the adjective «सजग» (kept, termbase sato: सजग); the sati words match", "1-163")
group("sati", "ok", "asati «सजगतेचा अभाव» (2) and muṭṭhassacca «सजगता हरवणे» (2): every सजगता is sati", "1-1356")
group("rūpa", "ok", "rūpa as the visible object («दृश्य रूप», kept) or left implied in the Marathi; every «भौतिक रूप» here is matter",
      "1-584 1-594 1-596 1-597 1-598 1-599 1-616 1-617 1-618 1-619 1-645 1-698 1-814 1-1065 1-1141 1-1236 1-1352 1-1354")
group("rūpa", "apply", "Upādābhājanīyaṃ: «… आधारलेल्या भौतिक रूपाचा विभाग» renders the upādā(rūpa) of the heading", "1-2-3-2-1-0")

# ---------------- citta
group("citta", "skip", "manoduccarita / manosucarita «मनाने केलेले …»: मन renders mano, not citta", "1-1311 1-1312")
group("citta", "skip", "the restraint passage: «मनाने मनाचा विषय», «मनाचे इंद्रिय», «तिच्या मनात शिरतील» render mano / manindriya (no citta)", "1-1352 1-1354")
group("citta", "apply", "implied citta: «… न मोडणाऱ्या / कामावचर मनांमध्ये» renders the locatives kāmāvacare, rūpāvacare, apariyāpanne, agreeing with an unstated citte",
      "1-988 1-989 1-990 1-1000 1-1001 1-1002 1-1003 1-1004 1-1005 1-1275 1-1276 1-1277 1-1278 1-1279 1-1280 1-1281 1-1282 1-1283 1-1284 1-1285 1-1286")
group("citta", "ok", "the aṭṭhakathākaṇḍa summary lists: besides cittuppāda («मनाच्या … उत्पत्ती»), the Marathi supplies मन after kusala / akusala / vipāka / kiriya ("
      "«कुशल मनांपैकी», «क्रियात्मक मनांपैकी», «अकुशल मन») where the Pāli leaves citta implied; every मन here is citta (checked, none is mano)",
      "1-1387 1-1389 1-1399 1-1402 1-1403 1-1404 1-1422 1-1429 1-1434 1-1441 1-1443 1-1445 1-1448 1-1450 1-1451 1-1465 1-1477 1-1503 1-1565 "
      "1-1589 1-1590 1-1591 1-1593 1-1594 1-1595 1-1596 1-1597 1-1598 1-1599 1-1600")

HONLY["vipāka"] = "«लगेच / निश्चित परिणाम देणारी» renders ānantarika / niyata (no vipāka in the Pāli); kept"
HONLY["upādāna"] = "«चित्ताचे घट्ट धरून ठेवणे» renders cittassa aggahitattaṃ in the macchariya list, not upādāna"
group("dhātu", "ok", "dhātūnaṃ sannighātasaddo (the sound of elements striking) is rendered without तत्त्व; the other तत्त्व are dhātu", "1-620 1-621 1-622 1-623")
group("dhātu", "ok", "dhātūnaṃ … dhātukusalatā is rendered once («तत्त्वांविषयीचे कौशल्य»); every other तत्त्व is dhātu", "1-1340")

# ---------------- bhava
group("bhava", "ok", "the taṇhā list: bhavanetti «अस्तित्वाकडे ओढणारी दोरी», bhava-/vibhavataṇhā, and rūpa-/arūpataṇhā rendered «सूक्ष्म भौतिक / अभौतिक अस्तित्वाची तृष्णा» (bhava implied): every अस्तित्व is bhava",
      "1-1065 1-1141 1-1236")
group("bhava", "ok", "bhavesu bhavachando is rendered once («अस्तित्वाविषयीची इच्छा»); every अस्तित्व is bhava", "1-1104 1-1125 1-1319")
HONLY["hetu"] = "the Marathi मूळ / मुळे here renders mūla (kusalamūla, akusalamūla, plant roots) or the mātikā («मूळ यादी»), not hetu; mūla keeps मूळ"
custom("hetu", "1-576", "only «मुळांसह असलेली» (Sahetukā) is hetu; «अव्याकृत मूळ» renders abyākatamūla (mūla), kept",
       [("मुळांसह असलेली", "हेतूंसह असलेली")])
custom("hetu", "1-1067", "«ही तीन अकुशल मुळे आहेत» renders akusalahetū (hetu); «मोह हे अकुशल मूळ» renders akusalamūlaṃ (mūla), kept",
       [("ही तीन अकुशल मुळे", "ही तीन अकुशल हेतू")])
HONLY["paccaya"] = "the Marathi आधार here is the ordinary 'basis, support' (iddhipāda / satipaṭṭhāna «…च्या आधाराची साधना», «पोटाला आधार», idappaccayatā «याच्या आधाराने हे होते», kept), not paccaya"
HONLY["byāpāda"] = "«दुर्भावना (न) बाळगणे» renders the verbal nouns byāpajjanā / abyāpajjo (kept), not byāpāda"
group("kukkucca", "ok", "the verbal nouns kukkuccāyanā / -āyitattaṃ keep «पश्चात्ताप करणे / केलेली स्थिती», and uddhaccakukkucca is rendered once; every other पश्चात्ताप is kukkucca", "1-1166")
group("paṭigha", "ok", "paṭighasaññā is the perception of sensory impingement (no तिटकारा in the Marathi); nothing to change", "1-265 1-273 1-501 1-579")
group("nāma", "ok", "nāmaṃ nāmakammaṃ nāmadheyyaṃ here is 'name, designation', not nāma (mentality); nothing to change", "1-1313 1-1314 1-1315")
custom("sambojjhaṅga", "1-1361", "«Sattapi bojjhaṅgā»: the plain «जागृतीची सातही अंगे» becomes «सातही बोध्यंगे»", [("जागृतीची सातही अंगे", "सातही बोध्यंगे")])
HONLY["sammā"] = "«योग्य / अयोग्य गोष्ट» renders kappiya / akappiya, «योग्य रीतीने» renders yoniso: not sammā; kept"
group("paccaya", "skip", "the dependent-origination formula «X-मुळे Y होते» is rewritten as a whole in step 3 (rework.py: «X-च्या प्रत्ययाने»)", "1-1343")


def auto_dhamma(i, pali, mr, p, h):
    return None

# ---------------- dhamma
HONLY["dhamma: Teaching"] = "«इथे शिकवण न ऐकलेली» renders assutavā (meaning fix in step 3), not the Teaching"
group("dhamma", "ok", "the -dhamma(dhamma) adjective (vipākadhamma 'having the nature to give results') is «… स्वभावाच्या / स्वभावाचे», not घटना; every घटना is dhamma",
      "1-584 1-594 1-992 1-993 1-1391 1-1392")
group("dhamma", "ok", "dhamme kaṅkhati is the Teaching («धम्माविषयी», the Teaching rule); every घटना is dhamma", "1-1008 1-1123 1-1167 1-1241")
group("dhamma", "ok", "manasā dhammaṃ is the mind-object rule's; every घटना is dhamma", "1-1352 1-1354")
group("dhamma", "ok", "the Marathi adds घटना after apariyāpannā («… न मोडणाऱ्या घटना»), where the Pāli leaves dhammā implied", "1-1288 1-1290 1-1292 1-1602 1-1604 1-1606")
group("dhamma", "apply", "«Niyogā anāgatārammaṇā natthi»: «… अशा घटना नाहीत» supplies the implied dhammā", "1-1433")
HONLY["sampajañña"] = "«स्पष्ट जाणीव असलेला» renders the adjective sampajāno (termbase: kept), not sampajañña"
group("manasikāra", "ok", "amanasikārā is the verbal «… लक्ष न दिल्यामुळे» (no मनोयोग); nothing to change", "1-265 1-273 1-501 1-579")
