# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 1-01-kusalattika, PART C (Pāli lines 865 … 2214 of the chapter:
Sahajātavāro, Paccayavāro, Nissayavāro, Saṃsaṭṭhavāro, Sampayuttavāro).

These vāras repeat the Paṭiccavāra frames of FAMILY A (build_1-01A_vi, setter) with another relation word in
place of «paṭicca». The builder reuses A's parsers: it puts «paṭicca» in place of the vāra's relation word in the
Pāli, and while that vāra is active it swaps A's four relation templates (S.FRAME, S.PATICCA, S.DIST, S.DIST_ELL)
for the vāra's own (in memory only; no file is edited). Every other string (categories, distribution phrases,
conditions, counts, notes, the elliptic «Vatthuṃ / Khandhe Xpaccayā» sentences, which have no relation word and
so keep A's Vietnamese) is A's. What A cannot parse (abbreviated frame sequences, notes new here) goes through
the fallback parsers below, built from the same strings.

    python -I -X utf8 -B build_1-01C_vi.py          writes parts\\vi\\1-01-kusalattika-C.md
    python -I -X utf8 -B build_1-01C_vi.py --debug  lists lines no rule covers (writes nothing)
Importing writes nothing (it extends A's tables in memory).
"""
import contextlib
import importlib
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
sys.path.insert(0, str(HERE))
A = importlib.import_module("build_1-01A_vi")   # noqa: E402  (family A setter)
S = A.S
cap, low, join_and = S.cap, S.low, S.join_and

PALI = HERE / "parts/pali/1-01-kusalattika-C.md"
OUT = HERE / "parts/vi/1-01-kusalattika-C.md"

# ================================================================ the relation word of each vāra
# pali = the vāra's relation word (a whole word); rel = Vietnamese, {a} = what the arising phenomenon is related to.
# Frame (A first, as in the approved paṭicca frame): «<Rel A> mà B sinh khởi do điều kiện X».
# Distribution (what arises first, as in the approved «Y tùy thuộc vào X»): «Y <rel X>».
VARA = {
    "Paṭiccavāro": dict(pali=r"paṭicca", rel="tùy thuộc vào {a}"),                    # A / sample
    "Sahajātavāro": dict(pali=r"sahajāt(?:o|ā|aṃ)", rel="cùng sinh với {a}"),         # sahajāta «cùng sinh» (pi-5)
    "Paccayavāro": dict(pali=r"paccayā", rel="lấy {a} làm điều kiện"),                # paccaya «điều kiện» (pi-5)
    # nissāya: «nương tựa vào» = the sample's heading «Mục về sự nương tựa» and condition «điều kiện nương tựa»;
    # not pi-1's «dựa vào», which would give «chỗ dựa dựa vào các khối» (khandhe nissāya vatthu)
    "Nissayavāro": dict(pali=r"nissāya", rel="nương tựa vào {a}"),
    "Saṃsaṭṭhavāro": dict(pali=r"saṃsaṭṭh(?:o|ā|aṃ)", rel="hòa lẫn với {a}"),        # saṃsaṭṭha «hòa lẫn với» (pi-1)
    "Sampayuttavāro": dict(pali=r"sampayutt(?:o|ā|aṃ)", rel="gắn liền với {a}"),     # sampayutta «gắn liền với» (pi-1)
}


def templates(rel):
    r_a, r_x = rel.format(a="{a}"), rel.format(a="{x}")
    return {"FRAME": cap(r_a) + " mà {b} sinh khởi {c}", "PATICCA": r_a, "DIST": "{y} " + r_x,
            "DIST_ELL": r_x + "…"}


# the Paṭicca templates are exactly A's / the sample's (so the swap changes the relation word only)
assert templates(VARA["Paṭiccavāro"]["rel"]) == {k: getattr(S, k) for k in ("FRAME", "PATICCA", "DIST", "DIST_ELL")}
CUR = {"vara": "Paṭiccavāro"}


@contextlib.contextmanager
def vara(name):
    saved = {k: getattr(S, k) for k in ("FRAME", "PATICCA", "DIST", "DIST_ELL")}
    CUR["vara"] = name
    try:
        for k, v in templates(VARA[name]["rel"]).items():
            setattr(S, k, v)
        yield
    finally:
        for k, v in saved.items():
            setattr(S, k, v)
        CUR["vara"] = "Paṭiccavāro"


def rel(a):
    return S.PATICCA.format(a=a)


def to_paticca(text, name):
    """put «paṭicca» in place of the vāra's relation word (a whole word only)"""
    return re.sub(rf"(?<![^\s(]){VARA[name]['pali']}(?=[\s…,.;]|$)", "paṭicca", text)


# ================================================================ slips and spacing (rendered as meant)
SLIPS = [
    # ^7-2-267: a new frame starts after a comma (full stop missing)
    ("khandhe vippayuttapaccayā, kusalaṃ dhammaṃ paccayā kusalo ca",
     "khandhe vippayuttapaccayā. Kusalaṃ dhammaṃ paccayā kusalo ca"),
    # ^7-2-267: comma missing before the elliptic «khandhe vippayuttapaccayā» (cf. part A ^7-2-69)
    ("upādārūpaṃ khandhe vippayuttapaccayā;", "upādārūpaṃ, khandhe vippayuttapaccayā;"),
    # ^7-2-334 (Nissayavāro): «khandha» for «khandhe»
    ("dve khandha nissāya", "dve khandhe nissāya"),
    # commas missing between count items
    ("napurejāte tīṇi napacchājāte tīṇi", "napurejāte tīṇi, napacchājāte tīṇi"),
    ("āsevane ekaṃ kamme dve", "āsevane ekaṃ, kamme dve"),
]
VARIANT = {"arūpe {āruppe (sabbattha)}": "arūpe@1"}     # ^7-2-352
ARUPE_VAR = f"{A.ARUPE} [{S.VAR} ({A.SABBATTHA_EKAM.split(' đều')[0]}): āruppe]"   # [dị bản (ở mọi chỗ): āruppe]


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    for a, b in VARIANT.items():
        t = t.replace(a, b)
    return t


# ================================================================ phrases new in these vāras (extend A's tables)
S.NUMW.setdefault("sattarasa", "mười bảy")
A.NUM.add("sattarasa")
A.PRE["arūpe@1"] = ARUPE_VAR
VINNANA = "thức qua {s}"                                             # cakkhuviññāṇaṃ … (pi-1 «Thức qua mắt»)
for _s in S.SENSE:
    A.X_NP[_s[1]] = S.AYATANA.format(s=_s[3])                        # cakkhāyatanaṃ «lĩnh vực mắt»
    A.Y_NP[f"{_s[0]}viññāṇaṃ"] = VINNANA.format(s=_s[3])
AHETUKA_VK = S.X_ADJ["ahetukaṃ vipākābyākataṃ kiriyābyākataṃ"]
A.Y_NP.update({
    "kusalā khandhā": f"các {S.KHANDHA} {S.CAT['kusala']}",
    "akusalā khandhā": f"các {S.KHANDHA} {S.CAT['akusala']}",
    "vipākābyākatā kiriyābyākatā khandhā": f"các {S.KHANDHA} {S.X_ADJ['vipākābyākataṃ kiriyābyākataṃ']}",
    "vipākābyākatā khandhā": f"các {S.KHANDHA} {S.VIPAKA_ABY}",
    "kiriyābyākatā khandhā": f"các {S.KHANDHA} {S.KIRIYA}",
    "ahetukā vipākābyākatā kiriyābyākatā khandhā": f"các {S.KHANDHA} {AHETUKA_VK}",
    "ahetukavipākābyākatā kiriyābyākatā khandhā": f"các {S.KHANDHA} {AHETUKA_VK}",   # compound spelling, same sense
})
# a bare category adjective as the whole accusative (^7-2-343 «vipākābyākataṃ…pe…»): the neuter substantive
BARE_ADJ = {"vipākābyākataṃ": S.CAT_NOUN.format(a=S.VIPAKA_ABY)}
_x_phrase_A = A.x_phrase
_dist_sub_A = A.dist_sub
_note_inner_A = A.note_inner


def x_phrase(text):
    """A.x_phrase + «<X>ñca vatthuñca» / «<X> ca vatthuñca» (aggregates and the base together)"""
    t = text.strip()
    m = re.fullmatch(r"(?P<x>.+?)(?:ñca| ca) vatthuñca", t)
    if m:
        x = m["x"] + ("ṃ" if m["x"].endswith("khandha") else "")    # ekaṃ khandhañca -> ekaṃ khandhaṃ
        return join_and([_x_phrase_A(x), S.VATTHU])
    if t in BARE_ADJ:
        return BARE_ADJ[t]
    return _x_phrase_A(t)


def dist_sub(item):
    """A.dist_sub + a bare nominative piece after …pe… («…pe… dve khandhā»: what arises)"""
    try:
        return _dist_sub_A(item)
    except (ValueError, KeyError):
        if item.strip() in A.Y_NP:
            return A.y_phrase(item.strip())
        raise


A.x_phrase = x_phrase
A.dist_sub = dist_sub

# ================================================================ notes new here
VARE = {"paṭiccavāre": "Paṭiccavāro", "paccayavāre": "Paccayavāro", "nissayavāre": "Nissayavāro",
        "saṃsaṭṭhavāre": "Saṃsaṭṭhavāro", "sampayuttavāre": "Sampayuttavāro", "sahajātavāre": "Sahajātavāro"}


def in_vara(word):
    return "trong " + low(S.SECTION[VARE[low(word)]])                # paṭiccavāre «trong mục về sự tùy thuộc»


MODE = {"anulomaṃ": A.EXACT["Anulomaṃ."][:-1], "paccanīyaṃ": A.EXACT["Paccanīyaṃ."][:-1],
        "anulomapaccanīyaṃ": "Chiều thuận rồi nghịch", "paccanīyānulomaṃ": A.EXACT["Paccanīyānulomaṃ."][:-1]}
GANANA = "cách đếm"                                                  # gaṇanā (sample «Cách đếm …»)
KATABBA = "nên được làm"                                             # kātabbaṃ / kātabbo
PARIPUNNA = "đầy đủ"                                                 # paripuṇṇaṃ (2-09, pi-2 / pi-4)
PADA = "thuật ngữ"                                                   # pada (sample PADA, pi-6)
NANAKARANA = "sự khác biệt"                                          # nānākaraṇaṃ (3-06, pi-6)
AVASESA = "những phần còn lại"                                       # avasesāni (pi-6 avasesa «còn lại»)
PATISANDHI_N = "sự kết nối tái sinh"                                 # paṭisandhi (sample «kết nối tái sinh»)
CASE = "trường hợp {c}"                                              # locative of a count case (nakamme …)
NAMA = "(Cái gọi là {x} chính là {y}, cái gọi là {y} chính là {x}.)"   # (Xttaṃ nāma Yttaṃ, Yttaṃ nāma Xttaṃ.)
VERB_EVAM = {"vitthāretabbaṃ": "nên được trình bày chi tiết như vậy", "vitthāretabbā": "nên được trình bày chi tiết như vậy",
             "gaṇetabbaṃ": "nên đếm như vậy"}
YATHA_FULL = "Như {x}, {s}{v}"                                       # = A.YATHA with the verb as a slot


def case_loc(word):
    """nakamme / navipāke / navippayutte / āsevane -> «trường hợp (không do) điều kiện …»"""
    r = A._loc(word)
    if not r:
        raise ValueError(f"not a count case: {word!r}")
    k, neg = r
    return CASE.format(c=S.cond_abl(k, True) if neg else S.cond_name(k))


def cond_word(w):
    """a condition / chain / section word used as a noun inside a note"""
    w0 = w
    w = re.sub(r"(?:pi|mpi)$", "", w) if w.endswith("pi") else w
    lw = low(w)
    m = re.fullmatch(rf"(?P<n>na|no)?(?P<k>{S.STEMS_RE})paccay(?:aṃ|ā|o|a)", lw)
    if m:
        return S.cond_neg_name(m["k"]) if m["n"] else S.cond_name(m["k"])
    m = re.fullmatch(rf"(?P<n>na|no)?(?P<k>{S.STEMS_RE})(?:paccaya)?mūlak(?:aṃ|a)", lw)
    if m:
        return A.chain_from(m["k"], bool(m["n"]))
    m = re.fullmatch(rf"(?P<n>na|no)?(?P<k>{S.STEMS_RE})ṃ", lw)       # Navipākaṃ namaggaṃ navippayuttaṃ
    if m:
        return S.cond_neg_name(m["k"]) if m["n"] else S.cond_name(m["k"])
    raise ValueError(f"not a condition word: {w0!r}")


def subj_list(t):
    """Indriyapaccayā / Jhānapaccayāpi maggapaccayāpi / Navipākaṃ namaggaṃ navippayuttaṃ / Imāni padāni …"""
    t = t.strip()
    fixed = {"Imāni padāni": f"Các {PADA} này", "Sabbāni padāni": f"Tất cả các {PADA} đều",
             "Avasesaṃ": "Phần còn lại", "avasesāni": AVASESA}
    if t in fixed:
        return fixed[t]
    words = t.split()
    names = [cond_word(w) for w in words]
    if all(w.endswith("pi") for w in words) and len(words) == 2:
        return f"Cả {names[0]} lẫn {names[1]} đều"
    out = join_and(names)
    if len(words) == 1 and words[0].endswith("pi"):
        out += " cũng"
    return cap(out) if t[0].isupper() else out


def obj_phrase(t):
    """what a «yathā …» compares to"""
    t = t.strip()
    m = re.fullmatch(r"(?P<v>\S+vāre)(?: (?P<x>\S+))?", t)
    if m and low(m["v"]) in VARE:
        if not m["x"]:
            return in_vara(m["v"])
        x = MODE[m["x"]].lower() if m["x"] in MODE else cond_word(m["x"])
        return f"{x} {in_vara(m['v'])}"
    if t == "paṭiccavāragaṇanā":
        return f"{GANANA} {in_vara('paṭiccavāre')}"
    m = re.fullmatch(r"anulome (?P<x>\S+)", t)
    if m:
        return f"{cond_word(m['x'])} trong {low(MODE['anulomaṃ'])}"
    return cond_word(t)


NOTE_C = {
    "Paripuṇṇaṃ.": cap(PARIPUNNA) + ".",
    "Saṃkhittaṃ": A.SAMKHITTA[:-1], "saṃkhittaṃ": low(A.SAMKHITTA[:-1]), "saṃkhittaṃ.": low(A.SAMKHITTA),
    "Paṭiccattaṃ nāma sahajātattaṃ, sahajātattaṃ nāma paṭiccattaṃ.": NAMA.format(
        x=low(S.SECTION["Paṭiccavāro"]).replace("mục về ", ""), y=low(S.SECTION["Sahajātavāro"]).replace("mục về ", ""))[1:-1],
    "Paccayattaṃ nāma nissayattaṃ, nissayattaṃ nāma paccayattaṃ.": NAMA.format(
        x=low(S.SECTION["Paccayavāro"]).replace("mục về ", ""), y=low(S.SECTION["Nissayavāro"]).replace("mục về ", ""))[1:-1],
    "Saṃsaṭṭhattaṃ nāma sampayuttattaṃ, sampayuttattaṃ nāma saṃsaṭṭhattaṃ.": NAMA.format(
        x=low(S.SECTION["Saṃsaṭṭhavāro"]).replace("mục về ", ""), y=low(S.SECTION["Sampayuttavāro"]).replace("mục về ", ""))[1:-1],
    "Vipākaṃ ṭhapetvā sabbattha vitthāretabbaṃ.":
        f"Ngoại trừ {S.cond_name('vipāka')}, {A.SABBATTHA_EKAM.split(' đều')[0]} đều nên được trình bày chi tiết.",
    "Na jhāne idaṃ nānākaraṇaṃ.": f"Ở {S.cond_neg_name('jhāna')}, đây là {NANAKARANA}.",
    "Namagge idaṃ nānākaraṇaṃ.": f"Ở {S.cond_neg_name('magga')}, đây là {NANAKARANA}.",
    "adhipati paṭisandhikkhaṇe natthi.": f"{S.PATISANDHI} không có {S.cond_name('adhipati')}.",
    "abyākataṃ paripuṇṇaṃ kātabbaṃ": f"{S.CAT_NOUN.format(a=S.CAT['abyākata'])} {KATABBA} cho {PARIPUNNA}",
    "napacchājātapaccayampi naāsevanapaccayampi paripuṇṇaṃ, sattarasa.":
        f"Cả {S.cond_neg_name('pacchājāta')} lẫn {S.cond_neg_name('āsevana')} đều {PARIPUNNA}, mười bảy.",
    "Hetumūlakaṃ vitthāretabbaṃ.": f"{cap(A.chain_from('hetu'))} nên được trình bày chi tiết.",
    ("Saṃsaṭṭhavāre paccanīyavibhaṅge nakamme ca navipāke ca paṭisandhi natthi; "
     "avasesesu sabbattha atthi."):
        (f"{cap(in_vara('saṃsaṭṭhavāre'))}, trong {low(S.SECTION['Vibhaṅgavāro'])} của {low(MODE['paccanīyaṃ'])}, "
         f"ở {case_loc('nakamme')} và {case_loc('navipāke').replace('trường hợp ', '')} không có {PATISANDHI_N}; "
         f"ở {AVASESA.replace('những phần', 'những trường hợp')}, {A.SABBATTHA_EKAM.split(' đều')[0]} đều có."),
    "Navippayutte paṭisandhi natthi.": f"Ở {case_loc('navippayutte')} không có {PATISANDHI_N}.",
    "Naadhipatimūlakaṃ nahetumhi ṭhitena nahetumūlakasadisaṃ kātabbaṃ.":
        (f"{cap(A.chain_from('adhipati', True))}, khi xuất phát từ {S.cond_neg_name('hetu')}, {KATABBA} giống như "
         f"{A.chain_from('hetu', True)}."),
    "Sabbāni padāni vitthāretabbāni, imāni alikhitesu padesu tīṇi pañhā.":
        f"Tất cả các {PADA} nên được trình bày chi tiết, ở những {PADA} không được ghi ra này có ba {A.PANHA}.",
    ("Napurejātamūlake nahetuyā ṭhitena āsevane ca magge ca eko pañho kātabbo, avasesāni "
     "nahetupaccayasadisāni."):
        (f"Trong {A.chain_from('purejāta', True)}, khi xuất phát từ {S.cond_neg_name('hetu')}, ở "
         f"{case_loc('āsevane')} và {case_loc('magge')}, một {A.PANHA} {KATABBA}, {AVASESA} giống như "
         f"{S.cond_neg_name('hetu')}."),
    "Napacchājātapaccayā paripuṇṇaṃ naadhipatipaccayasadisaṃ.":
        f"{cap(S.cond_neg_name('pacchājāta'))} {PARIPUNNA}, giống như {S.cond_neg_name('adhipati')}.",
    "Avasesāni padāni etenupāyena vitthāretabbāni.": f"Những {PADA} còn lại nên được trình bày chi tiết theo cách này.",
    "Navipākamūlake idaṃ nānākaraṇaṃ, avasesāni yathā nahetumūlakaṃ.":
        (f"Trong {A.chain_from('vipāka', True)}, đây là {NANAKARANA}, {AVASESA} thì như "
         f"{A.chain_from('hetu', True)}."),
    "imāni tīṇi mūlāni ekasadisāni": "ba điểm khởi đầu này đều giống nhau",   # mūla (A «điểm khởi đầu của chuỗi»)
}


def note_inner(t):
    if t in NOTE_C:
        return NOTE_C[t]
    try:
        return _note_inner_A(t)
    except ValueError:
        pass
    if ". " in t:
        return " ".join(note_inner(x) for x in re.split(r"(?<=\.) ", t))
    dot = "." if t.endswith(".") else ""
    core = t[:-1] if dot else t
    m = re.fullmatch(r"sabbattha (?P<n>\S+)", core)                  # (sabbattha satta) (A «ở mọi chỗ đều có một»)
    if m and m["n"] in S.NUMW:
        return A.SABBATTHA_EKAM.replace("một", S.NUMW[m["n"]]) + dot
    m = re.fullmatch(r"(?:(?P<s>.+?) )?[Yy]athā (?P<x>.+?),? evaṃ (?P<v>\S+)", core)
    if m and m["v"] in VERB_EVAM:
        s = subj_list(m["s"]) if m["s"] else ""
        s = low(s) + " " if s else ""
        return YATHA_FULL.format(x=obj_phrase(m["x"]), s=s, v=VERB_EVAM[m["v"]]) + dot
    m = re.fullmatch(r"(?P<s>\S+) yathā (?P<x>\S+)", core)            # Nissayapaccayā yathā sahajātapaccayā.
    if m:
        return A.YATHA_THI.format(s=subj_list(m["s"]), x=obj_phrase(m["x"]))[:-1] + dot
    if "sadisaṃ, " in core:                                           # two «… sadisaṃ» clauses
        return ", ".join(note_inner(x) for x in core.split(", ")) + dot
    m = re.fullmatch(r"(?P<s>.+?) (?P<y>\S+?)sadis(?:aṃ|āni)(?P<k> kātabbaṃ)?", core)
    if m:
        s = subj_list(m["s"])
        verb = f" {KATABBA}" if m["k"] else ""
        return f"{s}{verb} giống như {cond_word(m['y'])}" + dot
    raise ValueError(f"unknown note: {t!r}")


A.note_inner = note_inner

# ================================================================ fallback sentence parser (abbreviated frames)
ABL = rf"(?:na|no)?(?:{S.STEMS_RE})paccayā"
NOMV = (rf"(?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) (?P<c>{ABL}(?: {ABL})*)"
        r"(?:(?P<sep> – |, )(?P<d>.+))?")
FULL_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca " + NOMV)
NOMV_RE = re.compile(NOMV)
HALF_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā)")
ACC_RE = re.compile(r"(?P<a>.+?) dhammaṃ(?: paṭicca)?")
NOM_RE = re.compile(r"(?P<b>.+?) (?:dhammo|dhammā)")
CHAIN_RE = re.compile(rf"{ABL}(?: {ABL})*")
CASES = "{n} trường hợp"                                             # «… tīṇi» / «… ekaṃ» (A TINI «ba trường hợp»)
assert CASES.format(n=S.NUMW["tīṇi"]) == A.TINI


