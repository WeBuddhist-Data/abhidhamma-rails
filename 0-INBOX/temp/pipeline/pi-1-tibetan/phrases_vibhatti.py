"""The form chapter's detailed explanation (1-2-3-0 onward): sense bases, lists and question frames."""

import re

import phrases_rupa as rp
from phrases_lokuttara import table

X = {}
HEADS = {
    "1-2-3-0": "གཟུགས་ཀྱི་རྣམ་པར་དབྱེ་བ།",
    "1-2-3-1-0": "གཅིག་ཚན་གྱི་བསྟན་པ།",
    "1-2-3-2-0": "གཉིས་ཚན་གྱི་བསྟན་པ།",
    "1-2-3-2-1-0": "རྒྱུར་བྱས་པའི་རབ་དབྱེ།",
}

# nouns that stand in unpunctuated lists
NOUN = table("""
pathavīdhātu|སའི་ཁམས
tejodhātu|མེའི་ཁམས
vāyodhātu|རླུང་གི་ཁམས
āpodhātu|ཆུའི་ཁམས
ākāsadhātu|ནམ་མཁའི་ཁམས
kakkhaḷaṃ|སྲ་བ
mudukaṃ|མཉེན་པ
saṇhaṃ|འཇམ་པ
pharusaṃ|རྩུབ་པ
sukhasamphassaṃ|རེག་ན་བདེ་བ
dukkhasamphassaṃ|རེག་ན་སྡུག་བསྔལ་བ
garukaṃ|ལྕི་བ
lahukaṃ|ཡང་བ
nīlaṃ|སྔོན་པོ
pītakaṃ|སེར་པོ
lohitakaṃ|དམར་པོ
odātaṃ|དཀར་པོ
kāḷakaṃ|ནག་པོ
mañjiṭṭhakaṃ|བཙོད་མདོག
hari|ལྗང་སེར
harivaṇṇaṃ|ལྗང་མདོག
ambaṅkuravaṇṇaṃ|ཨ་མྲའི་མྱུ་གུའི་མདོག
dīghaṃ|རིང་པོ
rassaṃ|ཐུང་ངུ
aṇuṃ|ཕྲ་མོ
thūlaṃ|སྦོམ་པོ
vaṭṭaṃ|ཟླུམ་པོ
parimaṇḍalaṃ|ཀོར་ཀོར
caturaṃsaṃ|གྲུ་བཞི
chaḷaṃsaṃ|གྲུ་དྲུག
aṭṭhaṃsaṃ|གྲུ་བརྒྱད
soḷasaṃsaṃ|གྲུ་བཅུ་དྲུག
ninnaṃ|དམའ་བ
thalaṃ|མཐོ་བ
chāyā|གྲིབ་མ
ātapo|ཉི་མའི་འོད
āloko|སྣང་བ
andhakāro|མུན་པ
abbhā|སྤྲིན
mahikā|ཁུག་རྣ
dhūmo|དུ་བ
rajo|རྡུལ
candamaṇḍalassa vaṇṇanibhā|ཟླ་བའི་དཀྱིལ་འཁོར་གྱི་མདོག་འོད
sūriyamaṇḍalassa vaṇṇanibhā|ཉི་མའི་དཀྱིལ་འཁོར་གྱི་མདོག་འོད
sūriyamaṇḍalassa|ཉི་མའི་དཀྱིལ་འཁོར་གྱི
tārakarūpānaṃ vaṇṇanibhā|སྐར་མའི་མདོག་འོད
ādāsamaṇḍalassa vaṇṇanibhā|མེ་ལོང་གི་མདོག་འོད
maṇisaṅkhamuttāveḷuriyassa vaṇṇanibhā|ནོར་བུ་དུང་མུ་ཏིག་བཻཌཱུརྱའི་མདོག་འོད
jātarūparajatassa vaṇṇanibhā|གསེར་དངུལ་གྱི་མདོག་འོད
jātarūparajatassa|གསེར་དངུལ་གྱི
vaṇṇanibhā|མདོག་འོད
bherisaddo|རྔ་བོ་ཆེའི་སྒྲ
mudiṅgasaddo|རྫ་རྔའི་སྒྲ
saṅkhasaddo|དུང་གི་སྒྲ
paṇavasaddo|རྔ་ཕྲན་གྱི་སྒྲ
gītasaddo|གླུའི་སྒྲ
vāditasaddo|རོལ་མོའི་སྒྲ
sammasaddo|སིལ་སྙན་གྱི་སྒྲ
pāṇisaddo|ལག་པའི་སྒྲ
sattānaṃ nigghosasaddo|སེམས་ཅན་རྣམས་ཀྱི་འུར་སྒྲ
dhātūnaṃ sannighātasaddo|ཁམས་རྣམས་བརྡབས་པའི་སྒྲ
vātasaddo|རླུང་གི་སྒྲ
udakasaddo|ཆུའི་སྒྲ
manussasaddo|མིའི་སྒྲ
amanussasaddo|མི་མ་ཡིན་པའི་སྒྲ
mūlagandho|རྩ་བའི་དྲི
sāragandho|སྙིང་པོའི་དྲི
tacagandho|ཤུན་པའི་དྲི
pattagandho|ལོ་མའི་དྲི
pupphagandho|མེ་ཏོག་གི་དྲི
phalagandho|འབྲས་བུའི་དྲི
āmakagandho|རྗེན་དྲི
vissagandho|རུལ་དྲི
sugandho|དྲི་ཞིམ་པ
duggandho|དྲི་ང་བ
mūlaraso|རྩ་བའི་རོ
khandharaso|སྡོང་པོའི་རོ
tacaraso|ཤུན་པའི་རོ
pattaraso|ལོ་མའི་རོ
puppharaso|མེ་ཏོག་གི་རོ
phalaraso|འབྲས་བུའི་རོ
ambilaṃ|སྐྱུར་བ
madhuraṃ|མངར་བ
tittakaṃ|ཁ་བ
kaṭukaṃ|ཚ་བ
loṇikaṃ|ལན་ཚྭ་བ
khārikaṃ|བ་ཚྭའི་རོ
lambilaṃ|སྐྱུར་བསྐ
kasāvo|བསྐ་བ
sādu|ཞིམ་པ
asādu|མི་ཞིམ་པ
odano|འབྲས་ཆན
kummāso|ཟན་དྲོན
sattu|རྩམ་པ
maccho|ཉ
maṃsaṃ|ཤ
khīraṃ|འོ་མ
dadhi|ཞོ
sappi|ཞུན་མར
navanītaṃ|མར་གསར
telaṃ|འབྲུ་མར
madhu|སྦྲང་རྩི
phāṇitaṃ|བུ་རམ་ཁུ་བ
āyuno saṃhāni|ཚེ་ཡོངས་སུ་འགྲིབ་པ
indriyānaṃ paripāko|དབང་པོ་རྣམས་ཡོངས་སུ་སྨིན་པ
khaṇḍiccaṃ|སོ་ཆག་པ
pāliccaṃ|སྐྲ་དཀར་བ
valittacatā|གཉེར་མ་འདུ་བ
""")
for k, (yes, _no) in rp.PRED.items():
    if " " not in k or k.startswith("rūpassa ") or k == "kabaḷīkāro āhāro":
        NOUN.setdefault(k, yes)


