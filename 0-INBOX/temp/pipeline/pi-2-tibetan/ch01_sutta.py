"""Chapter 1, Khandhavibhanga, Suttantabhajaniya."""

HEADS = {
    "0": "ཆོས་མངོན་པའི་སྡེ་སྣོད།", "2-0": "རྣམ་པར་དབྱེ་བའི་གཞུང་།",
    "2-1-0": "ཕུང་པོ་རྣམ་པར་དབྱེ་བ།", "2-1-1-0": "མདོ་སྡེའི་རབ་དབྱེ།",
    "2-1-1-1-0": "གཟུགས་ཀྱི་ཕུང་པོ།", "2-1-1-2-0": "ཚོར་བའི་ཕུང་པོ།", "2-1-1-3-0": "འདུ་ཤེས་ཀྱི་ཕུང་པོ།",
    "2-1-1-4-0": "འདུ་བྱེད་ཀྱི་ཕུང་པོ།", "2-1-1-5-0": "རྣམ་པར་ཤེས་པའི་ཕུང་པོ།",
}


def table(rows):
    return dict(r.split("|", 1) for r in rows.strip().split("\n"))


X = {}
X["namo tassa bhagavato arahato sammāsambuddhassa"] = "བཅོམ་ལྡན་འདས་དགྲ་བཅོམ་པ་ཡང་དག་པར་རྫོགས་པའི་སངས་རྒྱས་དེ་ལ་ཕྱག་འཚལ་ལོ"

# the five aggregates: nominative Pali forms -> (Tibetan noun, Pali gender row)
AGG = [("rūpa", "གཟུགས"), ("vedanā", "ཚོར་བ"), ("saññā", "འདུ་ཤེས"), ("saṅkhārā", "འདུ་བྱེད"), ("viññāṇa", "རྣམ་པར་ཤེས་པ")]
for pali, bo in [("rūpakkhandho", "གཟུགས་ཀྱི་ཕུང་པོ"), ("vedanākkhandho", "ཚོར་བའི་ཕུང་པོ"), ("saññākkhandho", "འདུ་ཤེས་ཀྱི་ཕུང་པོ"),
                 ("saṅkhārakkhandho", "འདུ་བྱེད་ཀྱི་ཕུང་པོ"), ("viññāṇakkhandho", "རྣམ་པར་ཤེས་པའི་ཕུང་པོ")]:
    X[pali] = bo
    X["tattha katamo " + pali] = f"དེ་ལ་{bo}་གང་ཞེ་ན"
    X["ayaṃ vuccati " + pali] = f"འདི་ནི་{bo}་ཞེས་བྱའོ"
X["pañcakkhandhā"] = "ཕུང་པོ་ལྔ་ནི"
X["suttantabhājanīyaṃ"] = "མདོ་སྡེའི་རབ་དབྱེའོ"

# qualities, in every gender / number
QUAL = {
    "atīt": "འདས་པ", "anāgat": "མ་འོངས་པ", "paccuppann": "ད་ལྟར་བྱུང་བ", "ajjhatt": "ནང་གི་བ", "bahiddhā": "ཕྱི་རོལ་གྱི་བ",
    "oḷārik": "རགས་པ", "sukhum": "ཕྲ་བ", "hīn": "དམན་པ", "paṇīt": "གྱ་ནོམ་པ", "dūre": "རིང་བ", "santike": "ཉེ་བ",
}
ENDS = ["o", "aṃ", "ā", "e", ""]
for stem, bo in QUAL.items():
    for end in ENDS:
        q = stem + end
        for noun, n in AGG:
            nouns = {"rūpa": ["rūpaṃ"], "vedanā": ["vedanā"], "saññā": ["saññā"], "saṅkhārā": ["saṅkhārā"],
                     "viññāṇa": ["viññāṇaṃ"]}[noun]
            for word in nouns:
                for w in ("katamo", "katamā", "katamaṃ", "katame"):
                    X[f"tattha {w} {word} {q}"] = f"དེ་ལ་{n}་{bo}་གང་ཞེ་ན"
                for v in ("idaṃ vuccati", "ayaṃ vuccati", "ime vuccanti"):
                    X[f"{v} {word} {q}"] = f"འདི་ནི་{n}་{bo}་ཞེས་བྱའོ"
