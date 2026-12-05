# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-03-paccaniya-tika.md (Dhammapaccanīye tikapaṭṭhānaṃ).

SETTER of the NEGATED CATEGORIES of the Paccanīya sets (coordinator rules):
    na<X> dhammo / na<X>ṃ dhammaṃ / na<X>ssa dhammassa  =  hiện tượng không phải loại <X>
where <X> is the pi-1 matrix wording of the member after «Các hiện tượng » (a leading «là » dropped:
vipāka «là quả của nghiệp» -> «quả của nghiệp»). The prefix «không phải loại» ("not of the kind X") is the
same for every triplet and pair member, never merges with a negation inside the member
(naabyākata «không phải loại không xác định về mặt đạo đức», nanevavipākanavipākadhamma «không phải loại không
phải là quả của nghiệp cũng không có khả năng sinh ra quả») and keeps nakusala apart from akusala
(«không phải loại thiện» vs «bất thiện»). Other agents: NEG.format(x=...) and neg_noun(base).

Imports build_sample_vi (S) and build_1-01A_vi (A, family A). No build_1-01B_vi existed at build time; the
pañhā lines use the 1-00 Paccayaniddeso frame S.GIVES («… làm điều kiện bằng điều kiện X cho …», dative list
by S._dat). Importing writes nothing; run  python -I -X utf8 -B build_5-03_vi.py  to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

HERE = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"
sys.path.insert(0, HERE)
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
try:                                                   # family B, if it exists at build time
    B1 = importlib.import_module("build_1-01B_vi")
except ImportError:
    B1 = None

CH = "5-03-paccaniya-tika.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ negated categories (SET HERE)
NEG = "không phải loại {x}"                           # na<X> (category word of a Paccanīya set)


def neg_noun(base):
    """na<X> dhammo -> «hiện tượng không phải loại <X>»"""
    return S.CAT_NOUN.format(a=NEG.format(x=base))


