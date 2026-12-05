# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-16-paccaniyanuloma-duka.md (Dhammapaccanīyānulome dukapaṭṭhānaṃ).

Follows the paccanīyānuloma division frames set by 5-15 (build_5-15_vi: DIVISION pattern, REL frames, SINH_END
comma rule, notes): a NEGATED pair member is the basis, a POSITIVE pair member arises.
    na<X> dhammaṃ paṭicca <Y> dhammo uppajjati Zpaccayā
        = «Tùy thuộc vào hiện tượng không phải loại <X> mà hiện tượng <Y> sinh khởi do điều kiện Z»
negated side = 5-04 (build_5-04_vi.cats_vi: «hiện tượng không phải loại <pi-1 member>», a leading «là» dropped;
               a member that is itself negative keeps its pi-1 form; X ceva Y ca «vừa … vừa …»; stacked pairs keep
               their first word un-negated);
positive side = 5-02 (build_5-02_vi.MEM / CEVA / STACK: the pi-1 member verbatim, «là» kept: «hiện tượng là gốc rễ»);
pañhā lines = family B (build_1-01B_vi.gives: «cho A và B» for «A-assa ca B-assa ca dhammassa»), its lexicon extended
in memory with this chapter's subjects and datives; count lines = family B (count_line);
notes = 5-09 (note) / 5-03 (the «Yathā kusalattike …» counting note).
Their tables are extended in memory only; no other file changes.

Importing writes nothing; run
    python -I -X utf8 -B build_5-16_vi.py            builds the chapter
    python -I -X utf8 -B build_5-16_vi.py --debug    prints the lines no rule covers (writes nothing)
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
C = importlib.import_module("build_1-01C_vi")         # family C (vāra relation words)
P = importlib.import_module("build_5-15_vi")          # the paccanīyānuloma division setter
N4 = importlib.import_module("build_5-04_vi")         # negated pair members (Paccanīya duka)
M2 = importlib.import_module("build_5-02_vi")         # positive pair members (anuloma dukaduka)
M9 = importlib.import_module("build_5-09_vi")         # notes of the mirror division (anulomapaccanīya)
N3 = importlib.import_module("build_5-03_vi")         # NEG, BEFORE_VERB, the counting note, CASES

CH = "5-16-paccaniyanuloma-duka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ division heading and closing (5-15 pattern)
DIV_PALI = "Dhammapaccanīyānulome dukapaṭṭhānaṃ"
DIVISION = S.translate_heading_text(DIV_PALI)
CLOSE_DIVISION = P.CLOSE.format(x=DIVISION)
assert DIVISION == P.DIVISION.replace("theo bộ ba", "theo bộ đôi") == \
    "Các quan hệ điều kiện theo bộ đôi trong chiều nghịch rồi thuận theo hiện tượng"

# ================================================================ negated basis (5-04, extended in memory)
NEG_EXTRA = [("naogh", "a", "là dòng lũ"), ("nayog", "a", "là ách"), ("nanīvaraṇ", "a", "là chướng ngại")]
for _f, _v in N4._forms(NEG_EXTRA, lambda m: N3.NEG.format(x=N4._drop_la(m))).items():
    assert N4.NEG_FORM.get(_f, _v) == _v, _f
    N4.NEG_FORM[_f] = _v
# ^7-70-17 «Naāsavañceva anāsavañca» (as written: the second word carries no «na»): «vừa <NEG āsava> vừa <anāsava>»
BASIS_SPECIAL = {
    "naāsavañceva anāsavañca": S.CAT_NOUN.format(a=N4.BOTH.format(x=N4.NEG_FORM["naāsavaṃ"][0],
                                                                  y=M2.MEM["anāsav"][1])),
}


def basis(phrase):
    key = low(phrase.strip())
    if key in BASIS_SPECIAL:
        return BASIS_SPECIAL[key]
    return N4.cats_vi(phrase)


# ================================================================ positive arising member (5-02 phrase table)
def arising_items(phrase):
    """'hetu ca nahetu ca' / 'hetu ceva sahetuko ca' / 'nahetu sahetuko' -> [«hiện tượng …», …] (one member each)"""
    words = M2._norm(phrase).split()
    results = set()
    for parse in M2._parses(words, "nom"):
        items, cur = [], []
        for vi, closes in parse:
            cur.append(vi)
            if closes:
                items.append(cur)
                cur = []
        if cur:
            items.append(cur)
        if all(len(it) == 1 for it in items):
            results.add(tuple(S.CAT_NOUN.format(a=it[0]) for it in items))
    if len(results) != 1:
        raise ValueError(f"{len(results)} readings of {phrase!r}: {sorted(results)[:3]}")
    return list(results.pop())


def arising(phrase):
    return join_and(arising_items(phrase))