def _acc(a):
    return A._cats(low(a), S.ACC)


def _nom(b):
    return A._cats(low(b), S.NOM)


def piece(p):
    """one piece of an abbreviated sentence (between …pe… / …)"""
    p = p.strip()
    lp = low(p)
    m = FULL_RE.fullmatch(lp)
    if m:
        out = S.FRAME.format(a=_acc(m["a"]), b=_nom(m["b"]), c=A.cond_chain(m["c"]))
        return out + (m["sep"] + A.distribution(m["d"]) if m["d"] else "")
    m = HALF_RE.fullmatch(lp)
    if m:
        return S.FRAME.split(" sinh khởi ")[0].format(a=_acc(m["a"]), b=_nom(m["b"]))
    m = ACC_RE.fullmatch(lp)
    if m:
        try:
            return cap(rel(_acc(m["a"])))
        except ValueError:
            pass
    m = NOMV_RE.fullmatch(lp)
    if m:
        try:
            out = f"{_nom(m['b'])} {S.UPPAJJATI} {A.cond_chain(m['c'])}"
            return out + (m["sep"] + A.distribution(m["d"]) if m["d"] else "")
        except ValueError:
            pass
    m = NOM_RE.fullmatch(lp)
    if m:
        try:
            return _nom(m["b"])
        except ValueError:
            pass
    if CHAIN_RE.fullmatch(lp):
        return A.cond_chain(lp)
    if lp in S.NUMW:
        return CASES.format(n=S.NUMW[lp])
    return A.distribution(lp)


