# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-19-paccaniyanuloma-tikatika.md (Dhammapaccanīyānulome tikatikapaṭṭhānaṃ).

The paccanīyānuloma division frames of 5-15 (build_5-15_vi: REL frames, SINH_END comma rule, CLOSE), extended by
5-16 (pairs), 5-17 (Dukatika; its sentence / piece / pañhā / count / note handlers) and 5-18 (Tikaduka, the closest
model: it re-points 5-17's handlers at its own category parsers), here with the Tikatika combined categories: a
NEGATED triplet + triplet member is the basis, a POSITIVE triplet + triplet member arises.
    na<T1> na<T2> dhammaṃ paccayā / paṭicca <T1'> <T2'> dhammo uppajjati Xpaccayā
        = «Lấy / Tùy thuộc vào hiện tượng vừa không phải loại <T1> vừa không phải loại <T2> (làm điều kiện) mà
           hiện tượng vừa <T1'> vừa <T2'> sinh khởi do điều kiện X»
negated side = 5-07 (build_5-07_vi.comb_list: «hiện tượng vừa không phải loại <T1> vừa không phải loại <T2>»);
positive side = 5-01 (build_5-01_vi.tikatika_noun = 5-07 tikatika_noun without the negation, pi-1 wording, Pāli
               order; vipāka keeps «là»);
pañhā lines = family B (build_1-01B_vi.gives through 5-17's panha; its lexicon gets this chapter's subjects and
               datives in memory);
count lines = family B (count_line), runs of conditions sharing a count = 4-10;
headings = 5-07 / 5-01 (Tikatika heading «<Bộ ba về …> với <bộ ba về …>»), 5-15 («Cặp bộ ba về …»).
5-17's handlers are re-pointed in memory at this chapter's category parsers (as 5-18 does); no other file changes.

Importing writes nothing; run
    python -I -X utf8 -B build_5-19_vi.py            builds the chapter
    python -I -X utf8 -B build_5-19_vi.py --debug    prints the lines no rule covers (writes nothing)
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
M18 = importlib.import_module("build_5-18_vi")        # the same division with the Tikaduka (closest model)
M17 = M18.M17                                         # build_5-17_vi (sentence / piece / pañhā / note handlers)
K = importlib.import_module("build_5-07_vi")          # Tikatika setter (negated Tikatika, headings)
F1 = importlib.import_module("build_5-01_vi")         # anuloma Tikatika (positive Tikatika form, headings)
B5 = M17.B5                                           # build_5-03_vi (negated triplet members, triplet headings)
D = M17.D                                             # build_4-10_vi
try:                                                  # the mirror division (anulomapaccanīya tikatika), if built
    M13 = importlib.import_module("build_5-13_vi")
except ImportError:
    M13 = None

CH = "5-19-paccaniyanuloma-tikatika.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ division heading and closing (5-15 pattern)
DIV_PALI = "Dhammapaccanīyānulome tikatikapaṭṭhānaṃ"
DIVISION = S.translate_heading_text(DIV_PALI)
CLOSE_DIVISION = P.CLOSE.format(x=DIVISION)
assert DIVISION == P.DIVISION.replace("theo bộ ba", "theo bộ ba với bộ ba") == \
    F1.DIVISION.replace("chiều thuận", "chiều nghịch rồi thuận") == \
    "Các quan hệ điều kiện theo bộ ba với bộ ba trong chiều nghịch rồi thuận theo hiện tượng"


# ================================================================ negated basis (5-07)
def neg_list(text):
    return K.comb_list(text)


# ================================================================ positive arising (5-01 form)
TRI_POS = dict(M17.TRI_POS)                           # pi-1 triplet members (5-15 POS_VI), every case form
for _f in ("vipākadhamma", "nevavipākanavipākadhamma"):    # «vipākadhammadhammo kusalo» (triplet word glued)
    TRI_POS[_f + "dhammo"] = P.POS_VI[P.FORMS[_f][0]]


def pos_items(text, case="nom"):
    """'akusalo sukhāya vedanāya sampayutto' / 'ajjhattassa kusalassa' -> [«hiện tượng vừa … vừa …», …]
    every item = two triplet phrases (+ «ca»); «case» is not needed (TRI_POS holds every case form)"""
    words = low(text.strip()).split()
    results = set()

    def rec(i, acc):
        if i == len(words):
            results.add(tuple(acc))
            return
        for j in range(i + 1, len(words) + 1):
            t1 = " ".join(words[i:j])
            if t1 not in TRI_POS:
                continue
            for k in range(j + 1, len(words) + 1):
                t2 = " ".join(words[j:k])
                if t2 not in TRI_POS:
                    continue
                noun = K.tikatika_noun(TRI_POS[t1], TRI_POS[t2])
                if k < len(words) and words[k] == "ca":
                    rec(k + 1, acc + [noun])
                rec(k, acc + [noun])

    rec(0, [])
    if len(results) != 1:
        raise ValueError(f"{len(results)} readings of {text!r} ({case}): {sorted(results)[:3]}")
    return list(results.pop())


def pos_list(text, case="nom"):
    return join_and(pos_items(text, case))


# 5-17's frame / pañhā / fragment handlers, re-pointed at this chapter's categories (in memory, as 5-18 does)
M17.neg_list = neg_list
M17.pos_list = pos_list

# ================================================================ counts, notes
n = M17.n
CASES, ONLY, PANHA, KATABBA, GANITAKA = M17.CASES, M17.ONLY, M17.PANHA, M17.KATABBA, M17.GANITAKA
MULA, DUKA_MULA = M17.MULA, M17.DUKA_MULA
MULANI = M18.MULANI                                   # «chuỗi khởi đầu» (mūlāni, 5-18)
EACH = "mỗi trường hợp {n}"                          # dve dve (distributive): «two each»
ALL = "tất cả"                                        # sabbaṃ
NUMS_NEW = {"ekavīsati": "hai mươi mốt", "catuvīsa": "hai mươi bốn"}
for _k, _v in NUMS_NEW.items():
    assert S.NUMW.get(_k, _v) == _v and B.NUM.get(_k, _v) == _v, _k
    S.NUMW.setdefault(_k, _v)
    B.NUM.setdefault(_k, _v)


def tika_head(word):
    return low(K.tika_name(word))


NEW_NOTES = {
    # akusalāni eva tīṇi: «only the unwholesome ones: three»
    "(Akusalāneva tīṇi.)": f"({cap(ONLY.format(n=CASES.format(n=n('tīṇi'))))}, đều bất thiện.)",
    # cattāri gaṇitakena dve dve pañhā kātabbā: «four (bases) by counting, two questions each to be made»
    "(Cattāri gaṇitakena dve dve pañhā kātabbā.)":
        f"({cap(CASES.format(n=n('cattāri')))}, {GANITAKA}, {EACH.format(n=n('dve'))} {PANHA} {KATABBA}.)",
    "(Naakusalaṃ naabyākataṃ natthi.)":
        f"(Không có {B5.neg_noun(B5.MEMBERS['akusala'][2])} và {B5.neg_noun(B5.MEMBERS['abyākata'][2])}.)",
    "(Atītattikaṃ uppannattikasadisaṃ.)":
        S.SADISA.format(x=K.tika_name("Atītattikaṃ"), y=tika_head("uppannattikaṃ")),
    "(Naanidassanasappaṭighanaabyākatamūlāni sattameva, dukamūlāni sattameva, sabbaṃ ekavīsatimeva.)":
        (f"(Các {MULA.format(x=neg_list('naanidassanasappaṭighaṃ naabyākataṃ'))} {ONLY.format(n=n('satta'))}, "
         f"các {DUKA_MULA} {ONLY.format(n=n('satta'))}, {ALL} {ONLY.format(n=n('ekavīsati'))}.)"),
    "(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi pañhāvārampi "
    "vitthāretabbaṃ.)":
        (f"(Cả {join_and(low(S.SECTION[v]) for v in K.VARO6)} đều {D.VITTHARETABBA}.)"),
}
for _k, _v in NEW_NOTES.items():
    assert M17.NOTES.get(_k, _v) == _v, _k
    M17.NOTES[_k] = _v

_piece = M17.piece


def piece(p):
    """5-17 piece, plus «… cha pañhā» (a count of questions after a cut-short pañhā line)"""
    m = re.fullmatch(r"(\S+) pañhā", p.strip())
    if m and m[1] in S.NUMW:
        return f"{n(m[1])} {PANHA}"
    return _piece(p)


M17.piece = piece
_sentence = M17.sentence


def sentence(s):
    m = re.fullmatch(r"Hetuyā (\S+) pañhā\.", s.strip())          # «Hetuyā cha pañhā.»
    if m:
        return cap(S.COUNT_LOC.format(c=S.cond_name("hetu"), n=n(m[1]))) + f" {PANHA}."
    return _sentence(s)


# ================================================================ lines
def norm(t):
    t = re.sub(r"(?<=\S) (…)", r"\1", t)              # «hetupaccayā … hetuyā» -> «hetupaccayā… hetuyā» (= 5-15 / 5-07)
    # «navipākadhammadhammaṃ paccayā» = navipākadhamma dhammaṃ (= 5-15 / 5-17); a glued word before another
    # triplet word («vipākadhammadhammo kusalo dhammo») stays one word (TRI_POS / 5-07 TRI_F)
    return re.sub(r"dhammadhamm(aṃ|o)(?= (?:paṭicca|paccayā|uppajjati|uppajjanti)\b)", r"dhamma dhamm\1", t)


def text_line(t):
    if t == f"{DIV_PALI} niṭṭhitaṃ.":
        return CLOSE_DIVISION
    return " ".join(sentence(x) for x in M18.split_sents(norm(t).strip()))


# ================================================================ headings
K.ADI_STEM.setdefault("Uppann", "Uppanna")            # «Uppannādittikāni» (= 5-07 Xādittikāni)


def tika_part(word):
    m = re.fullmatch(r"(?P<x>\S+?)ttikadvaya(?:ṃ)?", word)     # Xttikadvaya (= 5-15 «Cặp bộ ba về …»)
    if m:
        return P.DVAYA.format(t=low(B5.heading(cap(m["x"]) + "ttikaṃ")))
    return K.tika_name(word)


def heading(text):
    if text == DIV_PALI:
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<t>.+)", text)
    num, t = (m["num"], m["t"]) if m else ("", text)
    m = re.fullmatch(r"(?P<t>\S+?)-(?P<u>\S+)", t)
    return num + K.TIKATIKA_HEAD.format(t=tika_part(m["t"]), d=low(tika_part(m["u"])))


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
CROSS_BOOK = [(B5.PI1_LINE[k], 1) for k in ("kusala", "sukha", "vipāka", "vipākadhamma", "sanidassana",
                                             "anidassanaappaṭigha", "bahiddhā", "atītārammaṇa")] + [
    ("đã hoàn tất", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-19 cross-book asserts: {len(CROSS_BOOK)} strings found")


def self_checks():
    # the negated side = 5-07, the positive side = 5-01, the division frame = 5-15
    assert neg_list("Nakusalaṃ nasukhāya vedanāya sampayuttaṃ") == \
        "hiện tượng vừa không phải loại thiện vừa không phải loại gắn liền với cảm giác dễ chịu"
    for ph, case in (("akusalo sukhāya vedanāya sampayutto", "nom"), ("kusalo vipākadhammadhammo", "nom"),
                     ("sanidassanasappaṭigho abyākato", "nom"), ("abyākatassa upādinnupādāniyassa", "gen"),
                     ("pītisahagatassa abyākatassa", "gen"), ("ajjhattassa kusalassa", "gen"),
                     ("parittārammaṇo kusalo", "nom"), ("kusalassa uppannassa", "gen")):
        assert pos_list(ph, case) == F1.comb_list(ph, case), ph
    assert pos_list("akusalo sukhāya vedanāya sampayutto") == \
        "hiện tượng vừa bất thiện vừa gắn liền với cảm giác dễ chịu"
    assert P.REL["paccayā"]["FRAME"].startswith("Lấy {a} làm điều kiện mà {b}")
    # family B: two members joined by ca … ca on one dhammassa = «cho A và B»
    assert B.gives("kusalo dhammo kusalassa ca abyākatassa ca dhammassa hetupaccayena paccayo") == (
        "hiện tượng thiện làm điều kiện bằng điều kiện gốc rễ cho hiện tượng thiện và hiện tượng không xác định "
        "về mặt đạo đức")
    # shared notes and counts agree with 5-15 … 5-18
    assert M17.note("(Saṃkhittaṃ.)") == P.NOTES["(Saṃkhittaṃ.)"]
    for s in ("Hetuyā tīṇi.", "Dve.", "Ekaṃ."):
        assert sentence(s) == M18.M16.sentence(s), s
    # Tikatika headings = 5-07 / 5-01; «Cặp …» = 5-15 / 5-18
    for h in ("1-1. Kusalattika-vedanāttikaṃ", "8-1. Dassanattika-kusalattikaṃ", "9-1. Dassanahetuttika-kusalattikaṃ",
              "22-1. Sanidassanattika-kusalattikaṃ"):
        assert heading(h) == F1.heading(h), h
    assert heading("1-17-18. Kusalattika-atītattikadvayaṃ").endswith(
        " với " + low(M18.TRI_HEAD["Atītattikadvaya"]))
    if M13 is not None:                               # the mirror division: same words on the shared parts
        print("build_5-13_vi present: check its shared Tikatika parts by hand")


def main():
    if "--debug" in sys.argv:
        _, text = build(debug=True)
        print(text)
        return
    S.check_cross_book()
    A.check_cross_book()
    B5.check_cross_book()
    K.check_cross_book()
    P.check_cross_book()
    M17.check_cross_book()
    M18.check_cross_book()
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
                    " vừa vừa ", "và cho ", "….", ". .", "  ", "dhamma", "paccay", "không phải loại không phải loại"):
            if bad in v:
                probs.append(f"{bad!r}: {v[:80]!r}")
    # identical Pāli sentence = identical Vietnamese
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#") or "niṭṭhitaṃ" in p:
            continue
        for s in M18.split_sents(norm(S.ID_TAIL.sub("", p)).strip()):
            v = sentence(s)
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
