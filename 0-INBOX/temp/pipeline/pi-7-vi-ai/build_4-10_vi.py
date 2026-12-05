# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-10-dukatika-sarammanaduka.md (pairs 55 … 68 of the Mahantaraduka with
the Kusalattika).

SETTER of the DUKATIKA COMBINED CATEGORIES (pair member + triplet member: sārammaṇaṃ kusalaṃ dhammaṃ, sārammaṇo
kusalo dhammo, sārammaṇassa kusalassa dhammassa …). Other Dukatika chapters (4-02 … 4-14) import:

    import sys; sys.path.insert(0, r"D:\\Work\\OpenPecha\\abhidhamma-rails\\0-INBOX\\temp\\pipeline\\pi-7-vi-ai")
    import importlib; D = importlib.import_module("build_4-10_vi")
    D.dukatika_noun(d_vi, t_vi)   -> «hiện tượng vừa <pair member> vừa <triplet member>» (see the rule below)
    D.DUKATIKA_HEAD               -> «<Bộ đôi về X> với <bộ ba về Y>» (Sārammaṇaduka-kusalattikaṃ)
    D.duka_name(key)              -> «Bộ đôi về …» for the pair keys in PAIR

Mirror of the Tikaduka setter 4-16 (coordinator decision): «hiện tượng vừa <D> vừa <T>», both members verbatim from
the pi-1 matrix (after «Các hiện tượng »), Pāli order (pair first). Family A (build_1-01A_vi) and the sample
(build_sample_vi) are imported; their tables are extended at run time only. Importing writes nothing; run
    python -I -X utf8 -B build_4-10_vi.py
to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
CH = "4-10-dukatika-sarammanaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ combined categories (Dukatika setter)
COMBINED_PRED = "vừa {d} vừa {t}"                         # pair member first, then triplet member (Pāli order)
COMBINED_NOUN = S.CAT_NOUN                                # «hiện tượng {a}»
STACKED = "{t} {d}"                                        # negated compound pair member (see dukatika_pred)


def dukatika_pred(d, t):
    """«vừa có đối tượng vừa thiện».
    A pair member that is itself «vừa X vừa Y» (pi-1) merges into one chain, as in 4-16:
        «vừa hòa lẫn với tâm, vừa do tâm sinh ra, vừa thiện».
    A NEGATED compound member (pi-1 «không phải vừa X vừa Y») cannot sit inside «vừa … vừa …» (the negation would
    cover the triplet member too): the triplet member then goes right after «hiện tượng» and the pair member follows
    unchanged: «thiện không phải vừa hòa lẫn với tâm vừa do tâm sinh ra»."""
    if d.startswith("vừa "):
        return d.replace(" vừa ", ", vừa ") + ", vừa " + t
    if d.startswith("không phải vừa "):
        return STACKED.format(t=t, d=d)
    return COMBINED_PRED.format(d=d, t=t)


def dukatika_noun(d, t):
    return COMBINED_NOUN.format(a=dukatika_pred(d, t))


# triplet members (sample CAT = pi-1 ^1-M1-1)
TRI = dict(S.CAT)
TRI_FORM = {}
for _c in TRI:
    _st = _c[:-1]
    for _f, _case in ((_st + "aṃ", "acc"), (_st + "añca", "acc"), (_st + "o", "nom"), (_st + "assa", "gen")):
        TRI_FORM[_f] = (_c, _case)