for noun, n in AGG:
    word = {"rūpa": "rūpaṃ", "viññāṇa": "viññāṇaṃ"}.get(noun, noun)
    for a, b, pa, pb in [("oḷārik", "sukhum", "རགས་པ", "ཕྲ་བ"), ("hīn", "paṇīt", "དམན་པ", "གྱ་ནོམ་པ")]:
        for end in ("aṃ", "ā"):
            for w in ("katamā", "katamaṃ", "katame"):
                X[f"tattha {w} {word} {a}{end} {b}{end}"] = f"དེ་ལ་{n}་{pa}་དང་{pb}་གང་ཞེ་ན"

# ---- the opening and closing formula of each aggregate ----
for any_, w, q1, q2, rel in [
        ("yaṃ kiñci", "rūpaṃ", "atītānāgatapaccuppannaṃ", "ajjhattaṃ vā bahiddhā vā oḷārikaṃ vā sukhumaṃ vā hīnaṃ vā", "yaṃ"),
        ("yā kāci", "vedanā", "atītānāgatapaccuppannā", "ajjhattā vā bahiddhā vā oḷārikā vā sukhumā vā hīnā vā", "yā"),
        ("yā kāci", "saññā", "atītānāgatapaccuppannā", "ajjhattā vā bahiddhā vā oḷārikā vā sukhumā vā", "yā"),
        ("ye keci", "saṅkhārā", "atītānāgatapaccuppannā", "ajjhattā vā bahiddhā vā oḷārikā vā sukhumā vā hīnā vā", "ye"),
        ("yaṃ kiñci", "viññāṇaṃ", "atītānāgatapaccuppannaṃ", "ajjhattaṃ vā bahiddhā vā oḷārikaṃ vā sukhumaṃ vā hīnaṃ vā", "yaṃ")]:
    n = dict(AGG)[{"rūpaṃ": "rūpa", "viññāṇaṃ": "viññāṇa"}.get(w, w)]
    tail = "ནང་ངམ་ཕྱི་རོལ་ལམ། རགས་པའམ་ཕྲ་བའམ" + ("། དམན་པའམ" if "hīn" in q2 else "")
    X[f"{any_} {w} {q1} {q2}"] = f"{n}་འདས་པ་དང་མ་འོངས་པ་དང་ད་ལྟར་བྱུང་བ་གང་ཅི་ཡང་རུང་བ། {tail}"
for end, rel in [("aṃ", "yaṃ"), ("ā", "yā"), ("ā", "ye")]:
    X[f"paṇīt{end} vā {rel} dūre santike vā"] = "གྱ་ནོམ་པའམ། གང་རིང་བའམ་ཉེ་བ"
    X[f"hīn{end} vā paṇīt{end} vā {rel} dūre santike vā tadekajjhaṃ abhisaññūhitvā abhisaṅkhipitvā"] = "དམན་པའམ་གྱ་ནོམ་པའམ། གང་རིང་བའམ་ཉེ་བ་དེ་དག་གཅིག་ཏུ་བསྡུས་ཤིང་མདོར་བསྡུས་ནས"
X["tadekajjhaṃ abhisaññūhitvā abhisaṅkhipitvā"] = "དེ་དག་གཅིག་ཏུ་བསྡུས་ཤིང་མདོར་བསྡུས་ནས"

