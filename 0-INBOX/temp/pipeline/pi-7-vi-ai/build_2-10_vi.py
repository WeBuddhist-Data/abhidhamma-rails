# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-10-micchattaniyatattika (Micchattaniyatattikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames (sahajāta / paccaya / nissaya / saṃsaṭṭha / sampayutta), notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03/1-05/2-05             the line driver of a later triplet chapter (A + C + B) and its extensions, as they are
What is new here: the three members of the micchattaniyata triplet (pi-1 matrix ^1-M1-15; a-stem forms) and the
phrases built on them, plus the notes this chapter has and the earlier chapters have not (all in notes-2-10.md).

    python -I -X utf8 -B build_2-10_vi.py           writes AI_translation/vietnamese/…/2-10-micchattaniyatattika.md
    python -I -X utf8 -B build_2-10_vi.py --debug   prints the lines no rule covers (writes nothing)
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
M25 = importlib.import_module("build_2-05_vi")     # later-triplet driver stack (1-03 + 1-05 + 2-05 layers)
M3, M5 = M25.M3, M25.M5
C, A, S, B = M3.C, M3.A, M3.S, M3.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "2-10-micchattaniyatattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU

# ================================================================ the micchattaniyata triplet (pi-1 matrix ^1-M1-15)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "micchattaniyata": "cố định theo hướng sai lầm",
    "sammattaniyata": "cố định theo hướng đúng đắn",
    "aniyata": "không cố định",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", MEM.values())]
STEM = {k: k[:-1] for k in MEM}                            # micchattaniyat …
MI_V, SA_V, AN_V = MEM.values()
AHETUKA = M5.AHETUKA                                      # «không có gốc rễ»
VIPAKA_AND = "là quả của nghiệp và {c}"                   # 1-02 / 2-05 form (member without a conjunction)
ADHIPATI = "yếu tố chủ đạo {v}"                           # Xādhipati (= 1-03 / 1-05 / 2-05)
CETANA = A.CETANA                                         # «chủ ý {a}»

