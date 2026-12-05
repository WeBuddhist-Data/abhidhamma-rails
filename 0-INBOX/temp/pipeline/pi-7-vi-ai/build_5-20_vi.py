# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-20-paccaniyanuloma-dukaduka.md (Dhammapaccanīyānulome dukadukapaṭṭhānaṃ),
the LAST chapter of the book (closes the division, the Paccanīyānulomapaṭṭhāna and the book).

The paccanīyānuloma division frames of 5-15 (build_5-15_vi: REL frames, SINH_END comma rule, CLOSE), extended by
5-16 (pairs), 5-17 (Dukatika; its sentence / piece / pañhā / count / note handlers), 5-18 (Tikaduka) and 5-19
(Tikatika), here with the Dukaduka combined categories: a NEGATED pair + pair member is the basis, a POSITIVE pair +
pair member arises.
    na<D1> na<D2> dhammaṃ paccayā / paṭicca <D1'> <D2'> dhammo uppajjati Xpaccayā
        = «Lấy / Tùy thuộc vào hiện tượng vừa không phải loại <D1> vừa không phải loại <D2> (làm điều kiện) mà
           hiện tượng vừa <D1'> vừa <D2'> sinh khởi do điều kiện X»
negated side = 5-08 (build_5-08_vi.comb_list: paccanīya dukaduka);
positive side = 5-02 (build_5-02_vi.comb_list: anuloma dukaduka «hiện tượng vừa <D1> vừa <D2>», Pāli order, merged
               chains, stacked pairs one pi-1 member, a negated compound member «<D1> cũng <D2>»);
pañhā lines = family B (build_1-01B_vi.gives through 5-17's panha; its lexicon gets this chapter's subjects and
               datives in memory); count lines = family B (count_line), runs of conditions sharing a count = 4-10;
headings = 5-08 / 5-02 (Dukaduka heading «<Bộ đôi về …> với <bộ đôi về …>»), family B (Paccanīyuddhāro).
5-17's handlers are re-pointed in memory at this chapter's category parsers (as 5-18 / 5-19 do); no other file
changes.

Importing writes nothing; run
    python -I -X utf8 -B build_5-20_vi.py            builds the chapter
    python -I -X utf8 -B build_5-20_vi.py --debug    prints the lines no rule covers (writes nothing)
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
C = importlib.import_module("build_1-01C_vi")         # family C (vāra names)
P = importlib.import_module("build_5-15_vi")          # the paccanīyānuloma division setter
M18 = importlib.import_module("build_5-18_vi")        # Tikaduka of this division (its negated forms and notes)
M17 = M18.M17                                         # build_5-17_vi: sentence / piece / pañhā / note handlers
M16 = M17.M16                                         # build_5-16_vi (pairs; Paccanīyuddhāro heading)
E5 = M17.E5                                           # build_5-05_vi
D8 = importlib.import_module("build_5-08_vi")         # Dukaduka setter (negated Dukaduka, headings)
M2 = importlib.import_module("build_5-02_vi")         # anuloma Dukaduka (positive Dukaduka form, headings)
N4 = D8.N4                                            # build_5-04_vi (negated pair members, pair headings)
N6 = D8.N6                                            # build_5-06_vi
B5 = M17.B5                                           # build_5-03_vi
D = M17.D                                             # build_4-10_vi
try:                                                  # the mirror division (anulomapaccanīya dukaduka), if built
    M14 = importlib.import_module("build_5-14_vi")
except ImportError:
    M14 = None

CH = "5-20-paccaniyanuloma-dukaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ division heading and closings (5-15 pattern)
DIV_PALI = "Dhammapaccanīyānulome dukadukapaṭṭhānaṃ"
DIVISION = S.translate_heading_text(DIV_PALI)
CLOSE_DIVISION = P.CLOSE.format(x=DIVISION)
assert DIVISION == P.DIVISION.replace("theo bộ ba", "theo bộ đôi với bộ đôi") == \
    M2.DIVISION.replace("chiều thuận", "chiều nghịch rồi thuận") == \
    "Các quan hệ điều kiện theo bộ đôi với bộ đôi trong chiều nghịch rồi thuận theo hiện tượng"