# member key: (Pāli stem without «na» and ending, stem class, Vietnamese base = pi-1 wording, pi-1 line)
P1 = "Các hiện tượng "
MEMBERS = {
    # Kusalattika (pi-1 ^1-M1-1)
    "kusala": ("kusal", "a", S.CAT["kusala"]),
    "akusala": ("akusal", "a", S.CAT["akusala"]),
    "abyākata": ("abyākat", "a", S.CAT["abyākata"]),
    # Vedanāttika (^1-M1-2)
    "sukha": ("sukhāya vedanāya sampayutt", "a", "gắn liền với cảm giác dễ chịu"),
    "dukkha": ("dukkhāya vedanāya sampayutt", "a", "gắn liền với cảm giác khó chịu"),
    "adukkhamasukha": ("adukkhamasukhāya vedanāya sampayutt", "a",
                       "gắn liền với cảm giác không khó chịu cũng không dễ chịu"),
    # Vipākattika (^1-M1-3; «là quả của nghiệp» without «là»)
    "vipāka": ("vipāk", "a", "quả của nghiệp"),
    "vipākadhamma": ("vipākadhamm", "cpd", "có khả năng sinh ra quả"),
    "nevavipāka": ("nevavipākanavipākadhamm", "cpd", "không phải là quả của nghiệp cũng không có khả năng sinh ra quả"),
    # Upādinnattika (^1-M1-4)
    "upādinna": ("upādinnupādāniy", "a", "do nghiệp tạo ra và là đối tượng của sự bám víu"),
    "anupādinna": ("anupādinnupādāniy", "a", "không do nghiệp tạo ra nhưng là đối tượng của sự bám víu"),
    "anupādinnaanupādāniya": ("anupādinnaanupādāniy", "a",
                              "không do nghiệp tạo ra và không phải là đối tượng của sự bám víu"),
    # Saṃkiliṭṭhattika (^1-M1-5)
    "saṃkiliṭṭha": ("saṃkiliṭṭhasaṃkilesik", "a", "bị phiền não làm vẩn đục và là đối tượng của phiền não"),
    "asaṃkiliṭṭha": ("asaṃkiliṭṭhasaṃkilesik", "a",
                     "không bị phiền não làm vẩn đục nhưng là đối tượng của phiền não"),
    "asaṃkiliṭṭhaasaṃkilesika": ("asaṃkiliṭṭhaasaṃkilesik", "a",
                                 "không bị phiền não làm vẩn đục và không phải là đối tượng của phiền não"),
    # Vitakkattika (^1-M1-6)
    "savitakka": ("savitakkasavicār", "a", "có sự hướng tâm và sự duy trì tâm"),
    "avitakkavicāramatta": ("avitakkavicāramatt", "a", "không có sự hướng tâm, chỉ có sự duy trì tâm"),
    "avitakkaavicāra": ("avitakkaavicār", "a", "không có sự hướng tâm cũng không có sự duy trì tâm"),
    # Pītittika (^1-M1-7)
    "pīti": ("pītisahagat", "a", "có sự hân hoan đi kèm"),
    "sukhasahagata": ("sukhasahagat", "a", "có hạnh phúc đi kèm"),
    "upekkhā": ("upekkhāsahagat", "a", "có sự bình thản đi kèm"),
    # Dassanattika (^1-M1-8)
    "dassana": ("dassanena pahātabb", "a", "cần dứt bỏ bằng sự thấy chân lý"),
    "bhāvanā": ("bhāvanāya pahātabb", "a", "cần dứt bỏ bằng sự tu tập"),
    "nevadassana": ("nevadassanena nabhāvanāya pahātabb", "a",
                    "không cần dứt bỏ bằng sự thấy chân lý cũng không cần dứt bỏ bằng sự tu tập"),
    # Dassanahetuttika (^1-M1-9)
    "dassanahetu": ("dassanena pahātabbahetuk", "a", "có gốc rễ cần dứt bỏ bằng sự thấy chân lý"),
    "bhāvanāhetu": ("bhāvanāya pahātabbahetuk", "a", "có gốc rễ cần dứt bỏ bằng sự tu tập"),
    "nevadassanahetu": ("nevadassanena nabhāvanāya pahātabbahetuk", "a",
                        "không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý, cũng không có gốc rễ nào "
                        "cần dứt bỏ bằng sự tu tập"),
    # Ācayagāmittika (^1-M1-10)
    "ācaya": ("ācayagām", "i", "dẫn đến sự tích lũy"),
    "apacaya": ("apacayagām", "i", "dẫn đến sự giảm trừ"),
    "nevācaya": ("nevācayagāmināpacayagām", "i", "không dẫn đến sự tích lũy cũng không dẫn đến sự giảm trừ"),
    # Sekkhattika (^1-M1-11)
    "sekkha": ("sekkh", "a", "thuộc về người còn đang tu học"),
    "asekkha": ("asekkh", "a", "thuộc về người đã hoàn tất tu học"),
    "nevasekkha": ("nevasekkhanāsekkh", "a",
                   "không thuộc về người còn đang tu học cũng không thuộc về người đã hoàn tất tu học"),
    # Parittattika (^1-M1-12)
    "paritta": ("paritt", "a", "hạn hẹp"),
    "mahaggata": ("mahaggat", "a", "rộng lớn"),
    "appamāṇa": ("appamāṇ", "a", "không thể đo lường"),
    # Parittārammaṇattika (^1-M1-13)
    "parittārammaṇa": ("parittārammaṇ", "a", "có đối tượng hạn hẹp"),
    "mahaggatārammaṇa": ("mahaggatārammaṇ", "a", "có đối tượng rộng lớn"),
    "appamāṇārammaṇa": ("appamāṇārammaṇ", "a", "có đối tượng không thể đo lường"),
    # Hīnattika (^1-M1-14; = 2-09)
    "hīna": ("hīn", "a", "thấp kém"),
    "majjhima": ("majjhim", "a", "trung bình"),
    "paṇīta": ("paṇīt", "a", "ưu việt"),
    # Micchattaniyatattika (^1-M1-15)
    "micchatta": ("micchattaniyat", "a", "cố định theo hướng sai lầm"),
    "sammatta": ("sammattaniyat", "a", "cố định theo hướng đúng đắn"),
    "aniyata": ("aniyat", "a", "không cố định"),
    # Maggārammaṇattika (^1-M1-16)
    "maggārammaṇa": ("maggārammaṇ", "a", "lấy con đường làm đối tượng"),
    "maggahetuka": ("maggahetuk", "a", "lấy con đường làm gốc rễ"),
    "maggādhipati": ("maggādhipat", "i", "lấy con đường làm yếu tố chủ đạo"),
    # Uppannattika (^1-M1-17)
    "uppanna": ("uppann", "a", "đã sinh khởi"),
    "anuppanna": ("anuppann", "a", "chưa sinh khởi"),
    "uppādī": ("uppād", "i", "sẽ sinh khởi"),
    # Atītattika (^1-M1-18)
    "atīta": ("atīt", "a", "thuộc quá khứ"),
    "anāgata": ("anāgat", "a", "thuộc tương lai"),
    "paccuppanna": ("paccuppann", "a", "thuộc hiện tại"),
    # Atītārammaṇattika (^1-M1-19)
    "atītārammaṇa": ("atītārammaṇ", "a", "có đối tượng thuộc quá khứ"),
    "anāgatārammaṇa": ("anāgatārammaṇ", "a", "có đối tượng thuộc tương lai"),
    "paccuppannārammaṇa": ("paccuppannārammaṇ", "a", "có đối tượng thuộc hiện tại"),
    # Ajjhattattika (^1-M1-20)
    "ajjhatta": ("ajjhatt", "a", "ở nơi bản thân"),
    "bahiddhā": ("bahiddhā", "ind", "ở bên ngoài bản thân"),
    # Ajjhattārammaṇattika (^1-M1-21)
    "ajjhattārammaṇa": ("ajjhattārammaṇ", "a", "có đối tượng ở nơi bản thân"),
    "bahiddhārammaṇa": ("bahiddhārammaṇ", "a", "có đối tượng ở bên ngoài bản thân"),
    # Sanidassanattika (^1-M1-22)
    "sanidassana": ("sanidassanasappaṭigh", "a", "thấy được và có tính va chạm"),
    "anidassanasappaṭigha": ("anidassanasappaṭigh", "a", "không thấy được nhưng có tính va chạm"),
    "anidassanaappaṭigha": ("anidassanaappaṭigh", "a", "không thấy được và không có tính va chạm"),
}
# the pi-1 line each base comes from (asserted at build time); vipāka keeps its «là»
PI1_LINE = {k: P1 + v[2] for k, v in MEMBERS.items()}
PI1_LINE["vipāka"] = P1 + "là quả của nghiệp"
ENDINGS = {"a": ("aṃ", "añca", "o", "assa", "e", "ā"), "i": ("iṃ", "iñca", "ī", "ino", "issa"),
           "cpd": ("a",), "ind": ("",)}