# ================================================================ pañhā lines: family B lexicon (in memory)
def _put(key, val):
    assert B.LEX.get(key, val) == val, (key, B.LEX[key], val)
    B.LEX[key] = val


for _st in ("nasanidassan", "naanidassan", "nasaraṇ", "naaraṇ"):
    _put(f"{_st}o dhammo", ("NOM", S.CAT_NOUN.format(a=N4.NEG_FORM[_st + "o"][0]), True))
for _st in ("sanidassan", "anidassan", "saraṇ", "araṇ"):
    _put(f"{_st}assa dhammassa", ("DAT", S.CAT_NOUN.format(a=M2.MEM[_st][1])))
# two members joined by ca … ca on ONE dhammassa: «cho A và B» (= family B «kusalassa ca abyākatassa ca dhammassa»)
_put("saraṇassa ca araṇassa ca dhammassa",
     ("DAT", join_and([S.CAT_NOUN.format(a=M2.MEM[s][1]) for s in ("saraṇ", "araṇ")])))
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
assert B.gives("kusalo dhammo kusalassa ca abyākatassa ca dhammassa hetupaccayena paccayo") == (
    "hiện tượng thiện làm điều kiện bằng điều kiện gốc rễ cho hiện tượng thiện và hiện tượng không xác định "
    "về mặt đạo đức")

# ================================================================ notes, counts
CASES = N3.CASES                                      # «{n} trường hợp» (5-03 / 5-15)
CASE_WORDS = {"ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "satta"}
COUNTED_KEY = ("(Yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi "
               "gaṇitaṃ evaṃ gaṇetabbaṃ.)")            # 5-03; here with a comma before «evaṃ»
NOTES = {COUNTED_KEY.replace("gaṇitaṃ evaṃ", "gaṇitaṃ, evaṃ"): N3.NOTES[COUNTED_KEY]}


def note(s):
    s = s.strip()
    if s in NOTES:
        return NOTES[s]
    return M9.note(s)


# ================================================================ sentences
FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) "
                      r"(?P<c>\S+paccayā)")
PANHA_RE = re.compile(r".+ \S+paccayena paccayo(?:, \S+paccayena paccayo)*")


def frame(m):
    bv = arising(m["b"])
    if P.SINH_END.search(bv):                         # «… phái sinh, sinh khởi …» (5-03 / 4-18 / 5-15 rule)
        bv += N3.BEFORE_VERB
    return P.REL["paṭicca"]["FRAME"].format(a=basis(m["a"]), b=bv, c=A.cond_chain(m["c"]))


def piece(p):
    p = p.strip()
    if low(p) in CASE_WORDS:                          # «… tīṇi»
        return CASES.format(n=S.NUMW[low(p)])
    m = FRAME_RE.fullmatch(p)
    if m:
        return frame(m)
    if PANHA_RE.fullmatch(p):
        return B.gives(low(p))
    if B.loc_key(p.split()[0]):                       # «… hetuyā nava»
        return low(B.count_line(cap(p) + "."))[:-1]
    raise ValueError(f"unknown piece: {p!r}")


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)\.?", s):                # «(3)», «(1).»: digits stay
        return s
    if s.startswith("("):
        return note(s)
    if s.endswith(".") and low(s[:-1]) in CASE_WORDS:  # «Tīṇi.» «Ekaṃ.» «Dve.»
        return cap(CASES.format(n=S.NUMW[low(s[:-1])])) + "."
    if B.loc_key(re.match(r"[^\s,.…]+", s).group(0)):  # count line: «Hetuyā nava, …» / «Nahetuyā dve, …»
        return B.count_line(s)
    if "paccayena paccayo" in s and "…" not in s:    # whole pañhā sentence (chains, notes): family B as is
        return B.vib_sentence(s)
    body, dot = (s[:-1], ".") if s.endswith(".") else (s, "")
    tail = ""
    m = re.fullmatch(r"(?P<b>.+?) ?(?P<n>\([^()]+\))", body)   # «… nahetupaccayā (saṃkhittaṃ)», «…… (saṃkhittaṃ)»
    if m and not m["n"][1:-1].isdigit() and "paccayena paccayo" not in body:
        body, tail = m["b"], " " + note(m["n"])
    trail = body.endswith("…")
    pieces = [x for x in re.split(r"…(?:pe…)?", body) if x.strip()]
    out = cap("… ".join(low(piece(x)) if i else piece(x) for i, x in enumerate(pieces)))
    if trail:
        out += "…"
    if tail:
        return out + tail + dot
    return out if trail else out + "."


def norm(t):
    return re.sub(r"\s+…", "…", t)                    # «hetupaccayā …pe…» / «hetupaccayā … hetuyā»: no space


def body_line(t):
    return " ".join(sentence(x) for x in A.split_sents(norm(t).strip()))


def text_line(t):
    if t == f"{DIV_PALI} niṭṭhitaṃ.":
        return CLOSE_DIVISION
    return body_line(t)