CLOSE_X = {
    f"{DIV_PALI} niṭṭhitaṃ.": CLOSE_DIVISION,
    # = 5-08 «Paccanīyapaṭṭhānaṃ niṭṭhitaṃ.» / 5-02 «Anulomapaṭṭhānaṃ niṭṭhitaṃ.» with the mode word
    "Paccanīyānulomapaṭṭhānaṃ niṭṭhitaṃ.": P.CLOSE.format(x=f"{S.BOOK_TITLE} {S.VERSE_MODE['paccanīyānuloma']}"),
    "Paṭṭhānapakaraṇaṃ niṭṭhitaṃ.": S.BOOK_END,          # sample / terms: «Bộ “Các quan hệ điều kiện” đã hoàn tất.»
}
assert M2.CLOSE_X["Anulomapaṭṭhānaṃ niṭṭhitaṃ."] == \
    P.CLOSE.format(x=f"{S.BOOK_TITLE} {S.VERSE_MODE['anuloma']}")
assert S.BOOK_END == "Bộ “Các quan hệ điều kiện” đã hoàn tất."
# ^7-74-92 «Anulomadukatikapaṭṭhānato paṭṭhāya yāva pariyosānā tiṃsamattehi bhāṇavārehi paṭṭhānaṃ.»
# Anulomadukatikapaṭṭhāna = «các quan hệ điều kiện theo bộ đôi với bộ ba trong chiều thuận» (terms Dukatikapaṭṭhānaṃ +
# VERSE_MODE anuloma); paṭṭhāya … yāva pariyosānā «từ … cho đến cuối»; tiṃsamatta «khoảng ba mươi»; bhāṇavāra «phần
# tụng đọc» (sajjhāyantena «trong khi tụng đọc», family A); paṭṭhānaṃ = the book, named as BOOK_END names it
DUKATIKA_ANULOMA = (low(S.translate_heading_text("Dukatikapaṭṭhānaṃ")) + " " + S.VERSE_MODE["anuloma"])
assert DUKATIKA_ANULOMA == "các quan hệ điều kiện theo bộ đôi với bộ ba trong chiều thuận"
BHANAVARA = "phần tụng đọc"
BOOK_NAMED = BOOK_IN = f"bộ “{S.BOOK_TITLE}”"           # = BOOK_END «Bộ “Các quan hệ điều kiện” …»
assert S.BOOK_END.startswith(cap(BOOK_IN))
CLOSE_X["Anulomadukatikapaṭṭhānato paṭṭhāya yāva pariyosānā tiṃsamattehi bhāṇavārehi paṭṭhānaṃ."] = (
    f"Từ {DUKATIKA_ANULOMA} cho đến cuối, {BOOK_IN} có khoảng {S.NUMW.get('tiṃsa', 'ba mươi')} {BHANAVARA}.")


# ================================================================ negated basis (5-08, extended in memory)
# the negated pair words this chapter has beyond 5-08's table, all as 5-18 / 5-17 / 5-04 render them:
#   «no» = «na» (nocittaṃ …), na + a pi-1 member that is itself negative keeps it (nanocittaṃ …), nacittavisaṃsaṭṭhaṃ,
#   nakenaci naviññeyyaṃ (5-17 _KNV), naoghaṃ / nanīvaraṇaṃ (5-04), nasaṅkhato (5-17 nasaṅkhataṃ, nominative)
WORD_ADD = {k: v for k, v in M18.NEG_ADD.items() if " ca " not in k and k != "nanasanidassano"}
WORD_ADD["nakenaci_naviññeyyaṃ"] = WORD_ADD.pop("nakenaci naviññeyyaṃ")
WORD_ADD["naoghaṃ"] = N4.NEG_FORM["naoghaṃ"][0]
WORD_ADD["nanīvaraṇaṃ"] = N4.NEG_FORM["nanīvaraṇaṃ"][0]
WORD_ADD["nasaṅkhato"] = E5.PAIR_F["nasaṅkhataṃ"]
for _f, _v in WORD_ADD.items():
    assert D8.WORD.get(_f, _v) == _v, (_f, D8.WORD[_f], _v)
    D8.WORD[_f] = _v
