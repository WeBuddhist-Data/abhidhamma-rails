# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-02-dukatika-hetuduka.md (Dhammānulome dukatikapaṭṭhānaṃ: the hetu pair
with all 22 triplets, 1-1 Hetuduka-kusalattikaṃ … 1-22 Hetuduka-sanidassanasappaṭighattikaṃ).

Imports build_sample_vi (S), family A (build_1-01A_vi: frames, count lines, notes), family B (build_1-01B_vi: the
pañhā frame and its chains, labels, count lines; compared at build time), family C (build_1-01C_vi: count words),
the Dukatika setter (build_4-10_vi: «hiện tượng vừa <pair member> vừa <triplet member>», headings, note clauses,
count lines with runs) and 5-03 (build_5-03_vi: the triplet members of all 22 triplets, pi-1 wording, and the
comma before the frame verb). Chain handler of 3-03 / 3-04: a count word inside a pañhā chain («…paccayo… nava…
Ypaccayena paccayo…») is a PRE token of family B («chín trường hợp»).
Pair members (pi-1 ^1-M2-1; = 3-01 MEM): hetu «là gốc rễ», nahetu «không phải là gốc rễ».
Their tables are extended at run time only (B.LEX, D.CLAUSE); nothing in their files changes.

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-02_vi.py            builds the chapter
    python -I -X utf8 -B build_4-02_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
B = importlib.import_module("build_1-01B_vi")
C = importlib.import_module("build_1-01C_vi")
D = importlib.import_module("build_4-10_vi")
B5 = importlib.import_module("build_5-03_vi")
CH = "4-02-dukatika-hetuduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
PAIR = {"hetu": "là gốc rễ", "nahetu": "không phải là gốc rễ"}          # pi-1 ^1-M2-1 (= 3-01 MEM)
P1 = B5.P1                                                               # «Các hiện tượng »
TRI_VI = {k: B5.PI1_LINE[k][len(P1):] for k in B5.MEMBERS}              # pi-1 wording (vipāka keeps «là»)
# (stem, class) of each triplet member as written in this chapter; the vipāka triplet glues «dhamma» to its
# members b / c («vipākadhammadhammaṃ», «nevavipākanavipākadhammadhammo»): the glued word is the noun itself
TRI_STEM = {k: (st, cl) for k, (st, cl, _v) in B5.MEMBERS.items()}
TRI_STEM["vipākadhamma"] = ("vipākadhammadhamm", "a")
TRI_STEM["nevavipāka"] = ("nevavipākanavipākadhammadhamm", "a")
END = {   # class -> case -> endings (the «ca» forms of a coordinated pair included)
    "a": {"acc": ("aṃ", "añca"), "nom": ("o", "o ca"), "gen": ("assa", "assa ca")},
    "i": {"acc": ("iṃ", "iñca"), "nom": ("ī", "ī ca", "i", "i ca"), "gen": ("issa", "issa ca", "ino")},
    "ind": {"acc": ("", " ca"), "nom": ("", " ca"), "gen": ("", " ca")},
}
PAIR_F = {"acc": {"hetuṃ": "hetu", "nahetuṃ": "nahetu"},
          "nom": {"hetu": "hetu", "nahetu": "nahetu"},
          "gen": {"hetussa": "hetu", "nahetussa": "nahetu"}}
ACC_SLIP = {"hetu": "hetu", "nahetu": "nahetu"}   # ^7-36-?? «Hetu paṇītaṃ dhammaṃ», «Nahetu asaṃkiliṭṭha…ṃ dhammaṃ»
TRI_SLIP = {"asakkho": "asekkho"}                 # «nahetu asakkho dhammo» (spelling, as meant)


def dukatika_noun(p, t):
    return D.dukatika_noun(PAIR[p], TRI_VI[t])


ITEMS = {"acc": {}, "nom": {}, "gen": {}}
for _case in ITEMS:
    _pf = dict(PAIR_F[_case])
    if _case == "acc":
        _pf.update(ACC_SLIP)
    for _t, (_st, _cl) in TRI_STEM.items():
        for _e in END[_cl][_case]:
            _tf = _st + _e
            for _pw, _p in _pf.items():
                _k = f"{_pw} {_tf}"
                assert ITEMS[_case].get(_k, dukatika_noun(_p, _t)) == dukatika_noun(_p, _t), _k
                ITEMS[_case][_k] = dukatika_noun(_p, _t)