# ================================================================ headings
GROUP_ADI = {   # «7-13. Cūḷantaradukādi», «55-68. Mahantaradukādi»: the in-between pairs and the rest
    "Cūḷantaradukādi": "Cūḷantaradukaṃ", "Mahantaradukādi": "Mahantaradukaṃ",
}
# «20-54. Saññojanādichagocchakāni» (the six clusters from saṃyojana on): «Sáu nhóm: nhóm về xiềng xích và các mục
# khác» (cha «sáu» + nhóm as 4-17 «Sáu nhóm …»; the ādi part = sample ADI with the pi-1 cluster name)
CHA_GOCCHAKA = "{n} nhóm: {x}"
CHA_RE = re.compile(r"(?P<x>\S+?)ādichagocchakāni")


def heading(text):
    if text == DIV_PALI:
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)?\. )(?P<t>.+)", text)
    num, t = (m["num"], m["t"]) if m else ("", text)
    if t in GROUP_ADI:
        return num + S.ADI.format(x=S.translate_heading_text(GROUP_ADI[t]))
    m = CHA_RE.fullmatch(t)
    if m:
        g = low(S.translate_heading_text(m["x"] + "agocchakaṃ"))   # Saññojan|ādi = Saññojana + ādi
        return num + CHA_GOCCHAKA.format(n=cap(S.NUMW["cha"]), x=S.ADI.format(x=g))
    if t == "Paccanīyuddhāro":
        return B.PACCANIYUDDHARA                      # family B «Phần trích xuất cho chiều nghịch»
    return num + N4.heading(t)


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build(debug=False):
    lines = S.read_pali(CH).split("\n")
    out = []
    for l in lines:
        if not l.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(l))
        except (ValueError, KeyError, AssertionError, IndexError, TypeError, AttributeError) as e:
            if not debug:
                raise
            print("UNCOVERED", repr(e)[:200], "|", l[:100])
            out.append(l)
    return lines, unicodedata.normalize("NFC", "\n".join(out))


# ================================================================ cross-book asserts
CROSS_BOOK = [("Các hiện tượng là dòng lũ", 1), ("Các hiện tượng là ách", 1), ("Các hiện tượng là chướng ngại", 1),
              ("Các hiện tượng không phải là đối tượng của ô nhiễm", 1), ("Nhóm về gốc rễ", 1),
              ("Bộ đôi xen giữa nhỏ", 1), ("Bộ đôi xen giữa lớn", 1), ("Nhóm về sự bám víu", 1),
              ("Nhóm về phiền não", 1), ("Bộ đôi cuối", 1), ("đã hoàn tất", 1)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-16 cross-book asserts: {len(CROSS_BOOK)} strings found")


def self_checks():
    assert basis("Nahetuṃ") == "hiện tượng không phải loại gốc rễ"
    assert basis("Nanahetuṃ") == "hiện tượng không phải loại không phải là gốc rễ"
    assert basis("Nahetuṃ nasahetukaṃ") == "hiện tượng vừa không phải là gốc rễ vừa không phải loại có gốc rễ"
    assert arising("hetu") == "hiện tượng là gốc rễ"
    assert arising("hetu ca nahetu ca") == "hiện tượng là gốc rễ và hiện tượng không phải là gốc rễ"
    assert arising("nahetu sahetuko") == "hiện tượng không phải là gốc rễ nhưng có gốc rễ"
    # the division frames agree with 5-15 on the shared parts
    assert P.frame("nakusalaṃ", "paṭicca", "akusalo", "hetupaccayā") == \
        P.REL["paṭicca"]["FRAME"].format(a=N3.neg_noun("thiện"), b="hiện tượng bất thiện",
                                         c=A.cond_chain("hetupaccayā"))
    for n in ("(Saṃkhittaṃ.)",):
        assert note(n) == P.NOTES[n], n
    # count lines / case words agree with 5-15
    for s in ("Hetuyā nava.", "Tīṇi.", "Ekaṃ."):
        assert sentence(s) == P.sentence(s), s


def main():
    if "--debug" in sys.argv:
        _, text = build(debug=True)
        print(text)
        return
    S.check_cross_book()
    A.check_cross_book()
    N3.check_cross_book()
    N4.check_cross_book()
    M2.check_cross_book()
    P.check_cross_book()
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
                    " vừa vừa ", "không phải loại không phải loại", "và cho "):
            if bad in v:
                probs.append(f"{bad!r}: {v[:80]!r}")
    # identical Pāli sentence = identical Vietnamese
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#"):
            continue
        for s in A.split_sents(norm(S.ID_TAIL.sub("", p)).strip()):
            v = text_line(s) if "niṭṭhitaṃ" in s else sentence(s)
            assert seen.setdefault(s, v) == v, s
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