# ---- past / future / present ----
PAST = "འདས་པ། འགགས་པ། བྲལ་བ། རྣམ་པར་འགྱུར་བ། ནུབ་པ། རབ་ཏུ་ནུབ་པ། སྐྱེས་ནས་བྲལ་བ། འདས་པ"
FUT = "མ་སྐྱེས་པ། མ་གྱུར་པ། ཡང་དག་པར་མ་སྐྱེས་པ། མ་གྲུབ་པ། མངོན་པར་མ་གྲུབ་པ"
FUT2 = "མ་བྱུང་བ། མི་འབྱུང་བ། ཡང་དག་པར་མ་བྱུང་བ། མ་ལངས་པ། ཡང་དག་པར་མ་ལངས་པ། མ་འོངས་པ"
NOWQ = "སྐྱེས་པ། གྱུར་པ། ཡང་དག་པར་སྐྱེས་པ། གྲུབ་པ། མངོན་པར་གྲུབ་པ། བྱུང་བ། འབྱུང་བ། ཡང་དག་པར་འབྱུང་བ། ལངས་པ། ཡང་དག་པར་ལངས་པ། ད་ལྟར་བྱུང་བ"
IN_PAST, IN_FUT, IN_NOW = "འདས་པའི་ཆར་བསྡུས་པ", "མ་འོངས་པའི་ཆར་བསྡུས་པ", "ད་ལྟར་བྱུང་བའི་ཆར་བསྡུས་པ"
G4 = "འབྱུང་བ་ཆེན་པོ་བཞི་དང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་གཟུགས"
X["cattāro ca mahābhūtā catunnañca mahābhūtānaṃ upādāyarūpaṃ"] = G4
for g, e in [("yaṃ rūpaṃ", "aṃ"), ("yā vedanā", "ā"), ("yā saññā", "ā"), ("ye saṅkhārā", "ā"), ("yaṃ viññāṇaṃ", "aṃ")]:
    n = {"yaṃ rūpaṃ": "གཟུགས", "yā vedanā": "ཚོར་བ", "yā saññā": "འདུ་ཤེས", "ye saṅkhārā": "འདུ་བྱེད", "yaṃ viññāṇaṃ": "རྣམ་པར་ཤེས་པ"}[g]
    past = " ".join(w + e for w in ["atīt", "niruddh", "vigat", "vipariṇat", "atthaṅgat", "abbhatthaṅgat"])
    X[f"{g} {past} uppajjitvā vigat{e} atīt{e}"] = f"{n}་གང་{PAST}"
    X[f"{g} {past} uppajjitvā vigat{e}"] = f"{n}་གང་འདས་པ། འགགས་པ། བྲལ་བ། རྣམ་པར་འགྱུར་བ། ནུབ་པ། རབ་ཏུ་ནུབ་པ། སྐྱེས་ནས་བྲལ་བ"
    X[f"{g} {past} uppajjitvā vigat{e} atīt{e} atītaṃsena"] = f"{n}་གང་{PAST}། འདས་པའི་ཆར"
    X[f"atīt{e} atītaṃsena saṅgahit{e}"] = f"འདས་པ། {IN_PAST}"
    X[f"atītaṃsena saṅgahit{e}"] = IN_PAST
    X["saṅgahit" + e] = "བསྡུས་པ"
    fut = [w + e for w in ["ajāt", "abhūt", "asañjāt", "anibbatt", "anabhinibbatt", "apātubhūt", "anuppann", "asamuppann", "anuṭṭhit", "asamuṭṭhit", "anāgat"]]
    X[f"{g} " + " ".join(fut[:5])] = f"{n}་གང་{FUT}"
    X[" ".join(fut[5:]) + f" anāgataṃsena saṅgahit{e}"] = f"{FUT2}། {IN_FUT}"
    X[f"{g} " + " ".join(fut) + " anāgataṃsena"] = f"{n}་གང་{FUT}། {FUT2}། མ་འོངས་པའི་ཆར"
    X[f"{g} " + " ".join(fut) + f" anāgataṃsena saṅgahit{e}"] = f"{n}་གང་{FUT}། {FUT2}། {IN_FUT}"
    X[f"{g} " + " ".join(fut[:6])] = f"{n}་གང་{FUT}། མ་བྱུང་བ"
    now = [w + e for w in ["jāt", "bhūt", "sañjāt", "nibbatt", "abhinibbatt", "pātubhūt", "uppann", "samuppann", "uṭṭhit", "samuṭṭhit", "paccuppann"]]
    X[f"{g} " + " ".join(now)] = f"{n}་གང་{NOWQ}"
    X[f"{g} " + " ".join(now[:6])] = f"{n}་གང་སྐྱེས་པ། གྱུར་པ། ཡང་དག་པར་སྐྱེས་པ། གྲུབ་པ། མངོན་པར་གྲུབ་པ། བྱུང་བ"
    X[" ".join(now[6:])] = "འབྱུང་བ། ཡང་དག་པར་འབྱུང་བ། ལངས་པ། ཡང་དག་པར་ལངས་པ། ད་ལྟར་བྱུང་བ"
    X[f"paccuppann{e} paccuppannaṃsena saṅgahit{e}"] = f"ད་ལྟར་བྱུང་བ། {IN_NOW}"
    X[f"paccuppannaṃsena saṅgahit{e}"] = IN_NOW

    # ---- internal / external ----
    own = "niyakaṃ pāṭipuggalikaṃ upādinnaṃ" if e == "aṃ" else "niyakā pāṭipuggalikā upādinnā"
    mine = "སེམས་ཅན་དེ་དང་དེ་དག་གི་ནང་དང་སོ་སོ་རང་གི། རང་ལ་ངེས་པ། གང་ཟག་སོ་སོའི"
    their = "སེམས་ཅན་གཞན་དང་གང་ཟག་གཞན་དེ་དང་དེ་དག་གི་ནང་དང་སོ་སོ་རང་གི། རང་ལ་ངེས་པ། གང་ཟག་སོ་སོའི"
    X[f"{g} tesaṃ tesaṃ sattānaṃ ajjhattaṃ paccattaṃ {own}"] = f"{n}་གང་{mine}། ཉེ་བར་བླངས་པ"
    X[f"{g} tesaṃ tesaṃ parasattānaṃ parapuggalānaṃ ajjhattaṃ paccattaṃ {own}"] = f"{n}་གང་{their}། ཉེ་བར་བླངས་པ"
    head, last = own.rsplit(" ", 1)
    X[f"{g} tesaṃ tesaṃ parasattānaṃ parapuggalānaṃ ajjhattaṃ paccattaṃ {head}"] = f"{n}་གང་{their}"
    X[last] = "ཉེ་བར་བླངས་པ"