def listing(c):
    """Greedy longest match of an unpunctuated list; None if any word is unknown."""
    words, out, i = c.split(), [], 0
    while i < len(words):
        for n in (3, 2, 1):
            key = " ".join(words[i:i + n])
            if i + n <= len(words) and key in NOUN:
                out.append(NOUN[key])
                i += n
                break
        else:
            return None
    return "། ".join(out) if out else None


# "this is also called ..." chains
ALSO = table("""
cakkhuṃ|མིག
cakkhāyatanaṃ|མིག་གི་སྐྱེ་མཆེད
cakkhudhātu|མིག་གི་ཁམས
cakkhundriyaṃ|མིག་གི་དབང་པོ
sotaṃ|རྣ་བ
sotāyatanaṃ|རྣ་བའི་སྐྱེ་མཆེད
sotadhātu|རྣ་བའི་ཁམས
sotindriyaṃ|རྣ་བའི་དབང་པོ
ghānaṃ|སྣ
ghānāyatanaṃ|སྣའི་སྐྱེ་མཆེད
ghānadhātu|སྣའི་ཁམས
ghānindriyaṃ|སྣའི་དབང་པོ
jivhā|ལྕེ
jivhāyatanaṃ|ལྕེའི་སྐྱེ་མཆེད
jivhādhātu|ལྕེའི་ཁམས
jivhindriyaṃ|ལྕེའི་དབང་པོ
kāyo|ལུས
kāyāyatanaṃ|ལུས་ཀྱི་སྐྱེ་མཆེད
kāyadhātu|ལུས་ཀྱི་ཁམས
kāyindriyaṃ|ལུས་ཀྱི་དབང་པོ
rūpaṃ|གཟུགས
rūpāyatanaṃ|གཟུགས་ཀྱི་སྐྱེ་མཆེད
rūpadhātu|གཟུགས་ཀྱི་ཁམས
saddo|སྒྲ
saddāyatanaṃ|སྒྲའི་སྐྱེ་མཆེད
saddadhātu|སྒྲའི་ཁམས
gandho|དྲི
gandhāyatanaṃ|དྲིའི་སྐྱེ་མཆེད
gandhadhātu|དྲིའི་ཁམས
raso|རོ
rasāyatanaṃ|རོའི་སྐྱེ་མཆེད
rasadhātu|རོའི་ཁམས
phoṭṭhabbo|རེག་བྱ
phoṭṭhabbāyatanaṃ|རེག་བྱའི་སྐྱེ་མཆེད
phoṭṭhabbadhātu|རེག་བྱའི་ཁམས
loko|འཇིག་རྟེན
dvārā|སྒོ
samuddo|རྒྱ་མཚོ
paṇḍaraṃ|དཀར་བ
khettaṃ|ཞིང
vatthuṃ|གཞི
nettaṃ|འདྲེན་བྱེད
nayanaṃ|ལྟ་བྱེད
orimaṃ tīraṃ|ཚུ་རོལ་གྱི་འགྲམ
suñño gāmo|གྲོང་སྟོང་པ
""")
PAIR = re.compile(r"(orimaṃ tīraṃ|suñño gāmo ?|\S+)(?: petaṃ| peso| pesā| pesa|(?<=gāmo)peso)")


def also(c):
    parts, pos = [], 0
    for m in re.finditer(r"\s*(orimaṃ tīraṃ|suñño gāmo|\S+?)\s*(?:petaṃ|peso|pesā)(?=\s|$)", c):
        if m.start() != pos or m.group(1) not in ALSO:
            return None
        parts.append(ALSO[m.group(1)] + "་ཡང་དེའོ")
        pos = m.end()
    if not parts:
        return None
    rest = c[pos:].strip()
    if rest:
        if rest not in ALSO:
            return None
        parts.append(ALSO[rest])
    return "། ".join(parts)


# verb strings: Pali root -> Tibetan (past, present, future, potential)
def tense(v):
    return [v + "པའམ", v + "བཞིན་པའམ", v + "བར་འགྱུར་བའམ", v + "སྲིད་པ"]


VERBS = {
    "pass": ("passi vā passati vā passissati vā passe vā", ["མཐོང་བའམ", "མཐོང་བཞིན་པའམ", "མཐོང་བར་འགྱུར་བའམ", "མཐོང་སྲིད་པ"]),
    "suṇ": ("suṇi vā suṇāti vā suṇissati vā suṇe vā", ["ཐོས་པའམ", "ཐོས་བཞིན་པའམ", "ཐོས་པར་འགྱུར་བའམ", "ཐོས་སྲིད་པ"]),
    "ghāy": ("ghāyi vā ghāyati vā ghāyissati vā ghāye vā", ["བསྣམས་པའམ", "སྣོམ་བཞིན་པའམ", "སྣོམ་པར་འགྱུར་བའམ", "སྣོམ་སྲིད་པ"]),
    "sāy": ("sāyi vā sāyati vā sāyissati vā sāye vā", ["མྱངས་པའམ", "མྱོང་བཞིན་པའམ", "མྱོང་བར་འགྱུར་བའམ", "མྱོང་སྲིད་པ"]),
    "phus": ("phusi vā phusati vā phusissati vā phuse vā", ["རེག་པའམ", "རེག་བཞིན་པའམ", "རེག་པར་འགྱུར་བའམ", "རེག་སྲིད་པ"]),
    "hit": ("paṭihaññi vā paṭihaññati vā paṭihaññissati vā paṭihaññe vā", ["ཐོགས་པའམ", "ཐོགས་བཞིན་པའམ", "ཐོགས་པར་འགྱུར་བའམ", "ཐོགས་སྲིད་པ"]),
    "arise": ("uppajji vā uppajjati vā uppajjissati vā uppajje vā", ["སྐྱེས་པའམ", "སྐྱེ་བཞིན་པའམ", "སྐྱེ་བར་འགྱུར་བའམ", "སྐྱེ་སྲིད་པ"]),
}


