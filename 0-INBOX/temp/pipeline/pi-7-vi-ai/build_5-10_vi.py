# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-10-anulomapaccaniya-duka.md (Dhammānulomapaccanīye dukapaṭṭhānaṃ).

Anulomapaccanīya division (frames SET by 5-09, build_5-09_vi.py / notes-5-09.md): a POSITIVE pair member is the
basis, a NEGATED pair member arises / is conditioned:
    A dhammaṃ paṭicca naB dhammo uppajjati Xpaccayā
        = «Tùy thuộc vào hiện tượng <A> mà hiện tượng không phải loại <B> sinh khởi do điều kiện X»
    A dhammo naB dhammassa Xpaccayena paccayo
        = whatever build_1-01B_vi's gives() produces («Hiện tượng <A> làm điều kiện bằng điều kiện X cho …»;
          «naB ca naC ca dhammassa» on ONE dhammassa = «cho A và B», family B / coordinator 2026-11-23)
positive side = 5-02's pair members (MEM: pi-1 wording, «là» kept; X ceva Y ca / stacked pairs from 4-15 / 4-17);
negated side  = 5-04 (cat_items: «hiện tượng không phải loại <X>», a pair member that is itself negative keeps its
pi-1 form, X ceva Y ca negated «vừa … vừa …», stacked pairs with the head word un-negated);
headings = 5-04 pair headings (coordinator pair-heading rule; Lokiya «Bộ đôi về thế gian», pi-2);
notes / counts / pieces = 5-09 (clause table, B.count_items) with 5-02 / 5-04 / 4-16 / 4-02 clauses.

Imports build_sample_vi (S), build_5-09_vi (Z, and through it A, C, B, N, D), build_5-02_vi (P2, and through it
5-04 N4, 4-16 T, 4-02 Q, 4-15 P, 4-17 AS, 3-06 G). Their tables are extended in memory only; no other file changes.
Importing writes nothing; run
    python -I -X utf8 -B build_5-10_vi.py            builds the chapter
    python -I -X utf8 -B build_5-10_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import re
import sys
import unicodedata

HERE = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import build_sample_vi as S  # noqa: E402

Z = importlib.import_module("build_5-09_vi")      # anulomapaccanīya frame setter
A, B, C, N, D = Z.A, Z.B, Z.C, Z.N, Z.D
P2 = importlib.import_module("build_5-02_vi")     # positive pair members (anuloma dukaduka)
N4 = P2.N4                                        # 5-04 negated pair members, pair headings
T, Q, AS = P2.T, P2.Q, P2.AS
G = N4.G                                          # 3-06 (Xādidukāni)
B_STRICT = importlib.import_module("build_1-01B_vi")
assert B is B_STRICT and P2.B is B

CH = "5-10-anulomapaccaniya-duka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ division heading and closing (5-09 pattern)
MODE = "Dhammānulomapaccanīye"
DIVISION = S.PATTHANA_IN_MODE.format(p=S.PATTHANA["duka"], m=low(S.DHAMMA_MODE[MODE]))
assert DIVISION == "Các quan hệ điều kiện theo bộ đôi trong chiều thuận rồi nghịch theo hiện tượng"
assert Z.DIVISION == S.PATTHANA_IN_MODE.format(p=S.PATTHANA["tika"], m=low(S.DHAMMA_MODE[MODE]))
CLOSE = Z.CLOSE                                                    # «{x} đã hoàn tất.»

# ================================================================ positive pair members (5-02 MEM, pi-1 wording)
MEM = P2.MEM
END = P2.END
POS = {"acc": {}, "nom": {}}    # case -> Pāli phrase -> (Vietnamese member, closes a list item)


def _pos(case, key, vi, closes):
    key = key.replace("_", " ")
    assert POS[case].get(key, (vi, closes)) == (vi, closes), (case, key)
    POS[case][key] = (vi, closes)


# «X ceva na / no ca Y» written in this chapter with vippayutta (^7-64-20, as written): the pi-1 «… nhưng …» pattern
VIPP_NO_ASAVA = f"{MEM['āsavavippayutt'][1]} nhưng {MEM['noāsav'][1]}"
assert AS.PAIR["āsavasampayutta{E} ceva no ca āsava{E}"] == f"{MEM['āsavasampayutt'][1]} nhưng {MEM['noāsav'][1]}"
CEVA = list(P2.CEVA) + [("āsavavippayutt", "a", "āsav", "a", "no", VIPP_NO_ASAVA)]

