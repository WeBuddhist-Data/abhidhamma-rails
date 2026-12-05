# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-12-uppannattika (Uppannattikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03/1-05/2-05             the line driver of a later triplet chapter (A + C + B) and its extensions, as they are
What is new here: the three members of the uppanna triplet (pi-1 matrix ^1-M1-17; a-stem uppanna / anuppanna,
in-stem uppādī) and the phrases built on them, plus what this chapter has and the earlier chapters have not
(all in notes-2-12.md). The chapter has only a Pañhāvāro.

    python -I -X utf8 -B build_2-12_vi.py           writes AI_translation/vietnamese/…/2-12-uppannattika.md
    python -I -X utf8 -B build_2-12_vi.py --debug   prints the lines no rule covers (writes nothing)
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

NAME = "2-12-uppannattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU

# ================================================================ the uppanna triplet (pi-1 matrix ^1-M1-17)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "uppanna": "đã sinh khởi",
    "anuppanna": "chưa sinh khởi",
    "uppādi": "sẽ sinh khởi",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", MEM.values())]
UP_V, AN_V, UD_V = MEM.values()
ADHIPATI = "yếu tố chủ đạo {v}"                           # X adhipati (= 1-03 / 1-05 / 2-05 / 2-10 / 2-11)
VIPAKA_AND = "là quả của nghiệp và {c}"                   # vipāko X eko khandho (1-02 / 2-05 / 2-10 form)
SINH_SAU = "sinh ra sau"                                  # pacchājātā (B «các khối X sinh ra sau»)


def F(k):
    """case forms: acc sg, nom sg, nom pl, acc pl (khandhe), dat sg, gen/dat pl, fem dat sg"""
    if k.endswith("i"):                                   # uppādī (in-stem)
        return {"acc": k + "ṃ", "nom": k[:-1] + "ī", "pl": k[:-1] + "ī", "accpl": k[:-1] + "ī",
                "dat": k + "no", "gen": k + "naṃ", "fdat": k + "niyā"}
    st = k[:-1]
    return {"acc": st + "aṃ", "nom": st + "o", "pl": st + "ā", "accpl": st + "e",
            "dat": st + "assa", "gen": st + "ānaṃ", "fdat": st + "āya"}


S.CAT.update(MEM)
for _k, _v in MEM.items():
    _f = F(_k)
    S.ACC[_f["acc"]] = _k
    S.NOM[_f["nom"]] = _k

# ================================================================ family B extensions (Pañhāvāro)
for _k, _v in MEM.items():
    _f = F(_k)
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_f['nom']} dhammo", noun, True)
    B.dat(f"{_f['dat']} dhammassa", noun)
    B.nom(f"{_f['pl']} hetū", f"các gốc rễ {_v}")
    B.nom(f"{_f['nom']} eko khandho", f"một {K} {_v}", True)
    B.nom(f"{_f['pl']} khandhā", f"các {K} {_v}")
    B.nom(f"{_f['pl']} adhipati", ADHIPATI.format(v=_v), True)
    B.dat(f"{_f['gen']} khandhānaṃ", f"các {K} {_v}")
    B.nom(f"{_f['pl']} cetanā", A.CETANA.format(a=_v), True)
    B.nom(f"{_f['pl']} āhārā", f"các dưỡng chất {_v}")                     # = B «Xā āhārā»
    B.nom(f"{_f['pl']} indriyā", f"các năng lực {_v}")                     # = B «Xā indriyā»
    B.nom(f"vipāko {_f['nom']} eko khandho", f"một {K} {VIPAKA_AND.format(c=_v)}", True)   # = 1-02 / 2-05 / 2-10
    B.nom(f"pacchājātā {_f['pl']} khandhā", f"các {K} {_v}, {SINH_SAU}")   # 5-03 / 4-18 comma rule
    B.dat(f"{_f['fdat']} saddhāya", f"{B.QUALITIES['saddh']} {_v}")       # = 1-02 / 1-04 / 2-05 «niềm tin X»
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# «uppannaṃ cakkhuṃ», «anuppanne rūpe», «uppādī khandhe» …: the member after the noun (B VERBS «… chưa sinh khởi»)
ACC_SG = ["cakkhuṃ", "sotaṃ", "ghānaṃ", "jivhaṃ", "kāyaṃ", "vatthuṃ", "utuṃ", "bhojanaṃ", "senāsanaṃ"]
ACC_PL = ["rūpe", "sadde", "gandhe", "rase", "phoṭṭhabbe"]
# sampadā «sự thành tựu về …» (pi-1 sīlasampadā «sự thành tựu về giới hạnh»); vaṇṇa «vẻ đẹp» (pi-2 ^2-17 vaṇṇaṃ)
SAMPADA = "sự thành tựu về {x}"
SAMPADA_X = {"vaṇṇa": "vẻ đẹp", "sadda": "âm thanh", "gandha": "mùi", "rasa": "vị", "phoṭṭhabba": "vật xúc chạm",
             "cakkhu": "mắt", "sota": "tai", "ghāna": "mũi", "jivhā": "lưỡi", "kāya": "thân"}