S.CAT.update(MEM)
for _k, _st in STEM.items():
    _v = MEM[_k]
    S.ACC[_st + "aṃ"] = _k
    S.ACC[_st + "añca"] = _k
    S.NOM[_st + "o"] = _k
    A.X_ADJ[_st + "aṃ"] = _v                               # «một khối cố định theo hướng sai lầm»
    A.X_ADJ[_st + "e"] = _v                                # «các khối …»
    A.X_ADJ[f"ahetukaṃ {_st}aṃ"] = f"{AHETUKA}, {_v}"      # = 1-03 / 2-05 «không có gốc rễ, …»
    A.Y_NP[f"{_st}ā khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"ahetukā {_st}ā khandhā"] = f"các {K} {AHETUKA}, {_v}"
    A.Y_NP[f"{_st}ā cetanā"] = CETANA.format(a=_v)
    A.Y_NP[f"{_st}ādhipati"] = ADHIPATI.format(v=_v)

# numbers of these counts
for _n in ("dasa", "ekādasa", "dvādasa", "terasa", "cuddasa", "sattarasa", "pannarasa"):
    A.NUM.add(_n)
B.NUM.update({n: S.NUMW[n] for n in ("cuddasa", "dvādasa", "terasa", "dasa", "ekādasa", "sattarasa")})

# ================================================================ family B extensions (Pañhāvāro)
for _k, _st in STEM.items():
    _v = MEM[_k]
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_st}o dhammo", noun, True)
    B.dat(f"{_st}assa dhammassa", noun)
    B.nom(f"{_st}ā hetū", f"các gốc rễ {_v}")
    B.nom(f"{_st}o eko khandho", f"một {K} {_v}", True)
    B.nom(f"{_st}ā khandhā", f"các {K} {_v}")
    B.nom(f"{_st}ādhipati", ADHIPATI.format(v=_v), True)
    B.nom(f"{_st}ā cetanā", CETANA.format(a=_v), True)
    B.nom(f"purimā purimā {_st}ā khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.nom(f"pacchājātā {_st}ā khandhā", f"các {K} {_v} sinh ra sau")
    B.nom(f"{_st}ā khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
    B.nom(f"{_st}o eko khandho ca vatthu ca", f"một {K} {_v} và {VAT}", True)
    B.nom(f"{_st}ā khandhā ca kabaḷīkāro āhāro ca", f"các {K} {_v} và thức ăn trong vai trò dưỡng chất")
    B.nom(f"{_st}ā khandhā ca rūpajīvitindriyañca", f"các {K} {_v} và năng lực sống thuộc vật chất")
    B.dat(f"{_st}ānaṃ khandhānaṃ", f"các {K} {_v}")
    B.nom(f"vipāko {_st}o eko khandho", f"một {K} {VIPAKA_AND.format(c=_v)}", True)
    B.nom(f"{_st}ā saddhā", f"{B.QUALITIES['saddh']} {_v}", True)           # = 1-02 / 1-04 / 2-05
    B.dat(f"{_st}āya saddhāya", f"{B.QUALITIES['saddh']} {_v}")
    B.ACC[f"{_st}e khandhe"] = f"các {K} {_v}"
    for _q in ("saddhaṃ", "sīlaṃ"):                                       # = 1-04 / 2-05
        B.ACC[f"{_st}aṃ {_q}"] = f"{B.ACC[_q]} {_v}"
    B.SAMANGI_C[_k] = _v
for _a in MEM:
    for _b in MEM:
        if _a != _b:
            B.nom(f"{STEM[_a]}o ca {STEM[_b]}o ca dhammā", S.cats_vi([_a, _b]))
            B.dat(f"{STEM[_a]}assa ca {STEM[_b]}assa ca", S.cats_vi([_a, _b]))
            B.dat(f"{STEM[_a]}assa ca {STEM[_b]}assa ca dhammassa", S.cats_vi([_a, _b]))
for _k, _st in STEM.items():                                              # = 1-02 «các phiền não <member> …»
    _v = MEM[_k]
    B.ACC[f"{_st}e pahīne kilese"] = f"các phiền não {_v} đã được dứt bỏ"
    for _q in ("rāg", "dos"):                                             # Xṃ rāgaṃ / dosaṃ (upanissāya)
        B.ACC[f"{_st}aṃ {_q}aṃ"] = f"{B.KILESA_W[_q]} {_v}"
    B.nom(f"{_st}o rāgo", f"{B.KILESA_W['rāg']} {_v}", True)
    B.NOMY[f"{_st}o rāgo"] = f"{B.KILESA_W['rāg']} {_v}"                 # = 2-02 «sự tham đắm <member> sinh khởi …»
DOMANASSA = B.ACC["domanassaṃ"]                                           # «nỗi buồn» (pi-1)
B.nom("aniyataṃ domanassaṃ", f"{DOMANASSA} {AN_V}", True)
B.dat("micchattaniyatassa domanassassa", f"{DOMANASSA} {MI_V}")
ANIYATA_MD = f"quan điểm sai lầm {AN_V}"                                  # aniyatamicchādiṭṭhi (B NIYATA_MD «… cố định»)
assert B.NIYATA_MD == "quan điểm sai lầm cố định"
B.nom("aniyatamicchādiṭṭhi", ANIYATA_MD, True)
B.nom("dve khandhā ca", f"hai {K} và", False)                             # «dve khandhā ca…pe…» (cut by the source)
TASSEVA = "chính điều ấy"                                                 # tasseva (B taṃ «điều ấy»)
B.dat("tasseva", TASSEVA)
PARAMASANTA = "nơi người đang hiểu sai lệch về {x} nào"                    # parāmasati (pi-1 parāmāsa «sự hiểu sai lệch»)
B.CLAUSE["yaṃ vatthuṃ parāmasantassa micchattaniyatā khandhā uppajjanti"] = (
    f"các {K} {MI_V} {S.UPPAJJATI} " + PARAMASANTA.format(x=VAT))
B.nom("taṃ vatthu", f"thì {VAT} ấy", True)                               # «…, taṃ vatthu …» (correlative «thì … ấy»)
B.CLAUSE["jhānā"] = "từ tầng thiền"                                       # «jhānā…pe…» (vuṭṭhahitvā cut off; ablative)
TAM_GARU ="taṃ garuṃ katvā (?P<y>\\S+ rāgo) uppajjati"
B.CLAUSE_RE[:0] = [
    (r"(?P<x>.+) ārabbha (?P<y>\S+o rāgo) uppajjati", "{y} sinh khởi khi lấy {x} làm đối tượng"),
    (TAM_GARU, "{y} sinh khởi khi lấy điều ấy làm điều trân trọng"),
]
assert ("taṃ garuṃ katvā (?P<y>\\S+) uppajjati", "{y} sinh khởi khi lấy điều ấy làm điều trân trọng") in B.CLAUSE_RE
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("dve mahābhūtā,. Mahābhūte", "dve mahābhūtā. Mahābhūte"),             # ^7-16-3 «,.»
    ("paṭisandhikkhaṇe…pe….(1)", "paṭisandhikkhaṇe…pe…. (1)"),              # ^7-16-30 spacing
    ("paṭisandhikkhaṇe …pe…", "paṭisandhikkhaṇe…pe…"),                      # ^7-16-21 spacing
    ("– ārammaṇādhipati sahajātādhipati. Ārammaṇādhipati",                  # ^7-16-41 comma missing
     "– ārammaṇādhipati, sahajātādhipati. Ārammaṇādhipati"),
    ("anattato vipassati assādeti abhinandati", "anattato vipassati, assādeti abhinandati"),   # ^7-16-56 comma
]
_normalize_25 = M3.normalize


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _normalize_25(t)


M3.normalize = normalize

# ================================================================ notes new in this chapter
PANHA = A.PANHA                                           # «câu hỏi»
KATABBA = C.KATABBA                                       # «nên được làm»
SADISA = M25.SADISA                                       # «giống như {y}»
TIKA_KUSALA = M25.TIKA_KUSALA                             # «bộ ba về thiện»
PATICCA_V = M25.PATICCA_V                                 # «mục về sự tùy thuộc»
PACCAYA_V = low(S.SECTION["Paccayavāro"])                 # «mục về sự làm điều kiện»
SAMKHITTA = B.SAMKHITTA                                   # «đã được tóm lược»
VIBHAJITABBA = M3.VIBHAJITABBA                            # «nên được phân tích»
VITTHARETABBA = "nên được trình bày chi tiết"             # (1-03 «Sabbāni padāni vitthāretabbāni.»)
PART_REF = "phần về những gì {x}"                         # reference to a member (4-10 / 2-04 «phần về những gì …»)
CASES = C.CASES                                           # «{n} trường hợp»
PADA_COND = "các điều kiện"                               # sabbe paccayā (paccaya «điều kiện»)
assert S.cond_name("hetu") == "điều kiện gốc rễ"
NOTE_10 = {   # inner text of «( … )» -> Vietnamese inner text
    "sabbe paccayā iminā kāraṇena vitthāretabbā.": f"Tất cả {PADA_COND} {VITTHARETABBA} theo cách này.",
    "saṃkhittaṃ, sabbāni paccayāni vitthāretabbāni": f"{SAMKHITTA}, tất cả {PADA_COND} {VITTHARETABBA}",
    "tīṇi pañhā, micchattasadisaṃ": f"ba {PANHA}, {SADISA.format(y=PART_REF.format(x=MI_V))}",
    "saṃkhittaṃ, kusalattike paccayavārasadisaṃ vibhajitabbaṃ":
        f"{SAMKHITTA}, {VIBHAJITABBA} {SADISA.format(y=PACCAYA_V)} trong {TIKA_KUSALA}",
    "kusalattikasadisaṃ, pañca kātabbā": f"{SADISA.format(y=TIKA_KUSALA)}, {CASES.format(n=S.NUMW['pañca'])} {KATABBA}",
    "paṭiccavārasadisaṃ, nava pañhā": f"{SADISA.format(y=PATICCA_V)}, chín {PANHA}",
    "paṭiccavārasadisaṃ, tisso pañhā": f"{SADISA.format(y=PATICCA_V)}, ba {PANHA}",
    "kusalattikasadisā, terasa pañhā": f"{SADISA.format(y=TIKA_KUSALA)}, mười ba {PANHA}",
    "cakkaṃ kātabbaṃ": low(B.NOTE_X["Cakkaṃ kātabbaṃ."][:-1]),            # B «Nên làm thành vòng xoay.»
    "tisso pañhā": f"ba {PANHA}",
    "dve pañhā micchattaniyatasadisā": f"hai {PANHA} {SADISA.format(y=PART_REF.format(x=MI_V))}",
    "anantarasadisaṃ": SADISA.format(y=S.cond_name("anantara")),          # = 1-03 bare-stem form
}
_note_inner_prev = A.note_inner


def note_inner(t):
    if t.strip() in NOTE_10:
        return NOTE_10[t.strip()]
    return _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    if t[1:-1].strip() in NOTE_10:
        return "(" + NOTE_10[t[1:-1].strip()] + ")"
    return _note_b_prev(t)


B.note_b = note_b

# ================================================================ Paṭicca … Saṃsaṭṭha lines new in this chapter
BARE_ACC = {"ahetukaṃ aniyataṃ": f"những gì {AHETUKA}, {AN_V}"}          # ^7-16-32 (noun cut off; = 2-05 «những gì»)
_x_phrase_prev = A.x_phrase


def x_phrase(text):
    if text.strip() in BARE_ACC:
        return BARE_ACC[text.strip()]
    return _x_phrase_prev(text)


A.x_phrase = x_phrase
COMMA_CHAIN = re.compile(r"(?P<h>.+ uppajj(?:ati|anti)) (?P<c1>\S+paccayā), (?P<c2>\S+paccayā)"
                         r" (?P<n>\([^()]*\))\.")
_translate_vara_prev = M3.translate_vara


def translate_vara(t, name):
    m = COMMA_CHAIN.fullmatch(normalize(t).strip())        # «… nakammapaccayā, navipākapaccayā (saṃkhittaṃ).»
    if m:
        head = _translate_vara_prev(f"{m['h']} {m['c1']}.", name)[:-1]
        return f"{head}, {A.cond_chain(m['c2'])} {M3.note03(m['n'])}."
    return _translate_vara_prev(t, name)


M3.translate_vara = translate_vara

# ================================================================ headings and exact lines
TIKA_HEAD = S.translate_heading_text("Micchattaniyatattikaṃ")
M3.EXACT_03.update({
    "Micchattaniyatattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
})


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [
    ("quan điểm sai lầm cố định", 1),      # pi-1 ^1-1035 micchādiṭṭhiniyatā
    ("sự hiểu sai lệch", 1),               # parāmāsa
    ("các phiền não", 1), ("nỗi buồn", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-10 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    debug = "--debug" in sys.argv
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    out_lines, errs = build(pali, debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        if "--show" in sys.argv:
            for i, (p, v) in enumerate(zip(pali, out_lines), 1):
                if p.strip():
                    print(f"{i} PI: {p}\n{i} VI: {v}")
        return
    S.check_cross_book()
    A.check_cross_book()
    C.check_cross_book()
    B.check_cross_book_b()
    M5.check_cross_book()
    M25.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = M5.check_model(pali, out_lines)
    probs = S.check_lines(pali, text, "2-10")
    for p in probs[:80]:
        print("PROBLEM", p)
    if probs or diff:
        sys.exit(1)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