FORMS = {}
for _k, (_stem, _cls, _vi) in MEMBERS.items():
    for _e in ENDINGS[_cls]:
        _f = "na" + _stem + _e
        assert _f not in FORMS, _f
        FORMS[_f] = _k
_FORM_KEYS = sorted(FORMS, key=len, reverse=True)


def neg_cats(phrase):
    """'nakusalo ca naabyākato ca' / 'Nakusalañca naabyākatañca' / 'nasukhāya vedanāya sampayutto' -> [keys]"""
    rest, keys = low(phrase.strip()), []
    while rest:
        if rest == "ca" or rest.startswith("ca "):
            rest = rest[2:].strip()
            continue
        for f in _FORM_KEYS:
            if rest == f or rest.startswith(f + " "):
                keys.append(FORMS[f])
                rest = rest[len(f):].strip()
                break
        else:
            raise ValueError(f"unknown negated category: {rest!r} (in {phrase!r})")
    return keys


def neg_cats_vi(phrase):
    return join_and(neg_noun(MEMBERS[k][2]) for k in neg_cats(phrase))


# ================================================================ distribution of ^7-57-1 (family A tables)
AKU_ABY = f"{S.CAT['akusala']} hay {S.CAT['abyākata']}"   # akusalaṃ abyākataṃ (one aggregate: «hay», as A's
#                                                            «… thuộc quả của nghiệp hay mang tính chức năng»)
X_DIST = {"akusalaṃ abyākataṃ ekaṃ khandhaṃ": f"{S.X_NP['ekaṃ khandhaṃ']} {AKU_ABY}",
          "dve khandhe": S.X_NP["dve khandhe"]}