for _s, _x in SAMPADA_X.items():
    B.ACC[f"{_s}sampadaṃ"] = SAMPADA.format(x=_x)
    B.nom(f"{_s}sampadā", SAMPADA.format(x=_x), True)
    ACC_SG.append(f"{_s}sampadaṃ")
for _k, _v in MEM.items():
    _f = F(_k)
    for _n in ACC_SG:
        B.ACC[f"{_f['acc']} {_n}"] = f"{B.ACC[_n]} {_v}"
    for _n in ACC_PL + ["khandhe"]:
        B.ACC[f"{_f['accpl']} {_n}"] = f"{B.ACC[_n] if _n in B.ACC else 'các ' + K} {_v}"
    for _s, _x in SAMPADA_X.items():
        B.nom(f"{_f['pl']} {_s}sampadā", f"{SAMPADA.format(x=_x)} {_v}", True)
B.nom("uppannaṃ utu", f"{B.UTU} {UP_V}", True)                            # «Uppannaṃ utu… bhojanaṃ… senāsanaṃ» (nom)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
PATTHAYA = "trong khi mong ước {x}, {v}"                                  # patthayamāno (pi-1 patthanā «sự mong ước»)
B.CLAUSE_RE[:0] = [(r"(?P<x>.+) patthayamāno (?P<v>.+)", PATTHAYA)]
_clause_prev = B.clause


def clause(c):
    """+ ^7-18-4 «X aniccato dukkhato anattato…pe… Y»: the verb (vipassati) is inside the cut; rendered as written,
    without a verb: «X là vô thường, là khổ đau, là cái không phải tự ngã… Y» (reported)"""
    m = re.fullmatch(r"(?P<x>.+) aniccato dukkhato anattato vipassati…pe… (?P<y>.+)", c.strip())
    if m:   # «X… Y… Z aniccato … vipassati…pe… W»: the verb before the whole list (= B «… mắt… chỗ dựa là vô thường»)
        try:
            return B.SEE_ANICCA.format(x=B.acc(m["x"])) + "… " + clause(m["y"])
        except (KeyError, ValueError):
            pass
    m = re.fullmatch(r"(?P<x>.+) aniccato dukkhato anattato…pe… (?P<y>.+)", c.strip())
    if m:
        try:
            return B.SEE_ANICCA.split("{x} ")[1].join([B.acc(m["x"]) + " ", "… "]) + clause(m["y"])
        except (KeyError, ValueError):
            pass
    return _clause_prev(c)


B.clause = clause

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("domanassaṃ uppajjati dibbena", "domanassaṃ uppajjati, dibbena"),     # ^7-18-10 comma missing (cf. ^7-18-17)
    ("dibbāya sotudhātuyā", "dibbāya sotadhātuyā"),                        # ^7-18-17 «sotu-» for «sota-»
    ("senāsanaṃ upanissāya jhānaṃ uppādeti vipassanaṃ",                    # ^7-18-9 (1) comma missing
     "senāsanaṃ upanissāya jhānaṃ uppādeti, vipassanaṃ"),
    ("upādārūpānaṃ cakkhāyatanaṃ", "upādārūpānaṃ, cakkhāyatanaṃ"),        # ^7-18-8 separator missing
]
_normalize_prev = M3.normalize


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _normalize_prev(t)


M3.normalize = normalize

# ================================================================ Pañhāvāro lines new in this chapter
_vib_line_prev = M3.vib_line
LAB_RESTART = re.compile(r"(?P<a>.+? paccayo) – (?P<l>ārammaṇūpanissayo, pakatūpanissayo)…pe… "
                         r"(?P<p>pakatūpanissayo) – (?P<r>.+)")


def vib_line(text):
    """^7-18-9 (1): «… – ārammaṇūpanissayo, pakatūpanissayo…pe… pakatūpanissayo – …» (the second label follows
    «…pe…» in the same sentence, lower case): labels, «…», then «nương tựa mạnh mẽ tự nhiên – …» as in B"""
    m = LAB_RESTART.fullmatch(normalize(text).strip())
    if m:
        head = _vib_line_prev(m["a"] + ".")[:-1]
        tail = _vib_line_prev(cap(m["p"]) + " – " + m["r"])
        return f"{head} – {B.labels(m['l'])}… {low(tail[0]) + tail[1:]}"
    return _vib_line_prev(text)


M3.vib_line = vib_line

# ================================================================ headings and exact lines
S.PACCAYA_MODE.setdefault("Paccanīyānulomaṃ", A.EXACT["Paccanīyānulomaṃ."][:-1])   # heading ^7-2-1-1-12-9-0
TIKA_HEAD = S.translate_heading_text("Uppannattikaṃ")
M3.EXACT_03.update({
    "Uppannattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
})


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [
    ("sự thành tựu về giới hạnh", 1),      # pi-1 ^1-1370 sīlasampadā
    ("dựa vào vẻ đẹp", 2),                 # pi-2 vaṇṇaṃ paṭicca
    ("sự mong ước", 1),                    # patthanā
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-12 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
    probs = S.check_lines(pali, text, "2-12")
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