def verb_tail(c):
    """Split a clause into (stem, Tibetan verbs); handles verb strings broken across lines."""
    words = c.split()
    for full, bo in VERBS.values():
        v = full.split()
        # forms: v[0] vā v[2] vā v[4] vā v[6] vā
        for start in (0, 2, 4, 6):
            for end in (8, 6, 4, 2):
                if end <= start:
                    continue
                seg = v[start:end]
                if len(words) >= len(seg) and words[-len(seg):] == seg:
                    return " ".join(words[:-len(seg)]), "་".join(bo[start // 2:end // 2])
    return c, ""


SENSES = [
    # organ stem, organ, genitive, object stem, object
    ("cakkhu", "མིག", "མིག་གི", "rūpa", "གཟུགས"),
    ("sota", "རྣ་བ", "རྣ་བའི", "sadda", "སྒྲ"),
    ("ghāna", "སྣ", "སྣའི", "gandha", "དྲི"),
    ("jivhā", "ལྕེ", "ལྕེའི", "rasa", "རོ"),
    ("kāya", "ལུས", "ལུས་ཀྱི", "phoṭṭhabba", "རེག་བྱ"),
]
HIDDEN = "བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི"
SEEN = "བསྟན་དུ་ཡོད་ཅིང་ཐོགས་པ་དང་བཅས་པའི"
MADE = "འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པ"

STEMS = {}
for o, bo, gen, ob, obj in SENSES:
    nom = {"cakkhu": ["cakkhu", "cakkhuṃ"], "sota": ["sotaṃ"], "ghāna": ["ghānaṃ"], "jivhā": ["jivhā"], "kāya": ["kāyo"]}[o]
    acc = {"cakkhu": "cakkhuṃ", "sota": "sotaṃ", "ghāna": "ghānaṃ", "jivhā": "jivhaṃ", "kāya": "kāyaṃ"}[o]
    ins = {"cakkhu": "cakkhunā anidassanena sappaṭighena", "sota": "sotena anidassanena sappaṭighena",
           "ghāna": "ghānena anidassanena sappaṭighena", "jivhā": "jivhāya anidassanāya sappaṭighāya",
           "kāya": "kāyena anidassanena sappaṭighena"}[o]
    loc = {"cakkhu": "cakkhumhi", "sota": "sotamhi", "ghāna": "ghānamhi", "jivhā": "jivhāya", "kāya": "kāyamhi"}[o]
    pron = "yāya" if o == "jivhā" else "yena"
    obj_nom = {"rūpa": "rūpaṃ", "sadda": "saddo", "gandha": "gandho", "rasa": "raso", "phoṭṭhabba": "phoṭṭhabbo"}[ob]
    obj_acc = {"rūpa": "rūpaṃ", "sadda": "saddaṃ", "gandha": "gandhaṃ", "rasa": "rasaṃ", "phoṭṭhabba": "phoṭṭhabbaṃ"}[ob]
    obj_loc = {"rūpa": "rūpamhi", "sadda": "saddamhi", "gandha": "gandhamhi", "rasa": "rasamhi", "phoṭṭhabba": "phoṭṭhabbamhi"}[ob]
    seen = SEEN if ob == "rūpa" else HIDDEN
    sees = {"rūpa": "sanidassanaṃ sappaṭighaṃ", "phoṭṭhabba": "anidassanasappaṭighaṃ"}.get(ob, "anidassanaṃ sappaṭighaṃ")

    # organ meets object
    STEMS[f"{pron} {ins} {obj_acc} {sees}"] = f"{HIDDEN}་{bo}་གང་གིས་{seen}་{obj}"
    STEMS[f"yaṃ {obj_acc} {sees} {ins}"] = f"{seen}་{obj}་གང་{HIDDEN}་{bo}་ཡིས"
    for y in ("yamhi", "yāya"):
        if o == "jivhā":
            STEMS[f"yāya jivhāya anidassanāya sappaṭighāya {obj_nom} anidassano sappaṭigho"] = f"{HIDDEN}་{bo}་གང་ལ་{HIDDEN}་{obj}"
        else:
            if ob == "rūpa":
                STEMS[f"{y} {loc} anidassanamhi sappaṭighamhi rūpaṃ sanidassanaṃ sappaṭighaṃ"] = f"{HIDDEN}་{bo}་གང་ལ་{SEEN}་{obj}"
            STEMS[f"{y} {loc} anidassanamhi sappaṭighamhi {obj_nom} anidassano sappaṭigho"] = f"{HIDDEN}་{bo}་གང་ལ་{HIDDEN}་{obj}"
    seen_loc = f"sanidassanamhi sappaṭighamhi" if ob == "rūpa" else "anidassanamhi sappaṭighamhi"
    if o == "jivhā":
        STEMS[f"yā jivhā anidassanā sappaṭighā {obj_loc} {seen_loc}"] = f"{HIDDEN}་{bo}་གང་{seen}་{obj}་ལ"
    else:
        for n in nom:
            for g in ("anidassanaṃ sappaṭighaṃ", "anidassano sappaṭigho"):
                STEMS[f"yaṃ {n} {g} {obj_loc} {seen_loc}"] = f"{HIDDEN}་{bo}་གང་{seen}་{obj}་ལ"
                STEMS[f"yo {n} {g} {obj_loc} {seen_loc}"] = f"{HIDDEN}་{bo}་གང་{seen}་{obj}་ལ"
                STEMS[f"yaṃ {n} {g} rūpamhi sanidassanamhi sappaṭighamhi"] = f"{HIDDEN}་{bo}་གང་{SEEN}་གཟུགས་ལ"
    # object meets organ
    mine = "anidassanaṃ sappaṭighaṃ" if o != "jivhā" else "anidassanā sappaṭighā"
    mine_m = "anidassano sappaṭigho"
    for k in (f"yamhi {obj_loc} {seen_loc} {nom[-1]} {mine}", f"yamhi {obj_loc} {seen_loc} {nom[-1]} {mine_m}",
              f"yamhi {obj_loc} {seen_loc} {nom[-1]} anidassanaṃ sappaṭighaṃ"):
        STEMS[k] = f"{seen}་{obj}་གང་ལ་{HIDDEN}་{bo}"
    obj_g = "sanidassanaṃ sappaṭighaṃ" if ob == "rūpa" else "anidassano sappaṭigho"
    organ_loc = "jivhāya anidassanāya sappaṭighāya" if o == "jivhā" else f"{loc} anidassanamhi sappaṭighamhi"
    y = "yaṃ" if ob == "rūpa" else "yo"
    STEMS[f"{y} {obj_nom} {obj_g} {organ_loc}"] = f"{seen}་{obj}་གང་{HIDDEN}་{bo}་ལ"
    # contact and what comes with it
    for y in ("yaṃ", "yo"):
        for first, second in ((f"{y} {acc} nissāya {obj_acc} ārabbha", None), (f"{y} {obj_acc} ārabbha {acc} nissāya", None)):
            STEMS[f"{first} {o}samphasso"] = f"{bo}་ལ་བརྟེན་ཏེ་{obj}་ལ་དམིགས་ནས་{gen}་འདུས་ཏེ་རེག་པ་གང"
            STEMS[f"{first} {o}samphassajā vedanā"] = f"{bo}་ལ་བརྟེན་ཏེ་{obj}་ལ་དམིགས་ནས་{gen}་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་ཚོར་བ་གང"
        obj_arm = ob + "ārammaṇo"
        obj_armf = ob + "ārammaṇā"
        if ob == "rūpa":
            obj_arm, obj_armf = "rūpārammaṇo", "rūpārammaṇā"
        else:
            obj_arm, obj_armf = ob + "ārammaṇo", ob + "ārammaṇā"
        obj_arm = obj_arm.replace("aā", "ā")
        obj_armf = obj_armf.replace("aā", "ā")
        for k in (f"{y} {acc} nissāya {obj_arm}", f"{y} {obj_arm} {acc} nissāya"):
            STEMS[f"{k} {o}samphasso"] = f"{bo}་ལ་བརྟེན་ཏེ་{obj}་ལ་དམིགས་པའི་{gen}་འདུས་ཏེ་རེག་པ་གང"
        for a in (obj_armf, obj_arm):
            for k in (f"{y} {acc} nissāya {a}", f"{y} {a} {acc} nissāya"):
                STEMS[f"{k} {o}samphassajā vedanā"] = f"{bo}་ལ་བརྟེན་ཏེ་{obj}་ལ་དམིགས་པའི་{gen}་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་ཚོར་བ་གང"
    STEMS[f"{o}viññāṇaṃ"] = f"{gen}་རྣམ་པར་ཤེས་པ"
    STEMS[f"{o}samphassajā vedanā"] = f"{gen}་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་ཚོར་བ"
    # definition of the organ
    for y in ("yaṃ", "yo", "yā"):
        for n in nom:
            STEMS[f"{y} {n} catunnaṃ mahābhūtānaṃ upādāya pasādo attabhāvapariyāpanno anidassano sappaṭigho"] = \
                f"{MADE}འི་དང་བ་ལུས་ཀྱི་དངོས་པོར་གཏོགས་པ་{HIDDEN}་{bo}་གང་ཡིན་པ"
            STEMS[f"{y} {n} catunnaṃ mahābhūtānaṃ upādāya pasādo"] = f"{MADE}འི་དང་བའི་{bo}་གང་ཡིན་པ"

# definitions of the objects
for k, bo in [("saddo", "སྒྲ"), ("gandho", "དྲི"), ("raso", "རོ")]:
    STEMS[f"yo {k} catunnaṃ mahābhūtānaṃ upādāya anidassano sappaṭigho"] = f"{MADE}་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་{bo}་གང་ཡིན་པ"
    STEMS[f"yo vā panaññopi atthi {k} catunnaṃ mahābhūtānaṃ upādāya anidassano sappaṭigho"] = f"ཡང་ན་{MADE}་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་{bo}་གཞན་གང་ཡོད་པ"
    STEMS[f"panaññopi atthi {k} catunnaṃ mahābhūtānaṃ upādāya anidassano sappaṭigho"] = f"ཡང་{MADE}་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་{bo}་གཞན་གང་ཡོད་པ"
STEMS["yo vā"] = "ཡང་ན"

# openers of definitions that continue with a list
OPEN = []
for k, bo in [("saddo", "སྒྲ"), ("gandho", "དྲི"), ("raso", "རོ")]:
    OPEN.append((f"yo {k} catunnaṃ mahābhūtānaṃ upādāya anidassano sappaṭigho ", f"{MADE}་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་{bo}་གང་ཡིན་པ། "))
OPEN += [
    ("yaṃ vā panaññampi atthi rūpaṃ kammassa katattā ", "ཡང་ན་ལས་བྱས་པའི་ཕྱིར་བྱུང་བའི་གཟུགས་གཞན་གང་ཡོད་པ། "),
    ("yaṃ vā panaññampi atthi rūpaṃ na kammassa katattā ", "ཡང་ན་ལས་བྱས་པའི་ཕྱིར་བྱུང་བ་མ་ཡིན་པའི་གཟུགས་གཞན་གང་ཡོད་པ། "),
    ("yaṃ vā panaññampi atthi rūpaṃ cittajaṃ cittahetukaṃ cittasamuṭṭhānaṃ ", "ཡང་ན་སེམས་ལས་སྐྱེས་པ་སེམས་ཀྱི་རྒྱུ་ཅན་སེམས་ལས་ཀུན་ཏུ་བྱུང་བའི་གཟུགས་གཞན་གང་ཡོད་པ། "),
    ("yaṃ vā panaññampi atthi rūpaṃ na cittajaṃ na cittahetukaṃ na cittasamuṭṭhānaṃ ", "ཡང་ན་སེམས་ལས་མ་སྐྱེས་པ་སེམས་ཀྱི་རྒྱུ་ཅན་མ་ཡིན་པ་སེམས་ལས་ཀུན་ཏུ་མ་བྱུང་བའི་གཟུགས་གཞན་གང་ཡོད་པ། "),
    ("yaṃ rūpaṃ catunnaṃ mahābhūtānaṃ upādāya vaṇṇanibhā sanidassanaṃ sappaṭighaṃ ", f"{MADE}འི་མདོག་འོད་{SEEN}་གཟུགས་གང་ཡིན་པ། "),
]

X.update(table("""
sabbaṃ rūpaṃ na hetumeva|གཟུགས་ཐམས་ཅད་རྒྱུ་མ་ཡིན་པ་ཉིད་དོ
ahetukameva|རྒྱུ་མེད་པ་ཉིད་དོ
hetuvippayuttameva|རྒྱུ་དང་མི་ལྡན་པ་ཉིད་དོ
sappaccayameva|རྐྱེན་དང་བཅས་པ་ཉིད་དོ
saṅkhatameva|འདུས་བྱས་ཉིད་དོ
rūpameva|གཟུགས་ཉིད་དོ
lokiyameva|འཇིག་རྟེན་པ་ཉིད་དོ
sāsavameva|ཟག་པ་དང་བཅས་པ་ཉིད་དོ
saṃyojaniyameva|ཀུན་ཏུ་སྦྱོར་བར་འགྱུར་བ་ཉིད་དོ
ganthaniyameva|མདུད་པར་འགྱུར་བ་ཉིད་དོ
oghaniyameva|ཆུ་བོར་འགྱུར་བ་ཉིད་དོ
yoganiyameva|སྦྱོར་བར་འགྱུར་བ་ཉིད་དོ
nīvaraṇiyameva|སྒྲིབ་པར་འགྱུར་བ་ཉིད་དོ
parāmaṭṭhameva|ཡོངས་སུ་བཟུང་བ་ཉིད་དོ
upādāniyameva|ཉེ་བར་ལེན་པར་འགྱུར་བ་ཉིད་དོ
saṃkilesikameva|ཀུན་ནས་མནར་བར་འགྱུར་བ་ཉིད་དོ
abyākatameva|ལུང་དུ་མ་བསྟན་པ་ཉིད་དོ
anārammaṇameva|དམིགས་པ་མེད་པ་ཉིད་དོ
acetasikameva|སེམས་ལས་བྱུང་བ་མ་ཡིན་པ་ཉིད་དོ
cittavippayuttameva|སེམས་དང་མི་ལྡན་པ་ཉིད་དོ
nevavipākanavipākadhammadhammameva|རྣམ་པར་སྨིན་པ་ཡང་མ་ཡིན་རྣམ་པར་སྨིན་པའི་ཆོས་ཅན་ཡང་མ་ཡིན་པ་ཉིད་དོ
asaṃkiliṭṭhasaṃkilesikameva|ཀུན་ནས་མནར་མ་མ་ཡིན་ལ་ཀུན་ནས་མནར་བར་འགྱུར་བ་ཉིད་དོ
na savitakkasavicārameva|རྟོག་པ་དང་དཔྱོད་པ་དང་བཅས་པ་མ་ཡིན་པ་ཉིད་དོ
na avitakkavicāramattameva|རྟོག་པ་མེད་ལ་དཔྱོད་པ་ཙམ་མ་ཡིན་པ་ཉིད་དོ
avitakkaavicārameva|རྟོག་པ་མེད་ཅིང་དཔྱོད་པ་མེད་པ་ཉིད་དོ
na pītisahagatameva|དགའ་བ་དང་ལྷན་ཅིག་འབྱུང་བ་མ་ཡིན་པ་ཉིད་དོ
na sukhasahagatameva|བདེ་བ་དང་ལྷན་ཅིག་འབྱུང་བ་མ་ཡིན་པ་ཉིད་དོ
na upekkhāsahagatameva|བཏང་སྙོམས་དང་ལྷན་ཅིག་འབྱུང་བ་མ་ཡིན་པ་ཉིད་དོ
neva dassanena na bhāvanāya pahātabbameva|མཐོང་བས་ཀྱང་མ་ཡིན་བསྒོམ་པས་ཀྱང་སྤང་བར་མི་བྱ་བ་ཉིད་དོ
neva dassanena na bhāvanāya pahātabbahetukameva|མཐོང་བས་ཀྱང་མ་ཡིན་བསྒོམ་པས་ཀྱང་སྤང་བར་མི་བྱ་བའི་རྒྱུ་ཅན་ཉིད་དོ
neva ācayagāmi na apacayagāmimeva|འཕེལ་བར་ཡང་མི་འགྲོ་འགྲིབ་པར་ཡང་མི་འགྲོ་བ་ཉིད་དོ
nevasekkhanāsekkhameva|སློབ་པ་ཡང་མ་ཡིན་མི་སློབ་པ་ཡང་མ་ཡིན་པ་ཉིད་དོ
parittameva|ཆུང་ངུ་ཉིད་དོ
kāmāvacarameva|འདོད་པ་ན་སྤྱོད་པ་ཉིད་དོ
na rūpāvacarameva|གཟུགས་ན་སྤྱོད་པ་མ་ཡིན་པ་ཉིད་དོ
na arūpāvacarameva|གཟུགས་མེད་པ་ན་སྤྱོད་པ་མ་ཡིན་པ་ཉིད་དོ
pariyāpannameva|ཁོངས་སུ་གཏོགས་པ་ཉིད་དོ
no apariyāpannameva|ཁོངས་སུ་མ་གཏོགས་པ་མ་ཡིན་པ་ཉིད་དོ
aniyatameva|མ་ངེས་པ་ཉིད་དོ
aniyyānikameva|ངེས་པར་འབྱུང་བར་མི་བྱེད་པ་ཉིད་དོ
uppannaṃ chahi viññāṇehi viññeyyameva|སྐྱེས་པའི་རྣམ་པར་ཤེས་པ་དྲུག་གིས་ཤེས་པར་བྱ་བ་ཉིད་དོ
aniccameva|མི་རྟག་པ་ཉིད་དོ
jarābhibhūtameva|རྒ་བས་ཟིལ་གྱིས་མནན་པ་ཉིད་དོ
ekakaniddeso|གཅིག་ཚན་གྱི་བསྟན་པའོ
dukaniddeso|གཉིས་ཚན་གྱི་བསྟན་པའོ
upādābhājanīyaṃ|རྒྱུར་བྱས་པའི་རབ་དབྱེའོ
rūpakaṇḍe paṭhamabhāṇavāro|གཟུགས་ཀྱི་ལེའུའི་བམ་པོ་དང་པོའོ
yaṃ vā panaññampi atthi rūpaṃ catunnaṃ mahābhūtānaṃ upādāya vaṇṇanibhā sanidassanaṃ sappaṭighaṃ|ཡང་ན་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་མདོག་འོད་བསྟན་དུ་ཡོད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་གཟུགས་གཞན་གང་ཡོད་པ
yaṃ vā panaññampi atthi rūpaṃ kammassa katattā|ཡང་ན་ལས་བྱས་པའི་ཕྱིར་བྱུང་བའི་གཟུགས་གཞན་གང་ཡོད་པ
yaṃ vā panaññampi atthi rūpaṃ na kammassa katattā|ཡང་ན་ལས་བྱས་པའི་ཕྱིར་བྱུང་བ་མ་ཡིན་པའི་གཟུགས་གཞན་གང་ཡོད་པ
yaṃ itthiyā itthiliṅgaṃ itthinimittaṃ|བུད་མེད་ཀྱི་བུད་མེད་རྟགས། བུད་མེད་མཚན་མ་གང་ཡིན་པ
itthikuttaṃ itthākappo itthattaṃ itthibhāvo|བུད་མེད་སྤྱོད་པ། བུད་མེད་ཆས་ལུགས། བུད་མེད་ཉིད། བུད་མེད་དངོས་པོ
yaṃ purisassa purisaliṅgaṃ purisanimittaṃ|སྐྱེས་པའི་སྐྱེས་པའི་རྟགས། སྐྱེས་པའི་མཚན་མ་གང་ཡིན་པ
purisakuttaṃ purisākappo purisattaṃ purisabhāvo|སྐྱེས་པའི་སྤྱོད་པ། སྐྱེས་པའི་ཆས་ལུགས། སྐྱེས་པ་ཉིད། སྐྱེས་པའི་དངོས་པོ
yo tesaṃ rūpīnaṃ dhammānaṃ āyu ṭhiti yapanā yāpanā|གཟུགས་ཅན་གྱི་ཆོས་དེ་དག་གི་ཚེ། གནས་པ། འཚོ་བ། འཚོ་བར་བྱེད་པ་གང་ཡིན་པ
yā kusalacittassa vā akusalacittassa vā abyākatacittassa vā|དགེ་བའི་སེམས་ཅན་ནམ་མི་དགེ་བའི་སེམས་ཅན་ནམ་ལུང་དུ་མ་བསྟན་པའི་སེམས་ཅན
abhikkamantassa vā paṭikkamantassa vā ālokentassa vā vilokentassa vā samiñjentassa vā pasārentassa vā|མདུན་དུ་འགྲོ་བའམ་ཕྱིར་ལྡོག་པའམ་ལྟ་བའམ་རྣམ་པར་ལྟ་བའམ་བསྐུམ་པའམ་བརྐྱང་བའི
kāyassa thambhanā santhambhanā santhambhitattaṃ viññatti viññāpanā viññāpitattaṃ|ལུས་ཀྱི་འགྱིང་བ། ཀུན་ཏུ་འགྱིང་བ། ཀུན་ཏུ་འགྱིང་བ་ཉིད། རྣམ་པར་རིག་བྱེད། རྣམ་པར་རིག་པར་བྱེད་པ། རྣམ་པར་རིག་པར་བྱས་པ་ཉིད
yā kusalacittassa vā akusalacittassa vā abyākatacittassa vā vācā girā byappatho udīraṇaṃ ghoso|དགེ་བའམ་མི་དགེ་བའམ་ལུང་དུ་མ་བསྟན་པའི་སེམས་ཅན་གྱི་ངག ཚིག སྨྲ་བའི་ལམ། བརྗོད་པ། སྒྲ་སྐད་གང་ཡིན་པ
ghosakammaṃ vācā vacībhedo|སྒྲ་སྐད་ཀྱི་ལས། ངག ཚིག་གི་དབྱེ་བ
ayaṃ vuccati vācā|འདི་ནི་ངག་ཅེས་བྱའོ
yā tāya vācāya viññatti viññāpanā viññāpitattaṃ|ངག་དེས་རྣམ་པར་རིག་བྱེད། རྣམ་པར་རིག་པར་བྱེད་པ། རྣམ་པར་རིག་པར་བྱས་པ་ཉིད་གང་ཡིན་པ
yo ākāso ākāsagataṃ aghaṃ aghagataṃ vivaro|ནམ་མཁའ། ནམ་མཁར་གཏོགས་པ། སྟོང་སང། སྟོང་སང་དུ་གཏོགས་པ། བུ་ག་གང་ཡིན་པ
vivaragataṃ asamphuṭṭhaṃ catūhi mahābhūtehi|བུ་གར་གཏོགས་པ་འབྱུང་བ་ཆེན་པོ་བཞིས་མ་རེག་པ
yā rūpassa lahutā lahupariṇāmatā adandhanatā avitthanatā|གཟུགས་ཀྱི་ཡང་བ། མྱུར་དུ་འགྱུར་བ་ཉིད། མི་དལ་བ་ཉིད། མི་རེངས་པ་ཉིད་གང་ཡིན་པ
yā rūpassa mudutā maddavatā akakkhaḷatā akathinatā|གཟུགས་ཀྱི་མཉེན་པ། འཇམ་པ་ཉིད། མི་སྲ་བ་ཉིད། མི་མཁྲེགས་པ་ཉིད་གང་ཡིན་པ
yā rūpassa kammaññatā kammaññattaṃ kammaññabhāvo|གཟུགས་ཀྱི་ལས་སུ་རུང་བ། ལས་སུ་རུང་བ་ཉིད། ལས་སུ་རུང་བའི་དངོས་པོ་གང་ཡིན་པ
yo āyatanānaṃ ācayo|སྐྱེ་མཆེད་རྣམས་ཀྱི་བསགས་པ་གང་ཡིན་པ
so rūpassa upacayo|དེ་ནི་གཟུགས་ཀྱི་བསགས་པའོ
yo rūpassa upacayo|གཟུགས་ཀྱི་བསགས་པ་གང་ཡིན་པ
sā rūpassa santati|དེ་ནི་གཟུགས་ཀྱི་རྒྱུན་ནོ
yā rūpassa jarā jīraṇatā khaṇḍiccaṃ pāliccaṃ|གཟུགས་ཀྱི་རྒ་བ། རྙིངས་པ་ཉིད། སོ་ཆག་པ། སྐྲ་དཀར་བ་གང་ཡིན་པ
valittacatā āyuno saṃhāni indriyānaṃ paripāko|གཉེར་མ་འདུ་བ། ཚེ་ཡོངས་སུ་འགྲིབ་པ། དབང་པོ་རྣམས་ཡོངས་སུ་སྨིན་པ
yo rūpassa khayo vayo bhedo paribhedo aniccatā antaradhānaṃ|གཟུགས་ཀྱི་ཟད་པ། འཇིག་པ། ཞིག་པ། ཡོངས་སུ་ཞིག་པ། མི་རྟག་པ། ནུབ་པ་གང་ཡིན་པ
yaṃ vā|ཡང་ན
panaññampi atthi rūpaṃ yamhi yamhi janapade tesaṃ tesaṃ sattānaṃ mukhāsiyaṃ dantavikhādanaṃ galajjhoharaṇīyaṃ kucchivitthambhanaṃ|ཡང་ཡུལ་གང་དང་གང་དུ་སེམས་ཅན་དེ་དང་དེ་དག་གི་ཁར་འཇུག་པ་སོས་མུར་བ་མགྲིན་པས་མིད་པར་བྱ་བ་ལྟོ་བ་འགྲང་བར་བྱེད་པའི་གཟུགས་གཞན་གང་ཡོད་པ
yaṃ vā panaññampi atthi rūpaṃ yamhi yamhi janapade tesaṃ tesaṃ sattānaṃ mukhāsiyaṃ dantavikhādanaṃ|ཡང་ན་ཡུལ་གང་དང་གང་དུ་སེམས་ཅན་དེ་དང་དེ་དག་གི་ཁར་འཇུག་པ་སོས་མུར་བའི་གཟུགས་གཞན་གང་ཡོད་པ
galajjhoharaṇīyaṃ kucchivitthambhanaṃ|མགྲིན་པས་མིད་པར་བྱ་བ་ལྟོ་བ་འགྲང་བར་བྱེད་པ
yāya ojāya sattā yāpenti|བཅུད་གང་གིས་སེམས་ཅན་རྣམས་འཚོ་བ
yaṃ āpo āpogataṃ sineho sinehagataṃ bandhanattaṃ rūpassa|ཆུ། ཆུར་གཏོགས་པ། སྣུམ་པ། སྣུམ་པར་གཏོགས་པ། གཟུགས་ཀྱི་སྡུད་པ་ཉིད་གང་ཡིན་པ
yaṃ vā panaññampi atthi rūpaṃ na kammassa katattā rūpāyatanaṃ gandhāyatanaṃ rasāyatanaṃ|ཡང་ན་ལས་བྱས་པའི་ཕྱིར་བྱུང་བ་མ་ཡིན་པའི་གཟུགས་གཞན་གང་ཡོད་པ། གཟུགས་ཀྱི་སྐྱེ་མཆེད། དྲིའི་སྐྱེ་མཆེད། རོའི་སྐྱེ་མཆེད
suñño gāmo peso|གྲོང་སྟོང་པ་ཡང་དེའོ
suñño gāmopeso|གྲོང་སྟོང་པ་ཡང་དེའོ
rūpadhātu pesā|གཟུགས་ཀྱི་ཁམས་ཀྱང་དེའོ
phoṭṭhabbadhātu pesā|རེག་བྱའི་ཁམས་ཀྱང་དེའོ
"""))

# question / answer frames about matter
PRED = dict(rp.PRED)
for neg_word, base in [("anidassanaṃ", "sanidassanaṃ"), ("appaṭighaṃ", "sappaṭighaṃ"),
                       ("anupādiṇṇaṃ", "upādiṇṇaṃ"), ("anupādiṇṇupādāniyaṃ", "upādiṇṇupādāniyaṃ"),
                       ("no upādā", "upādā")]:
    PRED[neg_word] = (rp.PRED[base][1], rp.PRED[base][0])
for k, bo in [("ajjhattikaṃ", "ནང་གི་བ"), ("bāhiraṃ", "ཕྱི་རོལ་གྱི་བ"), ("oḷārikaṃ", "རགས་པ"),
              ("sukhumaṃ", "ཕྲ་བ"), ("dūre", "རིང་བ"), ("santike", "ཉེ་བ")]:
    PRED[k] = (bo, bo + "་མ་ཡིན་པ")
for k, (yes, no) in PRED.items():
    forms = [(k, yes), (f"na {k}", no)]
    if k.startswith("rūpassa "):
        forms.append(("rūpassa na " + k.split(" ", 1)[1], no))
    for end, base in ((" vatthu", " vatthu"), (" ārammaṇaṃ", " ārammaṇaṃ")):
        if k.endswith(end):
            forms.append((k.replace(end, " na" + base), no))
    for pali, bo in forms:
        X[f"katamaṃ taṃ rūpaṃ {pali}"] = f"གཟུགས་{bo}་དེ་གང་ཞེ་ན"
        X[f"idaṃ taṃ rūpaṃ {pali}"] = f"གཟུགས་{bo}་དེ་ནི་འདིའོ"
for o, _bo, gen, _ob, _obj in SENSES:
    full = f"{gen}་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་ཚོར་བའི"
    X[f"katamaṃ taṃ rūpaṃ {o}samphassajāya vedanāya"] = f"གཟུགས་{full}"
    X[f"katamaṃ taṃ rūpaṃ {o}samphassassa"] = f"གཟུགས་{gen}་འདུས་ཏེ་རེག་པའི"


def translate(c):
    if c in X:
        return X[c]
    stem, verbs = verb_tail(c)
    if verbs:
        if not stem:
            return verbs
        if stem in STEMS:
            return STEMS[stem] + "་" + verbs
        return None
    if c in STEMS:
        return STEMS[c]
    for pali, bo in OPEN:
        if c.startswith(pali):
            rest = listing(c[len(pali):])
            if rest:
                return bo + rest
    return also(c) or listing(c)

_TAIL = "ཞིང་ཡང་དེའོ། གཞི་ཡང་དེའོ། ཚུ་རོལ་གྱི་འགྲམ་ཡང་དེའོ། གྲོང་སྟོང་པ་ཡང་དེའོ"
X["petaṃ khettaṃ petaṃ vatthuṃ petaṃ orimaṃ tīraṃ petaṃ suñño gāmo peso"] = "ཡང་དེའོ། " + _TAIL
X["peso dvārā pesā samuddo peso paṇḍaraṃ petaṃ khettaṃ petaṃ vatthuṃ petaṃ orimaṃ tīraṃ petaṃ suñño gāmo peso"] = (
    "ཡང་དེའོ། སྒོ་ཡང་དེའོ། རྒྱ་མཚོ་ཡང་དེའོ། དཀར་བ་ཡང་དེའོ། " + _TAIL)
X.update(table("""
yaṃ rasaṃ anidassanaṃ sappaṭighaṃ jivhāya anidassanāya|བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་རོ་གང་བསྟན་དུ་མེད་པའི་ལྕེ
sappaṭighāya sāyi vā sāyati vā sāyissati vā sāye vā|ཐོགས་པ་དང་བཅས་པ་དེས་མྱངས་པའམ་མྱོང་བཞིན་པའམ་མྱོང་བར་འགྱུར་བའམ་མྱོང་སྲིད་པ
yaṃ phoṭṭhabbaṃ anidassanaṃ sappaṭighaṃ kāyena anidassanena sappaṭighena phusi vā phusati vā|བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་རེག་བྱ་གང་བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པའི་ལུས་ཀྱིས་རེག་པའམ་རེག་བཞིན་པའམ
phusissati vā phuse vā phoṭṭhabbo peso phoṭṭhabbāyatanaṃ petaṃ phoṭṭhabbadhātu pesā|རེག་པར་འགྱུར་བའམ་རེག་སྲིད་པ་འདི་ནི་རེག་བྱ་ཡང་ཡིན། རེག་བྱའི་སྐྱེ་མཆེད་ཀྱང་ཡིན། རེག་བྱའི་ཁམས་ཀྱང་ཡིན
kāyaviññatti vacīviññatti yaṃ vā panaññampi atthi rūpaṃ cittajaṃ cittahetukaṃ cittasamuṭṭhānaṃ|ལུས་ཀྱི་རྣམ་པར་རིག་བྱེད། ངག་གི་རྣམ་པར་རིག་བྱེད། ཡང་ན་སེམས་ལས་སྐྱེས་པ་སེམས་ཀྱི་རྒྱུ་ཅན་སེམས་ལས་ཀུན་ཏུ་བྱུང་བའི་གཟུགས་གཞན་གང་ཡོད་པ
yaṃ rūpaṃ catunnaṃ mahābhūtānaṃ upādāya vaṇṇanibhā|འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་མདོག་འོད་ཀྱི་གཟུགས་གང་ཡིན་པ
"""))

# ---- threefold and higher divisions ----
for _k, _v in table("""
rūpassa|གཟུགས་ཀྱི
jaratā|རྒ་བ
aniccatā|མི་རྟག་པ
mudutā|མཉེན་པ
kammaññatā|ལས་སུ་རུང་བ
kammassa katattā|ལས་བྱས་པའི་ཕྱིར་བྱུང་བ
katattā|བྱས་པའི་ཕྱིར
na kammassa katattā|ལས་བྱས་པའི་ཕྱིར་བྱུང་བ་མ་ཡིན་པ
cittajaṃ|སེམས་ལས་སྐྱེས་པ
cittahetukaṃ|སེམས་ཀྱི་རྒྱུ་ཅན
yo phoṭṭhabbo|རེག་བྱ་གང
""").items():
    NOUN.setdefault(_k, _v)
OPEN.append(("yaṃ vā panaññampi atthi rūpaṃ kammassa ", "ཡང་ན་ལས་ཀྱི་གཟུགས་གཞན་གང་ཡོད་པ། "))
OPEN.append(("panaññampi atthi rūpaṃ kammassa katattā ", "ཡང་ལས་བྱས་པའི་ཕྱིར་བྱུང་བའི་གཟུགས་གཞན་གང་ཡོད་པ། "))

PART = {k: v[0] for k, v in PRED.items()}
for _k, (_yes, _no) in PRED.items():
    PART.setdefault("na " + _k, _no)
    if _k.startswith("rūpassa "):
        PART["rūpassa na " + _k.split(" ", 1)[1]] = _no
    for _end in (" vatthu", " ārammaṇaṃ"):
        if _k.endswith(_end):
            PART[_k.replace(_end, " na" + _end)] = _no
for _o, _bo, _gen, _ob, _obj in SENSES:
    PART[f"{_o}samphassajāya vedanāya"] = f"{_gen}་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་ཚོར་བའི"
    PART[f"{_o}samphassassa"] = f"{_gen}་འདུས་ཏེ་རེག་པའི"
for _k, _v in NOUN.items():
    PART.setdefault(_k, _v)
PART["anidassanaṃ appaṭighaṃ dhammāyatanapariyāpannaṃ"] = "བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་མེད་པ་ཆོས་ཀྱི་སྐྱེ་མཆེད་དུ་གཏོགས་པ"


def parts(text):
    words, out, i = text.split(), [], 0
    while i < len(words):
        for n in range(min(5, len(words) - i), 0, -1):
            key = " ".join(words[i:i + n])
            if key in PART:
                out.append(PART[key])
                i += n
                break
        else:
            return None
    return "་ཡིན་ལ་".join(out)


def question(c):
    m = re.fullmatch(r"(katamaṃ|idaṃ) taṃ rūpaṃ (.+)", c)
    bo = m and parts(m[2])
    if not bo:
        return None
    return f"གཟུགས་{bo}་དེ་གང་ཞེ་ན" if m[1] == "katamaṃ" else f"གཟུགས་{bo}་དེ་ནི་འདིའོ"


X.update(table("""
cakkhuviññāṇassa na ārammaṇaṃ|མིག་གི་རྣམ་པར་ཤེས་པའི་དམིགས་པ་མ་ཡིན་པ
kāyasamphassassa na ārammaṇaṃ|ལུས་ཀྱི་འདུས་ཏེ་རེག་པའི་དམིགས་པ་མ་ཡིན་པ
kāyaviññāṇassa na ārammaṇaṃ|ལུས་ཀྱི་རྣམ་པར་ཤེས་པའི་དམིགས་པ་མ་ཡིན་པ
yā kusalacittassa vā akusalacittassa vā abyākatacittassa vā vācā girā byappatho udīraṇaṃ dhoso|དགེ་བའམ་མི་དགེ་བའམ་ལུང་དུ་མ་བསྟན་པའི་སེམས་ཅན་གྱི་ངག ཚིག སྨྲ་བའི་ལམ། བརྗོད་པ། སྒྲ་སྐད་གང་ཡིན་པ
galajjhoharaṇīyaṃ kucchivitthambhanaṃ yāya ojāya sattā yāpenti|མགྲིན་པས་མིད་པར་བྱ་བ་ལྟོ་བ་འགྲང་བར་བྱེད་པ་བཅུད་གང་གིས་སེམས་ཅན་རྣམས་འཚོ་བ
tikaniddeso|གསུམ་ཚན་གྱི་བསྟན་པའོ
rūpāyatanaṃ diṭṭhaṃ|གཟུགས་ཀྱི་སྐྱེ་མཆེད་ནི་མཐོང་བའོ
saddāyatanaṃ sutaṃ|སྒྲའི་སྐྱེ་མཆེད་ནི་ཐོས་པའོ
gandhāyatanaṃ rasāyatanaṃ phoṭṭhabbāyatanaṃ mutaṃ|དྲིའི་སྐྱེ་མཆེད། རོའི་སྐྱེ་མཆེད། རེག་བྱའི་སྐྱེ་མཆེད་ནི་བྱེ་བྲག་ཕྱེད་པའོ
sabbaṃ rūpaṃ manasā viññātaṃ rūpaṃ|གཟུགས་ཐམས་ཅད་ནི་ཡིད་ཀྱིས་རྣམ་པར་ཤེས་པའི་གཟུགས་སོ
yaṃ kakkhaḷaṃ kharagataṃ kakkhaḷattaṃ kakkhaḷabhāvo ajjhattaṃ vā|སྲ་བ། རྩུབ་པར་གཏོགས་པ། སྲ་བ་ཉིད། སྲ་བའི་དངོས་པོ་གང་ནང་ངམ
bahiddhā vā upādiṇṇaṃ vā anupādiṇṇaṃ vā|ཕྱི་རོལ་ལམ་ཉེ་བར་བླངས་པའམ་ཉེ་བར་མ་བླངས་པ
yaṃ āpo āpogataṃ sineho sinehagataṃ bandhanattaṃ rūpassa ajjhattaṃ vā|ཆུ། ཆུར་གཏོགས་པ། སྣུམ་པ། སྣུམ་པར་གཏོགས་པ། གཟུགས་ཀྱི་སྡུད་པ་ཉིད་གང་ནང་ངམ
yaṃ tejo tejogataṃ usmā usmāgataṃ usumaṃ usumagataṃ ajjhattaṃ vā|མེ། མེར་གཏོགས་པ། དྲོད། དྲོད་དུ་གཏོགས་པ། ཚ་བ། ཚ་བར་གཏོགས་པ་གང་ནང་ངམ
yaṃ vāyo vāyogataṃ thambhitattaṃ rūpassa ajjhattaṃ vā|རླུང། རླུང་དུ་གཏོགས་པ། གཟུགས་ཀྱི་རེངས་པ་ཉིད་གང་ནང་ངམ
rūpāyatanaṃ cakkhuviññeyyaṃ rūpaṃ|གཟུགས་ཀྱི་སྐྱེ་མཆེད་ནི་མིག་གི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས་སོ
saddāyatanaṃ sotaviññeyyaṃ rūpaṃ|སྒྲའི་སྐྱེ་མཆེད་ནི་རྣ་བའི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས་སོ
gandhāyatanaṃ ghānaviññeyyaṃ rūpaṃ|དྲིའི་སྐྱེ་མཆེད་ནི་སྣའི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས་སོ
rasāyatanaṃ jivhāviññeyyaṃ rūpaṃ|རོའི་སྐྱེ་མཆེད་ནི་ལྕེའི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས་སོ
phoṭṭhabbāyatanaṃ kāyaviññeyyaṃ rūpaṃ|རེག་བྱའི་སྐྱེ་མཆེད་ནི་ལུས་ཀྱི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས་སོ
sabbaṃ rūpaṃ manoviññeyyaṃ rūpaṃ|གཟུགས་ཐམས་ཅད་ནི་ཡིད་ཀྱི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས་སོ
phoṭṭhabbāyatanaṃ manodhātuviññeyyaṃ rūpaṃ|རེག་བྱའི་སྐྱེ་མཆེད་ནི་ཡིད་ཀྱི་ཁམས་ཀྱིས་ཤེས་བྱའི་གཟུགས་སོ
sabbaṃ rūpaṃ manoviññāṇadhātuviññeyyaṃ rūpaṃ|གཟུགས་ཐམས་ཅད་ནི་ཡིད་ཀྱི་རྣམ་ཤེས་ཁམས་ཀྱིས་ཤེས་བྱའི་གཟུགས་སོ
manāpiyo phoṭṭhabbo sukhasamphasso kāyaviññeyyaṃ rūpaṃ|ཡིད་དུ་འོང་བའི་རེག་བྱ་བདེ་བའི་རེག་པ་ནི་ལུས་ཀྱི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས་སོ
amanāpiyo phoṭṭhabbo dukkhasamphasso kāyaviññeyyaṃ rūpaṃ|ཡིད་དུ་མི་འོང་བའི་རེག་བྱ་སྡུག་བསྔལ་གྱི་རེག་པ་ནི་ལུས་ཀྱི་རྣམ་ཤེས་ཀྱིས་ཤེས་བྱའི་གཟུགས་སོ
yo tesaṃ rūpīnaṃ dhammānaṃ āyu ṭhiti yapanā yāpanā iriyanā vattanā pālanā jīvitaṃ jīvitindriyaṃ|གཟུགས་ཅན་གྱི་ཆོས་དེ་དག་གི་ཚེ། གནས་པ། འཚོ་བ། འཚོ་བར་བྱེད་པ། སྤྱོད་པ། འཇུག་པ། སྐྱོང་བ། སྲོག སྲོག་གི་དབང་པོ་གང་ཡིན་པ
aṭṭhamabhāṇavāro|བམ་པོ་བརྒྱད་པའོ
rūpavibhatti|གཟུགས་ཀྱི་རྣམ་པར་དབྱེ་བའོ
rūpakaṇḍaṃ niṭṭhitaṃ|གཟུགས་ཀྱི་ལེའུ་རྫོགས་སོ
"""))
HEADS["1-2-3-3-0"] = "གསུམ་ཚན་གྱི་བསྟན་པ།"

_old = translate


def translate(c):
    return _old(c) or question(c)

X["yaṃ vā panaññampi atthi rūpaṃ cittajaṃ cittahetukaṃ"] = "ཡང་ན་སེམས་ལས་སྐྱེས་པ་སེམས་ཀྱི་རྒྱུ་ཅན་གྱི་གཟུགས་གཞན་གང་ཡོད་པ"
X["yaṃ vā panaññampi atthi rūpaṃ kammassa"] = "ཡང་ན་ལས་ཀྱི་གཟུགས་གཞན་གང་ཡོད་པ"