# pair members of this chapter: pi-1 matrix ^1-M2-55 … ^1-M2-68 after «Các hiện tượng » (and ^1-M2-7 sappaccaya)
SS = "vừa hòa lẫn với tâm vừa do tâm sinh ra"            # pi-1 ^1-M2-63
PAIR = {
    "sārammaṇa": "có đối tượng", "anārammaṇa": "không có đối tượng",
    "citta": "là tâm", "nocitta": "không phải là tâm",
    "cetasika": "là yếu tố đồng hành với tâm", "acetasika": "không phải là yếu tố đồng hành với tâm",
    "cittasampayutta": "gắn liền với tâm", "cittavippayutta": "không gắn liền với tâm",
    "cittasaṃsaṭṭha": "hòa lẫn với tâm",
    "nocittasaṃsaṭṭha": "không hòa lẫn với tâm",         # Pāli here no-cittasaṃsaṭṭha (pi-1 cittavisaṃsaṭṭha, same words)
    "cittasamuṭṭhāna": "do tâm sinh ra", "nocittasamuṭṭhāna": "không do tâm sinh ra",
    "cittasahabhū": "cùng tồn tại với tâm", "nocittasahabhū": "không cùng tồn tại với tâm",
    "cittānuparivatti": "vận hành theo tâm", "nocittānuparivatti": "không vận hành theo tâm",
    "cittasaṃsaṭṭhasamuṭṭhāna": SS, "nocittasaṃsaṭṭhasamuṭṭhāna": "không phải " + SS,
    "cittasaṃsaṭṭhasamuṭṭhānasahabhū": SS + " vừa cùng tồn tại với tâm",
    "nocittasaṃsaṭṭhasamuṭṭhānasahabhū": "không phải " + SS + " vừa cùng tồn tại với tâm",
    "cittasaṃsaṭṭhasamuṭṭhānānuparivatti": SS + " vừa vận hành theo tâm",
    "nocittasaṃsaṭṭhasamuṭṭhānānuparivatti": "không phải " + SS + " vừa vận hành theo tâm",
    "ajjhattika": "thuộc phần bên trong", "bāhira": "thuộc phần bên ngoài",
    "upādā": "phái sinh", "noupādā": "không phải là phái sinh",
    "upādinna": "do nghiệp tạo ra", "anupādinna": "không do nghiệp tạo ra",
    "sappaccaya": "có điều kiện",                         # pi-1 ^1-M2-7 (only in the notes: «sappaccayaṃ kusalaṃ»)
}


def _pair_forms(key):
    """(acc, nom, gen) case forms of a pair stem"""
    if key.endswith("upādā"):
        return (key, key, key)                            # indeclinable
    if key.endswith("bhū"):
        st = key[:-1]
        return (st + "uṃ", key, st + "uno")
    if key.endswith("vatti"):
        return (key + "ṃ", key[:-1] + "ī", key + "no")
    st = key[:-1]
    return (st + "aṃ", st + "o", st + "assa")


PAIR_FORM = {}
for _p in PAIR:
    for _f, _case in zip(_pair_forms(_p), ("acc", "nom", "gen")):
        PAIR_FORM.setdefault(_f, {})[_case] = _p


