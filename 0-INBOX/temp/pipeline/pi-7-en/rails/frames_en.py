"""Fixed English strings and sentence frames for pi-7 (Paṭṭhāna). Importing this file writes nothing.

line(pali) turns one Pāli line into its English. Anything not covered raises ValueError: add it here, never in a chapter.
Every frame keeps the Pāli word order, so a line that breaks off at "…" or "…pe…" breaks off at the same place.
"""
import re

# ---------------------------------------------------------------- the 24 conditions

COND = {
    "hetu": "root", "ārammaṇa": "object", "adhipati": "predominance", "anantara": "proximity",
    "samanantara": "immediate-proximity", "sahajāta": "co-arising", "aññamañña": "mutual", "nissaya": "support",
    "upanissaya": "strong-support", "purejāta": "pre-arising", "pacchājāta": "post-arising", "āsevana": "repetition",
    "kamma": "action", "vipāka": "result", "āhāra": "nutriment", "indriya": "faculty", "jhāna": "jhāna", "magga": "path",
    "sampayutta": "association", "vippayutta": "dissociation", "atthi": "presence", "natthi": "absence",
    "vigata": "disappearance", "avigata": "non-disappearance",
}


def stem(s):
    """'naārammaṇa' -> (True, 'ārammaṇa'); 'natthi' -> (False, 'natthi')"""
    s = s.lower()
    if s in COND:
        return False, s
    if s[:2] in ("na", "no") and s[2:] in COND:
        return True, s[2:]
    raise ValueError("condition: " + s)


def name(s):
    """-paccayo, the name: root condition, not-root condition"""
    neg, k = stem(s)
    return f"{'not-' if neg else ''}{COND[k]} condition"


def way(s):
    """-paccayena paccayo: a root condition, an object condition"""
    n = name(s)
    return ("an " if n[0] in "aeiou" else "a ") + n


def through(s):
    """-paccayā, na-…-paccayā"""
    if "-" in s:  # naārammaṇa-naadhipati-noatthipaccayā
        xs = re.findall("n[ao](" + "|".join(sorted(COND, key=len, reverse=True)) + ")", s.replace("-", ""))
        if "".join(xs) != re.sub("n[ao](?=" + "|".join(COND) + ")", "", s.replace("-", "")):
            raise ValueError("conditions: " + s)
        return f"not through the {', '.join(COND[x] for x in xs[:-1])} and {COND[xs[-1]]} conditions"
    neg, k = stem(s)
    return f"{'not ' if neg else ''}through the {COND[k]} condition"


def through_all(run):
    """Several -paccayā in a row: a comma between them, ', but' where stated turns to negated or back."""
    out, last = "", None
    for tok in run.split():
        s = tok[: -len("paccayā")]
        neg = stem(s.split("-")[0])[0]
        out += ("" if last is None else ", " if neg == last else ", but ") + through(s)
        last = neg
    return out


# ---------------------------------------------------------------- categories and other adjectives (other triads and pairs: add their stems)

# Pāli stem without its ending: English, with {} for the noun. A stem may have words before it: "sukhāya vedanāya sampayutt".
ADJ = {
    "kusal": "wholesome {}", "akusal": "unwholesome {}", "abyākat": "indeterminate {}",
    "vipākābyākat": "resultant indeterminate {}", "kiriyābyākat": "functional indeterminate {}", "vipāk": "resultant {}",
    "ahetuk": "{} without roots", "vicikicchāsahagat": "{} accompanied by doubt", "uddhaccasahagat": "{} accompanied by restlessness",
    "domanassasahagat": "{} accompanied by displeasure", "vippayuttak": "dissociated {}",
    "diṭṭhigatavippayuttalobhasahagat": "{} accompanied by greed dissociated from wrong view", "diṭṭhigatavippayutt": "{} dissociated from wrong view",
    "pañcaviññāṇasahagat": "{} accompanied by one of the five kinds of sense consciousness",
    "bāhir": "external {}", "āhārasamuṭṭhān": "{} produced by nutriment", "utusamuṭṭhān": "{} produced by temperature",
    "sampayuttak": "associated {}", "pacchājāt": "post-arising {}", "purejāt": "pre-arising {}", "kāyik": "bodily {}",
    "paṭham": "first {}", "dutiy": "second {}", "tatiy": "third {}", "catutth": "fourth {}",
    "sahajāt": "co-arising {}", "anuppann": "{} that HAVE not arisen", "uppann": "arisen {}",
    "anuppannx": "{} that has not yet arisen", "uppannx": "{} that has arisen", "pahīn": "abandoned {}", "vikkhambhit": "suppressed {}",
    "dukkhasahagat": "{} accompanied by pain", "sukhasahagat": "{} accompanied by happiness",
    "catuviññāṇasahagat": "{} accompanied by one of the four kinds of sense consciousness",
    "sekkh": "learner {}", "asekkh": "adept {}", "paritt": "limited {}", "mahaggat": "exalted {}", "appamāṇ": "measureless {}",
    "hīn": "inferior {}", "majjhim": "middling {}", "paṇīt": "superior {}",
    "uppād": "{} bound to arise", "atīt": "past {}", "anāgat": "future {}", "paccuppann": "present {}",
    "ajjhatt": "internal {}", "ajjhattik": "internal {}", "bahiddh": "external {}",
    "saṅkhat": "conditioned {}", "asaṅkhat": "unconditioned {}", "sanidassan": "visible {}", "anidassan": "invisible {}",
    "sappaṭigh": "{} with impact", "appaṭigh": "{} without impact", "rūp": "material {}", "arūp": "immaterial {}",
    "lokiy": "mundane {}", "lokuttar": "supramundane {}",
}
TRIADS = {  # the states of one triad
    "vipākadhammadhamm": "that PRODUCE results", "nevavipākanavipākadhammadhamm": "that neither BE A·result nor PRODUCE results",  # vipāko dhammo: a state that is a result (AS_RESULT)
    "upādinnupādāniy": "that BE clung to and subject to clinging", "anupādinnupādāniy": "that BE not clung to but subject to clinging",
    "anupādinnaanupādāniy": "that BE neither clung to nor subject to clinging",
    "saṃkiliṭṭhasaṃkilesik": "that BE defiled and subject to defilement",
    "asaṃkiliṭṭhasaṃkilesik": "that BE undefiled but subject to defilement",
    "asaṃkiliṭṭhaasaṃkilesik": "that BE undefiled and not subject to defilement",
    "savitakkasavicār": "with thinking and holding the thought", "avitakkavicāramatt": "without thinking and with only holding the thought",
    "avitakkaavicār": "without thinking and without holding the thought",
    "pītisahagat": "accompanied by rapture", "sukhasahagat": "accompanied by happiness", "upekkhāsahagat": "accompanied by equanimity",
    "dassanena pahātabb": "to be abandoned by seeing", "bhāvanāya pahātabb": "to be abandoned by development",
    "nevadassanena nabhāvanāya pahātabb": "that BE to be abandoned neither by seeing nor by development",
    "dassanena pahātabbahetuk": "whose roots are to be abandoned by seeing", "bhāvanāya pahātabbahetuk": "whose roots are to be abandoned by development",
    # commentary: those that have no root to be abandoned by seeing or by development; some of them have no roots at all
    "nevadassanena nabhāvanāya pahātabbahetuk": "with no roots to be abandoned by seeing or by development",
    "ācayagām": "leading to accumulation", "apacayagām": "leading to dispersal",
    "nevācayagāmināpacayagām": "leading neither to accumulation nor to dispersal",
    "nevasekkhanāsekkh": "that BE neither learner nor adept",
    "parittārammaṇ": "with a limited object", "mahaggatārammaṇ": "with an exalted object", "appamāṇārammaṇ": "with a measureless object",
    "micchattaniyat": "fixed in wrongness", "sammattaniyat": "fixed in rightness", "aniyat": "that BE not fixed",
    "maggārammaṇ": "with the path as ITS object", "maggahetuk": "with the path as ITS root", "maggādhipat": "under the predominance of the path",
    "atītārammaṇ": "with a past object", "anāgatārammaṇ": "with a future object", "paccuppannārammaṇ": "with a present object",
    "ajjhattārammaṇ": "with an internal object", "bahiddhārammaṇ": "with an external object",
    "sanidassanasappaṭigh": "that BE visible and with impact", "anidassanasappaṭigh": "that BE invisible and with impact",
    "anidassanaappaṭigh": "that BE invisible and without impact",
}
MASS = {"mind"}  # no "a", no plural
PAIRS = {  # the states of one pair. A·root: a root, or roots when the noun is plural. A "~" stem stands for "… ceva … ca": ceva()
    "nahet": "that BE not A·root",
    "sahetuk": "with roots", "hetusampayutt": "associated with roots", "hetuvippayutt": "dissociated from roots",
    "IShet~sahetuk": "that BE A·root and HAVE roots", "sahetuk~IShet": "that HAVE roots but BE not A·root",
    "IShet~hetusampayutt": "that BE A·root and BE associated with roots", "hetusampayutt~IShet": "that BE associated with roots but BE not A·root",
    "kenaci viññeyy": "that can be known in some ways", "kenaci naviññeyy": "that cannot be known in some ways", "nakenaci viññeyy": "that cannot be known in some ways",
    "sappaccay": "with conditions", "appaccay": "without conditions",
}
for _k in ("nahetu ", "nahetuṃ ", "nahetussa ", "nahetū ", "nahetūnaṃ ", "nahetu"):  # one name: nahetu sahetuko, nahetusahetukassa
    PAIRS |= {_k + "sahetuk": "that BE not A·root but HAVE roots", _k + "ahetuk": "that BE not A·root and HAVE no roots"}
for _x, _n, _s, _a, _e in (("āsav", "taint", "sāsav", "anāsav", "free of taints"), ("saññojan", "fetter", "saññojaniy", "asaññojaniy", ""),
                           ("ganth", "knot", "ganthaniy", "aganthaniy", ""), ("nīvaraṇ", "hindrance", "nīvaraṇiy", "anīvaraṇiy", ""),
                           ("parāmās", "misapprehension", "parāmaṭṭh", "aparāmaṭṭh", ""),
                           ("ogh", "flood", "oghaniy", "anoghaniy", ""), ("yog", "yoke", "yoganiy", "ayoganiy", ""),
                           ("upādān", "clinging", "upādāniy", "anupādāniy", "")):  # the pairs of a cluster like the taints: its states
    _o, _n = (f"A·{'kind_of_' * (_n == 'clinging')}{_n}", _n if _n in ("misapprehension", "clinging") else _n + "s")
    _e, _t = ("not misapprehended", "misapprehended") if _x == "parāmās" else (_e or f"not subject to {_n}", f"subject to {_n}")
    PAIRS |= {f"no{_x}": f"that BE not {_o}", _s: _t, _a: _e,
              f"{_x}asampayutt": f"associated with {_n}", f"{_x}asampayuttak": f"associated with {_n}", f"{_x}avippayutt": f"dissociated from {_n}", f"{_x}avippayuttak": f"dissociated from {_n}",
              f"IS{_x}~{_s}": f"that BE {_o} and BE {_t}", f"{_s}~IS{_x}": f"that BE {_t} but BE not {_o}",
              f"IS{_x}~{_x}asampayutt": f"that BE {_o} and BE associated with {_n}", f"{_x}asampayutt~IS{_x}": f"that BE associated with {_n} but BE not {_o}",
              f"{_x}asampayuttak~IS{_x}": f"that BE associated with {_n} but BE not {_o}"}
    for _k in ("aṃ ", "o ", "ā ", "e ", "assa ", "ānaṃ ", "a", "aṃ"):  # one name in two words
        PAIRS |= {f"{_x}avippayutt{_k}{_s}": f"that BE dissociated from {_n} but {_t}", f"{_x}avippayutt{_k}{_a}": f"that BE dissociated from {_n} and {_e}"}
PAIRS |= {"parāmaṭṭh": "that BE misapprehended", "aparāmaṭṭh": "that BE not misapprehended"}
PAIRS["āsavavippayutt~ISāsav"] = "that BE dissociated from taints and BE not A·taint"  # ^7-64-20, for āsavasampayutta
PAIRS["naāsav~anāsav"] = "that BE not A·taint and BE free of taints"  # ^7-70-17, for naanāsava
PAIRS |= {  # 3-09
    "sārammaṇ": "with an object", "anārammaṇ": "without an object", "nocitt": "that BE not mind",
    "cetasik": "that BE A·mental_factor", "acetasik": "that BE not A·mental_factor",
    "cittasampayutt": "associated with mind", "cittasampayuttak": "associated with mind", "cittavippayutt": "dissociated from mind",
    "cittasaṃsaṭṭh": "joined with mind", "nocittasaṃsaṭṭh": "not joined with mind", "cittavisaṃsaṭṭh": "not joined with mind",
    "cittasamuṭṭhān": "arising from mind", "nocittasamuṭṭhān": "not arising from mind",
    "cittasahabh": "existing together with mind", "nocittasahabh": "not existing together with mind",
    "cittānuparivatt": "accompanying mind", "nocittānuparivatt": "not accompanying mind",
    "cittasaṃsaṭṭhasamuṭṭhān": "joined with and arising from mind", "nocittasaṃsaṭṭhasamuṭṭhān": "that BE not both joined with and arising from mind",
    "cittasaṃsaṭṭhasamuṭṭhānasahabh": "joined with, arising from and existing together with mind",
    "nocittasaṃsaṭṭhasamuṭṭhānasahabh": "that BE not at once joined with, arising from and existing together with mind",
    "cittasaṃsaṭṭhasamuṭṭhānānuparivatt": "joined with, arising from and accompanying mind",
    "nocittasaṃsaṭṭhasamuṭṭhānānuparivatt": "that BE not at once joined with, arising from and accompanying mind",
    "noupādā": "that BE not derived", "anupādinn": "that BE not clung to",
}
PAIRS |= {  # 4-01
    "nokiles": "that BE not A·defilement", "saṃkilesik": "subject to defilement", "asaṃkilesik": "not subject to defilement",
    "kilesasampayutt": "associated with defilements", "kilesasampayuttak": "associated with defilements", "kilesavippayutt": "dissociated from defilements", "kilesavippayuttak": "dissociated from defilements",
    "ISkiles~saṃkilesik": "that BE A·defilement and BE subject to defilement", "saṃkilesik~ISkiles": "that BE subject to defilement but BE not A·defilement",
    "ISkiles~saṃkiliṭṭh": "that BE A·defilement and BE defiled", "saṃkiliṭṭh~ISkiles": "that BE defiled but BE not A·defilement",
    "ISkiles~kilesasampayutt": "that BE A·defilement and BE associated with defilements", "kilesasampayutt~ISkiles": "that BE associated with defilements but BE not A·defilement",
    "nadassanena pahātabb": "that BE not to be abandoned by seeing", "nabhāvanāya pahātabb": "that BE not to be abandoned by development",
    "nadassanena pahātabbahetuk": "with no roots to be abandoned by seeing", "nabhāvanāya pahātabbahetuk": "with no roots to be abandoned by development",
    "savitakk": "with thinking", "avitakk": "without thinking", "savicār": "with holding the thought", "avicār": "without holding the thought",
    "sappītik": "with rapture", "appītik": "without rapture", "napītisahagat": "not accompanied by rapture", "nasukhasahagat": "not accompanied by happiness",
    "naupekkhāsahagat": "not accompanied by equanimity",
    "kāmāvacar": "of the sense sphere", "nakāmāvacar": "that BE not of the sense sphere", "rūpāvacar": "of the fine-material sphere", "narūpāvacar": "that BE not of the fine-material sphere",
    "arūpāvacar": "of the formless sphere", "naarūpāvacar": "that BE not of the formless sphere",
    "pariyāpann": "included in the spheres of existence", "apariyāpann": "not included in the spheres of existence", "niyyānik": "leading out", "aniyyānik": "not leading out", "niyat": "that BE fixed",
    "saraṇ": "with conflict", "araṇ": "without conflict",
}
for _k in ("aṃ ", "o ", "ā ", "e ", "assa ", "ānaṃ ", "a", "aṃ"):  # one name in two words, as in the clusters
    PAIRS |= {f"kilesavippayutt{_k}saṃkilesik": "that BE dissociated from defilements but subject to defilement",
              f"kilesavippayutt{_k}asaṃkilesik": "that BE dissociated from defilements and not subject to defilement"}
KIND = {"het": ("root", "u"), "āsav": ("taint", "m"), "saññojan": ("fetter", "m"), "ganth": ("knot", "m"), "nīvaraṇ": ("hindrance", "m"),
        "parāmās": ("misapprehension", "m"), "ogh": ("flood", "m"), "yog": ("yoke", "m"), "upādān": ("kind_of_clinging", "m"), "kiles": ("defilement", "m"), "citt": ("mind", "m")}  # hetu dhammo: a state that is a root. IS… is its form before dhamma: nouns() makes it
KIND_NAMES = "|".join(e.replace("_", " ") for e, _ in KIND.values()) + "|clinging|mental factor"
NAMED = (f" (is|are)( not)? (an? )?({KIND_NAMES})s?$| (associated with|dissociated from|subject to|free of) ({KIND_NAMES})s$"
         f"| (has|have) (no )?({KIND_NAMES})s$| known in some ways$")  # an item that ends in a pair's name; what follows it needs its own "on"
PAIRS |= {"IS" + k: "that BE " + ("" if e in MASS else "A·") + e for k, (e, _) in KIND.items()}
def an(s):
    return ("an " if s[0] in "aeiou" else "a ") + s


FORMS = {"BE": "is are", "HAVE": "has have", "LEAD": "leads lead", "EXIST": "exists exist", "ARISE": "arises arise", "ACCOMPANY": "accompanies accompany",
         "PRODUCE": "produces produce", "DOES": "does do", "ITS": "its their"}  # words in a name that agree with its noun


def fit(e, many=False):
    """a state's name in the singular (that is not a root) or the plural (that are not roots)"""
    e = re.sub(r"\b(" + "|".join(FORMS) + r")\b", lambda m: FORMS[m[1]].split()[many], e)
    return re.sub(r"A·(\w+)", lambda m: ("kinds" + m[1][4:] if m[1][:5] == "kind_" else m[1] + "s") if many else an(m[1]), e).replace("_", " ")


single = fit


# ---- part 5: the states themselves negated (nakusalo dhammo). NEG: stem -> what stands after "that is".
# One negation: "not wholesome"; a second one stays a second one: "not unwholesome", "not a non-root", "not one that is not fixed".
# Where the opposite already says "not X" (aniyato: that is not fixed), or the name has several parts, na- says "not one …" / "not a … one".
NEG = {
    "nakusal": "not wholesome", "naakusal": "not unwholesome", "naabyākat": "not indeterminate", "navipāk": "not a result",
    "navipākadhammadhamm": "that DOES not produce results",
    "nasekkh": "not a learner state", "naasekkh": "not an adept state", "naparitt": "not limited", "namahaggat": "not exalted", "naappamāṇ": "not measureless",
    "nahīn": "not inferior", "namajjhim": "not middling", "napaṇīt": "not superior",
    "naatīt": "not past", "naanāgat": "not future", "napaccuppann": "not present", "nauppād": "not bound to arise", "nauppann": "not an arisen one",
    "naajjhatt": "not internal", "nabahiddh": "not external", "naajjhattik": "not internal", "nabāhir": "not external",
    "nasanidassanasappaṭigh": "not one that is visible and with impact", "naanidassanasappaṭigh": "not one that is invisible and with impact",
    "naanidassanaappaṭigh": "not one that is invisible and without impact",
    "nasaṅkhat": "not conditioned", "naasaṅkhat": "not unconditioned", "nasanidassan": "not visible", "naanidassan": "not invisible",
    "nasappaṭigh": "not one with impact", "naappaṭigh": "not one without impact", "narūp": "not material", "naarūp": "not immaterial",
    "nalokiy": "not mundane", "nalokuttar": "not supramundane", "nasauttar": "not surpassable", "naanuttar": "not unsurpassable",
    "naupādinn": "not one that is clung to", "nasaṃkiliṭṭh": "not a defiled one", "naniyat": "not a fixed one", "napariyāpann": "not one included in the spheres of existence",
    "nacetasik": "not one of the mental factors",
    "nacittasamuṭṭhān": "not one arising from mind", "nacittasahabh": "not one existing together with mind", "nacittānuparivatt": "not one accompanying mind",  # no-: not arising from mind
    "nakkenaci viññeyy": "not one that can be known in some ways",  # nakenaci viññeyya in 5-15 to 5-20: smooth(). Kenaci naviññeyya: that cannot be known in some ways
    "nanoupādān": "not one that is not a kind of clinging", "naparāmaṭṭh": "not a misapprehended one", "naasaṃkiliṭṭh": "not undefiled",
    "nanahet": "not a non-root", "naIShet": "not a root",
    "nanasanidassan": "not one that is not visible", "nanaaraṇ": "not one that is not without conflict", "naahetuk": "not one without roots", "naanuppann": "not one that has not arisen",
}
NEG |= {"na" + _s + " vedanāya sampayutt": f"not associated with {_e} feeling"
        for _s, _e in (("sukhāya", "pleasant"), ("dukkhāya", "painful"), ("adukkhamasukhāya", "neither-painful-nor-pleasant"))}
for _k, _e in (TRIADS | PAIRS).items():
    _n = "na" + _k
    if _n in NEG or _n in TRIADS | PAIRS or _k[:2] == "IS" or "~" in _k or re.search("avippayutt.", _k.replace("avippayuttak", "")) or _k.startswith("nahetu") or " " in _k and "pahātabb" not in _k and _k != "nakenaci viññeyy":
        continue
    _m = re.fullmatch(r"that BE not A·(\w+)", _e)
    if _m and _m[1] != "mental_factor":
        NEG[_n] = f"not a non-{_m[1]}"  # nanoāsavo: not a non-taint
    elif _k == "noparāmās":
        NEG[_n] = _e.replace("that BE not ", "not non-")  # nanoparāmāso: not non-misapprehension
    elif _e.startswith("not "):
        NEG[_n] = "not one that is " + _e  # naasaññojaniyo
    elif re.match("that |with|.* and |leading neither", _e) or _k in ("cittasaṃsaṭṭh", "niyyānik", "saṃkilesik") or _e.startswith("subject to ") and _k != "sāsav":
        NEG[_n] = "not one " + single(_e)  # the opposite says "not subject to fetters"
    else:
        NEG[_n] = "not " + _e
for _k in ("āsav", "saññojan", "ganth", "ogh", "yog", "nīvaraṇ", "parāmās", "upādān", "kiles", "citt", "upādā",
           "cittasaṃsaṭṭhasamuṭṭhān", "cittasaṃsaṭṭhasamuṭṭhānasahabh", "cittasaṃsaṭṭhasamuṭṭhānānuparivatt"):  # na- and no- are the same negation
    if "no" + _k in TRIADS | PAIRS:
        NEG["na" + _k] = single((TRIADS | PAIRS)["no" + _k]).removeprefix("that is ")
NEG["nocittasampayutt"] = NEG["nacittasampayutt"]
PART_OF = r"that DOES |not (associated|dissociated|accompan|joined|arising|existing|leading|fixed in|subject|free of|under|bound|included)"  # "a state not associated with …"
TRIADS |= {_k: _k not in ("nacittasaṃsaṭṭh", "nacittasamuṭṭhān", "nacittasahabh", "nacittānuparivatt") and PAIRS.get("no" + _k[2:]) or (_e if re.match(PART_OF, _e) else "that BE " + _e) for _k, _e in NEG.items()}
TRIADS |= PAIRS
ADJ |= {k: "{} " + e for k, e in TRIADS.items()}
TRIAD = " that (is|are|can|cannot|neither|produces?|do|does) | leading (to|neither) | fixed in |holding the thought| to be abandoned|with the path as |under the predominance of "
AS_RESULT = "vipākS"  # vipāk beside the word for state; beside any other noun: resultant aggregates
ADJ[AS_RESULT] = "{} that BE A·result"
ADJ |= {"saṃkiliṭṭh": "defiled {}", "asaṃkiliṭṭh": "undefiled {}", "sauttar": "surpassable {}", "anuttar": "unsurpassable {}"}
ADJ |= {"upādā": "derived {}", "upādinn": "{} that BE clung to",
        # bāhiraṃ āhārasamuṭṭhānaṃ utusamuṭṭhānaṃ (asaññasattānaṃ) ekaṃ mahābhūtaṃ, without the marks between them: smooth() joins them
        "bāhirāhārotuj": "{} that BE external, or produced by nutriment or temperature", "bāhirāhārotujāsaññ": "{} that BE external, or produced by nutriment or temperature, or of non-percipient beings",
        "bāhirotujāsaññ": "{} that BE external, or produced by temperature, or of non-percipient beings"}
ADJ |= {"purejātaim": "{} , which arose earlier", "nānākkhaṇik": "{} from a different moment"}  # purejātassa imassa … kāyassa: smooth() joins it
for _s, _e in (("sukhāya", "pleasant"), ("dukkhāya", "painful"), ("adukkhamasukhāya", "neither-painful-nor-pleasant")):
    for _k in ("sampayutt", "sampayuttak"):
        ADJ[f"{_s} vedanāya {_k}"] = "{} associated with " + _e + " feeling"
for _s, _e in (("cakkhu", "eye"), ("sota", "ear"), ("ghāna", "nose"), ("jivhā", "tongue"), ("kāya", "body")):
    ADJ[_s + "viññāṇasahagat"] = "{} accompanied by " + _e + "-consciousness"

ADJ["pītisahagatena ca sukhasahagat"] = "{} accompanied by rapture and by happiness"  # … cittena: smooth() drops the second ca
BOTH = [{"pītisahagat", "sukhasahagat"}, {"maggārammaṇ", "maggādhipat"}, {"maggahetuk", "maggādhipat"}, {"kenaci viññeyy", "kenaci naviññeyy"}]  # one thing has both: lust accompanied by rapture and by happiness
THE = {"sampayuttak", "vippayuttak", "paṭham", "dutiy", "tatiy", "catutth", "pahīn", "vikkhambhit"}  # these take "the"
ADJ["kusaloakusal"] = "wholesome or unwholesome {}"
OR = [{"akusal", "abyākat"}, {"kusal", "abyākat"}, {"vipākābyākat", "kiriyābyākat"}, {"domanassasahagat", "vicikicchāsahagat", "uddhaccasahagat"}]  # side by side, these are alternatives
ENDING = {"nom": ("o", "aṃ", "ā", "āni"), "acc": ("aṃ", "e", "āni"), "gen": ("assa", "ānaṃ", "āya"), "ins": ("ena",), "abl": ("ā",)}
IN_STEM = {"ācayagām", "apacayagām", "nevācayagāmināpacayagām", "maggādhipat", "uppād", "rūp", "arūp",
           "cittānuparivatt", "nocittānuparivatt", "cittasaṃsaṭṭhasamuṭṭhānānuparivatt", "nocittasaṃsaṭṭhasamuṭṭhānānuparivatt"}
IN_STEM |= {"na" + _k for _k in IN_STEM if "na" + _k in NEG}  # these end in -ī, -iṃ, -issa
U_STEM = {"nahet", "IShet", "sahetuk~IShet", "hetusampayutt~IShet",
          "cittasahabh", "nocittasahabh", "cittasaṃsaṭṭhasamuṭṭhānasahabh", "nocittasaṃsaṭṭhasamuṭṭhānasahabh"}  # -u, -uṃ, -ussa
U_STEM |= {"na" + _k for _k in U_STEM if "na" + _k in NEG}
U_ENDING = {"nom": ("u", "ū"), "acc": ("uṃ", "ū"), "gen": ("ussa", "ūnaṃ", "unaṃ"), "ins": (), "abl": ()}
IN_ENDING = {"nom": ("ī", "i", "ino", "inī"), "acc": ("iṃ", "ī", "ino"), "gen": ("issa", "īnaṃ", "iyā"), "ins": ("inā",), "abl": ()}


# ---------------------------------------------------------------- nouns

MIND_FORM = "mind-produced material form"
PAST_FORM = "material form produced by past action"
DERIVED = "derived material form"
WITH_FORM = {"that BE not derived": "but not derived"}  # material form produced by past action …
DECL = {  # declension: case -> (singular endings, plural endings)
    "m": {"nom": ("o", "ā"), "acc": ("aṃ", "e"), "gen": ("assa", "ānaṃ")},
    "n": {"nom": ("aṃ", "āni ā"), "acc": ("aṃ", "āni e"), "gen": ("assa", "ānaṃ")},
    "ā": {"nom": ("ā", ""), "acc": ("aṃ", ""), "gen": ("āya", "")},
    "i": {"nom": ("i", ""), "acc": ("iṃ", ""), "gen": ("iyā", "")},
    "u": {"nom": ("u", "ū"), "acc": ("uṃ", "ū"), "gen": ("ussa", "ūnaṃ")},
    "dhātu": {"nom": ("u", ""), "acc": ("uṃ", ""), "gen": ("uyā", "")},
}
NOUN = {"nom": {}, "acc": {}, "gen": {}}  # form -> (English, is it plural, article)
SUBST = {"nom": {}, "acc": {}, "gen": {}}  # adjectives used as nouns: tried last


def noun(stem, decl, en, art="", plural="", into=NOUN):
    """art: a = a/an; the = always the; some = a plural with no adjective takes the; nothing = no article"""
    for case, (sg, pl) in DECL[decl].items():
        for e in sg.split():
            into[case].setdefault(stem + e, (en, "", art))
        for e in pl.split() if plural else ():
            into[case].setdefault(stem + e, (en, plural, art))


def literal(case, forms, en, plural=False):
    """phrases that do not follow the tables; forms are separated by /"""
    for f in forms.split("/"):
        for c in case.split():
            NOUN[c][f] = (en, en if plural else "", "")


# matter and mind
noun("dhamm", "m", "state", "a", "states")
noun("khandh", "m", "aggregate", "some", "aggregates")
noun("mahābhūt", "n", "great element", "some", "great elements")
noun("vatth", "u", "physical base", "the")
noun("het", "u", "root", "a", "roots")
noun("āhār", "m", "nutriment", "", "nutriments")
noun("indriy", "m", "faculty", "", "faculties")
noun("cetan", "ā", "volition")
noun("āsav", "m", "taint", "a", "taints")
TAINTS = {"kāmāsav": "taint of sensual desire", "bhavāsav": "taint of becoming", "diṭṭhāsav": "taint of views", "avijjāsav": "taint of ignorance"}
TAINTS |= {_s + "asaññojan": "fetter of " + _e for _s, _e in (
    ("kāmarāg", "sensual lust"), ("paṭigh", "aversion"), ("mān", "conceit"), ("diṭṭhi#", "views"), ("vicikicchā#", "doubt"), ("bhavarāg", "lust for becoming"),
    ("sīlabbataparāmās", "misapprehension of rules and rituals"), ("issā#", "envy"), ("macchariy", "stinginess"), ("avijjā#", "ignorance"))}
TAINTS |= {_s + "anīvaraṇ": "hindrance of " + _e for _s, _e in (
    ("kāmacchand", "sensual desire"), ("byāpād", "ill will"), ("thinamiddh", "sloth and torpor"), ("thīnamiddh", "sloth and torpor"), ("uddhacc", "restlessness"),
    ("kukkucc", "remorse"), ("vicikicchā#", "doubt"), ("avijjā#", "ignorance"))}
TAINTS |= {_s + "kāyaganth": "mental-body knot of " + _e for _s, _e in (  # sīlabbataparāmāso kāyagantho: smooth() joins it
    ("abhijjhā", "covetousness"), ("sīlabbataparāmāsa", "misapprehension of rules and rituals"), ("idaṃsaccābhinivesa", "dogmatic belief that this alone is true"))}
TAINTS = {k.replace("#a", ""): e for k, e in TAINTS.items()}
for _s, _e in TAINTS.items():
    noun(_s, "m", _e, "the")
    noun(_s, "n", _e, "the")
for _s, _e in (("saññojan", "fetter"), ("ganth", "knot"), ("ogh", "flood"), ("yog", "yoke"), ("nīvaraṇ", "hindrance")):
    noun(_s, "m", _e, "a", _e + "s")
    noun(_s, "n", _e, "a", _e + "s")
for _c, _f in (("nom", "o aṃ ā āni"), ("acc", "aṃ e āni"), ("gen", "assa ānaṃ")):
    for _k in _f.split():
        NOUN[_c]["parāmās" + _k] = ("misapprehension", "", "")
        NOUN[_c]["upādān" + _k] = ("clinging", "", "")
CLINGING = {"diṭṭhupādān": "clinging to views", "kāmupādān": "clinging to sensual pleasures", "sīlabbatupādān": "clinging to rules and rituals",
            "attavādupādān": "clinging to a doctrine of self"}
for _s, _e in CLINGING.items():
    noun(_s, "n", _e)
noun("kiles", "m", "defilement", "a", "defilements")
noun("diṭṭhikiles", "m", "view")  # diṭṭhi in a list of defilements: smooth()
for _s, _e in (("thin", "sloth"), ("ahirik", "shamelessness"), ("anottapp", "fearlessness of wrongdoing")):
    noun(_s, "n", _e)
for _s, _e in (("alobh", "non-greed"), ("ados", "non-hatred"), ("amoh", "non-delusion"), ("lobh", "greed"), ("paṭigh", "aversion")):
    noun(_s, "m", _e)
noun("paṭigh", "n", "aversion")
ROOTS = {"non-greed", "non-hatred", "non-delusion", "greed", "hatred", "delusion"} | {"the " + x for x in TAINTS.values()} | set(CLINGING.values())  # these are listed without ca: adoso amoho
FIRST_ROOTS = set(ROOTS)
ROOTS |= {"view", "sloth", "restlessness", "conceit", "doubt", "shamelessness", "fearlessness of wrongdoing"}  # the other defilements, listed in the same way
noun("citt", "n", "mind")
for _s, _e in (("sukha", "pleasant"), ("dukkha", "painful")):
    noun(_s + "vedan", "ā", _e + " feeling")
noun("pīt", "i", "rapture")
noun("upekkh", "ā", "equanimity")
noun("sukhaṃsukh", "n", "happiness")  # in the pair accompanied by happiness; kāyikaṃ sukhaṃ stays bodily pleasure: smooth()
noun("vitakk", "m", "thinking")
noun("vicār", "m", "holding the thought")
literal("gen", "dutiye jhāne vicārassa", "holding the thought in the second jhāna")
noun("jhānaṅg", "n", "jhāna factor", "", "jhāna factors")
noun("maggaṅg", "n", "path factor", "", "path factors")
noun("āpodhāt", "dhātu", "water element", "the")
for _s, _e in (("upekkh", "equanimity"), ("sukh", "pleasure"), ("dukkh", "pain")):
    noun(_s + "indriy", "n", "faculty of " + _e, "the")
for _s, _e in (("itth", "femininity"), ("puris", "masculinity"), ("jīvit", "life")):
    noun(_s + "indriy", "n", "faculty of " + _e, "the")
literal("acc", "kabaḷīkāraṃ āhāraṃ", "edible food")
literal("acc", "kabaḷīkāraṃ āhāraṃ0", "edible food…")  # … aniccato: the mark stands between the thing and its verb
literal("acc", "phoṭṭhabbe0", "tangibles…", True)
literal("acc", "phoṭṭhabbasampadaṃ0", "excellence of tangibles… ")
literal("nom", "te0", "they", True)  # the subject of the clause before
literal("acc", "visayarūpaṃ", "a visible form")
literal("nom", "ekindriyaṃ", "a faculty")
literal("gen", "kabaḷīkārāhārassa", "edible food")
literal("nom acc", "asupādārūpaṃ", "derived material form")  # what stands before it arises as this: smooth()
literal("gen", "asupādārūpānaṃ", "derived material form")
noun("tividhānupassan", "ā", "contemplation of impermanence, of suffering and of not-self")  # smooth() joins the three
for _s, _e in (("cakkhu", "the eye"), ("sota", "the ear"), ("ghāna", "the nose"), ("jivhā", "the tongue"), ("kāya", "the body"),
               ("vaṇṇa", "colour"), ("sadda", "sound"), ("gandha", "smell"), ("rasa", "taste"), ("phoṭṭhabba", "tangibles")):
    noun(_s + "sampad", "ā", "excellence of " + _e)
noun("kāyaviññāṇadhāt", "dhātu", "body-consciousness element", "the")
literal("gen", "sotadhātuyā0", "the divine ear element")  # dibbassa cakkhussa…pe… dibbāya sotadhātuyā…
literal("gen", "sukhasahagatāya0", "what is accompanied by happiness")  # a stray … before saddhāya
noun("rūpajīvitindriy", "n", "material faculty of life", "the")
literal("nom acc", "cittasamuṭṭhānaṃ rūpaṃ/cittasamuṭṭhānaṃ ca rūpaṃ", MIND_FORM)
literal("gen", "cittasamuṭṭhānānaṃ rūpānaṃ/cittasamuṭṭhānānaṃ ca rūpānaṃ", MIND_FORM)
literal("nom acc", "kaṭattārūpaṃ/kaṭattā ca rūpaṃ", PAST_FORM)
literal("gen", "kaṭattārūpānaṃ/kaṭattā ca rūpānaṃ", PAST_FORM)
literal("nom acc", "upādārūpaṃ", DERIVED)
literal("gen", "upādārūpānaṃ", DERIVED)
literal("nom", "upādā ca rūpaṃ", DERIVED)
literal("nom acc", "rūpaṃ/ca rūpaṃ", "material form")
literal("gen", "rūpānaṃ", "material form")
literal("nom", "upādākaṭattārūpaṃ0", "derived material form produced by past action")  # … mahābhūtā kaṭattā ca rūpaṃ upādārūpaṃ: smooth()
literal("nom", "cittādhipati", "the predominance of mind")
literal("gen", "purejātassa imassa kāyassa", "this body, which arose earlier")
literal("gen", "imassa kāyassa", "this body")
literal("gen", "sappaṭighānaṃ0", "what is with impact")
literal("gen", "appaṭighānaṃ0", "what is without impact")
literal("gen", "kabaḷīkārassa āhārassa", "edible food")
literal("acc", "sanidassanaṃ rūpaṃ/sanidassanaṃ visayarūpaṃ", "visible material form")
literal("gen", "purejātassa0", "what arose earlier")  # broken off before imassa kāyassa
literal("nom", "kabaḷīkāro āhāro", "edible food")
literal("nom", "pañcaviññāṇaṃ", "the five kinds of sense consciousness", True)
literal("gen", "pañcannaṃ viññāṇānaṃ", "the five kinds of sense consciousness")
noun("imakāy", "m", "this body")
literal("nom", "adhipati", "predominance")
noun("cuticitt", "n", "death-consciousness", "the")
noun("upapatticitt", "n", "rebirth-consciousness", "the")
noun("paṭisandhicitt", "n", "rebirth-consciousness", "the")
noun("paccavekkhaṇ", "ā", "review")
for _s, _e in (("vipāka", "resultant"), ("kiriya", "functional")):
    noun(_s + "manodhāt", "dhātu", _e + " mind element", "the")
    noun(_s + "manoviññāṇadhāt", "dhātu", _e + " mind-consciousness element", "the")
noun("kusalākusal", "n", "what is wholesome or unwholesome")
literal("nom", "kusalākusalaṃ kammaṃ", "wholesome and unwholesome action")

# the senses and their objects
for _s, _k, _d, _e in (("cakkh", "cakkhu", "u", "eye"), ("sot", "sota", "n", "ear"), ("ghān", "ghāna", "n", "nose"),
                       ("jivh", "jivhā", "ā", "tongue"), ("kāy", "kāya", "m", "body")):
    noun(_s, _d, _e, "the")
    noun(_k + "viññāṇ", "n", _e + "-consciousness")
    noun(_s + "āyatan", "n", _e + " base", "the")
    noun(_s + ("undriy" if _d == "u" else "indriy"), "n", _e + " faculty", "the")
for _s, _e, _o in (("rūp", "visible-form", "visible forms"), ("sadd", "sound", "sounds"), ("gandh", "smell", "smells"),
                   ("ras", "taste", "tastes"), ("phoṭṭhabb", "tangible", "tangibles")):
    noun(_s + "āyatan", "n", _e + " base", "the")
    literal("acc", _s + "e", _o, True)

# conduct, meditation, the path
for _s, _d, _a, _e in (
        ("jhān", "n", "", "jhāna"), ("magg", "m", "the", "path"), ("phal", "n", "the", "fruit"), ("nibbān", "n", "", "Nibbāna"),
        ("vodān", "n", "", "cleansing"), ("gotrabh", "u", "", "change-of-lineage"), ("anulom", "n", "", "conformity"),
        ("āvajjan", "ā", "", "adverting"), ("vuṭṭhān", "n", "", "emergence"), ("bhavaṅg", "n", "the", "life-continuum"),
        ("phalasamāpatt", "i", "the", "attainment of the fruit"), ("samāpatt", "i", "a", "meditative attainment"),
        ("kiriyasamāpatt", "i", "a", "functional meditative attainment"),
        ("kusalasamāpatt", "i", "a", "wholesome meditative attainment"), ("vipassan", "ā", "", "insight"), ("abhiññ", "ā", "", "direct knowledge"),
        ("saddh", "ā", "", "faith"), ("sīl", "n", "", "moral discipline"), ("sut", "n", "", "learning"), ("cāg", "m", "", "generosity"),
        ("paññ", "ā", "", "wisdom"), ("rāg", "m", "", "lust"), ("dos", "m", "", "hatred"), ("moh", "m", "", "delusion"),
        ("mān", "m", "", "conceit"), ("diṭṭh", "i", "a", "view"), ("patthan", "ā", "", "longing"), ("vicikicch", "ā", "", "doubt"),
        ("uddhacc", "n", "", "restlessness"), ("domanass", "n", "", "displeasure"), ("sukh", "n", "", "pleasure"), ("dukkh", "n", "", "pain"),
        ("kamm", "n", "", "action"), ("ut", "u", "", "climate"), ("bhojan", "n", "", "food"), ("senāsan", "n", "a", "lodging"),
        ("pāṇātipāt", "m", "", "killing living beings"), ("adinnādān", "n", "", "taking what is not given"),
        ("kāmesumicchācār", "m", "", "sexual misconduct"), ("musāvād", "m", "", "false speech"), ("samphappalāp", "m", "", "idle chatter"),
        ("abhijjh", "ā", "", "covetousness"), ("byāpād", "m", "", "ill will"), ("micchādiṭṭh", "i", "", "wrong view"),
        ("pisuṇavāc", "ā", "", "divisive speech"), ("pharusavāc", "ā", "", "harsh speech"), ("niyatamicchādiṭṭh", "i", "", "fixed wrong view"),
        ("mātughātikamm", "n", "the", "act of killing one's mother"), ("pitughātikamm", "n", "the", "act of killing one's father"),
        ("arahantaghātikamm", "n", "the", "act of killing an arahant"), ("ruhiruppādakamm", "n", "the", "act of shedding a Tathāgata's blood"),
        ("saṅghabhedakamm", "n", "the", "act of splitting the monastic community"),
        ("iddhividhañāṇ", "n", "the", "knowledge of the kinds of spiritual power"), ("cetopariyañāṇ", "n", "the", "knowledge of others' minds"),
        ("pubbenivāsānussatiñāṇ", "n", "the", "knowledge of recollecting past lives"),
        ("yathākammūpagañāṇ", "n", "the", "knowledge of how beings fare according to their actions"),
        ("anāgataṃsañāṇ", "n", "the", "knowledge of the future"),
        ("atthappaṭisambhid", "ā", "", "analytical knowledge of meaning"), ("dhammappaṭisambhid", "ā", "", "analytical knowledge of states"),
        ("niruttippaṭisambhid", "ā", "", "analytical knowledge of language"),
        ("paṭibhānappaṭisambhid", "ā", "", "analytical knowledge of ready understanding"),
        ("ṭhānāṭhānakosall", "n", "", "skill in what is possible and what is impossible")):
    noun(_s, _d, _e, _a)
for _s, _e in (("ākāsānañcāyatan", "infinite space"), ("viññāṇañcāyatan", "infinite consciousness"), ("ākiñcaññāyatan", "nothingness"),
               ("nevasaññānāsaññāyatan", "neither perception nor non-perception")):
    noun(_s, "n", "base of " + _e, "the")
    for _k, _w in (("akusal", "wholesome"), ("avipāk", "resultant"), ("akiriy", "functional")):
        noun(_s + _k, "n", f"{_w} state of the base of {_e}", "the")
    literal("gen", _s + "avipākassa ca kiriyassa ca", f"the resultant state and the functional state of the base of {_e}")
literal("nom", "dibbacakkhu", "the divine eye")
literal("gen", "dibbassa cakkhussa", "the divine eye")
literal("nom", "dibbasotadhātu", "the divine ear element")
literal("gen", "dibbāya sotadhātuyā", "the divine ear element")
literal("gen", "pisuṇāya vācāya", "divisive speech")
literal("gen", "pharusāya vācāya", "harsh speech")
literal("acc", "pubbe suciṇṇāni", "good deeds done formerly", True)
literal("acc", "pubbe samudāciṇṇe kilese", "the defilements formerly habitually indulged in", True)
literal("acc", "kilese", "defilements", True)
literal("acc", "phoṭṭhabbaṃ", "a tangible")
literal("acc", "dibbaṃ cakkhuṃ", "the divine eye")
literal("acc", "dibbaṃ sotadhātuṃ", "the divine ear element")
literal("gen", "tasseva", "that same one")
noun("aniyatamicchādiṭṭh", "i", "wrong view that is not fixed")
for _s, _e in (("paṭhamajjhāna", "the first jhāna"), ("nevasaññānāsaññāyatana", "the base of neither perception nor non-perception"),
               ("dibbacakkhu", "the divine eye"), ("dibbasotadhātu", "the divine ear element"), ("iddhividhañāṇa", "the knowledge of the kinds of spiritual power"),
               ("cetopariyañāṇa", "the knowledge of others' minds"), ("pubbenivāsānussatiñāṇa", "the knowledge of recollecting past lives"),
               ("yathākammūpagañāṇa", "the knowledge of how beings fare according to their actions"), ("anāgataṃsañāṇa", "the knowledge of the future"),
               ("magga", "the path"), ("phala", "the fruit"), ("nibbāna", "Nibbāna")):
    noun(_s + "paccavekkhaṇ", "n", "review of " + _e, "the")
for _s, _e in (("bhaṇḍ", "goods"), ("pariggah", "possessions")):
    literal("nom", f"saka{_s}e chandarāgo", "desire and lust for one's own " + _e, True)
    literal("gen", f"para{_s}e chandarāgassa", "desire and lust for another's " + _e)
literal("acc", "saṅkhāre", "formations", True)
SUBST["acc"]["uppannaṃ"] = ("one that has arisen", "", "")
noun("kusal", "n", "what is wholesome", into=SUBST)
noun("akusal", "n", "what is unwholesome", into=SUBST)
noun("kiriy", "n", "what is functional", into=SUBST)
noun("vipāk", "m", "result", "a", into=SUBST)
for _s, _e in TRIADS.items():  # savitakkasavicārassa, broken off before dhammassa
    if not _s.endswith("dhamm"):
        SUBST["gen"][_s + "assa"] = ("state " + single(_e), "", "a")
for _s, _e in TRIADS.items():
    if _s.endswith("dhamm"):  # vipākadhammadhammo: the word for "state" is part of the name
        noun(_s, "m", "state " + fit(_e), "a", "states " + fit(_e, True), into=SUBST)

FIRST = [((x,),) for x in ("paṭham", "dutiy", "tatiy", "catutth")]
OWNER = {"ariyānaṃ": "noble ones'", "sekkhānaṃ": "learners'", "arahato": "an arahant's", "sekkhāya": "a learner's"}
QUANT = {"eko": "one", "ekaṃ": "one", "ekassa": "one", "dve": "two", "dvinnaṃ": "two", "tayo": "three", "tiṇṇannaṃ": "three"}


HOLD = "holding the thought"


NOW = {"neg": False}
NEGLINE = re.compile(r"\b(?:na nahetu|(?:" + "|".join(sorted(NEG, key=len, reverse=True)) + r")(?:[ou]|aṃ|[iu]ṃ|a?ssa|[iu]ssa|[aiu]ñc(?:a|eva)|ī|ū|ā|i|ena)\b)", re.I)  # a line with a negated state (part 5)


def apart(s):
    """the second comma of "X, and Y," before the words that follow: with both …, and thinking, as object"""
    return s + "," if re.search(", and (?:[^,]|, not |, or )+$|, or produced by [^,]+(, or of non-percipient beings)?$", s) else s


def aside(s):
    """before "as condition" and "as object": with a state with an object, as condition"""
    return apart(s) if apart(s) != s else s + "," if re.search(r"(?<!associated)(?<!joined)(?<!together) (with|without) [a-z -]+$| results?$| of the path$| whose [a-z ]+$", s) else s


def listed(xs):
    """a, b and c"""
    return " and ".join([", ".join(xs[:-1]), xs[-1]]) if len(xs) > 1 else xs[0]


def adjective(form, case):
    if form == "bahiddhā":  # it has no endings
        return "bahiddh"
    if form in ("upādā", "noupādā", "naupādā", "nanoupādā"):
        return form
    if form == "nabahiddhā":
        return "nabahiddh"
    if form[:1] == "§":  # made by ceva()
        return form[1:] if form[1:] in ADJ else None
    return next((form[: -len(e)] for table, i in ((ENDING, 0), (IN_ENDING, 1), (U_ENDING, 2)) for e in table[case]
                 if form.endswith(e) and form[: -len(e)] in ADJ and (1 if form[: -len(e)] in IN_STEM else 2 if form[: -len(e)] in U_STEM else 0) == i), None)


KINDS_IN = {k + e: "IS" + k + e for k, (_, d) in KIND.items() for c in (U_ENDING if d == "u" else ENDING).values() for e in c}


def ceva(w, case):
    """hetu ceva sahetuko ca -> one adjective, and ca; sahetuko ceva na ca hetu -> one adjective"""
    out, i = [], 0
    while i < len(w):
        if w[i + 1: i + 2] == ["ceva"] and len(w) > i + 2:
            no = w[i + 2] in ("na", "no") and w[i + 3: i + 4] == ["ca"]
            a, b = (adjective(KINDS_IN.get(x, x), case) for x in (w[i], (w + [""] * 5)[i + (4 if no else 2)]))
            if no and a in NEG and b == "IShet":  # naahetukaṃ ceva na ca hetuṃ (^7-72-6)
                out.append("§" + both_denied(a, "naIShet"))
                i += 5
                continue
            if {a, b} <= NEG.keys() | {"nahet"}:  # naāsavo ceva naanāsavo ca
                first_ = not out or out[-1] == "ca"  # naakusalo nahetu ceva naahetuko ca naabyākato …: this state is complete, ca joins the next
                out.append("§" + both_denied(*({"nahet": "naIShet"}.get(x, x) for x in (a, b))))
                i += 3
                if first_ and w[i: i + 1] == ["ca"] and w[i + 2: i + 3] != ["ceva"] and adjective((w + ["", ""])[i + 1], case) in NEG.keys() | {"nahet"}:
                    i += 1  # nahetu ceva naahetuko ca nakusalo dhammo: one state
                continue
            if a and b and f"{a}~{b}" in ADJ:
                out.append(f"§{a}~{b}")
                i += 5 if no else 3
                if not no and w[i: i + 1] == ["ca"] and w[i + 2: i + 3] != ["ceva"] and adjective((w + ["", ""])[i + 1], case) in ("kusal", "akusal", "abyākat"):
                    i += 1  # hetu ceva sahetuko ca kusalo dhammo: one state
                elif not no and w[i: i + 1] == ["ca"] and len(w) == i + 3 and w[-1].startswith("dhamm") and adjective(KINDS_IN.get(w[i + 1], w[i + 1]), case) in SHORT:
                    i += 1  # hetuñceva sahetukañca hetuṃ dhammaṃ
                continue
        out.append(w[i])
        i += 1
    return out


def place_of(x):
    """the order of "not …" in a list: the shortest and simplest first"""
    if x.startswith("with no "):
        return 9, 0
    if "visible and with" in x:
        return 8, 0
    if not x.startswith("not "):
        return 0, 0
    if re.search("wholesome$|not indeterminate$", x):
        return 1, 0
    if re.match(PART_OF + "|not (one|to be|of|know|both|at once)", x):
        return 4, 0 if x.endswith("conflict") else len(x)
    return (3, len(x)) if re.match("not an? ", x) else (2, 0)


def both_denied(a, b):
    """naāsavo ceva naanāsavo ca: one name, not a taint and not free of taints"""
    k = f"{a}&{b}"
    if k not in NEG:
        NEG[k] = " and ".join(sorted((NEG[a], NEG[b]), key=place_of))
        TRIADS[k] = "that BE " + NEG[k]
        ADJ[k] = "{} " + TRIADS[k]
    return k


def denied(stems):
    """two or more categories, at least one of them negated (nakusalo noāsavo dhammo): a state that is not wholesome and not a taint"""
    n, xs, ys = "state", [], []
    for a in stems:
        e = ADJ[a]
        if "&" in a:
            ys += NEG[a].split(" and ", 1)
        elif a in SHORT and SHORT[a] not in n:
            n = f"{SHORT[a]} {n}"
        elif a in SHORT or e.startswith("{}"):
            xs.append(single(e[3:]).removeprefix("that is "))
        else:
            n = e.format(n)
    if len(xs + ys) > 1:
        xs = [re.sub("^not (?=(arising|existing|accompanying|leading) )", "not one ", x) for x in xs]
    can = next((x for x in xs if x.startswith(("that cannot ", "that produces ", "that neither ")) or x.startswith("with no ") and any("visible and with" in y for y in xs)), "")  # it has a verb of its own
    if can and len(xs + ys) > 1:
        xs.remove(can)
        n += f" {can.replace('with no ', 'that has no ')}{',' * can.startswith('that neither ')} and"
    if len(xs + ys) > 1 and "that does not produce results" in xs:  # … that is not wholesome and does not produce results
        e = denied([a for a in stems if a != "navipākadhammadhamm"])
        if "visible and with" in e:  # not "with impact and does not …"
            return e.replace(" that is ", " that does not produce results and is ", 1)
        return f"{e}{',' * (' and ' in e)} and does not produce results"
    xs.sort(key=place_of)
    if len(xs) == 1 and xs[0] in ys:  # nanahetuṃ naahetukañceva nanahetuñca: the second pair says it again
        return f"{n} that is {xs[0]}, and that is {listed(ys)}"
    xs = ys + xs if xs and "visible and with" in xs[-1] else xs + ys
    if len(xs) == 1:
        return f"{n} {'is ' if can else '' if re.match(PART_OF + '|accompan|with |that |under ', xs[0]) else 'that is '}{xs[0]}"
    if xs[-1].startswith("with no roots "):
        xs[-1] = "has" + xs[-1][4:]
    return f"{n} {'' if can else 'that '}is {listed(xs)}"


SIGHTED = re.compile("that BE (in)?visible and with")
SHORT = {"IShet": "root", "nahet": "non-root"}  # two categories at once (4-02 on): the root pair's state stands before the noun


def dress(stems, n, many=False):
    """the adjectives around the noun n; BE in an adjective is the verb that agrees with the noun"""
    stems, after, gone = list(stems), [], "pahīn" in stems
    if n in ("state", "states"):
        stems = [AS_RESULT if a == "vipāk" else a for a in stems]
    if n == "state" and len(stems) > 1 and any(a in NEG for a in stems):
        return denied(stems)
    if n == "state" and len(stems) == 2 and stems[0] in ("sanidassanasappaṭigh", "anidassanasappaṭigh", "anidassanaappaṭigh") and stems[1] in ("sappaṭigh", "appaṭigh"):
        stems.reverse()  # a state with impact that is invisible and with impact: the order makes no difference
    if n in ("state", "states") and len(stems) > 1:  # hetu kusalo dhammo: a wholesome root state
        for a in [a for a in stems if a in SHORT]:
            stems.remove(a)
            n = f"{SHORT[a]} {n}"
        stems.sort(key=lambda a: a not in ("saraṇ", "araṇ"))  # aniyato saraṇo dhammo, like saraṇo aniyato dhammo: a state with conflict that is not fixed
    while stems:
        a = stems.pop()
        if stems and any({a, stems[-1]} <= o for o in OR):
            x, y = ADJ[stems.pop()], ADJ[a]
            if stems and any({a, stems[-1]} <= o for o in OR) and x.startswith("{}"):  # accompanied by displeasure, doubt or restlessness
                x = f"{ADJ[stems.pop()]}, {x.removeprefix('{} accompanied by ')}"
            if x.startswith("{}"):  # aggregates accompanied by doubt or restlessness
                after.insert(0, x[3:] + " or" + y[2:].removeprefix(" accompanied by"))
            else:
                n = x.format("or " + y.format(n))
        elif ADJ[a].startswith("{}"):
            after.insert(0, ADJ[a][3:])
        elif n.startswith(("this ", "the ")):  # the past divine eye
            k, n = n.split(" ", 1)
            n = f"{k} {ADJ[a].format(n)}"
        else:
            n = ADJ[a].format(n)
    if n.startswith("what is ") and after:  # what is wholesome or unwholesome and associated with pleasant feeling
        n += " and"
    after.sort(key=lambda x: (x[0] == ",", x != "without roots", bool(SIGHTED.match(x))))
    if after and SIGHTED.match(after[-1]):  # visible and with impact
        if n == PAST_FORM:
            n, after[-1] = PAST_FORM.replace(" produced", " that is produced"), after[-1].replace("that BE", "and BE")
        elif len(after) > 1 and not re.search(" (conflict|impact)$", after[-2]):  # not "with an object that is visible"
            x = re.sub("^with (?=an? |no |roots|conditions|thinking|rapture)", "that HAVE ", re.sub("^whose roots are ", "that HAVE roots ", after[-2]))
            after[-2:] = [(x if x.startswith("that ") else "that BE " + x) + "," * x.startswith("that neither "), after[-1].replace("that BE", "and BE")]
    if gone:  # the abandoned defilements that were to be abandoned by seeing
        after = [re.sub("^(that BE )?(not )?to be abandoned", r"that were \2to be abandoned", x) for x in after]
    for k, x in enumerate(after):
        if k and x.startswith("accompanied by") and after[k - 1].startswith("accompanied by"):
            x = "and" + x.removeprefix("accompanied")  # accompanied by pain and by body-consciousness
        elif k and re.search("the path( as |$)", x) and re.search("the path( as |$)", after[k - 1]):
            x = "and " + x  # with the path as their object and under the predominance of the path
        elif n == PAST_FORM and x in ("with impact", "without impact"):  # not "past action with impact"
            n, x = PAST_FORM.replace(" produced", " that is produced"), "and has no impact" if x[4] == "o" else "and has impact"
        elif n == PAST_FORM and x in WITH_FORM:
            x = WITH_FORM[x]
        elif k and (re.match(r"with .*(rootsb|object$)", x) or n.endswith(" conflict") and x.startswith("with the path as ")):  # one aggregate without roots that has no roots to be abandoned …
            x = "that HAVE" + x.removeprefix("with")
        elif (k or n in ("root", "roots") or n.endswith("unwholesome and")) and re.match(r"with (no roots|roots|thinking|rapture)\b|without rapture$|without thinking$", x):
            x = "that HAVE" * (not n.endswith("unwholesome and")) + "has" * n.endswith("unwholesome and") + (" no" if x[4] == "o" else "") + x.removeprefix("without").removeprefix("with")
        elif n.startswith("contemplation of impermanence, of "):
            x = f", {x},"
        elif k and x == "that cannot be known in some ways" and after[k - 1] == "that can be known in some ways":
            x = "and" + x[4:]
        elif n in ("root", "roots") and x == "with roots" or k and x in ("with roots", "with conditions"):
            x = "that HAVE " + x[5:]
        elif n in ("root", "roots") and x.startswith("whose roots are "):  # not "roots whose roots"
            x = "that HAVE roots " + x[16:]
        elif k and x.startswith("existing "):
            x = "that EXIST" + x.removeprefix("existing")
        elif k and x.startswith("arising "):
            x = "that ARISE" + x.removeprefix("arising")
        elif k and x.startswith("accompanying "):
            x = "that ACCOMPANY" + x.removeprefix("accompanying")
        elif k and x.startswith("leading "):
            x = "that LEAD" + x.removeprefix("leading")
        elif k and not x.startswith(("that ", "whose ", ",", "and BE ")):
            x = "that BE " + x  # without roots that is associated with pleasant feeling
        n += (" " if x[0] != "," else "") + fit(x, many)
    return n


def phrase(mods, quant, entry, each):
    """one noun with its adjectives: (English, is it plural)"""
    sg, pl, art = entry
    n = dress(mods, sg if each or not pl else pl, bool(pl) and not each)
    if each:
        return f"each {each} {'instance of ' if sg in ('thinking', 'mind', HOLD) or sg.startswith('clinging') or sg in ('rapture', 'happiness', 'equanimity') else ''}{n}", False
    if quant:
        return f"{quant} {n}", quant != "one"
    if any(m in THE for m in mods) or art == "the" or (art == "some" and pl and not mods):
        return "the " + n, bool(pl)
    return (an(n) if not pl and art in ("a", "some") else n), bool(pl)


def nouns(s, case):
    """a run of noun phrases in one case, or None if any word is not understood.
    Each is (English, is it plural, does it have words after the noun, does it say what the ones before it arise as)"""
    w, each, owner = s.replace(",", "").split(), "", ""
    w = ceva(w, case)
    if w and w[-1].startswith("dhamm") or w[-1:] in (["adhipati"], ["maggaṅgāni"]):
        w = [KINDS_IN.get(x, x) for x in w]
    elif len(w) > 1 and w[-1] in ("hetū", "hetūnaṃ") and (w[-2] != "ca" or re.fullmatch(r"(\w+) ca no\1 ca hetū", " ".join(w))):  # āsavā hetū: roots that are taints
        w = [KINDS_IN.get(x, x) for x in w[:-1]] + w[-1:]
    for k, e in (("purimā purimā", "preceding"), ("purimo purimo", "preceding"), ("purimaṃ purimaṃ", "preceding"), ("pacchimānaṃ pacchimānaṃ", "following"),
                 ("pacchimassa pacchimassa", "following"), ("pacchimāya pacchimāya", "following"), ("purimā purimā", "preceding")):
        if " ".join(w[:2]) == k:
            each, w = e, w[2:]
    if len(w) > 1 and w[0] in OWNER and w[1] != "khandhānaṃ":  # sekkhānaṃ khandhānaṃ: learner aggregates
        owner, w = OWNER[w[0]] + " ", w[1:]

    def rest(i, mods, quant):
        """mods: groups of adjectives, each group ending where the Pāli has ca"""
        if i == len(w):
            if each == "following" and any(mods) and not quant:  # pītisahagatānaṃ ca sukhasahagatānaṃ ca: the word for aggregate is left out
                return [("each following " + dress(sum(mods, ()), "one"), False, False, False)]
            if case == "gen" and quant and not any(mods) or mods in FIRST and not quant:  # broken off: tiṇṇannaṃ…pe…, paṭhamassa…pe…
                return [(quant or ADJ[mods[0][0]].replace("{}", "").strip() and "the " + ADJ[mods[0][0]].split()[0], False, False, False)]
            return None if quant or any(mods) else []
        if w[i] == "ca":
            return rest(i + 1, mods + ((),) if mods[-1] else mods, quant)
        for book in (NOUN, SUBST):
            for n in range(min(6, len(w) - i), 0, -1):
                f = " ".join(w[i:i + n])
                e = book[case].get(f)
                if e and (book is NOUN or not any(mods) or f == "vipāko"):  # sahetuko vipāko tadārammaṇatā
                    more = rest(i + n, ((),), "")
                    if more is not None:
                        groups = [m for m in mods if m]
                        if len(groups) > 1 and e[0] != "state" and any(b <= set(sum(groups, ())) for b in BOTH):
                            groups = [sum(groups, ())]
                        if f.startswith("asup"):  # … as visible and impinging derived material form and as invisible and …
                            return [(listed([("as " if n else "") + phrase(m, quant, e, each)[0] for n, m in enumerate(groups or [()])]), False, False, True)] + more
                        if len(groups) > 1:  # kusalo ca abyākato ca dhammā: a wholesome state and an indeterminate state
                            return [(phrase(m, quant, e if e[0] != "state" else (e[0], "", e[2]), each)[0], False, any(ADJ[a][0] == "{" for a in m), False)
                                    for m in groups] + more
                        m = groups[0] if groups else ()
                        t, p = phrase(m, quant, e, each)
                        as_ = e[0] == DERIVED and i > 0 and f != "upādā ca rūpaṃ" and "ca" not in (w[i - 1], *w[i + n:i + n + 1])
                        return [(t, p, any(ADJ[a][0] == "{" for a in m), as_)] + more
            if book is NOUN:
                if w[i] in QUANT and not quant:
                    more = rest(i + 1, mods, QUANT[w[i]])
                    if more is not None:
                        return more
                for n in range(min(4, len(w) - i), 0, -1):
                    a = adjective(" ".join(w[i:i + n]), case)
                    if a:
                        more = rest(i + n, mods[:-1] + (mods[-1] + (a,),), quant)
                        if more is not None:
                            return more
        return None

    if not w and each == "following":  # broken off after pacchimānaṃ pacchimānaṃ
        return [("each following one", False, False, False)]
    out = rest(0, ((),), "") if w else None
    if out and len(out) > 1 and case != "gen" and "ca" not in w and not out[-1][3] and not all(x[0] in ROOTS for x in out[out[0][0] == "three aggregates":]):
        return None  # only things that receive a condition are listed without ca
    if out and len(out) > 1 and any(" state that " in x[0] for x in out):  # vipākassa ca nevavipākanavipākadhammadhammassa ca
        out = [("a state that is a result", *x[1:]) if x[0] == "a result" else x for x in out]
    if out and owner:
        out[0] = (owner + out[0][0].removeprefix("the "), *out[0][1:])
    return out


# Thinking and holding the thought as things of their own, beside things "with thinking". Where each thing has its own "on" or "for", the
# Pāli order is clear; elsewhere the single factor is named first, so that nobody reads it as something the others do or have.
FACTOR = re.compile(r"(?:each \w+ instance of |resultant )?(?:thinking|holding the thought)(?: (?:accompanied|without|in the) .*)?")


def factor(items):
    """is there such a factor in the list, and does it need to stand by itself?"""
    f = [i[0] for i in items if FACTOR.fullmatch(i[0])]
    return len(items) > 1 and len(f) == 1 and ("holding" in f[0] or any(re.search("thinking|the thought", i[0]) for i in items if i[0] != f[0]))


def first_factor(items):
    """tayo khandhā vicāro ca: holding the thought, and three aggregates"""
    f = next(i for i in items if FACTOR.fullmatch(i[0]))
    rest = [i for i in items if i is not f]
    k = next((n for n, i in enumerate(rest) if re.search("thinking|the thought|aggregate", i[0])), items.index(f))
    return rest[:k] + [f] + rest[k:] if k < items.index(f) else items


def by_itself(items, p):
    """on thinking, and on aggregates with …; on thinking, on aggregates with …, and on the great elements"""
    return f", and {p} ".join([f", {p} ".join(i[0] for i in items[:-1]), items[-1][0]])


LONG = r" accompanied by [a-z ]+$| (fetters|knots|hindrances|misapprehension)$"  # what follows such a thing would be read as part of it


OF_THIS = re.compile(r"\b(knowledge|attainment) of [a-z' ]+$")  # what follows would be read as one more thing known or attained


def long(i):
    return (i[2] and " state" not in i[0]) or re.search(LONG, i[0]) or i[0].startswith("clinging to ") or i[0].endswith(" non-perception")


def spread(items):
    return len(items) > 2 and any(long(i) for i in items[:-1]) and not items[0][0].startswith("each ") and " state " not in items[0][0]


def said(items):
    """the noun phrases as one English list, and whether it is plural"""
    if len(items) > 1 and items[-1][3]:  # cittasamuṭṭhānānaṃ rūpānaṃ kaṭattārūpānaṃ upādārūpānaṃ
        return f"{said(items[:-1])[0]} that arise{'' if len(items) > 2 else 's'} as {items[-1][0]}", False
    if len(items) == 2 and not factor(items) and long(items[0]) and " state " not in items[0][0] + items[1][0] and not items[0][0].startswith("each "):
        return f"{items[0][0]}, and {items[1][0]}", True
    if factor(items):
        return ", and ".join(i[0] for i in first_factor(items)), not items[0][0].startswith("each ")
    text = listed([i[0] for i in items])
    if len(items) > 1 and OF_THIS.search(items[-2][0]) and not items[-1][0].startswith("the knowledge of"):  # the knowledge of the future, and adverting
        text = f"{', '.join(i[0] for i in items[:-1])}, and {items[-1][0]}"
    if NOW["neg"] and len(items) > 1 and all(" state " in i[0] for i in items) and any(re.search(" that (is|does) ", i[0]) for i in items):
        comma = "," * any(re.search(" and (not|has|is|does) |(the thought| impact| results?)$", i[0]) for i in items)
        if len(items) == 2:
            return f"both {items[0][0]}{comma} and {items[1][0]}", True
        return f"{', '.join(i[0] for i in items[:-1])}{comma} and {items[-1][0]}", True
    if len(items) > 1 and items[0][0].startswith("each "):
        return text, False
    if spread(items):  # aggregates accompanied by greed dissociated from wrong view, and greed, and aggregates accompanied by displeasure, and aversion
        k = next(n for n, i in enumerate(items) if long(i))
        return ", and ".join([", ".join(i[0] for i in items[:k + 1]), *(i[0] for i in items[k + 1:])]), True
    if len(items) == 2 and re.search(NAMED, items[0][0]) and not re.search(r"\bstate ", items[1][0]):
        return f"{items[0][0]}, and {items[1][0]}", True
    if len(items) > 1 and "visible and " in items[-1][0]:  # each thing has an "and" of its own
        if len(items) > 2:
            text = f"{', '.join(i[0] for i in items[:-1])}, and {items[-1][0]}"
        else:
            text = f"{'both ' * ('visible and ' in items[0][0])}{items[0][0]}, and {items[1][0]}"
    elif len(items) > 1 and re.search(TRIAD, items[0][0]):
        if len(items) == 2:  # both a state that is clung-to and subject to clinging and a state that is not …
            text = f"both {items[0][0]}{',' if re.search('(with|without) (.*the thought|impact)$| (and|but) (has|is) [a-z ]+$| results$', items[0][0]) or items[1][0].endswith(' results') else ''} and {items[1][0]}"
        else:
            text = f"{', '.join(i[0] for i in items[:-1])}, and {items[-1][0]}"
    elif len(items) > 2 and any(i[0].endswith("the thought") for i in items[:-1]):
        text = f"{', '.join(i[0] for i in items[:-1])}, and {items[-1][0]}"
    elif len(items) == 2 and items[0][2] and not items[1][2]:
        text = f"{'both ' if items[0][0].startswith('the preliminary') else ''}{items[0][0]}, and {items[1][0]}"
    return text, len(items) > 1 or items[0][1]


def np(s, case):
    items = nouns(s, case)
    t = said(items)[0] if items else None
    if t and case == "gen" and factor(items):
        return by_itself(items, "for")
    if t and case == "gen" and spread(items):
        return ", and for ".join([", for ".join(i[0] for i in items[:-1]), items[-1][0]])
    if t and case == "gen" and len(items) == 2 and (long(items[0]) or OF_THIS.search(items[0][0]) and not items[1][0].startswith("the knowledge of")) and not re.search(" state |^each ", t):
        return f"{items[0][0]}, and for {items[1][0]}"
    if t and case == "gen":  # a condition for three aggregates, and for material form that is invisible and without impact
        t = re.sub(r"^([^,]+), and (?=(mind-produced )?material form that [^,]*visible and with)", r"\1, and for ", t)
    return t


def compound(s):
    """vipākābyākatakiriyābyākata -> its stems"""
    s = re.sub("bahiddhā(?!ramm)", "bahiddha", s)
    if s in ("upādā", "noupādā"):
        return [s]
    for k in sorted(ADJ, key=len, reverse=True):
        e = "i" if k in IN_STEM else "u" if k in U_STEM else "a"
        if s == k + e:
            return [k]
        if s.startswith(k + e) and compound(s[len(k) + 1:]):
            return [k] + compound(s[len(k) + 1:])
    return []


# ---------------------------------------------------------------- clauses: one state arising with another

REL = {"paṭicca": "dependent on {}", "paṭiccā": "dependent on {}", "nissāya": "supported by {}", "paccayā": "with {} as condition"}
for _p, _e in (("saṃsaṭṭh", "joined with {}"), ("sampayutt", "associated with {}"), ("sahajāt", "co-arising with {}")):
    REL |= {_p + x: _e for x in ("o", "ā", "aṃ")}
WHEN = {"paṭisandhikkhaṇe": "at the moment of rebirth", "ahetukapaṭisandhikkhaṇe": "at the moment of rebirth without roots",
        "asaññasattānaṃ": "for non-percipient beings", "arūpe": "in the formless world",
        "nirodhā vuṭṭhahantassa": "for one emerging from cessation"}


def on(rel, s):
    """dependent on X; three or more long names: dependent on X, on Y and on Z"""
    items = nouns(s, "acc")
    if items and factor(items) and rel != "paccayā":
        return REL[rel].format(by_itself(items, REL[rel][:-2].split()[-1]))
    if items and len(items) == 2 and " state " not in items[1][0] and (
            re.search(NAMED, items[0][0]) or items[1][0] in ("delusion", "greed", "aversion") and re.search("(displeasure|doubt or restlessness|from wrong view)$", items[0][0])
            or re.search(" accompanied by [a-z ]+$", items[0][0]) or long(items[0])):
        p = REL[rel][:-2].split()[-1]  # dependent on one aggregate that is not a root, and on a root
        return REL[rel].format(aside(said(items)[0])) if rel == "paccayā" else REL[rel].format(f"{items[0][0]}, and {p} {items[1][0]}")
    if items and spread(items) and rel != "paccayā":  # dependent on aggregates accompanied by …, and on equanimity, and on the great elements
        p = REL[rel][:-2].split()[-1]
        return REL[rel].format(f", and {p} ".join(i[0] for i in items))
    if items and len(items) > 2 and "the thought" in items[0][0] and REL[rel][:-2].endswith((" on ", " by ")):
        p = REL[rel][:-2].split()[-1]
        return REL[rel].format(f"{f', {p} '.join(i[0] for i in items[:-1])} and {p} {items[-1][0]}")
    return items and REL[rel].format(aside(said(items)[0]) if rel == "paccayā" else said(items)[0])


def is_run(words):
    return bool(words) and all(x.endswith("paccayā") and x not in ("paccayā", "sappaccayā", "appaccayā") for x in words)


def arise(items, end=""):
    """noun phrases + arise / arises"""
    f = next((i for i in items if FACTOR.fullmatch(i[0])), None) if len(items) > 1 else None
    if f:
        xs, pl = said([i for i in items if i is not f])
        return f"{f[0]} arises{end}, and so do{'' if pl else 'es'} {xs}"
    last = f" as {items[-1][0]}" if len(items) > 1 and items[-1][3] else ""
    xs, pl = said(items[:-1] if last else items)
    return f"{apart(xs)}{',' if xs.endswith(' arise') and pl else ''} arise{'' if pl else 's'}{last}{end}"  # a state not bound to arise, arise


def state(t, case):
    """the name of a triad's state without the word dhamma; nevadassanena nabhāvanāya, bhāvanāya: broken off before pahātabbo too"""
    a = next((k for k in TRIADS if t in (k.removesuffix(" pahātabb"), "nevadassanena") and k.startswith(t + " ")), None) or adjective(t, case)
    return "a state " + single(TRIADS[a]) if a in TRIADS else None


def states(t):
    """(siyā) X dhammaṃ paṭicca Y dhammo uppajjati Z-paccayā, or any part of it that has the word dhamma"""
    w, pre = t.removeprefix("siyā ").split(), ""
    if any(x.endswith("dhammaṃ") for x in w):
        i = max(n for n, x in enumerate(w) if x.endswith("dhammaṃ")) + 1
        i += w[i:i + 1] == ["ca"]
        acc, w = " ".join(w[:i]), w[i:]
        pre = on(w.pop(0), acc) if w and w[0] in REL else np(acc, "acc")
        if not pre:
            return None
        if not w:
            return pre
        pre += ", "
        if len(w) == 1 and w[0] in NUMBER:  # vipākadhammadhammaṃ paṭicca tīṇi
            return pre + NUMBER[w[0]]
        if is_run(w):  # dhammaṃ paṭicca nissayapaccayā… nava
            return pre + through_all(" ".join(w))
        a = state(" ".join(w), "nom")  # broken off before dhammo
        if a:
            return pre + a
    verb = next((i for i, x in enumerate(w) if x.startswith("uppajj")), len(w))
    items, run = nouns(" ".join(w[:verb]), "nom") if verb and w[verb - 1].endswith(("dhammo", "dhammā")) else None, w[verb + 1:]
    if not items or (run and not is_run(run)):
        return None
    if verb == len(w):
        return pre + said(items)[0]
    if w[verb] in ("uppajjeyya", "uppajjeyyuṃ"):
        out = f"could {said(items)[0]} arise"
    elif w[verb] in ("uppajjati", "uppajjanti"):
        out = arise(items)
    else:
        return None
    return pre + out + (" " + through_all(" ".join(run)) if run else "")


def aggregates(t):
    """kusalaṃ ekaṃ khandhaṃ paṭicca tayo khandhā; broken off after paṭicca: only the first half"""
    w = t.split()
    for i, x in enumerate(w):
        if x in REL and i:
            acc, rest = on(x, " ".join(w[:i])), w[i + 1:]
            items = subject(" ".join(rest)) if rest else None
            if acc and rest[:1] == ["ahetukā"] and adjective(" ".join(rest[1:]), "nom") in TRIADS:  # broken off before khandhā
                return f"{acc}, aggregates without roots, {TRIADS[adjective(' '.join(rest[1:]), 'nom')]}"
            if acc and items and (x == "paṭiccā" or len(items) > 1 and items[0][0] in ROOTS and (items[1][0] in ROOTS or acc.split()[-1] in FIRST_ROOTS or re.search(" the (taint|fetter|mental-body knot|hindrance) of ", acc))
                                   or len(items) == 2 and re.search(NAMED, items[0][0])):  # a list that goes on after …pe…; adoso amoho
                return f"{acc}, there arise {said(items)[0]}"
            if acc and (items or not rest):
                return acc + (", " + arise(items) if items else "")
    return None


def by_way(t):
    """vatthuṃ purejātapaccayā; khandhā vatthuṃ vippayuttapaccayā (commentary: dependent on the base, which serves as that condition)"""
    m = re.fullmatch(r"(?:(.+?) )??((?:vatthuṃ|khandhe|vitakkaṃ|vicāraṃ|mohaṃ)(?: ca (?:vitakkaṃ|vicāraṃ|mohaṃ) ca)?) (\w+)paccayā", t)
    if not m:
        return None
    by = nouns(m[2], "acc")
    end = f"through {by_itself(by, 'through') + ',' if by and factor(by) else np(m[2], 'acc')} as {way(m[3])}"
    items = nouns(m[1], "nom") if m[1] else None
    return arise(items, " " + end) if items else None if m[1] else "this is " + end


# ---------------------------------------------------------------- clauses: X is a root condition for Y

LABEL = {"sahajāt": "co-arising", "purejāt": "pre-arising", "pacchājāt": "post-arising", "nānākkhaṇik": "from a different moment"}
LABEL = {k + e: v for k, v in LABEL.items() for e in ("o", "ā", "aṃ")}
LABEL |= {"āhāraṃ": "nutriment", "indriyaṃ": "faculty", "ārammaṇādhipati": "object-predominance", "sahajātādhipati": "co-arising predominance",
          "ārammaṇūpanissayo": "object strong-support", "anantarūpanissayo": "proximity strong-support",
          "pakatūpanissayo": "natural strong-support", "ārammaṇapurejātaṃ": "pre-arising object",
          "vatthupurejātaṃ": "pre-arising physical base"}


def subject(s):
    m = re.fullmatch(r"(.+) parikammaṃ(?: ca (.+ ca))?", s)
    if m:
        x, y = np(m[1], "gen"), nouns(m[2], "nom") if m[2] else []
        return None if not x or y is None else [("the preliminary work for " + x, False, True, False)] + y
    m = re.fullmatch(r"(.+)ādhipati", s)
    if m:
        c = compound(m[1] + ("ā" if m[1] in ("upād", "noupād") else "a"))
        if c:
            return [(dress(c, "predominance"), False, False, False)]
    return nouns(s, "nom")


def receivers(s):
    """gotrabhussa vitakkassa ca vodānassa vitakkassa ca: change-of-lineage and thinking, for cleansing and thinking"""
    pairs = re.findall(r"(?:\S+ )+?(?:vitakkassa|vicārassa) ca(?= |$)", s)
    if len(pairs) > 1 and " ".join(pairs) == s:
        xs = [np(x.strip(), "gen") for x in pairs]
        return all(xs) and ", for ".join(xs[:-1]) + ", and for " + xs[-1]
    return np(s, "gen")


def halves(t):
    """((subject, is it plural), the thing it is a condition for)"""
    w = t.split()
    for i in range(1, len(w)):
        a, b = subject(" ".join(w[:i])), receivers(" ".join(w[i:]))
        if a and b:
            return said(a), b
    return None


def conditions(t, st):
    """X Y-ssa Z-paccayena paccayo, whole or any part of it. Where … stands for "-paccayena paccayo", English needs its verb:
    the path is a condition for the fruit… conformity is a proximity condition for …; after that, "for …" is enough."""
    m = re.fullmatch(r"(?:(.+) )?(\w+)paccayena paccayo", t)
    if m:
        w = way(m[2])
        if not m[1]:
            return w
        h = halves(m[1])
        if h:
            return f"{apart(h[0][0])} {'are' if h[0][1] else 'is'} {w} for {h[1]}"
        g = np(m[1], "gen")
        return g and f"{'' if st.opened else 'is '}{w} for {g}"
    c = re.fullmatch(r"(.+) (\w+)", t)
    for body, w, after in ((c[1], "a condition", ": " + LABEL[c[2]]) if c and c[2] in LABEL else  # kusalassa dhammassa sahajātaṃ
                           (c[1], way(c[2]), "") if c and c[2] in COND else (t, "a condition", ""),):  # pitughātikammassa upanissaya…pe…
        h = halves(body)
        if h:
            st.opened = True
            return f"{apart(h[0][0])} {'are' if h[0][1] else 'is'} {w} for {h[1]}{after}"
    g = np(t, "gen")
    was, st.opened = st.opened or st.fresh, st.opened or bool(g)
    return g and ("for " if was else "is a condition for ") + g


# ---------------------------------------------------------------- counts

NUMBER = {"ekaṃ": "one", "dve": "two", "tīṇi": "three", "cattāri": "four", "pañca": "five", "cha": "six", "satta": "seven", "aṭṭha": "eight",
          "nava": "nine", "dasa": "ten", "ekādasa": "eleven", "dvādasa": "twelve", "terasa": "thirteen", "cuddasa": "fourteen",
          "pannarasa": "fifteen", "soḷasa": "sixteen", "sattarasa": "seventeen", "aṭṭhārasa": "eighteen", "catuvīsati": "twenty-four", "bāvīsati": "twenty-two", "vīsati": "twenty", "tevīsati": "twenty-three", "sattaṃ": "seven", "dvāvīsa": "twenty-two", "ekaṃyeva": "only one", "catuvīsa": "twenty-four", "cattāro": "four", "catasso": "four", "ekā": "one", "tisso": "three", "bāvīsa": "twenty-two", "ekavīsa": "twenty-one", "pañcavīsa": "twenty-five", "aṭṭhavīsa": "twenty-eight",
          "tettiṃsa": "thirty-three", "sattatiṃsa": "thirty-seven", "tiṃsa": "thirty", "sattavīsa": "twenty-seven", "ekūnatiṃsa": "twenty-nine",
          "catuttiṃsa": "thirty-four", "chattiṃsa": "thirty-six", "aṭṭhacattālīsa": "forty-eight", "ekūnapaññāsa": "forty-nine", "pañcatiṃsa": "thirty-five",
          "tevīsa": "twenty-three", "ekūnavīsa": "nineteen", "ekūnavīsati": "nineteen", "chabbīsa": "twenty-six", "ekavīsati": "twenty-one", "tīṇiyeva": "only three", "tīṇimeva": "only three",
          "chabbīsati": "twenty-six", "dveyeva": "only two", "ekameva": "only one", "sattameva": "only seven", "ekavīsatimeva": "only twenty-one"}
LOC = {("hetuyā" if k == "hetu" else k + "yā" if k[-1] == "i" else k[:-1] + "e"): k for k in COND}


def bare(s):
    """naārammaṇa -> not-object"""
    neg, k = stem(s)
    return ("not-" if neg else "") + COND[k]


def place(w):
    """nahetuyā -> not-root"""
    if w in LOC:
        return COND[LOC[w]]
    return "not-" + COND[LOC[w[2:]]] if w[:2] in ("na", "no") and w[2:] in LOC else None


def counts(t):
    """(X-paccayā …) hetuyā nava, or any part of it"""
    w, n = t.split(), 0
    while n < len(w) and is_run(w[: n + 1]):
        n += 1
    run, w = through_all(" ".join(w[:n])) if n else "", w[n:]
    out = []
    while w:
        k = next((k for k, x in enumerate(w) if not place(x)), len(w))  # anantare samanantare cuddasa
        if len(w) == 3 and k == 1 and w[1] in NUMBER and w[2] == "pañhā" and not out and not run:  # Hetuyā cha pañhā
            return f"{NUMBER[w[1]]} questions for {place(w[0])}"
        every = {"sabbe": "for all of", "sabbattha": "in every case for"}.get(w[k]) if 1 < k < len(w) else None
        if k and w[k + bool(every):] and w[k + bool(every)] in NUMBER:
            n, w = NUMBER[w[k + bool(every)]], [listed([place(x) for x in w[:k]]), *w[k + bool(every) + 1:]]
            out.append(f"{n} {every or ('each for' if k > 1 else 'for')} {w.pop(0)}")
        elif len(w) == 2 and w[0] in NUMBER and w[1] == "pañhā" and not out and not run:
            return NUMBER[w[0]] + " questions"
        elif len(w) == 1 and w[0] in NUMBER and not out:
            return (run + ": " if run else "") + NUMBER[w[0]]
        else:
            return None
    return run + (": " if run and out else "") + ", ".join(out)


def joined(s):
    """Hetu-sahajāta-aññamaññanissaya-atthi -> root, co-arising, mutual, support, presence: hyphens and spaces do not matter"""
    s = re.sub(r"[-\s]", "", s).lower().replace("vippayuttaṃ", "vippayutta").replace("vipākaṃ", "vipāka").replace("sahajātaṃ", "sahajāta")
    s = re.sub("(vippayutt|avigat|ārammaṇ|āhār|indriy|magg)ādhipati", r"\1aadhipati", s.replace("hetādhipati", "hetuadhipati").replace("ārammaṇūpa", "ārammaṇaupa"))  # two conditions run together
    for k in sorted(COND, key=len, reverse=True):
        if s == k:
            return [COND[k]]
        if s.startswith(k) and joined(s[len(k):]):
            return [COND[k]] + joined(s[len(k):])
    return None


def combination(t):
    """Hetu-sahajāta-nissaya-atthi-avigatanti satta / naārammaṇe satta"""
    m = re.fullmatch(r"([\w\s-]+?)(nti|īti) (.+)", t)
    xs = joined(m[1] + ("i" if m[2] == "īti" else "")) if m else None
    n = counts(m[3]) if xs else None
    return f"{listed(xs)}: {n}" if n else None


# ---------------------------------------------------------------- prose: what people do, with gifts, jhānas and so on

WHO = {"paro": ("another person", False), "ariyā": ("noble ones", True), "arahā": ("an arahant", False), "sekkhā vā puthujjanā vā": ("learners or ordinary people", True), "sekkhā": ("learners", True)}
VERB = {  # the form for "one": the plural and the -tvā form are made from it
    "paccavekkhati assādeti abhinandati": "review {}, enjoy {it} and delight in {it}", "paccavekkhati": "review {}", "uppādeti": "produce {}", "jānāti": "know {}", "samāpajjati": "enter {}",
    "aniccato vipassati": "see {} with insight as impermanent",
    "aniccato dukkhato anattato vipassati": "see {} with insight as impermanent, as suffering and as not-self",
    "assādeti": "enjoy {}", "assādeti abhinandati": "enjoy {} and delight in {it}",
}
DEED = {
    "dānaṃ deti": "give a gift", "sīlaṃ samādiyati": "undertake moral discipline", "uposathakammaṃ karoti": "keep the observance day",
    "rūpaṃ passati": "see a visible form", "saddaṃ suṇāti": "hear a sound", "mānaṃ jappeti": "nurse conceit", "diṭṭhiṃ gaṇhāti": "adopt a view",
    "attānaṃ ātāpeti paritāpeti": "torment and afflict oneself", "pariyiṭṭhimūlakaṃ dukkhaṃ paccanubhoti": "experience pain rooted in seeking",
    "pāṇaṃ hanati": "kill living beings", "adinnaṃ ādiyati": "take what is not given", "musā bhaṇati": "tell lies",
    "pisuṇaṃ bhaṇati": "speak divisively", "pharusaṃ bhaṇati": "speak harshly", "samphaṃ palapati": "chatter idly",
    "sandhiṃ chindati": "break into houses", "nillopaṃ harati": "carry off plunder", "ekāgārikaṃ karoti": "raid single houses",
    "paripanthe tiṭṭhati": "lie in ambush on the road", "paradāraṃ gacchati": "have sex with another's wife", "gāmaghātaṃ karoti": "raid villages",
    "nigamaghātaṃ karoti": "raid towns", "mātaraṃ jīvitā voropeti": "deprive one's mother of life", "pitaraṃ jīvitā voropeti": "deprive one's father of life",
    "arahantaṃ jīvitā voropeti": "deprive an arahant of life",
    "duṭṭhena cittena tathāgatassa lohitaṃ uppādeti": "shed a Tathāgata's blood with a mind of hatred",
    "saṅghaṃ bhindati": "split the monastic community",
}
MANY = {"jānāti": "jānanti", "suṇāti": "suṇanti"}
AFTER = {"deti": "datvā", "karoti": "katvā karitvā", "hanati": "hantvā", "tiṭṭhati": "ṭhatvā", "gacchati": "gantvā", "voropeti": "voropetvā",
         "uppādeti": "uppādetvā"}
DONE = {"give": "given", "undertake": "undertaken", "carry": "carried", "take": "taken", "tell": "told", "speak": "spoken", "break": "broken",
        "lie": "lain", "have": "had", "go": "gone", "keep": "kept", "nurse": "nursed", "experience": "experienced", "deprive": "deprived", "shed": "shed", "split": "split"}
HAVING = {}
FROM = {"jhānā": "jhāna", "maggā": "the path", "phalā": "the fruit"}  # + vuṭṭhahitvā, perhaps with an adjective before it
for _k, _e in DEED.items():
    _o, _v = _k.rsplit(" ", 1)
    _h, _t = _e.split(" ", 1)
    for _g in AFTER.get(_v, _v[:-3] + "itvā").split():
        HAVING[f"{_o} {_g}"] = f"{DONE.get(_h, _h + 'ed')} {_t}"
WITH = {"cetopariyañāṇena": "the knowledge of others' minds", "dibbena cakkhunā": "the divine eye", "dibbāya sotadhātuyā": "the divine ear element"}
ONCE = {"kusalākusale niruddhe": "when what is wholesome or unwholesome has ceased", "kusale niruddhe": "when what is wholesome has ceased", "akusale niruddhe": "when what is unwholesome has ceased",
        "jhāne parihīne": "when jhāna is lost"}


SEEN = set("cakkhuṃ sotaṃ ghānaṃ jivhaṃ kāyaṃ rūpe sadde gandhe rase phoṭṭhabbe vatthuṃ khandhe utuṃ".split())  # … aniccato vipassati, broken off


ONE = {"an arahant": "the arahant", "another person": "the other person"}  # once named, what they are called


class Line:
    """what "it" and "one" refer to as a line is read"""
    def __init__(self):
        self.it, self.one, self.actor, self.opened, self.last, self.fresh = "it", "one", None, False, None, False
        self.nobles, self.sentence, self.named = False, 0, None  # named: the sentence in which somebody was last named


    def many(self):
        return self.last not in ("one", *ONE, *ONE.values(), None)


def third(vp):
    """give a gift -> gives a gift; enjoy it and delight in it -> enjoys it and delights in it"""
    def s(w):
        return w[:-1] + "ies" if w[-1] == "y" and w[-2] not in "aeiou" else w + ("es" if w[-1] == "o" or w[-2:] in ("ch", "sh") else "s")
    h, t = vp.split(" ", 1)
    return ("has" if h == "have" else s(h)) + " " + re.sub(r"(\band |, )(delight|afflict|enjoy)\b", lambda m: m[1] + s(m[2]), t)


def singular(t):
    """(the clause with its verb in the form for "one", was the verb plural)"""
    *a, v = t.replace("assādenti abhinandanti", "assādeti abhinandanti").split()
    for k in [*VERB, *DEED]:
        s = k.split()[-1]
        if v == MANY.get(s, s[:-2] + "nti") :
            return " ".join(a + [s]), True
    return t, False


def prose(t, st, after_comma):
    """(English, does it stand on its own, is it only part of a clause), or None"""
    lead, who, weight, having, tail, mind, done = [], None, None, [], "", "", ""

    def cut(table):
        nonlocal t
        k = next((k for k in table if t == k or t.startswith(k + " ")), None)
        if k:
            t = t[len(k):].lstrip()
        return k

    while t:
        k = None if who else cut(WHO)
        if k:
            who, st.named = WHO[k], st.sentence
            continue
        k = cut(HAVING)
        m = None if k else re.match(r"(?:(.+?) )??(jhānā|maggā|phalā) vuṭṭhahitvā(?: |$)", t)
        a = m and m[1] and adjective(m[1], "abl")
        if m and (a or not m[1]):
            t = t[m.end():]
        if k or (m and (a or not m[1])):
            same = having and having[-1].startswith(("emerged", "from"))  # emerged from jhāna, from the path and from the fruit
            having.append(HAVING[k] if k else ("" if same else "emerged ") + "from " + dress([a] if a else [], FROM[m[2]]))
            if len(having) > 1 or having[0].startswith("kept"):  # the gift and the moral discipline stand before …pe…
                st.it = "this"
            continue
        k = cut(ONCE)
        if k:
            lead.append(ONCE[k])
            continue
        w = t.split()
        i = w.index("cittena") if "cittena" in w else 0
        j = next((j for j in range(max(0, i - 4), i) if adjective(" ".join(w[j:i]), "ins")), None)
        if j is not None and not mind:  # with mind associated with pleasant feeling
            x = "with " + an(dress([adjective(" ".join(w[j:i]), "ins")], "mind"))
            t = " ".join(w[:j] + w[i + 1:])
            if any(t.startswith(h) for h in HAVING) and not j:
                done = " " + x  # that is how the gift was given
            else:
                mind = x
            continue
        m = re.match(r"(.+?) jhāne parihīne(?: |$)", t)
        if m and adjective(m[1], "acc"):
            lead.append(f"when {dress([adjective(m[1], 'acc')], 'jhāna')} is lost")
            t = t[m.end():]
            continue
        k = cut(WITH)
        if k:
            lead.append("with " + WITH[k])
            continue
        if cut(["tassa paṭighātatthāya"]):
            lead.append("to counteract this")
            continue
        if cut(["vippaṭisārissa"]):
            tail = " in one who feels regret"
            continue
        if cut(["upanissāya"]):  # sutaṃ… senāsanaṃ… upanissāya
            lead.append("relying on these")
            continue
        m = re.match(r"(.+?) (upanissāya|upanissaya|ārabbha|garuṃ katvā|patthayamāno)(?: |$)", t)
        if not m:
            break
        items = None if m[1] == "taṃ" else nouns(m[1], "acc")
        if m[1] != "taṃ" and not items:
            return None
        o, pl = said(items) if items else (st.it, False)
        t = t[m.end():]
        if m[2] == "garuṃ katvā":
            weight = o, "them" if (pl if items else st.it == "them") else "it"
        else:
            lead.append(f"with {aside(o)} as object" if m[2] == "ārabbha" else ("longing for " if m[2][0] == "p" else "relying on ") + o)
    if having:
        both = "having " + listed(having) + done
        if len(having) > 1 and all(x.startswith(("emerged", "from")) for x in having):  # from jhāna, from the path or from the fruit
            both, st.it = " or ".join(both.rsplit(" and ", 1)), "it"
        lead.insert(0, both)
    if tail and having and len(lead) == 1:  # displeasure arises in one who, having given a gift, feels remorse
        tail = f" in one who, {lead.pop()}, feels regret"
    if mind and t and not having:
        lead.append(("and " if lead and lead[-1].startswith("relying") else "") + mind)
        mind = ""
    elif mind:
        mind = " " + mind
    if not t and who and (weight or having) and not mind:  # ariyā maggā vuṭṭhahitvā…pe…
        st.one, st.nobles, st.last = ONE.get(who[0], "one"), who[0] == "noble ones", who[0]
        return ", ".join([who[0], *lead] + (["giving weight to " + weight[0]] if weight else [])), True, True
    if not t and weight and not (who or mind):  # cakkhuṃ garuṃ katvā…pe…
        return ", ".join(lead + ["giving weight to " + weight[0]]), True, True
    if not t and mind and not (lead or who or weight):  # upekkhāsahagatena cittena, broken off
        return mind.strip(), True, True
    if not t:  # broken off before the verb
        return (", ".join(lead), True, True) if lead and not (who or weight or mind) else None
    if re.search(" uppajjan?ti$", t) and not (who or mind):  # lust arises
        body = t.rsplit(" ", 1)[0]
        x = body.removesuffix(" tadārammaṇatā")
        items = None if "dhamm" in x else nouns(x, "nom")
        if not items:
            return None
        if weight:
            lead.append("with weight given to " + weight[0])
        st.actor = None
        return ", ".join(lead + [arise(items)]) + (" as registration" if x != body else "") + tail, bool(lead) or len(items) > 1, False
    k, t = t[-1], t.rstrip("¹²")  # aniccato¹…pe…: the verb after …pe… was vipassati; ²: vipassanti
    m = re.fullmatch(r"(.+?)( aniccato(?: dukkhato anattato)?)?", t)  # broken off: cakkhuṃ aniccato…pe…
    o = nouns(m[1], "acc") if (m[2] or who and m[1].split()[-1] in SEEN) and not (having or mind or weight or tail) else None
    if o:
        if who:
            st.one = ONE.get(who[0], "one")
        st.it, st.actor, st.last = "them" if said(o)[1] else "it", None, who[0] if who else st.last or "one"
        if t in ("utuṃ",) and who:
            return f"{who[0]}, relying on {said(o)[0]}", True, True
        again = not who and st.nobles and (k != "²" or st.named != st.sentence)  # a new sentence after the noble ones, or a verb that is left out
        many = who[1] if who else st.many() and k != "¹" and not again
        if not many and not who:
            st.last = st.one
        return (", ".join(lead + [f"{who[0] if who else 'they' if many else st.one} {'see' if many else 'sees'} {apart(said(o)[0]) if m[2] else said(o)[0]}"])
                + (" with insight as impermanent" if m[2] else "") + (", as suffering and as not-self" if m[2] and " " in m[2].strip() else "")), True, True
    if weight and not (lead or who or having or mind or tail) and nouns(t, "nom"):  # taṃ garuṃ katvā rāgo…pe…
        return f"with weight given to {weight[0]}, {said(nouns(t, 'nom'))[0]}", True, True
    o = nouns(t.removesuffix(" tadārammaṇatā"), "nom") if lead and not (who or having or mind or weight or tail) else None
    if o and t not in ("rūpaṃ", "saddaṃ"):  # broken off: taṃ ārabbha rāgo…pe…
        return ", ".join(lead + [said(o)[0]]) + (" as registration" if t.endswith(" tadārammaṇatā") else ""), True, True
    if lead and t in ("rūpaṃ", "saddaṃ"):  # broken off: dibbena cakkhunā rūpaṃ…pe…
        vp = DEED[t + (" passati" if t == "rūpaṃ" else " suṇāti")]
        return ", ".join(lead + [f"they {vp}" if st.many() else f"{st.one} {third(vp)}"]), True, True
    t, pl = singular(t)
    vp = DEED.get(t)
    m = re.fullmatch(r"(.+) (rūpaṃ passati|saddaṃ suṇāti)", t)
    if m and adjective(m[1], "acc"):  # upādinnupādāniyaṃ rūpaṃ passati
        v, x = DEED[m[2]].split(" a ")
        vp = f"{v} {an(dress([adjective(m[1], 'acc')], x))}"
    if not vp:
        k = next((k for k in VERB if t == k or t.endswith(" " + k)), None)
        if not k:
            return None
        o = t[: -len(k)].strip()
        m = re.fullmatch(r"(.+)cittasamaṅgissa cittaṃ", o)
        of = {"nocittasamaṅgissa cittaṃ": "what is not mind", "cittasampayuttasamaṅgissa cittaṃ": "what is associated with mind"}.get(o)
        if not o:
            if not (weight or (having and mind) or (after_comma and st.actor) or (st.last and k[:3] == "ass")):  # sees … with insight, enjoys them
                return None
            obj, st.it = weight or (st.it, st.it)
        elif o == "taṃ":
            obj = st.it
        elif of:  # the word for mind is missing
            obj, st.it = "the mind of one who possesses " + of, "it"
        elif m and m[1] == "sahetukā ceva na ca hetu":
            obj, st.it = f"the mind of one who possesses {an(dress(['sahetuk~IShet'], 'mind'))}", "it"
        elif m and compound(m[1]):
            obj, st.it = f"the mind of one who possesses {an(dress(compound(m[1]), 'mind'))}", "it"
        else:
            items = nouns(o, "acc")
            if not items:
                return None
            obj, many = said(items)
            st.it = "them" if many else "it"
        st.it = "it" if st.it == "this" else st.it
        vp = re.sub("{}(?= (with insight|and delight))", lambda _: apart(obj) + "," * obj.endswith(" results"), VERB[k].replace("{it}", st.it)).replace("{}", obj)
    if mind and " in " in vp:  # it would be read with the wrong verb
        return None
    if tail or (who and who[1] != pl):
        return None
    if who:
        st.one, st.nobles = ONE.get(who[0], "one"), who[0] == "noble ones"
    fresh = st.nobles and (st.fresh or st.named != st.sentence) and t.endswith(" vipassati")  # a new sentence after the noble ones, with nobody named: one sees …, enjoys …
    if pl and not who and (fresh or st.last in (None, "one")):  # … vipassati; … jānanti: the same unnamed person
        pl = False
    person = who[0] if who else "they" if pl else st.one
    same = after_comma and not (who or lead or weight) and st.actor == person
    st.last = person
    st.actor = None if weight else "they" if pl else st.one
    out = ("" if same else person + " ") + (vp if pl else third(vp)) + mind + (f", giving weight to {weight[1]}" if weight else "")
    return ", ".join(lead + [out]), not same, False


# ---------------------------------------------------------------- one clause, whatever its kind


SENSES = {"sota": "the ear", "ghāna": "the nose", "jivhā": "the tongue", "kāya": "the body"}  # sota… ghāna…: the first part of a longer word
BROKEN = {"pubbe suciṇṇāni0": "good deeds done formerly", "vipāko upādānavippayutto eko": "one resultant aggregate dissociated from clinging", "pubbe samudāciṇṇe0": "defilements formerly habitually indulged in", "dvepi kātabbā": "both should be worked out", "bāhiraṃ āhārasamuṭṭhānaṃ utusamuṭṭhānaṃ": "external, produced by nutriment, produced by temperature",
          "bāhiraṃ āhārasamuṭṭhānaṃ utusamuṭṭhānaṃ asaññasattānaṃ": "external, produced by nutriment, produced by temperature, for non-percipient beings",
          "pubbe samudāciṇṇe": "those formerly habitually indulged in",
          "pañcaviññāṇasahagataṃ ajjhattārammaṇaṃ ekaṃ": "one aggregate accompanied by one of the five kinds of sense consciousness that has an internal object",
          "vipassatī": "one sees them with insight",
          "vipassati": "sees with insight", "ahetukaṃ ekaṃ": "one aggregate without roots", "jhānā": "having emerged from jhāna", "pubbe": "good deeds done formerly", "kabaḷīkāro": "edible food",
          "ubhayaṃ ca": "and both", "sahetuko0": "one aggregate with roots", "vipāko appaṭigho": "one resultant aggregate without impact", "vipāko ca ubhayaṃ ca": "a state that is a result, and both",
          "purimā purimā": "each preceding one", "paccayo": "is a condition", "rūpaṃ": "material form", "sabbe mahābhūtā": "all the great elements", "vipāko tadārammaṇatā": "a result as registration",
          "tadārammaṇatā uppajjati": "arises as registration", "ārabbha rāgo": "with it as object, lust"}


WHOLE = {"nooghaṃ": "on a state that is not a flood", "noyogaṃ": "on a state that is not a yoke", "nonīvaraṇaṃ": "on a state that is not a hindrance",  # noganthaṃ nakusalaṃ dhammaṃ paṭicca…pe… nooghaṃ…pe…
         "diṭṭhiṃ paṭicca diṭṭhi na uppajjati": "dependent on a view, a view does not arise",
         "anulomadukatikapaṭṭhānato paṭṭhāya yāva pariyosānā tiṃsamattehi bhāṇavārehi paṭṭhānaṃ":  # the last lines of the book
         "from the conditional relations of the pairs and triads in the positive method up to the end, Conditional Relations has about thirty recitation sections",
         "akusalaṃ ganthaṃ": "on an unwholesome state that is a knot",  # akusalaṃ saññojanaṃ dhammaṃ paṭicca…pe… akusalaṃ ganthaṃ… oghaṃ…
         "cūḷantaraduke lokiyadukasadisaṃ": "the same as the mundane pair in the lesser intermediate pairs",
         "yaṃ vatthuṃ āmasantassa micchattaniyatā khandhā uppajjanti, taṃ vatthu micchattaniyatānaṃ khandhānaṃ ārammaṇapaccayena paccayo":
         "when aggregates fixed in wrongness arise in one who touches on some matter, that matter is an object condition for aggregates fixed in wrongness"}


def tally(t):
    """Akusale tīṇi; Akusalena tīṇiyeva; Kusalaṃ appaṭighena tīṇi; Abyākatāni tīṇi: how many questions a state has"""
    *w, n = t.split()
    if n not in NUMBER or not w:
        return None
    x, many = " ".join(w), False
    for e in ("e", "ena", "āni"):  # Kusalaṃ appaṭighena, Abyākataṃ anupādinnupādāniye
        if w[-1].endswith(e) and w[-1][: -len(e)] in ADJ:
            x, many = " ".join([*w[:-1], w[-1][: -len(e)] + "aṃ"]), e == "āni"
            break
    e = np(x + " dhammaṃ", "acc") if not many else dress([w[-1][:-3]], "states", True)
    return e and f"{NUMBER[n]} for {e}"


def base(s):
    """nahetunaanidassanasappaṭigha, nasāsavaṃ naanidassanasappaṭigha: the state that a word in -mūla or -assa names"""
    if s in ("duka", "Duka"):
        return "a pair of states"
    w = []
    for x in s.split():
        c = compound(x[0].lower() + x[1:]) if x[-1] in "aiu" and x not in ("ca", "ceva") and not x.endswith("āya") else []
        w += [k + ("iṃ" if k in IN_STEM else "uṃ" if k in U_STEM else "aṃ") for k in c] or [x[0].lower() + x[1:] + "ṃ" * (x == "sampayutta")]
    return np(" ".join(w) + " dhammaṃ", "acc") or fail(s)


BASED = r"(?P<x>.+?)mūl(?:aṃ|e|assa|akaṃ|āni)(?P<too>pi)?(?P<as> purimanayen(?:a|eva))? (?P<n>\w+)(?P<q> pañhā)?"


def based(m):
    """nahetunaanidassanasappaṭighamūlepi tīṇiyeva: how many questions start from a state"""
    if m["n"] not in NUMBER or not m["x"]:
        fail(m[0])
    return (f"in the series based on {base(m['x'])}, {'too, ' if m['too'] else ''}{NUMBER[m['n']]}{' questions' if m['q'] else ''}"
            + (f", in {'just ' if m['as'].endswith('eva') else ''}the same way as before" if m["as"] else ""))


def clause(t, st, after_comma=False):
    """(English, does it stand on its own: a comma before it then becomes a semicolon, is it only part of a clause), or None"""
    if t in WHOLE:
        return WHOLE[t], True, False
    if "," in t:  # only these may have a comma inside
        m = re.fullmatch(r"(\w+) ca, (\w+) ca", t)
        if m and place(m[1]) and place(m[2]):
            return f"for {place(m[1])} and for {place(m[2])}", False, False
        for k, e in WHEN.items():
            if t.startswith(k + " "):
                r = clause(t[len(k) + 1:], st)
                return r and (f"{e}, {r[0]}", True, r[2])
        e = conditions(t, st)
        return e and (e, True, "paccayo" not in t)
    m = re.fullmatch(r"(lokiye|lokuttare) (\w+)", t)
    if m and m[2] in NUMBER:
        return f"{NUMBER[m[2]]} for a {ADJ[m[1][:-1]].format('state')}", False, False
    e = combination(t) or counts(t) or (series(t[:-7]) if re.fullmatch(r"\w+mūlakaṃ", t) else None)
    if e:
        return e, re.fullmatch(r"(\w+paccayā )+(?!dhamm)\w+", t) is not None and ":" in e, False
    if all(place(x) for x in t.split()):  # anantare samanantare sahajāte…pe… vigate avigate ekaṃ: gather() puts the number first
        return "for " + ", ".join(place(x) for x in t.split()) + "‡", False, True
    if t in SENSES:
        return SENSES[t], True, True
    if t in LABEL:
        return LABEL[t], False, False
    if t == "vipākābyākataṃ kiriyābyākataṃ":  # broken off before khandhaṃ
        return "resultant indeterminate or functional indeterminate", False, True
    if t in WHEN:
        return WHEN[t], True, False
    for k, e in WHEN.items():
        if t.startswith(k + " "):
            r = clause(t[len(k) + 1:], st)
            return r and (f"{e}, {r[0]}", True, r[2])
    m = re.fullmatch(r"(.+) nirodhā vuṭṭhahantassa (.+)", t)
    if m:
        return clause(f"nirodhā vuṭṭhahantassa {m[1]} {m[2]}", st, after_comma)
    m = re.fullmatch(r"(.+paccayena paccayo) (\w+)", t)  # … paccayo sahajātaṃ, purejātaṃ: the dash is missing
    if m and m[2] in LABEL:
        r = clause(m[1], st, after_comma)
        return r and (f"{r[0]}: {LABEL[m[2]]}", r[1], r[2])
    m = re.fullmatch(r"tīṇi upanissayā (.+paccayena paccayo)", t)
    r = m and conditions(m[1], st)
    if r:
        return f"three strong-supports: {r}", True, False
    m = re.fullmatch(r"(sahajātādhipati) (.+paccayena paccayo)", t)
    r = m and conditions(m[2], st)
    if r:
        return f"{LABEL[m[1]]}: {r}", True, False
    m = re.fullmatch(r"(purejātaṃ|pakatūpanissayo|ārammaṇādhipati) ((?:nīvaraṇasampayutte|sekkhā|cakkhuṃ|parittaṃ saddhaṃ) .+)", t)  # a label without its dash
    r = m and prose(m[2], st, False)
    if r:
        return f"{LABEL[m[1]]}: {r[0]}", True, False
    m = re.fullmatch(r"(purejātaṃ) (cakkhāyatanaṃ .+)", t)  # a label without its dash
    r = m and conditions(m[2], st)
    if r:
        return f"{LABEL[m[1]]}: {r}", True, False
    m = re.fullmatch(r"(\w+vāre) ((?:\w+yā|\w+e) \w+)", t)  # Saṃsaṭṭhavāre hetuyā nava
    if m and counts(m[2]):
        return f"{ref(m[1])}, {counts(m[2])}", False, False
    m = re.fullmatch(r"gaṇitakena (\w+)( pañhā)?", t)  # the three bases counted together
    if m and m[1] in NUMBER:
        return f"{NUMBER[m[1]]}{' questions' if m[2] else ''}, with the combined one", False, False
    m = re.fullmatch(BASED, t) if NOW["neg"] and "paccay" not in t else None
    if m and m["n"] in NUMBER:
        return based(m), True, False
    m = re.fullmatch(r"(.+)assa purimasadisaṃ navapañhaṃ kātabbaṃ", t)
    if m:
        return f"for {base(m[1] + 'a')}, nine questions should be worked out in the same way as before", True, False
    m = re.fullmatch(r"(.+)mūlassa navapañhameva", t)
    if m:
        return f"in the series based on {base(m[1])}, only nine questions", True, False
    e = by_way(t) or ("dhamm" in t and states(t)) or aggregates(t)
    if e:
        return e, True, False
    r = prose(t, st, after_comma)
    if r:
        return r
    e = conditions(t, st)
    if e:  # broken off, but with its own subject: cakkhundriyaṃ cakkhuviññāṇassa…
        return e, "paccayo" in t or re.search(" (is|are) a condition for ", e) is not None, "paccayo" not in t
    m = re.fullmatch(r"purimā purimā (\w+)", t)
    a = m and adjective(m[1], "nom")
    if a in TRIADS:  # purimā purimā sārammaṇā…pe…
        return f"each preceding one {single(TRIADS[a])}", False, True
    items = nouns(t, "acc") or subject(t)  # only part of a clause, broken off by …
    if items:
        st.it = "them" if said(items)[1] else "it"
        return said(items)[0] + ("›" if nouns(t, "acc") else ""), False, True
    if t in COND:  # vipākapaccayā… āhāra…pe… indriya…
        return COND[t], False, True
    if t in BROKEN:
        return BROKEN[t], False, True
    if t.endswith("āya vedanāya") and t + " sampayutt" in ADJ:
        return ADJ[t + " sampayutt"].replace("{} associated ", ""), False, True
    m = re.fullmatch(r"(.+) ca", t)
    if m and state(m[1], "acc"):  # bhāvanāya pahātabbahetukaṃ ca…pe…
        return state(m[1], "acc") + " and", False, True
    a = adjective(t, "acc") or adjective(t, "nom")
    if t.endswith("ā") and a in TRIADS:  # Sahajātā – cittasamuṭṭhānā…pe…
        return dress([a], "those", True), False, True
    if state(t, "acc") or state(t, "nom"):  # broken off before dhammo
        return state(t, "acc") or state(t, "nom"), False, True
    m = re.fullmatch(r"ahetuk(aṃ|ā) (.+)", t)
    b = m and adjective(m[2], "acc" if m[1] == "aṃ" else "nom")
    if b in TRIADS:  # ahetukaṃ nevadassanena nabhāvanāya pahātabbaṃ…pe…
        return "one aggregate without roots " + re.sub("^(?=to be)", "that is ", single(TRIADS[b])), False, True
    if a:
        return ADJ[a].replace("{}", "").strip(), False, True
    if "dhamm" in t or "paccay" in t:
        return None
    e = tally(t)
    if e:
        return e, False, False
    e = np(t + " dhammaṃ", "acc")  # Akusalaṃ nahetuṃ sahetukaṃ…: broken off before dhammaṃ
    return e and (e, False, True)


def marked(t, st, after_comma):
    """a clause that may hold a {variant}, here \x01"""
    m = re.fullmatch(r"(\d+)([^\W\d].*)", t)  # 51anantarūpanissayo, 53asaññasattānaṃ: page numbers
    if m:
        r = marked(m[2], st, after_comma)
        return r
    if "\x01" not in t:
        return clause(t, st, after_comma)
    if t == "\x01":  # an editor's note after a bracket
        return t, False, False
    a, b = (x.strip() for x in t.split("\x01"))
    if a in WHEN:
        r = clause(b, st)
        return r and (f"{WHEN[a]} \x01, {r[0]}", True, r[2])
    if re.fullmatch(r"\w+paccayena paccayo", b):
        r = clause(f"{a} {b}", st, after_comma)
        return r and (r[0] + " \x01", *r[1:])
    w = a.split()
    x = nouns(w[-1], "nom") if w else None
    if x and x[0][0] in ROOTS:  # a list of hindrances: the variant follows its own
        r = clause(f"{a} {b}", st, after_comma)
        return r and (re.sub(rf"({x[0][0]})(?=[ ,])", lambda m: m[1] + " \x01", r[0], count=1), *r[1:])
    if b.startswith("dhammo ") and w:  # the variant stands inside the name of a state: it goes after the name
        x = next((y for y in (nouns(" ".join(w[n:]) + " dhammo", "nom") for n in range(len(w))) if y), None)
        r = clause(f"{a} {b}", st, after_comma)
        k = r[0].find(said(x)[0], r[0].find(", ") if set(w) & set(REL) else 0) + len(said(x)[0]) if r and x else 0
        return (r[0][:k] + " \x01" + r[0][k:], *r[1:]) if k else None
    if b.startswith("dhammaṃ ") and NOW["neg"]:
        x = nouns(a[:1].lower() + a[1:] + " dhammaṃ", "acc")
        r = clause(f"{a} {b}", st, after_comma) if x else None
        return r and (r[0].replace(said(x)[0], said(x)[0] + " \x01", 1), *r[1:])
    x = subject(a[:1].lower() + a[1:]) if a and b else None
    r = clause(f"{a} {b}", st, after_comma) if x else None
    if r and r[0].startswith(said(x)[0] + " ") and np(b, "gen"):  # ākāsānañcāyatanaṃ {…} viññāṇañcāyatanassa
        return (said(x)[0] + " \x01" + r[0][len(said(x)[0]):], *r[1:])
    if b and singular(b) == (b, False) and b not in VERB:
        return None
    r = clause(f"{a} {b}".strip(), st, after_comma)
    return r and (r[0] + " \x01", *r[1:])


# ---------------------------------------------------------------- one line of running text

TOK = re.compile(r"(?P<par>\([^()]*\))|(?P<pe>\s*…[Pp]e…)|(?P<dots>\s*…)|(?P<stop>\s*\.)|(?P<semi>;)|(?P<comma>,)|(?P<dash>\s*– )|(?P<text>[^().…;,–]+)")
_split = "|".join(sorted([*LOC, *(c + "paccay" for c in COND)], key=len, reverse=True))


EVIL = {"adinnaṃ": "ādiyati", "musā": "bhaṇati", "pisuṇaṃ": "bhaṇati", "pharusaṃ": "bhaṇati", "samphaṃ": "palapati", "sandhiṃ": "chindati", "nillopaṃ": "harati",
        "ekāgārikaṃ": "karoti", "paripanthe": "tiṭṭhati", "paradāraṃ": "gacchati", "gāmaghātaṃ": "karoti", "nigamaghātaṃ": "karoti"}  # adinnaṃ…pe… musā…pe…: each has its own verb
THINGS = r"(?:itthindriyaṃ|purisindriyaṃ|jīvitindriyaṃ|āpodhātuṃ|kabaḷīkāraṃ āhāraṃ|utuṃ|senāsanaṃ|bhojanaṃ|kāyikaṃ (?:sukhaṃ|dukkhaṃ))"


PAIR_WORD = r"(?:(?:na(?:na)?)?hetu(?:ṃ|ssa)?|(?:na)?s?araṇ(?:aṃ|o|assa)|(?:na)?(?:a?kusal|abyākat|sanidassanasappaṭigh|anidassana(?:sa|a)ppaṭigh)(?:aṃ|o|assa))"  # what may stand before vipākadhammadhammo


SLIPS = [("ahetu asaṃkiliṭṭhasaṃkilesikaṃ dhammaṃ paṭicca", "ahetuṃ asaṃkiliṭṭhasaṃkilesikaṃ dhammaṃ paṭicca"), ("Hetu paṇītaṃ dhammaṃ paṭicca", "Hetuṃ paṇītaṃ dhammaṃ paṭicca"),
         ("nahetu asakkho", "nahetu asekkho"), ("kamma nava", "kamme nava"), ("avigata nava", "avigate nava"), ("sāsavoca", "sāsavo ca"),
         ("kusalaṃ dhamma paṭicca", "kusalaṃ dhammaṃ paṭicca"), ("uppajjati hetupaccayā nava pañhā", "uppajjati hetupaccayā, nava pañhā"),
         ("nīvaraṇo ca nīvaraṇiyo ca akusalo", "nīvaraṇo ceva nīvaraṇiyo ca akusalo"), (",)", "),"), ("tīṇi, (sabbattha tīṇi) sampayutte", "tīṇi (sabbattha tīṇi), sampayutte"),  # 4-02 to 4-14
         ("vitthārebbaṃ", "vitthāretabbaṃ"), ("nahetudhammo", "nahetu dhammo"), ("…pe. … avigate", "…pe… avigate"), ("…pe.… avigate", "…pe… avigate"), ("āmammaṇe", "ārammaṇe"), ("araṇaṃ ca dhammaṃ…pe… hetupaccayā", "araṇaṃ ca dhammaṃ paṭicca…pe… hetupaccayā"),
         ("Maggādhipati nahetuṃ dhammaṃ", "Maggādhipatiṃ nahetuṃ dhammaṃ"), ("maggādhipatiṃ nahetu dhammo", "maggādhipati nahetu dhammo"),  # 4-15 to 4-21
         ("hetu no parāmāso", "hetu noparāmāso"), ("Saññojanavippayutto nasaññojaniyaṃ ca", "Saññojanavippayuttaṃ nasaññojaniyaṃ ca"), ("paṭicca nanahetuṃ nakusalo", "paṭicca nanahetu nakusalo"),
         ("nanevaācayagāmiṃ nāpacayagāmiṃ", "nanevācayagāmināpacayagāmiṃ"), ("Naapaccay", "Naappaccay"), ("nanevāsekkhanāsekkh", "nanevasekkhanāsekkh"), ("Hetuyā. Nava (", "Hetuyā nava ("),
         ("naupādādhammaṃ", "naupādā dhammaṃ"), ("kusalākusalaṃ nahetuṃ", "kusaloakusalaṃ nahetuṃ"),  # 5-01 to 5-08
         ("nanahetu dhammo ca uppajjati", "nanahetu ca dhammo uppajjati"), ("nanoanāsavo", "naanāsavo"), ("naanupann", "naanuppann"), ("nakenaci naviññeyy", "nanakenaci viññeyy"),
         ("… tīṇi hetuyā cha", "… tīṇi; hetuyā cha"), ("Abyākato ekaṃ", "Abyākate ekaṃ"),
         ("nakusalassa nasanidassanassa…", "nakusalassa nasanidassanassa dhammassa…"), ("Abyākataṃ… tīṇi. Hetuyā", "Abyākataṃ dhammaṃ… tīṇi. Hetuyā"),  # 5-09 to 5-14
         ("dve khandhā nakusalaṃ dhammaṃ", "dve khandhā; nakusalaṃ dhammaṃ"), ("Nakenaci naviññeyy", "Nanakenaci viññeyy"),
         ("sāsavo ceva noāsavo ca", "sāsavo ceva no ca āsavo"), ("lokiyo anidassanasappaṭigho…", "lokiyo anidassanasappaṭigho dhammo…")]  # 5-15 to 5-20


def smooth(t):
    """words joined, split or misspelt by the edition, so that one form reaches the tables"""
    t = re.sub(" +…", "…", t)
    t = t.replace("pubbe samudāciṇṇe kilese…", "pubbe samudāciṇṇe…").replace("cittasamuṭṭhānānañca rūpaṃ", "cittasamuṭṭhānañca rūpaṃ")
    t = t.replace("vicikicchā uddhaccaṃ domanassaṃ uppajjati", "vicikicchā ca uddhaccaṃ ca domanassaṃ ca uppajjanti")
    t = t.replace("rūpaṃ, kāmupādānaṃ…", "rūpaṃ; kāmupādānaṃ paṭicca…").replace("pacchimānaṃ upādānānaṃ khandhānaṃ", "pacchimānaṃ ISupādānānaṃ khandhānaṃ")
    t = t.replace("paññāya upādāna", "paññāya, upādāna").replace("dānaṃ…pe… sīlaṃ…pe… jhānā vuṭṭhahitvā", "dānaṃ datvā…pe… sīlaṃ samādiyitvā…pe… jhānā vuṭṭhahitvā")
    t = re.sub(r"\bdiṭṭhi(?= (?:thinaṃ|uddhaccaṃ|ahirikaṃ))", "diṭṭhikileso", t)
    t = re.sub(r"cittasamuṭṭhān(?:aṃ(?=\.)|añca(?=…))", lambda m: "cittasamuṭṭhānaṃ rūpaṃ" if m[0][-1] == "ṃ" else "cittasamuṭṭhānañca rūpaṃ", t)
    t = re.sub(r"\bvatthuṃ (na(?:dassanena|bhāvanāya) pahātabb(?:ahetuk)?e khandhe)(?= aniccato| garuṃ katvā| assādeti| ārabbha)", r"vatthuṃ ca \1 ca", t)
    t = re.sub(r"(ariyā (?:[^.…;]* )?pahīne kilese)(?=…pe… (?:cakkhuṃ|vikkhambhite…))", r"\1 paccavekkhanti", t).replace("vikkhambhite…", "vikkhambhite kilese paccavekkhanti…")
    t = t.replace("samāpattiṃ uppādeti dassanena", "samāpattiṃ uppādeti; dassanena").replace("samāpattiṃ uppādeti mānaṃ", "samāpattiṃ uppādeti, mānaṃ")
    t = t.replace("dibbena…", "dibbena cakkhunā…").replace("uddhacca…", "uddhaccaṃ…").replace("thapaṭisambhid", "thappaṭisambhid").replace("mmapaṭisambhid", "mmappaṭisambhid").replace("ruttipaṭisambhid", "ruttippaṭisambhid")
    t = re.sub(r"(cittena dānaṃ)(…pe… sīlaṃ)(…pe… uposathakammaṃ)(?=…pe… (?:\(|\w+ cittena taṃ))", r"\1 datvā\2 samādiyitvā\3 katvā", t)
    t = re.sub(r"(uposathakammaṃ)(…pe… \w+ cittena) paccavekkhati", r"\1 katvā\2 taṃ paccavekkhati", t)
    t = re.sub(r"(mohassa(?: ca)?, )diṭṭhiyā(?=, thinassa)", r"\1diṭṭhikilesassa", t)
    t = re.sub(r"\b(uppajjan?ti|paccavekkhanti), (?=cakkhuṃ…)", r"\1; ", t)
    t = re.sub(r"\b(karoti|bhindati|uppādeti|gaṇhāti|jappeti), (?=(?:\w+ )?(?:saddhā|rāgo)…)", r"\1; ", t)
    t = re.sub(r"\b(paññ)(aṃ|ā), (na(?:dassanena|bhāvanāya) pahātabb\w+ rāg)(aṃ|o)(?=…)", r"\1\2 ca \3\4 ca", t)
    t = re.sub(r"dānaṃ(?: datvā)?…pe… sīlaṃ…pe… (?=jhānaṃ…)", "dānaṃ datvā…pe… sīlaṃ samādiyitvā…pe… ", t).replace("pubbe suciṇṇāni…pe… cakkhuṃ…", "pubbe suciṇṇāni0…pe… cakkhuṃ…")
    t = t.replace("pahātabbassa, rāgassa", "pahātabbassa rāgassa").replace("vatthuṃ, araṇe khandhe", "vatthuṃ araṇe khandhe")
    t = re.sub(r"paññāya (?=(?:na(?:dassanena|bhāvanāya) pahātabb\w+ )?rāgassa)", "paññāya, ", t)
    t = re.sub(r"(vitakko|pīti|upekkhā|sukhaṃ), (?=ekaṃ mahābhūtaṃ…)", r"\1; ", t)
    t = re.sub(r"dhipati, (?=vipākaṃ \w+ ekaṃ khandhaṃ…)", "dhipati; ", t)
    t = t.replace("cakkhussa…pe… dibbāya sotadhātuyā…", "cakkhussa…pe… sotadhātuyā0…").replace("parikammaṃ…pe… dibbāya sotadhātuyā…", "parikammaṃ…pe… sotadhātuyā0…")
    t = t.replace("paccayo; viññāṇañcāyatanassa…pe… ākiñcaññāyatanassa…", "paccayo; viññāṇañcāyatanassa parikammaṃ…pe… ākiñcaññāyatanassa parikammaṃ…")
    t = re.sub(r"(upanissāya \w+ jhānaṃ)(?=…pe… abhiññaṃ)", r"\1 uppādeti", t)
    t = t.replace("paccavekkhanti; pahīne kilese…pe… vikkhambhite kilese…", "paccavekkhanti; pahīne kilese paccavekkhanti…pe… vikkhambhite kilese paccavekkhanti…")
    t = re.sub(r"(paccavekkhanti, pubbe samudāciṇṇe)(?=…)", r"\1 kilese jānanti", t)
    t = t.replace("diṭṭhi uppajjati appītike", "diṭṭhi uppajjati; appītike").replace("upapatticittassa sukhasahagataṃ bhavaṅga", "upapatticittassa; sukhasahagataṃ bhavaṅga")
    t = t.replace("sukhasahagatāya… saddhāya", "sukhasahagatāya0… saddhāya").replace("abhinandati taṃ garuṃ", "abhinandati, taṃ garuṃ")
    t = re.sub(r"(upanissāya dānaṃ)(…pe… sīlaṃ)(?=…pe… uposathakammaṃ karoti)", r"\1 deti\2 samādiyati", t)
    t = re.sub(r"senāsanaṃ (pītiṃ|vitakkaṃ|sukhaṃ|upekkhaṃ)(?= upanissāya)", r"senāsanaṃ ca \1 ca", t)
    if "nasukhasahagat" in t:
        t = re.sub(r"(?<!ikaṃ )(?<!ikassa )(?<!ikañca )\bsukh(aṃ|assa|añca)(?![\wāīūṃṭḍṇñṅḷ])", r"sukhaṃsukh\1", t)
    t = t.replace("rūpāvacarādhipati vipākaṃ, rūpāvacaraṃ", "rūpāvacarādhipati, vipākaṃ rūpāvacaraṃ").replace("paccayo; dānaṃ…pe… sīlaṃ…", "paccayo; dānaṃ datvā…pe… sīlaṃ samādiyitvā…")
    t = t.replace("paccavekkhati viññāṇañcāyatanaṃ…", "paccavekkhati; viññāṇañcāyatanaṃ…").replace("appītikā jhānā…", "appītikā jhānā vuṭṭhahitvā…").replace("…pe… maggā…", "…pe… maggā vuṭṭhahitvā…")
    t = re.sub(r"\b(" + "|".join(EVIL) + ")(?=…)", lambda m: f"{m[1]} {EVIL[m[1]]}", t)
    t = re.sub(rf"({THINGS}(?:, {THINGS})+)(?= (?:upanissāya|aniccato|garuṃ katvā))", lambda m: m[1].replace(", ", " ca ") + " ca", t, flags=re.I)
    t = t.replace("; utu, senāsanaṃ saddhāya", "; utu ca senāsanaṃ ca saddhāya").replace("rasāyatanaṃ āpodhātu itth", "rasāyatanaṃ, āpodhātu, itth")
    t = re.sub(r"(rūpaṃ|rūpānaṃ), (kaṭattārūp(?:aṃ|ānaṃ)), upādārūp", r"\1 \2 upādārūp", t)
    t = re.sub(r"(?<=kaṭattārūp)(aṃ|ānaṃ), (?=upādārūp)", r"\1 ", t)
    t = re.sub(r"\b(kāyikaṃ sukhaṃ), (kāyikaṃ dukkhaṃ),? (?=\w+ saddhāya…)", r"\1 ca \2 ca ", t)
    t = re.sub(r"(maggaṃ garuṃ katvā)…pe… phalaṃ(?=…pe… \w+ khandhe garuṃ katvā assādeti)", r"\1 paccavekkhanti…pe… phalaṃ garuṃ katvā paccavekkhanti", t)
    t = re.sub(r"(\w+cittasamaṅgissa cittaṃ jānāti), (?=ākāsānañcāyatanaṃ )", r"\1; ", t)
    t = re.sub(r", (?=dve (khandhe|mahābhūte)…)", "; ", t)
    t = re.sub(r"(khandhā|vatthu|rūpaṃ), (?=ekaṃ mahābhūtaṃ…)", r"\1; ", t)
    t = re.sub(r"(paccavekkhanti, phalaṃ(?: garuṃ katvā)?)(?=…)", r"\1 paccavekkhanti", t)
    t = t.replace("uppādeti, maggaṃ…pe… samāpattiṃ…", "uppādeti, maggaṃ…pe… samāpattiṃ uppādeti…").replace("gaṇhāti; sīlaṃ…pe… saṅghaṃ", "gaṇhāti; sīlaṃ upanissāya…pe… saṅghaṃ")
    t = re.sub(r"\bimassa (\S+assa) ca (\S+assa) ca kāyassa", r"\1 ca \2 ca imakāyassa", t) if "purejātassa imassa" not in t else re.sub(
        r"(?<!purejātassa )\bimassa (\S+assa) ca (\S+assa) ca kāyassa", r"\1 ca \2 ca imakāyassa", t)
    t = t.replace("āpodhātu itthindriyaṃ…", "āpodhātu, itthindriyaṃ…")
    t = re.sub(r"(?i)\b(sīlabbataparāmās|idaṃsaccābhinives)(?:o|aṃ|assa) (?=kāyaganth)", r"\1a", t)
    t = t.replace("yāva. Nahetū", "yāva nahetū").replace("hetu ceva sahetukādhipati", "hetu ceva sahetuko ca adhipati")
    t = t.replace("datvā, sīlaṃ…", "datvā sīlaṃ…").replace("uppajjati, pubbe suciṇṇāni…", "uppajjati; pubbe suciṇṇāni…")
    t = t.replace("uppajjanti, sīlaṃ…pe… uposathakammaṃ…", "uppajjanti; sīlaṃ samādiyitvā…pe… uposathakammaṃ katvā…")
    t = re.sub(r"(– )dānaṃ(?=…pe…)", r"\1dānaṃ datvā", t)  # dānaṃ…pe… sīlaṃ…pe… uposathakammaṃ katvā: each has its own verb
    t = re.sub(r"(datvā(?:…pe…)? sīlaṃ)(?=…pe… uposathakammaṃ)", r"\1 samādiyitvā", t)
    t = re.sub(r"(samādiyitvā…pe… uposathakammaṃ)(?= ?…pe…)", r"\1 katvā", t)
    t = t.replace("patthayamāno dānaṃ…pe… sīlaṃ…pe… uposathakammaṃ karoti", "patthayamāno dānaṃ deti…pe… sīlaṃ samādiyati…pe… uposathakammaṃ karoti")
    t = t.replace("ariyā maggā…pe… phalaṃ…pe… nibbānaṃ garuṃ…pe…", "ariyā maggā vuṭṭhahitvā…pe… phalaṃ…pe… nibbānaṃ garuṃ katvā…pe…")
    t = t.replace("ariyā maggaṃ…pe… phalaṃ…", "ariyā maggaṃ paccavekkhanti…pe… phalaṃ…").replace("paccavekkhanti; vikkhambhite…", "paccavekkhanti; vikkhambhite kilese…")
    t = t.replace("maggaṃ…pe… phalaṃ…pe… nibbānaṃ garuṃ katvā paccavekkhanti",
                  "maggaṃ garuṃ katvā paccavekkhanti…pe… phalaṃ garuṃ katvā paccavekkhanti…pe… nibbānaṃ garuṃ katvā paccavekkhanti")
    if "katvā taṃ assādeti" in t:
        t = t.replace("jhānā vuṭṭhahitvā jhānaṃ…", "jhānā vuṭṭhahitvā jhānaṃ assādeti…")
    t = re.sub(r"\b(jhānā vuṭṭhahitvā jhānaṃ)(?=…pe… ariyā )", r"\1 garuṃ katvā paccavekkhati" if "adhipatipaccayena" in t else r"\1 paccavekkhati", t)
    t = re.sub(r"\b(jhānā vuṭṭhahitvā jhānaṃ)(?=…pe… cakkhuṃ…pe… vatthuṃ [^…]*assādeti)", r"\1 garuṃ katvā assādeti" if "adhipatipaccayena" in t else r"\1 assādeti", t)
    t = re.sub(r"(pahīne kilese)(?=…pe… vikkhambhite kilese paccavekkhanti)", r"\1 paccavekkhanti", t)
    t = re.sub(r"\b(datvā sīlaṃ)(?=…pe… tīṇi)", r"\1 samādiyitvā", t)
    t = re.sub(r"(\w+)(?:o|ā) ceva no ca (saññojan|ganth|nīvaraṇ|parāmās|upādān|kiles)ādhipati", r"\1o ceva no ca \2o adhipati", t)
    if "nibbānaṃ…pe… nibbānaṃ gotrabhussa" in t:
        t = t.replace("ariyā maggā…pe…", "ariyā maggā vuṭṭhahitvā…pe…")
        t = t.replace("ariyā maggā vuṭṭhahitvā maggaṃ…pe…", f"ariyā maggā vuṭṭhahitvā maggaṃ {'garuṃ katvā ' if 'adhipatipaccayena' in t else ''}paccavekkhanti…pe…")
    t = re.sub(r"(?<!pacchimānaṃ )\bpacchimānaṃ(?=…)", "pacchimānaṃ pacchimānaṃ", t)
    t = t.replace("ahetukaparāmāsavippayuttā", "ahetukā parāmāsavippayuttā").replace("parāmāsampayutt", "parāmāsasampayutt")
    t = t.replace("diṭṭhigatavippayuttaṃ lobhasahagataṃ", "diṭṭhigatavippayuttalobhasahagataṃ").replace("diṭṭhigatavippayuttalobhassa", "diṭṭhigatavippayuttassa lobhassa").replace("senāsanaṃ mohaṃ upanissāya", "senāsanaṃ ca mohaṃ ca upanissāya").replace("senāsanaṃ moho rāgassa", "senāsanaṃ ca moho ca rāgassa")
    t = re.sub(r"\bvatthuṃ ((?:\w+e ceva no ca )?\w+e khandhe)(?= aniccato| garuṃ katvā| assādeti| ārabbha)", r"vatthuṃ ca \1 ca", t)
    t = t.replace("rūpaṃ, bhavāsavaṃ (cakkaṃ", "rūpaṃ; bhavāsavaṃ paṭicca (cakkaṃ")
    t = t.replace("tayo khandhā cittasamuṭṭhānaṃ rūpaṃ…", "tayo khandhā cittasamuṭṭhānaṃ ca rūpaṃ…").replace("khandhā diṭṭhāsavo avijjāsavo…", "khandhā diṭṭhāsavo avijjāsavo ca…")
    t = t.replace("sāsavaṃ ceva no ca āsavānaṃ", "sāsavānaṃ ceva no ca āsavānaṃ").replace("sāsavañceva no ca āsavānaṃ", "sāsavānañceva no ca āsavānaṃ").replace("āsaññasatt", "asaññasatt")
    t = re.sub(r"\bsappaṭighānaṃ ca appaṭighānaṃ ca(?=…)|\bsappaṭighānañca appaṭighānañca(?=…)", "sappaṭighānaṃ0 ca appaṭighānaṃ0 ca", t)
    t = re.sub(r"\bādhipatiyā\b", "adhipatiyā", t)
    t = re.sub(r"((?:[Pp]ahīne|vikkhambhite) kilese)(?=…pe… (?:vikkhambhite kilese…pe… )?pubbe(?: samudāciṇṇe)?(?:…| kilese jānanti))", r"\1 paccavekkhanti", t)  # each has its own verb
    t = re.sub(r"(kilese paccavekkhanti…pe… pubbe)(?: samudāciṇṇe)?(?=…)", r"\1 samudāciṇṇe kilese jānanti", t)
    t = re.sub(r"jānanti, cakkhuṃ…pe… vatthuṃ(?:,|…)? (?=sappaccaye khandhe)", "jānanti; cakkhuṃ…pe… vatthuṃ… ", t)
    t = re.sub(r"jānanti, cakkhuṃ…pe… vatthuṃ, (nahetū khandhe)(?= aniccato)", r"jānanti; cakkhuṃ…pe… vatthuṃ ca \1 ca", t)
    t = re.sub(r"\b(?![Pp]añca\b)(\w+)ñc(a|eva)\b", r"\1ṃ c\2", t)
    if "pahātabbahetuk" in t:  # 2-04: a name broken off inside is this triad's, not the one of 2-03
        t = re.sub(r"\b(nevadassanena|dassanena|bhāvanāya|nabhāvanāya)(?=…)", lambda m: m[1] + (" nabhāvanāya" if m[1][:4] == "neva" else "") + " pahātabbahetuko", t)
    t = re.sub(" +…", "…", t).replace("vippass", "vipass").replace("aniccato…pe… vipassati…pe… taṃ", "aniccato…pe… vipassatī…pe… taṃ")
    t = t.replace("aniccato…pe… vipassati…pe… dibbena", "aniccato¹…pe… vipassatī…pe… dibbena").replace("bhindati, saddhā…", "bhindati; saddhā…")
    t = re.sub(r"(khandhe(?: ca)? garuṃ katvā) taṃ (?=assādeti)", r"\1 ", t)
    t = re.sub(r"(deti…pe… sīlaṃ)(?=…pe… uposathakammaṃ)", r"\1 samādiyati", t)
    t = t.replace("vipassati, dibbena", "vipassati; dibbena")
    t = re.sub(r"jānanti, (?=cakkhuṃ…)", "jānanti; ", t)
    t = re.sub(r"aniccato(?=…pe… domanassaṃ uppajjati)", "aniccato¹", t)
    t = re.sub(r"(kilese paccavekkhanti(?:,|…pe…) pubbe)(?=…)", r"\1 samudāciṇṇe kilese jānanti", t)
    t = re.sub(r"(uppajjan?ti), (?=pubbe)", r"\1; ", t).replace("samāpattiṃ uppādeti, sīlaṃ…", "samāpattiṃ uppādeti; sīlaṃ…")
    if "maggā vuṭṭhahitvā maggaṃ garuṃ katvā…" in t:
        t = re.sub(r"\b((?:maggaṃ|phalaṃ|nibbānaṃ) garuṃ katvā)(?=…)", r"\1 paccavekkhanti", t)
    t = t.replace("maggā vuṭṭhahitvā maggaṃ garuṃ katvā…pe… phalaṃ…", "maggā vuṭṭhahitvā maggaṃ garuṃ katvā paccavekkhanti…pe… phalaṃ…")
    t = t.replace("datvā…pe… sīlaṃ…pe… pubbe", "datvā…pe… sīlaṃ samādiyitvā…pe… pubbe").replace("senāsanaṃ, saddhāya", "senāsanaṃ saddhāya")
    t = t.replace("…pe… paññaṃ, kāyikaṃ sukhaṃ…", "…pe… paññaṃ ca kāyikaṃ sukhaṃ ca…")
    t = t.replace("upanissayapaccayena paccayo; domanassasahagatānaṃ khandhānaṃ paṭighassa", "upanissayapaccayena paccayo; te0 domanassasahagatānaṃ khandhānaṃ paṭighassa")
    t = re.sub(r",? (?=dve (?:khandhe|mahābhūte) ca…)", lambda m: "; " if m[0][0] == "," else " ", t)
    t = re.sub(r"cittaṃ, (?=ekaṃ mahābhūtaṃ…)", "cittaṃ; ", t)
    t = t.replace("ahetukā nocitte khandhā vicikicchā", "ahetukā nocittā khandhā, vicikicchā").replace("cetasiko khandhe", "cetasike khandhe")
    t = t.replace("uppajanti", "uppajjanti").replace("citaṃ ca", "cittaṃ ca").replace("eka khandhaṃ", "ekaṃ khandhaṃ").replace("sahabhu ", "sahabhū ")
    t = t.replace("cittānuparivattiṃ cittasamuṭṭhānaṃ ca rūpaṃ", "cittānuparivatti cittasamuṭṭhānaṃ ca rūpaṃ")
    t = re.sub(r"(?<=mahābhūtā )kaṭattā ca rūpaṃ upādārūpaṃ", "ca upādākaṭattārūpaṃ0", t).replace("dhammaṃ ca noupādā dhammaṃ ca dhammaṃ", "ca noupādā ca dhammaṃ")
    t = t.replace("cittasaṃsaṭṭhā sampayuttakā", "cittaṃ saṃsaṭṭhā sampayuttakā").replace("bhindati, cakkhusampadā", "bhindati; cakkhusampadā")
    t = re.sub(r"(aniccato…pe… )vipassati(?=…pe… domanassaṃ)", r"\1vipassatī", t).replace("vipassati, taṃ ārabbha", "vipassati; taṃ ārabbha").replace(") pubbe samudāciṇṇe…", ") pubbe samudāciṇṇe0…")
    t = re.sub("[)], (?=[a-zāīūṃṭḍṇñṅḷ]+ khandhe aniccato)", "); ", t)
    t = t.replace("paccayo, dve khandhā ca…", "paccayo; dve khandhā ca…").replace("jānanti, rūpe…", "jānanti; rūpe…")
    t = t.replace("namaggapaccayā pañca…", "namaggapaccayā, pañca…").replace("kāyaviññāṇassa rūpajīvitindriyaṃ", "kāyaviññāṇassa; rūpajīvitindriyaṃ").replace("No upādā", "Noupādā")
    t = t.replace("maggaṃ garuṃ…pe… phalaṃ garuṃ…", "maggaṃ garuṃ katvā paccavekkhanti…pe… phalaṃ garuṃ katvā paccavekkhanti…").replace("anantarūpanissayo pakatūpanissayo…", "anantarūpanissayo, pakatūpanissayo…")
    t = t.replace("maggā vuṭṭhahitvā maggaṃ…pe… phalaṃ…pe… nibbānaṃ paccavekkhanti", "maggā vuṭṭhahitvā maggaṃ paccavekkhanti…pe… phalaṃ…pe… nibbānaṃ paccavekkhanti")
    t = t.replace("cittaṃ ca vatthuṃ ca nocittānaṃ", "cittaṃ ca vatthu ca nocittānaṃ")
    t = t.replace("senāsanaṃ cittaṃ citta", "senāsanaṃ ca cittaṃ ca citta")
    t = t.replace("vodānassa. Maggassa", "vodānassa, maggassa").replace("paccavekkhanti, nibbānaṃ gotrabhussa", "paccavekkhanti; nibbānaṃ gotrabhussa")
    t = re.sub(r"ariyā maggā(?=…)", "ariyā maggā vuṭṭhahitvā", t)
    t = re.sub(r"senāsanaṃ cittaṃ (?=upanissāya|saddhāya)", "senāsanaṃ ca cittaṃ ca ", t).replace("patthanaṃ kāyikaṃ sukhaṃ…", "patthanaṃ ca kāyikaṃ sukhaṃ ca…")
    t = re.sub(r"\b(kāyaṃ),? ((?:(?:an)?upādinne )?rūpe)(?=…)", r"\1 ca \2 ca", t)
    t = re.sub(r"\b(phoṭṭhabbe|rase) ((?:\w+ khandhe|vatthuṃ))(?= (?:aniccato|garuṃ))", r"\1 ca \2 ca", t)
    t = re.sub(r"\b(bāhir)(aṃ|e) (āhārasamuṭṭhān(?:aṃ|e) )?utusamuṭṭhān(?:aṃ|e) (asaññasattānaṃ )?(?=ekaṃ mahābhūtaṃ|mahābhūte)",
               lambda m: f"{m[1]}{'āhār' if m[3] else ''}otuj{'āsaññ' if m[4] else ''}{m[2]} ", t)
    t = re.sub(r"imassa (upādā|noupādā) kāyassa ca (upādā|noupādā) kāyassa ca", r"imassa \1 ca \2 ca kāyassa", t)
    t = re.sub(r"purejātassa imassa (\w+ussa|(?:no)?upādā) kāyassa", r"purejātaimassa \1 imakāyassa", t)
    t = re.sub(r"purejātassa imassa (\w+ussa|upādā) ca (\w+ussa|noupādā) ca kāyassa", r"\1 ca purejātaimassa \2 ca imakāyassa", t)
    t = re.sub(r"\bimassa (\w+ussa|(?:no)?upādā) kāyassa", r"\1 imakāyassa", t)
    t = re.sub(r"\bimassa (\w+ussa|upādā) ca (\w+ussa|noupādā) ca kāyassa", r"\1 ca \2 ca imakāyassa", t)
    t = re.sub(r"\b((?:an)?uppann)aṃ(?= \w*samāpatti)", r"\1xaṃ", t)  # an attainment that has arisen; elsewhere "arisen"
    t = re.sub(r"(?:(?<=paccavekkhati, )|(?<=katvā…pe… ))((?:(?:dibbaṃ sotadhātuṃ|\w+ñāṇaṃ)…(?:pe…)? )+)(?=(?:\w+ \w+ )khandhe |ariyā )",  # each knowledge has the verb of the one before it
               lambda m: m[1].replace("ṃ…", "ṃ garuṃ katvā…" if m.string[:m.start()][-3:] == "e… " else "ṃ paccavekkhati…"), t)
    t = re.sub(r"\bajjhattaṃ (?=\w+viññāṇassa)", "ajjhattassa ", t)
    t = re.sub(r"\b([Pp])aro ((?:bahiddhā|ajjhattaṃ) (?:saddhaṃ|cakkhuṃ|sīlaṃ)…pe… (?:[^.…–]+(?:…pe…|…) )*)(?=(?:[^.…–]* )?(?:aniccato|garuṃ katvā|upanissāya))",  # his verb comes last
               r"\2paro ", t)
    t = re.sub(r"\bariyā maggā vuṭṭhahitvā (maggaṃ… )(?=phalaṃ garuṃ katvā)", r"\1ariyā maggā vuṭṭhahitvā ", t)
    t = re.sub(r"\b(phoṭṭhabbe|kabaḷīkāraṃ āhāraṃ)… (?=aniccato|garuṃ katvā)", r"\g<1>0 ", t)
    t = t.replace("phoṭṭhabbasampadaṃ…patthayamāno", "phoṭṭhabbasampadaṃ0 patthayamāno")
    t = re.sub(r"\b(anicc|dukkh|anatt)ānupassan(ā|āya), dukkhānupassan(ā|āya), anattānupassan(ā|āya)\b,?", r"tividhānupassan\2", t)
    t = re.sub(r"((?:(?:\w*nidassana\w+|(?:sanidassan|anidassan|sappaṭigh|appaṭigh)a?)(?:ṃ|ānaṃ)(?: ca)? )+)(cittasamuṭṭhān\w+ (?:ca )?rūp\w+(?: kaṭat?tārūp\w+)?|kaṭattārūp\w+) upādārūp(aṃ|ānaṃ)", r"\2 \1asupādārūp\3", t)
    t = re.sub(r"(?<!purejātassa )\bimassa (\S+assa) kāyassa", r"\1 imakāyassa", t)
    t = re.sub(r"(hoṭṭhabbāyatanaṃ|āpodhātuṃ|āpodhātuṃ ca) paṭicca (?=itthindriyaṃ|cakkhāyatanaṃ…|āpodhātu,|rūpāyatanaṃ,? (?:āpo|cakkh|itth))", r"\1 paṭiccā ", t, flags=re.I)
    t = re.sub(r"aniccato…pe… vipass(ati|anti)(,?)(?= (sotaṃ…|maggo |cetopariyañāṇena |assād)?)",  # English has its verb before "as impermanent" already
               lambda m: f"aniccato{'¹' if m[1] == 'ati' else '²'}…pe…" + (";" if m[3] and m[2] and m[3][:3] != "ass" else "," if m[3] and m[3][:3] == "ass" else m[2]), t)
    t = re.sub(r"aniccato…pe… vipass(ati|anti)\b", lambda m: f"aniccato{'¹' if m[1] == 'ati' else '²'}…pe…", t)
    if re.search("[Ss]ekkho dhammo|[Ss]ekkhassa dhammassa", t):  # 2-06: the learner attainment, not a learner's
        t = t.replace("sekkhāya phalasamāpattiyā", "sekkhassa phalasamāpattiyā")
    t = re.sub(r"(aniccato…pe…) vipass(?:ati|anti)\b(?= assād)", r"\1,", t)  # English has its verb before "as impermanent" already
    t = re.sub(r"(aniccato…pe…) vipass(?:ati|anti)\b", r"\1", t)
    t = re.sub(r"(?<=deti)(, sīlaṃ(?=…pe…)|\. Sīlaṃ(?=…pe… uposath))", r"\1 samādiyati", t)  # dānaṃ deti, sīlaṃ…pe… uposathakammaṃ…pe…: each has its own verb
    t = re.sub(r"(\. Cittasamuṭṭhānaṃ rūpaṃ), (?=khandhe (?:ca mohaṃ ca )?vippayuttapaccayā)", r"\1 ", t)
    t = re.sub(r"(\bjhānaṃ…pe… vipassanaṃ…pe… abhiññaṃ…pe… samāpattiṃ)(?=…)", r"\1 uppādeti", t)
    t = re.sub(r"(uposathakammaṃ… vipassanaṃ)(?=…)", r"\1 uppādeti", t)
    t = t.replace("samādiyitvā uposathakammaṃ…pe… paccavekkhati", "samādiyitvā uposathakammaṃ katvā…pe… taṃ paccavekkhati")
    t = re.sub(r"\buposath(?:akamm)?aṃ(?=…)", "uposathakammaṃ karoti", t)
    t = re.sub(r"(?<=paccayena )paccaya\b", "paccayo", t)
    t = re.sub(r"\b((?:magga|aññamañña)paccay)a(?=…)", r"\1ā", t)
    t = t.replace("nigamaghātaṃ karoti, aniyatā saddhā", "nigamaghātaṃ karoti; aniyatā saddhā")
    t = re.sub(r"\b(\w+ṃ), (\w+ṃ \w+ṃ) upanissāya", r"\1 ca \2 ca upanissāya", t)  # mohaṃ, dukkhasahagataṃ kāyaviññāṇaṃ upanissāya
    t = re.sub(r",(?=\.|…)", "", t)
    t = re.sub(r"purejātassa imassa (\S+assa)( ca)? kāyassa", r"purejātaimassa \1\2 imakāyassa", t)
    t = re.sub(r"purejātassa imassa (\S+assa) ca (\S+assa) ca kāyassa", r"\1 ca purejātaimassa \2 ca imakāyassa", t)
    t = t.replace("avigatanti dve hetu-", "avigatanti dve. Hetu-")  # a lost full stop
    t = re.sub(rf"(?i)\b(na|no) (?=(?:{_split}))", r"\1", t)
    for a, b in (("aññamañña-paccayā", "aññamaññapaccayā"), ("adhipati paccayena", "adhipatipaccayena"),
                 ("Nadhipatipaccayā", "Naadhipatipaccayā"), ("dve khandha nissāya", "dve khandhe nissāya"),
                 ("ahetukavipākābyākatā", "ahetukā vipākābyākatā"), ("vipākābyākatā, kiriyābyākatā", "vipākābyākatā kiriyābyākatā"),
                 ("assādeti, abhinandati", "assādeti abhinandati"),
                 ("assādenti abhinandati", "assādenti abhinandanti"), ("dhamma-dhammo", "dhammadhammo"), ("asaṅkiliṭṭhasaṃkilisik", "asaṃkiliṭṭhasaṃkilesik"),
                 ("vatthuṃ asaṃkiliṭṭhasaṃkilesike khandhe", "vatthuṃ ca asaṃkiliṭṭhasaṃkilesike khandhe ca"), ("tayokhandhā", "tayo khandhā"), ("pakatūnissayo", "pakatūpanissayo"),
                 ("anupādinnupādāniyaṃ khandhānaṃ", "anupādinnupādāniyānaṃ khandhānaṃ"), ("vatthuṃ khandhā", "vatthuṃ paṭicca khandhā"), ("saṅghabhedakakamm", "saṅghabhedakamm"), ("sappayuttakānaṃ", "sampayuttakānaṃ"),
                 ("paṭisandhikhaṇe", "paṭisandhikkhaṇe"), ("cittasamuṭṭhānaṃ ca rūpānaṃ", "cittasamuṭṭhānānaṃ ca rūpānaṃ"),
                 ("vitthāratabb", "vitthāretabb"), ("nahetupaccayā ahetukaṃ", "nahetupaccayā; ahetukaṃ"),
                 ("āyikaṃ sukhaṃ kāyikaṃ dukkhaṃ", "āyikaṃ sukhaṃ ca kāyikaṃ dukkhaṃ ca"), ("katvā, taṃ", "katvā taṃ"),
               
                 ("datvā, sīlaṃ samādiyitvā, uposathakammaṃ", "datvā sīlaṃ samādiyitvā uposathakammaṃ"),
                 ("jhānā vuṭṭhahitvā, maggā vuṭṭhahitvā, phalā", "jhānā vuṭṭhahitvā maggā vuṭṭhahitvā phalā"),
                 ("vipassati assādeti", "vipassati, assādeti"), ("vipassanti assādenti", "vipassanti, assādenti"),
                 ("avitakka vicāramatt", "avitakkavicāramatt"), ("vicākānaṃ", "vipākānaṃ"), ("kaṭattā rūpānaṃ", "kaṭattārūpānaṃ"),
                 ("ārammaṇādhipati sahajātādhipati", "ārammaṇādhipati, sahajātādhipati"), ("vicāro ca paṭisandhikkhaṇe", "vicāro ca. Paṭisandhikkhaṇe"),
                 ("khandhā mahābhūte paṭicca", "khandhā, mahābhūte paṭicca"), ("rūpaṃ, khandhā ca vitakko ca, vatthuṃ", "rūpaṃ, khandhā ca vitakko ca vatthuṃ"),
                 ("Khandhā ca vitakko ca, vatthuṃ", "Khandhā ca vitakko ca vatthuṃ"),
                 ("saddhā sīlaṃ…", "saddhā, sīlaṃ…"), ("utusamuṭṭhāna…", "utusamuṭṭhānaṃ…"), ("paccayo sukhasahagataṃ", "paccayo. Sukhasahagataṃ"),
                 ("satta pañhā jhānapaccayena", "satta pañhā, jhānapaccayena"), ("sukhasahagatena ca cittena", "sukhasahagatena cittena"),
                 ("patthanaṃ sukhasahagataṃ kāyaviññāṇaṃ", "patthanaṃ ca sukhasahagataṃ kāyaviññāṇaṃ ca"),
                 ("patthanā sukhasahagataṃ kāyaviññāṇaṃ", "patthanā ca sukhasahagataṃ kāyaviññāṇaṃ ca"),
                 ("datvā sīlaṃ samādiyitvā, uposathakammaṃ", "datvā sīlaṃ samādiyitvā uposathakammaṃ"),
                 ("jhānā vuṭṭhahitvā, maggā vuṭṭhahitvā phalā vuṭṭhahitvā, taṃ", "jhānā vuṭṭhahitvā maggā vuṭṭhahitvā phalā vuṭṭhahitvā taṃ"),
                 ("uppajjati, sotaṃ…", "uppajjati; sotaṃ…"), ("vipassati, sotaṃ…", "vipassati; sotaṃ…"), ("paccavekkhati, pubbe suciṇṇāni…", "paccavekkhati; pubbe suciṇṇāni…"),
                 ("suṇāti, rūpāyatanaṃ cakkhuviññāṇassa…", "suṇāti; rūpāyatanaṃ cakkhuviññāṇassa…"),
                 ("kāyaviññāṇassa, cakkhāyatanaṃ cakkhuviññāṇassa…", "kāyaviññāṇassa; cakkhāyatanaṃ cakkhuviññāṇassa…"),
                 ("jānāti, ākāsānañcāyatanaṃ…", "jānāti; ākāsānañcāyatanaṃ…"),
                 ("paccavekkhati, pubbe…", "paccavekkhati; pubbe…"), ("karoti, vaṇṇasampadā", "karoti; vaṇṇasampadā"), ("bhindati, utu", "bhindati; utu"),
                 ("suṇāti, rūpāyatanaṃ ca cakkhāyatanaṃ", "suṇāti; rūpāyatanaṃ ca cakkhāyatanaṃ"), ("vipassanti, ariyānaṃ maggo", "vipassanti; ariyānaṃ maggo"),

                 ("vuṭṭhahantassa, nevasaññā", "vuṭṭhahantassa nevasaññā"), ("rūpaṃ, kaṭattārūpaṃ, upādārūpaṃ", "rūpaṃ kaṭattārūpaṃ upādārūpaṃ"),
                 ("āpodhātu itthindriyaṃ…", "āpodhātu, itthindriyaṃ…"), ("lokuttarasa ", "lokuttarassa "),
                 ("khandhā purejātassa…", "khandhā purejātassa0…"), ("aṇe sahetuko…pe…", "aṇe sahetuko0…pe…"),
                 ("maggaṃ garuṃ katvā…pe… phalaṃ…", "maggaṃ garuṃ katvā…pe… phalaṃ garuṃ katvā…"),
                 ("suciṇṇāni paccavekkhati; jhānaṃ…pe… ariyā", "suciṇṇāni paccavekkhati; jhānaṃ paccavekkhati…pe… ariyā"),
                 ("suciṇṇāni garuṃ katvā paccavekkhati, jhānaṃ…pe… ariyā", "suciṇṇāni garuṃ katvā paccavekkhati, jhānaṃ garuṃ katvā paccavekkhati…pe… ariyā"),
                 ("paccayo, cakkhāyatanaṃ cakkhuviññāṇassa…", "paccayo; cakkhāyatanaṃ cakkhuviññāṇassa…"),
                 ("cittaṃ jānanti, ākāsānañcāyatanaṃ viññāṇañcāyatanassa…", "cittaṃ jānanti; ākāsānañcāyatanaṃ viññāṇañcāyatanassa…"),
                 ("rāgassa.. dosassa", "rāgassa… dosassa"), ("sattārasa", "sattarasa"), ("gaṇatabb", "gaṇetabb"), ("paññaṃ, rāgaṃ…pe…", "paññaṃ ca rāgaṃ ca…pe…"), ("kāyikaṃ dukkhaṃ, mahaggatārammaṇāya", "kāyikaṃ dukkhaṃ mahaggatārammaṇāya"), ("paṭicca, ", "paṭicca "), ("vipassanti, maggo ", "vipassanti; maggo "), ("gaṇhāti, ācayagāmiṃ sīlaṃ…", "gaṇhāti; ācayagāmiṃ sīlaṃ…"),
                 ("paññaṃ. Rāgaṃ…pe… patthanaṃ upanissāya", "paññaṃ ca rāgaṃ ca…pe… patthanaṃ upanissāya"),
                 ("paññā. Rāgo…pe… patthanā", "paññā ca rāgo ca…pe… patthanā"),
                 # a lost paccayā or saṃsaṭṭho (2-04)
                 ("evadassanena nabhāvanāya pahātabbahetukaṃ dhammaṃ nevadassanena", "evadassanena nabhāvanāya pahātabbahetukaṃ dhammaṃ paccayā nevadassanena"),
                 ("pahātabbahetukaṃ ca dhammaṃ bhāvanāya pahātabbahetuko", "pahātabbahetukaṃ ca dhammaṃ saṃsaṭṭho bhāvanāya pahātabbahetuko"), ("rāgaṃ dosaṃ…", "rāgaṃ ca dosaṃ ca…"), ("avigate eka ", "avigate ekaṃ "),
                 ("paritāpeti pariyiṭṭhi", "paritāpeti, pariyiṭṭhi"), ("bhānapaṭisambhid", "bhānappaṭisambhid"),
                 ("evācayagāmīnāpacayagāmī", "evācayagāmināpacayagāmī"), ("paccavekkhanti vikkhambhite", "paccavekkhanti, vikkhambhite"),
                 # 2-11 to 2-17
                 ("paññāya kāyikassa", "paññāya, kāyikassa"), ("kāyikassa…pe…", "kāyikassa sukhassa…pe…"),
                 ("bahiddhā khandhe aniccato…pe… domanassaṃ", "bahiddhā khandhe aniccato¹…pe… domanassaṃ"),
                 ("patthanaṃ, kāyikaṃ sukhaṃ…", "patthanaṃ ca kāyikaṃ sukhaṃ ca…"),
                 ("suṇāti, ajjhattaṃ rūpāyatanaṃ", "suṇāti; ajjhattaṃ rūpāyatanaṃ"), ("suṇāti, bahiddhā rūpāyatanaṃ", "suṇāti; bahiddhā rūpāyatanaṃ"),
                 ("tayo khandhā. Sanidassanasappaṭighaṃ ca", "tayo khandhā sanidassanasappaṭighaṃ ca"), ("āpodhātu, indriyaṃ…", "āpodhātu, ekindriyaṃ…"),
                 ("suṇāti, saddāyatanaṃ", "suṇāti; saddāyatanaṃ"), ("pubbe suciṇṇāni paccavekkhati, jhānā…", "pubbe suciṇṇāni paccavekkhati; jhānā…"),
                 ("anidassanaappaṭighe khandhe aniccato…pe…", "anidassanaappaṭighe khandhe aniccato¹…pe…"),
                 ("phoṭṭhabbasampadā, utu, senāsanaṃ", "phoṭṭhabbasampadā ca utu ca senāsanaṃ ca"), ("kāyaṃ, sadde…", "kāyaṃ ca sadde ca…"),
                 ("uppajjati, cakkhāyatanaṃ", "uppajjati; cakkhāyatanaṃ"),
                 ("bahiddhā cittasamaṅgissa…pe…", "bahiddhā cittasamaṅgissa cittaṃ jānāti…pe…"), ("samādiyati. Uposathakammaṃ, jhānaṃ", "samādiyati. Uposathakammaṃ karoti, jhānaṃ"),
                 ("maggādhipatissa ca adhipatipaccayena", "maggādhipatissa ca dhammassa adhipatipaccayena"), ("maggāhetuk", "maggahetuk"),
                 ("sotudhātuyā", "sotadhātuyā"), ("paccuppano", "paccuppanno"), ("kaṭatārūpaṃ", "kaṭattārūpaṃ"),
                 ("upādārūpānaṃ cakkhāyatanaṃ", "upādārūpānaṃ; cakkhāyatanaṃ"), ("uppādeti vipassanaṃ", "uppādeti, vipassanaṃ"),
                 ("uppajjati dibbena", "uppajjati, dibbena"), ("deti sīlaṃ samādiyati", "deti, sīlaṃ samādiyati"), ("uppādeti pāṇaṃ", "uppādeti, pāṇaṃ"),
                 ("bhindati bahiddhā", "bhindati. Bahiddhā"), ("ghānasampadaṃ jivhāsampadaṃ", "ghānasampadaṃ ca jivhāsampadaṃ ca"),
                 ("bhojanaṃ senāsanaṃ upanissāya", "bhojanaṃ ca senāsanaṃ ca upanissāya"), ("vipassanaṃ…pe… paccuppannaṃ bhojanaṃ", "vipassanaṃ uppādeti…pe… paccuppannaṃ bhojanaṃ"),
                 ("bahiddhā cittasamaṅgissa", "bahiddhācittasamaṅgissa"), ("rūpāyatanaṃ cakkhāyatanaṃ…", "rūpāyatanaṃ, cakkhāyatanaṃ…"),
                 ("rūpaṃ garuṃ katvā", "visayarūpaṃ garuṃ katvā"),
                 ("vatthuṃ nevasekkhanāsekkhe khandhe", "vatthuṃ ca nevasekkhanāsekkhe khandhe ca"),
                 ("ekkhā phalasamāpattiyā kāyikassa", "ekkhā phalasamāpatti kāyikassa"), ("vipassati assādeti", "vipassati, assādeti"),
                 ("uppādeti appamāṇārammaṇā saddhā", "uppādeti. Appamāṇārammaṇā saddhā"), ("ekā pañhā sabbe", "ekā pañhā, sabbe"), ("na-ārammaṇe", "naārammaṇe"), ("naṃindriye", "naindriye"),
                 ("upādārūpaṃ khandhe vippayuttapaccayā", "upādārūpaṃ, khandhe vippayuttapaccayā")):
        t = t.replace(a, b)
    if re.search(r"\b(?:paṭicca|paccayā)\b[^.]* kenaci (?:na)?viññeyy|[Nn]akenaci naviññeyyaṃ|[Nn]akenaci viññeyyaṃ \w+assa ", t):  # the negative-positive method; elsewhere it may stand for kenaci naviññeyya
        t = re.sub(r"\b([Nn]a)(?=kenaci viññeyy)", r"\1k", t)
    for a, b in SLIPS:
        t = t.replace(a, b)
    # hetuṃ vipākadhammadhammaṃ, saraṇo vipākadhammadhammo: two categories before one "dhamma"
    if NOW["neg"]:
        t = re.sub(r"\b([nN])a nahet", r"\1anahet", t)
        t = re.sub(r"\bnano ca (āsav|saññojan|ganth|nīvaraṇ|parāmās|upādān|kiles)(o|aṃ)( ca)?\b", r"nano\1\2 ca", t).replace("nanoasaññojan", "nanosaññojan")
        t = re.sub(r"\bceva nana ca hetu", "ceva nanahetu", t)
        t = re.sub(r"\bceva nano (āsav)(o|aṃ) ca\b", r"ceva nano\1\2 ca", t).replace("ceva nana hetussa", "ceva nanahetussa")
        t = re.sub(r"\bno(āsav|saññojan|ganth|nīvaraṇ|parāmās|upādān|kiles)(o|aṃ) ceva na", r"na\1\2 ceva na", t)
        t = re.sub(r"(uppajjan?ti \w+paccayā) (?=(ekaṃ|tīṇi|pañca|nava)\b)", r"\1. ", t)
    one = r"\b" + PAIR_WORD + r" (?:na)?(?:neva)?vipāk\w*dhammadhamm(?:aṃ|o|assa)"
    t = re.sub(rf"({one} ca {one} ca)(?! dhamm)", lambda m: m[1] + " dhamm" + {"ṃ": "aṃ", "o": "ā", "a": "assa"}[m[1][-4]], t, flags=re.I)
    t = re.sub(rf"({one})(?! dhamm| ca\b)", lambda m: m[1] + " dhamm" + re.search("(aṃ|o|assa)$", m[1])[0], t, flags=re.I)
    return re.sub(r"\b((?:khandhe|khandhaṃ|mahābhūte|mahābhūtaṃ)(?: ca(?= \w+ṃ ca…))?(?: \w+ṃ)?)(?: ca)?(?=…)", related, t)


RELATED = re.compile(r"\b(?:paṭicc[aā]|nissāya|paccayā)\b|(?<=(?:ṃ|e|a) )(?:saṃsaṭṭh|sampayutt|sahajāt)(?:o|ā|aṃ)\b")


def related(m):
    """dependent on one aggregate, three aggregates arise; dve khandhe…pe…: broken off before its relation, which is the one that stands before it"""
    head_ = m.string[: m.start()]
    before = [] if RELATED.search(re.split("[.…;,–]", head_)[-1]) else RELATED.findall(head_)  # paṭicca ekaṃ mahābhūtaṃ…: this is what arises
    return f"{m[1]} {before[-1].replace('paṭiccā', 'paṭicca')}" if before else m[0]


def cap_like(c, s):
    return cap(s) if c.isupper() else s


LISTED = r"((?:‹[^›‹]*›(?:…pe…|…) )+)"


def gather(out):
    """sīlaṃ… sutaṃ… paññaṃ upanissāya: the last words govern the whole list, so English puts them first (‹ item ›)"""
    def low(items):
        return items.replace("›", "")

    made = r"‹(?:the path|the fruit|insight|jhāna|direct knowledge|a meditative attainment)\b[^›]*›(?:…pe…|…) "

    def rely(m):
        done = re.match(f"(?:{made})+", m[1])  # maggaṃ… samāpattiṃ… uppādeti; sīlaṃ… paññaṃ upanissāya: the first words are what was produced
        if done and done.end() < len(m[1]):
            return low(done[0]).replace("‹", "") + re.sub(LISTED + "relying on ", rely, m[0][done.end():])
        first = m[1][1].isupper()
        x = low(m[1]).replace("‹", "«", 1).replace("‹", "on ")
        x = x.replace("«", "on " if m[0][0] == " " else ("Relying on " if first else "relying on "))
        return re.sub("(?<=elying on )[A-Z]", lambda k: k[0].lower(), x) + "on "

    def longing(m):  # saddasampadaṃ… khandhe patthayamāno
        first = m[1][1].isupper()
        x = low(m[1]).replace("‹", "«", 1).replace("‹", "for ").replace("«", "Longing for " if first else "longing for ")
        return re.sub("(?<=onging for )[A-Z]", lambda k: k[0].lower(), x) + "for "

    def govern(m):
        first = m[1][1].isupper()
        x = low(m[1]).replace("‹", "")
        before = m.string[: m.start()]
        if before.endswith(", ") and m[2].endswith(("produces", "reviews", "they review")) and not re.search("giving weight to (it|them), $", before):  # jhānaṃ, maggaṃ… samāpattiṃ uppādeti
            return m[2].split()[-1] + " " + x
        return (cap(m[2]) if first else m[2]) + " " + x[0].lower() + x[1:]

    out = re.sub(r"(an arahant, relying on [^…]*… )" + LISTED + r"relying on ([^,]+), the arahant ",
                 lambda m: m[1] + low(m[2]).replace("‹", "on ") + f"on {m[3]}, ", out)
    out = re.sub(r"for ((?:(?!for )[^‡…])+)‡(…pe…|…) (\w+) (?:each )?for ", r"\3 each for \1\2 ", out)
    out = re.sub(LISTED + r"with ((?!it as|them as|‹)(?:[^,;.…]|,(?= as object))+ as object)", lambda m: cap_like(m[1][1], "with ") + low(m[1]).replace("‹", "").replace(m[1][1], m[1][1].lower(), 1) + m[2], out)
    out = re.sub(r"((?:an arahant sees|people see) (?![^…]*with insight)[^…;.]*…pe… (?:‹[^›]*›(?:…pe…|…) )*)(?:the arahant sees|they see) (?=[^…;.]* with insight)",  # cakkhuṃ…pe… vatthuṃ
                 lambda m: low(m[1]).replace("‹", ""), out)
    out = re.sub(LISTED + r"relying on (?!these)", rely, out)
    out = re.sub(LISTED + r"longing for ", longing, out)
    out = re.sub(LISTED + r"((?:one|they|the arahant|another person|having emerged from the path, noble ones) (?:sees?|enjoys?|produces?|reviews?)) ", govern, out)
    out = re.sub(r"(giving weight to (?:it|them)), (one|they|the arahant|having emerged) ?(?= |…)", r"\1; \2", out)
    out = re.sub(r"(the preliminary work for the (?:\w+ )?(jhāna|base)\b[^.;]*? for that same) one", r"\1 \2", out, flags=re.I)
    out = re.sub(r", relying on (?=[^.;,]*…[^.;]*, one )", "; relying on ", out)
    return re.sub("[›‹]", "", out)


TYPES = re.compile(r"(?P<list>(?:(?:external|produced by (?:nutriment|temperature))…(?:pe…)?,? )+)(?:for (?P<beings>non-percipient beings), )?"
                   r"(?P<rel>with |dependent on |supported by |co-arising with )?(?P<one>one (?:[a-z-]+ and [a-z-]+ )?great element)(?(beings)|(?P<last> produced by temperature))(?P<as> as condition)?", re.I)


def types(m):
    """bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ ekaṃ mahābhūtaṃ paṭicca: the noun governs the whole list, so English puts it first"""
    first = m["list"][0].isupper()
    x = (m["rel"] or "") + m["one"] + " that is " + m["list"][0].lower() + m["list"][1:] + (f"of {m['beings']}" if m["beings"] else m["last"].strip())
    return (cap(x) if first else x) + ("," + m["as"] if m["as"] else "")


def running(p, question=False):
    """clauses in the Pāli order, with the Pāli's own dashes and … marks"""
    p = re.sub(r"(?<![.])\s\(evaṃ gaṇetabbaṃ\)$", r"\g<0>.", p)
    p = re.sub(r" ?=\d+", "", p)  # "=19" (^7-6-21) is a page number
    p = re.sub(r"\((saṃkhittaṃ[^()]*?)\.? \((\d)\)", r"(\1). (\2)", p)  # a lost bracket
    variants = [variant(v) for v in re.findall(r"\{[^}]*\}", p)]
    p = smooth(re.sub(r"\s*\{[^}]*\}\s*(?=(.?))", lambda m: "\x01" + (" " if m[1].isalpha() else ""), p))
    toks, i = [], 0
    while i < len(p):
        m = TOK.match(p, i)
        if not m:
            raise ValueError("text: " + p[i:i + 60])
        i = m.end()
        if m.group().strip():
            toks.append((m.lastgroup, m.group()))
    out, st, start, join, n = "", Line(), True, False, 0
    while n < len(toks):
        kind, v = toks[n]
        if kind == "text":
            segs = [v.strip()]
            while n + 2 < len(toks) and toks[n + 1][0] == "comma" and toks[n + 2][0] == "text":
                segs.append(toks[n + 2][1].strip())
                n += 2
            k = 0
            while k < len(segs):
                best = None
                for j in [k + 1, *range(min(len(segs), k + 12), k + 1, -1)]:
                    st.fresh = start and not k
                    keep = dict(vars(st))
                    t = ", ".join(segs[k:j])
                    r = marked(t[0].lower() + t[1:], st, k > 0)
                    if r and (not r[2] or not best):
                        best = j, r, dict(vars(st))
                    vars(st).update(keep)
                    if r and not r[2]:
                        break
                if not best:
                    raise ValueError("clause: " + segs[k])
                j, r, now = best
                vars(st).update(now)
                if k or join:
                    out += ";" if r[1] else ","
                    join = False
                x = cap(r[0]) if start or segs[k][0].isupper() else r[0]
                out += (" " if out and out[-1] != " " else "") + ("‹" + x if x[-1] == "›" else x)
                start, k = False, j
        elif kind == "par":
            x = v if v[1:-1].isdigit() else note(v[1:-1])
            alone = False
            if x != v and x[-2] != "." and n + 1 < len(toks) and toks[n + 1][0] == "text":  # the text goes on without a mark
                alone = start  # (The base should be worked out.) With fetters as object, …
                join = not start and out.rstrip()[-1:] not in "…,;–"
            out += (" " if out and out[-1] != " " else "") + (x[:-1] + ".)" if alone else x)
            start = alone or v[-2] == "."
        else:
            out += {"pe": "…pe…", "dots": "…", "semi": ";", "comma": ",", "dash": " – ", "stop": "?" if question else "."}[kind]
            start = kind == "stop" or start
            st.opened = st.opened and kind != "stop"
            st.sentence += kind == "stop"
        n += 1
    out = re.sub(r"\b(bound to arise|not arisen)(?= with insight)", r"\1,", gather(out))
    out = out.replace(".) Is ", ".) These are ")  # the aggregates of the full text
    out = re.sub(r"(?<=… )on (wisdom|longing|a lodging|delusion|bodily pleasure|lust|(?:present )?food|climate) and (?=(?:lust|hatred|bodily|body-consciousness|mind|thinking|happiness|rapture|equanimity|delusion|a lodging)\b[^.;…]*(?:…|,))",  # one list of separate supports
                 lambda m: f"on {m[1]}, on " if "elying on" in re.split(r"[.;:–(]", m.string[: m.start() + 3])[-1] and "ependent" not in re.split(r"[.;:–(]", m.string[: m.start()])[-1] else m[0], out)
    out = re.sub("(?<=…pe… wisdom) and (?=lust[^…,]*…)", ", ", out)
    out = re.sub(r"(re-arising(?: object)? – )(?=the (?:external |internal )?eye…)", r"\1one sees ", out)  # Purejātaṃ – cakkhuṃ…pe…: the verb of the full text
    out = re.sub(r" with insight( as impermanent…pe…) (?:one sees|they see) (?:them|it) with insight(?=…)", lambda m: "," * m.string[: m.start()].endswith("object") + m[1] + " with insight", out)  # vipassati stands once in the Pāli
    out = out.replace("excellence of tangibles… …pe…", "excellence of tangibles… longing for it…pe…")  # phoṭṭhabbasampadaṃ…patthayamāno…pe…
    out = re.sub(r"((?:a sound|a visible form|the physical base)…pe…(?: \([^()]*\))?|-seeing triad\)) is an object condition", r"\1 are an object condition", out)
    out = re.sub(r"(as impermanent…pe…), (?:one|they|the arahant) (?=enjoy)", r"\1 ", out)
    out = re.sub(r"( condition \([^()]*\)), (?=[a-z]+ for [a-z-]+,)", r"\1: ", out)
    out = out.replace("ody-consciousness accompanied by happiness, and happiness", "ody-consciousness accompanied by pleasure, and pleasure")
    out = out.replace("ody-consciousness accompanied by happiness", "ody-consciousness accompanied by pleasure")  # the pleasure of the body
    out = out.replace("accompanied by happiness and by body-consciousness", "accompanied by pleasure and by body-consciousness")
    out = TYPES.sub(types, re.sub(r"(?<=object),(?=[.;,])", "", out))
    out = re.sub(r"([Ff])or non-percipient beings, ((?:dependent on |with )?one (?:invisible and impinging )?great element)(?! that)",  # asaññasattānaṃ ekaṃ mahābhūtaṃ
                 lambda m: cap_like(m[1], m[2]) + " of non-percipient beings", out)
    out = re.sub(r"(^|[.] )(\([A-Z][^()]*[a-z])\)$", r"\1\2.)", out)  # a note that stands alone
    out += "" if out[-1] in ".?)" else "."  # the Pāli line has lost its full stop
    if re.search(r"\b(" + "|".join(FORMS) + r")\b", out) or "A·" in out or "{" in out or "‡" in out:
        raise ValueError("unfinished: " + out[:80])
    for v in variants:
        out = out.replace("\x01", v, 1)
    return out


# ---------------------------------------------------------------- the explanation of the conditions in 1-00: X is a root condition for Y

SENSE = {"cakkhu": "eye", "sota": "ear", "ghāna": "nose", "ghāṇa": "nose", "jivhā": "tongue", "kāya": "body"}
BARE = {"kusal": "wholesome", "akusal": "unwholesome", "abyākat": "indeterminate", "kiriyābyākat": "functional indeterminate"}
BASE = {"cakkhāyatanaṃ": "the eye base", "sotāyatanaṃ": "the ear base", "ghānāyatanaṃ": "the nose base",
        "jivhāyatanaṃ": "the tongue base", "kāyāyatanaṃ": "the body base", "rūpāyatanaṃ": "the visible-form base",
        "saddāyatanaṃ": "the sound base", "gandhāyatanaṃ": "the smell base", "rasāyatanaṃ": "the taste base",
        "phoṭṭhabbāyatanaṃ": "the tangible base"}
FACULTY = {"cakkhundriyaṃ": "the eye faculty", "sotindriyaṃ": "the ear faculty", "ghānindriyaṃ": "the nose faculty",
           "jivhindriyaṃ": "the tongue faculty", "kāyindriyaṃ": "the body faculty",
           "rūpajīvitindriyaṃ": "the material faculty of life"}
ELEMENT = {k + "viññāṇadhātu": f"the {e}-consciousness element" for k, e in SENSE.items()}
ELEMENT |= {"manodhātu": "the mind element", "manoviññāṇadhātu": "the mind-consciousness element"}
WITH_IT, WITH_THEM = " and the states associated with it", " and the states associated with them"
BY_THEM = " and the material form produced by them"
CITTA_CETASIKA = "mind and mental factors"

# subject: (English, verb)
SUBJ = {k: (e, "is") for k, e in {**BASE, **FACULTY, **ELEMENT}.items()}
SUBJ |= {k + " taṃsampayuttakā ca dhammā": (e + WITH_IT, "are") for k, e in ELEMENT.items()}
SUBJ |= {
    "rūpāyatanaṃ saddāyatanaṃ gandhāyatanaṃ rasāyatanaṃ phoṭṭhabbāyatanaṃ":
        ("the visible-form base, the sound base, the smell base, the taste base and the tangible base", "are"),
    "sabbe dhammā": ("all states", "are"),
    "hetū": ("roots", "are"),
    "chandādhipati": ("the predominance of the wish to act", "is"), "vīriyādhipati": ("the predominance of energy", "is"),
    "cittādhipati": ("the predominance of mind", "is"), "vīmaṃsādhipati": ("the predominance of inquiry", "is"),
    "cattāro khandhā arūpino": ("the four immaterial aggregates", "are"),
    "vipākā cattāro khandhā arūpino": ("the four resultant immaterial aggregates", "are"),
    "cattāro mahābhūtā": ("the four great elements", "are"),
    "okkantikkhaṇe nāmarūpaṃ": ("at the moment of conception, mentality and material form", "are"),
    "cittacetasikā dhammā": (CITTA_CETASIKA, "are"),
    "mahābhūtā": ("the great elements", "are"),
    "rūpino dhammā": ("material states", "are"), "arūpino dhammā": ("immaterial states", "are"),
    "pacchājātā cittacetasikā dhammā": ("post-arising " + CITTA_CETASIKA, "are"),
    "kusalākusalaṃ kammaṃ": ("wholesome and unwholesome action", "is"),
    "cetanā": ("volition", "is"),
    "arūpino āhārā": ("immaterial nutriments", "are"), "arūpino indriyā": ("the immaterial faculties", "are"),
    "jhānaṅgāni": ("jhāna factors", "are"), "maggaṅgāni": ("path factors", "are"),
    "samanantaraniruddhā cittacetasikā dhammā": (CITTA_CETASIKA + " that have just ceased", "are"),
    "samanantaravigatā cittacetasikā dhammā": (CITTA_CETASIKA + " that have just disappeared", "are"),
    "utubhojanampi": ("climate and food", "are also"), "puggalopi": ("a person", "is also"), "senāsanampi": ("a lodging", "is also"),
    "taṃ rūpaṃ": ("that material form", "is"),
}
OBJ = {k + "yā taṃsampayuttakānañca dhammānaṃ": e + WITH_IT for k, e in ELEMENT.items()}
OBJ |= {f"{p}sampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ": e + BY_THEM for p, e in {
    "": "the associated states", "hetu": "the states associated with roots", "chanda": "the states associated with the wish to act",
    "vīriya": "the states associated with energy", "citta": "the states associated with mind",
    "vīmaṃsā": "the states associated with inquiry", "vīmaṃsa": "the states associated with inquiry",
    "jhāna": "the states associated with jhāna", "magga": "the states associated with the path"}.items()}
OBJ |= {
    "manodhātuyā ca manoviññāṇadhātuyā ca taṃsampayuttakānañca dhammānaṃ":
        "the mind element and the mind-consciousness element" + WITH_THEM,
    "aññamaññaṃ": "one another",
    "cittasamuṭṭhānānaṃ rūpānaṃ": MIND_FORM, "upādārūpānaṃ": DERIVED, "kaṭattārūpānaṃ": PAST_FORM,
    "rūpīnaṃ dhammānaṃ": "material states", "arūpīnaṃ dhammānaṃ": "immaterial states",
    "purejātassa imassa kāyassa": "this body, which arose earlier", "imassa kāyassa": "this body",
    "vipākānaṃ khandhānaṃ kaṭattā ca rūpānaṃ": f"resultant aggregates and {PAST_FORM}",
    "paṭuppannānaṃ cittacetasikānaṃ dhammānaṃ": "the present " + CITTA_CETASIKA,
}


def is_condition(subj, verb, way_, obj=None, note=""):
    """X Y-ssa Z-paccayena paccayo"""
    return f"{subj} {verb} {way_}{note}" + (f" for {obj}" if obj else "")


def define(p):
    """One sentence ending in -paccayena paccayo. No end mark."""
    p, var = re.subn(r" \{paccayoti \(syā\.\)\}$", "", p)
    note = " " + variant("{paccayoti (syā.)}") if var else ""
    m = re.fullmatch(r"(.+?) ([a-zāīūñṭṇṃ]+)paccayena paccayo", p)
    if not m or " paccayo" in m[1]:
        return odd(p)
    body, w = m[1][0].lower() + m[1][1:], way(m[2])
    if body.startswith("purimā purimā "):
        a, b, some = re.fullmatch(r"purimā purimā (\w+)ā dhammā pacchimānaṃ pacchimānaṃ (\w+)ānaṃ dhammānaṃ( kesañci)?", body).groups()
        obj = f"some of the following {BARE[b]} states" if some else f"each following {BARE[b]} state"
        return is_condition(f"each preceding {BARE[a]} state", "is", w, obj)
    for k, (e, v) in SUBJ.items():
        if body == k:
            return is_condition(e, v, w, None, note)
        if body.startswith(k + " ") and body[len(k) + 1:] in OBJ:
            return is_condition(e, v, w, OBJ[body[len(k) + 1:]], note)
    return odd(p)


EDITOR = {  # an editor's note inside braces
    "ito paṭṭhāya yāva ajjhattārammaṇattikā sabbapotthakesu akusalābyākatapadāni na dissanti, vedanāttika sanidassanattikesu viya nanu tehipi bhavitabbaṃ":
        "from here up to the internal-object triad, the unwholesome and indeterminate items are not seen in any of the books; should they not be here too, as in the feeling triad and the visible-and-with-impact triad?",
    "ayaṃ saṅkhyā vicāretabbā, nalokiyanalokuttaradhammo nāma natthi":
        "this count should be examined; there is no such thing as a state that is not mundane and not supramundane",
}


def variant(br):
    """{x (syā.)} -> [variant: x (Syā.)]"""
    if br[1:-1] in EDITOR:
        return f"[variant note: {EDITOR[br[1:-1]]}]"
    if br.endswith("(sabbattha)}"):
        return f"[variant: {br[1:-12].strip()} (in all editions)]"
    for a, b in ((" evamuparipi", ", and so too below"), (" evamuparipi tīsu ṭhānesu", ", and so too in three places below"), (" aññesu tikesu oloketabbaṃ", "; to be checked in the other triads")):
        if br.endswith(a + "}"):  # an editor's remark inside the braces
            return variant(br[: -len(a) - 1] + "}")[:-1] + b + "]"
    t = re.sub(r"\(([^)]*)\)", lambda m: "(" + " ".join(w[0].upper() + w[1:] for w in m[1].split()) + ")", br[1:-1])
    return f"[variant: {t}]"


ON_FORM = "the mind element and the mind-consciousness element occur supported by a material form; that material form is "
ODD = [  # whole sentences with a frame of their own; {w} = a … condition
    (r"yaṃ yaṃ dhammaṃ ārabbha ye ye dhammā uppajjanti cittacetasikā dhammā, te te dhammā tesaṃ tesaṃ dhammānaṃ (\w+)paccayena paccayo",
     "whenever " + CITTA_CETASIKA + " arise with any state as object, that state is {w} for them"),
    (r"yaṃ yaṃ dhammaṃ garuṃ katvā ye ye dhammā uppajjanti cittacetasikā dhammā, te te dhammā tesaṃ tesaṃ dhammānaṃ (\w+)paccayena paccayo",
     "whenever " + CITTA_CETASIKA + " arise giving weight to any state, that state is {w} for them"),
    (r"yesaṃ yesaṃ dhammānaṃ anantarā ye ye dhammā uppajjanti cittacetasikā dhammā, te te dhammā tesaṃ tesaṃ dhammānaṃ (\w+)paccayena paccayo",
     "whenever " + CITTA_CETASIKA + " arise immediately after any other states, those other states are {w} for them"),
    (r"yesaṃ yesaṃ dhammānaṃ samanantarā ye ye dhammā uppajjanti cittacetasikā dhammā, te te dhammā tesaṃ tesaṃ dhammānaṃ (\w+)paccayena paccayo",
     "whenever " + CITTA_CETASIKA + " arise right after any other states, those other states are {w} for them"),
    (r"yaṃ rūpaṃ nissāya manodhātu ca manoviññāṇadhātu ca vattanti, taṃ rūpaṃ manodhātuyā ca manoviññāṇadhātuyā ca taṃsampayuttakānañca dhammānaṃ (\w+)paccayena paccayo",
     ON_FORM + "{w} for the mind element and the mind-consciousness element" + WITH_THEM),
    (r"yaṃ rūpaṃ nissāya manodhātu ca manoviññāṇadhātu ca vattanti, taṃ rūpaṃ manodhātuyā taṃsampayuttakānañca dhammānaṃ (\w+)paccayena paccayo",
     ON_FORM + "{w} for the mind element" + WITH_IT),
    (r"manoviññāṇadhātuyā taṃsampayuttakānañca dhammānaṃ kiñci kāle (\w+)paccayena paccayo, kiñci kāle na \1paccayena paccayo",
     "for the mind-consciousness element" + WITH_IT + ", it is sometimes {w}, and sometimes not {w}"),
    (r"rūpino dhammā arūpīnaṃ dhammānaṃ kiñci kāle \{kañci kālaṃ \(syā\.\)\} (\w+)paccayena paccayo, kiñci kāle na \1paccayena paccayo",
     "material states are sometimes " + variant("{kañci kālaṃ (syā.)}")
     + " {w} for immaterial states, and sometimes not {w}"),
    (r"kabaḷīkāro \{kabaḷiṅkāro \(ka\. sī\. syā\.\)\} āhāro imassa kāyassa (\w+)paccayena paccayo",
     "edible " + variant("{kabaḷiṅkāro (ka. sī. syā.)}") + " food is {w} for this body"),
]


def odd(p):
    for rx, e in ODD:
        m = re.fullmatch(rx, p[0].lower() + p[1:])
        if m:
            return e.replace("{w}", way(m[1]))
    raise ValueError("definition: " + p)


# ---------------------------------------------------------------- names of sections, methods and series

SECTION = {"paccanīya": "negative-method", "pucchā": "question", "paṭicca": "dependence", "sahajāta": "co-arising", "paccaya": "condition", "nissaya": "support",
           "saṃsaṭṭha": "joined", "sampayutta": "association", "pañhā": "analysis", "saṅkhyā": "counting"}
METHOD = {"anulom": "positive method", "paccanīy": "negative method", "anulomapaccanīy": "positive-negative method",
          "paccanīyānulom": "negative-positive method"}
SERIES = {"eka": "one", "du": "two", "ti": "three", "catu": "four", "pañca": "five", "tevīsati": "twenty-three", "sabba": "all"}


def series(p):
    """dumūlakaṃ: the two-condition series; hetumūlakaṃ: the series based on root"""
    p = p.lower()
    if p in SERIES:
        return f"the {SERIES[p]}-condition series"
    if p.endswith("paccaya"):
        return f"the series based on the {name(p[:-7])}"
    return f"the series based on {bare(p)}"


COUNT = {"gaṇanā": "the count", "paccayagaṇanā": "the count of conditions", "paṭiccagaṇanā": "the dependence count"}


def ref(s):
    """a thing that a note points to"""
    m = re.fullmatch(r"(\w+ttik)(aṃ|assa|e)(?: (.+))?", s)
    if m and cap(m[1]) + "aṃ" in TOPIC:  # kusalattike paccanīyagaṇanā
        triad = "the " + TOPIC[cap(m[1]) + "aṃ"].lower()
        if m[2] == "aṃ":
            return triad if not m[3] else fail(s)
        return (ref(m[3]) + " " if m[3] else "") + ("for " if m[2] == "assa" else "in ") + triad
    m = re.fullmatch(r"(\w+vār)assa (.+)", s)
    if m:
        return f"{ref(m[2])} of {ref(m[1] + 'o')}"
    if s in COUNT:
        return COUNT[s]
    m = re.fullmatch(r"(\w+?)agaṇanā", s)
    if m and m[1] in METHOD:
        return f"the {METHOD[m[1]].replace(' ', '-')} count"
    m = re.fullmatch(r"(\w+vāre|anulome|paccanīye)(?: (.+))?", s)
    if m:
        where = "in " + ref(m[1][:-1] + ("o" if m[1].endswith("vāre") else "aṃ"))
        return f"{ref(m[2])} {where}" if m[2] else where
    m = re.fullmatch(r"(\w+)vāragaṇanā", s)
    if m:
        return f"the count in the {SECTION[m[1]]} section"
    m = re.fullmatch(r"(\w+)vāro", s)
    if m and m[1] in SECTION:
        return f"the {SECTION[m[1]]} section"
    m = re.fullmatch(r"(\w+)aṃ", s)
    if m and m[1] in METHOD:
        return "the " + METHOD[m[1]]
    m = re.fullmatch(r"(\w+?)mūlak(?:aṃ|e)", s)
    if m:
        return series(m[1])
    m = re.fullmatch(r"(\w+?)paccay(?:aṃ|ā|o)", s)
    if m:
        return "the " + name(m[1])
    raise ValueError("reference: " + s)


# ---------------------------------------------------------------- notes in brackets

ONE_TO_ALL = ", ".join(series(p) for p in ("eka", "du", "ti", "catu", "pañca")) + " and " + series("sabba")
SAME = r"(\w+?)(paccaya|mūlaka)sadis\w+"
SADIS = (r"(?:(?P<lead>\w+paccaye) )?(?:(?P<pre>\w+) pañhā )?(?:(?P<where>\w+vāre|\w+ttike|\w+vārapaccanīye) )?(?P<x>\w+?) ?sadis(?:aṃ|ā|o|āni)"
         r"(?: (?P<n>(?!kātabb|vibhaj|vitth|gaman)\w+?)(?P<q> pañhā)?)?(?: (?P<do>kātabb\w+|vibhajitabb\w+|vitthāretabb\w+))?(?P<full> paripuṇṇaṃ)?")
REMARK = [  # (Pāli pattern, English); {1} = ref() of the first group, {1=} = the condition or series in -sadisaṃ, {1#} = a number
    # expanding
    (r"pañcamūlakādikā saṃkhittā\. Ekamūlakaṃ, dumūlakaṃ, timūlakaṃ, catumūlakaṃ, pañcamūlakaṃ, sabbamūlakaṃ asammuyhantena vitthāretabbaṃ",
     f"the five-condition series and the rest are abbreviated. {ONE_TO_ALL[0].upper() + ONE_TO_ALL[1:]} should be expanded without confusion"),
    (r"ekekassa padassa ekamūlakaṃ, dumūlakaṃ, timūlakaṃ, catumūlakaṃ, pañcamūlakaṃ, sabbamūlakaṃ asammuyhantena vitthāretabbaṃ",
     f"for each item, {ONE_TO_ALL} should be expanded without confusion"),
    (r"yathā anulome ekekassa padassa ekamūlakaṃ, dumūlakaṃ, timūlakaṃ, catumūlakaṃ, yāva tevīsatimūlakaṃ evaṃ paccanīyepi vitthāretabbaṃ",
     "just as in the positive method " + ", ".join(series(p) for p in ("eka", "du", "ti", "catu")) + ", up to " + series("tevīsati")
     + ", were expanded for each item, so they should be expanded in the negative method too"),
    (r"yathā (\w+paccayo) vitthārito,? evaṃ (\w+paccayo)pi vitthāretabbo vācanāmaggena",
     "just as {1} was expanded, so {2} should be expanded too, following the recitation pattern"),
    (r"yathā anulome (\w+paccayo) vitthārito, evaṃ paccanīyepi (\w+paccayo) vitthāretabbo",
     "just as {1} was expanded in the positive method, so {2} should be expanded in the negative method too"),
    (r"yathā anulome (\w+paccayo) vitthārito, evaṃ anulomapaccanīyepi padaṃ vitthāretabbaṃ",
     "just as {1} was expanded in the positive method, so the item should be expanded in the positive-negative method too"),
    (r"yathā (\w+paccayo) vitthārito,? evaṃ (\w+paccayo) vitthāretabbo", "just as {1} was expanded, so {2} should be expanded"),
    (r"yathā (.+?),? evaṃ vitthāretabbaṃ", "this should be expanded in the same way as {1}"),
    (r"yathā (.+?),? evaṃ gaṇetabbaṃ", "this should be counted in the same way as {1}"),
    (r"yathā (.+?),? evaṃ (\w+mūlakaṃ) vitthāretabbaṃ", "{2} should be expanded in the same way as {1}"),
    (r"(\w+paccayā)pi (\w+paccayā)pi yathā (\w+paccayā), evaṃ vitthāretabbaṃ", "{1} and {2} should both be expanded in the same way as {3}"),
    (r"(\w+paccayā) (\w+paccayā) yathā (\w+paccayā), evaṃ vitthāretabbā", "{1} and {2} should be expanded in the same way as {3}"),
    (r"(\w+) yathā (\w+), evaṃ vitthāretabbaṃ", "{1} should be expanded in the same way as {2}"),
    (r"yathā (\w+)", "like {1}"),
    (r"(\w+) yathā (\w+)", "{1} is like {2}"),
    (r"avasesaṃ yathā (.+), evaṃ vitthāretabbaṃ", "the rest should be expanded in the same way as {1}"),
    (r"(\w+mūlakaṃ) vitthāretabbaṃ", "{1} should be expanded"),
    (r"vipākaṃ ṭhapetvā sabbattha vitthāretabbaṃ", "except for result, this should be expanded in every case"),
    (r"avasesāni padāni etenupāyena vitthāretabbāni", "the remaining items should be expanded by this method"),
    (r"sabbāni padāni (\w+)", "all the items {1^}"),
    (r"vitthārena gaṇetabbaṃ", "this should be counted in full"),
    (r"catuvīsatipaccayā vitthāretabbā, avigatapaccayā",
     "the twenty-four conditions should be expanded, up to the non-disappearance condition"),
    (r"saddhāpañcamakesu \"mānaṃ jappeti, diṭṭhiṃ gaṇhātī\"ti kātabbaṃ, avasesesu na kātabbaṃ",
     'in the five beginning with faith, "nurses conceit, adopts a view" should be worked out; in the remaining ones it should not'),
    (r"yathā (kusalattikassa paccanīyagaṇanā) gaṇitā, evaṃ idampi asammuyhantena sabbaṃ mūlakaṃ gaṇetabbaṃ",
     "this whole series too should be counted without confusion, in the same way as {1} was counted"),
    (r"kusalattikassa gaṇanato upādinnattike gaṇanā gambhīrā sukhumatarā ca, evaṃ kātūna asammohantena gaṇetabbaṃ",
     "the count in the clung-to triad is deeper and subtler than the count for the wholesome triad; "
     "it should be worked out in this way and counted without confusion"),
    (r"asammohantena eso sajjhāyamaggo", "this is the way of recitation for one who is without confusion"),
    # in the same way as another chapter (what 2-04 to 2-10 added is in REMARK += below)
    (r"yathā (?P<what>.+?)(?: (?P<aloud>sajjhāyamaggena))?(?: (?P<was>gaṇit\w+|vitthārit\w+|vibhatt\w+))?,? evaṃ (?:(?P<this>idampi|idhāpi|idaṃ) )?"
     r"(?P<do>\w+)", lambda m: same_way(m)),
    (r"ime tevīsatipaccayā sajjhāyantena vitthāretabbā", "these twenty-three conditions should be expanded by one who is reciting"),
    (r"ekekaṃ paccayaṃ mūlakaṃ kātūna sajjhāyantena gaṇetabbāti",
     "one who is reciting should count them, basing a series on each condition in turn"),
    # the same as something else
    (r"(\w+?)(?:paccaya)?mpi (\w+?)(?:paccaya)?mpi " + SAME, "{1~} and {2~} are both the same as {3=}"),
    (r"(\w+paccayamūlaka)mpi " + SAME, "{1~} is also the same as {2=}"),
    (r"(\w+paccayā) (\w+paccayā) " + SAME + r", (\w+paccayā) " + SAME, "{1} and {2} are the same as {3=}; {5} is the same as {6=}"),
    (r"(\w+paccay(?:aṃ|ā)) " + SAME, "{1} is the same as {2=}"),
    (r"(\w+paccay(?:aṃ|ā)) " + SAME + " kātabbaṃ", "{1} should be worked out in the same way as {2=}"),
    (SAME, "the same as {1=}"),
    (r"((?:saha|pure|pacchā)jāta)sadisaṃ", lambda m: f"the same as for the {name(m[1])}"), (r"(\w+?)sadisaṃ", "the same as {1%}"),
    (r"(\w+) sabbaṃ " + SAME, "{1%} is all the same as {2=}"),
    (r"natthi-vigataṃ anantarasadisaṃ, avigataṃ atthisadisaṃ",
     "absence and disappearance are the same as proximity; non-disappearance is the same as presence"),
    (r"yathā anulomaṃ sahajātasadisaṃ", "as in the positive method, the same as for the co-arising condition"),
    (r"(\w+)paccayasadisā (\w+)", "{2#}, the same as the {1%} condition"),
    (r"(\w+vāro)pi (\w+vāro)pi sadiso", "{1} and {2} are the same"),
    (r"(\w+vāro)pi (\w+vāro)pi (\w+vāro)pi (\w+vāro)pi (\w+vāro)pi vitthāretabbo", "{1}, {2}, {3}, {4} and {5} should all be expanded"),
    (r"idaṃ nānattaṃ", "this is the difference"),
    (r"imāni padāni " + SAME, "these items are the same as {1=}"),
    (r"sabbāni padāni " + SAME, "all the items are the same as {1=}"),
    (r"imāni tīṇi mūlāni ekasadisāni", "the series based on these three are the same as one another"),
    (r"navipākaṃ namaggaṃ navippayuttaṃ " + SAME, "not-result, not-path and not-dissociation are the same as {1=}"),
    (r"naadhipatimūlakaṃ nahetumhi ṭhitena " + SAME + " kātabbaṃ",
     "one who stops at not-root should work out the series based on not-predominance in the same way as {1=}"),
    (r"napacchājātapaccayā paripuṇṇaṃ " + SAME, "the not-post-arising condition is complete, the same as {1=}"),
    # series of one state in a triad
    (r"(\w+)mūlakā (?:(?P<how>iminā kāraṇena) )?(?P<n>\w+) pañhā(?: (?P<how2>iminā kāraṇena))?(?: (?P<do>\w+))?", lambda m: from_state(m)),
    (r"(\w+)mūlake avasesā pañhā " + SAME, lambda m: f"in the series based on {state(m[1] + 'ṃ', 'acc') or fail(m[1])}, the remaining questions are the same as the {name(m[2])}"),
    (r"avitakkavicāramattamūlakā pañca pañhā kātabbā, vipākanti niyāmetabbā",
     "the five questions based on a state without thinking and with only holding the thought should be worked out; they should be specified as resultant"),
    (r"yattha avitakkavicāramattaṃ āgacchati tattha vipākaṃ kātabbaṃ",
     "where a state without thinking and with only holding the thought occurs, it should be worked out as resultant"),
    (r"naāsevanamūlake avitakkavicāramattaṃ vipākena saha gacchantena napurejātasadisaṃ kātabbaṃ, avitakkavicāramattaṃ ca avitakkavicāramattagacchantena vipāko dassetabbo",
     "in the series based on not-repetition, one who goes through a state without thinking and with only holding the thought, combining it with \"resultant\", should work it out "
     "in the same way as not-pre-arising; and one who goes through a state without thinking and with only holding the thought should show what is resultant"),
    (r"napurejātamūlake yathā suddhikaṃ arūpaṃ, tathā arūpā kātabbā",
     "in the series based on not-pre-arising, the formless cases should be worked out in the same way as the plain formless case"),
    (r"(\w+)mūle (\w+)", lambda m: f"{NUMBER[m[2]]} in the series based on {({'sukha': 'happiness'})[m[1]]}"),
    # questions to work out
    (r"(?:(?P<where>\w+) )?(?P<full>sampuṇṇā )?(?P<n>\w+) pañhā (?P<do>\w+)", lambda m: do_questions(m)),
    (r"iminā kāraṇena dasa pañhā vitthāretabbā", "ten questions should be expanded by this method"),
    (r"paṭhamaudāharaṇe pavatte paṭisandhikkhaṇe satta pañhā kātabbā",
     "in the first example, seven questions should be worked out, in the course of life and at the moment of rebirth"),
    (r"yathā paṭiccanaye tathā pañca pañhā kātabbā", "five questions should be worked out in the same way as in the dependence method"),
    (r"yathā paṭiccavāre hetupaccaye evaṃ vitthāretabbā dasa pañhā",
     "ten questions should be expanded in the same way as in the root condition in the dependence section"),
    (r"paṭiccasadisaṃ sahajāte dasa pañhā", "in co-arising there are ten questions, the same as dependence"),
    (r"dve vārā vitthāretabbā", "two sections should be expanded"),
    (r"evaṃ paṭisandhikkhaṇe cattāro", "in the same way, there are four at the moment of rebirth"),
    (r"paṭisandhikāni cattāri", "there are four with rebirth"),
    (r"avasesesu dvīsu ghaṭanesu pavatti paṭisandhi vitthāretabbā", "in the remaining two combinations, the course of life and rebirth should be expanded"),
    (r"pavattipi, paṭisandhipi dīpetabbā", "both the course of life and rebirth should be shown"),
    (r"dve paccayā sajjhāyamaggena vibhattā, evaṃ avasesā vīsatipaccayā vibhajitabbā",
     "two conditions were analysed by way of recitation; the remaining twenty conditions should be analysed in the same way"),
    (r"iminā kāraṇena sabbesaṃ padānaṃ paccayoti dīpetabbo", 'by this method, "condition" should be shown for all the items'),
    (r"tāniyeva ca gamanāni niyāmetabbāni", "and those same courses should be specified"),
    (r'"arūpe"ti niyāmetabbaṃ "paṭisandhikkhaṇe"ti ca', '"in the formless world" should be specified, and "at the moment of rebirth"'),
    (r"sabbāni padāni vitthāretabbāni tīṇi, tīṇi", "all the items should be expanded, three for each"),
    (r"(\w+vāro)pi vitthāretabbo", "{1} should be expanded too"),
    (r"([\w-]+)paccayā vitthāretabbā", lambda m: "the " + listed(["not-" + COND[k] for k in not_names(m[1])]) + " conditions should be expanded"),
    # going over something
    (r"hetupaccayaṃ anumajjantena (paccayavāro|sabbe paccayā) vitthāretabb[oā]",
     lambda m: f"{'all the conditions' if m[1][0] == 's' else ref(m[1])} should be expanded by going over the root condition"),
    (r"(?:(\w+) )?anumajjantena gaṇetabbaṃ", lambda m: f"{ref(m[1]) if m[1] and m[1] != 'evaṃ' else 'this'} should be gone over and counted{' in this way' if m[1] == 'evaṃ' else ''}"),
    (r"kusalattikaṃ anulomaṃ anumajjantena gaṇetabbaṃ", "this should be counted by going over the positive method in the wholesome triad"),
    (r"imāni padāni anumajjantena anulomaṃ gaṇetabbaṃ", "the positive method should be counted by going over these items"),
    (r"paccanīyaṃ gaṇentena imāni padāni anumajjantena gaṇetabbāni", "one counting the negative method should go over these items and count them"),
    (r"cattāri kātabbāni, pītisahagataṃ anumajjantena vibhajitabbaṃ",
     "four should be worked out; this should be analysed by going over a state accompanied by rapture"),
    (r"pītinayaṃ passitvā kātabbaṃ", "this should be worked out by looking at the method for rapture"),
    (r"cattāripi gaṇanāni passitvā kātabbāni", "all four should be worked out by looking at the counts"),
    # counting, working out, analysing
    (r"evaṃ gaṇetabbaṃ", "this should be counted in this way"),
    (r"ñatvā gaṇetabbaṃ", "this should be understood and counted"),
    (r"evaṃ (\w+gaṇanā) gaṇetabbā", "{1} should be counted in this way"),
    (r"(\w+gaṇanā) iminā kāraṇena gaṇetabbā", "{1} should be counted by this method"),
    (r"yathā (paṭiccagaṇanā) evaṃ gaṇetabbā", "this should be counted in the same way as {1}"),
    (r"pañhāvāragaṇanaṃ evaṃ asammohantena gaṇetabbaṃ", "the count in the analysis section should be counted in this way without confusion"),
    (r"(\w+) iminā kāraṇena vibhajitabbaṃ", "{1} should be analysed by this method"),
    (r"(\w+) vitthārena gaṇetabbaṃ", "{1} should be counted in full"),
    (r"(\w+) kātabbaṃ asammohantena", "{1} should be worked out without confusion"),
    (r"(\w+) paripuṇṇaṃ kātabbaṃ", "{1} should be worked out complete"),
    (r"paripuṇṇaṃ kātabbaṃ", "this should be worked out complete"),
    (r"adhipatiyā sattatiṃsa, purejāte ca āsevane ca ekavīsa, ayaṃ ettha viseso",
     "thirty-seven for predominance, and twenty-one for both pre-arising and repetition: this is the difference here"),
    # one section is the same as another
    (r"((?:\w+vāropi )+)(\w+vāra)sadisā", lambda m: listed([ref(x[:-2]) for x in m[1].split()]) + f" are all the same as {ref(m[2][:-1] + 'o')}"),
    (r"(\w+vāro) (\w+vāra)sadiso", lambda m: f"{ref(m[1])} is the same as {ref(m[2][:-1] + 'o')}"),
    (r"(\w+vāro)pi (\w+vāra)sadiso kātabbo", lambda m: f"{ref(m[1])} too should be worked out in the same way as {ref(m[2][:-1] + 'o')}"),
    (r"(\w+vāro) paccayasadiso kātabbo", "{1} should be worked out in the same way as the condition section"),
    (r"(\w+vāra)sadisā", lambda m: "the same as " + ref(m[1][:-1] + "o")),
    (r"nissayampi ninnānaṃ", "there is no difference in support either"),
    (r"(\w+paccayo)pi (\w+paccayo)pi sadiso", "{1} and {2} are both the same"),
    (r"(\w+paccaya)ṃ ca (\w+paccaya)ṃ ca anantarasadisaṃ, avigataṃ atthisadisaṃ", "{1~} and {2~} are the same as proximity; non-disappearance is the same as presence"),
    (r"natthipi vigatampi anantarasadisaṃ", "absence and disappearance are both the same as proximity"),
    (r"ghaṭanā kusalattikasadisāyeva", "the combinations are just the same as in the wholesome triad"),
    (r"(\w+ttike) (\w+)paccayasadisaṃ", lambda m: f"the same as the {name(m[2])} {ref(m[1])}"),
    (r"avasesā " + SAME, "the remaining ones are the same as {1=}"),
    (r"paripuṇṇaṃ " + SAME, "complete, the same as {1=}"),
    (r"idampi dassanena sadisaṃ", "this too is the same as with seeing"),
    (r"dassanena sadisaṃ kātabbaṃ", "this should be worked out in the same way as with seeing"),
    # short marks
    (r"saṃkhittaṃ|saṅkhittaṃ|saṅkhitaṃ", "abbreviated"),
    (r"mūlakaṃ saṃkhittaṃ", "the opening is abbreviated"),
    (r"paripuṇṇaṃ", "complete"),
    (r"kātabbaṃ", "this should be worked out"),
    (r"abyākataṃ paripuṇṇaṃ kātabbaṃ", "the indeterminate should be worked out complete"),
    (r"(\w+paccaya)mpi (\w+paccaya)mpi paripuṇṇaṃ, (\w+)", "{1~} and {2~} are both complete, {3#}"),
    (r"sabbattha (\w+)", "{1#} in every case"),
    (r"savipākaṃ – (\d+)", "with result – {1#}"),
    (r"avipākaṃ – (\d+)", "without result – {1#}"),
    (r"cakkaṃ bandhitabbaṃ", "the cycle should be linked"),
    (r"cakkaṃ kātabbaṃ", "the cycle should be worked out"),
    # what is and is not there
    (r"moho natthi", "there is no delusion"),
    (r"paṭisandhi natthi", "there is no rebirth"),
    (r"vipākapaṭisandhi natthi", "there is no resultant rebirth"),
    (r"paṭisandhi natthi, vipākaṃ ca", "there is no rebirth, and no result"),
    (r"paṭisandhikkhaṇe natthi", "there is none at the moment of rebirth"),
    (r"āsevane vipākaṃ natthi", "in repetition there is no result"),
    (r"paripuṇṇaṃ, paṭisandhi natthi", "complete; there is no rebirth"),
    (r"(\w+)paccayasadisaṃ, paṭisandhi natthi", lambda m: f"the same as the {name(m[1])}; there is no rebirth"),
    (r"naadhipatipaṭisandhikkhaṇe paripuṇṇaṃ", "complete at the moment of rebirth in not-predominance"),
    (r"navippayuttapaccayā paripuṇṇaṃ arūpapañhameva", "the not-dissociation condition is complete, with only the formless question"),
    (r"ajjhattikā ca asaññasattānaṃ ca mahābhūtā", "the internal great elements, and those of non-percipient beings"),
    (r"paripuṇṇaṃ, ajjhattikā mahābhūtā ca āhārasamuṭṭhānaṃ ca", "complete; the internal great elements, and what is produced by nutriment"),
    (r"āsevanamūlake vipākaṃ natthi", "in the series based on repetition there is no result"),
    (r"vipākamūlake āsevanaṃ natthi", "in the series based on result there is no repetition"),
    (r"adhipati paṭisandhikkhaṇe natthi", "there is no predominance at the moment of rebirth"),
    (r"(\w+) paṭisandhi natthi", "in {1@} there is no rebirth"),
    (r"(\w+) paṭisandhikkhaṇe natthi", "in {1@} there is none at the moment of rebirth"),
    (r"nādhipati paripuṇṇaṃ paṭisandhikaṃ", "not-predominance is complete, with rebirth"),
    (r"napacchājātampi naāsevanampi paripuṇṇaṃ paṭisandhikaṃ", "not-post-arising and not-repetition are both complete, with rebirth"),
    (r"paṭisandhi paripuṇṇaṃ", "rebirth is complete"),
    (r"paṭisandhi kātabbā", "rebirth should be worked out"),
    (r"paṭisandhipi imesaṃ tiṇṇannaṃ kātabbā", "rebirth too should be worked out for these three"),
    (r"dukkhāya vedanāya sampayuttapaṭisandhi na labbhati", "rebirth associated with painful feeling is not found"),
    (r"saṃsaṭṭhavāre paccanīyavibhaṅge nakamme ca navipāke ca paṭisandhi natthi; avasesesu sabbattha atthi",
     "in the exposition of the negative method in the joined section, there is no rebirth in not-action and not-result; in all the remaining cases there is"),
    (r"(\w+) idaṃ nānākaraṇaṃ", "this is how {1@} differs"),
    (r"navipākamūlake idaṃ nānākaraṇaṃ, avasesāni yathā nahetumūlakaṃ",
     "this is how the series based on not-result differs; the rest is like the series based on not-root"),
    # questions
    (r"(\w+) pañhā", "{1#} question{1s}"),
    (r"ārammaṇe ṭhitena sabbattha tīṇeva pañhā", "one who stops at object has only three questions in every case"),
    (r"(\w+)paccayā (\w+) (\w+) pañhā", "{1!}, there are {3#} questions for {2@}"),
    (r"yāvāsevanā sabbaṃ sadisaṃ, nakamme gaṇite pañca pañhā honti",
     "everything is the same up to repetition; when not-action is counted, there are five questions"),
    (r"sabbāni padāni vitthāretabbāni, imāni alikhitesu padesu tīṇi pañhā",
     "all the items should be expanded; in these items that are not written out there are three questions"),
    (r"napurejātamūlake nahetuyā ṭhitena āsevane ca magge ca eko pañho kātabbo, avasesāni " + SAME,
     "in the series based on not-pre-arising, one who stops at not-root should work out one question in repetition and in path; "
     "the rest are the same as {1=}"),
    # what the sections share
    (r"paṭiccattaṃ nāma sahajātattaṃ, sahajātattaṃ nāma paṭiccattaṃ",
     "what is called being dependent is co-arising; what is called co-arising is being dependent"),
    (r"paccayattaṃ nāma nissayattaṃ, nissayattaṃ nāma paccayattaṃ",
     "what is called being a condition is being a support; what is called being a support is being a condition"),
    (r"saṃsaṭṭhattaṃ nāma sampayuttattaṃ, sampayuttattaṃ nāma saṃsaṭṭhattaṃ",
     "what is called being joined is being associated; what is called being associated is being joined"),
]


REMARK += [  # added with 2-04 to 2-10
    (SADIS, lambda m: likeness(m)),
    (r"(\w+)", "{1#}"),
    (r"((?:\w+vāropi )+)(\w+vāra)sadis(?:ā|o)( vitthāretabbā)?", lambda m: sections_like(m)),
    (r"cakkaṃ kātabbaṃ kusalattikasadisaṃ", "the cycle should be worked out in the same way as the wholesome triad"),
    (r"vitthāretabbaṃ dassanattikasadisaṃ", "this should be expanded in the same way as the abandoned-by-seeing triad"),
    (r"dassanena sadisaṃ gamanaṃ", "the course is the same as with seeing"),
    (r"visuṃ ghaṭanā natthi", "there are no separate combinations"),
    (r"cattāripi hi visuṃ ghaṭanā natthi", "for the four separate combinations are not found here"),  # 17 questions in the condition section, less these 4
    (r"paṭisandhivipākopi natthi", "there is no rebirth result either"),
    (r"ekaṃ, paripuṇṇaṃ, sekkhaṃ ca, nevasekkhanāsekkhaṃ ca, ghaṭanā paripuṇṇā, dvepi kātabbā",
     "one, complete; the combinations of a learner state and of a state that is neither learner nor adept are complete; both should be worked out"),
    (r"(imepi dve|dvepi|dve|tisso|pañca|tīṇipi|satta)(?: (pañhā))? kātabbā(?: (dassitanayena))?", lambda m: {
        "imepi dve": "these two", "dvepi": "both", "tīṇipi": "all three"}.get(m[1], NUMBER.get(m[1])) + (" questions" if m[2] else "")
        + " should be worked out" + (" too" if m[1][:3] == "ime" else "") + (" in the way shown" if m[3] else "")),
    (r"(sabbepi |sabbe )?mahābhūtā (kātabbā|vitthāretabbā)", lambda m: f"{'all ' if m[1] else ''}the great elements {DO[m[2]]}"),
    (r"(sabbe )?ghaṭanā kātabbā", "all the combinations should be worked out"),
    (r"sabb(?:e|āni) paccay(?:ā|āni)( iminā kāraṇena)? vitthāretabb(?:ā|āni)",
     lambda m: "all the conditions should be expanded" + (" by this method" if m[1] else "")),
    (r"idhāpi ghaṭanā (\w+)sadisā", "here too the combinations are the same as {1%}"),
    (r"(\w+?)(mūlake|ghaṭanesu) (\w+)", lambda m: f"{NUMBER[m[3]]} in the " + ("series based on " if m[2][0] == "m" else "combinations with ") + like_state(m[1])),
    (r"arūpe (\w+?)mūlake tisso pañhā", lambda m: f"in the formless world there are three questions in the series based on {like_state(m[1])}"),
    (r"(\w+?)nayena kātabbaṃ", lambda m: "this should be worked out by the method for " + like_state(m[1])),
    (r"(\w+ārammaṇ)e paṭisandhi natthi", lambda m: "there is no rebirth for " + like_state(m[1] + "a")),
    (r"(\w+paccaya)ṃ ca (\w+paccaya)ṃ ca (\w+)sadisaṃ", "{1~} and {2~} are the same as {3%}"),
    (r"pavattipaṭisandhi", "the course of life and rebirth"),
    (r"pavattipaṭisandhi kātabbā", "the course of life and rebirth should be worked out"),
    (r"pavattimeva", "only the course of life"),
    (r"moho kātabbo", "delusion should be worked out"),
    (r"adhipatiyā moho natthi", "in predominance there is no delusion"),
    (r"ime sahetukā kātabbā", "these should be worked out with roots"),
    (r"vitthāretabbaṃ", "this should be expanded"),
    (r"ninnānaṃ", "there is no difference"),
    (r"vipākopi paṭisandhipi natthi", "there is neither result nor rebirth"),
    (r"paṭisandhikkhaṇe tīṇipi kātabbā", "at the moment of rebirth, all three should be worked out"),
    (r"paṭisandhipi mahābhūtāpi sabbe", "with rebirth and all the great elements"),
    (r"cittasamuṭṭhānampi kaṭattārūpampi upādārūpampi natthi",
     f"there is no {MIND_FORM}, no {PAST_FORM} and no {DERIVED}"),
    (r"vipākoti niddisitabbaṃ cittasamuṭṭhānaṃ rūpaṃ vipākoti na kātabbaṃ",
     f"it should be designated as resultant; {MIND_FORM} should not be worked out as resultant"),
    (r"avasesā cha pañhā hetupaccayasadisā satta kātabbā", "the remaining six questions are the same as the root condition; seven should be worked out"),
    (r"dassanena nayena vibhajitabbā", "they should be analysed by the method for seeing"),
    (r'"uddhacca"nti niyāmetabbaṃ', '"restlessness" should be specified'),
    (r"āsevanamūlake vuṭṭhānassapi āvajjanāyapi pahātabbaṃ", "in the series based on repetition, both \"for emergence\" and \"for adverting\" should be left out"),
    (r"(\w+) pañhā paripuṇṇā", "the {1#} questions are complete"),
    (r"idha sahajātaṃ, purejātaṃ, missagataṃ atthi", "here there is co-arising, pre-arising, mixed"),
    (r"idhāpi sahajātaṃ, purejātaṃ atthi", "here too there is co-arising, pre-arising"),
    (r'idhāpi "sahajātaṃ, purejātaṃ" yaṃ missakapañhā atthi', 'here too there is a mixed question, "co-arising, pre-arising"'),
    (r"idhāpi ārammaṇapaccayā upanissayapaccayā atthi", "here too there are the object condition and the strong-support condition"),
    (r"idhāpi ārammaṇaupanissayā atthi", "here too there are object and strong-support"),
    (r"pāḷiyaṃ kātabbaṃ", "this should be worked out in the text"),
    (r"pāḷiyaṃ natthi", "they are not in the text"),
    (r"gaṇanāya upadhāretvā gaṇetabbaṃ", "this should be considered by way of the count, and counted"),
    (r"gaṇentena upadhāretvā gaṇetabbaṃ", "one who is counting should consider this and count it"),
    (r"ye te pañhā na likhitā, te pāḷiyaṃ gaṇentānaṃ byañjanena na samenti",
     "the questions that are not written do not agree in wording for those who count in the text"),
    (r"te pāḷiyaṃ na likhitā gaṇanā pākaṭā honti", "the counts that are not written in the text are evident"),
    (r"yadi saṃsayo uppajjati, anulome atthipaccaye pekkhitabbaṃ", "if doubt arises, one should look at the presence condition in the positive method"),
    (r"hīnattikaṃ saṃkiliṭṭhattikasadisaṃ vitthāretabbaṃ paripuṇṇaṃ", "the inferior triad should be expanded complete, in the same way as the defiled triad"),
]


KINDS = "the inclusion of the three kinds of material form"
REMARK += [  # added with 2-11 to 2-17
    (r"(?P<ev>evaṃ )?(?P<how>iminā kāraṇena )?(?P<lead>(?:\w+mūlake(?:yeva)?|ghaṭane) )?(?P<how2>iminā kāraṇena )?(?P<rest>avasesā )?(?P<n>\w+?)(?P<all>pi)? pañhā "
     r"(?P<how3>iminā kāraṇena )?(?P<ev2>evaṃ )?(?P<do>kātabbā|vibhajitabbā|vitthāretabbā)(?P<clear> asammohantena)?", lambda m: task(m)),
    (r"iminā kāraṇena vibhajitabbā ekavīsāpi", "all twenty-one should be analysed by this method"),
    (r"sabbe pañhā vibhajitabbā", "all the questions should be analysed"),
    (r"(pariyosāna|niṭṭhāna)padā natthi", lambda m: f"there are no {'concluding' if m[1][0] == 'p' else 'final'} terms"),
    (r"evaṃ satta pañhā pavattipaṭisandhi vibhajitabbā", "in this way seven questions should be analysed, with the course of life and rebirth"),
    (r"evaṃ pavattipaṭisandhi satta pañhā vibhajitabbā, rūpajīvitindriyaṃ ca ante ante",
     "in this way seven questions should be analysed, with the course of life and rebirth, and with the material faculty of life at the end of each"),
    (r"evaṃ satta pañhā sahajātā nānākkhaṇikā iminā kāraṇena vibhajitabbā",
     "in this way seven questions, co-arising and from a different moment, should be analysed by this method"),
    (r"sattasupi kabaḷīkāro āhāro kātabbo", "in all seven, edible food should be worked out"),
    (r"tividharūpasaṅgaho", KINDS),
    (r"adhipati tividharūpasaṅgahena", "predominance, with " + KINDS),
    (r"sahajāt(?:ā|aṃ), pacchājāt(?:ā|aṃ)", "co-arising, post-arising"),
    (r"sahajātaṃ, pacchājātaṃ, āhāraṃ, indriyampi kātabbā", "co-arising, post-arising, nutriment, and faculty too, should be worked out"),
    (r"yāva asaññasattā (kātabbā|vitthāretabbā)", lambda m: f"this {DO[m[1]]} up to the non-percipient beings"),
    (r"asaññasattānaṃ ca kātabbā", "those for non-percipient beings should be worked out too"),
    (r"ninnānākaraṇ(?:aṃ|ā)", "without difference"),
    (r"bahiddhā ninnānākaraṇaṃ", "for an external state this is without difference"),
    (r"mātikāpadāni (anumajjantena )?vitthāretabbāni", lambda m: f"the items of the matrix should be {'gone over and ' if m[1] else ''}expanded"),
    (r"(anuloma|paccanīya)padāni gaṇetabbāni", lambda m: f"the items of the {METHODS[m[1]]} should be counted"),
    (r"rūpajīvitindriyampi vitthāretabbaṃ", "the material faculty of life should be expanded too"),
    (r"anulomasahajātasadisaṃ", "the same as co-arising in the positive method"),
    (r"ajjhattasadisaṃyeva", "just the same as for an internal state"),
    (r"purimā purimā bahiddhāti nānākaraṇaṃ", 'this differs in having "each preceding external one"'),
    (r"taṃyeva gamanaṃ", "the course is just the same"),
    (r"paṭhamagamanasadisaṃ", "the same as the first course"),
    (r"idhāpi saṃkhittaṃ", "here too this is abbreviated"),
    (r"evaṃ sabbo gaṇanavāro gaṇetabbo", "the whole counting section should be counted in this way"),
    (r"paṭiccavārasadisaṃ sādhukaṃ kātabbaṃ", "this should be carefully worked out in the same way as the dependence section"),
    (r"kammaṃ vibhajitvā nakammeneva ekavīsa pañhā kātabbā", "action should be divided, and twenty-one questions worked out with not-action alone"),
    (r"paṭisandhipi kaṭattāpi natthi", "there is no rebirth, and nothing produced by past action"),
    (r"pañcavokāreyeva kātabbā", "they should be worked out only in five-aggregate existence"),
    (r"((?:\w+vāropi )+)arūpeyeva kātabbā", lambda m: listed([ref(x[:-2]) for x in m[1].split()]) + " should be worked out only for what is immaterial"),
    (r"((?:\w+vāropi )+)vitthāretabbo", lambda m: listed([ref(x[:-2]) for x in m[1].split()]) + " should both be expanded"),
    (r"paripuṇṇā dvepi", "both are complete"),
    (r"natthivigatapaccayaṃ anantarasadisaṃ", "the absence and disappearance conditions are the same as proximity"),
    (r"avigatapaccayaṃ atthisadisaṃ", "the non-disappearance condition is the same as presence"),
    (r"(a|sa)vipākaṃ-(\d)", lambda m: f"with{'out' if m[1] == 'a' else ''} result, {m[2]}"),
    (r"(paṭhama|dutiya)ghaṭane (\w+)( pañhā)?", lambda m: f"{NUMBER[m[2]]}{' questions' if m[3] else ''} in the {'first' if m[1][0] == 'p' else 'second'} combination"),
    (r"arūpanti niyāmetabbaṃ", '"formless" should be specified'),
    (r"tīsupi sattarasa pañhā kātabbā", "in all three, seventeen questions should be worked out"),
    (r"āvajjanā na kātabbā", "adverting should not be worked out"),
    (r"nānākkhaṇikā natthi", "there is none from a different moment"),
    (r"ime satta paccayā sattarasa pañhā hetusadisā", "these seven conditions, with seventeen questions, are the same as root"),
    (r"naārammaṇe gahite pakatārammaṇampi upanissayārammaṇampi dvepi chijjanti",
     "when not-object is counted, both the natural object and the strong-support object are cut off"),
    (r"purejātepi āsevanepi paṭisandhi natthi", "there is no rebirth in pre-arising or in repetition"),
    (r"tayopi paccayā paṭiccavārasadisā", "all three conditions are the same as the dependence section"),
    (r"tissopi pañhā paripuṇṇā", "all three questions are complete"),
    (r"vipākaṃ atītārammaṇaṃ ekaṃ khandhaṃ", "one resultant aggregate with a past object"),
    (r"imesu padesu ekaṃyeva", "in these items there is only one"),
    (r"vatthuṃ atirekaṃ", "the physical base is additional"),
    (r"sahajātavāre paripuṇṇā", "complete in the co-arising section"),
    (r"mahābhūtānaṃ khandhānaṃ ca pacchā pañcāyatanāni ca vatthu ca kātabbā",
     "after the great elements and the aggregates, the five bases and the physical base should be worked out"),
    (r"pavattipaṭisandhipi mahābhūtāpi kātabbā", "the course of life and rebirth, and the great elements too, should be worked out"),
    (r"sabbattha (\w+) kātabbā", "{1#} should be worked out in every case"),
]


WEIGHTY = "with an object that is given weight"
UP_TO = "up to the non-percipient beings"
TO_HERE = "this should be worked out up to the physical base and aggregates that are not roots"
REMARK += [  # added with the pairs (3-01 on)
    (r"cakkaṃ", "cycle"),
    (r"yāva asaññasattā", UP_TO),
    (r"(?:sabbaṃ )?yāva asaññasattā (?:tāva )?kātabbaṃ", lambda m: f"{'all of this' if m[0][0] == 's' else 'this'} should be worked out {UP_TO}"),
    (r"yāva asaññasattā tāva vitthāro", "the expansion goes " + UP_TO),
    (r"sabbe mahābhūtā", "all the great elements"),
    (r"sabbe mahābhūtā yāva asaññasattā", "all the great elements, " + UP_TO),
    (r"(.+?),? (?:iha )?ghaṭanā natthi", lambda m: f"{remark(m[1])}; here there are no combinations" if " iha " in m[0] else fail(m[0])),
    (r"iha ghaṭanā natthi", "here there are no combinations"),
    (r"rūpaṃ chaḍḍetvā arūpeyeva nava pañhā", "leaving out material form, nine questions, only for what is immaterial"),
    (r"imaṃ nānaṃ", "this is the difference"),
    (r"dvīsupi paṭisandhi natthi", "in both there is no rebirth"),
    (r"arūpapañhāyeva", "only the formless questions"),
    (r"(\w+vāropi) (\w+vāropi) (\w+vāropi) paṭiccavārasadisāyeva pañhā",
     lambda m: listed([ref(x[:-2]) for x in m.groups()]) + ": the questions are just the same as in the dependence section"),
    (r'mahābhūtesu niṭṭhitesu "vatthuṃ paccayā"ti kātabbā',
     'when the great elements are complete, "with the physical base as condition" should be worked out'),
    (r"pañcāyatanāni anulomepi paccanīyepi yathā labbhanti tathā kātabbā",
     "the five bases should be worked out in both the positive method and the negative method, as they are found"),
    (r"(\w+vāro)pi (\w+vāro)pi paripuṇṇo", "{1} and {2} are both complete"),
    (r"rūpaṃ natthi, arūpameva", "there is no material form, only what is immaterial"),
    (r"vitthāretabbaṃ yāva nahetū khandhā", "this should be expanded up to aggregates that are not roots"),  # smooth() drops a full stop
    (r"yāva vatthu nahetū ca khandhā tāva kātabbaṃ|yāva vatthu nahetū khandhā, ca tāva kātabbaṃ", TO_HERE),
    (r"(paṭhama|dutiya)gamanaṃ(yeva)?", lambda m: f"{'only ' if m[2] else ''}the {'first' if m[1][0] == 'p' else 'second'} course"),
    (r"āvajjanā natthi", "there is no adverting"),
    (r"rūpāyatanaṃ cakkhuviññāṇassa…pe… phoṭṭhabbāyatanaṃ kāyaviññāṇassāti idaṃ natthi",
     '"The visible-form base is a condition for eye-consciousness…pe… the tangible base for body-consciousness": this is not found here'),
    (r"tattha tattha ṭhitena imaṃ kātabbaṃ dutiyagamanasadisaṃ",
     "one should stop at each place in turn and work this out in the same way as the second course"),
    (r"(.+?)mūlakaṃ tīṇipi ekasadis(?:aṃ|ā)", lambda m: f"all three in the series based on {like_state(m[1])} are alike"),
    (r"ime dvepi paṭiccasadisā", "these two are both the same as dependence"),
    (r"nissayapaccayo paccayavāre nissayapaccayasadiso", "the support condition is the same as the support condition in the condition section"),
    (r"dutiyaupanissayasadisaṃ", "the same as the second strong-support"),
    (r"vipākavibhaṅge (\w+) pañhā", "there are {1#} questions in the exposition of result"),
    (r"evaṃ (\w+paccayā) vitthāretabbā", "{1} should be expanded in this way"),
    (r"imesu dvīsu (\w+)", "{1#} in both of these"),
    (r"ime pañca pañhā hetusadisā", "these five questions are the same as root"),
    (r"jhānampi maggampi sahajātapaccayasadisā", "jhāna and path are both the same as the co-arising condition"),
    (r"bāhirā mahābhūtā natthi", "there are no external great elements"),
    (r"anulomasahajātasadisā", "the same as co-arising in the positive method"),
    (r"(\w+)mūlakaṃ paṭiccavārasadisaṃ", lambda m: f"the series based on {like_state(m[1])} is the same as the dependence section"),
    (r"paṭiccavārasadisaṃyeva", "just the same as the dependence section"),
    (r"adhipatiyā nava pañhā pavatteyeva", "for predominance there are nine questions, only in the course of life"),
    (r"āvajjanampi bhavaṅgampi natthi", "there is no adverting, and no life-continuum"),
    (r"āsevanapaccaye vajjetabbā navapi", "in the repetition condition these should be excluded, in all nine"),
    (r"(?:iminā kāraṇena )?vitthāretabbaṃ yathā (\w+duk)aṃ ninnānākaraṇaṃ|yathā (\w+duk)aṃ,? evaṃ (vitthāretabbaṃ|gaṇetabbaṃ|kātabbaṃ),? ninnān(?:ākaraṇ)?aṃ",
     lambda m: f"this should be {({'v': 'expanded', 'g': 'counted', 'k': 'worked out'})[(m[3] or 'v')[0]]}{' by this method' if m[0][0] == 'i' else ''} "
               f"in the same way as {pair(m[1] or m[2])}, {'without difference' if 'ninnānāk' in m[0] else 'with no difference'}"),
    (r"evaṃ (vitthāretabbaṃ|vibhajitabbaṃ)", "this {1^} in this way"),
    (r"(.+)mūlake iminākārena vitthāretabbā avasesā dve pañhā",
     lambda m: f"in the series based on {like_state(m[1])}, the remaining two questions should be expanded in this way"),
    (r"yāva asaññasattā moho natthi", UP_TO + ", there is no delusion"),
    (r"(\w+vāre)pi evaṃ gaṇetabbaṃ", "this should be counted in this way {1} too"),
    (r"ghaṭanā tīṇi", "three combinations"),
    (r"pavattipaṭisandhi paripuṇṇaṃ", "the course of life and rebirth are complete"),
    (r"pavattipaṭisandhi satta pañhā", "seven questions, with the course of life and rebirth"),
    (r"evaṃ avasesāpi dve gaṇanā gaṇetabbā", "the remaining two counts too should be counted in this way"),
    (r"cattāripi kātabbāni", "all four should be worked out"),
    (r"tīṇipi paccayā paṭiccavāre hetusadisā", "all three conditions are the same as root in the dependence section"),
    (r"mūlaṃ kātabbaṃ", "the opening should be worked out"),
    (r"mūlaṃ pucchitabbaṃ|pucchitabbaṃ mūlaṃ", "the opening should be asked about"),
    (r"dve mūlāni pucchitabbāni", "two openings should be asked about"),
    (r"imesaṃ dvinnampi pañhānaṃ mūlāni pucchitabbāni", "the openings of both these questions should be asked about"),
    (r"yathā paṭhamagamanaṃ evaṃ ninnānaṃ", "like the first course, with no difference"),
    (r"yathā paṭiccavārasadisaṃ", "the same as in the dependence section"),
    (r"yathā hetupaccayā evaṃ vitthāretabbaṃ, navapi vipākanti niyāmetabbaṃ",
     "this should be expanded in the same way as the root condition; all nine should be specified as resultant"),
    (r"paṭiccavāre sampayuttasadisā cha pañhā", "six questions, the same as association in the dependence section"),
    (r"indriyanti niyāmetabbaṃ, navapi paripuṇṇaṃ", 'it should be specified as a faculty; all nine are complete'),
    (r"paripuṇṇaṃ (\w+)", "complete, {1#}"),
    # 3-03
    (r"ekekampi cakkaṃ kātabbaṃ", "the cycle should be worked out for each one"),
    (r"evaṃ cakkaṃ bandhitabbaṃ", "the cycle should be linked in this way"),
    (r"sabbaṃ cakkaṃ", "the whole cycle"),
    (r"(\w+)mūlakaṃ tīṇi, paṭiccasadisā", lambda m: f"three in the series based on {like_state(m[1])}, the same as dependence"),
    (r"evaṃ sabbe gaṇanā gaṇetabbā", "all the counts should be counted in this way"),
    (r"gaṇanāpi (\w+vāro)pi (\w+vāra)sadiso", lambda m: f"the count and {ref(m[1])} are both the same as {ref(m[2][:-1] + 'o')}"),
    (r"tīṇi ārammaṇasadisā, garukārammaṇā kātabbā", f"three, the same as object; they should be worked out {WEIGHTY}"),
    (r"(tīṇi|ārammaṇasadisā), garukārammaṇā", lambda m: f"{'three' if m[1][0] == 't' else 'the same as object'}, {WEIGHTY}"),
    (r"vatthu ca dassetabbaṃ", "the physical base should also be shown"),
    (r"anulomapadā paripuṇṇā", "the items of the positive method are complete"),
    (r"anulomapadāni gaṇitabbāni", "the items of the positive method should be counted"),
    (r"yathā cūḷantaraduke lokiyadukaṃ evaṃ (kātabbaṃ|vitthāretabbaṃ) ninnānākaraṇaṃ",
     lambda m: f"this should be {'worked out' if m[1][0] == 'k' else 'expanded'} in the same way as the mundane pair in the lesser intermediate pairs, without difference"),
    (r"evaṃ sabbe paccayā (kātabbā|vitthāretabbā)", lambda m: f"all the conditions {DO[m[1]]} in this way"),
    (r"(\w+?)paccayā (\w+), (\w+?)paccayā (\w+)", lambda m: f"{through(m[1])}, {NUMBER[m[2]]}; {through(m[3])}, {NUMBER[m[4]]}"),
    (r"evaṃ itarepi dve gaṇanā kātabbā", "the other two counts too should be worked out in this way"),
    (r"āvajjanāpi vuṭṭhānampi natthi", "there is no adverting, and no emergence"),
    (r"evaṃ ((?:\w+vāropi )+)yathā (\w+duk)aṃ evaṃ kātabbaṃ, ninnānaṃ",
     lambda m: f"in this way {listed([ref(x[:-2]) for x in m[1].split()])} should all be worked out in the same way as {pair(m[2])}; there is no difference"),
    (r"pañhāvāre hetupaccayepi ārammaṇapaccayepi lokuttaraṃ na kātabbaṃ, sekhā gotrabhuṃ paccavekkhanti, vodānaṃ paccavekkhantīti kātabbā",
     "in the analysis section, a supramundane state should not be worked out in the root condition or in the object condition; "
     '"learners review change-of-lineage, review cleansing" should be worked out'),
    (r"adhipatipaccayampi sabbaṃ jānitvā kātabbaṃ", "the predominance condition too should all be understood and worked out"),
    (r"evaṃ sabbaṃ vitthāretabbaṃ", "all of this should be expanded in this way"),
    (r"(\w+duk)epi anantaraṃ iminā sadisaṃ kātabbaṃ", lambda m: f"in {pair(m[1])} too, proximity should be worked out in the same way as this"),
    (r"āvajjanāpi vuṭṭhānampi evaṃ samuddiṭṭhaṃ saṃkhittaṃ", "adverting and emergence too, set out in this way, are abbreviated"),
    (r"sabbaṃ paripuṇṇaṃ", "all of it is complete"),
    (r"(\w+duk)asadisaṃ kātabbaṃ", lambda m: f"this should be worked out in the same way as {pair(m[1])}"),
    (r"vipākaṃ natthi", "there is no result"),
    (r"nahetumūlakaṃ natthi", "there is no series based on not-root"),
    (r"evaṃ itare dve gaṇanāpi ((?:\w+vārampi )+)paripuṇṇaṃ paṭiccasadisā",
     lambda m: f"in this way the other two counts, {listed([ref(x[:-4] + 'o') for x in m[1].split()])} are all complete, the same as dependence"),
    (r"ārammaṇasadisāyeva, purimā purimāti kātabbā", 'just the same as object; "each preceding" should be worked out'),
    (r"ārammaṇasadisaṃyeva, vibhajanā natthi… tīṇi", "just the same as object; there is no analysis… three"),
    (r"upanissayaṃ sabbaṃ kātabbaṃ", "strong-support should all be worked out"),
    (r"idha assādanā natthi", "here there is no enjoyment"),
    # 3-02
    (r"paṭiccasadisaṃ", "the same as dependence"),
    (r"((?:\w+vāropi )+)evaṃ vitthāretabbā", lambda m: listed([ref(x[:-2]) for x in m[1].split()]) + " should all be expanded in this way"),
    (r"anulomamātikā (kātabbā|gaṇetabbā)", lambda m: f"the positive matrix should be {'worked out' if m[1][0] == 'k' else 'counted'}"),
    (r"evaṃ cattāripi gaṇanā paripuṇṇā", "in this way all four counts are complete"),
    (r"evaṃ ((?:\w+vāropi )+)vitthāretabb[oā]", lambda m: listed([ref(x[:-2]) for x in m[1].split()]) + " should all be expanded in this way"),
    (r"sabbattha ekāyeva pañhā", "there is only one question in every case"),
    (r"ekāyeva pañhā|ekoyeva pañho", "there is only one question"),
    (r"(\w+) pañhā upanissayamūlaṃ", "{1#} questions in the series based on strong-support"),
    (r"imaṃ dukaṃ yathā (\w+duk)aṃ, evaṃ gaṇetabbaṃ, ninnānākaraṇaṃ", lambda m: f"this pair should be counted in the same way as {pair(m[1])}, without difference"),
    (r"(\w+vāro)pi evaṃ kātabbo", "{1} too should be worked out in this way"),
    (r"paṭiccasadisaṃ yāva asaññasattā", "the same as dependence, " + UP_TO),
    (r"tīsupi rūpajīvitindriyaṃ", "the material faculty of life in all three"),
    (r"tīsupi kabaḷīkāro āhāro kātabbo", "in all three, edible food should be worked out"),
    (r"tīsupi jīvitindriyaṃ agge kātabbaṃ", "in all three, the faculty of life should be worked out at the end"),
    (r"(evaṃ )?sabbe kātabbā", lambda m: "all of them should be worked out" + (" in this way" if m[1] else "")),
    (r"sabbaṃ saṃkhittaṃ", "all of this is abbreviated"),
    (r"paṭisandhi vajjetabbā, kaṭattārūpā ca", f"rebirth should be excluded, and {PAST_FORM} too"),
    (r"paṭiccasadisā paṭhamapañhā", "the first question is the same as dependence"),
    (r"pañca pañhā, ghaṭanā natthi", "five questions; there are no combinations"),
    (r"naāsevanamūlake lokuttare suddhake vipākoti niyāmetabbaṃ", 'in the series based on not-repetition, in the plain supramundane case, "resultant" should be specified'),
    (r"avasesā pakatikāyeva", "the remaining ones are just as usual"),
    (r"lokuttare arūpe vipākanti niyāmetabbaṃ", 'in the immaterial supramundane case, "resultant" should be specified'),
    (r"na(anantara|samanantara)padādī paccanīyasadisā", lambda m: f"the items from not-{COND[m[1]]} on are the same as the negative method"),
    (r"nahetupaccayā nava pañhā, ahetukanti niyāmetabbaṃ", 'not through the root condition, there are nine questions; "without roots" should be specified'),
    (r"(?:(.+)mūlakaṃ )?itarepi dve(?: pañhā)? kātabbā", lambda m: (f"in the series based on {like_state(m[1])}, " if m[1] else "") + "the other two questions too should be worked out"
     if " pañhā" in m[0] else "the other two too should be worked out"),
    (r"ime ajjhattikabāhirā mahābhūtā kātabbā", "these internal and external great elements should be worked out"),
    (r"evaṃ sabbaṃ sappaccayagaṇanāhi saddhiṃ kātabbaṃ", "all of this should be worked out in this way, together with the counts of the with-conditions pair"),
    (r"evaṃ (\w+gaṇanā)pi kātabbā", "{1} too should be worked out in this way"),
    (r"evaṃ avasesā pañhā, pavattipaṭisandhi vibhajitabbā", "in this way the remaining questions should be analysed, with the course of life and rebirth"),
    (r"dvinnampi mūlā kātabbā", "the openings of both should be worked out"),
    (r"avasesā dvepi pañhā kātabbā, paṭisandhi kabaḷīkāro āhāro dvīsupi kātabbo agge",
     "the remaining two questions should both be worked out, with rebirth; in both, edible food should be worked out at the end"),
    (r"saṃsaṭṭhavāro evaṃ vitthāretabbo, saha gaṇanāhi dve pañhā", "the joined section should be expanded in this way; together with the counts, there are two questions"),
    (r"saṃsaṭṭhavārepi sabbattha ekaṃ", "in the joined section too there is one in every case"),
    (r"avigatapaccayā", "through the non-disappearance condition"),
    (r"dvepi vārā kātabbā", "both sections should be worked out"),
    (r"paccayavāre vatthu ca pañcāyatanāni ca dassetabbāni", "in the condition section, the physical base and the five bases should be shown"),
    (r"yathā yathā labbhati taṃ taṃ kātabbaṃ", "each should be worked out as it is found"),
    (r"(sahajāta|aññamañña|nissaya)paccaye (\w+)( pañhā)?", lambda m: f"{NUMBER[m[2]]}{' questions' if m[3] else ''} in the {COND[m[1]]} condition"),
    (r"evaṃ paccanīyādīni gaṇanāpi sampayuttavārepi sabbe kātabbā",
     "in this way the negative method and the rest, and the counts too, should all be worked out, in the association section as well"),
    (r"avasesā pañca pañhā paṭiccavārasadisā", "the remaining five questions are the same as the dependence section"),
    (r"ghaṭanepi tīṇi pañhā kātabbā", "in the combination too, three questions should be worked out"),
    (r"ajjhattikā bāhirā mahābhūtā sabbe jānitvā kātabbā", "all the internal and external great elements should be understood and worked out"),
]
REMARK += [  # 3-04 to 3-08
    (r"vibhajitabbaṃ", "this should be analysed"),
    (r"vibhajitabbaṃ āsavasadisaṃ", "this should be analysed in the same way as for a state that is a taint"),
    (r"ārammaṇapaccaye rūpaṃ natthi", "in the object condition there is no material form"),
    (r"adhipatipaccayo hetusadiso", "the predominance condition is the same as root"),
    (r"vicikicchāsaññojanaṃ natthi", "there is no fetter of doubt"),
    (r"āsavagocchakasadisaṃ", "the same as the taint cluster"),
    (r"dvepi gocchakā āsavagocchakasadisā ninnānākaraṇā", "both clusters are the same as the taint cluster, without difference"),
    (r"naārammaṇāpi sabbe uddharitabbā", "for not-object too, all of them should be extracted"),
    (r"evaṃ sabbaṃ gaṇetabbaṃ", "all of this should be counted in this way"),
    (r"evaṃ kātabbaṃ", "this should be worked out in this way"),
    (r"evaṃ sabbattha kātabbaṃ", "this should be worked out in this way in every case"),
    (r"evaṃ (\w+) pañhā", "in this way there are {1#} questions"),
    (r"arūpāyeva kātabbā", "only the immaterial ones should be worked out"),
    (r"evaṃ (\w+) pañhā kātabbā arūpeyeva", "in this way {1#} questions should be worked out, only for what is immaterial"),
    (r"yattha yattha vatthu labbhati, tattha tattha ninnetabbaṃ", "wherever the physical base is found, it is to be worked out there"),
    (r"(evaṃ )?itare(?:pi)? dve gaṇanā(?:pi|( ca)) ((?:\w+vār(?:ā|o)pi |\w+vāro ca )+)(?:kātabb(?:o|ā)|(\w+vāra)sadisā)",
     lambda m: (f"{'in this way ' if m[1] else ''}" + listed(["the other two counts", *(ref(re.sub("(āpi|opi|o)$", "o", x)) for x in m[3].split() if x != "ca")])
                + (f" are all the same as {ref(m[4][:-1] + 'o')}" if m[4] else " should be worked out too"))),
    (r"(\w+vāropi \w+vāropi) evaṃ kātabbā", lambda m: listed([ref(x[:-2]) for x in m[1].split()]) + " should both be worked out in this way"),
    (r"(\w+vāro)pi evaṃ vitthāretabbo", "{1} too should be expanded in this way"),
    (r"nissayavāro paccayavārasadisova", "the support section is just the same as the condition section"),
    (r"evaṃ ((?:\w+vāropi )+)(\w+vāra)sadisā ninnānākaraṇā",
     lambda m: f"in this way {listed([ref(x[:-2]) for x in m[1].split()])} are all the same as {ref(m[2][:-1] + 'o')}, without difference"),
    (r"(evaṃ )?(itarepi tīṇi )?ārabbha(yeva)? kātabb(?:ā|āni)",
     lambda m: (f"{'in this way ' if m[1] else ''}{'the other three too' if m[2] else 'they'} should be worked out {'only ' if m[3] else ''}with \"as object\"")),
    (r"garukārammaṇā(yeva)?", lambda m: ("only " if m[1] else "") + WEIGHTY),
    (r"ārammaṇasadisā, garukārammaṇā kātabbā", f"the same as object; they should be worked out {WEIGHTY}"),
    (r"ārammaṇanayena kātabbā", "they should be worked out by the method for object"),
    (r"tiṇṇampi ārammaṇādhipati, sahajātādhipatipi kātabbā, vibhajitabbā tīṇipi",
     "for all three, object-predominance and co-arising predominance too should be worked out; all three should be analysed"),
    (r"imāsu tīsupi pañhāsu ārammaṇādhipatipi sahajātādhipatipi kātabbā",
     "in all three of these questions, both object-predominance and co-arising predominance should be worked out"),
    (r"ārammaṇādhipatiyeva( kātabbā)?", lambda m: "only object-predominance" + (" should be worked out" if m[1] else "")),
    (r"evaṃ dvepi kātabbā", "both should be worked out in this way"),
    (r"evaṃ tīṇipi", "all three are like this"),
    (r"(?:anulomamātikā|anulomagaṇanā)", lambda m: "the positive matrix" if m[0][-4:] == "tikā" else "the positive-method count"),
    (r"anulomamātikā vitthāretabbā", "the positive matrix should be expanded"),
    (r"anulomapadāni( paripuṇṇāni)? kātabbāni", lambda m: "the items of the positive method should be worked out" + (" complete" if m[1] else "")),
    (r"(imaṃ dukaṃ )?cūḷantaraduke lokiyadukasadisaṃ,? ninnānākaraṇaṃ",
     lambda m: ("this pair is " if m[1] else "") + "the same as the mundane pair in the lesser intermediate pairs, without difference"),
    (r"(\w+dukaṃ )?yathā (cūḷantaraduke )?lokiyadukaṃ evaṃ (kātabbaṃ|vibhajitabbaṃ) ninnānākaraṇaṃ",
     lambda m: (pair(m[1][:-3]) if m[1] else "this") + f" should be {'worked out' if m[3][0] == 'k' else 'analysed'} in the same way as the mundane pair"
               + (" in the lesser intermediate pairs" if m[2] else "") + ", without difference"),
    (r"sabbe vārā yathā (\w+duk)aṃ evaṃ kātabbaṃ ninnānākaraṇaṃ", lambda m: f"all the sections should be worked out in the same way as {pair(m[1])}, without difference"),
    (r"(imaṃ dukaṃ )?(\w+duk)asadisaṃ(,? ninnānākaraṇaṃ)?",
     lambda m: ("this pair is " if m[1] else "") + f"the same as {pair(m[2])}" + (", without difference" if m[3] else "")),
    (r"ārabbha kātabbāni parāmāsadukasadisaṃ", 'they should be worked out with "as object", the same as the misapprehension pair'),
    (r"evaṃ sabbe gaṇanā vibhajitabbā, nīvaraṇadukasadisaṃ ninnānākaraṇaṃ",
     "all the counts should be analysed in this way, the same as the hindrance pair, without difference"),
    (r"saññojanagocchake paṭhamadukasadisaṃ", "the same as the first pair in the fetter cluster"),
    (r"evaṃ imampi dukaṃ vitthāretabbaṃ, ninnānākaraṇaṃ ṭhapetvā lokuttaraṃ",
     "this pair too should be expanded in this way, without difference, except for a supramundane state"),
    (r"imasmiṃ duke lokuttaraṃ natthi, ganthadukasadisaṃ, ninnānākaraṇaṃ",
     "in this pair there is no supramundane state; it is the same as the knot pair, without difference"),
    (r"upanissayepi lokuttaraṃ na kātabbaṃ", "in strong-support too, a supramundane state should not be worked out"),
    (r"lokuttaraṃ yahiṃ na labbhati tahiṃ na kātabbaṃ", "where a supramundane state is not found, it should not be worked out"),
    (r"yāva paṭisandhi", "up to rebirth"),
    (r"yāva (ajjhattikā )?mahābhūtā", lambda m: f"up to the {'internal ' if m[1] else ''}great elements"),
    (r"yāva asaññasattā,? mahābhūtā", "up to the great elements of non-percipient beings"),
    (r"paṭiccasadisā", "the same as dependence"),
    (r"ninnānākaraṇaṃ, vibhajanā natthi", "without difference; there is no analysis"),
    (r"tīsuyeva padesu parivattetabbā", "they should be interchanged in three items only"),
    (r"evaṃ navapi tīsu padesu parivattetabbā", "in this way all nine should be interchanged in three items"),
    (r"nānākkhaṇikā natthi", "there is none from a different moment"),
    (r"dve āvajjanā kātabbā, paṭhamo natthi", "two advertings should be worked out; there is none in the first"),
    (r"ekampi vuṭṭhānaṃ kātabbaṃ, majjhe", "one emergence too should be worked out, in the middle"),
    (r"napurejāte vibhajantena arūpaṃ paṭhamaṃ kātabbaṃ, rūpaṃ yattha labbhati pacchā kātabbaṃ, paṭighaṃ ca arūpe natthi",
     "in not-pre-arising, one who analyses it should work out what is immaterial first, and material form afterwards, where it is found; and in the formless world there is no aversion"),
    (r"arūpaṃ paṭhamaṃ kātabbaṃ, rūpaṃ pacchā yathā labhati", "what is immaterial should be worked out first, and material form afterwards, as it is found"),
    (r"arūpe sīlabbataparāmāso natthi", "in the formless world there is no misapprehension of rules and rituals"),
    (r"(tīsupi )?mūlā pucchitabbā", lambda m: "the openings should be asked about" + (" in all three" if m[1] else "")),
    (r"tīṇi(pi)? upanissayā", lambda m: ("all " if m[1] else "") + "three strong-supports"),
    (r"idha nahetupaccayo natthi", "here there is no not-root condition"),
    (r"evaṃ itarepi tīṇi pañhā kātabbā ārammaṇasadisaṃyeva", "in this way the other three questions too should be worked out, just the same as object"),
    (r"adhipatiyāpi anantarepi upanissayepi vibhāgo natthi", "in predominance, proximity and strong-support alike there is no division"),
    (r"arūpaṃyeva paccayaṃ, ekekassa tīṇi tīṇi kātabbā", "the condition is only immaterial; three should be worked out for each one"),
    (r"ārammaṇaṃ ca sahajātaṃ ca upanissayaṃ ca navasupi parivattetabbaṃ", "object, co-arising and strong-support should be interchanged in all nine"),
    (r"evaṃ pañhāvārepi sabbaṃ kātabbaṃ", "in the analysis section too, all of this should be worked out in this way"),
    (r"avasesā pañhā sabbe vitthāretabbā", "all the remaining questions should be expanded"),
    (r"sabbaṃ nīvaraṇaṃ vitthāretabbaṃ", "every hindrance should be expanded"),
    (r"sabbepi nīvaraṇā kātabbā", "all the hindrances should be worked out"),
    (r"purejātaṃ ārammaṇasadisaṃ kusalākusalassa vibhajitabbaṃ", "pre-arising is the same as object; it should be analysed for what is wholesome and unwholesome"),
    (r"evaṃ nīvaraṇamūle tīṇi", "in this way there are three in the series based on a hindrance"),
    (r"nīvaraṇadukassa mātikā idha katā", "the matrix of the hindrance pair has been given here"),
    (r"idha purimā purimāti natthi", 'here there is no "each preceding"'),
    (r"sabbattha purimā purimā kātabbā", '"each preceding" should be worked out in every case'),
    (r"vipāko natthi", "there is no result"),
    (r"ārammaṇasadisā adhipatipaccayā", "the predominance condition is the same as object"),
    (r"purejātampi ārammaṇasadisaṃ", "pre-arising too is the same as object"),
    (r"saṃkhittaṃ, evaṃ vitthāretabbaṃ yathā nīvaraṇadukaṃ, evaṃ paccavekkhitvā kātabbaṃ",
     "abbreviated; this should be expanded in this way, like the hindrance pair; it should be reviewed and worked out in this way"),
    (r"pacchājātā kātabbā", "post-arising should be worked out"),
    (r"mūlaṃ", "the opening"),
    (r"saṃsaṭṭhavāropi sampayuttavāropi nava pañhā kātabbā, rūpaṃ natthi",
     "for the joined section and the association section too, nine questions should be worked out; there is no material form"),
    (r"((?:\w+vārampi )+)(\w+duka)sadisaṃ ninnānākaraṇaṃ",
     lambda m: f"{listed([ref(x[:-4] + 'o') for x in m[1].split()])} are all the same as {pair(m[2][:-1])}, without difference"),
    (r"sabbaṃ vitthāretabbaṃ", "all of this should be expanded"),
    (r"evaṃ itarepi tīṇi (vitthāretabbā|kātabbā)", lambda m: f"in this way the other three too {DO[m[1]]}"),
    (r'"[Gg]anthaniya"nti niyāmetabbaṃ', '"Subject to knots" should be specified'),
    (r"magge nava pañhā kātabbā", "for path, nine questions should be worked out"),
    (r"yāva āvajjanā(?:ya)?( tāva kātabbā| sabbaṃ kātabbaṃ)?", lambda m: ("" if not m[1] else "this should be worked out " if m[1][1] == "t" else "all of this should be worked out ") + "up to adverting"),
]


BIRTH = r"(?P<when>(?:ahetuka)?paṭisandhikkhaṇe|paṭisandhiyā)(?P<too>pi)?(?: (?P<n>ekaṃ|dve|dvepi|tīṇi|tīṇipi))?(?P<do> kātabb(?:aṃ|ā))?(?P<same> paṭiccavārasadisā)?"
MANY_OF = {"ekaṃ": "one", "dve": "two", "dvepi": "both", "tīṇi": "three", "tīṇipi": "all three"}
REMARK += [  # 3-09
    (BIRTH, lambda m: (("for rebirth" if m["when"][-1] == "ā" else WHEN[m["when"]]) + (" too" if m["too"] else "") + (", " + MANY_OF[m["n"]] if m["n"] else "")
                       + (" should be worked out" if m["do"] else "") + ((" in the same way" if m["do"] else ", the same") + " as the dependence section" if m["same"] else ""))),
    (r"(.+sadis(?:aṃ|ā|o))(?:yeva)? ninnān(ākaraṇ)?(?:aṃ|ā)", lambda m: remark(m[1]) + (", without difference" if m[2] else ", with no difference")),
    (r"(evaṃ )?itare dve gaṇanāpi (\w+vāro)pi sabb(?:e kātabbā|aṃ kātabbaṃ)",
     lambda m: f"{'in this way ' if m[1] else ''}the other two counts and {ref(m[2])} should all be worked out"),
    (r"evaṃ itare dvepi gaṇanā kātabbā", "the other two counts too should be worked out in this way"),
    (r"itare dve gaṇanā, imassa sadisāyeva kātabbā", "the other two counts should be worked out in just the same way as this"),
    (r"dvepi gamanā paṭhamagamanasadisaṃ ninnānākaraṇaṃ", "both courses are the same as the first course, without difference"),
    (r"paccayasadisā", "the same as the condition section"),
    (r"purimagamanasadisaṃ", "the same as the previous course"),
    (r"cittasahabhūgamanasadisā", "the same as the course for a state existing together with mind"),
    (r"ekaṃyeva kabaḷīkāraṃ āhāraṃ", "there is only one edible food"),
    (r"ārammaṇādhipati,? sahajātādhipati kātabbā", "object-predominance and co-arising predominance should be worked out"),
    (r"ārammaṇādhipatipi sahajātādhipatipi (imesampi tiṇṇaṃ )?kātabbā",
     lambda m: "both object-predominance and co-arising predominance should be worked out" + (" for these three too" if m[1] else "")),
    (r"tīṇipi ārammaṇādhipati, sahajātādhipatipi kātabbā", "in all three, object-predominance, and co-arising predominance too, should be worked out"),
    (r"ante tīṇi ārammaṇādhipatiyeva", "the three at the end have only object-predominance"),
    (r"tīṇipi garukārammaṇā kātabbā", f"all three should be worked out {WEIGHTY}"),
    (r"ekāyeva adhipati kātabbā", "only one kind of predominance should be worked out"),
    (r"(dvepi|dve) adhipat[iī] (tiṇṇampi )?kātabbā", lambda m: f"{MANY_OF[m[1]]} kinds of predominance should be worked out{' for all three' if m[2] else ''}"),
    (r"tiṇṇampi ekāyeva adhipati", "for all three there is only one kind of predominance"),
    (r"tiṇṇampi ekasadisā", "all three are alike"),
    (r"ime dve(pi)? pūretukāmena (sabbattha )?kātabbā",
     lambda m: f"one who wishes to complete them should work out {'both of these' if m[1] else 'these two'}{' in every case' if m[2] else ''}"),
    (r"pūritvā kātabbaṃ", "this should be completed and worked out"),
    (r"tīṇipi pūretvā kātabbā, cittassāti kātabbā, sampayuttakānañcāti kātabbā",
     'all three should be completed and worked out; "for mind" should be worked out; "and for the associated ones" should be worked out'),
    (r"nava pañhā pañcaviññāṇampi yathā ārammaṇapaccayā evaṃ kātabbaṃ",
     "nine questions, and the five kinds of sense consciousness too, should be worked out in the same way as the object condition"),
    (r"tīsuyeva moho", "there is delusion only in three"),
    (r"tīṇiyeva moho", "only three have delusion"),
    (r"moho", "delusion"),
    (r"(paccayavāre )?pañcaviññāṇampi kātabbaṃ", lambda m: f"{'in the condition section, ' if m[1] else ''}the five kinds of sense consciousness too should be worked out"),
    (r"pañcaviññāṇampi pavesetvā tīṇiyeva moho", "with the five kinds of sense consciousness brought in too, only three have delusion"),
    (r"sabbe pañhā pavattipaṭisandhiyā kātabbā asammohantena", "all the questions should be worked out without confusion, with the course of life and rebirth"),
    (r"evaṃ dve pañhā pavattipaṭisandhi kātabbā", "in this way two questions should be worked out, with the course of life and rebirth"),
    (r"(evaṃ )?(tīṇi|pañca|tiṇṇannaṃ) kātabb(?:āni|ā)", lambda m: f"{'in this way ' if m[1] else ''}{NUMBER[m[2]]} should be worked out"),
    (r"ahetukanti sabbattha niyāmetabbaṃ", '"without roots" should be specified in every case'),
    (r'"[Aa]hetuka"nti niyāmetabbaṃ', '"Without roots" should be specified'),
    (r"ekaṃyeva mohaṃ mūlapade", "there is only one delusion, in the first item"),
    (r"pañhāghaṭanā natthi", "there are no combinations of questions"),
    (r"(sabbe )?navapi pañhā( kātabbā)?", lambda m: "all nine questions" + (" should be worked out" if m[2] else "")),
    (r"navapi pañhā (\w+duk)asadisā", lambda m: f"all nine questions are the same as {pair(m[1])}"),
    (r"(\w+duk)asadisā", lambda m: f"the same as {pair(m[1])}"),
    (r"(\w+duk)aṃ yathā (\w+duk)aṃ evaṃ kātabbaṃ", lambda m: f"{pair(m[1])} should be worked out in the same way as {pair(m[2])}"),
    (r"yathā (\w+duk)aṃ,? evaṃ imaṃ dukaṃ kātabbaṃ", lambda m: f"this pair should be worked out in the same way as {pair(m[1])}"),
    (r"yathā (\w+duk)aṃ, evaṃ imampi dukaṃ", lambda m: f"this pair too is like {pair(m[1])}"),
    (r"yathā (\w+duk)asadisaṃ", lambda m: f"the same as in {pair(m[1])}"),
    (r"yathā (\w+duk)e ārammaṇaṃ evaṃ kātabbaṃ", lambda m: f"this should be worked out in the same way as object in {pair(m[1])}"),
    (r"yathā anulome labbhati evaṃ kātabbaṃ", "this should be worked out as it is found in the positive method"),
    (r"tīṇi moho yathā (\w+duk)e evameva kātabbā", lambda m: f"the three with delusion should be worked out just as in {pair(m[1])}"),
    (r"imaṃ (\w+duk)aṃ paccayavāre ārammaṇasadisaṃ", lambda m: f"this {pair(m[1])[4:]} is the same as object in the condition section"),
    (r"channampi imesaṃ pañcaviññāṇamūlā kātabbā", "the questions based on the five kinds of sense consciousness should be worked out for all six of these"),
    (r"paccayavārassa pañcaviññāṇaṃ channampi mūlā kātabbā",
     "the five kinds of sense consciousness of the condition section, and the openings of all six, should be worked out"),
    (r"sabbe mahābhūte tīṇiyeva moho", "with all the great elements, only three have delusion"),
    (r"sabbaṃ kātabbaṃ", "all of this should be worked out"),
    (r"sabbaṃ paṭisandhiyaṃ kātabbaṃ", "all of this should be worked out for rebirth"),
    (r"sahajātaṃ purejātampi", "co-arising, and pre-arising too"),
    (r"nocittasahabhū mūlaṃyeva labbhati", "only the opening with a state not existing together with mind is found"),
    (r"tīṇipi ninnānākaraṇaṃ", "all three are without difference"),
    (r"imampi ekaṃ kabaḷīkāraāhārasadisaṃ", "this one too is the same as edible food"),
    (r"tīṇipi pacchājātā", "all three are post-arising"),
    (r"tīṇipi sahajātā", "all three are co-arising"), (r"tīṇipi sahajātā, nānākkhaṇikā", "all three are co-arising, and from a different moment"),
    (r"nānākkhaṇikā", "from a different moment"),
    (r"ekamūlānaṃ ekā ghaṭanā", "for those with one opening, one combination"),
    (r"vuṭṭhānaṃ natthi", "there is no emergence"),
    (r"iminākāreneva pacchājāto vitthāretabbo", "post-arising should be expanded in just this way"),
    (r"paccayavārasadisaṃ paṭisandhipi pavattipi kātabbā sabbesampi pañhānaṃ",
     "for all the questions, rebirth and the course of life too should be worked out in the same way as the condition section"),
    (r"(anuloma|paccanīya)gaṇanā kātabbā", lambda m: f"the {METHODS[m[1]].replace(' ', '-')} count should be worked out"),
    (r"(anuloma|paccanīya)ṃ", lambda m: "the " + METHODS[m[1]]),
    (r"arūpaṃ sabbaṃ uddharitabbaṃ", "all that is immaterial should be extracted"),
    (r"mahābhūtā chasupi pañhesu kātabbā", "the great elements should be worked out in all six questions"),
    (r"adhipatiyā tīsu natthi", "for predominance they are not found in three"),
    (r"sabbe mahābhūtā paṭiccasadisaṃ", "all the great elements are the same as dependence"),
    (r"purejātasadisaṃ purejātaṃ kātabbaṃ", "pre-arising should be worked out in the same way as for the pre-arising condition"),
    (r"idha atthi sabbaṭṭhāne sahajātaṃ paccayavārasadisaṃ", "here, for presence, co-arising is in every place the same as in the condition section"),
    (r"purejātaṃ purejātasadisaṃ", "pre-arising is the same as for the pre-arising condition"),
    (r"pacchājātaṃ pacchājātasadisaṃ kātabbaṃ", "post-arising should be worked out in the same way as for the post-arising condition"),
    (r"sahajātapaccayavārasadisaṃ", "the same as co-arising in the condition section"),
    (r"paṭhamagamanasadisaṃyeva", "just the same as the first course"),
    (r"sabbe padā (?:paṭhamaghaṭanānayena vibhajitabbā|vibhajitabbā paṭhamaghaṭanānayena)", "all the items should be analysed by the method of the first combination"),
    (r"evaṃ tīṇi noupādāmūlake", "in this way there are three in the series based on a state that is not derived"),
    (r"(noupādāmūlake )?tīṇipi paṭiccasadisā", lambda m: f"{'in the series based on a state that is not derived, ' if m[1] else ''}all three are the same as dependence"),
    (r"paṭhamasseva rūpajīvitindriyaṃ", "the material faculty of life is only for the first"),
    (r"itaresu natthi", "in the others there is none"),
    (r"yāva utusamuṭṭhānaṃ", "up to what is produced by temperature"),
    (r"yathā nikkhittapadāni (vibhajitabbāni|vitthāretabbāni)( paripuṇṇāni)?",
     lambda m: f"the items {should(m[1])}{' complete,' if m[2] else ''} as they were laid down"),
]
REMARK += [  # 3-10
    (r"yāva kāyaviññāṇaṃ", "up to body-consciousness"),
    (r"rūpaṃ natthi", "there is no material form"),
    (r"sabb(aṃ|e) cakk(?:aṃ|ā) kātabb(?:aṃ|ā)", lambda m: ("the whole cycle" if m[1] == "aṃ" else "all the cycles") + " should be worked out"),
    (r"rūpaṃ chaḍḍetabbaṃ", "material form should be left out"),
    (r"navapi pañhā arūpe dve upādānā", "all nine questions; in the formless world there are two kinds of clinging"),
    (r'sahajātavāro paṭiccavārasadiso vibhajantena diṭṭhupādānaṃ "sahajātaṃ kāmupādāna"nti kātabbaṃ',
     'the co-arising section is the same as the dependence section; one who analyses it should work out "co-arising with clinging to views, clinging to sensual pleasures"'),
    (r"ārammaṇe noupādānamūlake pañcāyatanaṃ ca vatthuṃ ca kātabbā",
     "for object, in the series based on a state that is not clinging, the five bases and the physical base should be worked out"),
    (r"paccayasadisaṃ", "the same as the condition section"),
    (r"ekoyeva kabaḷīkāro āhāro", "there is only one edible food"),
    (r"rūpajīvitindriyaṃ ekaṃyeva", "there is only one material faculty of life"),
    (r"sahajātasadisaṃ sahajātaṃ vibhajitabbaṃ, purejātasadisaṃ purejātaṃ",
     "co-arising should be analysed in the same way as for the co-arising condition, and pre-arising in the same way as for the pre-arising condition"),
    (r"(imesu )?sahajātaṃ sahajātasadisaṃ, purejātaṃ purejātasadisaṃ",
     lambda m: ("in these, " if m[1] else "") + "co-arising is the same as for the co-arising condition, and pre-arising the same as for the pre-arising condition"),
    (r"yathā (\w+duk)aṃ,? evaṃ kātabbaṃ", lambda m: f"this should be worked out in the same way as {pair(m[1])}"),
    (r"itare dve gaṇanāpi kātabbā", "the other two counts too should be worked out"),
    (r"ārammaṇapaccayamhi pañca viññāṇā kātabbā", "in the object condition, the five kinds of sense consciousness should be worked out"),
    (r"arūpaṃyeva( kātabbaṃ)?", lambda m: "only what is immaterial" + (" should be worked out" if m[1] else "")),
    (r"imesu catūsupi yathā kammapaccaye diṭṭhigatavippayutto lobho dassito evaṃ dassetabbo",
     "in all four of these, greed dissociated from wrong view should be shown in the same way as it was shown in the action condition"),
    (r"cattāri cattāri pañhā", "there are four questions each"),
    (r"yathā (\w+duk)aṃ evaṃ ((?:\w+vāropi )+)kātabbā, ninnānākaraṇā, āmasanaṃ nānākaraṇaṃ",
     lambda m: f"{listed([ref(x[:-2]) for x in m[2].split()])} should all be worked out in the same way as {pair(m[1])}, without difference; the reference differs"),
    (r"itare dve (\w+duk)asadisā", lambda m: f"the other two are the same as {pair(m[1])}"),
    (r"heṭṭhā adhipati tīṇi, (\w+duk)asadisā", lambda m: f"the first three for predominance are the same as {pair(m[1])}"),  # heṭṭhā: earlier in the text (see ^7-35-124 below)
    (r"avasesā dvepi ārammaṇādhipati, sahajātādhipatipi (\w+duk)asadisā",
     lambda m: f"the remaining two, with both object-predominance and co-arising predominance, are the same as {pair(m[1])}"),
    (r"ghaṭanā adhipati tīṇi", "for the combination, predominance has three"),
    (r"sabbe paccayā (\w+duk)asadisā", lambda m: f"all the conditions are the same as {pair(m[1])}"),
    (r"upādāniye lokuttaraṃ natthi, paccanīyampi itare dve gaṇanāpi upādānadukasadisaṃ",
     "in what is subject to clinging there is no supramundane state; the negative method and the other two counts too are the same as the clinging pair"),
    (r"āmasanaṃ nānākaraṇaṃ upādānadukasadisaṃ nava pañhā", "the reference differs; nine questions, the same as the clinging pair"),
    (r"evaṃ sabbepi vārā vitthāretabbā", "all the sections should be expanded in this way"),
    (r"(ghaṭane )?tīṇipi( kātabbā)?", lambda m: ("in the combination, " if m[1] else "") + "all three" + (" should be worked out" if m[2] else "")),
    (r"tīsupi dvepi adhipati kātabbā", "in all three, both kinds of predominance should be worked out"),
    (r"ghaṭanādhipatipi tīṇi", "combination-predominance too has three"),
    (r"tīṇi ghaṭanupanissayepi tīṇi", "three; in combination strong-support too there are three"),
    (r"evaṃ navapi kātabbā, ekekassa mūle tīṇi tīṇi pañhā", "all nine should be worked out in this way; there are three questions in the series based on each one"),
]
ALL = r"((?:\w+vāropi )+)"


def all_(s):
    return listed([ref(x[:-2]) for x in s.split()])


REMARK += [  # 4-01
    (r"arūpe dosamūlakaṃ natthi", "in the formless world there is no series based on hatred"),
    (r"ārammaṇapaccaye nokilesamūle pañca viññāṇā kātabbā",
     "in the object condition, in the series based on a state that is not a defilement, the five kinds of sense consciousness should be worked out"),
    (r"evaṃ nahetupañhā cattāri kātabbā", "in this way four not-root questions should be worked out"),
    (r"yathā (@duk)aṃ,? evaṃ ninnānākaraṇaṃ", lambda m: f"this is like {pair(m[1])}, without difference"),
    (r"(@duk)aṃ (@duk)asadisaṃ", lambda m: f"{pair(m[1])} is the same as {pair(m[2])}"),
    (rf"evaṃ {ALL}(@duk)asadisā", lambda m: f"in this way {all_(m[1])} are all the same as {pair(m[2])}"),
    (r"āmasanaṃ (ni)?n?nānaṃ", lambda m: "the reference has no difference" if m[1] else "the reference is different"),
    (r"evaṃ cattāri, (@duk)asadisaṃ", lambda m: f"in this way there are four, the same as {pair(m[1])}"),
    (r"evaṃ cattāri", "in this way there are four"),
    (r"evaṃ (@duk)aṃ vitthāretabbaṃ, (@duk)asadisaṃ ninnānākaraṇaṃ, āmasanaṃ ninnānaṃ",
     lambda m: f"{pair(m[1])} should be expanded in this way, the same as {pair(m[2])}, without difference; the reference has no difference"),
    (r"evaṃ (@duk)aṃ vitthāretabbaṃ, yathā (@duk)assa anulomapaṭiccavāro",
     lambda m: f"{pair(m[1])} should be expanded in this way, like the positive dependence section of {pair(m[2])}"),
    (r"ghaṭanārammaṇāpi (@duk)asadisā", lambda m: f"object in the combination too is the same as {pair(m[1])}"),
    (r"itare dvepi (@duk)asadisā", lambda m: f"the other two are both the same as {pair(m[1])}"),
    (r"ghaṭanādhipatipi", "combination-predominance is too"),
    (r"itare dve anantarā (@duk)asadisā", lambda m: f"the other two for proximity are the same as {pair(m[1])}"),
    (r"ghaṭanānantarampi sabbe paccayā (@duk)asadisā", lambda m: f"proximity in the combination, and all the conditions, are the same as {pair(m[1])}"),
    (r"upanissaye lokuttaraṃ natthi", "in strong-support there is no supramundane state"),
    (r"idaṃ dukaṃ (@duk)asadisaṃ", lambda m: f"this pair is the same as {pair(m[1])}"),
    (r"itarepi (tīṇi|pañhā) kātabbā", lambda m: f"the other {'three' if m[1][0] == 't' else 'questions'} too should be worked out"),
    (r"dve adhipati tīṇipi kātabbā, itare dvepi tīṇi kātabbā",
     "the two kinds of predominance should be worked out in all three; in the other two too, three should be worked out"),
    (r"navapi( kātabbā)?", lambda m: "all nine" + (" should be worked out" if m[1] else "")),
    (r"purejātapaccayo pacchājātapaccayopi natthi", "there is no pre-arising condition, and no post-arising condition"),
    (r"tīṇiyeva padā kātabbā", "only three items should be worked out"),
    (r"sabbe vārā", "all the sections"),
    (r"paccayavārapaccanīye nahetupaccaye uddhaccasahagate tīṇi",
     "in the negative method in the condition section, in the not-root condition, there are three for what is accompanied by restlessness"),
    (r"moho uddharitabbo", "delusion should be extracted"),
    (r"sabbepi vārā (@duk)asadisā", lambda m: f"all the sections are the same as {pair(m[1])}"),
    (r"uddhaccapaccanīyampi nānaṃ", "the negative method with restlessness too is different"),
    (r"(@duk)asadisā bhāvanā ninnānākaraṇā", lambda m: f"development is the same as {pair(m[1])}, without difference"),
    (r"sabbapaccayā (@duk)asadisā, bhāvanā ninnānākaraṇā", lambda m: f"all the conditions are the same as {pair(m[1])}; development is without difference"),
    (r"paccanīyavibhaṅgo (@duk)asadiso vibhajitabbo", lambda m: f"the exposition of the negative method should be analysed in the same way as {pair(m[1])}"),
    (r"evaṃ tīṇi gaṇanāpi gaṇetabbā", "the three counts too should be counted in this way"),
    (r"avasesesu dvīsu anantarūpanissayo, pakatūpanissayo", "in the remaining two, proximity strong-support, natural strong-support"),
    (r"vatthupurejātaṃ saṃkhittaṃ", "pre-arising physical base is abbreviated"),
    (r"uddhaccasahagato moho vicikicchāsahagatamohaṭṭhāne ṭhapetabbo",
     "delusion accompanied by restlessness should be put in the position of delusion accompanied by doubt"),
    (r"ārabbha (@duk)asadisā", lambda m: f'with "as object", the same as {pair(m[1])}'),
    (r"ghaṭanārammaṇā tīṇipi kātabbā", "for object in the combination, all three should be worked out"),
    (r"ghaṭanūpanissayāpi tīṇipi kātabbā", "for strong-support in the combination too, all three should be worked out"),
    (r"anantarapaccaye nabhāvanāya pahātabbahetukakāraṇā vicikicchāsahagato moho na kātabbo, uddhaccasahagato moho kātabbo",
     "in the proximity condition, on account of the state with no roots to be abandoned by development, delusion accompanied by doubt should not be worked out; "
     "delusion accompanied by restlessness should be worked out"),
    (r"nabhāvanāya pahātabbabhājanakāraṇe nānākkhaṇikā labbhati",
     "in the analysis of what is not to be abandoned by development, volition from a different moment is found"),
    (r"yathā (@duk)aṃ evaṃ bhāvanāya pahātabbahetukapaccayāpi paccanīyāpi vibhāgopi gaṇanāpi ninnānākaraṇā",
     lambda m: f"as in {pair(m[1])}, so the conditions, the negative method, the division and the counts for roots to be abandoned by development are all without difference"),
    (r"parantena sakabhaṇḍachandarāgopi kātabbo", "at the end, desire and lust for one's own goods should be worked out too"),
    (r'parantena "sakabhaṇḍachandarāgo"ti kātabbaṃ', 'at the end, "desire and lust for one\'s own goods" should be worked out'),
    (r"savitakkamūlakā avasesā dve pañhā kātabbā, ahetukaṃ ninnānaṃ",
     "the remaining two questions based on a state with thinking should be worked out; what is without roots has no difference"),
    (r"avasesā dve pañhā hetupaccayasadisā ninnānā", "the remaining two questions are the same as the root condition, with no difference"),
    (r"ahetukanti niyāmetabbaṃ", '"without roots" should be specified'),
    (r"paṭisandhiyāpi pavattisadisāyeva", "for rebirth too, they are just the same as in the course of life"),
    (r'"[Aa]hetukā"ti niyāmetabbā tīṇiyeva', 'only three should be specified as "without roots"'),
    (r"yathā paṭiccavāre hetupaccayasadisāyeva pañhā pañcaviññāṇā atirekā moho vitakkaṃ",
     "the questions are just the same as the root condition in the dependence section; the five kinds of sense consciousness, delusion and thinking are additional"),
    (r"evaṃ cha pañhā kātabbā anulomasadisā, ahetukāti niyāmetabbā, tīṇiyeva, moho uddharitabbo",
     'in this way six questions should be worked out, the same as the positive method; they should be specified as "without roots", only three; delusion should be extracted'),
    (r"heṭṭhā likhitaṃ lekhaṃ iminā kāraṇena daṭṭhabbaṃ", "the text written earlier should be understood by this method"),  # it stands earlier (^7-35-122)
    (r"tīṇipi upanissayā sabbattha kātabbā", "all three strong-supports should be worked out in every case"),
    (r"dutiyavāre likhitapadā sabbe kātabbā", "all the items written in the second pass should be worked out"),
    (r"dutiyavārasadisaṃ", "the same as the second pass"),
    (r"(tīṇi|itare dve), pacchājātā", "three, post-arising"),
    (r"sahajātāpi nānākkhaṇikāpi kātabbā(… dve nānākkhaṇikā)?", lambda m: "both co-arising and from a different moment should be worked out" + ("… two from a different moment" if m[1] else "")),
    (r"paṭisandhikkhaṇe sahajātāpi dvepi kātabbā", "at the moment of rebirth, both co-arising ones too should be worked out"),
    (r"idha magge cattāri kātabbāni", "here, for path, four should be worked out"),
    (r"savicāraduke imaṃ nānākaraṇaṃ", "this is the difference in the with-holding-the-thought pair"),
    (r"yathā savitakkadukaṃ sabbattha, evaṃ sappītikadukaṃ kātabbaṃ, sabbattha pavattipaṭisandhi navapi pañhā",
     "the with-rapture pair should be worked out in every case in the same way as the with-thinking pair; in every case there are all nine questions, with the course of life and rebirth"),
    (r"yāva asaññasattāpi", UP_TO + " too"),
    (r"yathā savitakkaduke anulomapaccayavāraṃ, evaṃ pavattipaṭisandhi nava pañhā paripuṇṇā pīti ninnānākaraṇā",
     "as in the positive condition section in the with-thinking pair, so the nine questions are complete, with the course of life and rebirth; rapture is without difference"),
    (r"pavattipaṭisandhi kātabbā paṭiccavārasadisā, yāva asaññasattā",
     f"the course of life and rebirth should be worked out in the same way as the dependence section, {UP_TO}"),
    (r"anulomasadisā nava pañhā, pavattiyeva paṭisandhi natthi, ekoyeva moho",
     "nine questions, the same as the positive method; there is only the course of life, and no rebirth; there is only one delusion"),
    (r"paccanīyavibhaṅgagaṇanāpi (@duk)asadisā", lambda m: f"the exposition and the count of the negative method too are the same as {pair(m[1])}"),
    (r"yadipi na sameti imaṃ anulomaṃ paccavekkhitvā gaṇetabbaṃ, itare dve gaṇanā gaṇetabbā",
     "if it does not agree, it should be counted after reviewing this positive method; the other two counts should be counted"),
    (r"evaṃ (@duk)aṃ vitthāretabbaṃ", lambda m: f"{pair(m[1])} should be expanded in this way"),
    (r"yathā (@duk)assa anulomapaṭiccavāro", lambda m: f"like the positive dependence section of {pair(m[1])}"),
    (r"yathā sappītike nahetupaccayasadisaṃ, ninnānaṃ sabbatthameva nava pañhā",
     "the same as the not-root condition for a state with rapture, with no difference; everywhere there are nine questions"),
    (r"paccayavāre pavattipi paṭisandhipi vitthāretabbā, yathā sappītikadukapaccayavārapaccanīyepi pavatte vatthu ca vitthāretabbaṃ, yathā sappītikaduke ekoyeva moho, "
     r"evaṃ itare dve gaṇanāpi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi yathā sappītikadukaṃ, evaṃ kātabbaṃ",
     "in the condition section, both the course of life and rebirth should be expanded; the physical base in the course of life should be expanded too, as in the negative method "
     "in the condition section of the with-rapture pair; there is only one delusion, as in the with-rapture pair; in this way the other two counts, the support section, "
     "the joined section and the association section should all be worked out in the same way as the with-rapture pair"),
    (r"ārammaṇepi adhipatiyāpi (@duk)asadisā, sukhanti nānākaraṇaṃ", lambda m: f'for both object and predominance, they are the same as {pair(m[1])}; the difference is "happiness"'),
    (r"tīṇipi (@duk)asadisā", lambda m: f"all three are the same as {pair(m[1])}"),
    (r"(tīṇi upanissayā )?dutiyagamanasadis(?:aṃ|ā)", lambda m: ("three strong-supports, " if m[1] else "") + "the same as the second course"),
    (r"cha kammāni cattāri sahajātāpi nānākkhaṇikāpi kātabbā, dve nānākkhaṇikā",
     "there are six actions: four should be worked out as both co-arising and from a different moment, and two as from a different moment"),
    (r"cattāri sahajātā nānākkhaṇikā kātabbā, dve nānākkhaṇikā ca", "four should be worked out as co-arising and from a different moment, and two as from a different moment"),
    (r"evaṃ paccanīyavibhaṅgopi gaṇanāpi (@duk)asadisaṃ kātabbaṃ, yadipi vimati atthi anulomaṃ passitvā gaṇetabbaṃ",
     lambda m: f"in this way the exposition of the negative method and the count should both be worked out in the same way as {pair(m[1])}; "
               "if there is any doubt, this should be counted after looking at the positive method"),
    (r"anulome navapi pañhā", "in the positive method there are all nine questions"),
    (r"yathā savitakkadukasadisaṃ paccayavāre nānākaraṇaṃ", "the difference in the condition section is the same as in the with-thinking pair"),
    (r'"[Uu]pekkha"nti navapi pañhā kātabbā, paṭisandhipavattipi vatthupi',
     'all nine questions should be worked out with "equanimity", with rebirth and the course of life, and the physical base too'),
    (r"evaṃ navapi pañhā pavattipaṭisandhiyo yathā (@duk)assa evaṃ kātabbā",
     lambda m: f"in this way all nine questions, with the course of life and rebirth, should be worked out in the same way as for {pair(m[1])}"),
    (r"pavatte vatthupi kātabbā", "in the course of life, the physical base too should be worked out"),
    (r"yathā (@duk)aṃ (\w+vāro) evaṃ kātabbo", lambda m: f"{ref(m[2])} should be worked out in the same way as {pair(m[1])}"),
    (r"evaṃ pañca pañhā yathā (@duk)e evaṃ kātabbā", lambda m: f"in this way five questions should be worked out in the same way as in {pair(m[1])}"),
    (r"evaṃ cattāri pañhā yathā (@duk)assa", lambda m: f"in this way there are four questions, as for {pair(m[1])}"),
    (r'yathā (@duk)aṃ evaṃ ārammaṇampi adhipatipi vitthāretabbā, "upekkhā"ti nānaṃ',
     lambda m: f'object and predominance should both be expanded in the same way as {pair(m[1])}; the difference is "equanimity"'),
    (r"imāni paccayāni sappītikakaraṇena vibhajitabbāni", "these conditions should be analysed in the way that was done for a state with rapture"),
    (r"evaṃ paccanīyavibhaṅgopi itare tīṇi gaṇanāpi (@duk)asadisā kātabbā",
     lambda m: f"in this way the exposition of the negative method and the other three counts too should be worked out in the same way as {pair(m[1])}"),
    (r"(itare dve|avasesā tīṇi) pākatikā", lambda m: f"the {'other two' if m[1][0] == 'i' else 'remaining three'} are as usual"),
    (r"avasesā gaṇanāpi sahajātavāropi kātabbo", "the remaining counts and the co-arising section too should be worked out"),
    (r'suddhake arūpamissake ca "vipāka"nti niyāmetabbaṃ, rūpamissake natthi',
     '"resultant" should be specified in the plain case and in the case mixed with what is immaterial; there is none in the case mixed with material form'),
    (r'suddhike arūpe ca missake ca "vipāka"nti niyāmetabbaṃ', '"resultant" should be specified in the plain immaterial case and in the mixed case'),
    (r"nakāmāvacaraṃ paṭiccavārasadisaṃ ninnānaṃ, idha sabbe mahābhūtā kātabbā",
     "a state that is not of the sense sphere is the same as the dependence section, with no difference; here all the great elements should be worked out"),
    (r"itare pañcapi pañhā, anulomaṃ kātabbaṃ", "there are all the other five questions; the positive method should be worked out"),
    (r"yāva ajjhattikaṃ mahābhūtaṃ", "up to the internal great element"),
    (r"yathā cūḷantaraduke lokiyadukaṃ", "like the mundane pair in the lesser intermediate pairs"),
    (r"evaṃ imampi dukaṃ kātabbaṃ", "this pair too should be worked out in this way"),
    (r"(@duk)asadisā kātabbā(, āmasanā nānāpadāyeva)?",
     lambda m: f"they should be worked out in the same way as {pair(m[1])}" + ("; the references are just different items" if m[2] else "")),
    (r"pañcapi pañhā kātabbā", "all five questions should be worked out"),
    (rf"yathā (@duk)aṃ evaṃ {ALL}kātabbā, ninnānākaraṇaṃ āmasanaṃ nānaṃ",
     lambda m: f"{all_(m[2])} should all be worked out in the same way as {pair(m[1])}, without difference; the reference is different"),
    (r"yathā cūḷantaraduke lokiyadukasadisaṃ", "the same as the mundane pair in the lesser intermediate pairs"),
    (r"pañca pañhā (@duk)asadisā, anulomapaṭiccasadisā", lambda m: f"five questions, the same as {pair(m[1])}, the same as dependence in the positive method"),
    (r"yathā (@duk)assa paccayavāropi evaṃ kātabbo", lambda m: f"the condition section too should be worked out in the same way as for {pair(m[1])}"),
    (r"saṃsaṭṭhavārepi dve pañhā kātabbā sabbattha", "in the joined section too, two questions should be worked out in every case"),
    (r"anulomamātikā gahetabbā", "the positive matrix should be taken"),
]
SECS = r"(?P<secs>(?:\w+vār(?:o|ā|e|aṃ|am)?(?:pi)?(?:…pe… |… | ))+)(?P<also>sabbattha )?"  # sahajātavāropi…pe… pañhāvāropi
ITEM = {"kusala": "the wholesome item", "akusala": "the unwholesome item", "abyākata": "the indeterminate item"}
PART = r"(?P<duk>\w+(?: pahātabba(?:hetuka)?)?duk)a(?P<item>kusala|akusala|abyākata)?"  # cittadukakusala(sadisaṃ)


def part(m):
    """cittadukakusala(sadisaṃ): the wholesome item in the mind pair"""
    x = pair(re.sub("^saṃkilesasaṃ", "kilesasaṃ", m["duk"].replace(" ", "")))
    return f"{ITEM[m['item']]} in {x}" if m["item"] else x


def secs(m):
    """sahajātavāropi…pe… pañhāvāropi: the co-arising section…pe… and the analysis section"""
    xs = re.findall(r"(\w+vār)(\w*)(…pe… |… | )", m["secs"])
    where = all(e in ("epi", "e") for _, e, _ in xs)
    out = ""
    for k, (x, _, mark) in enumerate(xs):
        last = k == len(xs) - 1
        out += ("and " if last and k else "") + ("in " if where else "") + ref(x[0].lower() + x[1:] + "o")
        out += "" if last else " " if mark == " " and k == len(xs) - 2 else ", " if mark == " " else mark
    return where, out


def all_sections(m):
    """what is said of the sections: one in every case; to be expanded; the same as the dependence section"""
    where, xs = secs(m)
    every, do, like, n = " in every case" if m["also"] else "", m["do"], m["like"], m["n"]
    if where:  # in the co-arising section…pe… and in the analysis section too
        if n:
            return f"{xs} too there {'is' if n == 'ekaṃ' else 'are'} {NUMBER[n]}{every}" + (f", the same as {like_what(like)}" if like else "")
        return f"{xs} too, this {should(do)}{every}" + fail_if(like)
    both = "all " * (xs.count(",") > 1)
    if like:
        return f"{xs} {f'should {both}be expanded in the same way' if do else f'are {both}the same'} as {like_what(like)}{every}" + fail_if(n)
    if do:
        return f"{xs} should {both}be {'worked out' if do[0] == 'k' else 'expanded'}{every}" + fail_if(n)
    return fail(m[0])


def fail_if(x):
    return fail(x) if x else ""


def like_what(s):
    """paṭiccavāra, kusalattika, sappaccayakusala (the with-conditions pair), lokiyadukaabyākata"""
    if s.endswith("vāra"):
        return ref(s[:-1] + "o")
    if s == "sappaccayakusala":
        return "a wholesome state with conditions"
    m = re.fullmatch(PART, s)
    return part(m) if m else pair_or_triad(s)


def pair_or_triad(s):
    return "the " + low_name(TOPIC[cap(s) + "ṃ"]) if cap(s) + "ṃ" in TOPIC else fail(s)


def for_state(s):
    """kāmāvacare: for a state of the sense sphere; noupādānamūlake: in the series based on a state that is not clinging"""
    if s in ("dassane", "nadassane"):
        return "for seeing" if s[0] == "d" else "for not-seeing"
    if s == "dassanamūlakaṃ":
        return "in the series based on seeing"
    m = re.fullmatch(r"(.+?)mūl(?:ake|e|akaṃ)", s)
    if m:
        return "in the series based on " + (state(m[1] + "ṃ", "acc") or like_state(m[1]))
    if s in ("arūpe", "naarūpe"):  # 4-13: short for arūpāvacare
        return "for " + like_state({"a": "arūpāvacara", "n": "naarūpāvacara"}[s[0]])
    return "for " + like_state(s[:-1] + "a") if s[-1] == "e" else fail(s)


def counted(m):
    """kāmāvacare sahajātādhipatiyeva; nadassane dve"""
    w = for_state(m["state"])
    return f"{NUMBER[m['n']]} {w}" if m["n"] else f"{w}, {'only ' if m['only'] else ''}{LABEL[m['label']]}"


REMARK += [  # 4-02 to 4-14
    (r"yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi [gn]aṇitaṃ,? evaṃ gaṇetabbaṃ",
     "this should be counted in the same way as the positive, negative, positive-negative and negative-positive methods of the analysis section were counted in the wholesome triad"),
    (r"yathā kusalattike pañhāvāraṃ,? evaṃ vitthāretabbaṃ", "this should be expanded in the same way as the analysis section in the wholesome triad"),
    (r"(anuloma|paccanīya|anulomapaccanīya|paccanīyānuloma)ṃ", lambda m: "the " + METHOD[m[1][:-1]]),
    (r"imamhi dukatike ((?:\w+vārampi )+)(anuppannampi uppādīpi|atītampi anāgatampi) natthi",
     lambda m: f"in this pair and triad there is no {listed([ref(x[:-4] + 'o')[4:] for x in m[1].split()]).replace(' and ', ' or ')}, and no {'state that has not arisen or that is bound to arise' if m[2][2] == 'u' else 'past or future state'}"),
    (r"ajjhattabahiddhā na labbhanti", "states that are both internal and external are not found"),
    (r"kenaci viññeyyaṃ akusalampi kenaci viññeyyaṃ abyākatampi kenaci viññeyyakusalasadisaṃ vitthāretabbaṃ",
     "an unwholesome state and an indeterminate state that can be known in some ways should both be expanded in the same way as a wholesome state that can be known in some ways"),
    (r"anuloma paccanīyaṃ", "the positive-negative method"),
    (SECS + r"(?:(?P<n>(?!paṭicca|sapp|vitth|kātabb|sadis|lokiya)\w+?)(?: |$))?(?:(?P<like>\w+?)sadis(?:aṃ|ā)(?: |$))?(?P<do>vitthāretabb\w+|kātabb\w+)?", lambda m: all_sections(m)),
    (SECS + r"sadisā", lambda m: f"{secs(m)[1]} are the same{' in every case' if m['also'] else ''}"),
    (SECS + r"vitthāretabbaṃ lokiyadukaabyākatasadisaṃ", lambda m: f"{secs(m)[1]} should be expanded in every case, the same as {like_what('lokiyadukaabyākata')}"),
    (r"(?P<like>\w+)sadisaṃ " + SECS + r"vitthāretabbaṃ", lambda m: f"{secs(m)[1]} should be expanded in the same way as {like_what(m['like'][0].lower() + m['like'][1:])}"),
    (r"(\w+vār)ādi vitthāretabbo", lambda m: f"{ref(m[1] + 'o')} and the rest should be expanded"),
    (PART + r"sadisaṃ(?P<do> vitthāretabbaṃ)?", lambda m: f"this should be expanded in the same way as {part(m)}" if m["do"] else f"the same as {part(m)}"),
    (r"imaṃ gamanaṃ " + PART + "sadisaṃ", lambda m: f"this course is the same as {part(m)}"),
    (r"yathā (?:(?P<in>\w+duke) )?" + PART + r"sadisaṃ", lambda m: f"the same as {part(m)}" + (f" in {pair(m['in'][:-1])}" if m["in"] else "")),
    (r"tattakā eva pañhā", "there are just as many questions"),
    (r"ettakāyeva pañhā heṭṭhuparikaṃ parivattanti", "there are just this many questions, with the lower and the upper changing places"),
    (r"lokiyalokuttara(duka|gamana)(?P<item>kusala)?sadisaṃ",
     lambda m: "the same as " + (ITEM["kusala"] + " in " if m["item"] else "") + ("the mundane-supramundane pair" if m[1] == "duka" else "the course for mundane and supramundane states")),
    (r"yathā cūḷantaraduke lokiyadukagamanaṃ, evaṃ imampi ñātabbaṃ", "this too should be understood in the same way as the course of the mundane pair in the lesser intermediate pairs"),
    (r"yathā cetasikadukamūlā tīṇi gamanā, evaṃ imepi tīṇi gamanā kātabbā", "these three courses too should be worked out in the same way as the three courses based on the mental-factor pair"),
    (r"yathā cittasampayuttadukaṃ abyākatasadisaṃ", "the same as the indeterminate item in the associated-with-mind pair"),
    (r"oghagocchakampi yogagocchakampi āsavagocchakakusalattikasadisaṃ", "the flood cluster and the yoke cluster are both the same as the taint cluster and wholesome triad"),
    (r"kusalampi akusalampi abyākatampi " + PART + "sadisaṃ", lambda m: f"the wholesome, the unwholesome and the indeterminate are all the same as {part(m)}"),
    (r"evaṃ sabbattha akusalaṃ vitthāretabbaṃ", "the unwholesome should be expanded in this way in every case"),
    (r"sabbattha vitthāretabbaṃ", "this should be expanded in every case"),
    (r"yathā sappaccayaṃ (kusal|akusal)aṃ, evaṃ (vitthāretabbaṃ|kātabbaṃ)",
     lambda m: f"this should be {'worked out' if m[2][0] == 'k' else 'expanded'} in the same way as {an(ADJ[m[1]].format('state'))} with conditions"),
    (r"sappaccayasadisaṃ vitthāretabbaṃ", "this should be expanded in the same way as a state with conditions"),
    (r"appaccayampi asaṅkhatampi sanidassanampi na labbhati", "what is without conditions, what is unconditioned and what is visible are not found"),
    (r"tadārammaṇāyeva labbhanti", "only registrations are found"),
    (r"sahajātādhipatiyeva labbhati", "only co-arising predominance is found"),
    (r"(\w+(?:paccayo|ādhipati)) natthi", lambda m: f"there is no {LABEL[m[1]] if m[1] in LABEL else name(m[1][:-7])}"),
    (r"pañhāvārepi imesaṃ tiṇṇannaṃ hetupaccayo natthi", "in the analysis section too there is no root condition for these three"),
    (r"itare dve anantarūpanissayo pakatūpanissayoyeva", "the other two have only proximity strong-support and natural strong-support"),
    (r"sahajātakammameva", "only co-arising action"),
    (r"sabbe paccayā kātabbā", "all the conditions should be worked out"),
    (r"nahetuyāpi kattabbaṃ", "not-root too should be worked out"),
    (r"yathā kusalanayaṃ evaṃ nahetupaccayampi kātabbaṃ", "the not-root condition too should be worked out in the same way as the wholesome method"),
    # predominance: in which questions it is found
    (r"majjhe tiṇṇaṃ sahajātādhipati labbhati", "in the middle, co-arising predominance is found for three"),
    (r"majjhime ca ante ca ārammaṇādhipati", "in the middle and at the end, object-predominance"),
    (r"majjhe tīṇi sahajātādhipati", "in the middle, three with co-arising predominance"),
    (r"majjhe tīsupi sahajātādhipati", "in all three in the middle, co-arising predominance"),
    (r"ettha chasu sahajātādhipati", "here, co-arising predominance in six"),
    (r"heṭṭhā tīsu sahajātādhipati, avitakke ekaṃ, sahajātādhipati", "in the three earlier ones, co-arising predominance; one for a state without thinking, co-arising predominance"),
    (r"noupādānamūlake tīṇi, sahajātādhipati", "three in the series based on a state that is not clinging, co-arising predominance"),
    (r"upādānasampayuttamūlake tīṇi, sahajātādhipati, upādānavippayutte ekaṃ",
     "three in the series based on a state associated with clinging, co-arising predominance; one for a state dissociated from clinging"),
    (r"sappītikadukasadisaṃ, upekkhāti nānāupekkhā abyākate", 'the same as the with-rapture pair; the difference is "equanimity", equanimity in the indeterminate'),
    (r"cattāri sahajātādhipati", "four with co-arising predominance"),
    (r"ādimhi tīṇi, sahajātādhipati, majjhimesu tīsu majjhimānulomikāyeva pañhā, sahajātādhipati",  # only acetasiko cetasikassa, the second of its three
     "at the beginning three, co-arising predominance; in the middle three, only the middle question in the positive order, co-arising predominance"),
    (r"ajjhattiko bāhirassa gamanakāle sahajātādhipati, majjhe tīsupi sahajātādhipati",
     "where an internal state goes to an external one, co-arising predominance; in all three in the middle, co-arising predominance"),
    (r"paṭhame dvepi adhipatī, dvīsu sahajātādhipati", "in the first, both kinds of predominance; in two, co-arising predominance"),
    (r"niyate sahajātādhipati, dutiye ārammaṇādhipati,? sahajātādhipati", "for a state that is fixed, co-arising predominance; in the second, object-predominance and co-arising predominance"),
    (r"ārammaṇapurejātaṃyeva, ghaṭanā dve", "only pre-arising object; two combinations"),
    (r"cittasamuṭṭhānamūlaṃ nocittasamuṭṭhānassa kabaḷīkāro āhāro kātabbo",
     "in the series based on a state arising from mind, edible food should be worked out for a state not arising from mind"),
    (r"nocittasamuṭṭhāno cittasamuṭṭhānassa kabaḷīkāro āhāro ghaṭane majjhe kabaḷīkāro āhāro",
     "a state not arising from mind, for a state arising from mind: edible food; in the combination, edible food in the middle"),
    (r"upekkhāti nānāupekkhā abyākate", 'the difference is "equanimity", equanimity in the indeterminate'),
    (r"sahajātādhipati(yeva)?", lambda m: "only " * bool(m[1]) + "co-arising predominance"), (r"ekārammaṇādhipati", "one object-predominance"), (r"ārammaṇādhipati", "object-predominance"),
    (r"ārammaṇapurejātampi vatthupurejātampi", "both pre-arising object and pre-arising physical base"),
    (r"rūpajīvitindriyaṃ ekaṃ", "the material faculty of life for one"),
    (r"idha pana hetupaccayā idaṃ nānaṃ", "but here this is the difference, through the root condition"),
    (r"tiṇṇannaṃ kabaḷīkāro āhāro", "edible food for three"), (r"tiṇṇannaṃ rūpajīvitindriyaṃ", "the material faculty of life for three"),
    (r"(noupādānamūlake)", lambda m: for_state(m[1])),
    (r"abyākataṃ dhammaṃ paṭicca…pe… paccanīye nahetuyā nava…pe… najhāne cha, kātabbā",
     "dependent on an indeterminate state…pe… in the negative method, nine for not-root…pe… six for not-jhāna, should be worked out"),
    (r"paccanīye pañhāvāre kusalākusale indriye jhāne cha", "in the negative method, in the analysis section, for what is wholesome or unwholesome, six each for faculty and jhāna"),
    (r"pañhāvāre abyākate nava", "in the analysis section, for what is indeterminate, nine"),
    (r"akusalaṃ dhammaṃ paṭicca…pe… paccanīye nahetuyā ekaṃ", "dependent on an unwholesome state…pe… in the negative method, one for not-root"),
    (r"paccanīye nahetuyā nava, najhāne cha", "in the negative method, nine for not-root, six for not-jhāna"),
    (r"pañhāvāre kusalākusale indriye jhāne cha, abyākate nava", "in the analysis section, for what is wholesome or unwholesome, six each for faculty and jhāna; for what is indeterminate, nine"),
    (r"ghaṭane (\w+)", "{1#} in the combination"),
    (r"(\w+(?:e|ā)) (\w+)", lambda m: f"{NUMBER[m[2]]} for {place(m[1]) or fail(m[1])}"),
    (r"(?P<state>(?:(?:na)?(?:dassanena|bhāvanāya) )?\w+) (?:(?P<n>ekaṃ|dve|tīṇi|cattāri)|(?P<label>sahajātādhipati|ārammaṇādhipati)(?P<only>yeva)?)", lambda m: counted(m)),
]
REMARK += [  # 4-15 to 4-21
    (r"aññamaññanissayapaccayā sahajātapaccayasadisā", "the mutual and support conditions are the same as the co-arising condition"),
    (SECS + r"evaṃ vitthāretabbaṃ", lambda m: f"{secs(m)[1]} should be expanded in this way"),
    (r"yathā " + SECS + r"evaṃ vitthāretabbaṃ", lambda m: f"{secs(m)[1]} should be expanded in the same way"),
    (SECS + r"vitthāro", lambda m: f"{secs(m)[1]} too there is an expansion in every case" if secs(m)[0] and m["also"] else fail(m[0])),
    (SECS + r"tattakāva pañhā", lambda m: f"{secs(m)[1]} too there are just as many questions" if secs(m)[0] else fail(m[0])),
    (r"yathā (\w+?ttik)a(\w+duk)aṃ, evaṃ vitthāretabbaṃ", lambda m: f"this should be expanded in the same way as {pair_or_triad(m[1] + 'a')} and {pair(m[2])[4:]}"),
    (r"(kusala|akusala|abyākata)(\w+)sadisaṃ", lambda m: "the same as " + an(dress([m[1][:-1], compound(m[2])[0]], "state")) if len(compound(m[2])) == 1 else fail(m[0])),
    (r"kenaciviññeyyasadisaṃ", "the same as for a state that can be known in some ways"),
    (r"(\w+gocchak)aṃ vitthāretabbaṃ", lambda m: f"the {low_name(TOPIC[cap(m[1]) + 'aṃ'])} should be expanded"),
]
REMARK += [  # 5-01 to 5-08
    (r"sabbattha vitthāro", "there is an expansion in every case"),
    (r"sabbattha gocchakaṃ vitthāretabbaṃ", "the cluster should be expanded in every case"),
    (SECS + r"sabbattha vitthāro", lambda m: fail(m[0]) if secs(m)[0] else f"for {secs(m)[1]} too there is an expansion in every case"),
    (SECS + r"vitthāro", lambda m: fail(m[0]) if m["also"] and secs(m)[0] else
     f"{'' if secs(m)[0] else 'for '}{secs(m)[1]} too there is an expansion{' in every case' if m['also'] else ''}"),
    (r"saṃkhittaṃ…pe… (.+)", lambda m: "abbreviated…pe… " + remark(m[1])),
    (SECS + r"paṭiccavārasadisaṃ evaṃ vitthāretabbaṃ", lambda m: f"{secs(m)[1]} are the same as {like_what('paṭiccavāra')}, and should be expanded in this way"),
    (r"yathā kusalattike ((?:\w+vārampi )+)gaṇitaṃ evaṃ gaṇetabbaṃ",
     lambda m: f"this should be counted in the same way as {listed([ref(x[:-4] + 'o') for x in m[1].split()])} were counted in the wholesome triad"),
    (r"(\w+?gocchak)(?:a(\w+gocchak))?(?:e|esu) āmasanaṃ (\w+gocchak)e āmasanasadisaṃ",
     lambda m: f"the reference in {listed([pair_or_triad(x + 'a') for x in m.groups()[:2] if x])} is the same as the reference in {pair_or_triad(m[3] + 'a')}"),
    (r"paccanīyadukamattāni na vattabbaṃ dhammaṃ pūretuṃ nava nava pañhāni karotu",
     "these are only the pairs of the negative method; to take in the state that cannot be called either, one should work out nine questions for each"),
    (r"ekapañhameva", "only one question"),
    (r"etena upāyena kusalākusaladukaṃ kusalattikameva ettha vaṭṭati", "by this method, for the wholesome-and-unwholesome pair, only the wholesome triad applies here"),
    (r"nanocittapadaṃ na labbhati", 'the item "not one that is not mind" is not found'),
    (r"piṭṭhidukaṃ vitthāretabbaṃ", "the closing pairs should be expanded"),
    (r"yāva pañhāvārepi ekaṃ", "up to the analysis section, and in it too, there is one"),
]
def as_base(s):
    """abyākata(mūlaṃ): in the series based on an indeterminate state"""
    return f"in the series based on {like_state(s)}"


def same_for(m):
    """Akusalaṃ kusalasadisaṃ: for an unwholesome state, it is the same as for a wholesome state"""
    a = adjective(m[1], "acc") or adjective(m[1], "nom") or fail(m[0])
    return f"for {an(dress([a], 'state')) if ADJ[a][0] != '{' else 'a state ' + single(ADJ[a][3:])}, it is the same as for {like_state(m[2])}"


REMARK.insert(0, (r"abyākatamūle (dve)", lambda m: f"{as_base('abyākata')}, {NUMBER[m[1]]}"))  # like abyākatamūlaṃ
REMARK += [  # 5-09 to 5-14
    (r"cittasamuṭṭhānarūpameva ettha vattati", f"only {MIND_FORM} occurs here"),
    (r"cittasamuṭṭhānameva, ārammaṇaṃ natthi", "only what is arising from mind; there is none for object"),
    (r"paccanīyaṃ vitthāretabbaṃ", "the negative method should be expanded"),
    (r"(paccayavāre)pi ((?:\w+ \w+(?:, |…pe… |$))+)",
     lambda m: f"{ref(m[1])} too, " + "".join(x if x[0] in ",…" else counts(x) or fail(x) for x in re.split("(, |…pe… )", m[2]) if x)),
    (r"etena upāyena (\w+) pañhā kātabbā", "by this method, {1#} questions should be worked out"),
    (r"etena upāyena (kenaci naviññeyy)e (\w+) pañhā kātabbā", lambda m: f"by this method, {NUMBER[m[2]]} questions should be worked out for a state {TRIADS[m[1]]}"),
    (r"etena upāyena sabbattha vitthāretabbaṃ", "this should be expanded by this method in every case"),
    (r"nayavasena vitthāretabbaṃ", "this should be expanded by way of the method"),
    (r"saṃkhittaṃ (sappaccayasadisaṃ)", lambda m: f"abbreviated, the same as for {like_state(m[1][:-7])}"),
    (r"mahābhūtā natthi", "there are no great elements"), (r"pañhāvāre na sadisaṃ", "in the analysis section it is not the same"),
    (r"sabbattha pañhe saṃkhittaṃ", "abbreviated in the questions in every case"),
    (r"(\w+)mūlaṃ (tīṇiyeva|ekaṃyeva|dve)( paccayavasena)?", lambda m: f"{as_base(m[1])}, {NUMBER[m[2]]}" + (", in the way of the condition section" if m[3] else "")),
    (r"abyākatavāre sabbattha paccayavasena gaṇetabbaṃ", "in the indeterminate section, this should be counted in the way of the condition section in every case"),
    (r"(kusalaṃ|akusalaṃ|abyākataṃ) tīṇi kātabbaṃ", lambda m: f"for {like_state(m[1][:-1])}, three should be worked out"),
    (r"(kusale|akusale) pañca", lambda m: f"five {for_state(m[1])}"),
    (r"dve mūlāni", "two openings"),
    (r"(\w+) pañhā", "{1#} questions"),
    (r"dukkhāya vedanāya sampayuttaabyākatamūlaṃ adukkhamasukhāya vedanāya sampayuttaabyākatamūlampi kātabbaṃ",
     "this should be worked out in the series based on an indeterminate state associated with painful feeling, and in the series based on an indeterminate state associated with neither-painful-nor-pleasant feeling too"),
    (r"ete saṃkhittā, dukattayaṃ cittadukasadisaṃ", "these are abbreviated; the three pairs are the same as the mind pair"),
    (r"tīṇi veditakaṃ kātabbaṃ", "three should be made known"),
    (r"((?:\w+)(?:ṃ|o|ī)) (\w+)sadis(?:aṃ|o)", lambda m: same_for(m)),
]
REMARK.insert(0, (r"akusalamūle dve, dukamūle dve", "two in the series based on an unwholesome state, two in the series based on a pair of states"))
REMARK += [  # 5-15 to 5-20
    (r"sabbattha (\w+) pañhā", "{1#} questions in every case"), (r"sabbattha saṃkhittaṃ", "abbreviated in every case"),
    (r"dukamūla(?:ka)?ṃ ekaṃ", "one in the series based on a pair of states"),
    (r"dukamūlaṃ ekaṃ saṃkhittaṃ, sabbattha tīṇi", "one in the series based on a pair of states, abbreviated; three in every case"),
    (r"(\w+) pañhā saṃkhittaṃ", "{1#} questions, abbreviated"), (r"(\w+) pañhāyeva", "only {1#} questions"), (r"(dveyeva)", "{1#}"),
    (r"(\w+) pañhā kātabbā", "{1#} questions should be worked out"),
    (r"(\w+duk)aṃ (natthi|saṃkhittaṃ)", lambda m: f"{pair(m[1])} is abbreviated" if m[2][0] == "s" else f"there is no {pair(m[1])[4:]}"),
    (r"(\w+duk)e pañhā na labbhati", lambda m: f"in {pair(m[1])}, no question is found"),
    (r"(\w+duk)e ca (\w+duk)e ca pañhā no labbhati", lambda m: f"in {pair(m[1])} and in {pair(m[2])}, no question is found"),
    (r"antimadukaṃ na labbhati", "the last pair is not found"),
    (r"ajjhattattiko na labbhati paṭiccavārādīsu", "the internal triad is not found in the dependence section and the rest"),
    (r"ajjhattabahiddhārammaṇaṃ natthi", "there is no state with an object that is both internal and external"),
    (r"(\w+ttik)aṃ (\w+ttik)asadisaṃ", lambda m: f"{pair_or_triad(m[1] + 'a')} is the same as {pair_or_triad(m[2] + 'a')}"),
    (r"(nahetusampayuttaṃ nasanidassanasappaṭigh)aṃ (\w+duk)asadisaṃ", lambda m: f"for {base(m[1] + 'a')}, it is the same as {pair(m[2])}"),
    (r"purimanayena (\w+) pañhā", "{1#} questions, in the same way as before"),
    (r"(anidassanasappaṭigh)e (tīṇiyeva)", lambda m: f"{NUMBER[m[2]]} for {base(m[1] + 'a')}"),
    (r"akusalāneva tīṇi", "three, only for an unwholesome state"),
    (r"naakusalaṃ naabyākataṃ natthi", "there is none for a state that is not unwholesome, nor for a state that is not indeterminate"),
    (r"cittasamuṭṭhānarūpeneva tīṇi", f"three, only with {MIND_FORM}"),
    (r"nahetu nanahetu ovattā", "a non-root and what is not a non-root are reversed"), (r"tīṇi mūlāni", "three openings"),
    # gaṇitakena: the questions of several bases counted together
    (r"gaṇitakena (\w+)( pañhā)?", lambda m: f"{NUMBER[m[1]]}{' questions' if m[2] else ''}, with the combined one"),
    (r"gaṇitakena gaṇetabbā (\w+) pañhā", "{1#} questions should be counted, with the combined one"),
    (r"paṭhamaṃ gaṇitakena ekaṃ, dutiyaṃ gaṇitakena ekaṃ, tatiyaṃ gaṇitakena ekaṃ(?:( kātabbaṃ)|(, sabbattha nava pañhā))",
     lambda m: "one for the first combined one, one for the second combined one and one for the third combined one" + (" should be worked out" if m[1] else "; nine questions in every case")),
    (r"dutiyaṃ gaṇitakena (\w+)", "{1#} for the second combined one"),
    (r"cattāri gaṇitakena dve dve pañhā kātabbā", "for the four combined ones, two questions each should be worked out"),
    (BASED, based), (r"sabbaṃ (ekavīsatimeva)", "{1#} in all"),
]
REMARK = [(a.replace("@duk", r"\w+duk"), b) for a, b in REMARK]


def pair(s):
    """hetuduka: the root pair"""
    k = cap(s) + "aṃ"
    return "the " + low_name(TOPIC[k]) if k in TOPIC else fail(s)


def task(m):
    """(evaṃ) X-mūlake iminā kāraṇena sattapi pañhā vibhajitabbā"""
    lead, only = (m["lead"] or "").strip(), ""
    if lead:
        x = lead.removesuffix("yeva")
        lead = "in the combination, " if x == "ghaṭane" else f"in the series based on {like_state(x[:-6])}, "
        if m["lead"].endswith("yeva "):
            lead, only = "", f", only {lead[:-2]}"
    n = ("the remaining " if m["rest"] else "all " if m["all"] else "") + NUMBER[m["n"]]
    return (("in this way " if m["ev"] else "") + lead + f"{n} questions {DO[m['do']]}" + (" by this method" if m["how"] or m["how2"] or m["how3"] else "")
            + (" in this way" if m["ev2"] else "") + (" without confusion" if m["clear"] else "") + only)


def sections_like(m):
    """sahajātavāropi paccayavāropi … paṭiccavārasadisā (vitthāretabbā)"""
    xs, x = [ref(x[:-2]) for x in m[1].split()], ref(m[2][:-1] + "o")
    both = " too" if len(xs) == 1 else ""
    if m[3]:
        return f"{listed(xs)}{both} should {'all ' if not both else ''}be expanded in the same way as {x}"
    return f"{listed(xs)}{both or ' are all'}{' is' if both else ''} the same as {x}"


def like_state(s):
    """sekkha, micchatta: a learner state, a state fixed in wrongness"""
    s = {"micchatta": "micchattaniyata", "hetu": "IShetu", "āsava": "ISāsava"}.get(s, s)
    w = ceva((s[0].lower() + s[1:]).split(), "nom")
    if len(w) == 1 and w[0][0] == "§":
        return "a state " + single(TRIADS[w[0][1:]])
    c = compound(s)
    return an(dress(c, "state")) if len(c) == 1 else fail(s)


def likeness(m):
    """(where) X-sadisaṃ: the same as X, with its count and its "should be worked out" """
    x, w = m["x"], m["where"]
    t = re.fullmatch(r"(\w+vāra)(paccanīya)?", x)
    if w and w.endswith("vārapaccanīye"):
        w = "in the negative method " + ref(w[:-len("apaccanīye")] + "e")
    elif w:
        w = ref(w)
    if x == "dassanena":
        x = "with seeing"
    elif t:
        x = ("the negative method in " if t[2] else "") + ref(t[1][:-1] + "o")
    elif x in METHODS:
        x = "the " + METHODS[x]
    elif x.endswith("ttika"):
        x = "the " + TOPIC[cap(x) + "ṃ"].lower()
    elif x.endswith("paccaya"):
        x = "the " + name(x[:-7])
    else:
        try:
            x = f"for the {name(x)}" if x in ("sahajāta", "purejāta", "pacchājāta") and not w else bare(x)
        except ValueError:
            x = "for " + like_state(x)
    x += " " + w if w else ""
    n = m["n"] or m["pre"]
    if m["full"] or (n and m["do"]):
        fail(m[0])
    n = n and NUMBER[n] + (" questions" if m["q"] or m["pre"] else "")
    lead = f"in the {name(m['lead'][:-7])}, " if m["lead"] else ""
    if m["do"]:
        return f"{lead}this {'should be worked out' if m['do'][0] == 'k' else should(m['do'])} in the same way as {x}"
    return lead + (f"there are {n}, " if lead and n else f"{n}, " if n else "it is " if lead else "") + "the same as " + x


SHOULD = {"gaṇetabb": "should be counted", "vitthāretabb": "should be expanded", "vibhajitabb": "should be analysed"}
WAS = {"gaṇit": "was counted", "vitthārit": "was expanded", "vibhatt": "was analysed"}


def should(w):
    """gaṇetabbaṃ -> should be counted"""
    return next((e for k, e in SHOULD.items() if re.fullmatch(k + "(aṃ|ā|o|āni)", w)), None) or fail(w)


def same_way(m):
    """yathā kusalattike paccanīyagaṇanā (sajjhāyamaggena) gaṇitā, evaṃ idampi gaṇetabbaṃ"""
    what, was = m["what"], next((e for k, e in WAS.items() if (m["was"] or "").startswith(k)), "")
    there = ref(what)
    if was:
        there = f"it {was} {there}" if there.startswith("in ") else f"{there} {was}"
    this = {"idampi": "this too", "idhāpi": "here too, this"}.get(m["this"], "this")
    return f"{this} {should(m['do'])} in the same way as {there}" + (", by way of recitation" if m["aloud"] else "")


METHODS = {"anuloma": "positive method", "paccanīya": "negative method"}
DO = {"kātabbā": "should be worked out", "vitthāretabbā": "should be expanded", "vibhajitabbā": "should be analysed"}


def from_state(m):
    """savitakkasavicāramūlakā satta pañhā iminā kāraṇena vibhajitabbā"""
    q, a = m["n"].removesuffix("pi"), state(m[1] + "ṃ", "acc") or like_state(m[1])
    out = f"{'all ' if q != m['n'] else 'the ' if m['do'] else ''}{NUMBER[q]} questions based on {a}"
    if m["do"] == "paripuṇṇā":
        return out + " are complete"
    return out + (" " + DO[m["do"]] if m["do"] else "") + (" by this method" if m["how"] or m["how2"] else "")


def do_questions(m):
    """naadhipatimūlake sattatiṃsa pañhā kātabbā; dasa pañhā vitthāretabbā"""
    w = m["where"]
    if w:
        w = ("in " + series(w[:-6]) if w.endswith("mūlake") else "in the first combination" if w == "paṭhamaghaṭanāyaṃ"
             else WHEN[w] if w in WHEN else "for " + (place(w) or fail(w))) + ", "
    return f"{w or ''}{NUMBER[m['n']]} {'complete ' if m['full'] else ''}questions {DO[m['do']]}"


def not_names(s):
    """naāhāra-nasampayuttanavippayutta -> its conditions"""
    xs = re.findall("n[ao](" + "|".join(sorted(COND, key=len, reverse=True)) + ")", s)
    return xs if re.fullmatch("".join(f"-?n[ao]{x}" for x in xs), s) else fail(s)


def fill(e, m):
    """put the groups of a note into its English"""
    if callable(e):
        return e(m)
    def one(x):
        g, how = m[int(x[1])], x[2]
        if how == "^":
            return should(g)
        if how == "s":
            return "" if g in ("ekā", "eko") else "s"
        if how == "%":  # sahajāta(ṃ): co-arising
            return bare(g.removesuffix("ṃ"))
        if how == "#":
            return NUMBER.get(g) or (g if g.isdigit() else fail(g))
        if how == "=":
            return "the " + name(g) if m[int(x[1]) + 1] == "paccaya" else series(g)
        if how == "~":  # X-mpi
            return series(g[:-6]) if g.endswith("mūlaka") else "the " + name(g.removesuffix("paccaya"))
        if how == "@":
            return place(g) or fail(g)
        if how == "!":
            return through(g)
        return ref(g)
    return re.sub(r"\{(\d)([#=~@!^s%]?)\}", one, e)


def fail(s):
    raise ValueError("note: " + s)


def remark(s):
    """one sentence of a note, without its full stop"""
    v = s.endswith("\x01")
    s = s.rstrip("\x01").strip()
    for rx, e in REMARK:
        m = re.fullmatch(rx, s[0].lower() + s[1:])
        if m:
            try:
                return fill(e, m) + (" \x01" if v else "")
            except (ValueError, KeyError):
                continue
    for k in reversed([m.start() for m in re.finditer(", ", s)]):  # several short remarks with commas between them
        try:
            a, b = remark(s[:k]), remark(s[k + 2:])
        except ValueError:
            continue
        return a + ("; " if b not in ("without difference", "with no difference") and re.search(r"\b(should|is|are)\b", a + " " + b) else ", ") + b + (" \x01" if v else "")
    raise ValueError("note: " + s)


def note(p):
    """a note without its brackets; it keeps its own full stop and capital letter"""
    p = re.sub("(dassanena|bhāvanāya) (?=pahātabbahetukaduk)", r"\1", smooth(p.strip()))
    if re.fullmatch(r"(\w+paccayā…(pe…)? ?)+\.?", p):  # (Atthipaccayā… natthipaccayā…pe….)
        return f"({running(p)[:None if p[-1] == '.' else -1]})"
    if re.fullmatch(r"\w+ dhammaṃ paṭicca [\w ]+ uppajjanti \w+paccayā\.", p):  # a whole sentence in brackets (^7-64-14)
        return f"({running(p)})"
    stop = p.endswith(".")
    p = p.rstrip(". ")
    out = []
    try:
        out, parts = [remark(p)], [p]
    except ValueError:
        parts = re.split(r"\s*\. ?", p)
        out = [remark(s) for s in parts]
    return "(" + ". ".join(cap(e) if n or s[0].isupper() else e for n, (e, s) in enumerate(zip(out, parts))) + ("." if stop else "") + ")"


# ---------------------------------------------------------------- headings, closing lines, verse

SMALL = {"of", "to", "a", "the", "and", "by", "in", "with", "on", "for"}


def title(s):
    """root condition -> Root Condition"""
    w = [x if x in SMALL and n else "-".join(y if y in SMALL else y[0].upper() + y[1:] for y in x.split("-"))
         for n, x in enumerate(s.split())]
    return " ".join(w)


ITEMS = {"maggādhipati": "Path-Predominance Item", "hetu": "Root Item", "nahetu": "Non-Root Item", "sahetukanahetu": "With-Roots-but-Not-a-Root Item",  # with a triad (4-15 on)
         "hetusampayuttanahetu": "Associated-with-Roots-but-Not-a-Root Item", "nahetuahetuka": "Not-a-Root-and-without-Roots Item"}


def item(s):
    """Sukhāyavedanāyasampayutta(padaṃ): Item Associated with Pleasant Feeling"""
    s = (s[0].lower() + s[1:]).replace("adukkhamasukhavedanāya", "adukkhamasukhāyavedanāya")
    if s in ITEMS:
        return ITEMS[s]
    k = {x.replace(" ", "") + ("i" if x in IN_STEM else "ā" if x == "bahiddh" else "a"): x for x in ADJ}.get(s + ("dhamma" if s.endswith("vipākadhamma") else ""))
    if not k:
        raise ValueError("heading: " + s + "padaṃ")
    e = ADJ[AS_RESULT if k == "vipāk" else k]
    if not e.startswith("{}"):
        return title(e.format("item"))
    m = re.fullmatch(r"\{\} with (?:an?|the) (\w+)(?: as ITS)? (\w+)", e)  # Limited-Object Item, Path-Root Item
    if m:
        return title(f"{m[1]}-{m[2]} item")
    return re.sub(r"[ -](To|Or|Nor|But|With|Without|From)\b", lambda m: m[0].lower(), title("item " + fit(re.sub("^that BE (?!A·)", "", e[3:]))))


GROUPS = {"Chagocchakāni": "Six Clusters", "Dvigocchakāni": "Two Clusters", "Chagocchakadukāni": "Pairs of the Six Clusters", "Ajjhattattikadvayaṃ": "Two Internal Triads",
          "Saññojanādichagocchakāni": "Six Clusters Beginning with Fetters"}


def topic(s):
    """kusalattika, vipākādittikāni, cūḷantaradukāni, āsavagocchaka: the name of a triad, a pair, a cluster, or a run of them"""
    s = cap(s)
    if s in GROUPS:
        return GROUPS[s]
    m = re.fullmatch(r"(\w+ttik)advaya(?:ṃ)?", s)  # Atītattikadvayaṃ
    if m:
        return f"Two {TOPIC[m[1] + 'aṃ']}s"
    m = re.fullmatch(r"(\w+?)(duk|t?tik|gocchak)(?:a|aṃ|āni)", s)
    e = m and TOPIC.get(m[1] + m[2] + "aṃ")
    if e:
        return e + "s" * (s.endswith("āni") and e.endswith("Pair"))  # Parāmāsadukāni
    m = re.fullmatch(r"(\w+?)(?:ādi(duk|ttik|gocchak)(?:aṃ?|āni)|(duk|ttik|gocchak)ādi)", s.replace("Hetvādi", "Hetuādi"))
    for x in ("", "a", "ā", "i") if m else ():
        e = TOPIC.get(m[1] + x + (m[2] or m[3]) + "aṃ")
        if e:
            return e + " and the Rest"
    return None


class Plain(dict):
    """headings without italics: from 3-01 on also the names of sections; a pair or triad must be in TOPIC"""
    def __missing__(self, part):
        m = re.fullmatch(r"(\d+-\d+\.?) (\w+padaṃ)", part)  # 1-2. Kusalākusalapadaṃ
        if m:
            return f"{m[1]} {self[m[2]]}"
        m = re.fullmatch(r"(?:[\d-]+\.? )?(\w+?)(ādi)?duka-(\w+tik)aṃ", part)  # 4-02 on: Hetuduka-kusalattikaṃ
        if m:
            a, b = TOPIC[m[1] + ("a" if m[2] else "") + "dukaṃ"], TOPIC[cap(m[3]) + "aṃ"]
            return part[:part.index(m[1])] + (f"{a} and the Rest, with {b}" if m[2] else f"{a} and {b}")
        m = re.fullmatch(r"(?:([\d -]+\.) )?(\w+?tik)a-(\w+?)(ādi)?duk(aṃ|āni)", part)  # 4-15 on: Kusalattika-hetudukaṃ, 1-58-65. Kusalattika-cittasampayuttādidukāni
        if m and (m[4] is None) == (m[5] == "aṃ") and m[3] != "hetv":
            a, b = TOPIC[m[2] + "aṃ"], TOPIC[cap(m[3]) + ("a" if m[4] else "") + "dukaṃ"]
            return (m[1].replace(" ", "") + " " if m[1] else "") + (f"{a}, with {b} and the Rest" if m[4] else f"{a} and {b}")
        m = re.fullmatch(r"(?:([\d-]+\.) )?(\w+)(?:-(\w+))?", part)
        xs = m and [topic(x) for x in m.groups()[1:] if x]
        if xs and all(xs) and (m[1] or m[3]):  # part 5: 1-1. Kusalattika-vedanāttikaṃ, 3-21-1. Vipākādittikāni-hetudukaṃ
            n = m[1] + " " if m[1] else ""
            rest = [x.endswith(" and the Rest") for x in xs]
            if len(xs) == 1:
                return n + xs[0]
            return n + xs[0] + (", with " if any(rest) else ", and " if re.search("(Some|Fetters)$", xs[0]) else " and ") + xs[1]
        if part.endswith("padaṃ"):
            return item(part[:-5])
        if re.search("(duk|tik|paṭṭhān|gocchak)aṃ$", part):
            raise ValueError("heading: " + part)
        return heading(part)


DONE_WITH = {f"{_s}paṭṭhānaṃ niṭṭhitaṃ.": f"The conditional relations in the {_e} method are complete." for _s, _e in (("Anuloma", "positive"), ("Paccanīya", "negative"), ("Anulomapaccanīya", "positive-negative"), ("Paccanīyānuloma", "negative-positive"))}


def cap_word(s):
    return s[0].upper() + s[1:]


HEAD = {
    "Abhidhammapiṭake": "In the Abhidhamma Piṭaka", "Paṭṭhānapāḷi": "The Book of Conditional Relations",
    "(Paṭhamo bhāgo)": "(First Part)", "(Dutiyo bhāgo)": "(Second Part)", "Dhammānulome": "In the Positive Method by States", "(Tatiyo bhāgo)": "(Third Part)", "(Catuttho bhāgo)": "(Fourth Part)", "1-6. Paṭiccavārādi": "1-6. Dependence Section and the Rest",
    "1-2. Paṭiccavārādi": "1-2. Dependence Section and the Rest", "3-6. Paccayavārādi": "3-6. Condition Section and the Rest",
    "Dhammānulome dukapaṭṭhānaṃ": "Conditional Relations of the Pairs in the Positive Method by States",
    "Tikapaṭṭhānaṃ": "Conditional Relations of the Triads",
    "Paccayuddeso": "Outline of the Conditions", "Paccayaniddeso": "Explanation of the Conditions",
    "Vibhaṅgavāro": "Exposition", "Pucchāvāro": "Question Section",
    "Paccayānulomaṃ": "Positive Method of the Conditions", "Paccayapaccanīyaṃ": "Negative Method of the Conditions",
    "Paccayānulomapaccanīyaṃ": "Positive-Negative Method of the Conditions",
    "Paccayapaccanīyānulomaṃ": "Negative-Positive Method of the Conditions",
    "Ekamūlakaṃ": "One-Condition Series", "Dumūlakādi": "Two-Condition Series and the Rest",
    "Hetumūlakaṃ": "Series Based on Root", "Ārammaṇamūlakādi": "Series Based on Object and the Rest",
    "Kusalapadaṃ": "Wholesome Item", "Akusalapadaṃ": "Unwholesome Item", "Abyākatapadaṃ": "Indeterminate Item",
    "Kusalābyākatapadaṃ": "Wholesome-and-Indeterminate Item", "Akusalābyākatapadaṃ": "Unwholesome-and-Indeterminate Item",
    "Kusalākusalapadaṃ": "Wholesome-and-Unwholesome Item",
    "Kusalākusalābyākatapadaṃ": "Wholesome, Unwholesome and Indeterminate Item",
    "Anulomaṃ": "Positive", "Paccanīyaṃ": "Negative", "Suddhaṃ": "Single", "Gaṇanā hetumūlakā": "Count Based on Root",
    "Paccanīyuddhāro": "Extraction for the Negative Method", "Paccanīyānulomaṃ": "Negative-Positive Method",
    "Anulomapaccanīyaṃ": "Positive-Negative Method", "Vipākāhārapaccayā": "Result and Nutriment Conditions", "Pacchājātāsevanapaccayā": "Post-Arising and Repetition Conditions",
    "Paccayacatukkaṃ": "Fourfold Group of Conditions", "Paṭiccavārādi": "Dependence Section and the Rest",
    "Dhammānulome tikadukapaṭṭhānaṃ": "Conditional Relations of the Triads and Pairs in the Positive Method by States",
    "Dhammānulome dukatikapaṭṭhānaṃ": "Conditional Relations of the Pairs and Triads in the Positive Method by States",
    "1-7. Paṭiccavārādi": "1-7. Dependence Section and the Rest", "1-7. Vārasattakaṃ": "1-7. The Seven Sections",
    "(Pañcamo bhāgo)": "(Fifth Part)",
    "6-7. Oghayogagocchakaṃ": "6-7. Flood and Yoke Cluster", "32-49. Oghādidukāni": "32-49. Flood Pair and the Rest", "Mahaggatādipadāni": "Exalted Item and the Rest", "32-43. Oghādidukāni": "32-43. Flood Pair and the Rest",
}
for _p, _m in (("ānulom", "positive"), ("apaccanīy", "negative"), ("ānulomapaccanīy", "positive-negative"), ("apaccanīyānulom", "negative-positive")):
    for _s, _e in (("tika", "triads"), ("duka", "pairs"), ("dukatika", "pairs and triads"), ("tikaduka", "triads and pairs"), ("tikatika", "triads and triads"), ("dukaduka", "pairs and pairs")):
        _e = f"conditional relations of the {_e} in the {_m} method by states"
        HEAD.setdefault(f"Dhamm{_p}e {_s}paṭṭhānaṃ", " ".join(x if x in ("of", "the", "in", "by", "and", "with") else "-".join(cap_word(y) for y in x.split("-")) for x in _e.split()))
        DONE_WITH[f"Dhamm{_p}e {_s}paṭṭhānaṃ niṭṭhitaṃ."] = f"The {_e} are complete."
TOPIC = {"Kusalattikaṃ": "Wholesome Triad", "Vedanāttikaṃ": "Feeling Triad", "Vipākattikaṃ": "Result Triad",
         "Upādinnattikaṃ": "Clung-to Triad", "Saṃkiliṭṭhattikaṃ": "Defiled Triad",
         "Vitakkattikaṃ": "Thinking Triad", "Pītittikaṃ": "Rapture Triad", "Dassanenapahātabbattikaṃ": "Abandoned-by-Seeing Triad",
         "Dassanenapahātabbahetukattikaṃ": "Roots-Abandoned-by-Seeing Triad",
         "Dassanattikaṃ": "Abandoned-by-Seeing Triad",  # its short name in notes
         "Ācayagāmittikaṃ": "Accumulation Triad", "Sekkhattikaṃ": "Learner Triad", "Parittattikaṃ": "Limited Triad",
         "Parittārammaṇattikaṃ": "Limited-Object Triad", "Hīnattikaṃ": "Inferior Triad", "Micchattaniyatattikaṃ": "Fixed-in-Wrongness Triad",
         "Maggārammaṇattikaṃ": "Path-Object Triad", "Uppannattikaṃ": "Arisen Triad", "Atītattikaṃ": "Past Triad",
         "Atītārammaṇattikaṃ": "Past-Object Triad", "Ajjhattattikaṃ": "Internal Triad", "Ajjhattārammaṇattikaṃ": "Internal-Object Triad",
         "Sanidassanasappaṭighattikaṃ": "Visible-and-with-Impact Triad"}  # headings without italics: the triad or pair the chapter is about
for _s, _e in (("Hetuduk", "Root Pair"), ("Sahetukaduk", "With-Roots Pair"), ("Hetusampayuttaduk", "Associated-with-Roots Pair"),
               ("Hetusahetukaduk", "Root-and-with-Roots Pair"), ("Hetuhetusampayuttaduk", "Root-and-Associated-with-Roots Pair"),
               ("Nahetusahetukaduk", "Not-a-Root-but-with-Roots Pair"), ("Hetugocchak", "Root Cluster"), ("Cūḷantaraduk", "Lesser Intermediate Pairs"),
               ("Sappaccayaduk", "With-Conditions Pair"), ("Saṅkhataduk", "Conditioned Pair"), ("Sanidassanaduk", "Visible Pair"),
               ("Sappaṭighaduk", "With-Impact Pair"), ("Rūpīduk", "Material Pair"), ("Lokiyaduk", "Mundane Pair"),
               ("Kenaciviññeyyaduk", "Known-in-Some-Ways Pair"),
               ("Āsavagocchak", "Taint Cluster"), ("Āsavaduk", "Taint Pair"), ("Sāsavaduk", "Subject-to-Taints Pair"),
               ("Āsavasampayuttaduk", "Associated-with-Taints Pair"), ("Āsavasāsavaduk", "Taint-and-Subject-to-Taints Pair"),
               ("Āsavaāsavasampayuttaduk", "Taint-and-Associated-with-Taints Pair"),
               ("Āsavavippayuttasāsavaduk", "Dissociated-from-Taints-and-Subject-to-Taints Pair"),
               *((_x + _f + "duk", _e.format(_n, _n + ("" if _n in ("Misapprehension", "Clinging") else "s")) + " Pair") for _x, _y, _n in (
                   ("Saññojan", "saññojaniya", "Fetter"), ("Ganth", "ganthaniya", "Knot"), ("Nīvaraṇ", "nīvaraṇiya", "Hindrance"), ("Parāmās", "parāmaṭṭha", "Misapprehension"),
                   ("Upādān", "upādāniya", "Clinging"))
                 for _f, _e in (("a", "{0}"), ("asampayutta", "Associated-with-{1}"), ("a" + _y, "{0}-and-Subject-to-{1}"),
                                ("a" + _x.lower() + "asampayutta", "{0}-and-Associated-with-{1}"),
                                ("avippayutta" + _y, "Dissociated-from-{1}-and-Subject-to-{1}"))),
               ("Saññojaniyaduk", "Subject-to-Fetters Pair"), ("Ganthaniyaduk", "Subject-to-Knots Pair"), ("Nīvaraṇiyaduk", "Subject-to-Hindrances Pair"),
               ("Mahantaraduk", "Greater Intermediate Pairs"), ("Sārammaṇaduk", "With-Object Pair"), ("Cittaduk", "Mind Pair"), ("Cetasikaduk", "Mental-Factor Pair"),
               ("Cittasampayuttaduk", "Associated-with-Mind Pair"), ("Cittasaṃsaṭṭhaduk", "Joined-with-Mind Pair"),
               ("Cittasamuṭṭhānaduk", "Arising-from-Mind Pair"), ("Cittasahabhūduk", "Existing-Together-with-Mind Pair"),
               ("Cittānuparivattiduk", "Accompanying-Mind Pair"), ("Cittasaṃsaṭṭhasamuṭṭhānaduk", "Joined-with-and-Arising-from-Mind Pair"),
               ("Cittasaṃsaṭṭhasamuṭṭhānasahabhūduk", "Joined-with, Arising-from and Existing-Together-with-Mind Pair"),
               ("Cittasaṃsaṭṭhasamuṭṭhānānuparivattiduk", "Joined-with, Arising-from and Accompanying-Mind Pair"),
               ("Ajjhattikaduk", "Internal Pair"), ("Upādāduk", "Derived Pair"), ("Upādinnaduk", "Clung-to Pair"),
               ("Parāmaṭṭhaduk", "Misapprehended Pair"), ("Saññojanagocchak", "Fetter Cluster"), ("Ganthagocchak", "Knot Cluster"),
               ("Oghayogagocchak", "Flood and Yoke Cluster"), ("Nīvaraṇagocchak", "Hindrance Cluster"), ("Parāmāsagocchak", "Misapprehension Cluster"),
               ("Kilesagocchak", "Defilement Cluster"), ("Kilesaduk", "Defilement Pair"), ("Saṃkilesikaduk", "Subject-to-Defilement Pair"), ("Saṃkiliṭṭhaduk", "Defiled Pair"),
               ("Kilesasampayuttaduk", "Associated-with-Defilements Pair"), ("Kilesasaṃkilesikaduk", "Defilement-and-Subject-to-Defilement Pair"),
               ("Kilesasaṃkiliṭṭhaduk", "Defilement-and-Defiled Pair"), ("Kilesakilesasampayuttaduk", "Defilement-and-Associated-with-Defilements Pair"),
               ("Kilesavippayuttasaṃkilesikaduk", "Dissociated-from-Defilements-and-Subject-to-Defilement Pair"), ("Piṭṭhiduk", "Closing Pairs"),
               ("Dassanenapahātabbaduk", "Abandoned-by-Seeing Pair"), ("Dassanaduk", "Abandoned-by-Seeing Pair"), ("Arūpaduk", "Formless Pair"), ("Bhāvanāyapahātabbaduk", "Abandoned-by-Development Pair"),
               ("Dassanenapahātabbahetukaduk", "Roots-Abandoned-by-Seeing Pair"), ("Bhāvanāyapahātabbahetukaduk", "Roots-Abandoned-by-Development Pair"),
               ("Savitakkaduk", "With-Thinking Pair"), ("Savicāraduk", "With-Holding-the-Thought Pair"), ("Sappītikaduk", "With-Rapture Pair"),
               ("Pītisahagataduk", "Accompanied-by-Rapture Pair"), ("Sukhasahagataduk", "Accompanied-by-Happiness Pair"),
               ("Upekkhāsahagataduk", "Accompanied-by-Equanimity Pair"), ("Kāmāvacaraduk", "Sense-Sphere Pair"), ("Rūpāvacaraduk", "Fine-Material-Sphere Pair"),
               ("Arūpāvacaraduk", "Formless-Sphere Pair"), ("Pariyāpannaduk", "Included Pair"), ("Niyyānikaduk", "Leading-Out Pair"), ("Niyataduk", "Fixed Pair"),
               ("Sauttaraduk", "Surpassable Pair"), ("Saraṇaduk", "With-Conflict Pair"),
               ("Upādānagocchak", "Clinging Cluster"), ("Upādāniyaduk", "Subject-to-Clinging Pair")):
    TOPIC[_s + "aṃ"] = _e
TOPIC |= {"Oghagocchakaṃ": "Flood Cluster", "Yogagocchakaṃ": "Yoke Cluster"}
TOPIC |= {"Cittānuparivattadukaṃ": TOPIC["Cittānuparivattidukaṃ"], "Ajjhattadukaṃ": TOPIC["Ajjhattikadukaṃ"], "Saṃkiliṭṭhasaṃkilesikattikaṃ": TOPIC["Saṃkiliṭṭhattikaṃ"]}  # other names in 5-09 to 5-14
TOPIC["Dassanahetukattikaṃ"] = TOPIC["Dassanenapahātabbahetukattikaṃ"]
TOPIC |= {"Micchattattikaṃ": TOPIC["Micchattaniyatattikaṃ"], "Sanidassanattikaṃ": TOPIC["Sanidassanasappaṭighattikaṃ"],
          "Saṃkilesasaṃkilesikadukaṃ": TOPIC["Kilesasaṃkilesikadukaṃ"],
          "Dassanahetuttikaṃ": TOPIC["Dassanenapahātabbahetukattikaṃ"]}  # other names in 4-12 and 4-14
TOPIC = {_k: _e.replace("Subject-to-Misapprehension", "Misapprehended") for _k, _e in TOPIC.items()}
PLAIN = Plain(TOPIC | HEAD)
SIZE = {"duk": "pairs", "tik": "threes", "catukk": "fours", "pañcak": "fives", "chakk": "sixes", "sattak": "sevens", "aṭṭhak": "eights",
        "navak": "nines", "dasak": "tens", "ekādasak": "elevens", "dvādasak": "twelves", "terasak": "thirteens", "cuddasak": "fourteens",
        "pannarasak": "fifteens", "soḷasak": "sixteens", "sattarasak": "seventeens", "aṭṭhārasak": "eighteens", "vīsak": "twenties",
        "ekavīsak": "twenty-ones", "bāvīsak": "twenty-twos", "tevīsak": "twenty-threes", "catuvīsak": "twenty-fours"}
POWER = {"chanda": "wish-to-act", "vīriya": "energy", "citta": "mind", "vīmaṃsā": "inquiry"}


def first(s):
    """naanantarā(di) -> not-proximity: a name run together with ādi"""
    for x in (s, s + "a"):
        try:
            return bare(x)
        except ValueError:
            pass
    raise ValueError("heading: " + s)


def having(s):
    """saindriya-magga -> faculty and path"""
    s = s.lower()
    for a, b in (("sahetādhipati", "hetādhipati"), ("sādhipati", "adhipati"), ("sāhāra", "āhāra"), ("sāsevana", "āsevana"), ("sa", "")):
        if s.startswith(a):
            xs = joined(b + s[len(a):])
            if xs:
                return listed(xs)
    raise ValueError("heading: " + s)


def combinations(body, n):
    """hetusāmaññaghaṭanā (9): Combinations Shared with Root (9)"""
    c, s = "combination" if n == "1" else "combinations", body.lower().replace("-", "")
    if s in ("sāmañña", "pakiṇṇaka"):
        return ("general " if s == "sāmañña" else "miscellaneous ") + c
    for end, e in (("sāmañña", "general {x} {c}"), ("pakiṇṇaka", "miscellaneous {x} {c}"), ("missaka", "mixed {x} {c}")):
        if s.endswith(end):
            return e.format(c=c, x=bare(s[: -len(end)]))
    m = re.fullmatch(r"(sahajāta)?(\w+?)ādhipati", s)
    k = m and next((k for k in POWER if k.startswith(m[2])), None)
    if k:
        return ("co-arising " if m[1] else "") + f"{POWER[k]}{' ' if m[2] == 'chand' else '-'}predominance {c}"
    return f"{bare(s)} {c}" if s in COND else f"{c} with {having(body)}"


def heading(p):
    """one part of an italic heading"""
    if p in HEAD:
        return HEAD[p]
    if p.endswith("padaṃ") or re.search(r"tika-\w+duk(aṃ|āni)$", p):  # *Araṇapadaṃ*
        return PLAIN[p]
    for rx, f in (
            (r"Nahetupadapaccayacatukkaṃ", lambda m: "fourfold group of conditions for the non-root item"),
            (r"Hetu-?(ārammaṇa)paccayā", lambda m: f"root and {bare(m[1])} conditions"),
            (r"Hetu(sahajāta)paccayādi", lambda m: f"root and {bare(m[1])} conditions and the rest"),
            (r"(\d-\d\. )?paccayānulomādi", lambda m: f"{m[1] or ''}positive method of the conditions and the rest"),
            (r"natthivigatāvigatapaccayā", lambda m: "absence, disappearance and non-disappearance conditions"),
            (r"(\d-\d\.?) ((?:\w+-)+)(\w+)vāro", lambda m: f"{m[1]} {listed([SECTION[x.lower()] for x in (m[2] + m[3]).split('-')])} sections"),
            (r"(\w+)vāro", lambda m: SECTION[m[1].lower()] + " section"),
            (r"(\w+)aṃ", lambda m: SIZE[m[1].lower()]),
            (r"(\w+)ādi", lambda m: SIZE[m[1].lower()] + " and the rest"),
            (r"(\w+)aṃ \(avipākaṃ\)", lambda m: SIZE[m[1].lower()] + " without result"),
            (r"(\w+)aṃ \((s\w+)ṃ\)", lambda m: f"{SIZE[m[1].lower()]} (with {having(m[2])})"),
            (r"(\w+?)(duk|tik)aṃ", lambda m: f"{SIZE[m[2]]} with {bare(m[1])}"),
            (r"(\w+)-(\w+)dukāni", lambda m: f"pairs with {bare(m[1])} and {bare(m[2])}"),
            (r"(\w+?)ādidukāni", lambda m: f"pairs with {first(m[1])} and the rest"),
            (r"(\w+?)ādidukādi", lambda m: f"pairs with {first(m[1])} and the rest, and what follows"),
            (r"(\w+)paccayo", lambda m: name(m[1])),
            (r"(\w+)-(\w+)-(\w+)paccayā", lambda m: f"{bare(m[1])}, {bare(m[2])} and {bare(m[3])} conditions"),
            (r"(Hetu|Nahetu)-?((?:na)?ārammaṇa)paccayādi", lambda m: f"{bare(m[1])} and {bare(m[2])} conditions and the rest"),
            (r"(\w+)-(\w+)paccayā", lambda m: f"{bare(m[1])} and {bare(m[2])} conditions"),
            (r"(\w+?)ādipaccayā|(\w+)paccayādi", lambda m: f"{first(m[1] or m[2])} condition and the rest"),
            (r"(\w+)atyādi", lambda m: f"{bare(m[1] + 'ati')} and the rest"),
            (r"(\d-\d\.?) Paccayacatukkaṃ", lambda m: f"{m[1]} fourfold group of conditions"),
            (r"Natthi-vigatāvigatapaccayā", lambda m: "absence, disappearance and non-disappearance conditions"),
            (r"ghaṭanā", lambda m: "combinations"),
            (r"Paccanīyaṃ\.", lambda m: "negative."),
            (r"sabhāgaṃ", lambda m: "compatible conditions"),
            (r"ghaṭanā \((\d+)\)", lambda m: f"combination{'' if m[1] == '1' else 's'} ({m[1]})"),
            (r"(\w+)ādisabhāgaṃ", lambda m: f"conditions compatible with the {first(m[1])} condition and the rest"),
            (r"(\w+)mūlakaṃ\.", lambda m: f"series based on {bare(m[1])}."),
            (r"(\w+)sabhāgaṃ", lambda m: f"conditions compatible with the {name(m[1])}"),
            (r"([\w-]+)ghaṭanā(?: \((\d+)\))?", lambda m: combinations(m[1], m[2]) + (f" ({m[2]})" if m[2] else ""))):
        m = re.fullmatch(rx, p) or (re.fullmatch(rx, p.lower()) if "ghaṭ" in rx[:4] or "sabh" in rx[:4] or "ayānulomādi" in rx or rx[:6] == "natthi" else None)
        if m:
            try:
                return title(f(m))
            except (KeyError, ValueError):
                continue
    raise ValueError("heading: " + p)


def head(p, table=None):
    """Heading text; a leading number and an inner dash stay. Headings without italics are in a table."""
    m = re.fullmatch(r"(\(\d+\.?\) )?(.+)", re.sub(r" –(?=\w)", " – ", p))
    return (m[1] or "") + " – ".join(table[part] if table else heading(part) for part in m[2].split(" – "))


CLOSE = {
    "Paṭṭhānapakaraṇaṃ niṭṭhitaṃ.": "The Book of Conditional Relations is complete.",
    "Paccayaniddeso.": "The explanation of the conditions.", "Hetupaccayavāro.": "The root condition section.",
    "Niddesavāre tevīsatipaccayā.": "The twenty-three conditions in the explanation section.",
    "Paṭṭhānapāḷi paṭhamo bhāgo niṭṭhito.": "The first part of the Book of Conditional Relations is complete.",
    "Dhammānulome dukatikapaṭṭhānaṃ niṭṭhitaṃ.": "The conditional relations of the pairs and triads in the positive method by states are complete.",
    "Dhammānulome tikadukapaṭṭhānaṃ niṭṭhitaṃ.": "The conditional relations of the triads and pairs in the positive method by states are complete.",
    "Catuttho bhāgo niṭṭhito.": "The fourth part is complete.", "Kusalattike cha gocchakaṃ niṭṭhitaṃ.": "The six clusters in the wholesome triad are complete.",
    "Nahetupadaṃ.": "The non-root item.",
    "Paccayānulomaṃ.": "The positive method of the conditions.", "Pañhāvāro niṭṭhito.": "The analysis section is complete.",
    "Dhammānulome tikapaṭṭhānaṃ niṭṭhitaṃ.": "The conditional relations of the triads in the positive method by states are complete.",
    "Dhammānulome dukapaṭṭhānaṃ niṭṭhitaṃ.": "The conditional relations of the pairs in the positive method by states are complete.",
    "Dutiyo bhāgo niṭṭhito.": "The second part is complete.", "Tatiyo bhāgo niṭṭhito.": "The third part is complete.",
    "Gaṇanā hetumūlakā.": "The count based on root.", "Anulomapaccanīyagaṇanā.": "The positive-negative-method count.",
}
IN = {"vibhaṅgo": "the exposition", "anulomagaṇanā": "the positive-method count", "paccanīyagaṇanā": "the negative-method count",
      "paccanīyuddhāro": "the extraction for the negative method"}


def closing(p):
    """Hetumūlakaṃ. / Paṭiccavāro. / Paccayavāre anulomaṃ. / Pañhāvārassa vibhaṅgo. : the line that closes a part, or None"""
    if p in CLOSE:
        return CLOSE[p]
    m = re.fullmatch(r"(\w+) niṭṭhitaṃ\.", p)
    if m and m[1] in TOPIC:
        return f"The {TOPIC[m[1]].lower()} {'are' if m[1] in ('Cūḷantaradukaṃ', 'Mahantaradukaṃ', 'Piṭṭhidukaṃ') else 'is'} complete."
    m = re.fullmatch(r"(\w+?duk)a(\w+?tik)aṃ niṭṭhitaṃ\.", p)
    if m and m[1] + "aṃ" in TOPIC and cap(m[2]) + "aṃ" in TOPIC:  # Hetudukakusalattikaṃ
        return f"The {low_name(TOPIC[m[1] + 'aṃ'])} and {low_name(TOPIC[cap(m[2]) + 'aṃ'])} are complete."
    m = re.fullmatch(r"(\w+?gocchak)a(\w+?tik)aṃ niṭṭhitaṃ\.", p)
    if m and m[1] + "aṃ" in TOPIC and cap(m[2]) + "aṃ" in TOPIC:
        return f"The {low_name(TOPIC[m[1] + 'aṃ'])} and {low_name(TOPIC[cap(m[2]) + 'aṃ'])} are complete."
    m = re.fullmatch(r"(\w+?tik)a(\w+?(?:duk|gocchak))aṃ niṭṭhitaṃ\.", p)
    if m and m[1] + "aṃ" in TOPIC and cap(m[2]) + "aṃ" in TOPIC:  # Kusalattikaāsavagocchakaṃ
        return f"The {low_name(TOPIC[m[1] + 'aṃ'])} and {low_name(TOPIC[cap(m[2]) + 'aṃ'])} are complete."
    if p in DONE_WITH:
        return DONE_WITH[p]
    m = re.fullmatch(r"(\w+)aṃ niṭṭhitaṃ\.", p)
    for k in range(4, len(m[1]) - 4) if m else ():  # Kusalattikasanidassanattikaṃ, Hetudukaāsavagocchakaṃ
        if m[1][k] == "a" and m[1][k - 1] == "k" and topic(m[1][:k + 1]) and topic(m[1][k + 1:] + "aṃ"):
            return f"The {low_name(topic(m[1][:k + 1]))} and {low_name(topic(m[1][k + 1:] + 'aṃ'))} are complete."
    m = re.fullmatch(r"(\w+vār(?:e|assa) )?(\w+)\.?", p)
    if not m or m[2].endswith("paccayā"):
        return None
    where = " in " + ref(re.sub("(e|assa) $", "o", m[1]).lower()) if m[1] else ""
    s = m[2][0].lower() + m[2][1:]
    try:
        return cap(IN.get(s) or ref(s)) + where + "."
    except (KeyError, ValueError):
        return None


LETTER = {"Ka": "a", "Kha": "b", "Ga": "c", "Gha": "d"}
VERSE = {
    "Dvikkhattuṃ kāmacchandena, catukkhattuṃ paṭighena ca;": "Twice with sensual desire, and four times with aversion;",
    "Uddhaccaṃ vicikicchā ca, ubhopete sakiṃ sakiṃ;": "Restlessness and doubt, both of these once each;",
    "Nīvaraṇānaṃ nīvaraṇehi, aṭṭhavidhaṃ payojanaṃ.": "Of hindrances with hindrances, the joining is eightfold.",
    "tikañca paṭṭhānavaraṃ dukuttamaṃ,": "The excellent Conditional Relations of triads, and of the supreme pairs,",
    "Dukaṃ tikañceva tikaṃ dukañca;": "Of pairs with triads, and of triads with pairs;",
    "Tikaṃ tikañceva dukaṃ dukañca,": "Of triads with triads, and of pairs with pairs:",
}
ONCE_ONLY = {  # running notes of 2-01 without brackets
    "Paccanīye – nahetuyā tettiṃsa pañhā, sattasu ṭhānesu satta mohā uddharitabbā mūlapadesuyeva. Naārammaṇe satta cittasamuṭṭhānā uddharitabbā.":
        "In the negative method – for not-root there are thirty-three questions; in seven places, seven delusions should be extracted, only in the first items. "
        "For not-object, seven mind-produced material forms should be extracted.",
    "Savitakkasavicāramūlakā satta pañhā naadhipatiyā kātabbā.":
        "The seven questions based on a state with thinking and holding the thought should be worked out for not-predominance.",
    "Naanantarampi {naanantarepi (ka.)} nasamanantarampi naaññamaññampi naupanissayampi satta pañhā rūpaṃyeva. Napurejāte sattatiṃsa paṭiccavārapaccanīyasadisaṃ. "
    "Napacchājāte sattatiṃsa, naāsevanepi sadisaṃ. Yattha avitakkavicāramattopi āgacchati, tattha vipākā kātabbā.":
        "For not-proximity [variant: naanantarepi (Ka.)], not-immediate-proximity, not-mutual and not-strong-support alike there are seven questions, with only material form. "
        "Thirty-seven for not-pre-arising, the same as the negative method in the dependence section. Thirty-seven for not-post-arising; not-repetition is the same too. "
        "Where a state without thinking and with only holding the thought also occurs, it should be worked out as resultant.",
}
HOMAGE = {"Namo tassa bhagavato arahato sammāsambuddhassa": "Homage to the Blessed One, the arahant, the Fully Awakened Buddha"}

# ---------------------------------------------------------------- one line


def cap(s):
    return s[0] + s[1].upper() + s[2:] if s[0] == '"' else s[0].upper() + s[1:]


def low_name(s):
    """the name of a triad or pair inside a sentence"""
    return s.lower()


def grasped(p):
    """2-10: Yaṃ vatthuṃ parāmasantassa micchattaniyatā khandhā uppajjanti, taṃ vatthu … : a sentence with a frame of its own"""
    k = "Yaṃ vatthuṃ parāmasantassa micchattaniyatā khandhā uppajjanti, taṃ vatthu micchattaniyatānaṃ khandhānaṃ ārammaṇapaccayena paccayo."
    e = ("When aggregates fixed in wrongness arise in one who misapprehends some matter, that matter is an object condition "
         "for the aggregates fixed in wrongness.")
    a, _, b = p.partition(k)
    return f"{running(a.strip())} {e}{' ' + b.strip() if b.strip() else ''}" if k in p and re.fullmatch(r"( \(\d+\))?", b) else None


def defined(p):
    """a line of the explanation of the conditions (1-00), or None"""
    m = re.match(r"(\w+)paccayoti – ", p)  # the name being defined, then the dash
    if "paccayena paccayo" not in p:
        return None
    try:
        sents = [define(s.strip()[:-1]) for s in re.findall(r"(?:\([^)]*\)|[^.(])+\.", p[m.end() if m else 0:])]
    except ValueError:
        if m:
            raise
        return None
    start = cap(name(m[1])) + " – " + sents.pop(0) + ". " if m else ""
    return (start + " ".join(cap(s) + "." for s in sents)).strip()


ALSO = re.compile(rf"(\b(?:is|are) (?:an? )?(?:{KIND_NAMES.replace('kind of', 'kinds? of')})s?) and (?:(?=(?:has|have) roots\b)|(?:is|are) (?=subject to|associated with|defiled|misapprehended))")  # X ceva Y ca
DOES = re.compile(r"\b(is|are) (not )?(aris|exist|accompany|lead)ing(?= (?:from mind|together with mind|mind|out|to|neither)\b)")


def does(m):
    """not "a state that is (not) leading out": a state that leads out, that does not lead out"""
    v = m[3] + "e" * (m[3] == "aris")
    if m[2]:
        return f"do{'es' * (m[1] == 'is')} not {v}"
    return v if m[1] == "are" else v[:-1] + "ies" if v[-1] == "y" else v + "s"


def line(p):
    """English of one Pāli line (without its block ID)."""
    NOW["neg"] = bool(NEGLINE.search(p))
    p = p.replace("↩️", "").strip()
    if p.startswith("#"):
        h, t = p.split(" ", 1)
        return f"{h} *{head(t[1:-1])}*" if t[0] == "*" else f"{h} {head(t, PLAIN)}"
    if p in HOMAGE | ONCE_ONLY:
        return (HOMAGE | ONCE_ONLY)[p]
    m = re.fullmatch(r"\((Ka|Kha|Ga|Gha)\) (.+)", p)
    if m:
        return f"({LETTER[m[1]]}) {VERSE[m[2]]}"
    if p in VERSE:
        return VERSE[p]
    m = re.fullmatch(r"Cha (\w+)amhi nayā sugambhīrāti\.", p)
    if m:
        return f"Six very deep ways in the {METHOD[m[1]]}."
    if re.fullmatch(r"\w+paccayo(, \w+paccayo)+ti\.", p):
        return cap(", ".join(name(x) for x in re.findall(r"(\w+?)paccayo", p))) + "."
    # the question section: the Pāli has no question mark, and its last questions are shortened to their conditions
    question = "uppajjeyy" in p or re.fullmatch(r"\w+paccayā \w+paccayā[\w …]*vigatapaccayā(…pe…)?\.", p) is not None
    return DOES.sub(does, ALSO.sub(r"\1 and also ", closing(p) or grasped(p) or defined(p) or running(p, question)))