Y_ADJ = {"akusalā abyākatā ": AKU_ABY}


def y_dist(text):
    adj = ""
    for p, v in Y_ADJ.items():
        if text.startswith(p):
            adj, text = v, text[len(p):]
    nps = S._np_seq(text, A.Y_NP)
    if adj:
        nps[0] = f"{nps[0]} {adj}"
    return join_and(nps)


def distribution(text):
    out = []
    for piece in text.split("…pe…"):
        m = re.fullmatch(r"(?P<x>.+?) paṭicca (?P<y>.+)", piece.strip())
        if not m:
            raise ValueError(f"unknown distribution piece: {piece!r}")
        out.append(S.DIST.format(y=y_dist(m["y"]), x=X_DIST[m["x"]]))
    return "… ".join(out)


# ================================================================ fragments (paṭicca frame / pañhā frame)
FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca(?: (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) "
                      r"(?P<c>\S+paccayā))?")
PANHA_RE = re.compile(r"(?:(?P<s>.+?) (?:dhammo|dhammā) )?(?:(?P<o>.+?) dhammassa )?(?P<k>\S+?)paccayena paccayo")
GIVES_BARE = "làm điều kiện bằng điều kiện {x}"         # «…anantarapaccayena paccayo…» (subject, object left out)
BEFORE_VERB = ","                                       # after a member ending in «sinh khởi» (uppādī / anuppanna)


def panha(s, o, k):
    """S.GIVES (1-00 Paccayaniddeso frame); members on one dhammassa «cho a và b» (= build_1-01B_vi; harmonise
    2026-11-27, was «cho a và cho b»)"""
    objs = [S.join_and(neg_noun(MEMBERS[c][2]) for c in neg_cats(o))] if o else []
    if s is None:
        return GIVES_BARE.format(x=S.COND[k]) + S._dat(objs)
    return S.GIVES.format(s=neg_cats_vi(s), x=S.COND[k], o=S._dat(objs))


def fragment(f):
    f = f.strip()
    m = FRAME_RE.fullmatch(f)
    if m:
        a = neg_cats_vi(m["a"])
        if m["b"] is None:                              # «A dhammaṃ paṭicca…»
            return S.PATICCA.format(a=a)
        b = neg_cats_vi(m["b"])
        if b.endswith(" " + S.UPPAJJATI):               # «… loại sẽ sinh khởi, sinh khởi …» (no «sinh khởi sinh khởi»)
            b += BEFORE_VERB
        return low(S.FRAME.format(a=a, b=b, c=S.parse_abl(m["c"])))
    m = PANHA_RE.fullmatch(f)
    if m and m["k"] in S.COND:
        return panha(m["s"], m["o"], m["k"])
    raise ValueError(f"unknown fragment: {f!r}")


# ================================================================ sentences
CASES = "{n} trường hợp"                              # Pañca. / Cha. / Tīṇi. / … satta. (= 2-09 / 1-01-A «… ba trường hợp»)
NUMWORD = {"pañca", "cha", "tīṇi", "satta"}
SAMKHITTA_LOW = "(đã được tóm lược)"                  # «… (saṃkhittaṃ).» (lower case, full stop outside)
VARO_LIST = ["Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro"]


def _varo(name):
    return low(S.SECTION[name])