# lists
SIX = ["cakkhu", "sota", "ghāna", "jivhā", "kāya", "mano"]
SIXBO = ["མིག་གི", "རྣ་བའི", "སྣའི", "ལྕེའི", "ལུས་ཀྱི", "ཡིད་ཀྱི"]
ATOM = {"sukhā vedanā": "ཚོར་བ་བདེ་བ", "dukkhā vedanā": "ཚོར་བ་སྡུག་བསྔལ་བ", "adukkhamasukhā vedanā": "ཚོར་བ་སྡུག་བསྔལ་ཡང་མ་ཡིན་བདེ་བ་ཡང་མ་ཡིན་པ",
        "rūpā": "གཟུགས་རྣམས", "saddā": "སྒྲ་རྣམས", "gandhā": "དྲི་རྣམས", "rasā": "རོ་རྣམས", "phoṭṭhabbā": "རེག་བྱ་རྣམས"}
for p, b in zip(SIX, SIXBO):
    ATOM[f"{p}samphassajā saññā"] = f"{b}་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་འདུ་ཤེས"
    ATOM[f"{p}samphassajā cetanā"] = f"{b}་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སེམས་པ"
    ATOM[f"{p}samphassajā"] = f"{b}་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི"
    ATOM[f"{p}viññāṇaṃ"] = f"{b}་རྣམ་པར་ཤེས་པ"