for _case in POS:
    for _st, (_cl, _vi) in MEM.items():
        _b, _ca, _ce = END[_cl][_case]
        _pos(_case, _st + _b, _vi, False)
        _pos(_case, _st + _ca, _vi, True)
    for _s1, _c1, _s2, _c2, _vi in P2.STACK:                      # stacked gocchaka pairs (pi-1 member)
        _e1, _e2 = END[_c1][_case], END[_c2][_case]
        _pos(_case, f"{_s1}{_e1[0]} {_s2}{_e2[0]}", _vi, False)
        _pos(_case, f"{_s1}{_e1[0]} {_s2}{_e2[1]}", _vi, True)
for _s1, _c1, _s2, _c2, _j, _vi in CEVA:                          # basis only (accusative)
    _e1, _e2 = END[_c1]["acc"], END[_c2]["acc"]
    if _j == "ca":                                                # X ceva Y ca: its own «ca» also ends the item
        _pos("acc", f"{_s1}{_e1[2]} {_s2}{_e2[1]}", _vi, True)
    else:                                                         # X ceva na / no ca Y(ca)
        _pos("acc", f"{_s1}{_e1[2]} {_j} ca {_s2}{_e2[0]}", _vi, False)
        _pos("acc", f"{_s1}{_e1[2]} {_j} ca {_s2}{_e2[1]}", _vi, True)
_POS_WORDS = {c: sorted(((k.split(), v) for k, v in POS[c].items()), key=lambda x: -len(x[0])) for c in POS}


def pos_items(text, case):
    """'Hetuñceva sahetukañca sahetukañceva na ca hetuṃ' -> [«hiện tượng vừa là gốc rễ vừa có gốc rễ», …]
    one member phrase per item; every item but the last must close with «ca»"""
    words = low(text.strip()).split()
    memo = {}

    def parses(i):
        if i == len(words):
            return [[]]
        if i not in memo:
            out = []
            for ph, val in _POS_WORDS[case]:
                if words[i:i + len(ph)] == ph:
                    out += [[val] + r for r in parses(i + len(ph))]
            memo[i] = out
        return memo[i]

    results = set()
    for p in parses(0):
        if all(closes for _, closes in p[:-1]):
            results.add(tuple(S.CAT_NOUN.format(a=vi) for vi, _ in p))
    if len(results) != 1:
        raise ValueError(f"{len(results)} readings of the positive category {text!r} ({case})")
    return list(results.pop())


def pos_list(text, case):
    return join_and(pos_items(text, case))


# ================================================================ negated pair members (5-04 cat_items)
NEG = N.NEG                                                        # «không phải loại {x}»
assert NEG == "không phải loại {x}"
NEG_ADD = {   # forms this chapter writes that 5-04's table lacks («no» = «na», 5-06 rule)
    "noupādā": NEG.format(x="phái sinh"),
    "nocitto": NEG.format(x=N4._drop_la(MEM["citt"][1])),
    "noupādāno": NEG.format(x=N4._drop_la(MEM["upādān"][1])),
    "nacittānuparivattī": N4.NEG_FORM["nacittānuparivatti"][0],
    "nacittasaṃsaṭṭhasamuṭṭhānānuparivattī": N4.NEG_FORM["nacittasaṃsaṭṭhasamuṭṭhānānuparivatti"][0],
    # as written (double negation, reported): na + naaraṇa (^7-64-53), na + no + anāsava (^7-64-21)
    "nanaaraṇo": NEG.format(x=N4.NEG_FORM["naaraṇo"][0]),
    "nanoanāsavo": NEG.format(x=NEG.format(x=MEM["anāsav"][1])),
}
for _k, _v in NEG_ADD.items():
    assert _k not in N4.NEG_FORM, _k
    N4.NEG_FORM[_k] = (_v, None)
assert N4.NEG_FORM["noāsavo"][0] == NEG.format(x="ô nhiễm")


def neg_list(text):
    return N4.cats_vi(text)


# the two readings of a pair whose own member b is negative stay apart (5-04)
assert neg_list("nahetu") == "hiện tượng không phải loại gốc rễ"
assert neg_list("nanahetu") == "hiện tượng không phải loại không phải là gốc rễ"
assert pos_list("Nahetuṃ", "acc") == "hiện tượng không phải là gốc rễ"
assert pos_list("Hetuñceva sahetukañca sahetukañceva na ca hetuṃ", "acc") == \
    "hiện tượng vừa là gốc rễ vừa có gốc rễ và hiện tượng có gốc rễ nhưng không phải là gốc rễ"