SAME_ALL = "(Cả {xs} đều giống như {y}.)"             # (Xvārampi Yvārampi … Zvārasadisaṃ.) (> 2 items)
COUNTED = "(Như {xs} đã được đếm trong {t}, nên đếm như vậy.)"   # (Yathā kusalattike … gaṇitaṃ evaṃ gaṇetabbaṃ.)
IN_KUSALA = low(S.translate_heading_text("Kusalattikaṃ"))
MODES_4 = join_and([low(S.PACCAYA_MODE["Anulomaṃ"]), low(S.PACCAYA_MODE["Paccanīyaṃ"]),
                    low(S.PACCAYA_MODE["Anulomaṃ"]) + " rồi nghịch", "chiều nghịch rồi thuận"])
NOTES = {
    "(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisaṃ.)":
        SAME_ALL.format(xs=join_and(_varo(v) for v in VARO_LIST), y=_varo("Paṭiccavāro")),
    ("(Yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi "
     "gaṇitaṃ evaṃ gaṇetabbaṃ.)"):
        # harmonise 2026-11-27: the majority form (4-02 / 4-10 / 4-15 …, ~80 lines) for this Pāli
        (f"(Như trong {IN_KUSALA}, cả {MODES_4.replace(' và chiều nghịch rồi thuận', ' lẫn chiều nghịch rồi thuận')} "
         f"của {_varo('Pañhāvāro')} đã được đếm, nên đếm như vậy.)"),
    ("(Yathā kusalattike sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi "
     "pañhāvārampi gaṇitaṃ evaṃ gaṇetabbaṃ.)"):
        COUNTED.format(xs=join_and([_varo(v) for v in VARO_LIST] + [_varo("Pañhāvāro")]), t=IN_KUSALA),
    "(Saṃkhittaṃ.)": "(" + A.SAMKHITTA + ")",
}
# the four modes must equal the approved / family-A wording
assert MODES_4 == "chiều thuận, chiều nghịch, chiều thuận rồi nghịch và chiều nghịch rồi thuận"
assert A.EXACT["Paccanīyānulomaṃ."] == "Chiều nghịch rồi thuận."
assert A.EXACT["Anulomapaccanīyagaṇanā."] == "Cách đếm theo chiều thuận rồi nghịch."


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return NOTES[s]
    if low(s[:-1]) in NUMWORD and s.endswith("."):
        return cap(CASES.format(n=S.NUMW[low(s[:-1])])) + "."
    tail = ""
    if s.endswith(" (saṃkhittaṃ)."):
        s, tail = s[:-len(" (saṃkhittaṃ).")], " " + SAMKHITTA_LOW + "."
    elif s.endswith("."):
        s = s[:-1]
    count = ""
    m = re.fullmatch(r"(?P<b>.+…) (?P<n>\S+)", s)
    if m and m["n"] in NUMWORD:
        s, count = m["b"], " " + CASES.format(n=S.NUMW[m["n"]]) + "."
    dist = ""
    if " – " in s:
        s, d = s.split(" – ", 1)
        dist = " – " + distribution(d)
    trail = s.endswith("…")
    frags = [f for f in re.split(r"…(?:pe…)?", s) if f.strip()]
    out = cap("… ".join(fragment(f) for f in frags)) + dist
    if trail:
        out += "…"
    if count:
        return out + count
    if tail:
        return out + tail
    return out if trail else out + "."


def body_line(t):
    t = re.sub(r"dhammadhamm(aṃ|o)\b", r"dhamma dhamm\1", t)     # «navipākadhammadhammaṃ» = navipākadhamma dhammaṃ
    return " ".join(sentence(x) for x in A.split_sents(t.strip()))


# ================================================================ count lines
NUMS = dict(S.NUMW, **{"ekūnatiṃsa": "hai mươi chín", "catuvīsa": "hai mươi bốn", "tiṃsa": "ba mươi",
                       "catuttiṃsa": "ba mươi bốn", "pañcatiṃsa": "ba mươi lăm", "chattiṃsa": "ba mươi sáu",
                       "aṭṭhārasa": "mười tám"})