ATOM["saññā"] = "འདུ་ཤེས"
ATOM["cetanā"] = "སེམས་པ"


def listing(c):
    words, out, i = c.split(), [], 0
    while i < len(words):
        for k in (3, 2, 1):
            key = " ".join(words[i:i + k])
            if i + k <= len(words) and key in ATOM:
                out.append(ATOM[key])
                i += k
                break
        else:
            return None
    return "། ".join(out)


# low / excellent matter, far / near matter
LOW = "སེམས་ཅན་དེ་དང་དེ་དག་གིས་མི་མགུ་བ། ཁྱད་དུ་བསད་པ། སྨད་པ། བརྙས་པ། རིམ་གྲོར་མ་བྱས་པ། དམན་པ། དམན་པར་བརྩི་བ། དམན་པར་ཀུན་གྱིས་འདོད་པ"
HIGH = "སེམས་ཅན་དེ་དང་དེ་དག་གིས་མི་མགུ་བ་མ་ཡིན་པ། ཁྱད་དུ་མ་བསད་པ། མ་སྨད་པ། མ་བརྙས་པ། རིམ་གྲོར་བྱས་པ། གྱ་ནོམ་པ། གྱ་ནོམ་པར་བརྩི་བ། གྱ་ནོམ་པར་ཀུན་གྱིས་འདོད་པ"
X.update(table(f"""
yaṃ rūpaṃ tesaṃ tesaṃ sattānaṃ uññātaṃ avaññātaṃ hīḷitaṃ paribhūtaṃ acittīkataṃ hīnaṃ hīnamataṃ hīnasammataṃ|གཟུགས་གང་{LOW}
aniṭṭhaṃ akantaṃ amanāpaṃ|མི་འདོད་པ། མི་སྡུག་པ། ཡིད་དུ་མི་འོང་བ
yaṃ rūpaṃ tesaṃ tesaṃ sattānaṃ anuññātaṃ anavaññātaṃ ahīḷitaṃ aparibhūtaṃ cittīkataṃ paṇītaṃ paṇītamataṃ paṇītasammataṃ iṭṭhaṃ kantaṃ|གཟུགས་གང་{HIGH}། འདོད་པ། སྡུག་པ
manāpaṃ|ཡིད་དུ་འོང་བ
taṃ taṃ vā pana rūpaṃ upādāyupādāya rūpaṃ hīnaṃ paṇītaṃ daṭṭhabbaṃ|ཡང་ན་གཟུགས་དེ་དང་དེ་ལ་བལྟོས་ཏེ་གཟུགས་དམན་པ་དང་གྱ་ནོམ་པར་བལྟ་བར་བྱའོ
taṃ taṃ vā pana rūpaṃ upādāyupādāya rūpaṃ dūre santike daṭṭhabbaṃ|ཡང་ན་གཟུགས་དེ་དང་དེ་ལ་བལྟོས་ཏེ་གཟུགས་རིང་བ་དང་ཉེ་བར་བལྟ་བར་བྱའོ
cakkhāyatanaṃ|མིག་གི་སྐྱེ་མཆེད
phoṭṭhabbāyatanaṃ|རེག་བྱའི་སྐྱེ་མཆེད
itthindriyaṃ|མོའི་དབང་པོ
kabaḷīkāro āhāro|ཁམ་གྱི་ཟས
yaṃ vā panaññampi atthi rūpaṃ anāsanne anupakaṭṭhe dūre asantike|ཡང་ན་མི་འདབ་པ། མི་ཉེ་བ། རིང་བ། མི་འཁྲིས་པའི་གཟུགས་གཞན་གང་ཡོད་པ
yaṃ vā panaññampi atthi rūpaṃ āsanne|ཡང་ན་འདབ་པའི་གཟུགས་གཞན་གང་ཡོད་པ
upakaṭṭhe avidūre santike|ཉེ་བ། མི་རིང་བ། འཁྲིས་པ
"""))