def fallback_core(core):
    """core = sentence without its final full stop"""
    m = re.fullmatch(r"(?P<h>.*\S) (?P<n>\([^()]*\))", core)        # a note at the end of the sentence
    if m and not core.startswith("("):
        return fallback_core(m["h"]) + " " + A.note(m["n"])
    trail = core.endswith("…")
    merged, start = [], 0
    for mm in re.finditer(r"…(?:pe…)?\s*", core):                     # «bāhiraṃ… āhārasamuṭṭhānaṃ… …» stays one piece
        before = core[start:mm.start()].split()
        if mm.group(0).startswith("…pe…") or not before or before[-1] not in A.MOD:
            merged.append(core[start:mm.start()])
            start = mm.end()
    merged.append(core[start:])
    merged = [x for x in merged if x.strip()]
    outs = [piece(x) for x in merged]
    outs = [cap(outs[0])] + [low(o) if o[:1].isupper() and not o.startswith(tuple("(")) else o for o in outs[1:]]
    return "… ".join(outs) + ("…" if trail else "")


def body_sentence(s):
    try:
        return _body_sentence_A(s)
    except (ValueError, KeyError):
        pass
    s = s.strip()
    dot = s.endswith(".")
    out = fallback_core(s[:-1] if dot else s)
    return out if (out.endswith("…") or not dot) else out + "."