assert D8.WORD["naoghaṃ"] == D8.WORD["nooghaṃ"] and D8.WORD["nocittaṃ"] == D8.WORD["nacittaṃ"]
D8.JOIN = D8.JOIN + (("kenaci naviññeyy", "kenaci_naviññeyy"),)   # «nakenaci naviññeyyaṃ» one word (as 5-08 JOIN)


def neg_items(text):
    return D8.comb_items(text)


def neg_list(text):
    return D8.comb_list(text)


# ================================================================ positive arising (5-02)
def pos_list(text, case="nom"):
    return M2.comb_list(text, case)


# 5-17's frame / pañhā / fragment handlers, re-pointed at this chapter's categories (in memory, as 5-18 / 5-19 do)
M17.neg_list = neg_list
M17.pos_list = pos_list

# ================================================================ counts, notes (5-17 / 5-18 tables, extended in memory)
n = M17.n
CASES, GANITAKA, SAMKH, NA_LABBHATI = M17.CASES, M17.GANITAKA, M17.SAMKH, M17.NA_LABBHATI
SABB_X = "ở mọi chỗ đều {x}"                          # sabbattha + predicate (5-06 «ở mọi chỗ đều được trình bày chi tiết»)
ANTIMA_DUKA = "bộ đôi sau cùng"                       # antimadukaṃ (the last pair of the group; «Bộ đôi cuối» is Piṭṭhiduka)
duka = M17.duka                                       # «bộ đôi về những gì …» (5-04 headings, lower case)
NEW_NOTES = {
    "(gaṇitakena tīṇi.)": f"({GANITAKA} có {CASES.format(n=n('tīṇi'))}.)",          # = 5-17 «… gaṇitakena tīṇi»
    "(Sabbattha saṃkhittaṃ.)": f"({cap(SABB_X.format(x=SAMKH))}.)",
    "(Sahetukadukasadisaṃ.)": f"(Giống như {duka('Sahetuka')}.)",
    "(Antimadukaṃ na labbhati.)": f"({cap(NA_LABBHATI)} {ANTIMA_DUKA}.)",
    "(Hetuhetusampayuttadukaṃ saṃkhittaṃ.)": f"({cap(duka('Hetuhetusampayutta'))} {SAMKH}.)",
}
for _k, _v in NEW_NOTES.items():
    assert M17.NOTES.get(_k, _v) == _v, _k
    M17.NOTES[_k] = _v
# the mirror Dukaduka chapter 5-14 (coordinator: same words for the shared Dukaduka parts) renders this note with the
# «phần về» reference form; since harmonise 2026-11-27 5-18 (Tikaduka) has the same form, so no override is needed
SANKHATA_NOTE = "(Phần về những gì do điều kiện tạo thành giống như phần về những gì có điều kiện.)"
assert M17.NOTES["(Saṅkhataṃ sappaccayasadisaṃ.)"] == SANKHATA_NOTE
if M14 is not None:
    assert M14.note("(Saṅkhataṃ sappaccayasadisaṃ.)") == SANKHATA_NOTE
    assert NEW_NOTES["(Sahetukadukasadisaṃ.)"] == f"(Giống như {M14._duka_ref('Sahetuka')}.)"
    assert M14.note("(Saṃkhittaṃ.)") == M17.note("(Saṃkhittaṃ.)")

SUBJ_RE = re.compile(r"(?P<s>\S+(?: \S+)+?) dhammo")   # «Nasaraṇo nasaṅkhato dhammo…» (subject only, cut short)
_piece = M17.piece


def piece(p):
    """5-17 piece, plus a subject cut short before its dative («A dhammo…»): «Hiện tượng ……», as written"""
    m = SUBJ_RE.fullmatch(p.strip())
    if m and "paccay" not in p and "paṭicca" not in p:
        return neg_list(m["s"])
    return _piece(p)


M17.piece = piece
PANHA_HEAD = re.compile(r"(?P<s>.+?) (?P<dh>dhammo|dhammā) (?P<o>.+?) dhammassa (?P<k>\S+?)paccayena paccayo")