# ---- coarse/fine, low/excellent, far/near for the mental aggregates ----
FEEL = {  # Pali description stem -> Tibetan
    "akusal": "མི་དགེ་བ", "kusal": "དགེ་བ", "abyākat": "ལུང་དུ་མ་བསྟན་པ", "kusalābyākat": "དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པ",
    "kusalākusal": "དགེ་བ་དང་མི་དགེ་བ", "akusalābyākat": "མི་དགེ་བ་དང་ལུང་དུ་མ་བསྟན་པ", "sāsav": "ཟག་པ་དང་བཅས་པ", "anāsav": "ཟག་པ་མེད་པ",
}
SUBJ = {}  # any case form of a phrase naming a kind of aggregate -> (kind, noun or "")
NOUNS = {"vedanā": ("ཚོར་བ", ["vedanā", "vedanāya", "vedanāhi"]),
         "saññā": ("འདུ་ཤེས", ["saññā", "saññāya", "saññāhi", "saññaṃ"]),
         "saṅkhārā": ("འདུ་བྱེད", ["saṅkhārā", "saṅkhārehi", "saṅkhārānaṃ", "saṅkhāre"]),
         "viññāṇa": ("རྣམ་པར་ཤེས་པ", ["viññāṇaṃ", "viññāṇā", "viññāṇassa", "viññāṇehi"])}
KIND = {}
for stem, bo in FEEL.items():
    for end in ("o", "aṃ", "ā", "āya", "āhi", "assa", "ānaṃ", "ehi"):
        KIND[stem + end] = bo
    if stem == "kusalābyākat" or stem == "akusalābyākat":
        pass
for end in ("o", "aṃ", "ā", "āya", "āhi", "assa", "ānaṃ", "ehi"):
    pass
SAMP = {"sampayutt" + e: "་དང་མཚུངས་པར་ལྡན་པ" for e in ("ā", "aṃ", "āya", "āhi", "assa", "ānaṃ", "ehi", "āyaṃ")}
HEDONIC = {
    ("dukkhāya", "vedanāya"): "སྡུག་བསྔལ་བའི་ཚོར་བ", ("sukhāya", "vedanāya"): "བདེ་བའི་ཚོར་བ",
    ("adukkhamasukhāya", "vedanāya"): "སྡུག་བསྔལ་ཡང་མིན་བདེ་བ་ཡང་མིན་པའི་ཚོར་བ",
    ("sukhāya", "ca", "adukkhamasukhāya", "ca", "vedanāhi"): "བདེ་བ་དང་སྡུག་མིན་བདེ་མིན་གྱི་ཚོར་བ",
    ("dukkhāya", "ca", "adukkhamasukhāya", "ca", "vedanāhi"): "སྡུག་བསྔལ་དང་སྡུག་མིན་བདེ་མིན་གྱི་ཚོར་བ",
    ("sukhadukkhāhi", "vedanāhi"): "བདེ་སྡུག་གི་ཚོར་བ",
}
FELT = {  # kinds used when the noun is feeling itself
    ("dukkhā",): "སྡུག་བསྔལ་བ", ("dukkhāya",): "སྡུག་བསྔལ་བ", ("sukhā",): "བདེ་བ", ("sukhāya",): "བདེ་བ",
    ("adukkhamasukhā",): "སྡུག་མིན་བདེ་མིན", ("adukkhamasukhāya",): "སྡུག་མིན་བདེ་མིན",
    ("sukhā", "ca", "adukkhamasukhā", "ca"): "བདེ་བ་དང་སྡུག་མིན་བདེ་མིན", ("dukkhā", "ca", "adukkhamasukhā", "ca"): "སྡུག་བསྔལ་དང་སྡུག་མིན་བདེ་མིན",
    ("sukhāya", "ca", "adukkhamasukhāya", "ca"): "བདེ་བ་དང་སྡུག་མིན་བདེ་མིན", ("dukkhāya", "ca", "adukkhamasukhāya", "ca"): "སྡུག་བསྔལ་དང་སྡུག་མིན་བདེ་མིན",
    ("sukhadukkhā",): "བདེ་སྡུག", ("sukhadukkhāhi",): "བདེ་སྡུག",
    ("asamāpannassa",): "སྙོམས་པར་མ་ཞུགས་པའི", ("samāpannassa",): "སྙོམས་པར་ཞུགས་པའི",
}
PLAIN = {"o", "aṃ", "ā"}
PRED = {}
for stem, bo in [("oḷārik", "རགས་པ"), ("sukhum", "ཕྲ་བ"), ("hīn", "དམན་པ"), ("paṇīt", "གྱ་ནོམ་པ")]:
    for e in PLAIN:
        PRED[stem + e] = bo


