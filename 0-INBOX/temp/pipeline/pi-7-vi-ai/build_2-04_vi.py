# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-04-dassanenapahatabbahetukattika (Dassanenapahātabbahetukattikaṃ, whole
chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra relation words, fallback parser, notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03      build_1-03_vi    line driver, open (abbreviated) frames, notes in condition chains, paccayādi headings
    1-05      build_1-05_vi    further clauses (ariyā …, «X aniccato…pe…», «[taṃ] ārabbha …»)
What is new here: the three members of the dassanena pahātabba-hetuka triplet (pi-1 matrix ^1-M1-9; = 5-03
MEMBERS) and the phrases built on them; the delusion (moha) phrases of this triplet; condition chains with
several dashes; the notes of this chapter (all in notes-2-04.md).

The two- and three-word Pāli members are merged into one token before parsing (internal only, never written),
so the setters' one-word category parsers apply unchanged.

    python -I -X utf8 -B build_2-04_vi.py           writes AI_translation/vietnamese/…/2-04-….md
    python -I -X utf8 -B build_2-04_vi.py --debug   prints the lines no rule covers (writes nothing)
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
T3 = importlib.import_module("build_1-03_vi")    # 1-03 (imports and extends C, A, B)
E = importlib.import_module("build_1-05_vi")     # 1-05 (extends the same modules further)
C, A, S, B = T3.C, T3.A, T3.S, T3.B
assert E.A is A and E.B is B and E.C is C
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "2-04-dassanenapahatabbahetukattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
BUILDER_2_03 = HERE / "build_2-03_vi.py"
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU

# ================================================================ the triplet (pi-1 matrix ^1-M1-9; = 5-03 MEMBERS)
MEM = {   # merged key -> pi-1 matrix wording after «Các hiện tượng »
    "dassanenapahātabbahetuka": "có gốc rễ cần dứt bỏ bằng sự thấy chân lý",
    "bhāvanāyapahātabbahetuka": "có gốc rễ cần dứt bỏ bằng sự tu tập",
    "nevadassanenanabhāvanāyapahātabbahetuka":
        "không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý, cũng không có gốc rễ nào cần dứt bỏ bằng sự tu tập",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", MEM.values())]
STEM = {k: k[:-1] for k in MEM}
DH, BH, NH = STEM.values()
MERGE = [   # Pāli member (as written) -> internal token; neva… first (it contains «bhāvanāya pahātabba…»)
    (re.compile(r"(?<![^\s(])([Nn])evadassanena nabhāvanāya pahātabbahetuk"), r"\1evadassanenanabhāvanāyapahātabbahetuk"),
    (re.compile(r"(?<![^\s(])([Dd])assanena pahātabbahetuk"), r"\1assanenapahātabbahetuk"),
    (re.compile(r"(?<![^\s(])([Bb])hāvanāya pahātabbahetuk"), r"\1hāvanāyapahātabbahetuk"),
]


def merge(t):
    for pat, rep in MERGE:
        t = pat.sub(rep, t)
    return t


AHETUKA = T3.AHETUKA                                        # «không có gốc rễ»
MOHA = B.KILESA_W["moh"]                                    # moho / mohaṃ / mohassa «si mê» (core term; = B)
MOHA_Q = "sự " + MOHA                                       # a qualified moho (pi-1 «Sự si mê có sự hoài nghi đi kèm»)
VICI = "có sự hoài nghi đi kèm"                             # vicikicchāsahagata (pi-1; = A)
UDDH = "có sự xao động đi kèm"                              # uddhaccasahagata (pi-1; = A)
VU = A.SAHAGATA_VU                                          # vicikicchāsahagata uddhaccasahagata (A «… hay …»)
assert VU == f"{VICI} hay {UDDH}"
SAMP_SG = f"các {K} gắn liền với nó"                        # sampayuttakā khandhā (5-04 «các khối gắn liền với nó»)
SAMP_C_SG = "chủ ý gắn liền với nó"                         # sampayuttakā cetanā (A CETANA «chủ ý …»)
CASES = C.CASES                                             # «{n} trường hợp»

# numbers new in these counts (ekavīsa = 5-06 «hai mươi mốt»)
S.NUMW.setdefault("ekavīsa", "hai mươi mốt")
for _n in ("dasa", "ekādasa", "terasa", "sattarasa", "ekavīsa"):
    A.NUM.add(_n)
    B.NUM.setdefault(_n, S.NUMW[_n])

S.CAT.update(MEM)
for _k, _st in STEM.items():
    _v = MEM[_k]
    S.ACC[_st + "aṃ"] = _k
    S.ACC[_st + "añca"] = _k
    S.NOM[_st + "o"] = _k
    A.X_ADJ[_st + "aṃ"] = _v                                # «một khối có gốc rễ …»
    A.X_ADJ[_st + "e"] = _v                                 # «các khối …»
    A.X_ADJ[f"ahetukaṃ {_st}aṃ"] = f"{AHETUKA}, {_v}"       # = 1-03 / 1-05 «không có gốc rễ, …»
    A.Y_NP[f"{_st}ā khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"ahetukā {_st}ā khandhā"] = f"các {K} {AHETUKA}, {_v}"
    A.Y_NP[f"{_st}ā cetanā"] = A.CETANA.format(a=_v)

# ----- delusion (moha) phrases of the Paṭicca-family vāras
A.X_ADJ.update({"vicikicchāsahagataṃ": VICI, "uddhaccasahagataṃ": UDDH,
                "vicikicchāsahagate": VICI, "uddhaccasahagate": UDDH, "ahetukaṃ": AHETUKA})
X_FULL = {   # accusatives with their own wording
    "vicikicchāsahagataṃ mohaṃ": f"{MOHA_Q} {VICI}", "uddhaccasahagataṃ mohaṃ": f"{MOHA_Q} {UDDH}",
    "vicikicchāsahagataṃ uddhaccasahagataṃ mohaṃ": f"{MOHA_Q} {VU}",
    "mohaṃ": MOHA,
}
A.Y_NP.update({
    "vicikicchāsahagato moho": f"{MOHA_Q} {VICI}", "uddhaccasahagato moho": f"{MOHA_Q} {UDDH}",
    "moho": MOHA, "moho ca": MOHA,
    "tayo khandhā ca": f"ba {K}", "dve khandhā ca": f"hai {K}", "khandhā ca": f"các {K}",
    "vicikicchāsahagatā khandhā ca": f"các {K} {VICI}", "uddhaccasahagatā khandhā ca": f"các {K} {UDDH}",
    "vicikicchāsahagatā khandhā": f"các {K} {VICI}", "uddhaccasahagatā khandhā": f"các {K} {UDDH}",
    "sampayuttakā khandhā": SAMP_SG, "sampayuttakā cetanā": SAMP_C_SG,
    "pañcaviññāṇaṃ": B.LEX["pañcaviññāṇaṃ"][1],            # «năm loại thức» (1-03, pi-5)
})
assert A.Y_NP["vicikicchāsahagato uddhaccasahagato moho"] == f"{MOHA_Q} {VU}"
ELL_X2 = {"mohaṃ": MOHA, "khandhe ca mohañca": f"các {K} và {MOHA}", "vatthuṃ": VAT, "khandhe": f"các {K}"}
ELL_Y2 = dict(A.ELL_Y, **{"moho": MOHA, "khandhā ca moho ca": f"các {K} và {MOHA}"})
# cut accusatives: the head noun of the same phrase in the neighbouring full lines is supplied (reported)
CUT_HEAD = {"ekaṃ": "ekaṃ khandhaṃ", "ahetukaṃ ekaṃ": "ahetukaṃ ekaṃ khandhaṃ",
            "asaññasattānaṃ ekaṃ": "asaññasattānaṃ ekaṃ mahābhūtaṃ"}
OPEN_CA = "\x01"                                            # «dve khandhe ca…pe…»: «và…» stays before the relation's end
_x_phrase_P = A.x_phrase
_dist_sub_P = A.dist_sub


def x_phrase(text):
    """+ «<X>ñca mohañca» / «<X> ca mohañca» (aggregates and delusion together) and X_FULL"""
    t = text.strip()
    if t in X_FULL:
        return X_FULL[t]
    m = re.fullmatch(r"(?P<x>.+?)(?:ñca| ca) mohañca", t)
    if m:
        x = m["x"] + ("ṃ" if m["x"].endswith("khandha") else "")    # ekaṃ khandhañca -> ekaṃ khandhaṃ
        return join_and([_x_phrase_P(x), MOHA])
    return _x_phrase_P(t)


def dist_sub(item):
    """+ elliptic «[Y] mohaṃ / khandhe ca mohañca Xpaccayā», «moho vatthuṃ Xpaccayā», a note after the moment
    word, an open «X ca…pe…», cut accusatives, «gắn liền với chúng» after two elements"""
    it = item.strip()
    it = CUT_HEAD.get(it, it)
    it = re.sub(r"(?<=asaññasattānaṃ) ekaṃ$", " ekaṃ mahābhūtaṃ", it)   # «… asaññasattānaṃ ekaṃ…pe…»
    m = re.fullmatch(r"(?:(?P<y>.+?) )?(?P<x>mohaṃ|khandhe ca mohañca) (?P<c>(?:na|no)?\S+paccayā)", it)
    if m and (m["y"] is None or m["y"] in ELL_Y2):
        y = ELL_Y2[m["y"]] + " " if m["y"] else ""
        return A.ELL_FRAME.format(y=y, x=ELL_X2[m["x"]], c=S.parse_abl(m["c"]))
    m = re.fullmatch(r"(?P<y>moho|khandhā ca moho ca) (?P<x>vatthuṃ|khandhe) (?P<c>(?:na|no)?\S+paccayā)", it)
    if m:
        return A.ELL_FRAME.format(y=ELL_Y2[m["y"]] + " ", x=ELL_X2[m["x"]], c=S.parse_abl(m["c"]))
    m = re.fullmatch(r"(?P<p>\S+khaṇe) (?P<n>\([^()]*\)) (?P<r>.+)", it)     # «ahetukapaṭisandhikkhaṇe (paripuṇṇaṃ) …»
    if m and m["p"] in A.PRE:
        return f"{A.PRE[m['p']]} {T3.note03(m['n'])}, {dist_sub(m['r'])}"
    m = re.fullmatch(r"(?P<l>.+ paṭicca .+?)… (?P<r>.+)", it)   # ^7-10-48 «… rūpaṃ… dve khandhe» (plain «…»)
    if m and m["l"].split()[-1] not in A.MOD:
        try:
            return dist_sub(m["l"]) + "… " + dist_sub(m["r"])
        except (ValueError, KeyError):
            pass
    m = re.fullmatch(r"(?P<x>.+) ca", it)                     # «dve khandhe ca» (cut after «ca»)
    if m and " paṭicca" not in it:
        try:
            return S.PATICCA.format(a=x_phrase(m["x"]) + " và" + OPEN_CA)
        except (ValueError, KeyError):
            pass
    out = _dist_sub_P(it)
    m = re.fullmatch(r"(?P<x>.+) paṭicca sampayuttakā (?:khandhā|cetanā)", it)
    if m and (" ca " in m["x"] + " " or "ñca" in m["x"]):
        out = out.replace("gắn liền với nó", "gắn liền với chúng")    # sample TAMSAMP_PL (after two elements)
    return out


def distribution(text):
    """A.distribution + «Cittasamuṭṭhānaṃ rūpaṃ, khandhe [ca mohañca] vippayuttapaccayā» (comma in the source)"""
    groups = []
    for g in text.split("; "):
        items = g.split(", ")
        out, i = [], 0
        while i < len(items):
            it = items[i].strip()
            nxt = items[i + 1].strip() if i + 1 < len(items) else ""
            m = re.fullmatch(r"(?P<x>khandhe|khandhe ca mohañca|mohaṃ) (?P<c>(?:na|no)?\S+paccayā)", nxt)
            if it == "cittasamuṭṭhānaṃ rūpaṃ" and m:
                out.append(A.ELL_FRAME.format(y=A.ELL_Y[it] + ", ", x=ELL_X2[m["x"]], c=S.parse_abl(m["c"])))
                i += 2
                continue
            out.append(A.dist_item(it))
            i += 1
        groups.append(", ".join(out))
    return "; ".join(groups)


A.x_phrase = x_phrase
A.dist_sub = dist_sub
A.distribution = distribution
_cond_chain_P = A.cond_chain


def cond_chain(text):
    """+ conditions separated by commas («aññamaññapaccayā, nissayapaccayā, …»)"""
    parts = text.strip().split(", ")
    if len(parts) > 1 and all(S.ABL_RE.fullmatch(low(p)) for p in parts):
        return ", ".join(S.parse_abl(p) for p in parts)
    return _cond_chain_P(text)


A.cond_chain = cond_chain


def close_open_ca(s):
    """«tùy thuộc vào … và\x01…» -> «… và…»; «lấy … và\x01 làm điều kiện…» -> «lấy … và… làm điều kiện» + a comma or
    the full stop of the Pāli «…pe….» (harmonise 2026-11-27: one «…» for the one «…pe…», = 3-03 open_paccaya)"""
    def rep(m):
        nxt = m.string[m.end():]
        return "… làm điều kiện" + ("." if not nxt or re.match(r" \(\d", nxt) else ",")
    s = re.sub(re.escape(OPEN_CA) + r" làm điều kiện…", rep, s)
    return s.replace(OPEN_CA + "…", "…").replace(OPEN_CA, "…")


# ================================================================ notes new in this chapter
DASSANENA_REF = "phần về những gì " + MEM["dassanenapahātabbahetuka"]   # (dassanena sadisaṃ) (= 2-03 REF_D, 4-10)
DASSANATTIKA = low(S.TIKA_NAME.format(x=S.TIKA_X["Dassanenapahātabba"]))   # dassanattika (5-03: full heading)
SIMILAR = "giống như {x}"                                   # Xsadisaṃ (sample SADISA_ONLY)
VIBHAJITABBA = T3.VIBHAJITABBA                              # «nên được phân tích» (1-03)
KATABBA = C.KATABBA                                         # «nên được làm» (C)
PARIPUNNA = C.PARIPUNNA                                     # «đầy đủ» (C)
PATISANDHI_N = C.PATISANDHI_N                               # «sự kết nối tái sinh» (C)
PANHA = A.PANHA                                             # «câu hỏi»
NINNANA = "không có sự khác biệt"                           # ninnānaṃ (3-06 ninnānākaraṇā «không có sự khác biệt»)
GAMANA = "hướng đi"                                         # gamanaṃ (4-10 gamanā «hướng đi»)
PALIYAM = "trong kinh văn"                                  # pāḷiyaṃ (pi-2 pāḷi «kinh văn»)
MISSAKA = "hỗn hợp"                                         # missaka / missagata (B GHAT_MIXED «… hỗn hợp …»)
PAVATTI = "đời sống"                                        # pavatti (pi-6 pavatte «trong đời sống»)
NAYA = "phương pháp"                                        # naya (pi-3 «phương pháp»)
GHATANA_N = low(B.GHAT_H)                                   # «các kết hợp» (B)
LABEL = B.LABELS                                            # sahajātaṃ «cùng sinh», purejātaṃ «sinh trước»
EVAM_G = C.VERB_EVAM["gaṇetabbaṃ"]                          # «nên đếm như vậy»
UPADHARETVA = "nên xem xét kỹ rồi đếm"                      # upadhāretvā gaṇetabbaṃ (new)


def ref(word):
    """a section / condition / mode word used as an object of comparison"""
    w = low(word)
    if w.endswith("vāra") and cap(w[:-1] + "o") in C.VARA:
        return low(S.SECTION[cap(w[:-1] + "o")])             # paṭiccavāra «mục về sự tùy thuộc»
    if w == "paccanīya":
        return low(C.MODE["paccanīyaṃ"])                     # «chiều nghịch»
    if w == "dassanattika":
        return DASSANATTIKA
    return C.cond_word(w + "paccaya")                        # hetu «điều kiện gốc rễ», naāsevana «phần không do …»


IN_PATICCA = C.in_vara("paṭiccavāre")                       # «trong mục về sự tùy thuộc»
NOTE_04 = {
    "dassanena sadisaṃ": SIMILAR.format(x=DASSANENA_REF),
    "dassanena sadisā": SIMILAR.format(x=DASSANENA_REF),
    "Dassanena sadisā": cap(SIMILAR.format(x=DASSANENA_REF)),
    "Dassanena sadisaṃ vibhajitabbaṃ.": f"{cap(VIBHAJITABBA)} {SIMILAR.format(x=DASSANENA_REF)}.",
    "dassanena sadisaṃ gamanaṃ": f"{GAMANA} {SIMILAR.format(x=DASSANENA_REF)}",
    "evaṃ gaṇetabbaṃ": EVAM_G,
    "paṭisandhi natthi": f"không có {PATISANDHI_N}",
    "paripuṇṇaṃ": PARIPUNNA,
    "paripuṇṇaṃ, paṭisandhi natthi": f"{PARIPUNNA}, không có {PATISANDHI_N}",
    "hetusadisā, adhipatiyā moho natthi":
        f"{SIMILAR.format(x=S.cond_name('hetu'))}, ở {C.case_loc('adhipatiyā')} không có {MOHA}",   # = 1-02 frame
    "imepi dve kātabbā": f"hai trường hợp này cũng {KATABBA}",                 # = 1-03 «… cũng nên được làm …»
    "mahābhūtā kātabbā": f"các {MB} {KATABBA}",
    "Moho kātabbo": f"{cap(MOHA)} {KATABBA}",
    "Hetusadisaṃ kātabbaṃ": f"{cap(KATABBA)} {SIMILAR.format(x=S.cond_name('hetu'))}",
    "ime sahetukā kātabbā": f"các trường hợp này {KATABBA} theo loại có gốc rễ",   # sahetuka «có gốc rễ» (pi-1)
    "pavattipaṭisandhi": f"{PAVATTI} và {PATISANDHI_N}",
    "Visuṃ ghaṭanā natthi.": f"Không có {GHATANA_N} riêng.",
    "Visuṃ ghaṭanā natthi": f"Không có {GHATANA_N} riêng",
    "Ninnānaṃ": cap(NINNANA),
    "ninnānaṃ.": NINNANA + ".",
    "Ekādasa": cap(S.NUMW["ekādasa"]),
    "dasa pañhā": f"mười {PANHA}",
    "terasa pañhā.": f"mười ba {PANHA}.",
    "yathā dassanattikaṃ": f"như {DASSANATTIKA}",
    "vitthāretabbaṃ dassanattikasadisaṃ": f"nên được trình bày chi tiết {SIMILAR.format(x=DASSANATTIKA)}",
    "paṭiccavārapaccanīye navippayuttasadisaṃ":
        SIMILAR.format(x=f"{S.cond_neg_name('vippayutta')} trong {low(C.MODE['paccanīyaṃ'])} của "
                         f"{low(S.SECTION['Paṭiccavāro'])}"),
    ("Āsevanamūlake vuṭṭhānassapi āvajjanāyapi pahātabbaṃ, sattarasa pañhā paripuṇṇā, anantarasadisā"):
        (f"Trong {A.chain_from('āsevana')}, cả {B.VUTTHANA} lẫn {B.AVAJJANA} đều nên được bỏ đi, mười bảy "
         f"{PANHA} {PARIPUNNA}, {SIMILAR.format(x=S.cond_name('anantara'))}"),
    "Tisso pañhā, dassanena nayena vibhajitabbā, “uddhacca”nti niyāmetabbaṃ":
        (f"Ba {PANHA}, {VIBHAJITABBA} theo {NAYA} của {DASSANENA_REF}, nên được xác định là "
         f"“{B.ACC['uddhaccaṃ']}”"),
    # the notes of the Paccanīyuddhāra (^7-10-111 / ^7-10-112)
    "Idha sahajātaṃ, purejātaṃ, missagataṃ atthi, pāḷiyaṃ kātabbaṃ.":
        f"Ở đây có {LABEL['sahajātaṃ']}, {LABEL['purejātaṃ']}, loại {MISSAKA}, {KATABBA} {PALIYAM}.",
    "Gaṇanāya upadhāretvā gaṇetabbaṃ.": f"Khi đếm, {UPADHARETVA}.",
    "Idhāpi ārammaṇapaccayā upanissayapaccayā atthi, pāḷiyaṃ natthi.":
        (f"Ở đây cũng có {S.cond_name('ārammaṇa')}, {S.cond_name('upanissaya')}, {PALIYAM} thì không có."),
    "Gaṇentena upadhāretvā gaṇetabbaṃ.": f"Người đếm {UPADHARETVA}.",
    "Idhāpi “sahajātaṃ, purejātaṃ” yaṃ missakapañhā atthi, pāḷiyaṃ kātabbaṃ":
        (f"Ở đây cũng có {PANHA} {MISSAKA} là “{LABEL['sahajātaṃ']}, {LABEL['purejātaṃ']}”, "
         f"{KATABBA} {PALIYAM}"),
    "idhāpi “sahajātaṃ, purejātaṃ” yaṃ missakapañhā atthi":
        f"ở đây cũng có {PANHA} {MISSAKA} là “{LABEL['sahajātaṃ']}, {LABEL['purejātaṃ']}”",
    "idhāpi ārammaṇaupanissayā atthi":
        f"ở đây cũng có {S.cond_name('ārammaṇa')} và {S.cond_name('upanissaya')}",
    "Idhāpi sahajātaṃ, purejātaṃ atthi.": f"Ở đây cũng có {LABEL['sahajātaṃ']}, {LABEL['purejātaṃ']}.",
    "Ye te pañhā na likhitā, te pāḷiyaṃ gaṇentānaṃ byañjanena na samenti.":
        (f"Những {PANHA} nào không được ghi ra, những {PANHA} ấy không khớp về mặt câu chữ đối với những người "
         f"đếm theo kinh văn."),
    "Te pāḷiyaṃ na likhitā gaṇanā pākaṭā honti.":
        f"Những {PANHA} ấy không được ghi ra {PALIYAM}, {C.GANANA} thì rõ ràng.",
    "Yadi saṃsayo uppajjati, anulome atthipaccaye pekkhitabbaṃ.":
        (f"Nếu sự nghi ngờ sinh khởi, nên xem ở {S.cond_name('atthi')} trong "
         f"{low(C.MODE['anulomaṃ'])}."),
}
STEMS = S.STEMS_RE


def note_inner_04(t):
    t = t.strip()
    if t in NOTE_04:
        return NOTE_04[t]
    dot = "." if t.endswith(".") else ""
    core = t[:-1] if dot else t
    m = re.fullmatch(rf"(?P<y>{STEMS})sadis(?:aṃ|ā)", core)                   # hetusadisā / ārammaṇasadisaṃ
    if m:
        return SIMILAR.format(x=S.cond_name(m["y"])) + dot
    m = re.fullmatch(r"(?P<y>\S+?)sadis(?:aṃ|ā|o)", core)                     # paṭiccavārasadisaṃ / dassanattika…
    if m:
        try:
            return SIMILAR.format(x=ref(m["y"])) + dot
        except ValueError:
            pass
    m = re.fullmatch(r"(?P<v>\S+vāre) (?P<y>\S+?)sadis(?:aṃ|ā)", core)       # paṭiccavāre ārammaṇasadisā
    if m and low(m["v"]) in C.VARE:
        s = SIMILAR.format(x=f"{ref(m['y'])} {C.in_vara(m['v'])}")
        return (cap(s) if core[0].isupper() else s) + dot
    m = re.fullmatch(r"(?P<v>\S+vāro) (?P<y>\S+?)sadis(?:o|aṃ)", core)       # Sahajātavāro paṭiccavārasadiso
    if m and m["v"] in C.VARA:
        return f"{S.SECTION[m['v']]} {SIMILAR.format(x=ref(m['y']))}" + dot
    m = re.fullmatch(r"(?P<x>.+?sadis(?:aṃ|ā)), (?P<r>.+)", core)              # «… sadisaṃ, terasa pañhā. Ninnānaṃ»
    if m:
        return note_inner(m["x"]) + ", " + note_inner(m["r"] + dot)
    raise KeyError(t)


_note_inner_P = A.note_inner


def note_inner(t):
    try:
        return note_inner_04(t)
    except KeyError:
        pass
    parts = re.split(r"(?<=\.) ", t.strip())
    if len(parts) > 1:
        try:
            return " ".join(note_inner(x) for x in parts)
        except (ValueError, KeyError):
            pass
    return _note_inner_P(t)


A.note_inner = note_inner
_note_b_P = B.note_b


def note_b(t):
    inner = t[1:-1]
    try:
        return f"({note_inner_04(inner)})"
    except KeyError:
        pass
    if re.search(r"\. ", inner):
        try:
            return f"({note_inner(inner)})"
        except (ValueError, KeyError):
            pass
    return _note_b_P(t)


B.note_b = note_b

# ================================================================ family B extensions (Pañhāvāro)
for _k, _st in STEM.items():
    _v = MEM[_k]
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_st}o dhammo", noun, True)
    B.dat(f"{_st}assa dhammassa", noun)
    B.nom(f"{_st}ā hetū", f"các gốc rễ {_v}")
    B.nom(f"{_st}o eko khandho", f"một {K} {_v}", True)
    B.nom(f"{_st}ā khandhā", f"các {K} {_v}")
    B.nom(f"{_st}ā cetanā", A.CETANA.format(a=_v), True)
    B.nom(f"{_st}ā āhārā", f"các dưỡng chất {_v}")
    B.nom(f"{_st}ā indriyā", f"các năng lực {_v}")
    B.nom(f"purimā purimā {_st}ā khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.nom(f"pacchājātā {_st}ā khandhā", f"các {K} {_v} sinh ra sau")
    B.nom(f"{_st}ā khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
    B.nom(f"{_st}o eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
    B.nom(f"{_st}ā khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và thức ăn trong vai trò dưỡng chất")
    B.nom(f"{_st}ā khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và năng lực sống thuộc vật chất")
    B.nom(f"{_st}ā khandhā ca moho ca", f"các {K} {_v} và {MOHA}")
    B.dat(f"{_st}ānaṃ khandhānaṃ", f"các {K} {_v}")
    B.nom(f"{_st}o rāgo", f"{B.KILESA_W['rāg']} {_v}", True)
    B.dat(f"{_st}assa rāgassa", f"{B.KILESA_W['rāg']} {_v}")
    B.ACC[f"{_st}e khandhe"] = f"các {K} {_v}"
    B.ACC[f"{_st}aṃ rāgaṃ"] = f"{B.KILESA_W['rāg']} {_v}"
    B.ACC[f"{_st}aṃ dosaṃ"] = f"{B.KILESA_W['dos']} {_v}"
    B.ACC[f"{_st}aṃ domanassaṃ"] = f"{B.ACC['domanassaṃ']} {_v}"
    B.ACC[f"{_st}e pahīne kilese"] = f"các phiền não {_v} đã được dứt bỏ"      # B «các phiền não đã được dứt bỏ»
    B.NOMY[f"{_st}o rāgo"] = f"{B.KILESA_W['rāg']} {_v}"
    B.NOMY[f"{_st}aṃ domanassaṃ"] = f"{B.ACC['domanassaṃ']} {_v}"
    B.NOMY[f"{_st}ā khandhā"] = f"các {K} {_v}"
    B.NOMY[f"{_st}ā khandhā ca moho ca"] = f"các {K} {_v} và {MOHA}"
    B.SAMANGI_C[_k] = _v
# two categories (subject «A ca B ca dhammā», dative «Assa ca Bssa ca dhammassa»)
for _a in MEM:
    for _b in MEM:
        if _a != _b:
            B.nom(f"{STEM[_a]}o ca {STEM[_b]}o ca dhammā", S.cats_vi([_a, _b]))
            B.dat(f"{STEM[_a]}assa ca {STEM[_b]}assa ca dhammassa", S.cats_vi([_a, _b]))
# delusion phrases (qualified moho = pi-1 «sự si mê có …»; bare moho / mohassa = B «si mê»)
for _w, _wv in (("vicikicchāsahagat", VICI), ("uddhaccasahagat", UDDH)):
    B.nom(f"{_w}o moho", f"{MOHA_Q} {_wv}", True)
    B.nom(f"purimo purimo {_w}o moho", f"{MOHA_Q} {_wv} trước, trước nữa", True)
    B.nom(f"{_w}ā khandhā", f"các {K} {_wv}")
    B.nom(f"purimā purimā {_w}ā khandhā", f"các {K} {_wv} trước, trước nữa")
    B.nom(f"{_w}ā khandhā ca moho ca", f"các {K} {_wv} và {MOHA}")
    B.nom(f"purimā purimā {_w}ā khandhā ca moho ca", f"các {K} {_wv} và {MOHA} trước, trước nữa")
    B.nom(f"pacchājātā {_w}ā khandhā ca moho ca", f"các {K} {_wv} và {MOHA} sinh ra sau")
    B.nom(f"{_w}ā khandhā ca vatthu ca", f"các {K} {_wv} và {VAT}")
    B.nom(f"{_w}o eko khandho", f"một {K} {_wv}", True)
    B.nom(f"{_w}o eko khandho ca vatthu ca", f"một {K} {_wv} và {VAT}", True)
    B.nom(f"{_w}o eko khandho ca moho ca", f"một {K} {_wv} và {MOHA}", True)
    B.dat(f"{_w}ānaṃ khandhānaṃ", f"các {K} {_wv}")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_w}ānaṃ khandhānaṃ", f"các {K} {_wv} sau, sau nữa")
    B.ACC[f"{_w}e khandhe ca mohañca"] = f"các {K} {_wv} và {MOHA}"
    B.NOMY[f"{_w}ā khandhā ca moho ca"] = f"các {K} {_wv} và {MOHA}"
B.nom("vicikicchāsahagato uddhaccasahagato moho", f"{MOHA_Q} {VU}", True)
B.nom("purimo purimo vicikicchāsahagato uddhaccasahagato moho", f"{MOHA_Q} {VU} trước, trước nữa", True)
B.dat("pacchimassa pacchimassa vicikicchāsahagatassa uddhaccasahagatassa mohassa", f"{MOHA_Q} {VU} sau, sau nữa")
B.dat("pacchimassa pacchimassa mohassa", f"{MOHA} sau, sau nữa")
B.dat("mohassa ca", MOHA)
B.nom("dve khandhā ca moho ca", f"hai {K} và {MOHA}")
B.nom("khandhā ca moho ca", f"các {K} và {MOHA}")
B.nom("senāsanaṃ moho ca", f"{B.SENASANA} và {MOHA}")        # «… senāsanaṃ moho ca» (two subjects joined by ca)
CHANDARAGA = "sự tham đắm do ý muốn"                        # chandarāga (pi-2 ^2-17-7-2-0; = 2-03)
B.nom("sakabhaṇḍe chandarāgo", f"{CHANDARAGA} đối với tài sản của mình", True)              # = 2-03
B.dat("parabhaṇḍe chandarāgassa", f"{CHANDARAGA} đối với tài sản của người khác")
B.nom("sakapariggahe chandarāgo", f"{CHANDARAGA} đối với những gì mình chiếm hữu", True)    # = 2-03
B.dat("parapariggahe chandarāgassa", f"{CHANDARAGA} đối với những gì người khác chiếm hữu")
B.LEX["asaññasattānaṃ"] = ("PRE", S.MOD["asaññasattānaṃ"])  # «…pe… asaññasattānaṃ…pe…» (modifier alone)
B.ABS["dānaṃ datvā"] = "bố thí"                             # = B DANA's first verb («sau khi bố thí»)
B.CLAUSE["cetopariyañāṇena"] = f"bằng {B.CETOPARIYA}"        # = B CLAUSE_RE «bằng hiểu biết bao quát tâm, …»
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
_clause_P = B.clause


def clause(c):
    c = c.strip()
    m = re.fullmatch(r"(?P<x>.+) aniccato…pe… vipassati", c)          # «X aniccato…pe… vipassati»
    if m:
        return T3.SEE_SHORT.format(x=B.acc(m["x"])) + "…"
    m = re.fullmatch(r"(?:(?P<x>taṃ) )?ārabbha (?P<y>.+)", c)          # «taṃ ārabbha X rāgo» (two-word subject)
    if m and m["y"] in B.NOMY:
        return T3.ARABBHA_SHORT.format(x=B.ACC["taṃ"] + " " if m["x"] else "", y=B.NOMY[m["y"]])
    m = re.fullmatch(r"(?P<x>.+) ārabbha (?P<y>.+) uppajj(?:ati|anti)", c)   # B frame, multi-word / plural
    if m and m["y"] in B.NOMY:
        try:
            return f"{B.NOMY[m['y']]} sinh khởi khi lấy {B.acc(m['x'])} làm đối tượng"
        except KeyError:
            pass
    m = re.fullmatch(r"(?P<y>.+) uppajj(?:ati|anti)", c)
    if m and m["y"] in B.NOMY:
        return f"{B.NOMY[m['y']]} sinh khởi"
    return _clause_P(c)


B.clause = clause

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("aññamaññe sattārasa nissaye", "aññamaññe sattarasa, nissaye"),      # ^7-10-51 spelling + comma
    ("vicikicchāsahagato moho.(1)", "vicikicchāsahagato moho. (1)"),      # ^7-10-70 spacing
    ("( evaṃ gaṇetabbaṃ)", "(evaṃ gaṇetabbaṃ)"),                          # ^7-10-61 spacing
    ("Dassanena sadisā )", "Dassanena sadisā)"),                          # ^7-10-43 spacing
    ("missakapañhā atthi )", "missakapañhā atthi)"),                      # ^7-10-112 spacing
    ("ārammaṇūpanissayo, 51anantarūpanissayo", "ārammaṇūpanissayo, anantarūpanissayo"),   # ^7-10-88 stray «51»
    ('"uddhacca"nti', "“uddhacca”nti"), ('"sahajātaṃ, purejātaṃ"', "“sahajātaṃ, purejātaṃ”"),   # quote marks
]
SPACE_B = [("dānaṃ datvā…(", "dānaṃ datvā… (")]              # parse only: a space between «…» and a note


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return merge(t)


# ================================================================ condition chains with several dashes
COND_TOK = re.compile(rf"(?<![^\s…(])((?:na|no)?(?:{STEMS})paccayā)(?=[\s…,.;)]|$)")
TAIL_TOK = re.compile(r"…pe…|…|\([^()]*\)|[;,]|[^\s…;,()]+")
HEAD_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca(?: (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) |"
                     r"(?P<pe>…pe…) )")


def tail_render(chunk):
    out = ""
    for t in TAIL_TOK.findall(chunk):
        if t in ("…", "…pe…"):
            out += "…"
        elif t in (";", ","):
            out += t
        elif t.startswith("("):
            out += " " + T3.note03(t)
        elif t in S.NUMW:
            out += " " + CASES.format(n=S.NUMW[t])
        else:
            raise ValueError(f"unknown chain tail token {t!r} in {chunk!r}")
    return out


def peel(body):
    """split a distribution into (body, tail): trailing «…pe…», «…», notes, «; », «, » and «… N»"""
    tail = ""
    while True:
        b = body.rstrip()
        m = re.search(r"(…pe…|…|\([^()]*\)|[;,])$", b)
        if m:
            tail = b[m.start():] + tail
            body = b[:m.start()]
            continue
        m = re.search(r"(?<=…) ?(\S+)$", b)
        if m and m.group(1) in S.NUMW and m.group(1) not in ("tayo", "dve", "eko"):
            tail = " " + m.group(1) + tail
            body = b[:m.start()]
            continue
        return b, tail


def multi_sentence(s, name):
    """«A dhammaṃ paṭicca B dhammo uppajjati Xpaccayā – … Ypaccayā – … Zpaccayā… (note) Wpaccayā.»"""
    pt = C.to_paticca(s.strip(), name)
    dot = pt.endswith(".")
    core = pt[:-1] if dot else pt
    m = HEAD_RE.match(core)
    if not m:
        raise ValueError(f"no frame head: {s!r}")
    with C.vara(name):
        if m["b"]:
            head = S.FRAME.format(a=C._acc(m["a"]), b=C._nom(m["b"]), c="").rstrip()
            sep_after_head = " "
        else:
            head = cap(S.PATICCA.format(a=C._acc(m["a"]))) + "…"
            sep_after_head = " "
        rest = core[m.end():]
        toks = list(COND_TOK.finditer(rest))
        if not toks or (m["b"] and toks[0].start() != 0):
            raise ValueError(f"no condition chain: {s!r}")
        out = head + sep_after_head
        for i, tk in enumerate(toks):
            out += S.parse_abl(tk.group(1))
            end = toks[i + 1].start() if i + 1 < len(toks) else len(rest)
            chunk = rest[tk.end():end]
            if chunk.startswith(" – "):
                body, tail = peel(chunk[3:])
                out += " – " + distribution(body) + tail_render(tail)
            else:
                out += tail_render(chunk)
            if i + 1 < len(toks):
                out += " "
    out = re.sub(r" {2,}", " ", out)
    return out if out.endswith("…") or not dot else out + "."


# ================================================================ lines without the relation word / cut short
NOREL = "{a}, {b} sinh khởi {c}"                            # «A dhammaṃ B dhammo uppajjati …» (word missing)


def norel_sentence(s, name):
    """^7-10-48 «… dhammaṃ nevadassanena … dhammo uppajjati …» («paccayā» missing) / ^7-10-64 («saṃsaṭṭho»
    missing): rendered as written, without the relation word"""
    if re.search(rf"dhammaṃ (?:{T3.REL_WORDS})(?=[\s…]|$)", s):
        return None
    m = re.fullmatch(r"(?P<a>.+?) dhammaṃ (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) (?P<c>\S+paccayā)"
                     r" – (?P<d>.+?)(?P<n> \(\d+\))?", s.strip())
    if not m:
        return None
    d = m["d"]
    dot = d.endswith(".")
    d = d[:-1] if dot else d
    with C.vara(name):
        parts = A.split_sents(C.to_paticca(d + ("." if dot else ""), name))
        rendered = []
        for j, p in enumerate(parts):
            if j == 0:
                pd = p[:-1] if p.endswith(".") else p
                r = distribution(pd) + ("." if p.endswith(".") and not pd.endswith("…") else "")
            else:
                r = A.body_sentence(p)
            rendered.append(r)
        dist = " ".join(rendered)
    out = NOREL.format(a=cap(C._acc(m["a"])), b=C._nom(m["b"]), c=A.cond_chain(m["c"])) + " – " + dist
    return out + (m["n"] or "")


EXACT_LINE = {}     # filled after the helpers (keys: normalized Pāli text without the block ID)


FRAG_COUNT = re.compile(rf"(?P<a>.+?) dhammaṃ (?:{T3.REL_WORDS})… (?P<n>ekaṃ|dve)\.")


def vara_line(t, name):
    if t in EXACT_LINE:
        return EXACT_LINE[t]
    m = FRAG_COUNT.fullmatch(t)                              # «A dhammaṃ saṃsaṭṭho… ekaṃ.» (a count, not a noun)
    if m:
        with C.vara(name):
            return cap(S.PATICCA.format(a=C._acc(m["a"]))) + "… " + CASES.format(n=S.NUMW[m["n"]]) + "."
    try:
        return T3.translate_vara(t, name)
    except (ValueError, KeyError, IndexError, TypeError):
        pass
    nr = norel_sentence(t, name)
    if nr:
        return nr
    sents = A.split_sents(A.normalize(t).strip())
    out = []
    for x in sents:
        try:
            out.append(T3.translate_vara(x, name))
        except (ValueError, KeyError, IndexError, TypeError):
            out.append(multi_sentence(x, name))
    return " ".join(out)


# ----- Pañhāvāra lines
SANKHITTA_N = re.compile(r"(?P<h>.+) (?P<n>\([^()]*\)) (?P<k>tīṇi|dve|ekaṃ)\.?")


def vib_line(t):
    t = t.strip()
    for a, b in SPACE_B:
        t = t.replace(a, b)
    if t in EXACT_LINE:
        return EXACT_LINE[t]
    m = SANKHITTA_N.fullmatch(t)                             # «S O (saṃkhittaṃ) tīṇi.»
    if m:
        return (cap(T3.part_open(m["h"])) + " " + T3.note03(m["n"]) + " " + CASES.format(n=S.NUMW[m["k"]])
                + ("." if t.endswith(".") else ""))
    return T3.vib_line(t)


# ----- runs of count cases sharing one number (4-10 rule) and «sabbattha N»
def count_runs(text):
    toks = re.findall(r"…pe…|…|\([^)]*\)|[,;.]|[^\s,;.…()]+", text)
    items, i = [], 0
    while i < len(toks):
        t = toks[i]
        if S.ABL_RE.fullmatch(low(t)):
            items.append(("A", S.parse_abl(t)))
        elif A._loc(t):
            run = []
            while i < len(toks) and A._loc(toks[i]):
                k, neg = A._loc(toks[i])
                run.append(S.count_loc(k, "ekaṃ", neg).rsplit(" có ", 1)[0][len("trường hợp "):])
                i += 1
            if i < len(toks) and toks[i] in A.NUM:
                items.append(("C", f"trường hợp {join_and(run)} có {S.NUMW[toks[i]]}"))
            elif i + 1 < len(toks) and toks[i] == "sabbattha" and toks[i + 1] in A.NUM:
                items.append(("C", f"trường hợp {join_and(run)}, {A.SABBATTHA_EKAM.replace('một', S.NUMW[toks[i + 1]])}"))
                i += 1
            else:
                raise ValueError(f"condition run without a count: {text!r}")
        elif t in ",;.":
            items.append(("P", t))
        elif t.startswith("("):
            items.append(("N", T3.note03(t)))
        else:
            raise ValueError(f"unknown count token {t!r} in {text!r}")
        i += 1
    out, prev = "", None
    for typ, val in items:
        if typ in "AC":
            if prev and prev[0] in "AC":
                out += ", "
            elif prev and prev[0] in "NP":
                out += " "
            out += val
        elif typ == "P":
            out += val
        elif typ == "N":
            out += (" " if prev else "") + val
        prev = (typ, val)
    return cap(out)


def count_line(t):
    if t in EXACT_LINE:
        return EXACT_LINE[t]
    try:
        return T3.count_line_b(t)
    except (ValueError, KeyError):
        return count_runs(t)


# ================================================================ exact lines
EXACT_04 = {
    "Dassanenapahātabbahetukattikaṃ niṭṭhitaṃ.":
        f"{S.TIKA_NAME.format(x=S.TIKA_X['Dassanenapahātabbahetuka'])} {S.NITTHITA}.",
    "Pañhāvāro.": S.SECTION["Pañhāvāro"] + ".",
}
T3.EXACT_03.update(EXACT_04)


def _frag(cat_key, name="Paṭiccavāro"):
    with C.vara(name):
        return cap(S.PATICCA.format(a=S.cats_vi([cat_key])))


EXACT_LINE.update({
    # ^7-10-29 «… – arūpe bhāvanāya… tīṇi.» (the distribution cut after «bhāvanāya»; as written)
    f"{cap(BH)}aṃ dhammaṃ paṭicca {BH}o dhammo uppajjati navippayuttapaccayā – arūpe bhāvanāya… tīṇi.":
        (S.FRAME.format(a=S.cats_vi([BH + "a"]), b=S.cats_vi([BH + "a"]), c=S.cond_abl("vippayutta", True))
         + f" – {A.ARUPE}, bằng sự tu tập… {CASES.format(n=S.NUMW['tīṇi'])}."),
    # ^7-10-49 «Bhāvanāya pahātabbahetukañca…pe… tīṇi (dassanena sadisā).»
    f"{cap(BH)}añca…pe… tīṇi (dassanena sadisā).":
        f"{cap(S.cats_vi([BH + 'a']))} và… {CASES.format(n=S.NUMW['tīṇi'])} ({NOTE_04['dassanena sadisā']}).",
})


def _line_196():
    """^7-10-35 line 3: «NHaṃ dhammaṃ paccayā nevadassanena nabhāvanāya… ekaṃ (paṭiccavārasadisaṃ).
    Vatthuṃ paccayā NHā khandhā. (1)» (the second category cut after «nabhāvanāya»; the full member + «…»)"""
    with C.vara("Paccayavāro"):
        a = S.FRAME.split(" mà ")[0].format(a=S.cats_vi([NH + "a"]))
        first = f"{a} mà {S.cats_vi([NH + 'a'])}… {CASES.format(n=S.NUMW['ekaṃ'])} ({note_inner('paṭiccavārasadisaṃ')})."
        second = cap(distribution(C.to_paticca(f"vatthuṃ paccayā {NH}ā khandhā", "Paccayavāro"))) + "."
    return f"{first} {second} (1)"


EXACT_LINE[f"{cap(NH)}aṃ dhammaṃ paccayā nevadassanena nabhāvanāya… ekaṃ (paṭiccavārasadisaṃ). "
           f"Vatthuṃ paccayā {NH}ā khandhā. (1)"] = None      # filled lazily (needs the vāra templates)


# ================================================================ line driver
def build(lines, debug=False):
    out, errs = [], []
    name, pan, mode = "Paṭiccavāro", False, "vib"
    for i, line in enumerate(lines, 1):
        if not line.strip():
            out.append("")
            continue
        m = S.LINE_RE.match(line)
        h, t, sid = m["h"] or "", m["t"], m["id"] or ""
        t = normalize(t)
        try:
            if h:
                inner = t.strip("*")
                if inner in C.VARA:
                    name = inner
                if inner == "Pañhāvāro":
                    pan = True
                if pan and inner in ("Vibhaṅgavāro", "Paccanīyuddhāro"):
                    mode = "vib"
                elif pan and inner in ("Saṅkhyāvāro", "Paccayapaccanīyaṃ", "Paccayānulomapaccanīyaṃ",
                                       "Paccayapaccanīyānulomaṃ"):
                    mode = "count"
                vi = T3.heading(t, pan)
            elif t in EXACT_LINE and EXACT_LINE[t] is None:
                vi = _line_196()
            elif not pan:
                vi = vara_line(t, name).replace(",…", "…")
            elif mode == "vib":
                vi = vib_line(t)
            else:
                vi = count_line(t)
            out.append(h + close_open_ca(vi) + sid)
        except (ValueError, KeyError, IndexError, TypeError) as e:
            if not debug:
                raise
            errs.append((i, f"{type(e).__name__}: {str(e)[:260]}"))
            out.append("ERR")
    return out, errs


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [
    ("Sự si mê có sự hoài nghi đi kèm", 1), ("sự si mê có sự xao động đi kèm", 1),
    ("sự tham đắm do ý muốn", 2), ("kinh văn", 2), ("trong đời sống", 6), ("phương pháp", 3),
    ("không có gốc rễ", 1), ("có gốc rễ", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-04 cross-book asserts: {len(CROSS_BOOK)} strings found")


MODELS = ("1-01-kusalattika.md", "1-02-vedanattika.md", "1-03-vipakattika.md", "1-04-upadinnattika.md",
          "1-05-sankilitthattika.md", "2-03-dassanenapahatabbattika.md")


def check_model(pali, out_lines):
    """identical Pāli lines (IDs aside) in finished triplet chapters must have identical Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)                 # noqa: E731
    model = {}
    for name in MODELS:
        pv = S.OUT_DIR / name
        if not pv.exists():
            continue
        mp = (S.PALI_DIR / name).read_text(encoding="utf-8").split("\n")
        mv = pv.read_text(encoding="utf-8").split("\n")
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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  2-04: {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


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
    C.check_cross_book()
    B.check_cross_book_b()
    T3.check_cross_book()
    E.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, "2-04")
    for p, v in zip([x for x in pali if x.strip()], [x for x in text.split("\n") if x.strip()]):
        if " là là " in v or "sinh khởi sinh khởi" in v or "sinh sinh" in v or OPEN_CA in v:
            probs.append(f"doubled word / marker: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
    for p in probs[:80]:
        print("PROBLEM", p)
    if BUILDER_2_03.exists():
        print("build_2-03_vi.py exists: compare its shared new frames (see notes-2-04.md)")
    if probs or diff:
        sys.exit(1)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments")
    print("line checks: OK")


if __name__ == "__main__":
    main()
