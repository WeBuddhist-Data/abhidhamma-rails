# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-18-paccaniyanuloma-tikaduka.md (Dhammapaccanīyānulome tikadukapaṭṭhānaṃ).

The paccanīyānuloma division frames of 5-15 (build_5-15_vi: REL frames, SINH_END comma rule, CLOSE), extended to pairs
by 5-16 and to the Dukatika by 5-17 (build_5-17_vi: sentence / piece / pañhā / count / note handlers, used here as
they are), with the Tikaduka combined categories: a NEGATED triplet + pair member is the basis, a POSITIVE triplet +
pair member arises.
    na<T> na<D> dhammaṃ paccayā / paṭicca <T'> <D'> dhammo uppajjati Xpaccayā
        = «Lấy / Tùy thuộc vào hiện tượng vừa không phải loại <T> vừa không phải loại <D> (làm điều kiện) mà
           hiện tượng vừa <T'> vừa <D'> sinh khởi do điều kiện X»
negated side = 5-06 (build_5-06_vi.comb_list: triplet member first, 5-03 / 5-04 negation of each member, three members
               merged into one chain, stacked pairs keep their first word un-negated, a negated compound pair member
               «… cũng không phải loại vừa … vừa …», «no» = «na»);
positive side = 4-16 / 4-15 (build_4-16_vi.combined_pred «hiện tượng vừa <triplet member> vừa <pair member>», merged
               chains), the triplet members = 5-15 POS_VI (pi-1), the pair members = the pi-1 wording of build_5-02_vi
               (5-17 POS_PAIR); a negated compound pair member (pi-1 «không phải vừa X vừa Y») follows the triplet
               member without «vừa» (4-10 exception, = 5-17's rendering of the same two members);
pañhā lines = family B (build_1-01B_vi.gives through 5-17's panha: «cho A và B» for «A-assa ca B-assa ca dhammassa»);
count lines = family B (count_line), runs of conditions sharing a count = 4-10;
headings = 5-06 (Tikaduka heading «<Bộ ba về …> với <bộ đôi về …>», its triplet and pair names), 5-15 («Cặp …»).
5-17's handlers are re-pointed in memory at this chapter's category parsers; no other file changes.

Importing writes nothing; run
    python -I -X utf8 -B build_5-18_vi.py            builds the chapter
    python -I -X utf8 -B build_5-18_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import re
import sys
import unicodedata

HERE = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")         # family A
B = importlib.import_module("build_1-01B_vi")         # family B (pañhā frame, count lines)
P = importlib.import_module("build_5-15_vi")          # the paccanīyānuloma division setter
M17 = importlib.import_module("build_5-17_vi")        # the same division with the Dukatika (closest model)
M16 = M17.M16                                         # build_5-16_vi (pairs)
E6 = importlib.import_module("build_5-06_vi")         # negated Tikaduka (paccanīya tikaduka)
T = importlib.import_module("build_4-16_vi")          # Tikaduka setter (positive combined form, headings)
D = M17.D                                             # build_4-10_vi (Dukatika; count runs, negated-compound rule)
N4 = M17.N4                                           # build_5-04_vi (negated pair members, pair headings)
B5 = M17.B5                                           # build_5-03_vi (negated triplet members, triplet headings)
M2 = M17.M2                                           # build_5-02_vi (positive pair members, pi-1 wording)

CH = "5-18-paccaniyanuloma-tikaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ division heading and closing (5-15 pattern)
DIV_PALI = "Dhammapaccanīyānulome tikadukapaṭṭhānaṃ"
DIVISION = S.translate_heading_text(DIV_PALI)
CLOSE_DIVISION = P.CLOSE.format(x=DIVISION)
assert DIVISION == P.DIVISION.replace("theo bộ ba", "theo bộ ba với bộ đôi") == \
    "Các quan hệ điều kiện theo bộ ba với bộ đôi trong chiều nghịch rồi thuận theo hiện tượng"

# ================================================================ negated basis (5-06, extended in memory)
NEG_ADD = {
    # «… naahetukañceva na ca hetuṃ» (^7-72-6, as written: the second word has no extra «na»): pi-1 «na ca hetu»
    # «không phải là gốc rễ» un-negated (as a stacked first word, 5-04 / 5-06 HEAD_F)
    "na ca hetuṃ": N4.HEAD_FORM["nahetuṃ"][0],
    # «… nana ca hetuṃ» (^7-72-60 / 61) = na + «na ca hetuṃ» = nanahetuṃ (= 5-06 «nano ca āsavaṃ» = nanoāsavaṃ)
    "nana ca hetuṃ": E6.PAIR_F["nanahetuṃ"],
}
# «no» = «na» before a pair word (5-06 rule): nocittaṃ «không phải loại tâm» … (= 5-17 Nocittaṃ / Noupādā)
for _no, _na in (("nocittaṃ", "nacittaṃ"), ("noupādā", "naupādā"), ("nocittasamuṭṭhānaṃ", "nacittasamuṭṭhānaṃ"),
                 ("nocittasahabhuṃ", "nacittasahabhuṃ"), ("nocittānuparivattiṃ", "nacittānuparivattiṃ"),
                 ("nocittasaṃsaṭṭhasamuṭṭhānaṃ", "nacittasaṃsaṭṭhasamuṭṭhānaṃ"),
                 ("nocittasaṃsaṭṭhasamuṭṭhānasahabhuṃ", "nacittasaṃsaṭṭhasamuṭṭhānasahabhuṃ"),
                 ("nocittasaṃsaṭṭhasamuṭṭhānānuparivattiṃ", "nacittasaṃsaṭṭhasamuṭṭhānānuparivattiṃ")):
    NEG_ADD[_no] = E6.PAIR_F[_na]
# na + a pi-1 member that is itself negative keeps that member (5-04 rule): nanoX «không phải loại <pi-1 noX>»
_NANO = {"nanocittaṃ": "nocitt", "nanoupādā": "noupādā", "nanocittasamuṭṭhānaṃ": "nocittasamuṭṭhān",
         "nanocittasahabhuṃ": "nocittasahabh", "nanocittānuparivattiṃ": "nocittānuparivatt",
         "nanocittasaṃsaṭṭhasamuṭṭhānaṃ": "nocittasaṃsaṭṭhasamuṭṭhān",
         "nanocittasaṃsaṭṭhasamuṭṭhānasahabhuṃ": "nocittasaṃsaṭṭhasamuṭṭhānasahabh",
         "nanocittasaṃsaṭṭhasamuṭṭhānānuparivattiṃ": "nocittasaṃsaṭṭhasamuṭṭhānānuparivatt"}
for _f, _st in _NANO.items():
    NEG_ADD[_f] = E6.neg(M2.MEM[_st][1])
NEG_ADD["nacittavisaṃsaṭṭhaṃ"] = E6.neg(M2.MEM["cittavisaṃsaṭṭh"][1])
NEG_ADD["nakenaci naviññeyyaṃ"] = M17._KNV          # na + pi-1 «kenaci naviññeyya» (5-04 rule, = 5-17)
# ^7-72-64 «nanasanidassano» (as written: na + «nasanidassana», not a pi-1 member): the negation of 5-04's
# «nasanidassana» «không phải loại thấy được» (reported in notes-5-18.md)
NASANIDASSANA = N4.NEG_FORM["nasanidassano"][0]
NEG_ADD["nanasanidassano"] = E6.neg(NASANIDASSANA)
for _f, _v in NEG_ADD.items():
    assert E6.PAIR_F.get(_f, _v) == _v, (_f, E6.PAIR_F[_f], _v)
    E6.PAIR_F[_f] = _v
E6._KEYS = sorted(set(E6.TRI_F) | set(E6.PAIR_F) | set(E6.HEAD_F) | {"ca"}, key=len, reverse=True)
assert NEG_ADD["nanoupādā"] == "không phải loại không phải là phái sinh"
DOUBLE_NEG_OK = "không phải loại không phải loại thấy được"      # the one as-written double «na» (^7-72-64)
assert NEG_ADD["nanasanidassano"] == DOUBLE_NEG_OK


def neg_list(text):
    return E6.comb_list(text)


# ================================================================ positive arising (4-16 form)
POS_PAIR = {c: dict(M17.POS_PAIR[c]) for c in M17.POS_PAIR}   # pi-1 pair members (5-02) + 5-17's additions
POS_PAIR["gen"]["nasanidassanassa"] = NASANIDASSANA            # ^7-72-64 dative, as written (5-04 negation)
TRI_POS = dict(M17.TRI_POS)                                    # pi-1 triplet members (5-15 POS_VI)
for _f in ("vipākadhamma", "nevavipākanavipākadhamma"):        # «vipākadhammadhammo hetu» (triplet word glued)
    TRI_POS[_f + "dhammo"] = P.POS_VI[P.FORMS[_f][0]]


def tikaduka_pred(t, d):
    """«vừa <T> vừa <D>» (4-16, merged when <D> is «vừa X vừa Y»); a negated compound pair member (pi-1 «không phải
    vừa X vừa Y») follows the triplet member directly (4-10 exception: the negation must not cover <T>)"""
    if d.startswith("không phải vừa "):
        return D.STACKED.format(t=t, d=d)
    return T.combined_pred(t, d)


def tikaduka_noun(t, d):
    return T.COMBINED_NOUN.format(a=tikaduka_pred(t, d))


def pos_items(text, case):
    """'akusalo nahetu ca abyākato nahetu ca' -> [«hiện tượng vừa bất thiện vừa không phải là gốc rễ», …]
    every item = one triplet phrase + one pair phrase (+ «ca»)"""
    words = M2._norm(text).split()
    table = POS_PAIR[case]
    results = set()

    def rec(i, acc):
        if i == len(words):
            results.add(tuple(acc))
            return
        for j in range(i + 1, len(words) + 1):
            tk = " ".join(words[i:j])
            if tk not in TRI_POS:
                continue
            for k in range(j + 1, len(words) + 1):
                pk = " ".join(words[j:k])
                if pk not in table:
                    continue
                noun = tikaduka_noun(TRI_POS[tk], table[pk])
                if k < len(words) and words[k] == "ca":
                    rec(k + 1, acc + [noun])
                rec(k, acc + [noun])

    rec(0, [])
    if len(results) != 1:
        raise ValueError(f"{len(results)} readings of {text!r} ({case}): {sorted(results)[:3]}")
    return list(results.pop())


def pos_list(text, case="nom"):
    return join_and(pos_items(text, case))


# 5-17's frame / pañhā / fragment handlers, re-pointed at this chapter's categories (in memory)
M17.neg_list = neg_list
M17.pos_list = pos_list

# ================================================================ counts, notes (5-17 tables, extended in memory)
n = M17.n
CASES, ONLY, GANITAKA, PANHA, KATABBA = M17.CASES, M17.ONLY, M17.GANITAKA, M17.PANHA, M17.KATABBA
SABB, MULA, DUKA_MULA, SAMKH = M17.SABB, M17.MULA, M17.DUKA_MULA, M17.SAMKH
PADA_IN = M17.PADA_IN
ORD = {"Paṭhamaṃ": "cái thứ nhất", "dutiyaṃ": "cái thứ hai", "tatiyaṃ": "cái thứ ba"}   # the first / second / third
MULANI = "chuỗi khởi đầu"                                     # mūlāni (Xmūla «chuỗi khởi đầu bằng X», 5-17)
OVATTA = "được đảo lại"                                       # ovattā (reversed; uncertain word, reported)
VARA_LIKE = "{v} cũng {x} giống như {p}"                      # Xvārampi Yvārasadisaṃ vitthāretabbaṃ (4-15 wording)


def gan(ordw, num):
    """«Paṭhamaṃ gaṇitakena ekaṃ» = «cái thứ nhất theo cách đếm có một trường hợp» (5-17 «gaṇitakena N»)"""
    return f"{ORD[ordw]} {GANITAKA} có {CASES.format(n=n(num))}"


def pos_noun(pali_nom):
    """a positive member named alone in a note («Sahetukasadisaṃ») = «hiện tượng <pi-1 member>» (4-10 / 5-17)"""
    return S.CAT_NOUN.format(a=POS_PAIR["nom"][pali_nom])


REF_CAT = "phần về những gì {p}"                       # = 4-10 REF_CAT (5-10 / 5-14 / 5-20 «… sadisaṃ» notes)


def pos_ref(pali_nom):
    """a category named as a reference in «X-sadisaṃ» = «phần về những gì <pi-1 member>» (harmonise 2026-11-27:
    was «hiện tượng <member>»; = 4-10 / 5-10 / 5-14 / 5-20)"""
    return REF_CAT.format(p=POS_PAIR["nom"][pali_nom])


GAN3 = ", ".join([cap(gan("Paṭhamaṃ", "ekaṃ"))] + [gan(o, "ekaṃ") for o in ("dutiyaṃ", "tatiyaṃ")])
NEW_NOTES = {
    "(Sahetukasadisaṃ.)": f"(Giống như {pos_ref('sahetuko')}.)",
    "(Ahetukasadisaṃ, saṃkhittaṃ.)": f"(Giống như {pos_ref('ahetuko')}, {SAMKH}.)",
    "(Saṅkhataṃ sappaccayasadisaṃ.)": f"({cap(pos_ref('saṅkhato'))} giống như {pos_ref('sappaccayo')}.)",
    "(Naakusale dve, naabyākate dve. Paṭhamaṃ gaṇitakena ekaṃ, dutiyaṃ gaṇitakena ekaṃ, tatiyaṃ gaṇitakena ekaṃ, "
    "sabbattha nava pañhā.)":
        (f"({cap(PADA_IN.format(x=E6.TRI_F['naakusalaṃ']))} có {n('dve')}, "
         f"{PADA_IN.format(x=E6.TRI_F['naabyākataṃ'])} có {n('dve')}. {GAN3}, {SABB.format(n=n('nava'))} {PANHA}.)"),
    "(Gaṇitakena tīṇi pañhā.)": f"({M17.EXACT['Gaṇitakena tīṇi pañhā.']})",
    "(Nava pañhā kātabbā).": f"({cap(n('nava'))} {PANHA} {KATABBA}).",
    "(Cha pañhā kātabbā.)": f"({cap(n('cha'))} {PANHA} {KATABBA}.)",
    "(Akusalamūle dve, dukamūle dve.)":
        (f"(Trong {MULA.format(x=S.CAT_NOUN.format(a=TRI_POS['akusalo']))} có {n('dve')}, "
         f"trong {DUKA_MULA} có {n('dve')}.)"),
    "(apariyāpannasadisaṃ cha pañhā)": f"(giống như {pos_ref('apariyāpanno')}, {n('cha')} {PANHA})",
    "(saṃkhittaṃ.)": f"({SAMKH}.)",
    "(dutiyaṃ gaṇitakena tīṇi)": f"({gan('dutiyaṃ', 'tīṇi')})",
    "(dve pañhāyeva)": f"({ONLY.format(n=n('dve'))} {PANHA})",
    "(dveyeva. Paṭhamaṃ gaṇitakena ekaṃ, dutiyaṃ gaṇitakena ekaṃ, tatiyaṃ gaṇitakena ekaṃ kātabbaṃ.)":
        f"({ONLY.format(n=CASES.format(n=n('dve')))}. {GAN3}, {KATABBA}.)",
    "(Nahetu nanahetu ovattā, tīṇi mūlāni, ekavīsati pañhā kātabbā.)":
        (f"({cap(pos_noun('nahetu'))} và {S.CAT_NOUN.format(a=E6.PAIR_F['nanahetu'])} {OVATTA}, "
         f"{n('tīṇi')} {MULANI}, {n('ekavīsa')} {PANHA} {KATABBA}.)"),
    "(Sahajātavārampi paṭiccavārasadisaṃ vitthāretabbaṃ.)":
        "(" + VARA_LIKE.format(v=S.SECTION["Sahajātavāro"], x=D.VITTHARETABBA,
                               p=low(S.SECTION["Paṭiccavāro"])) + ".)",
}
for _k, _v in NEW_NOTES.items():
    assert M17.NOTES.get(_k, _v) == _v, _k
    M17.NOTES[_k] = _v


# ================================================================ lines
def text_line(t):
    if t == f"{DIV_PALI} niṭṭhitaṃ.":
        return CLOSE_DIVISION
    return " ".join(M17.sentence(x) for x in split_sents(t.strip()))


def split_sents(t):
    """family A sentence split, but a bracketed note stays one piece even with «. » inside it"""
    out = []
    for s in A.split_sents(t):
        if out and out[-1].count("(") > out[-1].count(")"):
            out[-1] += " " + s
        else:
            out.append(s)
    return out


# ================================================================ headings
TRI_HEAD = dict(E6.TRI_HEAD)                                  # 5-06: Kusalattika, Vedanāttika, Sanidassanattika …
for _t in ("Vipāka", "Upādinna", "Saṃkiliṭṭha"):
    TRI_HEAD[_t + "ttika"] = B5.heading(_t + "ttikaṃ")
for _t in ("Vitakka", "Hīna"):                                # Xādittikāni (= 5-06 Vipākādittikāni, 5-07)
    TRI_HEAD[_t[:-1] + "ādittikāni"] = "Các " + low(S.ADI.format(x=B5.heading(_t + "ttikaṃ")))
for _t in ("Paritta", "Atīta", "Ajjhatta"):                   # Xttikadvaya (= 5-15 «Cặp bộ ba về …»)
    TRI_HEAD[_t + "ttikadvaya"] = P.DVAYA.format(t=low(B5.heading(_t + "ttikaṃ")))
assert E6.TRI_HEAD["Vipākādittikāni"] == "Các " + low(S.ADI.format(x=TRI_HEAD["Vipākattika"]))

DUKA_HEAD = dict(E6.DUKA_HEAD)                                # 5-06 pair names (lower case)
for _d, _st in (("hetusampayuttadukaṃ", "hetusampayutt"), ("kāmāvacaradukaṃ", "kāmāvacar"),
                ("rūpāvacaradukaṃ", "rūpāvacar"), ("arūpāvacaradukaṃ", "arūpāvacar"),
                ("pariyāpannadukaṃ", "pariyāpann"), ("niyyānikadukaṃ", "niyyānik"), ("niyatadukaṃ", "niyat"),
                ("sauttaradukaṃ", "sauttar"), ("saraṇadukaṃ", "saraṇ")):
    DUKA_HEAD[_d] = E6._duka("những gì " + M2.MEM[_st][1])   # pair heading rule «Bộ đôi về những gì <member>»
DUKA_HEAD["hetusahetukādidukāni"] = E6._many(E6._duka("những gì " + M2.PHRASE["nom"]["hetu ceva sahetuko ca"][0]))
DUKA_HEAD["kilesādidukāni"] = E6._many(E6._duka(S.GOCCHAKA_X["Kilesa"]))          # = 5-06 upādānādidukāni
DUKA_HEAD["āsavagocchakāni"] = "các " + DUKA_HEAD["āsavagocchakaṃ"]               # plural as written
DUKA_HEAD["piṭṭhidukāni"] = "các " + low(N4.PITTHI)                                # = 5-17 «Các bộ đôi cuối»
for _d in ("kāmāvacaradukaṃ", "saraṇadukaṃ", "niyatadukaṃ"):
    assert DUKA_HEAD[_d] == low(N4.heading(cap(_d))), (_d, N4.heading(cap(_d)))
HETU_ARAMMANA_ADI = T.heading("Hetuārammaṇapaccayādi")    # «Điều kiện gốc rễ, điều kiện đối tượng và các mục khác»


def heading(text):
    if text == DIV_PALI:
        return DIVISION
    if text == "Hetuārammaṇapaccayādi":
        return HETU_ARAMMANA_ADI
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<t>.+)", text)
    num, t = (m["num"], m["t"]) if m else ("", text)
    m = re.fullmatch(r"(?P<t>\S+?)-(?P<d>\S+)", t)
    return num + T.TIKADUKA_HEAD.format(t=TRI_HEAD[m["t"]], d=DUKA_HEAD[m["d"]])


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build(debug=False):
    lines = S.read_pali(CH).split("\n")
    out = []
    for i, l in enumerate(lines, 1):
        if not l.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(l))
        except (ValueError, KeyError, AssertionError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            print("UNCOVERED", i, repr(e)[:300])
            out.append(l)
    return lines, unicodedata.normalize("NFC", "\n".join(out))


# ================================================================ cross-book asserts
CROSS_BOOK = [
    ("Các hiện tượng không phải vừa hòa lẫn với tâm vừa do tâm sinh ra", 1),
    ("những hiện tượng này không phải là gốc rễ và không có gốc rễ", 1),          # pi-1 ^1-1088 (= 4-15)
    ("Các hiện tượng có gốc rễ nhưng không phải là gốc rễ", 1),
    ("Các hiện tượng thuộc cõi dục lạc", 1), ("Các hiện tượng nằm trong các cõi tồn tại", 1),
    ("Các hiện tượng dẫn đến giải thoát", 1), ("Các hiện tượng còn có điều cao hơn", 1),
    ("Các hiện tượng có xung đột", 1), ("Các hiện tượng không phải là phái sinh", 1),
    ("Các hiện tượng không hòa lẫn với tâm", 1), ("Nhóm về phiền não", 1), ("Bộ đôi cuối", 1),
    ("đã hoàn tất", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-18 cross-book asserts: {len(CROSS_BOOK)} strings found")


def self_checks():
    # the negated side = 5-06, the positive side = 4-16 / 4-15, the division frame = 5-15
    assert neg_list("Nakusalaṃ nahetuṃ") == "hiện tượng vừa không phải loại thiện vừa không phải loại gốc rễ"
    assert neg_list("Nakusalaṃ nahetuṃ") == E6.comb_list("Nakusalaṃ nahetuṃ")
    assert pos_list("akusalo hetu") == "hiện tượng vừa bất thiện vừa là gốc rễ"
    assert pos_list("akusalo hetu ceva sahetuko ca") == "hiện tượng vừa bất thiện, vừa là gốc rễ, vừa có gốc rễ"
    assert pos_list("kusalo sappaccayo") == T.comb_list("kusalo sappaccayo", "nom")
    assert pos_list("abyākato kenaci viññeyyo") == T.comb_list("abyākato kenaci viññeyyo", "nom")
    assert pos_list("akusalo nahetu ca abyākato nahetu ca") == \
        "hiện tượng vừa bất thiện vừa không phải là gốc rễ và hiện tượng vừa không xác định về mặt đạo đức vừa " \
        "không phải là gốc rễ"
    # a negated compound pair member: the same words as 5-17 gives for the same two members
    assert pos_list("sanidassanasappaṭigho nocittasaṃsaṭṭhasamuṭṭhāno") == \
        D.dukatika_noun(POS_PAIR["nom"]["nocittasaṃsaṭṭhasamuṭṭhāno"], TRI_POS["sanidassanasappaṭigho"])
    assert P.REL["paccayā"]["FRAME"].startswith("Lấy {a} làm điều kiện mà {b}")
    # family B: two members joined by ca … ca on one dhammassa = «cho A và B»
    assert B.gives("kusalo dhammo kusalassa ca abyākatassa ca dhammassa hetupaccayena paccayo") == (
        "hiện tượng thiện làm điều kiện bằng điều kiện gốc rễ cho hiện tượng thiện và hiện tượng không xác định "
        "về mặt đạo đức")
    # shared notes and counts agree with 5-15 / 5-16 / 5-17
    assert M17.note("(Saṃkhittaṃ.)") == P.NOTES["(Saṃkhittaṃ.)"]
    for s in ("Hetuyā tīṇi.", "Tīṇi."):
        assert M17.sentence(s) == M16.sentence(s), s
    # Tikaduka heading = 5-06 / 4-16
    assert heading("1-1. Kusalattika-hetudukaṃ") == E6.heading("1-1. Kusalattika-hetudukaṃ")
    assert heading("22-7-13. Sanidassanattika-cūḷantaradukāni") == \
        E6.heading("22-7-13. Sanidassanattika-cūḷantaradukāni")


def main():
    if "--debug" in sys.argv:
        _, text = build(debug=True)
        print(text)
        return
    S.check_cross_book()
    A.check_cross_book()
    B5.check_cross_book()
    N4.check_cross_book()
    E6.check_cross_book()
    T.check_cross_book()
    M2.check_cross_book()
    P.check_cross_book()
    M17.check_cross_book()
    check_cross_book()
    self_checks()
    pali, text = build()
    out_lines = text.split("\n")
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:80]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:80]!r}")
        for bad in ("sinh khởi sinh khởi", "sinh ra sinh khởi", "sinh sinh khởi", "hòa lẫn lẫn", " là là ",
                    " vừa vừa ", "và cho ", "….", ". .", "  ", "dhamma", "paccay"):
            if bad in v:
                probs.append(f"{bad!r}: {v[:80]!r}")
        if "không phải loại không phải loại" in v.replace(DOUBLE_NEG_OK, ""):
            probs.append(f"double «không phải loại»: {v[:80]!r}")
    # identical Pāli sentence = identical Vietnamese
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#") or "niṭṭhitaṃ" in p:
            continue
        for s in split_sents(S.ID_TAIL.sub("", p).strip()):
            v = M17.sentence(s)
            assert seen.setdefault(s, v) == v, s
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK; "
          f"family B keys re-aligned from «và cho»: {len(set(M17.B_CONFLICTS))}")


if __name__ == "__main__":
    main()