def noun_phrase(words):
    """Read one 'kind + noun' phrase from the front of words -> (Tibetan, words consumed)."""
    # hedonic tone + 'sampayutta' + noun
    for key, bo in HEDONIC.items():
        k = len(key)
        if tuple(words[:k]) == key and len(words) > k and words[k] in SAMP:
            used, noun = k + 1, ""
            for _n, (nbo, forms) in NOUNS.items():
                if len(words) > used and words[used] in forms:
                    noun, used = nbo, used + 1
                    break
            if noun:
                return f"{bo}་དང་མཚུངས་པར་ལྡན་པའི་{noun}", used
    kind, used = None, 0
    for key in sorted(FELT, key=len, reverse=True):
        if tuple(words[:len(key)]) == key:
            kind, used = FELT[key], len(key)
            break
    if kind is None and words and words[0] in KIND:
        kind, used = KIND[words[0]], 1
    if kind is None:
        return None, 0
    for _n, (nbo, forms) in NOUNS.items():
        if len(words) > used and words[used] in forms:
            if kind.endswith("འི"):
                return f"{kind}་{nbo}", used + 1
            return f"{nbo}་{kind}", used + 1
    return None, 0


def far_near(c):
    words = c.split()
    tail = words[-1] if words else ""
    if tail in PRED:  # "<kind noun> coarse/fine/low/excellent"
        bo, used = noun_phrase(words[:-1])
        if bo and used == len(words) - 1:
            return f"{bo}་ནི་{PRED[tail]}འོ"
        return None
    first, used = noun_phrase(words)
    if not first:
        return None
    rest = words[used:]
    if rest[-1:] not in (["dūre"], ["santike"]):
        return None
    second, used2 = noun_phrase(rest[:-1])
    if not second or used2 != len(rest) - 1:
        return None
    if rest[-1] == "dūre":
        return f"{first}་ནི་{second}་ལས་རིང་བའོ"
    return f"{first}་ནི་{second}་དང་ཉེའོ"


for w, n in [("vedanaṃ", "ཚོར་བ"), ("saññaṃ", "འདུ་ཤེས"), ("viññāṇaṃ", "རྣམ་པར་ཤེས་པ"), ("saṅkhāre", "འདུ་བྱེད")]:
    nom = {"vedanaṃ": "vedanā", "saññaṃ": "saññā", "viññāṇaṃ": "viññāṇaṃ", "saṅkhāre": "saṅkhārā"}[w]
    det = "te te" if w == "saṅkhāre" else "taṃ taṃ"
    for a, b, bo in [("oḷārik", "sukhum", "རགས་པ་དང་ཕྲ་བ"), ("hīn", "paṇīt", "དམན་པ་དང་གྱ་ནོམ་པ")]:
        end = {"viññāṇaṃ": ("aṃ", "aṃ"), "vedanaṃ": ("ā", "ā"), "saññaṃ": ("ā", "ā"), "saṅkhāre": ("ā", "ā")}[w]
        verb = "daṭṭhabbaṃ" if w == "viññāṇaṃ" else "daṭṭhabbā"
        X[f"{det} vā pana {w} upādāyupādāya {nom} {a}{end[0]} {b}{end[1]} {verb}"] = f"ཡང་ན་{n}་དེ་དང་དེ་ལ་བལྟོས་ཏེ་{n}་{bo}ར་བལྟ་བར་བྱའོ"
    verb = "daṭṭhabbaṃ" if w == "viññāṇaṃ" else "daṭṭhabbā"
    X[f"{det} vā pana {w} upādāyupādāya {nom} dūre santike {verb}"] = f"ཡང་ན་{n}་དེ་དང་དེ་ལ་བལྟོས་ཏེ་{n}་རིང་བ་དང་ཉེ་བར་བལྟ་བར་བྱའོ"


