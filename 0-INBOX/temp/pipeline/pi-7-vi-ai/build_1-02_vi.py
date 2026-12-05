# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 1-02-vedanattika (Bộ ba về cảm giác).

Every repeated frame is imported from the frame setters (in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   Sahajāta- … Sampayuttavāra relation words, fallback parser, notes (extends A)
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose words,
                               ghaṭanā / pañhā counts, headings
What is new here: the members of the vedanā triplet (pi-1 matrix ^1-M1-2) and the phrases built on them, plus a
few notes and prose clauses this chapter has and 1-01 has not (all listed in notes-1-02.md).

Paṭiccavāra part: each vedanā member («sukhāya vedanāya sampayuttaṃ» …) is first replaced by one internal token
(«vedsukhaṃ» …) registered as a category in A's / the sample's tables, so A's and C's parsers run unchanged.
Pañhāvāra part: the vedanā phrases are added to B's LEX (nominative / dative) and to a clause layer for the
object / predominance / strong-support explanations, built from B's strings (VERBS, ACC, DANA, SEE_ANICCA …).

    python -I -X utf8 -B build_1-02_vi.py          writes AI_translation\\vietnamese\\…zeroshot…\\1-02-vedanattika.md
    python -I -X utf8 -B build_1-02_vi.py --debug  lists lines no rule covers (writes nothing)
Importing writes nothing.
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
A = importlib.import_module("build_1-01A_vi")   # family A
C = importlib.import_module("build_1-01C_vi")   # family C (extends A in memory)
B = importlib.import_module("build_1-01B_vi")   # family B
assert B.A is A
cap, low, join_and = S.cap, S.low, S.join_and

PALI = S.PALI_DIR / "1-02-vedanattika.md"
OUT = S.OUT_DIR / "1-02-vedanattika.md"

# ================================================================ the vedanā triplet (pi-1 matrix ^1-M1-2)
VED = [("adukkhamasukh", "gắn liền với cảm giác không khó chịu cũng không dễ chịu"),   # (c) pi-1
       ("dukkh", "gắn liền với cảm giác khó chịu"),                                    # (b) pi-1
       ("sukh", "gắn liền với cảm giác dễ chịu")]                                      # (a) pi-1
VED_VI = dict(VED)
K = S.KHANDHA
SUKHA_SAHAGATA = "có sự dễ chịu đi kèm"          # sukhasahagata (with kāyaviññāṇa; pi-1 ^1-443)
DUKKHA_SAHAGATA = "có sự khó chịu đi kèm"        # dukkhasahagata (pi-1 ^1-556, ^1-1388)
KAYAVINNANA = C.VINNANA.format(s="thân")          # kāyaviññāṇa «thức qua thân» (pi-1, = C)
KV = {"sukh": f"{KAYAVINNANA} {SUKHA_SAHAGATA}",  # sukhasahagataṃ kāyaviññāṇaṃ (pi-1 «thức qua thân … có sự dễ chịu đi kèm»)
      "dukkh": f"{KAYAVINNANA} {DUKKHA_SAHAGATA}"}
SAHAGATA_KV = "{s}, có thức qua thân đi kèm"      # Xsahagataṃ kāyaviññāṇasahagataṃ (cf. A «có năm loại thức đi kèm»)
CATUVINNANA = "có bốn loại thức đi kèm"           # catuviññāṇasahagataṃ (= A pañcaviññāṇasahagataṃ, «bốn»)
AHETUKA = "không có gốc rễ, {c}"                  # ahetukaṃ + member (= sample «không có gốc rễ, …»)
VIPAKA_AND = "là quả của nghiệp và {c}"           # vipāko / vipākānaṃ + member
INSTR = "bằng tâm {c}"                            # <member>ena cittena
ARIYA = "các bậc thánh"                           # ariyā (core term ariya «bậc thánh», pi-2 «Các bậc thánh»)
CUTICITTA = "tâm lúc chết"                        # cuticitta (pi-5 cutikāle «lúc chết»)
UPAPATTICITTA = "tâm tái sinh"                    # upapatticitta (pi-6 «tâm tái sinh»)
VIPAKA_MD = "yếu tố ý là quả của nghiệp"          # vipākamanodhātu (pi-1 «Yếu tố ý là quả của nghiệp …»)
VIPAKA_MVD = "yếu tố ý thức là quả của nghiệp"    # vipākamanoviññāṇadhātu (pi-1)
KIRIYA_MVD = "yếu tố ý thức mang tính chức năng"  # kiriyamanoviññāṇadhātu (pi-1 «Yếu tố ý thức mang tính chức năng»)
KUSALAKUSALA = "hiện tượng thiện và bất thiện"    # kusalākusalaṃ (sample «nghiệp thiện và bất thiện»)
INCL = f"kể cả {C.PATISANDHI_N}"                  # paṭisandhikaṃ «kể cả sự kết nối tái sinh»
KUSALATTIKA = low(S.TIKA_NAME.format(x=S.TIKA_X["Kusala"]))   # bộ ba về thiện
GANANA = {"paccaya": "cách đếm các điều kiện", "paccanīya": "cách đếm theo chiều nghịch",
          "anulomapaccanīya": "cách đếm theo chiều thuận rồi nghịch",
          "paccanīyānuloma": "cách đếm theo chiều nghịch rồi thuận"}   # = A «Cách đếm theo chiều thuận rồi nghịch.»
SAJJHAYA = " theo lối tụng đọc"                   # sajjhāyamaggena (= sample vācanāmaggena «theo lối tụng đọc»)
ASAMMUYHA = "mà không nhầm lẫn"                   # asammuyhantena (sample)

# ================================================================ Paṭiccavāra part: tokens in A's / the sample's tables
TOK_RE = re.compile(r"(?<![^\s(–,;…])(?P<k>[Aa]dukkhamasukh|[Dd]ukkh|[Ss]ukh)āya vedanāya sampayutt(?P<e>aṃ|o|ā|e)"
                    r"(?=[\s,.;…)]|$)")


def tokenize(t):
    def rep(m):
        tok = "ved" + low(m["k"]) + m["e"]
        return cap(tok) if m["k"][0].isupper() else tok
    return TOK_RE.sub(rep, t)


for _st, _vi in VED:
    _key = "ved" + _st
    S.CAT[_key] = _vi                                  # «hiện tượng gắn liền với cảm giác …» (S.CAT_NOUN)
    S.ACC[_key + "aṃ"] = _key
    S.NOM[_key + "o"] = _key
    A.X_ADJ[_key + "aṃ"] = _vi                         # «một khối gắn liền với cảm giác …»
    A.X_ADJ[_key + "e"] = _vi                          # «các khối gắn liền với cảm giác …»
    A.X_ADJ["ahetukaṃ " + _key + "aṃ"] = AHETUKA.format(c=_vi)
    A.Y_NP[_key + "ā cetanā"] = A.CETANA.format(a=_vi)  # «chủ ý gắn liền với cảm giác …»
A.X_ADJ["sukhasahagataṃ kāyaviññāṇasahagataṃ"] = SAHAGATA_KV.format(s=SUKHA_SAHAGATA)
A.X_ADJ["dukkhasahagataṃ kāyaviññāṇasahagataṃ"] = SAHAGATA_KV.format(s=DUKKHA_SAHAGATA)
A.X_ADJ["catuviññāṇasahagataṃ"] = CATUVINNANA

# notes of the Paṭiccavāra (through C.note_inner, which A.note uses)
C.NOTE_C.update({
    "adhipatiyā paṭisandhi natthi": f"ở {C.case_loc('adhipatiyā')} không có {C.PATISANDHI_N}",
    "nādhipati paripuṇṇaṃ paṭisandhikaṃ": f"{S.cond_neg_name('adhipati')} {C.PARIPUNNA}, {INCL}",
    "napacchājātampi naāsevanampi paripuṇṇaṃ paṭisandhikaṃ":
        f"cả {S.cond_neg_name('pacchājāta')} lẫn {S.cond_neg_name('āsevana')} đều {C.PARIPUNNA}, {INCL}",
    "Yathā kusalattikassa paccayagaṇanā, evaṃ vitthāretabbā":
        f"Như {GANANA['paccaya']} của {KUSALATTIKA}, nên được trình bày chi tiết như vậy",
    "Yathā kusalattikaṃ, evaṃ gaṇetabbaṃ.": f"Như {KUSALATTIKA}, {C.VERB_EVAM['gaṇetabbaṃ']}.",
    # Pañhāvāra notes (B.note_b hands «…sadisaṃ» to A.note)
    "aññamaññampi nissayampi sahajātapaccayasadisaṃ":
        f"cả {S.cond_name('aññamañña')} lẫn {S.cond_name('nissaya')} đều giống như {S.cond_name('sahajāta')}",
    "anantarasadisaṃ": f"giống như {S.cond_name('anantara')}",
})
A.EXACT["Paccanīyagaṇanā."] = cap(GANANA["paccanīya"]) + "."

_cond_chain_A = A.cond_chain


def cond_chain(text):
    """A.cond_chain + a note inside the chain («adhipatipaccayā (adhipatiyā paṭisandhi natthi)…»)"""
    m = re.fullmatch(r"(?P<a>.*?)\s*(?P<n>\([^()]*\))(?P<b>.*)", text.strip())
    if not m:
        return _cond_chain_A(text)
    out = (_cond_chain_A(m["a"]) + " " if m["a"].strip() else "") + A.note(m["n"])
    b = m["b"]
    if b.startswith("…"):
        out += "…"
        b = b[1:]
    b = b.strip()
    return out + (" " + cond_chain(b) if b else "")


A.cond_chain = cond_chain
HEAD_ADI = {f"{cap(k)}paccayādi": S.ADI.format(x=cap(S.cond_name(k))) for k in S.COND}   # = C «Atthipaccayādi»


def heading_paticca(t):
    inner = t[1:-1] if t.startswith("*") and t.endswith("*") else None
    if inner in HEAD_ADI:
        return "*" + HEAD_ADI[inner] + "*"
    return C.translate_heading(t)


# ================================================================ Pañhāvāra part: B's LEX extended
def nom(k, v, sg=False):
    B.LEX[k] = ("NOM", v, sg)


def dat(k, v):
    B.LEX[k] = ("DAT", v)


for _st, _cv in VED:
    _p = f"{_st}āya vedanāya sampayutt"
    nom(_p + "o dhammo", S.CAT_NOUN.format(a=_cv), True)
    dat(_p + "assa dhammassa", S.CAT_NOUN.format(a=_cv))
    nom(_p + "ā hetū", f"các gốc rễ {_cv}")
    nom(_p + "ā khandhā", f"các {K} {_cv}")
    nom("purimā purimā " + _p + "ā khandhā", f"các {K} {_cv} trước, trước nữa")
    dat("pacchimānaṃ pacchimānaṃ " + _p + "akānaṃ khandhānaṃ", f"các {K} {_cv} sau, sau nữa")
    dat(_p + "akānaṃ khandhānaṃ", f"các {K} {_cv}")
    dat("vipākānaṃ " + _p + "akānaṃ khandhānaṃ", f"các {K} {VIPAKA_AND.format(c=_cv)}")
    nom(_p + "ādhipati", f"yếu tố chủ đạo {_cv}", True)
    nom(_p + "ā cetanā", A.CETANA.format(a=_cv), True)
    nom(_p + "o eko khandho", f"một {K} {_cv}", True)
    nom("vipāko " + _p + "o eko khandho", f"một {K} {VIPAKA_AND.format(c=_cv)}", True)
    nom(_p + "aṃ anulomaṃ", f"{B.ANULOMA} {_cv}", True)
    dat(_p + "assa gotrabhussa", f"{B.GOTRABHU} {_cv}")
    dat(_p + "āya phalasamāpattiyā", f"{B.PHALASAMAPATTI} {_cv}")
    dat(_p + "assa vuṭṭhānassa", f"{B.VUTTHANA} {_cv}")
    nom(_p + "aṃ cuticittaṃ", f"{CUTICITTA} {_cv}", True)
    dat(_p + "assa upapatticittassa", f"{UPAPATTICITTA} {_cv}")
    nom(_p + "aṃ bhavaṅgaṃ", f"{B.BHAVANGA} {_cv}", True)
    dat(_p + "assa bhavaṅgassa", f"{B.BHAVANGA} {_cv}")
    nom(_p + "ā vipākamanoviññāṇadhātu", f"{VIPAKA_MVD} và {_cv}", True)
    dat(_p + "āya vipākamanoviññāṇadhātuyā", f"{VIPAKA_MVD} và {_cv}")
    nom(_p + "aṃ kusalākusalaṃ", f"{KUSALAKUSALA} {_cv}", True)
    nom(_p + "ā saddhā", f"{B.QUALITIES['saddh']} {_cv}", True)
    dat(_p + "āya saddhāya", f"{B.QUALITIES['saddh']} {_cv}")
for _s in ("sukh", "dukkh"):
    nom(f"{_s}asahagataṃ kāyaviññāṇaṃ", KV[_s], True)
    dat(f"{_s}asahagatassa kāyaviññāṇassa", KV[_s])
nom("vipākamanodhātu", VIPAKA_MD, True)
dat("vipākamanodhātuyā", VIPAKA_MD)
dat("kiriyamanoviññāṇadhātuyā", KIRIYA_MVD)
nom("phalaṃ", B.PHALA, True)
nom("nirodhā vuṭṭhahantassa nevasaññānāsaññāyatanaṃ", f"{dict(B.ARUPA)['nevasaññānāsaññāyatana']} {B.NIRODHA_VUTTHA}",
    True)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
B.VARIANT_KIND.update({"pharusaṃ bhaṇati, samphaṃ palapati": S.VAR, "gahetabbaṃ": S.VAR})
B.SEG_FORMS["sahajātaṃ"] = ["sahajāta"]                  # ^7-U245 «Adhipati-sahajātaṃ-aññamañña»
B.SEG_KEYS[:] = sorted(B.SEG_FORMS, key=len, reverse=True)

# ---------------------------------------------------------------- notes of the Pañhāvāra
NOTE_V = {
    "(Dukkhāya vedanāya sampayuttapaṭisandhi na labbhati.)":
        f"(Không thể có {C.PATISANDHI_N} {VED_VI['dukkh']}.)",
    "(saddhāpañcamakesu \"mānaṃ jappeti, diṭṭhiṃ gaṇhātī\"ti kātabbaṃ, avasesesu na kātabbaṃ)":
        (f"(ở năm mục khởi đầu bằng {B.QUALITIES['saddh']}, nên đưa vào “{B.VERBS['mānaṃ jappeti']}, "
         f"{B.VERBS['diṭṭhiṃ gaṇhāti']}”, ở những mục còn lại thì không đưa vào)"),
}


def note_v(n):
    return NOTE_V[n] if n in NOTE_V else B.note_b(n)


# ---------------------------------------------------------------- prose clauses (built from B's strings)
def V(n):
    return rf"(?P<{n}>adukkhamasukh|dukkh|sukh)āya vedanāya sampayutt"


def instr(st):
    return INSTR.format(c=VED_VI[st])


NOMN = {"rāgo": B.KILESA_W["rāg"], "khandhā": f"các {K}"}
NOMY_V = dict(B.NOMY, doso=B.KILESA_W["dos"], moho=B.KILESA_W["moh"])
VERBS_V = dict(B.VERBS, **{"assādeti abhinandati": "thỏa thích, vui thích"})   # B «thỏa thích, vui thích với …»
VUTTHAHITVA = [x[1] for x in B.ADV_PREFIX if x[0] in ("jhānā vuṭṭhahitvā", "maggā vuṭṭhahitvā")]
PHALA_VUTTHAHITVA = VUTTHAHITVA[1].replace("con đường", B.PHALA)       # phalā vuṭṭhahitvā «sau khi xuất khỏi thành quả»
PARIHINA = B.CLAUSE["jhāne parihīne vippaṭisārissa domanassaṃ uppajjati"]   # khi tầng thiền đã suy thoái, nỗi buồn …
DOMANASSA = PARIHINA.split(", ", 1)[1]                                      # nỗi buồn sinh khởi nơi người ân hận
OBJECT = "sinh khởi khi lấy {x} làm đối tượng"          # = B «{y} sinh khởi khi lấy {x} làm đối tượng»
GARU = "sinh khởi khi lấy điều ấy làm điều trân trọng"   # = B «taṃ garuṃ katvā X uppajjati»


def acc1(p):
    p = p.strip()
    if "§ " in p:
        return ", ".join(acc1(x) for x in p.split("§ "))
    m = re.fullmatch(rf"{V('a')}e khandhe", p)
    if m:
        return f"các {K} {VED_VI[m['a']]}"
    m = re.fullmatch(rf"{V('a')}e pahīne kilese", p)
    if m:
        return B.ACC["pahīne kilese"].replace("các phiền não", f"các phiền não {VED_VI[m['a']]}")
    m = re.fullmatch(rf"{V('a')}aṃ (?P<n>\S+)", p)
    if m:
        return f"{B.ACC[m['n']]} {VED_VI[m['a']]}"
    m = re.fullmatch(r"(?P<s>sukh|dukkh)asahagataṃ kāyaviññāṇaṃ", p)
    if m:
        return KV[m["s"]]
    return B.ACC[p]


def acc_v(x):
    return "… ".join(acc1(p) for p in re.split(r"…(?:pe…)?\s*", x))


def nom_v(y):
    m = re.fullmatch(rf"{V('a')}(?:o|ā) (?P<n>.+)", y)
    if m:
        return f"{NOMN[m['n']]} {VED_VI[m['a']]}"
    return NOMY_V[y]


CLAUSE_V = [(re.compile(rx), fn) for rx, fn in [
    (rf"{V('a')}ena cittena paccavekkhati", lambda m: f"quán xét {instr(m['a'])}"),
    (rf"{V('a')}ena cittena taṃ garuṃ katvā paccavekkhati",
     lambda m: f"lấy điều ấy làm điều trân trọng mà quán xét {instr(m['a'])}"),
    (rf"(?P<x>.+?) {V('a')}ena cittena aniccato dukkhato anattato vipassati",
     lambda m: f"{instr(m['a'])}, {B.SEE_ANICCA.format(x=acc_v(m['x']))}"),
    (rf"(?P<x>.+?) {V('a')}ena cittena garuṃ katvā assādeti abhinandati",
     lambda m: f"{instr(m['a'])}, lấy {acc_v(m['x'])} làm điều trân trọng mà {VERBS_V['assādeti abhinandati']}"),
    (rf"ariyā {V('a')}ena cittena (?P<r>.+)", lambda m: f"{ARIYA}, {instr(m['a'])}, {clause_v(m['r'])}"),
    (rf"{V('a')}ena cittena (?P<r>.+)", lambda m: f"{instr(m['a'])}, {clause_v(m['r'])}"),
    (r"dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā (?P<r>.+)", lambda m: f"{B.DANA}, {clause_v(m['r'])}"),
    (rf"{V('a')}ā jhānā vuṭṭhahitvā§ maggā vuṭṭhahitvā§ phalā vuṭṭhahitvā (?P<r>.+)",
     lambda m: (f"{VUTTHAHITVA[0]} {VED_VI[m['a']]}, {VUTTHAHITVA[1]}, {PHALA_VUTTHAHITVA}, "
                f"{clause_v(m['r'])}")),
    (r"taṃ garuṃ katvā (?P<y>.+) uppajjati", lambda m: f"{nom_v(m['y'])} {GARU}"),
    (r"(?P<x>.+?) ārabbha (?P<y>.+) uppajj(?:ati|anti)",
     lambda m: f"{nom_v(m['y'])} {OBJECT.format(x=acc_v(m['x']))}"),
    (rf"{V('a')}e jhāne parihīne vippaṭisārissa domanassaṃ uppajjati",
     lambda m: PARIHINA.replace("khi tầng thiền", f"khi tầng thiền {VED_VI[m['a']]}", 1)),
    (r"vippaṭisārissa domanassaṃ uppajjati", lambda m: DOMANASSA),
    (rf"cetopariyañāṇena {V('a')}acittasamaṅgissa cittaṃ jān(?:āti|anti)",
     lambda m: f"bằng {B.CETOPARIYA}, biết tâm của {B.SAMANGI.format(a=VED_VI[m['a']])}"),
    (r"(?P<x>.+?) upanissāya (?P<r>.+)", lambda m: f"nương tựa vào {acc_v(m['x'])}, {clause_v(m['r'])}"),
    (r"(?P<x>.+?) paccavekkhanti", lambda m: f"quán xét {acc_v(m['x'])}"),
    (r"(?P<x>.+?) jānanti", lambda m: f"biết {acc_v(m['x'])}"),
    (rf"{V('a')}aṃ jhānaṃ uppādeti", lambda m: f"{VERBS_V['jhānaṃ uppādeti']} {VED_VI[m['a']]}"),
    (r"(?P<y>\S+) uppajjati", lambda m: f"{NOMY_V[m['y']]} {S.UPPAJJATI}"),
]]
PROTECT = [("dānaṃ datvā, sīlaṃ samādiyitvā, uposathakammaṃ katvā", "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā"),
           ("jhānā vuṭṭhahitvā, maggā vuṭṭhahitvā, phalā vuṭṭhahitvā",
            "jhānā vuṭṭhahitvā§ maggā vuṭṭhahitvā§ phalā vuṭṭhahitvā"),
           ("mohaṃ, dukkhasahagataṃ kāyaviññāṇaṃ", "mohaṃ§ dukkhasahagataṃ kāyaviññāṇaṃ")]


def clause_v(c):
    c = c.strip()
    m = re.fullmatch(r"(?P<c>.+?) (?P<n>\((?:[^(){}]|\{[^}]*\})*\))", c)
    if m:
        return clause_v(m["c"]) + " " + note_v(m["n"])
    m = re.fullmatch(r"(?P<c>.+?) (?P<v>\{[^}]*\})", c)
    if m:
        return clause_v(m["c"]) + " " + B.variant_b(m["v"])
    if c in VERBS_V:
        return VERBS_V[c]
    for rx, fn in CLAUSE_V:
        m = rx.fullmatch(c)
        if m:
            try:
                return fn(m)
            except (KeyError, ValueError):
                pass
    try:
        return B.gives(c)
    except ValueError:
        pass
    for m in re.finditer(r"…(?:pe…)? ", c):           # two clauses cut by an ellipsis
        try:
            return clause_v(c[:m.start()]) + "… " + clause_v(c[m.end():])
        except (KeyError, ValueError):
            continue
    raise ValueError(f"unknown clause: {c!r}")


def split_top(t):
    """split on ', ' / '; ' outside (…) and {…}; returns [clause, sep, clause, …]"""
    out, depth, start, i = [], 0, 0, 0
    while i < len(t):
        ch = t[i]
        if ch in "({":
            depth += 1
        elif ch in ")}":
            depth -= 1
        elif depth == 0 and t.startswith((", ", "; "), i):
            out += [t[start:i], t[i:i + 2]]
            start = i + 2
            i += 2
            continue
        i += 1
    return out + [t[start:]]


def prose_v(t):
    for a, b in PROTECT:
        t = t.replace(a, b)
    parts = split_top(t)
    out, i = [], 0
    while i < len(parts):
        p = parts[i]
        if p in (", ", "; "):
            out.append(p)
            i += 1
            continue
        try:
            out.append(clause_v(p))
            i += 1
            continue
        except (KeyError, ValueError) as e:
            err = e
        for j in range(i + 2, len(parts), 2):            # a pañhā frame with commas inside
            try:
                out.append(B.gives("".join(parts[i:j + 1])))
                i = j + 1
                break
            except ValueError:
                continue
        else:
            raise err
    return "".join(out)


def gives_nocond(t):
    """«S O…» with the condition phrase left out by the source («Dve khandhā ekassa khandhassa…pe…»)"""
    toks = B.scan(t)
    if any(x[0] == "COND" for x in toks) or not any(x[0] in ("DAT", "DYN") for x in toks):
        raise ValueError(f"not a frame without condition: {t!r}")
    out, last_sg = [], False
    for x in toks:
        if x[0] == "SEP":
            out.append("…" if x[1].startswith("…") else x[1])
        elif x[0] == "NOM":
            out.append(x[1])
            last_sg = x[2]
        elif x[0] == "DAT":
            out.append(B.CHO.format(o=x[1]))
        elif x[0] == "DYN":
            out.append(B.CHO.format(o=B.SAMP_K.format(k=K, p="nó" if last_sg else "chúng")))
        elif x[0] == "PRE":
            out.append(x[1])
        else:
            raise ValueError(x[0])
    return re.sub(r" {2,}", " ", "".join(out)).strip()


PIECE_V = {"paṭisandhikkhaṇe": S.PATISANDHI,
           "adukkhamasukhāya vedanāya": "với cảm giác không khó chịu cũng không dễ chịu"}   # ^7-3-60 (cut short)


def piece_v(t):
    t = low(t.strip())
    if t in PIECE_V:
        return PIECE_V[t]
    lab = B.labels(t)
    if lab is not None:
        return lab
    try:
        return B.gives(t)
    except ValueError:
        pass
    try:
        return gives_nocond(t)
    except (ValueError, KeyError):
        pass
    try:
        return prose_v(t)
    except (ValueError, KeyError):
        subs = [x for x in t.split("…pe…") if x.strip()]
        if len(subs) < 2:
            raise
    return "… ".join(piece_v(x) for x in subs)


VIB_SLIPS = [("upanissayapaccayena paccayo,… kammapaccayena", "upanissayapaccayena paccayo… kammapaccayena")]  # ^7-3-83


def vib_sentence_v(s):
    s = s.strip()
    if B.NOTE_TOK.fullmatch(s):
        return note_v(s)
    body, end = (s[:-1], ".") if s.endswith(".") else (s, "")
    tail = ""
    m = re.fullmatch(r"(?P<b>.*?)(?:…pe…|…)", body)
    if m:                                             # «…pe….» at the end = «…» (A)
        body, tail, end = m["b"], "…", ""
    if " – " in body:
        left, right = body.split(" – ", 1)
        out = cap(piece_v(left)) + " – " + piece_v(right)
    else:
        out = cap(piece_v(body))
    return out + tail + end


def vib_line_v(text):
    t = B.norm(text)
    for a, b in VIB_SLIPS:
        t = t.replace(a, b)
    return " ".join(vib_sentence_v(x) for x in B.split_sents(t.strip()))


# ---------------------------------------------------------------- Pañhāvāra counts and headings
PANHA = low(S.SECTION["Pañhāvāro"])
B.EXACT_B.update({
    "Pañhāvārassa anulomaṃ.": f"{S.PACCAYA_MODE['Anulomaṃ']} của {PANHA}.",          # = B «Chiều thuận rồi nghịch của …»
    "Paccanīyaṃ.": A.EXACT["Paccanīyaṃ."],
    "Anulomapaccanīyagaṇanā.": A.EXACT["Anulomapaccanīyagaṇanā."],
    "Paccanīyānulomaṃ.": A.EXACT["Paccanīyānulomaṃ."],
    "Vedanāttikaṃ niṭṭhitaṃ.": f"{S.TIKA_NAME.format(x=S.TIKA_X['Vedanā'])} {S.NITTHITA}.",   # 2-09 / B frame
    "(Atthipaccayā… natthipaccayā… vigatapaccayā… avigatapaccayā…pe….)":
        "(" + cap(A.cond_chain("Atthipaccayā… natthipaccayā… vigatapaccayā… avigatapaccayā…pe…")) + ")",
    ("(Yathā kusalattikassa paccanīyagaṇanā gaṇitā, evaṃ idampi asammuyhantena sabbaṃ mūlakaṃ gaṇetabbaṃ "
     "{gahetabbaṃ (syā.)}.)"):
        (f"(Như {GANANA['paccanīya']} của {KUSALATTIKA} đã được đếm, ở đây cũng vậy, nên đếm tất cả các chuỗi "
         f"{ASAMMUYHA} {B.variant_b('{gahetabbaṃ (syā.)}')}.)"),
    "(Yathā kusalattikassa anulomapaccanīyagaṇanā sajjhāyamaggena gaṇitā, evaṃ idampi gaṇetabbaṃ.)":
        f"(Như {GANANA['anulomapaccanīya']} của {KUSALATTIKA} đã được đếm{SAJJHAYA}, ở đây cũng nên đếm như vậy.)",
    "(Yathā kusalattikassa paccanīyānulomagaṇanā sajjhāyamaggena gaṇitā, evaṃ gaṇetabbaṃ.)":
        f"(Như {GANANA['paccanīyānuloma']} của {KUSALATTIKA} đã được đếm{SAJJHAYA}, {C.VERB_EVAM['gaṇetabbaṃ']}.)",
})
COUNT_SLIPS_V = [("avigatanti dve hetu-adhipati", "avigatanti dve. Hetu-adhipati")]   # ^7-3-65: full stop missing
NEG_SEQ = re.compile(rf"(?:na|no)(?:{S.STEMS_RE})")


def expand_neg_compound(t):
    """^7-U265 «naārammaṇa-naadhipati-…-noatthipaccayā» (one hyphenated compound, some hyphens missing):
    rendered as the run of ablatives it abbreviates"""
    def rep(m):
        body = m["c"].replace("-", "")
        parts = NEG_SEQ.findall(body)
        if "".join(parts) != body:
            raise ValueError(f"cannot split {m['c']!r}")
        return " ".join(p + "paccayā" for p in parts)
    return re.sub(r"(?P<c>(?:na|no)\S*-\S*)paccayā", rep, t)


def count_line_v(text):
    for a, b in COUNT_SLIPS_V:
        text = text.replace(a, b)
    return B.count_line(expand_neg_compound(text))


def heading_panha(t):
    inner = t[1:-1] if t.startswith("*") and t.endswith("*") else None
    if inner is not None:
        if inner in HEAD_ADI:
            return "*" + HEAD_ADI[inner] + "*"
        m = re.fullmatch(r"Ghaṭanā (?P<n>\(\d+\))", inner)
        if m:
            return f"*{B.GHAT_H} {m['n']}*"
        if inner == "Sahajātādisabhāgaṃ":
            return "*" + B.SABHAGA.format(c=S.ADI.format(x=S.cond_name("sahajāta"))) + "*"
        m = re.fullmatch(r"(?P<h>\S+mūlakaṃ)\.", inner)
        if m:
            return "*" + S.translate_heading_text(m["h"]) + ".*"
    return B.heading_b(t)


# ================================================================ line driver
# Pāli line ranges of the chapter (asserted against the headings)
PANHA_START, PANHA_COUNT, UDDHARA, PANHA_COUNT2 = 272, 397, 555, 569


def section(n):
    if n < PANHA_START:
        return "paticca"
    if n < PANHA_COUNT or UDDHARA <= n < PANHA_COUNT2:
        return "vib"
    return "count"


def build(lines, debug=False):
    assert "*Pañhāvāro*" in lines[PANHA_START - 1] and "*Saṅkhyāvāro*" in lines[PANHA_COUNT - 1]
    assert "*Paccanīyuddhāro*" in lines[UDDHARA - 1] and "*Paccayapaccanīyaṃ*" in lines[PANHA_COUNT2 - 1]
    out, errs, vara = [], [], "Paṭiccavāro"
    for n, line in enumerate(lines, 1):
        if not line.strip():
            out.append("")
            continue
        m = S.LINE_RE.match(line)
        h, t, sid = m["h"] or "", m["t"], m["id"] or ""
        sec = section(n)
        try:
            if h:
                hm = re.fullmatch(r"\*(?P<v>\S+vāro)\*", t)
                if sec == "paticca" and hm and hm["v"] in C.VARA:
                    vara = hm["v"]
                out.append(h + (heading_paticca(t) if sec == "paticca" else heading_panha(t)) + sid)
            elif sec == "paticca":
                out.append(C.translate_text(tokenize(t), vara) + sid)
            elif sec == "vib":
                out.append(vib_line_v(t) + sid)
            else:
                out.append(count_line_v(t) + sid)
        except (ValueError, KeyError) as e:
            if not debug:
                raise
            errs.append((n, f"{type(e).__name__}: {str(e)[:220]}"))
            out.append("ERR")
    return out, errs


# ================================================================ cross-book asserts (strings new in this chapter)
CROSS_BOOK = [("gắn liền với cảm giác dễ chịu", 1), ("gắn liền với cảm giác khó chịu", 1),
              ("gắn liền với cảm giác không khó chịu cũng không dễ chịu", 1), ("có sự dễ chịu đi kèm", 1),
              ("có sự khó chịu đi kèm", 1), ("thức qua thân", 1), ("bậc thánh", 1), ("Các bậc thánh", 2),
              ("lúc chết", 5), ("tâm tái sinh", 6), ("Yếu tố ý là quả của nghiệp", 1),
              ("Yếu tố ý thức là quả của nghiệp", 1), ("Yếu tố ý thức mang tính chức năng", 1),
              ("Bộ ba về cảm giác", 2), ("không thể có", 5), ("suy thoái", 2), ("đầy đủ", 2)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"1-02 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    debug = "--debug" in sys.argv
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    out_lines, errs = build(pali, debug)
    if debug:
        for n, e in errs:
            print(n, e)
        print(len(errs), "errors")
        return
    S.check_cross_book()
    A.check_cross_book()
    C.check_cross_book()
    B.check_cross_book_b()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    assert not re.search(r"\bved(?:adukkhamasukh|dukkh|sukh)", text), "internal token left in the output"
    probs = S.check_lines(pali, text, "1-02")
    for p in probs[:80]:
        print("PROBLEM", p)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments")
    print("line checks:", "OK" if not probs else f"{len(probs)} problems")
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