_body_sentence_A = A.body_sentence
A.body_sentence = body_sentence

# ================================================================ count lines and exact lines
VARE_MODE_RE = re.compile(r"(?P<v>\S+vāre) (?P<m>anulomaṃ|paccanīyaṃ|anulomapaccanīyaṃ|paccanīyānulomaṃ)\.")
EXACT = {"Anulomapaccanīyaṃ.": MODE["anulomapaccanīyaṃ"] + "."}
for _v in VARA:
    EXACT[f"{_v}."] = S.SECTION[_v] + "."


def count_line(t):
    try:
        out = A.translate_count_line(t)
    except ValueError:
        sents = A.split_sents(A.normalize(t).strip())
        if len(sents) < 2:
            raise
        out = " ".join(translate_plain(x) for x in sents)
    return re.sub(r"(?<=\.\) )([a-zđ])", lambda m: m[1].upper(), out) if re.search(r"\.\) [A-ZĀĪŪ]", t) else out


def translate_plain(nt):
    if nt in EXACT:
        return EXACT[nt]
    m = VARE_MODE_RE.fullmatch(nt)
    if m and low(m["v"]) in VARE:
        return f"{MODE[m['m']]} {in_vara(m['v'])}."
    if nt in A.EXACT or nt in S.EXACT_1_00 or re.fullmatch(r"\S+mūlakaṃ\.|Gaṇanā \S+mūlakā\.", nt):
        return A.translate_text(nt)
    if nt.startswith("(") and nt.endswith((")", ").")):
        return A.translate_body_line(nt)
    return count_line(nt)