def comb_list(text, case):
    """'Sārammaṇaṃ abyākatañca anārammaṇaṃ abyākatañca' / 'citto kusalo ca nocitto kusalo ca' / 'cittassa kusalassa'
    -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
    toks = [low(t) for t in text.split() if t != "ca"]
    if len(toks) % 2:
        raise ValueError(f"odd category words in {text!r}")
    items = []
    for pw, tw in zip(toks[::2], toks[1::2]):
        if pw not in PAIR_FORM or case not in PAIR_FORM[pw]:
            raise ValueError(f"unknown pair word {pw!r} ({case}) in {text!r}")
        if tw not in TRI_FORM or TRI_FORM[tw][1] != case:
            raise ValueError(f"unknown triplet word {tw!r} ({case}) in {text!r}")
        items.append(dukatika_noun(PAIR[PAIR_FORM[pw][case]], TRI[TRI_FORM[tw][0]]))
    return join_and(items)


def pair_noun(word, case):
    """pair member alone (notes): cittasamuṭṭhāno / nocittasamuṭṭhānassa -> «hiện tượng (không) do tâm sinh ra»"""
    return COMBINED_NOUN.format(a=PAIR[PAIR_FORM[low(word)][case]])


# ================================================================ headings
DUKATIKA_HEAD = "{d} với {t}"                    # Sārammaṇaduka-kusalattikaṃ (terms: X-Ytikaṃ «… với …»)


def duka_x(key):
    """matrix pair word for «Bộ đôi về …»: a «là N» member gives the noun N (citta «tâm»), any other member
    «những gì <member>» (as the sample's TIKA_X and 4-16's DUKA_X)"""
    d = PAIR[key]
    return d[len("là "):] if d.startswith("là ") else "những gì " + d


def duka_name(key):
    return S.DUKA_NAME.format(x=duka_x(key))


def dukatika_name(text):
    m = re.fullmatch(r"(?P<d>\S+?)duka-(?P<t>\S+?)t?tikaṃ", text)
    if not m or low(m["d"]) not in PAIR:
        return None
    return DUKATIKA_HEAD.format(d=duka_name(low(m["d"])), t=low(S.translate_heading_text(cap(m["t"]) + "ttikaṃ")))


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «55-1. …», «1-7. …» digits stay
    if m:
        return m["num"] + heading(m["t"])
    if text == "Paṭiccavārādi":
        return S.ADI.format(x=S.SECTION["Paṭiccavāro"])             # = 4-16
    if text == "Hetuārammaṇapaccayādi":
        return S.ADI.format(x=cap(S.cond_name("hetu")) + ", " + S.cond_name("ārammaṇa"))   # = 4-16
    m = re.fullmatch(r"(?P<a>\S+?)-(?P<b>\S+?)-(?P<c>\S+?)paccayā", text)   # Hetu-ārammaṇa-adhipatipaccayā
    if m:
        return cap(join_and(S._cond_noun(m[x] + "paccayo") for x in "abc"))
    t = dukatika_name(text)
    if t:
        return t
    return A.translate_heading(text)


CLOSE = "{x} " + S.NITTHITA + "."
CLOSE_X = {"Mahantaradukakusalattikaṃ":
           DUKATIKA_HEAD.format(d=S.translate_heading_text("Mahantaradukaṃ"),
                                t=low(S.translate_heading_text("Kusalattikaṃ")))}

# ================================================================ terms of the pañhā lines (= family B, build_1-01B_vi)
# harmonise 2026-11-27: the provisional forms «đối tượng chủ đạo», «yếu tố chủ đạo cùng sinh», «đối tượng / chỗ dựa
# sinh trước», «sự kết hợp» replaced by family B's LABELS / GHAT_H (checked against build_1-01B_vi in main())
ADHI_PURE = {
    "ārammaṇādhipati": "chủ đạo theo đối tượng",       # = B.LABELS
    "sahajātādhipati": "chủ đạo theo sự cùng sinh",
    "ārammaṇapurejātaṃ": "sinh trước theo đối tượng",
    "vatthupurejātaṃ": "sinh trước theo chỗ dựa",
}
GHATANA = "các kết hợp"                               # ghaṭanā / ghaṭane (= low(B.GHAT_H); 4-13 «trong các kết hợp»)
GAMANA = "hướng đi"                                   # gamanā
REF_CAT = "phần về những gì {p}"                      # sappaccayaṃ kusalaṃ (a section named by its category)
KATABBA = "nên được làm"                              # kātabbaṃ / kattabbaṃ / kātabbā / kātabbo (harmonise: majority form, = C)
VITTHARETABBA = "nên được trình bày chi tiết"         # vitthāretabbaṃ / -o (family A)
CASES = "{n} trường hợp"                              # «… tīṇi.» after a frame (= A.TINI / 2-09)

# ================================================================ notes
SAHAJATA = low(S.SECTION["Sahajātavāro"])
BOTH_VARA = f"cả {SAHAJATA}… lẫn {{b}}"               # Sahajātavārampi…pe… Xvārampi (= 4-16 «Cả … lẫn …»)
BOTH_IN = f"cả trong {SAHAJATA}… lẫn trong {low(S.SECTION['Pañhāvāro'])}"   # Sahajātavārepi…pe… pañhāvārepi
SAMPAY = low(S.SECTION["Sampayuttavāro"])
PANHAV = low(S.SECTION["Pañhāvāro"])
KUSALA_TIKA = low(S.translate_heading_text("Kusalattikaṃ"))
MODES4 = (f"cả {low(S.PACCAYA_MODE['Anulomaṃ'])}, {low(S.PACCAYA_MODE['Paccanīyaṃ'])}, "
          f"{low(S.PACCAYA_MODE['Anulomaṃ'])} rồi nghịch lẫn {low(S.PACCAYA_MODE['Paccanīyaṃ'])} rồi thuận")
KABALI = "thức ăn trong vai trò dưỡng chất"           # kabaḷīkāro āhāro (pi-1 / sample)
RUPAJIVITA = "năng lực sống thuộc vật chất"           # rūpajīvitindriyaṃ (sample)
SAHA_ADHI = ADHI_PURE["sahajātādhipati"]
NAHETU_CASE = "trường hợp " + S.cond_neg_name("hetu").replace("phần ", "", 1)   # nahetuyā (= A count form)


def _ref(x):
    """reference inside «…sadisaṃ» / «yathā …»"""
    if x == "kusalattika":
        return KUSALA_TIKA
    if x == "abyākata":
        return low(S.PADA.format(x=S.CAT["abyākata"]))
    m = re.fullmatch(r"(?P<d>\S+?)duka(?P<t>kusala|akusala|abyākata)?", x)
    if m and m["d"] in PAIR:
        dn = low(duka_name(m["d"]))
        return f"{low(S.PADA.format(x=S.CAT[m['t']]))} của {dn}" if m["t"] else dn
    for t in TRI:                                     # «sappaccayakusala» = sappaccaya + kusala (not -ay + akusala)
        if x.endswith(t) and x[:-len(t)] in PAIR:
            return REF_CAT.format(p=dukatika_pred(PAIR[x[:-len(t)]], S.CAT[t]))
    raise ValueError(f"unknown reference: {x!r}")


CLAUSE = {   # lower-case Pāli clause (no final dot) -> Vietnamese
    "saṃkhittaṃ": low(A.SAMKHITTA[:-1]),
    "sabbe kātabbā": f"tất cả đều {KATABBA}",
    "sahajātavārādi vitthāretabbo": f"{low(S.ADI.format(x=S.SECTION['Sahajātavāro']))} {VITTHARETABBA}",
    "sahajātavārampi…pe… sampayuttavārampi vitthāretabbaṃ": BOTH_VARA.format(b=SAMPAY) + f" đều {VITTHARETABBA}",
    "sahajātavārampi…pe… pañhāvārampi vitthāretabbaṃ": BOTH_VARA.format(b=PANHAV) + f" đều {VITTHARETABBA}",
    "sahajātavārampi…pe… pañhāvārampi kātabbaṃ": BOTH_VARA.format(b=PANHAV) + f" đều {KATABBA}",
    "sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ": f"{BOTH_IN}, {A.SABBATTHA_EKAM}",   # = 4-16
    "sahajātavārepi…pe… pañhāvārepi ekaṃ sappaccayakusalasadisaṃ":
        f"{BOTH_IN} đều có một, giống như {_ref('sappaccayakusala')}",
    "nahetuyāpi kattabbaṃ": f"{NAHETU_CASE} cũng {KATABBA}",
    "yathā kusalanayaṃ evaṃ nahetupaccayampi kātabbaṃ":
        f"như phương pháp về {S.CAT['kusala']}, {S.cond_neg_name('hetu')} cũng {KATABBA} như vậy",
    "yathā cittasampayuttadukaṃ abyākatasadisaṃ":
        f"như {_ref('cittasampayuttaduka')}, giống như {_ref('abyākata')}",
    "yathā cetasikadukamūlā tīṇi gamanā, evaṃ imepi tīṇi gamanā kātabbā":
        f"như ba {GAMANA} khởi đầu từ {_ref('cetasikaduka')}, ba {GAMANA} này cũng {KATABBA} như vậy",
    "yathā mahantaraduke cetasikadukakusalasadisaṃ, tattakā eva pañhā":
        f"như trong {low(S.translate_heading_text('Mahantaradukaṃ'))}, giống như {_ref('cetasikadukakusala')}, "
        f"chỉ có chừng ấy {A.PANHA}",
    "yathā sappaccayaṃ kusalaṃ, evaṃ vitthāretabbaṃ": low(A.YATHA.format(x=_ref("sappaccayakusala"), s="")[1:-2]),
    "yathā sappaccayaṃ akusalaṃ, evaṃ kātabbaṃ": f"như {_ref('sappaccayaakusala')}, {KATABBA} như vậy",
    ("yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi gaṇitaṃ, "
     "evaṃ gaṇetabbaṃ"):
        f"như trong {KUSALA_TIKA}, {MODES4} của {PANHAV} đã được đếm, nên đếm như vậy",
    "ādimhi tīṇi, sahajātādhipati, majjhimesu tīsu majjhimānulomikāyeva pañhā, sahajātādhipati,":
        f"ở đầu có ba, {SAHA_ADHI}, ở ba trường hợp giữa chỉ có những {A.PANHA} thuận theo phần giữa, {SAHA_ADHI},",
    "ettha chasu sahajātādhipati": f"ở đây, trong sáu trường hợp là {SAHA_ADHI}",
    "cittasamuṭṭhānamūlaṃ nocittasamuṭṭhānassa kabaḷīkāro āhāro kātabbo":
        f"trong {low(S.CHAIN_FROM.format(c=pair_noun('cittasamuṭṭhāno', 'nom')))}, {KABALI} cho "
        f"{pair_noun('nocittasamuṭṭhānassa', 'gen')} {KATABBA}",
    "nocittasamuṭṭhāno cittasamuṭṭhānassa kabaḷīkāro āhāro ghaṭane majjhe kabaḷīkāro āhāro":
        f"{pair_noun('nocittasamuṭṭhāno', 'nom')} cho {pair_noun('cittasamuṭṭhānassa', 'gen')} là {KABALI}, "
        f"trong {GHATANA}, ở giữa là {KABALI}",
    "rūpajīvitindriyaṃ ekaṃ": f"{RUPAJIVITA} có một",
    "ajjhattiko bāhirassa gamanakāle sahajātādhipati, majjhe tīsupi sahajātādhipati":
        f"khi đi từ {pair_noun('ajjhattiko', 'nom')} đến {pair_noun('bāhirassa', 'gen')} thì là {SAHA_ADHI}, "
        f"ở giữa, trong cả ba trường hợp cũng là {SAHA_ADHI}",
    "ārammaṇapurejātampi vatthupurejātampi":
        f"cả {ADHI_PURE['ārammaṇapurejātaṃ']} lẫn {ADHI_PURE['vatthupurejātaṃ']}",
    "tiṇṇannaṃ kabaḷīkāro āhāro": f"{KABALI} cho ba trường hợp",
    "tiṇṇannaṃ rūpajīvitindriyaṃ": f"{RUPAJIVITA} cho ba trường hợp",
    "paṭhame dvepi adhipatī, dvīsu sahajātādhipati":
        f"ở trường hợp đầu có cả hai yếu tố chủ đạo, ở hai trường hợp là {SAHA_ADHI}",
    "dve pañhā": f"hai {A.PANHA}",
    "ārammaṇapurejātaṃyeva, ghaṭanā dve, ārammaṇapurejātampi vatthupurejātampi":
        f"chỉ có {ADHI_PURE['ārammaṇapurejātaṃ']}, {GHATANA} có hai, cả {ADHI_PURE['ārammaṇapurejātaṃ']} lẫn "
        f"{ADHI_PURE['vatthupurejātaṃ']}",
}


def clause(c):
    key = low(c)
    if key in CLAUSE:
        v = CLAUSE[key]
    else:
        m = re.fullmatch(r"sabbattha (?P<n>\S+)", key)
        m2 = re.fullmatch(r"(?P<x>\S+?)sadisaṃ(?P<v> vitthāretabbaṃ)?(?: (?P<rest>.+))?", key)
        m3 = re.fullmatch(r"(?P<d>\S+?)mūlake (?P<n>\S+)", key)
        if m and m["n"] in S.NUMW:
            v = f"ở mọi chỗ đều có {S.NUMW[m['n']]}"          # = A.SABBATTHA_EKAM for ekaṃ
        elif m2 and not (m2["v"] and m2["rest"]):
            r = _ref(m2["x"])
            if m2["v"]:
                v = f"{VITTHARETABBA} giống như {r}"
            elif m2["rest"]:
                v = f"giống như {r}, {clause(m2['rest'])}"
            else:
                v = f"giống như {r}"
        elif m3 and m3["d"] in PAIR and m3["n"] in S.NUMW:
            v = (f"trong {low(S.CHAIN_FROM.format(c=COMBINED_NOUN.format(a=PAIR[m3['d']])))} "
                 f"có {S.NUMW[m3['n']]}")
        else:
            raise ValueError(f"unknown note clause: {c!r}")
    return cap(v) if c[:1].isupper() else v


def note_inner(t):
    t = t.strip()
    sents = re.split(r"(?<=\.) ", t)
    if len(sents) > 1:
        return " ".join(note_inner(x) for x in sents)
    dot = "." if t.endswith(".") else ""
    core = t[:-1] if dot else t
    try:
        return clause(core) + dot
    except ValueError:
        if ", " not in core:
            raise
    return ", ".join(clause(x) for x in core.split(", ")) + dot


def note(t):
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", t)
    if not m:
        raise ValueError(f"not a note: {t!r}")
    return f"({note_inner(m['i'])}){m['d']}"


# ================================================================ body sentences
A.X_ADJ.setdefault("upādinne", PAIR["upādinna"])     # «upādinne khandhe» = «các khối do nghiệp tạo ra» (^7-44-100)
FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) "
                      r"(?P<c>\S+paccayā)(?: – (?P<d>.+))?")
PANHA_RE = re.compile(r"(?P<s>.+?) dhammo (?P<o>.+?) dhammassa (?P<k>\S+)paccayena paccayo(?: – (?P<d>.+))?")
NOTE_TAIL = re.compile(r"(?P<body>.+?) \((?P<n>[^()]+)\)")


def body_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return note(s)
    dot = s.endswith(".")
    core = s[:-1] if dot else s
    tail = ""
    m = NOTE_TAIL.fullmatch(core)
    if m:                                             # «… hetupaccayā (yathā …)» / «… tīṇi (saṃkhittaṃ)»
        core, tail = m["body"], " (" + note_inner(m["n"]) + ")"
    count = ""
    m = re.fullmatch(r"(?P<c>.+)… (?P<n>\S+)", core)
    if m and m["n"] in S.NUMW:                        # «…paccayā… tīṇi» / «…paccayo… ekaṃ»
        core, count = m["c"], "… " + CASES.format(n=S.NUMW[m["n"]])
    m = FRAME_RE.fullmatch(core)
    if m:
        b = comb_list(m["b"], "nom")
        if re.search(r"(?:sinh khởi|sinh ra|sinh)$", b):   # comma rule (5-03 / 4-18; harmonise 2026-11-27): no «sinh sinh»
            b += ","
        out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=b, c=A.cond_chain(m["c"]))
        if m["d"]:
            out += " – " + A.distribution(m["d"])
    else:
        m = PANHA_RE.fullmatch(core)
        if not m:
            raise ValueError(f"unmatched sentence: {s!r}")
        out = cap(S.GIVES.format(s=comb_list(m["s"], "nom"), x=S.COND[low(m["k"])],
                                 o=S._dat([comb_list(m["o"], "gen")])))      # = 4-16
        if m["d"]:
            out += " – " + ", ".join(ADHI_PURE[x] for x in m["d"].split(", "))
    return out + count + tail + ("." if dot else "")


def body_line(t):
    return " ".join(body_sentence(x) for x in A.split_sents(t.strip()))


# ================================================================ count lines (A's rules + runs of conditions)
def translate_count_line(text):
    toks = re.findall(r"…pe…|…|\([^)]*\)|[,;.]|[^\s,;.…()]+", text)
    items, i = [], 0
    while i < len(toks):
        t = toks[i]
        if S.ABL_RE.fullmatch(low(t)):
            items.append(("A", S.parse_abl(t)))
        elif A._loc(t):
            run = []                                  # «sahajāte aññamaññe nissaye pañca» / «kamme…pe…»
            while i < len(toks) and A._loc(toks[i]):
                k, neg = A._loc(toks[i])
                run.append(S.count_loc(k, "ekaṃ", neg).rsplit(" có ", 1)[0][len("trường hợp "):])
                i += 1
            if i < len(toks) and toks[i] in A.NUM:
                items.append(("C", f"trường hợp {join_and(run)} có {S.NUMW[toks[i]]}"))
            else:
                if len(run) != 1:
                    raise ValueError(f"condition run without a count: {text!r}")
                items.append(("C", f"trường hợp {run[0]}"))       # «kamme…pe… magge nava»
                i -= 1
        elif t in ("…pe…", "…"):
            items.append(("E", "…"))
        elif t in ",;.":
            items.append(("P", t))
        elif t.startswith("("):
            items.append(("N", f"({note_inner(t[1:-1])})"))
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


def text_line(t):
    t = A.normalize(t)
    m = re.fullmatch(r"(?P<x>\S+) niṭṭhitaṃ\.", t)
    if m:
        return CLOSE.format(x=CLOSE_X[m["x"]])
    if "dhammaṃ paṭicca" in t or "paccayena paccayo" in t:
        return body_line(t)
    return translate_count_line(t)


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build():
    lines = S.read_pali(CH).splitlines()
    out = [translate_line(l) if l.strip() else "" for l in lines]
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text))


# ================================================================ cross-book asserts
CROSS_BOOK = [(f"Các hiện tượng {d}.", 1) for d in PAIR.values()] + [
    ("Bộ đôi xen giữa lớn", 1), ("Bộ đôi về thế gian", 2), ("vừa là gốc rễ vừa có gốc rễ", 1),
    ("thức ăn trong vai trò dưỡng chất", 1), ("năng lực sống", 1), ("yếu tố chủ đạo", 1), ("phương pháp", 3),
    ("đã hoàn tất", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    # a matrix member ends with «.» or with a variant bracket (^1-M2-68 «… do nghiệp tạo ra [khác chính tả …]»)
    missing = [(s, b) for s, b in CROSS_BOOK
               if s not in texts[b] and not (s.endswith(".") and s[:-1] + " [" in texts[b])]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"4-10 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    check_cross_book()
    assert dukatika_noun("có đối tượng", "thiện") == "hiện tượng vừa có đối tượng vừa thiện"   # coordinator example
    B = importlib.import_module("build_1-01B_vi")     # family B labels (harmonise 2026-11-27)
    assert all(ADHI_PURE[k] == B.LABELS[k] for k in ADHI_PURE) and GHATANA == low(B.GHAT_H)
    pali, text = build()
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([l for l in pali if l.strip()], [l for l in text.splitlines() if l.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert len(text.splitlines()) == len(pali)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