assert pos_list("Nahetuṃ sahetukaṃ", "acc") == "hiện tượng không phải là gốc rễ nhưng có gốc rễ"

# distribution after the dash (family A tables, extended in memory): «hetuṃ dhammaṃ paṭicca …» (^7-64-1)
assert A.X_NP.get("hetuṃ dhammaṃ", pos_list("hetuṃ", "acc")) == pos_list("hetuṃ", "acc")
A.X_NP["hetuṃ dhammaṃ"] = pos_list("hetuṃ", "acc")               # «hiện tượng là gốc rễ»

# ================================================================ headings
DUKA_X = N4.DUKA_X
GROUP_X = N4.GROUP_X


def heading(text):
    if text == f"{MODE} dukapaṭṭhānaṃ":
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)?\. )(?P<t>.+)", text)    # «1-7.», «20-49.»: digits stay
    num, t = (m["num"], m["t"]) if m else ("", text)
    if t == "Paccanīyuddhāro":
        return num + B.PACCANIYUDDHARA                               # family B «Phần trích xuất cho chiều nghịch»
    m = re.fullmatch(r"(?P<x>\S+?)dukādi", t)                       # «7-8. Sappaccayadukādi»
    if m and m["x"] in DUKA_X:
        return num + S.ADI.format(x=S.DUKA_NAME.format(x=DUKA_X[m["x"]]))
    m = re.fullmatch(r"(?P<x>\S+?)ādidukāni", t)                    # «93-95. Kāmāvacarādidukāni» (3-06 pattern)
    if m and m["x"] + "a" in DUKA_X:
        return num + G.ADI_DUKANI.format(x=low(S.ADI.format(x=S.DUKA_NAME.format(x=DUKA_X[m["x"] + "a"]))))
    m = re.fullmatch(r"(?P<x>\S+?)dukāni", t)                       # «50-54. Parāmāsadukāni» (plural, no ādi)
    if m and m["x"] in GROUP_X:
        return num + "Các " + low(S.DUKA_NAME.format(x=GROUP_X[m["x"]]))
    return N4.heading(text)


# ================================================================ notes (5-09 clause table, extended in memory)
SAMKHITTA_EXTRA = {
    "pañhāvārampi evaṃ vitthāretabbaṃ": D.CLAUSE["pañhāvārampi evaṃ vitthāretabbaṃ"],      # 5-02
    "sabbattha nava": low(N4.NOTES["Sabbattha nava."][:-1]),                              # 5-04
    "sabbattha pañca": N4.NOTES["sabbattha pañca"],                                       # 5-04
    "pañca": low(N.CASES.format(n=S.NUMW["pañca"])),                                      # 5-03 «Năm trường hợp»
    "āsavagocchakasadisaṃ": f"giống như {low(S.translate_heading_text('Āsavagocchakaṃ'))}",
    # Saṅkhataṃ [dukaṃ] sappaccaya[duka]sadisaṃ: «phần về …» (4-10 / 4-16 reference form)
    "saṅkhataṃ sappaccayasadisaṃ": f"phần về {DUKA_X['Saṅkhata']} giống như phần về {DUKA_X['Sappaccaya']}",
    "sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisaṃ "
    "vitthāretabbaṃ": Q.ALL5,                                                             # 4-02 / 5-02
    "yathā kusalattike pañhāvāraṃ evaṃ vitthāretabbaṃ": low(T.YATHA_KUSALA_PANHA),        # 4-16 (no comma here)
}
for _k, _v in SAMKHITTA_EXTRA.items():
    assert Z.NOTE_CLAUSE.get(_k, _v) == _v, _k
Z.NOTE_CLAUSE.update(SAMKHITTA_EXTRA)
note = Z.note
assert note("(Sabbattha vitthāro.)") == "(" + N4.NOTES["Sabbattha vitthāro."] + ")"
assert note("(Sabbattha nava.)") == "(" + N4.NOTES["Sabbattha nava."] + ")"
assert note("(Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ.)") == "(" + T.SAHAJATA_ADI + ".)"
assert "hòa lẫn và mục về sự gắn liền" in Q.ALL5