def translate_text(t, name):
    nt = A.normalize(normalize(t))
    pt = to_paticca(nt, name)
    if "dhammaṃ" in pt and re.search(r"\S+ dhammaṃ", pt) and not re.match(r"\(", pt):
        with vara(name):
            return A.translate_body_line(pt)
    if re.search(rf"\b(?:{'|'.join(x[1] for x in S.SENSE)}) paṭicca", pt) and name != "Paṭiccavāro":
        with vara(name):
            return A.translate_body_line(pt)
    return translate_plain(nt)


HEAD_ADI = {"Atthipaccayādi": S.ADI.format(x=cap(S.cond_name("atthi")))}


def translate_heading(t):
    inner = t[1:-1] if t.startswith("*") and t.endswith("*") else None
    if inner in HEAD_ADI:
        return "*" + HEAD_ADI[inner] + "*"
    return A.translate_heading(t)


def build(lines, debug=False):
    out, name, errs = [], "Paṭiccavāro", []
    for i, line in enumerate(lines, 1):
        if not line.strip():
            out.append("")
            continue
        m = S.LINE_RE.match(line)
        h, t, sid = m["h"] or "", m["t"], m["id"] or ""
        try:
            if h:
                hm = re.fullmatch(r"\*(?P<v>\S+vāro)\*", t)
                if hm and hm["v"] in VARA:
                    name = hm["v"]
                out.append(h + translate_heading(t) + sid)
            else:
                out.append(translate_text(t, name) + sid)
        except (ValueError, KeyError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:200]}"))
            out.append("ERR")
    return out, errs


# ================================================================ cross-book asserts (strings new in this part)
CROSS_BOOK = [("Thức qua mắt", 1), ("thức qua tai", 1), ("thức qua mũi", 1), ("thức qua lưỡi", 1),
              ("thức qua thân", 1), ("hòa lẫn với tâm", 1), ("gắn liền với", 1),
              ("làm điều kiện", 2), ("Ngoại trừ", 6), ("sự khác biệt", 6), ("còn lại", 6)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"part-C cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    debug = "--debug" in sys.argv
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    out_lines, errs = build(pali, debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        return
    S.check_cross_book()
    A.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    probs = S.check_lines(pali, text, "1-01-C")
    for p in probs[:80]:
        print("PROBLEM", p)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments")
    print("line checks:", "OK" if not probs else f"{len(probs)} problems")
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