# ---- split forms of the past / future / present lists ----
for g, e, n in [("yā saññā", "ā", "འདུ་ཤེས"), ("ye saṅkhārā", "ā", "འདུ་བྱེད"), ("yaṃ viññāṇaṃ", "aṃ", "རྣམ་པར་ཤེས་པ")]:
    def f(ws):
        return " ".join(w + e for w in ws.split())
    X[f"{g} " + f("jāt bhūt sañjāt nibbatt abhinibbatt pātubhūt uppann samuppann uṭṭhit samuṭṭhit paccuppann")] = f"{n}་གང་{NOWQ}"
    X[f"{g} " + f("ajāt abhūt asañjāt anibbatt")] = f"{n}་གང་མ་སྐྱེས་པ། མ་གྱུར་པ། ཡང་དག་པར་མ་སྐྱེས་པ། མ་གྲུབ་པ"
    X[f("anabhinibbatt apātubhūt anuppann asamuppann anuṭṭhit asamuṭṭhit anāgat") + f" anāgataṃsena saṅgahit{e}"] = f"མངོན་པར་མ་གྲུབ་པ། {FUT2}། {IN_FUT}"
    X[f"{g} " + f("jāt bhūt sañjāt nibbatt abhinibbatt")] = f"{n}་གང་སྐྱེས་པ། གྱུར་པ། ཡང་དག་པར་སྐྱེས་པ། གྲུབ་པ། མངོན་པར་གྲུབ་པ"
    X[f("pātubhūt uppann samuppann uṭṭhit samuṭṭhit paccuppann") + f" paccuppannaṃsena saṅgahit{e}"] = f"བྱུང་བ། འབྱུང་བ། ཡང་དག་པར་འབྱུང་བ། ལངས་པ། ཡང་དག་པར་ལངས་པ། ད་ལྟར་བྱུང་བ། {IN_NOW}"
    X[f("uppann samuppann uṭṭhit samuṭṭhit paccuppann") + f" paccuppannaṃsena saṅgahit{e}"] = f"འབྱུང་བ། ཡང་དག་པར་འབྱུང་བ། ལངས་པ། ཡང་དག་པར་ལངས་པ། ད་ལྟར་བྱུང་བ། {IN_NOW}"
X["paṭighasamphassajā saññā oḷārikā"] = "ཐོགས་པའི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་འདུ་ཤེས་ནི་རགས་པའོ"
X["adhivacanasamphassajā saññā sukhumā"] = "ཚིག་བླ་དགས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་འདུ་ཤེས་ནི་ཕྲ་བའོ"

X["yā saññā jātā bhūtā sañjātā nibbattā abhinibbattā pātubhūtā uppannā samuppannā uṭṭhitā samuṭṭhitā"] = "འདུ་ཤེས་གང་སྐྱེས་པ། གྱུར་པ། ཡང་དག་པར་སྐྱེས་པ། གྲུབ་པ། མངོན་པར་གྲུབ་པ། བྱུང་བ། འབྱུང་བ། ཡང་དག་པར་འབྱུང་བ། ལངས་པ། ཡང་དག་པར་ལངས་པ"


def translate(c):
    return listing(c) or far_near(c)