def count_line(t):
    """Hetuyā ekūnatiṃsa, ārammaṇe catuvīsa…pe… avigate ekūnatiṃsa. (format of A.translate_count_line)"""
    toks = re.findall(r"…pe…|…|[,.]|[^\s,.…]+", t)
    out, prev, i = "", None, 0
    while i < len(toks):
        tk = toks[i]
        if low(tk) in S.COND_LOC and i + 1 < len(toks) and toks[i + 1] in NUMS:
            if prev in ("P", "E"):
                out += " "
            elif prev == "C":
                raise ValueError(f"count items without comma: {t!r}")
            out += S.COUNT_LOC.format(c=S.cond_name(S.COND_LOC[low(tk)]), n=NUMS[toks[i + 1]])
            prev, i = "C", i + 2
            continue
        if tk in ("…pe…", "…"):
            out, prev = out + "…", "E"
        elif tk in ",.":
            out, prev = out + tk, "P"
        else:
            raise ValueError(f"unknown count token {tk!r} in {t!r}")
        i += 1
    return cap(out)


# ================================================================ headings and lines
def heading(text):
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)?\. )(?P<t>.+)", text)             # «1-6. Paṭiccavārādi»
    num, t = (m["num"], m["t"]) if m else ("", text)
    if t == "Paṭiccavārādi":
        return num + S.ADI.format(x=S.SECTION["Paṭiccavāro"])
    if t == "Hetuārammaṇapaccayādi":                                           # (settled here)
        return num + join_and([cap(S.cond_name("hetu")), S.cond_name("ārammaṇa"), "các mục khác"])
    short = {"Dassanattikaṃ": "Dassanenapahātabbattikaṃ",                     # short triplet names
             "Dassanahetuttikaṃ": "Dassanenapahātabbahetukattikaṃ",
             "Micchattattikaṃ": "Micchattaniyatattikaṃ",
             "Sanidassanattikaṃ": "Sanidassanasappaṭighattikaṃ"}
    return num + S.translate_heading_text(short.get(t, t))


CLOSE = "{x} " + S.NITTHITA + "."                   # X niṭṭhitaṃ. (= 2-09 / 3-06)


def translate_text(t):
    m = re.fullmatch(r"(?P<x>Dhamma\S+ \S+paṭṭhānaṃ) niṭṭhitaṃ\.", t)
    if m:
        return CLOSE.format(x=S.translate_heading_text(m["x"]))
    if re.match(r"(?:Hetuyā) ", t):
        return count_line(t)
    return body_line(t)


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return translate_text(t) + sid


def build():
    lines = S.read_pali(CH).splitlines()
    out = [translate_line(l) if l.strip() else "" for l in lines]
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text))


# ================================================================ cross-book asserts
CROSS_BOOK = [(v, 1) for v in PI1_LINE.values()] + [
    ("không phải là", 1), ("đã hoàn tất", 1), ("giống như", 6), ("mục khác", 3), ("Tùy thuộc vào", 2),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-03 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    check_cross_book()
    # the negation prefix never begins a member (no merging with an inner negation)
    assert not any(v[2].startswith("không phải loại") for v in MEMBERS.values())
    pali, text = build()
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([l for l in pali if l.strip()], [l for l in text.splitlines() if l.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
    # identical Pāli = identical Vietnamese: every Pāli sentence maps to one Vietnamese string
    seen = {}
    for p in pali:
        for s in A.split_sents(S.ID_TAIL.sub("", p).strip()) if p.strip() and not p.startswith("#") else []:
            if s.startswith("Hetuyā") or "niṭṭhitaṃ" in s:
                continue
            v = sentence(re.sub(r"dhammadhamm(aṃ|o)\b", r"dhamma dhamm\1", s))
            assert seen.setdefault(s, v) == v, s
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert len(text.splitlines()) == len(pali), "line count differs"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK"
          f"{'' if B1 is None else ' (build_1-01B_vi present)'}")


if __name__ == "__main__":
    main()
