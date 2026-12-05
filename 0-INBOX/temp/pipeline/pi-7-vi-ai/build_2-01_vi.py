# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot: chapter 2-01-vitakkattika (Bộ ba về sự hướng tâm).

Every repeated frame is imported from the frame setters (in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, count lines, notes
    family C  build_1-01C_vi   Sahajāta- … Sampayuttavāra relation words, fallback parser, notes (extends A)
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose words,
                               ghaṭanā / pañhā counts, headings
    build_1-02_vi              the later-triplet glue built on A / B / C (prose_v, piece_v, cond_chain with notes,
                               «…paccayādi» headings, GANANA, SAJJHAYA, VIPAKA_AND, AHETUKA …); its vedanā tables
                               are not used.
What is new here: the members of the vitakka triplet (pi-1 matrix ^1-M1-6) with vitakka / vicāra as separate
phenomena, the phrases built on them, the run-of-conditions count lines (4-10 frame) and the notes of this chapter
(all listed in notes-2-01.md).

    python -I -X utf8 -B build_2-01_vi.py          writes AI_translation\\vietnamese\\…zeroshot…\\2-01-vitakkattika.md
    python -I -X utf8 -B build_2-01_vi.py --debug  lists lines no rule covers (writes nothing)
Importing writes nothing.
"""
import importlib
import itertools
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
V2 = importlib.import_module("build_1-02_vi")   # later-triplet glue (extends A / B / C in memory)
assert B.A is A and C.A is A and V2.A is A
cap, low, join_and = S.cap, S.low, S.join_and

PALI = S.PALI_DIR / "2-01-vitakkattika.md"
OUT = S.OUT_DIR / "2-01-vitakkattika.md"
K = S.KHANDHA

# ================================================================ the vitakka triplet (pi-1 matrix ^1-M1-6)
M = [("savitakkasavicār", "có sự hướng tâm và sự duy trì tâm"),                     # (a) pi-1
     ("avitakkavicāramatt", "không có sự hướng tâm, chỉ có sự duy trì tâm"),        # (b) pi-1
     ("avitakkaavicār", "không có sự hướng tâm cũng không có sự duy trì tâm")]      # (c) pi-1
MV = dict(M)
MEM = r"(?P<m>savitakkasavicār|avitakkavicāramatt|avitakkaavicār)"
VIT = "sự hướng tâm"                    # vitakka (core term, pi-1)
VIC = "sự duy trì tâm"                  # vicāra (core term, pi-1)
VIPAKA_AND = V2.VIPAKA_AND              # «là quả của nghiệp và {c}» (1-02)
VIPAKA_OF = "{x} là quả của nghiệp"     # vipāko vicāro / vipākassa vitakkassa / vipākaṃ vicāraṃ
AHETUKA = V2.AHETUKA                    # «không có gốc rễ, {c}» (1-02)
AHETUKA_BARE = "không có gốc rễ"        # ahetukaṃ vitakkaṃ (sample «không có gốc rễ»)
PAVATTI = "đời sống"                    # pavatti / pavatte (pi-6 pavatte «trong đời sống»)
UDDHARITABBA = "cần nêu ra"             # uddharitabbā (pi-6 «cần nêu ra»)
ARIYA = cap(V2.ARIYA)                   # Ariyā «Các bậc thánh» (1-02)
WITH = " cùng với "                     # joins two items when the first already holds «và» (see join_vt)


def join_vt(items):
    """«A và B» / «A, B và C»; when A ends in a member of the triplet («… có sự hướng tâm và sự duy trì tâm», «…, chỉ
    có sự duy trì tâm», «… cũng không có sự duy trì tâm»), «A cùng với B [và C]», so that no reader takes what follows
    for part of the member («chỉ có sự duy trì tâm và sự duy trì tâm»)."""
    items = list(items)
    if len(items) >= 2 and items[0].endswith(tuple(MV.values())):
        return items[0] + WITH + join_and(items[1:])
    return join_and(items)


def mv_cat(st):
    return S.CAT_NOUN.format(a=MV[st])


MULAKA = "các câu hỏi khởi đầu bằng {c}"   # Xmūlakā pañhā
KATABBA = C.KATABBA                         # nên được làm
SAMKH = low(A.SAMKHITTA[:-1])               # đã được tóm lược
PANHA = A.PANHA                             # câu hỏi
GANANA = V2.GANANA
KUSALA_IN = "trong " + V2.KUSALATTIKA        # kusalattike «trong bộ ba về thiện» (= 5-03)
PATICCA_VARA = low(S.SECTION["Paṭiccavāro"])
PACCAYA_VARA = low(S.SECTION["Paccayavāro"])
SAHAJATA_VARA = low(S.SECTION["Sahajātavāro"])
NISSAYA_VARA = low(S.SECTION["Nissayavāro"])
SAMPAYUTTA_VARA = low(S.SECTION["Sampayuttavāro"])
PANHA_VARA = low(S.SECTION["Pañhāvāro"])
EVAM_VITTH = C.VERB_EVAM["vitthāretabbaṃ"]   # nên được trình bày chi tiết như vậy
VITTH = "nên được trình bày chi tiết"
VIBHAJ = "nên được phân tích theo cách này"   # iminā kāraṇena vibhajitabbā (C etenupāyena «theo cách này»)
GANET = C.VERB_EVAM["gaṇetabbaṃ"]            # nên đếm như vậy
ASAMMUYHA = V2.ASAMMUYHA                      # mà không nhầm lẫn (asammuyhantena / asammohantena)
ANUMAJJA = "theo sát {x}"                     # X anumajjantena
GHATANA = low(B.GHAT_H)                       # các kết hợp
SUDDHA = low(S.translate_heading_text("Suddhaṃ"))   # suddhika «đơn thuần» (sample Suddhaṃ «Đơn thuần»)
ARUPA_N = A.ARUPE.replace("ở ", "", 1)               # arūpa «cõi không hình sắc» (A arūpe «ở cõi không hình sắc»)
assert ARUPA_N == "cõi không hình sắc"
KAMMA_LIST = ["āhāra", "indriya", "jhāna", "magga", "sampayutta", "vippayutta", "natthi", "vigata"]

# ================================================================ number words new in this chapter
NUMS = {"sattatiṃsa": "ba mươi bảy", "ekavīsa": "hai mươi mốt", "tevīsa": "hai mươi ba",
        "aṭṭhavīsa": "hai mươi tám", "tettiṃsa": "ba mươi ba", "cuddasa": "mười bốn", "bāvīsa": "hai mươi hai",
        "pañcavīsa": "hai mươi lăm", "tiṃsa": "ba mươi", "soḷasa": "mười sáu", "pañcatiṃsa": "ba mươi lăm",
        "ekūnatiṃsa": "hai mươi chín", "catuttiṃsa": "ba mươi bốn", "sattavīsa": "hai mươi bảy"}
for _n, _v in NUMS.items():
    assert S.NUMW.setdefault(_n, _v) == _v
    B.NUM.setdefault(_n, _v)
A.NUM.update(set(NUMS) | {"dasa", "ekādasa", "dvādasa", "terasa"})

# ================================================================ Paṭicca family: categories and phrases
for _st, _vi in M:
    _key = _st + "a"
    S.CAT[_key] = _vi                                   # «hiện tượng có sự hướng tâm và sự duy trì tâm» …
    S.ACC[_st + "aṃ"] = _key
    S.ACC[_st + "añca"] = _key
    S.NOM[_st + "o"] = _key
    A.X_ADJ[_st + "aṃ"] = _vi                           # «một khối có sự hướng tâm và sự duy trì tâm»
    A.X_ADJ[_st + "e"] = _vi
    A.X_ADJ[f"ahetukaṃ {_st}aṃ"] = AHETUKA.format(c=_vi)
    A.X_ADJ[f"ahetuke {_st}e"] = AHETUKA.format(c=_vi)
    A.X_ADJ[f"vipākaṃ {_st}aṃ"] = VIPAKA_AND.format(c=_vi)
    A.X_ADJ[f"vipāke {_st}e"] = VIPAKA_AND.format(c=_vi)
    A.Y_NP[f"{_st}ā khandhā"] = f"các {K} {_vi}"
    A.Y_NP[f"{_st}ā khandhā ca"] = f"các {K} {_vi}"
    A.Y_NP[f"vipākā {_st}ā khandhā"] = f"các {K} {VIPAKA_AND.format(c=_vi)}"
    A.Y_NP[f"vipākā {_st}ā khandhā ca"] = f"các {K} {VIPAKA_AND.format(c=_vi)}"
    A.Y_NP[f"{_st}ā cetanā"] = A.CETANA.format(a=_vi)
    A.Y_NP[f"{_st}ā adhipati"] = f"yếu tố chủ đạo {_vi}"   # = B «kusalādhipati» «yếu tố chủ đạo thiện»
A.X_ADJ.update({"ahetukaṃ": AHETUKA_BARE, "vipākaṃ": "là quả của nghiệp",
                "vicikicchāsahagataṃ uddhaccasahagataṃ": A.SAHAGATA_VU})
A.X_NP.update({"vitakkaṃ": VIT, "vicāraṃ": VIC})
A.Y_NP.update({"vitakko": VIT, "vitakko ca": VIT, "vicāro": VIC, "vicāro ca": VIC, "khandhā ca": f"các {K}"})

_x_phrase_C = A.x_phrase          # C's (which wraps A's)
_dist_sub_C = A.dist_sub          # C's (which wraps A's)


def conjuncts(text):
    """«X ca Y ca» / «Xñca Yñca» -> ['X', 'Y'], closed (True) when the last conjunct ends with ca / -ñca"""
    parts, cur = [], []
    for w in text.split():
        if w == "ca":
            if not cur:
                raise ValueError(f"stray ca in {text!r}")
            parts.append(" ".join(cur))
            cur = []
        elif w.endswith("ñca") and len(w) > 3:
            cur.append(w[:-3] + "ṃ")
            parts.append(" ".join(cur))
            cur = []
        else:
            cur.append(w)
    closed = not cur
    if cur:
        parts.append(" ".join(cur))
    return parts, closed


def x_phrase(text):
    t = text.strip()
    parts, closed = conjuncts(t)
    if len(parts) >= 2 and closed:
        return join_vt(_x_phrase_C(p) for p in parts)
    if len(parts) == 1 and closed and t != parts[0]:          # «dve khandhe ca…pe…» (cut after «ca»)
        return _x_phrase_C(parts[0]) + " và"
    return _x_phrase_C(t)


def y_phrase(text):
    return join_vt(S._np_seq(text, A.Y_NP))


ELL_RE = re.compile(r"(?:(?P<y>.+?) )?(?P<x>khandhe ca vicārañca|khandhe ca vitakkañca|khandhe|vatthuṃ|vitakkaṃ|"
                    r"vicāraṃ) (?P<c>(?:na|no)?\S+paccayā)")


def dist_sub(item):
    """C.dist_sub + the elliptic «[Y] X vippayuttapaccayā» with vitakka / vicāra, and a run of modifiers only"""
    it = item.strip()
    m = re.fullmatch(r"(?P<b>.+?)\s*(?P<n>\([^()]*\))", it)
    if m:                                                      # «X paṭicca… (saṃkhittaṃ)»: keep the note
        b = m["b"]
        return dist_sub(b[:-1]) + "…" + " " + A.note(m["n"]) if b.endswith("…") else \
            dist_sub(b) + " " + A.note(m["n"])
    parts = [p.strip() for p in re.split(r"…\s*", it) if p.strip()]
    if parts and all(p in A.MOD for p in parts):              # «bāhiraṃ… utusamuṭṭhānaṃ» (what is left out follows)
        return "… ".join(A.MOD[p] for p in parts)
    m = ELL_RE.fullmatch(it)
    if m:
        try:
            y = y_phrase(m["y"]) + " " if m["y"] else ""
            return A.ELL_FRAME.format(y=y, x=x_phrase(m["x"]), c=S.parse_abl(m["c"]))
        except (ValueError, KeyError):
            pass
    try:
        return _dist_sub_C(it)
    except (ValueError, KeyError):
        pass
    for p in sorted(A.PRE, key=len, reverse=True):            # «paṭisandhikkhaṇe tayo khandhā…pe…»
        if it.startswith(p + " "):
            return A.PRE[p] + ", " + y_phrase(it[len(p) + 1:])
    return y_phrase(it)                                        # a bare nominative («khandhā ca vitakko ca»)


A.x_phrase = x_phrase
A.y_phrase = y_phrase
A.dist_sub = dist_sub

_piece_C = C.piece
ABL1 = rf"(?:na|no)?(?:{S.STEMS_RE})paccayā"


def piece(p):
    """C.piece + pieces this chapter has and 1-01 has not"""
    p = p.strip()
    lp = low(p)
    m = re.fullmatch(r"(?P<n>\([^()]*\)) (?P<r>.+)", p)               # «(paripuṇṇaṃ kātabbaṃ) savitakkasavicāro»
    if m:
        return A.note(m["n"]) + " " + piece(m["r"])
    m = re.fullmatch(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti)", lp)
    if m:                                                              # frame cut after the verb
        return S.FRAME.replace(" {c}", "").format(a=C._acc(m["a"]), b=C._nom(m["b"]))
    words = lp.split()
    if words and all(w == "ca" or w in S.NOM for w in words):        # «savitakkasavicāro» (dhammo left out)
        return S.cats_vi(S._cats_from(words, S.NOM))
    if re.fullmatch(rf"{ABL1}(?:, {ABL1})+", lp):                     # «natthipaccayā, vigatapaccayā, …»
        return ", ".join(S.parse_abl(x) for x in lp.split(", "))
    m = re.fullmatch(rf"(?P<c>{ABL1}) – (?P<d>.+)", lp)               # «naāhārapaccayā – bāhiraṃ… utusamuṭṭhānaṃ»
    if m:
        return S.parse_abl(m["c"]) + " – " + A.distribution(m["d"])
    return _piece_C(p)


C.piece = piece

# ================================================================ notes
CH = A.chain_from


def mula(st):
    return MULAKA.format(c=mv_cat(st))


NOTE_C7 = {   # inner text of a Paṭicca-family note («(…)» / «(…).») -> Vietnamese inner
    "Dve paccayā sajjhāyamaggena vibhattā, evaṃ avasesā vīsatipaccayā vibhajitabbā.":
        f"Hai {S.PACCAYA} đã được phân tích{V2.SAJJHAYA}, hai mươi {S.PACCAYA} còn lại cũng nên được phân tích "
        f"như vậy.",
    "naārammaṇasadisaṃ": f"giống như {S.cond_neg_name('ārammaṇa')}",
    "Napurejātamūlake yathā suddhikaṃ arūpaṃ, tathā arūpā kātabbā":
        (f"Trong {CH('purejāta', True)}, như trường hợp {ARUPA_N} ở phần {SUDDHA}, "
         f"các trường hợp {ARUPA_N} {KATABBA} như vậy"),
    ("Naāsevanamūlake avitakkavicāramattaṃ vipākena saha gacchantena napurejātasadisaṃ kātabbaṃ, "
     "avitakkavicāramattañca avitakkavicāramattagacchantena vipāko dassetabbo."):
        (f"Trong {CH('āsevana', True)}, {mv_cat('avitakkavicāramatt')}, khi đi cùng với quả của nghiệp, {KATABBA} "
         f"giống như {S.cond_neg_name('purejāta')}, và khi đi với {mv_cat('avitakkavicāramatt')} thì nên chỉ ra "
         f"quả của nghiệp."),
    "Sahajātavāropi paṭiccavārasadiso kātabbo.":
        f"{cap(SAHAJATA_VARA)} cũng {KATABBA} giống như {PATICCA_VARA}.",
    "paṭiccavārasadisā": f"giống như {PATICCA_VARA}",
    "paṭhamaudāharaṇe pavatte paṭisandhikkhaṇe satta pañhā kātabbā":
        f"trong ví dụ đầu tiên, bảy {PANHA} trong {PAVATTI} cũng như {S.PATISANDHI} {KATABBA}",
    "evaṃ paṭisandhikkhaṇe cattāro": f"cũng vậy, {S.PATISANDHI} có bốn",
    "Avasesesu dvīsu ghaṭanesu pavatti paṭisandhi vitthāretabbā.":
        f"Ở hai kết hợp còn lại, {PAVATTI} và {C.PATISANDHI_N} {VITTH}.",
    ("Hetupaccayaṃ anumajjantena paccayavāro vitthāretabbo. Yathā paṭiccagaṇanā evaṃ gaṇetabbā. "
     "Adhipatiyā sattatiṃsa, purejāte ca āsevane ca ekavīsa, ayaṃ ettha viseso."):
        (f"{cap(ANUMAJJA.format(x=S.cond_name('hetu')))}, {PACCAYA_VARA} {VITTH}. Như {C.GANANA} "
         f"trong {PATICCA_VARA}, {GANET}. {cap(S.count_loc('adhipati', 'sattatiṃsa'))}, trường hợp "
         f"{S.cond_name('purejāta')} và {S.cond_name('āsevana')} có {S.NUMW['ekavīsa']}, đây là điểm riêng ở đây."),
    "yathā paṭiccanaye tathā pañca pañhā kātabbā":
        f"như trong phương pháp về sự tùy thuộc, năm {PANHA} {KATABBA} như vậy",
    "Paṭhamaghaṭanāyaṃ sampuṇṇā satta pañhā kātabbā.":
        f"Ở kết hợp thứ nhất, bảy {PANHA} đầy đủ {KATABBA}.",
    ("Paṭisandhikkhaṇe pañca pañhā kātabbā. Yattha avitakkavicāramattaṃ āgacchati tattha vipākaṃ kātabbaṃ. "
     "Naadhipatimūlake sattatiṃsa pañhā kātabbā."):
        (f"{cap(S.PATISANDHI)}, năm {PANHA} {KATABBA}. Chỗ nào {mv_cat('avitakkavicāramatt')} xuất hiện, chỗ ấy "
         f"{KATABBA} thành quả của nghiệp. Trong {CH('adhipati', True)}, ba mươi bảy {PANHA} {KATABBA}."),
    "paripuṇṇaṃ kātabbaṃ": f"{KATABBA} cho {C.PARIPUNNA}",
    ("Navipāke sattatiṃsa pañhā kātabbā. Naāhāra-naindriya-najhāna-namagga-nasampayuttanavippayutta-"
     "nonatthi-novigatapaccayā vitthāretabbā."):
        (f"Ở {C.case_loc('navipāke')}, ba mươi bảy {PANHA} {KATABBA}. Các trường hợp "
         + join_and(S.cond_abl(k, True) for k in KAMMA_LIST) + f" {VITTH}."),
    "Nissayampi ninnānaṃ": f"{cap(NISSAYA_VARA)} cũng không có {C.NANAKARANA}",
    "Hetupaccayaṃ anumajjantena sabbe paccayā vitthāretabbā":
        f"{cap(ANUMAJJA.format(x=S.cond_name('hetu')))}, tất cả các {S.PACCAYA} {VITTH}",
    "Paccanīyaṃ kātabbaṃ asammohantena.": f"{S.PACCAYA_MODE['Paccanīyaṃ'].split(' theo')[0]} {KATABBA} {ASAMMUYHA}.",
    "Sampayuttavāropi vitthāretabbo": f"{cap(SAMPAYUTTA_VARA)} cũng {VITTH}",
}
for _g in ("paccanīya", "anulomapaccanīya", "paccanīyānuloma"):
    NOTE_C7[f"Yathā kusalattike {_g}gaṇanā, evaṃ gaṇetabbaṃ."] = f"Như {GANANA[_g]} {KUSALA_IN}, {GANET}."
NOTE_C7["Yathā kusalattike gaṇanā, evaṃ gaṇetabbaṃ"] = f"Như cách đếm {KUSALA_IN}, {GANET}"
C.NOTE_C.update(NOTE_C7)

AVM, SVS = mula("avitakkavicāramatt"), mula("savitakkasavicār")
NOTE_P = {   # whole notes of the Pañhāvāra («(…)»)
    "(anantarapaccayopi samanantarapaccayopi sadiso)":
        f"(cả {S.cond_name('anantara')} lẫn {S.cond_name('samanantara')} đều giống nhau)",
    "(pavattipi, paṭisandhipi dīpetabbā)": f"(cả {PAVATTI} lẫn {C.PATISANDHI_N} đều nên được chỉ ra)",
    "(paṭisandhikāni cattāri. Saṃkhittaṃ)": f"(các trường hợp kết nối tái sinh có bốn. {A.SAMKHITTA[:-1]})",
    "(dve vārā vitthāretabbā)": f"(hai mục {VITTH})",
    "(Savitakkasavicāramūlakā sattapi pañhā paripuṇṇā.)": f"(Cả bảy {SVS[4:]} đều {C.PARIPUNNA}.)",
    "(Avitakkavicāramattamūlakā pañca pañhā kātabbā, vipākanti niyāmetabbā.)":
        f"(Năm {AVM[4:]} {KATABBA}, nên được xác định là quả của nghiệp.)",
    "(Savitakkasavicāramūlakā iminā kāraṇena satta pañhā vibhajitabbā.)": f"(Bảy {SVS[4:]} {VIBHAJ}.)",
    "(Savitakkasavicāramūlakā satta pañhā iminā kāraṇena vibhajitabbā.)": f"(Bảy {SVS[4:]} {VIBHAJ}.)",
    "(Avitakkavicāramattamūlakā pañca pañhā iminā kāraṇena vibhajitabbā.)": f"(Năm {AVM[4:]} {VIBHAJ}.)",
    "(Savitakkasavicāramūlake avasesā pañhā sahajātapaccayasadisā.)":
        (f"(Trong phần khởi đầu bằng {mv_cat('savitakkasavicār')}, các {PANHA} còn lại giống như "
         f"{S.cond_name('sahajāta')}.)"),
    "(Avitakkavicāramattamūlakā pañca pañhā. Avasesā sahajātapaccayasadisā.)":
        f"(Năm {AVM[4:]}. Những {PANHA} còn lại giống như {S.cond_name('sahajāta')}.)",
    "(Natthipaccayañca vigatapaccayañca anantarasadisaṃ, avigataṃ atthisadisaṃ.)":
        (f"({cap(S.cond_name('natthi'))} và {S.cond_name('vigata')} giống như {S.cond_name('anantara')}, "
         f"{S.cond_name('avigata')} giống như {S.cond_name('atthi')}.)"),
    "(Ghaṭanā kusalattikasadisāyeva. Pañhāvāragaṇanaṃ evaṃ asammohantena gaṇetabbaṃ.)":
        (f"({cap(GHATANA)} cũng giống hệt như {KUSALA_IN}. Về cách đếm của {PANHA_VARA}, nên đếm như vậy "
         f"{ASAMMUYHA}.)"),
    "(Paccanīyaṃ gaṇentena imāni padāni anumajjantena gaṇetabbāni.)":
        f"(Khi đếm {GANANA['paccanīya'][len(C.GANANA) + 1:]}, nên đếm {ANUMAJJA.format(x='các ' + C.PADA + ' này')}.)",
    "(Anulomapaccanīyagaṇanā iminā kāraṇena gaṇetabbā.)":
        f"(Về {GANANA['anulomapaccanīya']}, nên đếm theo cách này.)",
    "(Paccanīyānulomaṃ iminā kāraṇena vibhajitabbaṃ.)":
        f"({A.EXACT['Paccanīyānulomaṃ.'][:-1]} {VIBHAJ}.)",
}
_note_b_orig = B.note_b


def note_b(t):
    if t in NOTE_P:
        return NOTE_P[t]
    if t[1:-1] in C.NOTE_C:
        return "(" + C.NOTE_C[t[1:-1]] + ")"
    return _note_b_orig(t)


B.note_b = note_b


def note_line(t):
    t = t.strip()
    if t in NOTE_P:
        return NOTE_P[t]
    return A.note(t)


# ================================================================ exact lines
CNEG = S.cond_neg_name
EXACT7 = {
    "Hetupaccayo.": cap(S.cond_name("hetu")) + ".",
    "Paccanīyānulomaṃ": A.EXACT["Paccanīyānulomaṃ."],    # ^7-7-65: full stop missing, rendered as meant
    "Paccanīyuddhāro.": B.PACCANIYUDDHARA + ".",
    "Vitakkattikaṃ niṭṭhitaṃ.": f"{S.TIKA_NAME.format(x=S.TIKA_X['Vitakka'])} {S.NITTHITA}.",
    ("Paccanīye – nahetuyā tettiṃsa pañhā, sattasu ṭhānesu satta mohā uddharitabbā mūlapadesuyeva. "
     "Naārammaṇe satta cittasamuṭṭhānā uddharitabbā."):
        (f"Trong {low(S.PACCAYA_MODE['Paccanīyaṃ'].split(' theo')[0])} – "
         f"{S.count_loc('hetu', 'tettiṃsa', True)} {PANHA}, ở bảy chỗ {UDDHARITABBA} bảy sự si mê, chỉ ở các "
         f"{C.PADA} gốc. {cap(C.case_loc('naārammaṇe'))}, {UDDHARITABBA} bảy {S.CITTASAMUTTHANA}."),
    "Savitakkasavicāramūlakā satta pañhā naadhipatiyā kātabbā.":
        f"Bảy {SVS[4:]} {KATABBA} ở {C.case_loc('naadhipatiyā')}.",
    ("Naanantarampi {naanantarepi (ka.)} nasamanantarampi naaññamaññampi naupanissayampi satta pañhā rūpaṃyeva. "
     "Napurejāte sattatiṃsa paṭiccavārapaccanīyasadisaṃ. Napacchājāte sattatiṃsa, naāsevanepi sadisaṃ. "
     "Yattha avitakkavicāramattopi āgacchati, tattha vipākā kātabbā."):
        (f"Cả {CNEG('anantara')} [{S.VAR} (Ka.): naanantarepi], {CNEG('samanantara')}, {CNEG('aññamañña')} lẫn "
         f"{CNEG('upanissaya')} đều có bảy {PANHA}, chỉ về vật chất. "
         f"{cap(S.count_loc('purejāta', 'sattatiṃsa', True))}, giống như "
         f"{low(S.PACCAYA_MODE['Paccanīyaṃ'].split(' theo')[0])} trong {PATICCA_VARA}. "
         f"{cap(S.count_loc('pacchājāta', 'sattatiṃsa', True))}, {C.case_loc('naāsevane')} cũng giống vậy. "
         f"Chỗ nào {mv_cat('avitakkavicāramatt')} cũng xuất hiện, chỗ ấy {KATABBA} thành quả của nghiệp."),
}
assert S.TIKA_X.get("Vitakka") == "sự hướng tâm"

# ================================================================ count lines (A's rules + runs of conditions, 4-10 frame)
COUNT_SLIPS = [("naāhāre ekaṃ naindriye ekaṃ,", "naāhāre ekaṃ, naindriye ekaṃ,")]   # ^7-7-44: comma missing
ALL_SAME = {"sabbattha": A.SABBATTHA_EKAM.split(" đều")[0], "sabbe": "tất cả"}       # ở mọi chỗ / tất cả


def count7(text):
    for a, b in COUNT_SLIPS:
        text = text.replace(a, b)
    toks = re.findall(r"…pe…|…|\([^)]*\)|[,;.]|[^\s,;.…()]+", A.normalize(text))
    items, i = [], 0
    while i < len(toks):
        t = toks[i]
        if S.ABL_RE.fullmatch(low(t)):
            items.append(("A", S.parse_abl(t)))
        elif A._loc(t):
            run = []                                  # «āhāre indriye jhāne magge sattatiṃsa»
            while i < len(toks) and A._loc(toks[i]):
                k, neg = A._loc(toks[i])
                run.append(S.count_loc(k, "ekaṃ", neg).rsplit(" có ", 1)[0][len("trường hợp "):])
                i += 1
            if i < len(toks) and toks[i] in A.NUM:
                items.append(("C", f"trường hợp {join_and(run)} có {S.NUMW[toks[i]]}"))
            elif i + 1 < len(toks) and toks[i] in ALL_SAME and toks[i + 1] in A.NUM:
                items.append(("C", f"trường hợp {join_and(run)}, {ALL_SAME[toks[i]]} đều có {S.NUMW[toks[i + 1]]}"))
                i += 1
            else:
                if len(run) != 1:
                    raise ValueError(f"condition run without a count: {text!r}")
                items.append(("C", f"trường hợp {run[0]}"))
                i -= 1
        elif t in ("…pe…", "…"):
            items.append(("E", "…"))
        elif t in ",;.":
            items.append(("P", t))
        elif t.startswith("("):
            items.append(("N", f"({A.note_inner(t[1:-1])})"))
        else:
            raise ValueError(f"unknown count token {t!r} in {text!r}")
        i += 1
    out, prev = "", None
    for typ, val in items:
        if typ in "AC":
            if prev and prev[0] in "AC":
                if typ == "C" and prev[0] == "C":
                    raise ValueError(f"count items without comma: {text!r}")
                out += ", "
            elif prev and prev[0] in "ENP":
                out += " "
            out += val
        elif typ == "E":
            out += "…"
        elif typ == "P":
            if val == "." and prev and prev[0] == "E":
                prev = (typ, val)
                continue
            out += val
        elif typ == "N":
            if prev:
                out += " "
            out += val
        prev = (typ, val)
    return cap(out)


def plain_line(t):
    """a line of a count section or a closing line"""
    nt = A.normalize(t).strip()
    if nt in EXACT7:
        return EXACT7[nt]
    if nt in A.EXACT or nt in C.EXACT:
        return A.EXACT.get(nt) or C.EXACT[nt]
    if re.fullmatch(r"\(.*\)\.?", nt):
        return note_line(nt)
    return count7(nt)


# ================================================================ Paṭicca family line
SLIPS_P = [
    ("dve khandhā vicāro ca paṭisandhikkhaṇe…pe….", "dve khandhā vicāro ca. Paṭisandhikkhaṇe…pe…."),   # ^7-7-9
    ("avitakkavicāramattā khandhā mahābhūte paṭicca", "avitakkavicāramattā khandhā, mahābhūte paṭicca"),  # ^7-7-16
]


def paticca_line(t, name):
    for a, b in SLIPS_P:
        t = t.replace(a, b)
    nt = A.normalize(C.normalize(t)).strip()
    if nt in EXACT7 or nt in A.EXACT or nt in C.EXACT or re.fullmatch(r"\(.*\)\.?", nt):
        return plain_line(nt)
    pt = C.to_paticca(nt, name)
    if re.search(r"\S+ dhammaṃ|\bpaṭicca\b", pt):
        with C.vara(name):
            out = A.translate_body_line(pt)
        # ^7-7-54 «… (paripuṇṇaṃ kātabbaṃ) savitakkasavicāro…»: no full stop in the Pāli, so no capital after the note
        return out.replace(f"({NOTE_C7['paripuṇṇaṃ kātabbaṃ']}) H", f"({NOTE_C7['paripuṇṇaṃ kātabbaṃ']}) h")
    return count7(nt)


# ================================================================ Pañhāvāra: B's LEX extended
def nom(k, v, sg=False):
    B.LEX[k] = ("NOM", v, sg)


def dat(k, v):
    B.LEX[k] = ("DAT", v)


PH, CUTI, UPAP, BHAV = B.PHALA, V2.CUTICITTA, V2.UPAPATTICITTA, B.BHAVANGA
HEADS = []                         # (key, vi) nominatives that take «ca vitakko ca» / «ca vatthu ca» … tails
for _st, _v in M:
    _cat = mv_cat(_st)
    _va = VIPAKA_AND.format(c=_v)
    nom(f"{_st}o dhammo", _cat, True)
    dat(f"{_st}assa dhammassa", _cat)
    dat(f"{_st}assa", _cat)                                       # «… dhammā savitakkasavicārassa Xpaccayena»
    nom(f"{_st}ā hetū", f"các gốc rễ {_v}")
    nom(f"{_st}ā adhipati", f"yếu tố chủ đạo {_v}", True)
    nom(f"{_st}ā cetanā", A.CETANA.format(a=_v), True)
    nom(f"{_st}ā āhārā", f"các dưỡng chất {_v}")
    nom(f"{_st}ā indriyā", f"các năng lực {_v}")
    nom(f"{_st}ā saddhā", f"{B.QUALITIES['saddh']} {_v}", True)
    dat(f"{_st}āya saddhāya", f"{B.QUALITIES['saddh']} {_v}")
    dat(f"{_st}ānaṃ khandhānaṃ", f"các {K} {_v}")
    dat(f"vipākānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_va}")
    dat(f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    dat(f"{_st}assa maggassa", f"con đường {_v}")
    dat(f"{_st}assa maggassa phalassa", f"con đường và {PH} {_v}")
    dat(f"{_st}assa phalassa", f"{PH} {_v}")
    dat(f"{_st}assa upapatticittassa", f"{UPAP} {_v}")
    dat(f"{_st}assa vuṭṭhānassa", f"{B.VUTTHANA} {_v}")
    dat(f"{_st}assa jhānassa", f"tầng thiền {_v}")
    dat(f"{_st}āya phalasamāpattiyā", f"{B.PHALASAMAPATTI} {_v}")
    for _k, _vi, _sg in [
            (f"{_st}o eko khandho", f"một {K} {_v}", True),
            (f"vipāko {_st}o eko khandho", f"một {K} {_va}", True),
            (f"{_st}ā khandhā", f"các {K} {_v}", False),
            (f"vipākā {_st}ā khandhā", f"các {K} {_va}", False),
            (f"purimā purimā {_st}ā khandhā", f"các {K} {_v} trước, trước nữa", False),
            (f"pacchājātā {_st}ā khandhā", f"các {K} {_v} sinh ra sau", False),
            (f"{_st}o maggo", f"con đường {_v}", True),
            (f"{_st}aṃ phalaṃ", f"{PH} {_v}", True),
            (f"{_st}aṃ cuticittaṃ", f"{CUTI} {_v}", True),
            (f"{_st}aṃ bhavaṅgaṃ", f"{BHAV} {_v}", True),
            (f"{_st}assa jhānassa parikammaṃ", B.PARIKAMMA.format(x=f"tầng thiền {_v}"), True),
            (f"{_st}āni jhānaṅgāni", f"các chi phần của tầng thiền {_v}", False),
            (f"{_st}āni maggaṅgāni", f"các chi phần của con đường {_v}", False)]:
        nom(_k, _vi, _sg)
        HEADS.append((_k, _vi))
# the categories joined by «ca» (subject and dative), in Pāli order
for _n in (2, 3):
    for _combo in itertools.combinations([st for st, _ in M], _n):
        _vi = S.cats_vi([st + "a" for st in _combo])
        nom(" ca ".join(st + "o" for st in _combo) + " ca dhammā", _vi)
        dat(" ca ".join(st + "assa" for st in _combo) + " ca dhammassa", _vi)
# vitakka and vicāra as phenomena of their own
nom("vitakko", VIT, True)
nom("vicāro", VIC, True)
dat("vitakkassa", VIT)
dat("vicārassa", VIC)
nom("purimo purimo vitakko", f"{VIT} trước, trước nữa", True)
nom("purimo purimo vicāro", f"{VIC} trước, trước nữa", True)
dat("pacchimassa pacchimassa vitakkassa", f"{VIT} sau, sau nữa")
dat("pacchimassa pacchimassa vicārassa", f"{VIC} sau, sau nữa")
nom("vipāko vicāro", VIPAKA_OF.format(x=VIC), True)
dat("vipākassa vitakkassa", VIPAKA_OF.format(x=VIT))
dat("vipākassa vicārassa", VIPAKA_OF.format(x=VIC))
dat("dutiye jhāne vicārassa", f"{VIC} trong {B.JHANA_N.format(o='thứ hai')}")
if "pañcannaṃ viññāṇānaṃ" not in B.LEX:
    dat("pañcannaṃ viññāṇānaṃ", "năm loại thức")
for _q, _qv in (("paññā", B.QUALITIES["paññ"]), ("patthanā", B.KILESA_W["patthan"])):
    nom(f"{_q} vitakko ca", join_vt([_qv, VIT]))
    nom(f"{_q} vicāro ca", join_vt([_qv, VIC]))
HEADS += [("khandhā", f"các {K}"), ("dve khandhā", f"hai {K}"), ("tayo khandhā", f"ba {K}"), ("vitakko", VIT),
          ("anulomaṃ", B.ANULOMA), ("gotrabhu", B.GOTRABHU), ("vodānaṃ", B.VODANA), ("āvajjanā", B.AVAJJANA)]
HEADS += [(k, v[1]) for k, v in list(B.LEX.items()) if v[0] == "NOM" and k.endswith(" parikammaṃ")]
TAILS = [(["vitakko"], [VIT]), (["vicāro"], [VIC]), (["vatthu"], [S.VATTHU]), (["mahābhūtā"], [f"các {S.MAHABHUTA}"]),
         (["vitakko", "vatthu"], [VIT, S.VATTHU]), (["vicāro", "vatthu"], [VIC, S.VATTHU]),
         (["vitakko", "mahābhūtā"], [VIT, f"các {S.MAHABHUTA}"]),
         (["kabaḷīkāro āhāro"], ["thức ăn trong vai trò dưỡng chất"]),
         (["vitakko", "kabaḷīkāro āhāro"], [VIT, "thức ăn trong vai trò dưỡng chất"]),
         (["rūpajīvitindriyaṃ"], ["năng lực sống thuộc vật chất"]),
         (["vitakko", "rūpajīvitindriyaṃ"], [VIT, "năng lực sống thuộc vật chất"])]


def _ca(w):
    return w[:-1] + "ñca" if w.endswith("indriyaṃ") else w + " ca"


for _hk, _hv in HEADS:
    _forms = {_hk + " ca", _hk}
    if _hk.endswith("ṃ"):
        _forms.add(_hk[:-1] + "ñca")
    for _tk, _tv in TAILS:
        if _tk[0] == _hk:
            continue
        _tail = " ".join(_ca(w) for w in _tk)
        for _f in _forms:
            _key = f"{_f} {_tail}"
            if _key not in B.LEX:
                nom(_key, join_vt([_hv] + _tv))
# a dative continued by «ca» («gotrabhussa ca vitakkassa ca», «phalasamāpattiyā ca vicārassa ca»)
for _k, _v in list(B.LEX.items()):
    if _v[0] == "DAT" and not _k.endswith(" ca") and _k + " ca" not in B.LEX:
        B.LEX[_k + " ca"] = _v
B.VARIANT_KIND.update({"naanantarepi": S.VAR})

# a faster B.scan (same result: the keys are indexed by their first word, longest first)
_FIRST = re.compile(r"[^\s,;…]+")
LEX_INDEX = {}


def index_lex():
    LEX_INDEX.clear()
    for k in B.LEX:
        m = _FIRST.match(k)
        LEX_INDEX.setdefault(m.group(0) if m else k, []).append(k)
    for v in LEX_INDEX.values():
        v.sort(key=len, reverse=True)
    B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)


def scan(text):
    toks, i, n = [], 0, len(text)
    while i < n:
        rest = text[i:]
        m = B.SEP_TOK.match(rest)
        if m:
            toks.append(("SEP", m.group(0)))
            i += m.end()
            continue
        m = B.COND_TOK.match(rest)
        if m:
            toks.append(("COND", m["k"]))
            i += m.end()
            continue
        m = B.NOTE_TOK.match(rest)
        if m:
            toks.append(("NOTE", B.note_b(m.group(0))))
            i += m.end()
            continue
        m = B.VAR_TOK.match(rest)
        if m:
            toks.append(("NOTE", B.variant_b(m.group(0))))
            i += m.end()
            continue
        fw = _FIRST.match(rest)
        for k in LEX_INDEX.get(fw.group(0) if fw else "", ()):
            if rest.startswith(k) and (len(rest) == len(k) or rest[len(k)] in " ,;…"):
                toks.append(B.LEX[k])
                i += len(k)
                break
        else:
            raise ValueError(f"pañhā frame: unknown phrase at {rest[:70]!r}")
    return toks


B.scan = scan

# ---------------------------------------------------------------- prose clauses
ACC7 = {"vitakkaṃ": VIT, "vicāraṃ": VIC, "phoṭṭhabbaṃ": "vật xúc chạm",     # B ACC phoṭṭhabbe «các vật xúc chạm»
        "samāpattiṃ": "thành tựu thiền", "abhiññaṃ": "sự hiểu biết trực tiếp",  # = B VERBS «… uppādeti»
        "vipassanaṃ": "sự thấu suốt"}
VUT = [x[1] for x in B.ADV_PREFIX if x[0] in ("jhānā vuṭṭhahitvā", "maggā vuṭṭhahitvā")]
PHALA_VUT = V2.PHALA_VUTTHAHITVA
ASSADA = V2.VERBS_V["assādeti abhinandati"]                    # thỏa thích, vui thích
ANICCA_CUT = "{x} là vô thường, là khổ đau, là cái không phải tự ngã"   # «X aniccato dukkhato anattato…pe…» (cut)
assert ANICCA_CUT in B.SEE_ANICCA


def acc1(p):
    p = p.strip()
    m = re.fullmatch(MEM + r"e khandhe(?: ca (?P<o>vitakk|vicār)añca)?", p)
    if m:
        items = [f"các {K} {MV[m['m']]}"] + ([VIT if m["o"] == "vitakk" else VIC] if m["o"] else [])
        return join_vt(items)
    m = re.fullmatch(MEM + r"aṃ (?P<n>\S+)", p)
    if m:
        return f"{B.ACC[m['n']]} {MV[m['m']]}"
    if p in ACC7:
        return ACC7[p]
    return B.ACC[p]


def acc7(x):
    return "… ".join(acc1(p) for p in re.split(r"…(?:pe…)?\s*", x) if p.strip())


def nom7(y):
    m = re.fullmatch(MEM + r"ā khandhā(?P<v> ca vitakko ca)?", y)
    if m:
        return join_vt([f"các {K} {MV[m['m']]}"] + ([VIT] if m["v"] else []))
    if y == "vitakko":
        return VIT
    return V2.NOMY_V[y]


def _ariya(m):
    r = clause7(m["r"])
    return ARIYA.lower() + (", " if r.startswith("sau khi") else " ") + r


RULES = [(re.compile(rx), fn) for rx, fn in [
    (r"ariyā (?P<r>.+)", _ariya),
    (MEM + r"ā jhānā vuṭṭhahitvā§ maggā vuṭṭhahitvā§ phalā vuṭṭhahitvā (?P<r>.+)",
     lambda m: f"{VUT[0]} {MV[m['m']]}, {VUT[1]}, {PHALA_VUT}, {clause7(m['r'])}"),
    (r"(?P<x>.+?) aniccato dukkhato anattato vipass(?:ati|anti)(?P<a> assād(?:eti|enti) abhinand(?:ati|anti))?",
     lambda m: B.SEE_ANICCA.format(x=acc7(m["x"])) + (", " + ASSADA if m["a"] else "")),
    (r"(?P<x>.+?) aniccato dukkhato anattato", lambda m: ANICCA_CUT.format(x=acc7(m["x"]))),
    (r"(?P<x>.+?) garuṃ katvā paccavekkh(?:ati|anti)",
     lambda m: f"lấy {acc7(m['x'])} làm điều trân trọng mà quán xét"),
    (r"(?P<x>.+?) garuṃ katvā assād(?:eti|enti) abhinand(?:ati|anti)",
     lambda m: f"lấy {acc7(m['x'])} làm điều trân trọng mà {ASSADA}"),
    (r"(?P<x>.+?) garuṃ katvā (?P<y>.+?) uppajj(?:ati|anti)",
     lambda m: f"{nom7(m['y'])} sinh khởi khi lấy {acc7(m['x'])} làm điều trân trọng"),
    (r"(?P<x>.+?) garuṃ katvā", lambda m: f"lấy {acc7(m['x'])} làm điều trân trọng"),
    (r"(?P<x>.+?) ārabbha (?P<y>.+?) uppajj(?:ati|anti)",
     lambda m: f"{nom7(m['y'])} sinh khởi khi lấy {acc7(m['x'])} làm đối tượng"),
    (r"(?P<x>.+?) paccavekkh(?:ati|anti)", lambda m: f"quán xét {acc7(m['x'])}"),
    (r"cetopariyañāṇena " + MEM + r"acittasamaṅgissa cittaṃ jān(?:āti|anti)",
     lambda m: f"bằng {B.CETOPARIYA}, biết tâm của {B.SAMANGI.format(a=MV[m['m']])}"),
    (r"(?P<x>.+?) jān(?:āti|anti)", lambda m: f"biết {acc7(m['x'])}"),
    # «maggaṃ…pe… samāpattiṃ…pe… X»: the object of a verb left out by the ellipsis (cf. «maggaṃ uppādeti»)
    (r"(?P<x>maggaṃ|samāpattiṃ|abhiññaṃ|vipassanaṃ|jhānaṃ)…(?:pe…)? (?P<r>.+)",
     lambda m: f"{acc7(m['x'])}… {clause7(m['r'])}"),
    (r"(?P<x>.+?) upanissāya (?P<r>.+)", lambda m: f"nương tựa vào {acc7(m['x'])}, {clause7(m['r'])}"),
    (MEM + r"aṃ (?P<n>\S+) uppādeti", lambda m: f"{B.VERBS[m['n'] + ' uppādeti']} {MV[m['m']]}"),
]]
_clause_v_orig = V2.clause_v


def clause7(c):
    c = c.strip()
    for rx, fn in RULES:
        m = rx.fullmatch(c)
        if m:
            try:
                return fn(m)
            except (KeyError, ValueError):
                pass
    try:
        return _clause_v_orig(c)
    except (KeyError, ValueError):
        pass
    return B.clause(c)


V2.clause_v = clause7
V2.PROTECT.append(("dānaṃ datvā sīlaṃ samādiyitvā, uposathakammaṃ katvā",
                   "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā"))   # ^7-7-74: one comma only
def gives_nocond(t):
    """1-02's «S O…» without the condition phrase, with B's dative-run joiners («cho a, cho b và cho c»)"""
    toks = B.scan(t)
    if any(x[0] == "COND" for x in toks) or not any(x[0] in ("DAT", "DYN") for x in toks):
        raise ValueError(f"not a frame without condition: {t!r}")
    joiners = B._dat_runs(toks)
    out, last_sg = [], False
    for i, x in enumerate(toks):
        if x[0] == "SEP":
            if (i + 1) in joiners and x[1] in (" ", ", "):
                continue
            out.append("…" if x[1].startswith("…") else x[1])
        elif x[0] == "NOM":
            out.append(x[1])
            last_sg = x[2]
        elif x[0] in ("DAT", "DYN"):
            vi = x[1] if x[0] == "DAT" else B.SAMP_K.format(k=K, p="nó" if last_sg else "chúng")
            out.append(joiners.get(i, "") + B.CHO.format(o=vi))
        elif x[0] in ("PRE", "NOTE"):
            out.append(x[1])
        else:
            raise ValueError(x[0])
    return re.sub(r" {2,}", " ", "".join(out)).strip()


V2.gives_nocond = gives_nocond
_piece_v_orig = V2.piece_v
NUM_TAIL = re.compile(r"(?P<b>.*[)…])\s*(?P<n>satta|pañca|tīṇi)")


def nom_only(t):
    toks = B.scan(t)
    if not toks or any(x[0] not in ("NOM", "PRE", "SEP", "NOTE") for x in toks):
        raise ValueError(f"not a nominative run: {t!r}")
    out = []
    for x in toks:
        out.append(("…" if x[1].startswith("…") else x[1]) if x[0] == "SEP" else x[1])
    return re.sub(r" {2,}", " ", "".join(out)).strip()


def piece_v(t):
    t = t.strip()
    m = NUM_TAIL.fullmatch(t)
    if m:                                                   # «… (saṃkhittaṃ) satta» / «…pe… tīṇi»
        return piece_v(m["b"]) + " " + C.CASES.format(n=S.NUMW[m["n"]])
    m = re.fullmatch(r"(?P<b>.+?) (?P<n>\([^()]*\))", t)
    if m:                                                   # a note at the end of a frame without condition
        try:
            return _piece_v_orig(t)
        except (KeyError, ValueError):
            return piece_v(m["b"]) + " " + V2.note_v(m["n"])
    try:
        return _piece_v_orig(t)
    except (KeyError, ValueError):
        pass
    try:
        return nom_only(low(t))
    except (KeyError, ValueError):
        pass
    subs = [x for x in low(t).split("…pe…") if x.strip()]
    if len(subs) < 2:
        raise ValueError(f"unknown piece: {t!r}")
    tail = "…" if low(t).rstrip().endswith("…pe…") else ""
    return "… ".join(piece_v(x) for x in subs) + tail


V2.piece_v = piece_v

VIB_SLIPS = [
    ("ārammaṇādhipati sahajātādhipati.", "ārammaṇādhipati, sahajātādhipati."),    # ^7-7-74: comma missing
    ("vicākānaṃ", "vipākānaṃ"),                                                    # ^7-7-114: spelling slip
    ("savitakkasavicārā saddhā sīlaṃ…pe…", "savitakkasavicārā saddhā… sīlaṃ…pe…"),  # ^7-7-106: … missing
    ("avitakka vicāramattassa", "avitakkavicāramattassa"),                          # ^7-7-113: space inside the word
    ("cetanā kaṭattā rūpānaṃ", "cetanā kaṭattārūpānaṃ"),                            # ^7-7-114: space inside the word
]
UDDH_RE = re.compile(r"(?P<s>.+? dhamm[oā]) (?P<o>\S+(?: ca \S+ ca)? dhammassa) (?P<l>[^–]+)")


def vib_sentence7(s):
    s = s.strip()
    if s in EXACT7:
        return EXACT7[s]
    if B.NOTE_TOK.fullmatch(s):
        return V2.note_v(s)
    body, end = (s[:-1], ".") if s.endswith(".") else (s, "")
    tail = ""
    m = re.fullmatch(r"(?P<b>.*?)(?:…pe…|…)", body)
    if m:                                                   # «…pe….» at the end = «…» (A)
        body, tail, end = m["b"], "…", ""
    m = UDDH_RE.fullmatch(body)
    if m and "paccay" not in m["l"]:                        # «A ca B ca dhammā C dhammassa sahajātaṃ… purejātaṃ»
        labs = [B.labels(low(x)) for x in m["l"].split("… ")]
        if all(x is not None for x in labs):
            return cap(B.UDDHARA.format(s=B.LEX[low(m["s"])][1], o=B.LEX[low(m["o"])][1],
                                        l="… ".join(labs))) + tail + end
    parts = body.split(" – ")
    out = cap(V2.piece_v(parts[0])) + "".join(" – " + V2.piece_v(p) for p in parts[1:])
    out = (out + tail).replace(",…", "…")                  # «Paṭisandhikkhaṇe…pe… X» (PRE «…,» before «…»)
    if out.endswith("…"):                                   # «… patthanāya… upanissayapaccayena paccayo.»: the
        end = ""                                            # condition phrase moved forward, «…» stays last (= A)
    return out + end


def vib_line7(text):
    t = B.norm(text)
    for a, b in VIB_SLIPS + V2.VIB_SLIPS:
        t = t.replace(a, b)
    return " ".join(vib_sentence7(x) for x in B.split_sents(t.strip()))


HEAD7 = {"Natthivigatāvigatapaccayā": join_and([cap(S.cond_name("natthi")), S.cond_name("vigata"),
                                                 S.cond_name("avigata")])}
HEAD7.update({f"Na{k}paccayādi": S.ADI.format(x=cap(S.cond_neg_name(k))) for k in S.COND})   # = C «Atthipaccayādi»


def heading7(t, sec):
    inner = t[1:-1] if t.startswith("*") and t.endswith("*") else None
    if inner in HEAD7:
        return "*" + HEAD7[inner] + "*"
    return V2.heading_paticca(t) if sec == "paticca" else V2.heading_panha(t)


# ================================================================ line driver
PANHA_START, COUNT1, UDDHARA, COUNT2 = 454, 898, 906, 950


def section(n):
    if n < PANHA_START:
        return "paticca"
    if n < COUNT1 or UDDHARA <= n < COUNT2:
        return "vib"
    return "count"


def build(lines, debug=False):
    assert "*Pañhāvāro*" in lines[PANHA_START - 1] and "*Saṅkhyāvāro*" in lines[COUNT1 - 1]
    assert "*Paccanīyuddhāro*" in lines[UDDHARA - 1] and "*Paccayapaccanīyaṃ*" in lines[COUNT2 - 1]
    index_lex()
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
                out.append(h + heading7(t, sec) + sid)
            elif sec == "paticca":
                out.append(paticca_line(t, vara) + sid)
            elif sec == "vib":
                out.append(vib_line7(t) + sid)
            else:
                out.append(plain_line(t) + sid)
        except (ValueError, KeyError) as e:
            if not debug:
                raise
            errs.append((n, f"{type(e).__name__}: {str(e)[:240]}"))
            out.append("ERR")
    return out, errs


# ================================================================ cross-book asserts (strings new in this chapter)
CROSS_BOOK = [("có sự hướng tâm và sự duy trì tâm", 1), ("không có sự hướng tâm, chỉ có sự duy trì tâm", 1),
              ("không có sự hướng tâm cũng không có sự duy trì tâm", 1), ("sự hướng tâm", 1), ("sự duy trì tâm", 1),
              ("Bộ ba về sự hướng tâm", 2), ("trong đời sống", 6), ("cần nêu ra", 6), ("Theo cách này", 6),
              ("không có sự khác biệt", 6), ("bậc thánh", 1)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-01 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
    V2.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    probs = S.check_lines(pali, text, "2-01")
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