# editorial brace note ^7-64-14 (coordinator rule: an editor's note in {…} is translated inside «[…]»)
BRACE = {"{ayaṃ saṅkhyā vicāretabbā, nalokiyanalokuttaradhammo nāma natthi}":
         f"[con số này cần được xem xét, không có cái gọi là {neg_list('nalokiyo ceva nalokuttaro ca')}]"}

# ================================================================ sentences
SLIPS = [   # word order only (^7-64-7 «nanahetu dhammo ca uppajjati» = «nanahetu ca dhammo …»; same Vietnamese)
    ("nanahetu dhammo ca uppajjati", "nanahetu ca dhammo uppajjati"),
]
FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) "
                      r"(?P<c>\S+paccayā)(?: – (?P<d>.+))?")
PANHA_RE = re.compile(r"(?P<s>.+?) (?P<sd>dhammo|dhammā) (?P<o>.+?) dhammassa (?P<k>\S+?)paccayena paccayo(?:, .+)?")
SINH_END = re.compile(r"\bsinh(?: khởi| ra)?$")                  # comma before the verb (5-03 / 4-18 rule)
ONE = N4.ONE                                                       # «Ekaṃ.» = «Một trường hợp.»
CASE_WORDS = {"tīṇi"}


def frame(m):
    b = neg_list(m["b"])
    if SINH_END.search(b):
        b += N.BEFORE_VERB
    out = S.FRAME.format(a=pos_list(m["a"], "acc"), b=b, c=S.parse_abl(m["c"]))
    if m["d"]:
        out += " – " + A.distribution(m["d"])
    return out


def panha(text):
    """register the subject / dative phrases in family B's lexicon, then let B.gives() render the line"""
    m = PANHA_RE.fullmatch(text)
    s_key = low(f"{m['s']} {m['sd']}")
    o_key = low(f"{m['o']} dhammassa")
    s_vi = pos_list(m["s"], "nom")
    o_vi = neg_list(m["o"])                                        # «A ca B ca» on one dhammassa -> «A và B»
    for key, entry in ((s_key, ("NOM", s_vi, m["sd"] == "dhammo")), (o_key, ("DAT", o_vi))):
        assert B.LEX.get(key, entry) == entry, (key, B.LEX[key], entry)
        if key not in B.LEX:
            B.LEX[key] = entry
            B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
    return B.gives_sentence(text)


def is_count(p):
    w = p.split()[0]
    return bool(B.loc_key(w)) or bool(S.ABL_RE.fullmatch(low(w)))


def count(p):
    for rx, rep in B.COUNT_SLIPS:                                  # «na ārammaṇe» = naārammaṇe (family B)
        p = rx.sub(rep, p)
    return B.count_items(p)


def piece(p):
    p = p.strip()
    if p.startswith("("):
        return note(p)
    if low(p) in CASE_WORDS:                                       # «… tīṇi»
        return N.CASES.format(n=S.NUMW[low(p)])
    m = FRAME_RE.fullmatch(p)
    if m:
        return frame(m)
    if PANHA_RE.fullmatch(p):
        return panha(p)
    if is_count(p):                                                # «… hetuyā nava»
        return count(p)
    raise ValueError(f"unknown piece: {p!r}")


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s in ONE:
        return ONE[s]
    if s.startswith("(") and FRAME_RE.fullmatch(s[1:-2] if s.endswith(".)") else ""):
        return "(" + frame(FRAME_RE.fullmatch(s[1:-2])) + ".)"    # a frame in brackets (^7-64-14)
    if s.startswith("("):
        return note(s)
    m = re.fullmatch(r"(?P<x>.+) niṭṭhitaṃ\.", s)
    if m:
        x = DIVISION if m["x"] == f"{MODE} dukapaṭṭhānaṃ" else S.translate_heading_text(m["x"])
        return CLOSE.format(x=x)
    if is_count(s):                                                # count line: Hetuyā … / Hetupaccayā naārammaṇe …
        return cap(count(s))
    body = s[:-1] if s.endswith(".") else s
    trail = body.endswith("…")
    pieces = [x for x in re.split(r"…(?:pe…)?", body) if x.strip()]
    out = cap("… ".join(low(piece(x)) if i else piece(x) for i, x in enumerate(pieces)))
    return out + ("…" if trail else ".")