def panha_chain(s):
    """«A dhammo B dhammassa Xpaccayena paccayo… Ypaccayena paccayo… (saṃkhittaṃ.)»: the whole sentence to family B
    gives() (its chain of conditions; the first clause registered by 5-17's panha), as 3-03 / 3-04 / 3-10 do"""
    dot = s.endswith(".") and not s.endswith(".)")
    core = s[:-1] if dot else s
    m = PANHA_HEAD.match(core)
    M17.panha(m.group(0))                                # registers subject and dative in B.LEX (in memory)
    return cap(B.gives(low(core))) + ("." if dot else "")


def sentence(s):
    s = s.strip()
    if PANHA_HEAD.match(s) and s.count("paccayena paccayo") > 1:
        return panha_chain(s)
    return M17.sentence(s)


# ================================================================ lines
SLIPS = [   # plain slips, rendered as meant (listed in notes-5-20.md)
    # ^7-74-14 «… dhammā uppajjanti hetupaccayā tīṇi.»: the full stop before the count is missing (= «hetupaccayā. Tīṇi.»
    # of the parallel lines ^7-74-1 / ^7-74-14 first line)
    ("dhammā uppajjanti hetupaccayā tīṇi.", "dhammā uppajjanti hetupaccayā. Tīṇi."),
]
def split_sents(t):
    """family A sentence split, but a bracketed note stays one piece even with «. » inside it (= 5-18)"""
    out = []
    for s in A.split_sents(t):
        if out and out[-1].count("(") > out[-1].count(")"):
            out[-1] += " " + s
        else:
            out.append(s)
    return out


def norm(t):
    return re.sub(r"(?<=\S) (…)", r"\1", t)           # «paccayo …» -> «paccayo…» (= 5-15 / 5-19)


def text_line(t):
    if t in CLOSE_X:
        return CLOSE_X[t]
    for a, b in SLIPS:
        t = t.replace(a, b)
    return " ".join(sentence(x) for x in split_sents(norm(t).strip()))


# ================================================================ headings
GOCCHAKA = {k.lower(): v for k, v in S.GOCCHAKA_X.items()}   # āsava «ô nhiễm», saññojana «xiềng xích» …


def _many(h):
    return "Các " + low(S.ADI.format(x=h))              # Xādidukāni / Xādigocchakāni (= 5-08 / 5-06 _many)


def _gocchaka(x):
    return S.GOCCHAKA_NAME.format(x=GOCCHAKA[x])        # «Nhóm về ô nhiễm»


def duka_part(word):
    """5-02 / 5-08 pair-group names, plus this chapter's group forms (in Pāli order, as 5-18's DUKA_HEAD)"""
    w = low(word)
    w = w[:-1] if w.endswith("ṃ") else w
    m = re.fullmatch(r"(?P<x>\S+?)ādidukāni", w)        # hetusampayuttādidukāni
    if m and w not in D8._PART:
        return _many(M2.duka_part(m["x"] + "aduka"))
    m = re.fullmatch(r"(?P<x>\S+?)ādigocchakāni", w)    # saññojanādigocchakāni «Các nhóm về xiềng xích và các mục khác»
    if m and w not in D8._PART:
        return _many(_gocchaka(m["x"] + "a"))
    m = re.fullmatch(r"(?P<x>\S+?)gocchakāni", w)       # āsavagocchakāni «Các nhóm về ô nhiễm» (plural as written)
    if m:
        return "Các " + low(_gocchaka(m["x"]))
    m = re.fullmatch(r"(?P<x>\S+?)gocchakādi", w)       # āsavagocchakādi «Nhóm về ô nhiễm và các mục khác»
    if m:
        return S.ADI.format(x=_gocchaka(m["x"]))
    m = re.fullmatch(r"(?P<x>\S+?)dukādi", w)           # mahantaradukādi, hetusahetukadukādi (= 5-16 / 5-17 Xdukādi)
    if m:
        return S.ADI.format(x=M2.duka_part(m["x"] + "duka"))
    return M2.duka_part(w)