_KEYS = {c: sorted(ITEMS[c], key=len, reverse=True) for c in ITEMS}


def comb_list(text, case):
    """'Hetuṃ kusalañca nahetuṃ kusalañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
    rest, out = low(text.strip()), []
    for a, b in TRI_SLIP.items():
        rest = re.sub(rf"\b{a}\b", b, rest)
    while rest:
        for k in _KEYS[case]:
            if rest == k or rest.startswith(k + " "):
                out.append(ITEMS[case][k])
                rest = rest[len(k):].strip()
                break
        else:
            raise ValueError(f"unknown combined category ({case}): {rest!r} in {text!r}")
    return join_and(out)


# ---- family B lexicon: the combined nouns of the pañhā lines (nominative / dative, single and «ca … ca»)
def _register_b():
    for t, (st, cl) in TRI_STEM.items():
        e = END[cl]
        glued = st.endswith("dhammadhamm")
        n1, g1 = e["nom"][0], e["gen"][0]
        nc, gc = e["nom"][1], e["gen"][1]
        nouns = {p: dukatika_noun(p, t) for p in PAIR}
        for p in PAIR:
            pn, pg = ("hetu", "hetussa") if p == "hetu" else ("nahetu", "nahetussa")
            nom_k = f"{pn} {st}{n1}" + ("" if glued else " dhammo")
            dat_k = f"{pg} {st}{g1}" + ("" if glued else " dhammassa")
            B.nom(nom_k, nouns[p], True)
            B.dat(dat_k, nouns[p])
            if cl == "i":                                  # maggādhipati: nom «maggādhipati» (short i)
                B.nom(f"{pn} {st}{e['nom'][2]} dhammo", nouns[p], True)
        for p1, p2 in (("hetu", "nahetu"), ("nahetu", "hetu")):
            a, b = (("hetu", "hetussa"), ("nahetu", "nahetussa")) if p1 == "hetu" else \
                (("nahetu", "nahetussa"), ("hetu", "hetussa"))
            tail_n = "" if glued else " dhammā"
            tail_d = "" if glued else " dhammassa"
            pl = join_and([nouns[p1], nouns[p2]])
            B.nom(f"{a[0]} {st}{nc} {b[0]} {st}{nc}{tail_n}", pl)
            if cl == "i":
                B.nom(f"{a[0]} {st}{e['nom'][3]} {b[0]} {st}{e['nom'][3]}{tail_n}", pl)
            # two members on one dhammassa: «cho A và B» (= build_1-01B_vi «kusalassa ca abyākatassa ca dhammassa»;
            # harmonise 2026-11-27, was «cho A và cho B»)
            B.dat(f"{a[1]} {st}{gc} {b[1]} {st}{gc}{tail_d}", pl)


_register_b()
for _n in ("ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "nava"):     # «…paccayo… nava… Ypaccayena…» (= 3-03)
    B.LEX[_n] = ("PRE", C.CASES.format(n=S.NUMW[_n]))
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
CASES = D.CASES                                       # «{n} trường hợp»
assert C.CASES == CASES

# ================================================================ headings
HETU_DUKA = S.DUKA_NAME.format(x=PAIR["hetu"][len("là "):])       # «Bộ đôi về gốc rễ» (terms file, coordinator rule)
DIVISION = "Các quan hệ điều kiện theo bộ đôi với bộ ba trong chiều thuận theo hiện tượng"   # = 3-01 / 5-06 pattern
PADA_KEY = {   # «<member>padaṃ» -> member key (5-03 MEMBERS)
    "Sukhāyavedanāyasampayutta": "sukha", "Dukkhāyavedanāyasampayutta": "dukkha",
    "Adukkhamasukhāyavedanāyasampayutta": "adukkhamasukha",
    "Vipāka": "vipāka", "Vipākadhamma": "vipākadhamma", "Nevavipākanavipākadhamma": "nevavipāka",
    "Upādinnupādāniya": "upādinna", "Anupādinnupādāniya": "anupādinna",
    "Anupādinnaanupādāniya": "anupādinnaanupādāniya",
    "Saṃkiliṭṭhasaṃkilesika": "saṃkiliṭṭha", "Asaṃkiliṭṭhasaṃkilesika": "asaṃkiliṭṭha",
    "Asaṃkiliṭṭhaasaṃkilesika": "asaṃkiliṭṭhaasaṃkilesika",
    "Savitakkasavicāra": "savitakka", "Avitakkavicāramatta": "avitakkavicāramatta", "Avitakkaavicāra": "avitakkaavicāra",
    "Pītisahagata": "pīti", "Sukhasahagata": "sukhasahagata", "Upekkhāsahagata": "upekkhā",
    "Dassanenapahātabba": "dassana", "Bhāvanāyapahātabba": "bhāvanā", "Nevadassanenanabhāvanāyapahātabba": "nevadassana",
    "Dassanenapahātabbahetuka": "dassanahetu", "Bhāvanāyapahātabbahetuka": "bhāvanāhetu",
    "Nevadassanenanabhāvanāyapahātabbahetuka": "nevadassanahetu",
    "Ācayagāmi": "ācaya", "Apacayagāmi": "apacaya", "Nevācayagāmināpacayagāmi": "nevācaya",
    "Sekkha": "sekkha", "Asekkha": "asekkha", "Nevasekkhanāsekkha": "nevasekkha",
    "Paritta": "paritta", "Mahaggata": "mahaggata", "Appamāṇa": "appamāṇa",
    "Parittārammaṇa": "parittārammaṇa", "Mahaggatārammaṇa": "mahaggatārammaṇa",
    "Appamāṇārammaṇa": "appamāṇārammaṇa",
    "Hīna": "hīna", "Majjhima": "majjhima", "Paṇīta": "paṇīta",
    "Micchattaniyata": "micchatta", "Sammattaniyata": "sammatta", "Aniyata": "aniyata",
    "Maggārammaṇa": "maggārammaṇa", "Maggahetuka": "maggahetuka", "Maggādhipati": "maggādhipati",
    "Uppanna": "uppanna", "Paccuppanna": "paccuppanna",
    "Atītārammaṇa": "atītārammaṇa", "Anāgatārammaṇa": "anāgatārammaṇa", "Paccuppannārammaṇa": "paccuppannārammaṇa",
    "Ajjhatta": "ajjhatta", "Bahiddhā": "bahiddhā", "Ajjhattārammaṇa": "ajjhattārammaṇa",
    "Bahiddhārammaṇa": "bahiddhārammaṇa",
    "Anidassanasappaṭigha": "anidassanasappaṭigha", "Anidassanaappaṭigha": "anidassanaappaṭigha",
}
# pada headings take the 5-03 member base («Thuật ngữ gắn liền với cảm giác khó chịu», = 5-07 PADA_HEAD;
# vipāka without «là»: «Thuật ngữ quả của nghiệp», as the triplet heading «Bộ ba về quả của nghiệp»)
PADA_HEAD = {f"{k}padaṃ": S.PADA.format(x=B5.MEMBERS[v][2]) for k, v in PADA_KEY.items()}


def tika_head(x):
    """'kusala' / 'vedanā' / 'sanidassanasappaṭigha' -> «bộ ba về …» (sample triplet headings)"""
    return low(S.translate_heading_text(cap(x) + "ttikaṃ"))


def dukatika_head(tika):
    return D.DUKATIKA_HEAD.format(d=HETU_DUKA, t=tika_head(tika))


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    if text == "Dhammānulome dukatikapaṭṭhānaṃ":
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+-\d+\.? )(?P<t>.+)", text)          # «1-1 …» (no dot, as written), «1-2. …»
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"Hetuduka-(?P<t>\S+?)t?tikaṃ", text)
    if m:
        return dukatika_head(m["t"])
    if text in PADA_HEAD:
        return PADA_HEAD[text]
    if text == "Paccanīyuddhāro":
        return B.PACCANIYUDDHARA
    m = re.fullmatch(rf"(?P<n1>na)?(?P<k1>{S.STEMS_RE})-?(?P<n2>na)?(?P<k2>{S.STEMS_RE})paccayādi", low(text))
    if m:          # Nahetu-naārammaṇapaccayādi / Nahetunaārammaṇapaccayādi (= 4-10 «Điều kiện gốc rễ, … và các mục khác»)
        x = [S.cond_neg_name(m["k1"]) if m["n1"] else S.cond_name(m["k1"]),
             S.cond_neg_name(m["k2"]) if m["n2"] else S.cond_name(m["k2"])]
        return S.ADI.format(x=cap(", ".join(x)))
    m = re.fullmatch(rf"(?P<n>na)?(?P<k>{S.STEMS_RE})paccayādi", low(text))
    if m:          # Ārammaṇapaccayādi / Napurejātapaccayādi (= 1-02 … 3-01 headings)
        return S.ADI.format(x=cap(S.cond_neg_name(m["k"]) if m["n"] else S.cond_name(m["k"])))
    return D.heading(text)


CLOSE = D.CLOSE                                       # «{x} đã hoàn tất.»


def closing(t):
    m = re.fullmatch(r"Hetuduka(?P<t>\S+?)t?tikaṃ niṭṭhitaṃ\.", t)
    return CLOSE.format(x=cap(dukatika_head(m["t"]))) if m else None


# ================================================================ notes (extend 4-10's clause table at run time)
VARA5 = ["Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro"]
VARA6 = ["Paṭiccavāro"] + VARA5
PATICCAV = low(S.SECTION["Paṭiccavāro"])
# the five vāras in full: «… mục về sự hòa lẫn và mục về sự gắn liền» (never «hòa lẫn lẫn»)
ALL5 = f"cả {join_and(low(S.SECTION[v]) for v in VARA5)} đều {D.VITTHARETABBA} giống như {PATICCAV}"
LBL = B.LABELS
ONLY = "chỉ có {x}"                                   # Xyeva
LABBHATI = "có thể có"                                # labbhati / labbhanti (1-02 na labbhati «không thể có»)
DUKATIKA_THIS = "trong bộ đôi với bộ ba này"          # imamhi dukatike
NONE_OF = "không có {x}"                              # … natthi
REST2 = "hai trường hợp kia"                          # itare dve (3-02 «hai câu hỏi kia»; dve «hai trường hợp»)
TADARAMMANA = "các trường hợp lấy cùng đối tượng ấy"  # tadārammaṇā (family B tadārammaṇatā «lấy cùng đối tượng ấy»)
WHAT = "những gì {x}"                                 # a triplet member named alone (sample TIKA_X «những gì …»)
NEW_CLAUSE = {
    "sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadisā vitthāretabbā": ALL5,
    "sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisā "
    "vitthāretabbā": ALL5,
    "sabbe paccayā kātabbā": f"tất cả các {S.PACCAYA} đều {D.KATABBA}",
    "ārammaṇādhipatiyeva": ONLY.format(x=LBL["ārammaṇādhipati"]),
    "tadārammaṇāyeva labbhanti": f"chỉ {LABBHATI} {TADARAMMANA}",
    "sahajātādhipatiyeva labbhati": f"chỉ {LABBHATI} {LBL['sahajātādhipati']}",
    "ārammaṇādhipati natthi": NONE_OF.format(x=LBL["ārammaṇādhipati"]),
    "itare dve anantarūpanissayo pakatūpanissayoyeva":          # comma between the labels missing (as meant)
        f"{REST2} chỉ là {LBL['anantarūpanissayo']}, {LBL['pakatūpanissayo']}",
    "sahajātakammameva": ONLY.format(x=f"{S.COND['kamma']} {LBL['sahajātā']}"),
    ("imamhi dukatike paṭiccavārampi sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi "
     "sampayuttavārampi anuppannampi uppādīpi natthi"):
        (f"{DUKATIKA_THIS} không có {join_and(low(S.SECTION[v]) for v in VARA6)}, cũng không có "
         f"{join_and([WHAT.format(x=TRI_VI['anuppanna']), WHAT.format(x=TRI_VI['uppādī'])])}"),
    ("imamhi dukatike paṭiccavārampi sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi "
     "sampayuttavārampi atītampi anāgatampi natthi"):
        (f"{DUKATIKA_THIS} không có {join_and(low(S.SECTION[v]) for v in VARA6)}, cũng không có "
         f"{join_and([WHAT.format(x=TRI_VI['atīta']), WHAT.format(x=TRI_VI['anāgata'])])}"),
    "ajjhattabahiddhā na labbhanti": f"không thể có {WHAT.format(x='ở nơi bản thân và ở bên ngoài bản thân')}",
}
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
NEW_CLAUSE["ajjhattabahiddhā nalabbhanti"] = NEW_CLAUSE["ajjhattabahiddhā na labbhanti"]   # after A.normalize
for _k in ("anulomaṃ", "paccanīyaṃ", "anulomapaccanīyaṃ", "paccanīyānulomaṃ"):
    NEW_CLAUSE[_k] = low(C.MODE[_k])                  # «(…, anulomapaccanīyaṃ)» = «(…, chiều thuận rồi nghịch)» (C / 1-03)
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)
_note_b = B.note_b


def _note_b_ext(t):
    """family B notes; the notes of this chapter (4-10 clause table) where B has none («(sabbattha ekaṃ)» …)"""
    try:
        return _note_b(t)
    except (ValueError, KeyError):
        return D.note(t)


B.note_b = _note_b_ext                                # run-time only (B.scan reads the module global)
NOTE_SLIPS = [("paccanīyānulomampi naṇitaṃ", "paccanīyānulomampi gaṇitaṃ"),       # spelling (as meant)
              ("gaṇitaṃ evaṃ gaṇetabbaṃ", "gaṇitaṃ, evaṃ gaṇetabbaṃ"),             # comma missing (as meant)
              ("anuloma paccanīyaṃ", "anulomapaccanīyaṃ")]                        # spacing (as meant)
note = D.note

# ================================================================ Paṭicca lines
FRAME_RE = re.compile(r"(?P<a>.+?)(?: dhammaṃ|(?<=dhammaṃ)|(?<=dhammañca)) paṭicca "
                      r"(?P<b>.+?)(?: dhammo| dhammā|(?<=dhammo)) (?:uppajjati|uppajjanti) (?P<c>.+)")
NUM_BODY = {"ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "nava"}
SINH_END = re.compile(r"\bsinh(?: khởi| ra)?$")       # coordinator comma rule (5-03 / 4-18)


def cond_tail(text):
    """'hetupaccayā' / 'naadhipatipaccayā… nava…pe…' / 'napurejātapaccayā… nava… napacchājātapaccayā… nava' /
    'naāhārapaccayā… naindriyapaccayā… najhānapaccayā' -> the conditions and counts, «…» where the Pāli has it"""
    text = text.strip()
    trail = text.endswith("…")
    frags = [f for f in re.split(r"\s*…(?:pe…)?\s*", text) if f.strip()]
    out = []
    for f in frags:
        out.append(CASES.format(n=S.NUMW[f]) if f in NUM_BODY else ", ".join(S.parse_abl(t) for t in f.split()))
    return "… ".join(out) + ("…" if trail else "")


def paticca_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)\.?", s):
        return s
    if s.startswith("("):
        return note(s)
    dot = s.endswith(".") and not s.endswith("…pe….")
    core = s[:-1] if s.endswith(".") else s
    tail = ""
    m = re.fullmatch(r"(?P<b>.+?) (?P<n>\((?:\d+|[^()]+)\))", core)
    if m:                                             # «… hetupaccayā (saṃkhittaṃ)» / «… nahetupaccayā (1)»
        core = m["b"]
        tail = " " + (m["n"] if re.fullmatch(r"\(\d+\)", m["n"]) else note(m["n"]))
    m = FRAME_RE.fullmatch(core)
    if not m:
        raise ValueError(f"unmatched sentence: {s!r}")
    b = comb_list(m["b"], "nom")
    if SINH_END.search(b):
        b += B5.BEFORE_VERB
    out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=b, c=cond_tail(m["c"])) + tail
    return out + "." if dot and not out.endswith("…") else out


# ================================================================ Pañhā lines (family B)
UPPADETI = "làm phát sinh "                           # family B VERBS «X uppādeti»


def _obj(x):
    """object of «X uppādeti» cut off from its verb (family B VERBS without the verb; = 1-05 / 2-01)"""
    v = B.VERBS[f"{x} uppādeti"]
    assert v.startswith(UPPADETI)
    return v[len(UPPADETI):]


LABEL_SLIPS = [("ārammaṇādhipati sahajātādhipati", "ārammaṇādhipati, sahajātādhipati")]   # comma missing (as meant)
PROSE = {   # ^7-36-477 the one prose example of this chapter (family B words)
    "pakatūpanissayo": cap(LBL["pakatūpanissayo"]),
    "uppannaṃ utuṃ upanissāya jhānaṃ uppādeti, vipassanaṃ… maggaṃ… abhiññaṃ… samāpattiṃ uppādeti":
        (f"{B.clause('utuṃ upanissāya jhānaṃ uppādeti').replace(B.acc('utuṃ'), B.acc('utuṃ') + ' ' + TRI_VI['uppanna'], 1)}"
         f", {_obj('vipassanaṃ')}… {_obj('maggaṃ')}… {_obj('abhiññaṃ')}… "
         f"{B.clause('samāpattiṃ uppādeti')}"),
}
COND_PHRASE = re.compile(rf"(?P<k>{S.STEMS_RE})paccayena paccayo")
RTOK = re.compile(rf"…pe…|…|\([^()]*\)|, |\s+|(?:{S.STEMS_RE})paccayena paccayo|[^\s,…()]+")


def right_part(r):
    """after « – »: labels, then «… N», notes, «…pe…», «, Xpaccayena paccayo… N» …"""
    if low(r) in PROSE:
        return PROSE[low(r)]
    m = re.fullmatch(r"(?P<x>.+?) \((?P<n>saṃkhittaṃ)\)", r)
    if m and low(m["x"]) in PROSE:
        return PROSE[low(m["x"])] + " " + note(f"({m['n']})")
    toks = [t for t in RTOK.findall(r)]
    out, i, labels = [], 0, []
    while i < len(toks) and (toks[i] in LBL or toks[i] in (", ",)):
        if toks[i] in LBL:
            labels.append(LBL[toks[i]])
        i += 1
    if not labels:
        raise ValueError(f"no labels after the dash: {r!r}")
    out.append(", ".join(labels))
    for t in toks[i:]:
        if t in ("…pe…", "…"):
            out.append("…")
        elif t.isspace():
            out.append(" ")
        elif t == ", ":
            out.append(", ")
        elif t in NUM_BODY:
            out.append(CASES.format(n=S.NUMW[t]))
        elif t.startswith("("):
            out.append(note(t))
        elif COND_PHRASE.fullmatch(t):
            out.append(B.VERB_GIVES.format(x=S.COND[COND_PHRASE.fullmatch(t)["k"]]))
        else:
            raise ValueError(f"unknown token {t!r} after the dash: {r!r}")
    # «… nava …āsevanapaccayena» (^7-36-131, the space stands before «…» in the Pāli): a space after «…» before the
    # next clause, as everywhere else
    return re.sub(r"…(?=[^\s.,;…()])", "… ", "".join(out))


def panha_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)\.?", s):
        return s
    if s.startswith("("):
        return note(s)
    for a, b in LABEL_SLIPS:
        s = s.replace(a, b)
    if s.endswith("…pe…."):
        body, end = s[:-1], ""
    elif s.endswith("."):
        body, end = s[:-1], "."
    else:
        body, end = s, ""
    if " – " in body:
        left, right = body.split(" – ", 1)
        lv = PROSE[low(left)] if low(left) in PROSE else cap(B.gives(low(left)))
        out = lv + " – " + right_part(right)
    else:
        m = re.fullmatch(r"(?P<e>…(?:pe…)?)(?P<r>.+)", body)
        if m:                                         # «…Vipākapaccayena paccayo.» (cut-short start, capital kept)
            r = B.gives(low(m["r"]))
            out = "…" + (cap(r) if m["r"][:1].isupper() else r)
        else:
            out = cap(B.gives(low(body)))
    return out + end if not out.endswith("…") else out


# ================================================================ lines
COUNT_SLIPS = [("vippayutte nava atthiyā", "vippayutte nava, atthiyā"),    # ^7-36-109 comma missing (as meant)
               ("Nahetuyā nava naārammaṇe", "Nahetuyā nava, naārammaṇe"),     # comma missing (as meant)
               ("…pe… kamma nava", "…pe… kamme nava"),                      # case ending (as meant)
               ("…pe… avigata nava", "…pe… avigate nava")]                  # case ending (as meant)
COUNT_LINES = []


def split_sents(text):
    return B.split_sents(text)


def text_line(t):
    t = A.normalize(t)
    t = re.sub(r"(?<=\S) +(…)", r"\1", t)            # no space before «…» (= A / B / 3-03)
    for a, b in NOTE_SLIPS:
        t = t.replace(a, b)
    c = closing(t)
    if c:
        return c
    if "paccayena paccayo" in t:
        return " ".join(panha_sentence(x) for x in split_sents(B.norm(t).strip()))
    if " paṭicca " in t:
        return " ".join(paticca_sentence(x) for x in split_sents(t.strip()))
    if t.startswith("(") and t.endswith((")", ").")):
        return note(t)
    for a, b in COUNT_SLIPS:
        t = t.replace(a, b)
    v = D.translate_count_line(t)
    COUNT_LINES.append((t, v))
    return v


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build(debug=False):
    COUNT_LINES.clear()
    lines = S.read_pali(CH).split("\n")
    out, errs = [], []
    for i, x in enumerate(lines, 1):
        if not x.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(x))
        except (ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:250]}"))
            out.append("ERR")
    return lines, unicodedata.normalize("NFC", "\n".join(out)), errs


# ================================================================ checks
CROSS_BOOK = [(f"Các hiện tượng {v}.", 1) for v in PAIR.values()] + [
    ("Các hiện tượng ở nơi bản thân và ở bên ngoài bản thân.", 1),          # pi-1 ^1-M1-20 (c)
]
Q01 = HERE / "build_3-01_vi.py"                       # hetu members as 3-01 (string check; 3-01 is not imported)
MODELS = ("4-03-dukatika-sahetukaduka.md", "3-01-hetugocchaka.md", "4-07-dukatika-ganthaduka.md", "4-08-dukatika-nivaranaduka.md", "4-09-dukatika-paramasaduka.md",
          "4-10-dukatika-sarammanaduka.md", "4-11-dukatika-upadanaduka.md", "4-12-dukatika-kilesaduka.md")


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    q = Q01.read_text(encoding="utf-8")
    assert '"hetu": "là gốc rễ", "nahetu": "không phải là gốc rễ"' in q
    print(f"4-02 cross-book asserts: {len(CROSS_BOOK)} pi-1 strings found; hetu members = 3-01")


def check_family_b():
    diffs, same = [], 0
    for p, v in COUNT_LINES:
        try:
            b = B.count_line(p)
        except (ValueError, KeyError):
            continue
        if b == v:
            same += 1
        else:
            diffs.append((p, v, b))
    for p, v, b in diffs:
        print("FAMILY-B DIFF", p, "\n   ours:", v, "\n   B:   ", b)
    print(f"family-B count lines: {same} identical, {len(COUNT_LINES) - same - len(diffs)} not parsable by B")
    return diffs


def check_model(pali, out_lines):
    """lines identical in Pāli (IDs aside) with the finished Dukatika chapters must be identical in Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)            # noqa: E731
    model = {}
    for name in MODELS:
        pv = S.OUT_DIR / name
        if not pv.exists():
            continue
        mp = S.read_pali(name).split("\n")
        mv = pv.read_text(encoding="utf-8").split("\n")
        if len(mp) != len(mv):
            continue
        for p, v in zip(mp, mv):
            if p.strip():
                model.setdefault(strip(p), (name, strip(v)))
    same, diff = 0, []
    for i, (p, v) in enumerate(zip(pali, out_lines), 1):
        if p.strip() and strip(p) in model:
            same += 1
            if model[strip(p)][1] != strip(v):
                diff.append((i, model[strip(p)], strip(v)))
    for i, (n, a), b in diff:
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  4-02:  {b}")
    print(f"lines identical in Pāli with finished Dukatika chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    debug = "--debug" in sys.argv
    pali, text, errs = build(debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        return
    S.check_cross_book()
    A.check_cross_book()
    D.check_cross_book()
    B5.check_cross_book()
    check_cross_book()
    assert dukatika_noun("hetu", "kusala") == "hiện tượng vừa là gốc rễ vừa thiện"
    out_lines = text.split("\n")
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    fb = check_family_b()
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:90]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:90]!r}")
        if "sinh khởi sinh khởi" in v or "sinh ra sinh khởi" in v or "hòa lẫn lẫn" in v or " là là " in v:
            probs.append(f"doubled word: {v[:90]!r}")
    for p in probs[:60]:
        print("PROBLEM", p)
    print(f"{len(probs)} problems, {len(diff)} model differences, {len(fb)} family-B differences")
    if probs or diff or fb:
        sys.exit(1)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