def body_line(t):
    t = Z.norm(t).strip()
    for a, b in SLIPS:
        t = t.replace(a, b)
    out = []
    for chunk in re.split(r"( ?\{[^}]*\})", t):                    # editorial braces apart
        if not chunk.strip():
            continue
        if chunk.strip().startswith("{"):
            out.append(BRACE[chunk.strip()])
            continue
        out.append(" ".join(sentence(x) for x in A.split_sents(chunk.strip())))
    return " ".join(out)


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return body_line(t) + sid


def build(debug=False):
    lines = S.read_pali(CH).splitlines()
    out = []
    for i, l in enumerate(lines, 1):
        if not l.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(l))
        except (ValueError, KeyError, AssertionError, AttributeError, TypeError) as e:
            if not debug:
                raise
            print("UNCOVERED", i, repr(e)[:200])
            out.append(l)
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text))


# ================================================================ cross-book asserts
CROSS_BOOK = [("Bộ đôi về thế gian", 2), ("Bộ đôi xen giữa nhỏ", 1), ("Bộ đôi xen giữa lớn", 1),
              ("Nhóm về ô nhiễm", 1), ("Nhóm về gốc rễ", 1), ("giống như", 6), ("Tùy thuộc vào", 2),
              ("Các hiện tượng " + MEM["anāsav"][1], 1), ("Các hiện tượng " + MEM["araṇ"][1], 1),
              ("Các hiện tượng " + MEM["āsavavippayutt"][1], 1), ("Các hiện tượng " + MEM["noāsav"][1], 1),
              ("Các hiện tượng " + MEM["noupādā"][1], 1), ("Các hiện tượng " + MEM["nocitt"][1], 1)]
MODELS = ("5-02-anuloma-dukaduka.md", "5-04-paccaniya-duka.md", "5-09-anulomapaccaniya-tika.md")
# Pāli identical with 5-04 but read in the division's frame (reported): «Nadassanena / Nabhāvanāya pahātabbaṃ
# dhammaṃ paṭicca …» is the POSITIVE pair member b here (pi-1 «không cần dứt bỏ …», as every other negative-looking
# basis of this chapter: Nahetuṃ, Noāsavaṃ, Napītisahagataṃ …), the negation na + member a in 5-04.
MODEL_EXEMPT = {
    "Nadassanena pahātabbaṃ dhammaṃ paṭicca nadassanena pahātabbo dhammo uppajjati hetupaccayā. (1)",
    "Nabhāvanāya pahātabbaṃ dhammaṃ paṭicca nabhāvanāya pahātabbo dhammo uppajjati hetupaccayā. (1)",
}


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-10 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_model(pali, out_lines):
    """lines identical in Pāli (IDs aside) with the named finished chapters must be identical in Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)                         # noqa: E731
    model = {}
    for name in MODELS:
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
            if model[strip(p)][1] != strip(v) and strip(p) not in MODEL_EXEMPT:
                diff.append((i, model[strip(p)], strip(v)))
    for i, (n, a), b in diff:
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  5-10:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    if "--debug" in sys.argv:
        build(debug=True)
        return
    S.check_cross_book()
    N.check_cross_book()
    N4.check_cross_book()
    P2.check_cross_book()
    Z.check_cross_book()
    check_cross_book()
    pali, text = build()
    out_lines = text.splitlines()
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([l for l in pali if l.strip()], [l for l in out_lines if l.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
        if any(x in v for x in ("sinh khởi sinh khởi", "sinh ra sinh khởi", "hòa lẫn lẫn", " là là ", " vừa vừa ",
                                "cho cho ")):
            probs.append(f"doubled word: {v[:70]!r}")
    # identical Pāli = identical Vietnamese: every Pāli sentence maps to one Vietnamese string
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#"):
            continue
        t = Z.norm(S.ID_TAIL.sub("", p)).strip()
        for a, b in SLIPS:
            t = t.replace(a, b)
        for chunk in re.split(r"( ?\{[^}]*\})", t):
            if chunk.strip() and not chunk.strip().startswith("{"):
                for s in A.split_sents(chunk.strip()):
                    v = sentence(s)
                    if seen.setdefault(s, v) != v:
                        probs.append(f"same Pāli sentence, different Vietnamese: {s[:60]!r}")
    diff = check_model(pali, out_lines)
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert not diff, f"{len(diff)} model differences"
    assert len(out_lines) == len(pali), "line count differs"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