ANUTTARA_PADA = S.PADA.format(x=M2.MEM["anuttar"][1])  # Anuttarapadaṃ «Thuật ngữ không có điều gì cao hơn» (4-15 Xpadaṃ)


def heading(text):
    if text == DIV_PALI:
        return DIVISION
    if text == "Paccanīyuddhāro":
        return M16.heading(text)                          # family B «Phần trích xuất cho chiều nghịch»
    if text == "Anuttarapadaṃ":
        return ANUTTARA_PADA
    if text.endswith("paccayā"):                          # Hetu-ārammaṇapaccayā, Hetu-anantarapaccayā (sample)
        return S.translate_heading_text(text)
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<a>[^-\s]+)-(?P<b>[^-\s]+)", text)
    if m:
        return m["num"] + M2.DUKADUKA_HEAD.format(t=duka_part(m["a"]), d=low(duka_part(m["b"])))
    return M2.heading(text)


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
    ("Các hiện tượng không có điều gì cao hơn", 1), ("Các hiện tượng còn có điều cao hơn", 1),
    ("Các hiện tượng có xung đột", 1), ("Các hiện tượng không có xung đột", 1),
    ("Các hiện tượng do điều kiện tạo thành", 1), ("Các hiện tượng không hòa lẫn với tâm", 1),
    ("Các hiện tượng không phải vừa hòa lẫn với tâm vừa do tâm sinh ra", 1), ("Nhóm về xiềng xích", 1),
    ("Nhóm về ô nhiễm", 1), ("Bộ đôi cuối", 1), ("đã hoàn tất", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-20 cross-book asserts: {len(CROSS_BOOK)} strings found")


def self_checks():
    # the negated side = 5-08, the positive side = 5-02, the division frame = 5-15
    assert neg_list("Nahetuṃ nasahetukaṃ") == "hiện tượng vừa không phải loại gốc rễ vừa không phải loại có gốc rễ"
    assert neg_list("Nahetuṃ nacittasaṃsaṭṭhasamuṭṭhānaṃ") == D8.comb_list("nahetuṃ nacittasaṃsaṭṭhasamuṭṭhānaṃ")
    assert pos_list("hetu sahetuko") == M2.comb_list("hetu sahetuko", "nom") == "hiện tượng vừa là gốc rễ vừa có gốc rễ"
    assert pos_list("hetu sahetuko ca nahetu sahetuko ca") == \
        "hiện tượng vừa là gốc rễ vừa có gốc rễ và hiện tượng vừa không phải là gốc rễ vừa có gốc rễ"
    assert pos_list("hetu cittasaṃsaṭṭhasamuṭṭhāno") == "hiện tượng vừa là gốc rễ, vừa hòa lẫn với tâm, vừa do tâm sinh ra"
    assert P.REL["paccayā"]["FRAME"].startswith("Lấy {a} làm điều kiện mà {b}")
    # family B: two members joined by ca … ca on one dhammassa = «cho A và B»
    assert B.gives("kusalo dhammo kusalassa ca abyākatassa ca dhammassa hetupaccayena paccayo") == (
        "hiện tượng thiện làm điều kiện bằng điều kiện gốc rễ cho hiện tượng thiện và hiện tượng không xác định "
        "về mặt đạo đức")
    # shared notes and counts agree with 5-15 … 5-18
    assert M17.note("(Saṃkhittaṃ.)") == P.NOTES["(Saṃkhittaṃ.)"]
    for s in ("Hetuyā tīṇi.", "Tīṇi.", "Ekaṃ."):
        assert sentence(s) == M18.M17.sentence(s) == M16.sentence(s), s
    # Dukaduka headings = 5-02 / 5-08
    for h in ("1-1. Hetuduka-sahetukadukaṃ", "14-1. Āsavagocchaka-hetudukaṃ", "100-83. Saraṇaduka-piṭṭhidukaṃ",
              "7-13-1. Cūḷantaradukāni-hetudukaṃ", "2-1. Sahetukādidukāni-hetudukaṃ"):
        assert heading(h) == M2.heading(h), h
    assert heading("Hetu-ārammaṇapaccayā") == M2.heading("Hetu-ārammaṇapaccayā")
    assert heading("Paccanīyuddhāro") == B.PACCANIYUDDHARA
    if M14 is not None:                               # the mirror division: same words on the shared parts
        print("build_5-14_vi present: compare its Dukaduka parts (model check below)")


MODEL_MODULES = [M2, D8, P, M16, M17, M18, "build_5-19_vi"] + ([M14] if M14 is not None else [])


def check_model(pali, out_lines):
    """lines identical in Pāli (IDs aside) with finished chapters must be identical in Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)            # noqa: E731
    model = {}
    for mod in MODEL_MODULES:
        name = mod if isinstance(mod, str) else mod.CH
        if isinstance(mod, str):
            name = {"build_5-19_vi": "5-19-paccaniyanuloma-tikatika.md"}[mod]
        pv = S.OUT_DIR / name
        if not pv.exists():
            continue
        mp = S.read_pali(name).split("\n")
        mv = pv.read_text(encoding="utf-8").split("\n")
        if len(mp) != len(mv):
            continue
        for p, v in zip(mp, mv):
            if p.strip() and not p.startswith("#"):
                model.setdefault(strip(p), (name, strip(v)))
    same, diff = 0, []
    for i, (p, v) in enumerate(zip(pali, out_lines), 1):
        if p.strip() and strip(p) in model:
            same += 1
            if model[strip(p)][1] != strip(v):
                diff.append((i, model[strip(p)], strip(v)))
    for i, (nm, a), b in diff:
        print(f"MODEL DIFF line {i} ({nm}):\n  model: {a}\n  5-20:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


QUOTED_OK = {CLOSE_X["Paṭṭhānapakaraṇaṃ niṭṭhitaṃ."],
             CLOSE_X["Anulomadukatikapaṭṭhānato paṭṭhāya yāva pariyosānā tiṃsamattehi bhāṇavārehi paṭṭhānaṃ."]}


def main():
    if "--debug" in sys.argv:
        _, text = build(debug=True)
        print(text)
        return
    S.check_cross_book()
    A.check_cross_book()
    B5.check_cross_book()
    N4.check_cross_book()
    D8.check_cross_book()
    M2.check_cross_book()
    P.check_cross_book()
    M17.check_cross_book()
    M18.check_cross_book()
    check_cross_book()
    self_checks()
    pali, text = build()
    out_lines = text.split("\n")
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    # the book title in “…” (BOOK_END, coordinator part-closing rule) is the one quote the Pāli does not have
    probs = S.check_lines(pali, text, CH)
    quote_probs = [p for p in probs if p.endswith("quotes pali (0, 0) vs vi (2, 0)")]
    assert len(quote_probs) <= len(QUOTED_OK), quote_probs   # only the two QUOTED_OK lines (checked again below)
    probs = [p for p in probs if p not in quote_probs]
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        vv = S.ID_TAIL.sub("", v)
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:80]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:80]!r}")
        if ("“" in vv or "”" in vv) and not any(q in vv for q in QUOTED_OK):
            probs.append(f"quote not in the Pāli: {v[:80]!r}")
        for bad in ("sinh khởi sinh khởi", "sinh ra sinh khởi", "sinh sinh khởi", "hòa lẫn lẫn", " là là ",
                    " vừa vừa ", "….", ". .", "  ", "dhamma", "paccay", ":", "–", "—"):
            if bad in vv:
                probs.append(f"{bad!r}: {v[:80]!r}")
    # identical Pāli sentence = identical Vietnamese
    seen = {}
    for p in pali:
        t = S.ID_TAIL.sub("", p)
        if not p.strip() or p.startswith("#") or "niṭṭhitaṃ" in p or t in CLOSE_X:
            continue
        for a, b in SLIPS:
            t = t.replace(a, b)
        for s in split_sents(norm(t).strip()):
            v = sentence(s)
            assert seen.setdefault(s, v) == v, s
    diff = check_model(pali, out_lines)
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert not diff, f"{len(diff)} model differences"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK; "
          f"family B keys re-aligned from «và cho»: {len(set(M17.B_CONFLICTS))}")


if __name__ == "__main__":
    main()
