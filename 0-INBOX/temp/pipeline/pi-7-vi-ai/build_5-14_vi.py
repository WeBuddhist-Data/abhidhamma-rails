# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-14-anulomapaccaniya-dukaduka.md (Dhammānulomapaccanīye dukadukapaṭṭhānaṃ;
the last anulomapaccanīya chapter, closes the Anulomapaccanīyapaṭṭhāna).

Anulomapaccanīya division (frames SET by 5-09, extended by 5-10 pairs, 5-11 Dukatika, 5-12 Tikaduka): a POSITIVE
Dukaduka category is the basis, a NEGATED Dukaduka category arises / is conditioned:
    A dhammaṃ paṭicca naB dhammo uppajjati Xpaccayā
        = «Tùy thuộc vào hiện tượng <A> mà hiện tượng <naB> sinh khởi do điều kiện X»            (5-09)
    A dhammaṃ paccayā naB dhammo uppajjati Xpaccayā
        = «Lấy hiện tượng <A> làm điều kiện mà hiện tượng <naB> sinh khởi do điều kiện X»         (family C)
    A dhammo naB dhammassa Xpaccayena paccayo
        = whatever build_1-01B_vi's gives_sentence() produces (subject / dative registered in B.LEX, as 5-10 … 5-12);
          two members joined by ca … ca on ONE dhammassa = «cho A và B» (family B)
positive Dukaduka = 5-02 (P2.comb_list: «hiện tượng vừa <D1> vừa <D2>», Pāli order, pi-1 wording, merged chains)
negated Dukaduka  = 5-08 (D8.dukaduka_noun: «hiện tượng vừa không phải loại <D1> vừa không phải loại <D2>», stacked
                    head word un-negated, ceva pairs one chain, negated compound member «… cũng không phải loại vừa …»);
                    the negated pair words (nominative / dative) are the 5-11 / 5-12 lexicon (5-04 NEG_FORM + aliases)
headings = 5-08 DUKADUKA_HEAD «<X> với <y>» with 5-02 / 5-08 / 5-04 pair names; notes / counts = 5-09 … 5-12.

Imports build_sample_vi (S), build_5-12_vi (X12, and through it 5-11, 5-10, 5-09, 5-06, 5-05, 1-01A / B / C, 5-03, 5-04,
5-02, 5-08, 4-10, 4-15, 4-16 …). Their tables are extended in memory only; no other file changes.
Importing writes nothing; run
    python -I -X utf8 -B build_5-14_vi.py            builds the chapter
    python -I -X utf8 -B build_5-14_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import re
import sys
import unicodedata

HERE = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import build_sample_vi as S  # noqa: E402

X12 = importlib.import_module("build_5-12_vi")    # anulomapaccanīya Tikaduka (5-09 / 5-10 / 5-11 frames)
X = X12.X                                         # 5-11
Y, Z, A, B, C, N, D = X.Y, X.Z, X.A, X.B, X.C, X.N, X.D
N4, P2, F5 = X.N4, X.P2, X.F5
D8 = P2.D8                                        # Dukaduka setter (negated)
B_STRICT = importlib.import_module("build_1-01B_vi")
P2_STRICT = importlib.import_module("build_5-02_vi")
D8_STRICT = importlib.import_module("build_5-08_vi")
assert B is B_STRICT and P2 is P2_STRICT and D8 is D8_STRICT

CH = "5-14-anulomapaccaniya-dukaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ division heading and closings (5-09 pattern)
MODE = "Dhammānulomapaccanīye"
DIVISION = S.PATTHANA_IN_MODE.format(p=S.PATTHANA["dukaduka"], m=low(S.DHAMMA_MODE[MODE]))
assert DIVISION == "Các quan hệ điều kiện theo bộ đôi với bộ đôi trong chiều thuận rồi nghịch theo hiện tượng"
assert DIVISION.replace("bộ đôi với bộ đôi", "bộ ba với bộ đôi") == X12.DIVISION
CLOSE = Z.CLOSE                                                    # «{x} đã hoàn tất.»
# = 5-08 «Paccanīyapaṭṭhānaṃ niṭṭhitaṃ.» / 5-02 «Anulomapaṭṭhānaṃ niṭṭhitaṃ.» with the mode word «trong chiều thuận rồi nghịch»
CLOSE_X = {
    f"{MODE} dukadukapaṭṭhānaṃ niṭṭhitaṃ.": CLOSE.format(x=DIVISION),
    "Anulomapaccanīyapaṭṭhānaṃ niṭṭhitaṃ.": CLOSE.format(x=f"{S.BOOK_TITLE} {S.VERSE_MODE['anulomapaccanīya']}"),
}
assert P2.CLOSE_X["Anulomapaṭṭhānaṃ niṭṭhitaṃ."] == CLOSE.format(x=f"{S.BOOK_TITLE} {S.VERSE_MODE['anuloma']}")
assert D8.text_line("Paccanīyapaṭṭhānaṃ niṭṭhitaṃ.") == CLOSE.format(x=f"{S.BOOK_TITLE} {S.VERSE_MODE['paccanīya']}")

# ================================================================ positive Dukaduka (5-02, extended in memory)
# «X ceva Y ca» written without its closing «ca» before the other pair word (^7-68-43 «Hetuñceva sahetukaṃ hetuṃ»,
# ^7-68-54 «Āsavañceva sāsavaṃ hetuñca»): the same member as the full form (5-02 has this for the nominative)
for _s1, _c1, _s2, _c2, _j, _vi in P2.CEVA:
    if _j == "ca":
        P2._ph("acc", f"{_s1}{P2.END[_c1]['acc'][2]} {_s2}{P2.END[_c2]['acc'][0]}", _vi, False)
P2._PH_WORDS["acc"] = sorted(((k.split(), v) for k, v in P2.PHRASE["acc"].items()), key=lambda x: -len(x[0]))


def pos_list(text, case):
    return P2.comb_list(text, case.lower())


assert pos_list("Hetuṃ sahetukaṃ", "ACC") == "hiện tượng vừa là gốc rễ vừa có gốc rễ"
assert pos_list("Hetuñceva sahetukaṃ hetuṃ", "ACC") == pos_list("Hetuñceva sahetukañca hetuṃ", "ACC")
assert pos_list("Nahetuṃ nahetuṃ sahetukaṃ", "ACC") == \
    "hiện tượng vừa không phải là gốc rễ vừa không phải là gốc rễ nhưng có gốc rễ"      # 5-02 (3 words)

# ================================================================ negated Dukaduka (5-08 noun, 5-11 / 5-12 words)
NLEX = {}


def _nadd(phrase, entry):
    key = tuple(low(phrase).split())
    if entry not in NLEX.setdefault(key, []):
        NLEX[key].append(entry)


for _k, _es in X12.LEX.items():
    for _e in _es:
        if _e[0] in ("N", "H", "CEVA"):
            _nadd(" ".join(_k), _e)
NEG = N.NEG                                                        # «không phải loại {x}»
NEG_ADD = {   # forms this chapter writes that the 5-04 / 5-10 / 5-11 / 5-12 tables lack (nominative)
    "nacittavisaṃsaṭṭho": NEG.format(x=P2.MEM["cittavisaṃsaṭṭh"][1]),            # na + pi-1 cittavisaṃsaṭṭha
    "nana ca hetu": N4.NEG_FORM["nanahetu"][0],                                    # = nanahetu (5-08 rule)
}
for _w in ("nanocittānuparivattī", "nanocittasaṃsaṭṭhasamuṭṭhāno", "nanocittasaṃsaṭṭhasamuṭṭhānasahabhū",
           "nanocittasaṃsaṭṭhasamuṭṭhānānuparivattī"):                     # na + the pair's own member b (5-12 rule)
    _p = [e for e in X12.LEX[(_w[2:],)] if e[0] == "P" and e[1] == "NOM"]
    assert len(_p) == 1, _w
    NEG_ADD[_w] = NEG.format(x=_p[0][2])
for _k, _v in NEG_ADD.items():
    assert tuple(_k.split()) not in NLEX or not any(e[0] == "N" for e in NLEX[tuple(_k.split())]), _k
    _nadd(_k, ("N", "NOM", _v))
NMAXW = max(len(k) for k in NLEX)
STACK_NEXT = {"không phải là gốc rễ": ("nasahetuk", "naahetuk"),          # 5-08 STACK_NEXT (head word un-negated)
              "không gắn liền với ô nhiễm": ("nasāsav", "naanāsav")}
assert set(STACK_NEXT) == {v for v in D8.HEAD.values()}, D8.HEAD


def _nunits(words, i):
    for n in range(1, NMAXW + 1):
        for e in NLEX.get(tuple(words[i:i + n]), ()):
            yield e, i + n


def _ok(e_case, case):
    return e_case in (case, "ANY")


def _pieces(words, i, case):
    """pair pieces at word i: [member] | [member, member] (naX ceva naY (ca)) | [head, member] (stacked pair)"""
    res = []
    for e, j in _nunits(words, i):
        if e[0] == "N" and _ok(e[1], case):
            res.append(([e[2]], j))
            for e2, k in _nunits(words, j):
                if e2[0] != "CEVA":
                    continue
                for e3, m in _nunits(words, k):
                    if e3[0] == "N" and _ok(e3[1], case):
                        res.append(([e[2], e3[2]], m))
                        if m < len(words) and words[m] == "ca":       # the «ca» closing the ceva pair
                            res.append(([e[2], e3[2]], m + 1))
        if e[0] == "H" and _ok(e[1], case) and j < len(words) and words[j].startswith(STACK_NEXT[e[2]]):
            for e2, k in _nunits(words, j):
                if e2[0] == "N" and _ok(e2[1], case):
                    res.append(([e[2], e2[2]], k))
    return res


def neg_items(text, case):
    words = low(text.strip()).split()
    memo = {}

    def items(i):                                   # -> list of [(members, closed by ca)]
        if i == len(words):
            return [[]]
        if i not in memo:
            out = []
            for p1, j in _pieces(words, i, case):
                for p2, k in _pieces(words, j, case):
                    for kk, closes in ((k + 1, True), (k, False)) if k < len(words) and words[k] == "ca" else ((k, False),):
                        out += [[(p1 + p2, closes)] + r for r in items(kk)]
            memo[i] = out
        return memo[i]

    res = {tuple(D8.dukaduka_noun(m) for m, _ in r) for r in items(0) if all(c for _, c in r[:-1])}
    if len(res) != 1:
        raise ValueError(f"{len(res)} readings of the negated category {text!r} ({case})")
    return list(res.pop())


def neg_list(text, case):
    return join_and(neg_items(text, case))


# the negated Dukaduka nouns equal the setter's (5-08 parses the accusative forms)
for _nom, _acc in (("nahetu nasahetuko", "nahetuṃ nasahetukaṃ"), ("nanahetu nasahetuko", "nanahetuṃ nasahetukaṃ"),
                   ("nahetu nahetu nasahetuko", "nahetuṃ nahetuṃ nasahetukaṃ"),
                   ("nahetu nahetu ceva naahetuko ca", "nahetuṃ nahetuñceva naahetukañca"),
                   ("nasaraṇo nahetu", "nasaraṇaṃ nahetuṃ"), ("nahetu naāsavo", "nahetuṃ naāsavaṃ")):
    assert neg_list(_nom, "NOM") == D8.comb_list(_acc), (_nom, neg_list(_nom, "NOM"), D8.comb_list(_acc))
assert neg_list("nahetussa nasahetukassa ca nanahetussa nasahetukassa ca", "DAT") == \
    "hiện tượng vừa không phải loại gốc rễ vừa không phải loại có gốc rễ và " \
    "hiện tượng vừa không phải loại không phải là gốc rễ vừa không phải loại có gốc rễ"

# ================================================================ headings
DUKADUKA_HEAD = D8.DUKADUKA_HEAD                                   # «{t} với {d}»


def duka_part(word):
    """pair-group name (capitalised): 5-02 / 5-08 names, plus the «…ādi» groups of this chapter"""
    w = low(word)
    w = w[:-1] if w.endswith("ṃ") else w
    m = re.fullmatch(r"(?P<x>\S+?)ādidukāni", w)                    # hetusahetukādidukāni (5-05 / 5-11)
    if m and w not in D8._PART:
        return F5._many_duka(cap(m["x"]) + "a")
    m = re.fullmatch(r"(?P<x>\S+?)ādigocchaka", w) or re.fullmatch(r"(?P<x>\S+?a)gocchakādi", w)
    if m:                                                           # saññojanādigocchakaṃ / Saññojanagocchakādi
        x = m["x"] if m["x"].endswith("a") else m["x"] + "a"
        return S.ADI.format(x=S.GOCCHAKA_NAME.format(x=S.GOCCHAKA_X[cap(x)]))
    m = re.fullmatch(r"(?P<x>\S+?)dukādi", w)                       # cūḷantaradukādi, hetudukādi … (5-10 Xdukādi)
    if m:
        k = cap(m["x"]) + "dukaṃ"
        if k in S.ANTARADUKA:
            return S.ADI.format(x=S.ANTARADUKA[k])
        return S.ADI.format(x=S.DUKA_NAME.format(x=N4.DUKA_X[cap(m["x"])]))
    return P2.duka_part(w)


assert duka_part("sahetukādidukāni") == D8.duka_part("sahetukādidukāni")
assert duka_part("Sappaccayadukādi") == Y.heading("7-8. Sappaccayadukādi")[len("7-8. "):]   # = 5-10


def heading(text):
    if text == f"{MODE} dukadukapaṭṭhānaṃ":
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<t>.+)", text)    # «1-3-5.», «100-14-54.»: digits stay
    num, t = (m["num"], m["t"]) if m else ("", text)
    m = re.fullmatch(r"(?P<a>[^-\s]+)-(?P<b>[^-\s]+)", t)
    if m and not t.endswith("paccayā"):
        return num + DUKADUKA_HEAD.format(t=cap(duka_part(m["a"])), d=low(duka_part(m["b"])))
    return P2.heading(text)                                         # Hetu-ārammaṇapaccayā (sample)


for _h in ("1-1. Hetuduka-sahetukadukaṃ", "1-13-18. Hetuduka-āsavagocchakaṃ", "2-1. Sahetukaduka-hetudukaṃ",
           "83-1. Piṭṭhiduka-hetudukaṃ", "100-14-54. Saraṇaduka-āsavādigocchakāni"):
    assert heading(_h) == P2.heading(_h), _h

# ================================================================ notes (5-09 … 5-12 clause table, extended in memory)
PANHA = X.PANHA                                                    # «câu hỏi»
WHAT = X.WHAT                                                      # «những gì {x}»
SAMKH = low(A.SAMKHITTA[:-1])                                      # «đã được tóm lược»


def _duka_ref(key):
    return low(S.DUKA_NAME.format(x=N4.DUKA_X[key]))


NEW_CLAUSE = {
    # «X-sadisaṃ» naming a pair member = «giống như phần về những gì …» (5-10 / 4-10 «phần về» reference form)
    "sahetukasadisaṃ": f"giống như phần về {WHAT.format(x=P2.MEM['sahetuk'][1])}",
    "lokiyasadisaṃ": f"giống như phần về {WHAT.format(x=P2.MEM['lokiy'][1])}",
    "hetusahetukadukasadisaṃ": f"giống như {_duka_ref('Hetusahetuka')}",               # 5-12 Xdukasadisaṃ
    "sabbattha pañhe saṃkhittaṃ": f"ở mọi chỗ, các {PANHA} {SAMKH}",
    "etena upāyena sabbattha vitthāretabbaṃ":
        f"{F5.UPAYA}, {low(Z.note('(Sabbattha vitthāretabbaṃ.)')[1:-2])}",            # 5-11 UPAYA + 5-07 clause
}
for _k, _v in NEW_CLAUSE.items():
    assert Z.NOTE_CLAUSE.get(_k, _v) == _v, _k
Z.NOTE_CLAUSE.update(NEW_CLAUSE)
NAYAVASENA = "theo phương pháp"                                    # nayavasena (new)
NOTE_EXACT = {   # a bracket holding two sentences (^7-68-37)
    "(saṃkhittaṃ. Nayavasena vitthāretabbaṃ)":
        f"({SAMKH}. {cap(D.VITTHARETABBA)} {NAYAVASENA})",
}


def note(s):
    s = s.strip()
    if s in NOTE_EXACT:
        return NOTE_EXACT[s]
    return X12.note(s)


assert note("(Sabbattha vitthāretabbaṃ.)") == "(Ở mọi chỗ đều nên được trình bày chi tiết.)"
assert note("(Saṅkhataṃ sappaccayasadisaṃ.)") == Y.note("(Saṅkhataṃ sappaccayasadisaṃ.)")

# ================================================================ sentences
CASES = N.CASES                                                    # «{n} trường hợp»
CASE_WORDS = {"ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "nava"}
ONLY = X12.ONLY                                                    # «chỉ có {n}» (Nyeva / Nmeva)
ONLY_WORDS = {"tīṇimeva": "tīṇi"}                                  # ^7-68-38 tīṇimeva = tīṇi + eva


def _cases(n):
    return CASES.format(n=S.NUMW[n])


FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ (?P<v>paṭicca|paccayā) (?P<b>.+?)(?: dhammo| dhammā) "
                      r"(?:uppajjati|uppajjanti) (?P<c>\S+paccayā)(?: (?P<n>\S+))?")
PANHA_RE = X.PANHA_RE
SINH_END = X.SINH_END
TPL = {"paṭicca": S.FRAME, "paccayā": X.PACCAYA_FRAME}
TRAIL_NOTE = re.compile(r"(?P<a>[^(].*?) (?P<n>\([^()]+\))(?P<d>\.?)")   # «Ekaṃ (sabbattha pañca.)», «… tīṇi (…).»


def _b(text):
    b = neg_list(text, "NOM")
    return b + N.BEFORE_VERB if SINH_END.search(b) else b              # comma before «sinh khởi» (5-03 / 4-18)


def frame(m):
    out = TPL[m["v"]].format(a=pos_list(m["a"], "ACC"), b=_b(m["b"]), c=S.parse_abl(m["c"]))
    if m["n"]:                                                         # «… hetupaccayā ekaṃ» (^7-68-49): comma
        assert low(m["n"]) in CASE_WORDS, m["n"]
        out += ", " + _cases(low(m["n"]))
    return out


def panha(text):
    """register the subject / dative phrases in family B's lexicon, then let B.gives_sentence() render the line"""
    m = PANHA_RE.fullmatch(text)
    s_key = low(f"{m['s']} {m['sd']}")
    o_key = low(f"{m['o']} dhammassa")
    s_vi = pos_list(m["s"], "NOM")
    o_vi = neg_list(m["o"], "DAT")                                 # «A ca B ca» on one dhammassa -> «A và B»
    for key, entry in ((s_key, ("NOM", s_vi, m["sd"] == "dhammo")), (o_key, ("DAT", o_vi))):
        assert B.LEX.get(key, entry) == entry, (key, B.LEX[key], entry)
        if key not in B.LEX:
            B.LEX[key] = entry
            B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
    return B.gives_sentence(text)


def piece(p):
    p = p.strip()
    if p.startswith("("):
        return note(p)
    if low(p) in CASE_WORDS:                                       # «… tīṇi», «… ekaṃ»
        return _cases(low(p))
    if low(p) in ONLY_WORDS:                                       # «… tīṇimeva»
        return ONLY.format(n=_cases(ONLY_WORDS[low(p)]))
    m = FRAME_RE.fullmatch(p)
    if m:
        return frame(m)
    if PANHA_RE.fullmatch(p):
        return panha(p)
    if X.is_count(p):                                              # «… hetuyā nava»
        return X.count(p)
    raise ValueError(f"unknown piece: {p!r}")


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s in X.ONE:
        return X.ONE[s]
    if s.endswith(".") and low(s[:-1]) in CASE_WORDS:              # «Tīṇi.»
        return cap(_cases(low(s[:-1]))) + "."
    if s in CLOSE_X:
        return CLOSE_X[s]
    if s.startswith("("):
        return note(s)
    m = TRAIL_NOTE.fullmatch(s)
    if m:                                                          # a sentence with a bracket after its last word
        a = m["a"]
        head = cap(_cases(low(a))) if low(a) in CASE_WORDS else sentence(a)
        return f"{head} {note(m['n'])}{m['d']}"
    if X.is_count(s):                                              # count line: Hetuyā … / Nahetuyā …
        body = s[:-1] if s.endswith(".") else s
        out = cap(X.count(body))
        return out if out.endswith("…") else out + ("." if s.endswith(".") else "")
    dot = s.endswith(".")
    body = s[:-1] if dot else s
    trail = body.endswith("…")
    pieces = [x for x in re.split(r"…(?:pe…)?", body) if x.strip()]
    out = cap("… ".join(low(piece(x)) if i else piece(x) for i, x in enumerate(pieces)))
    if trail:
        return out + "…"
    return out + ("." if dot else "")


def body_line(t):
    t = Z.norm(t).strip()
    return " ".join(sentence(x) for x in A.split_sents(t))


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
            print("UNCOVERED", i, repr(e)[:300])
            out.append(l)
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text))


# ================================================================ cross-book asserts
CROSS_BOOK = [("Các hiện tượng " + P2.MEM["cittavisaṃsaṭṭh"][1], 1), ("Các hiện tượng " + P2.MEM["lokiy"][1], 1),
              ("Các hiện tượng " + P2.MEM["sahetuk"][1], 1), ("Bộ đôi xen giữa nhỏ", 1), ("Bộ đôi xen giữa lớn", 1),
              ("Nhóm về " + S.GOCCHAKA_X["Saññojana"], 1), ("Nhóm về " + S.GOCCHAKA_X["Upādāna"], 1),
              ("Bộ đôi cuối", 1), ("đã hoàn tất", 1), ("Tùy thuộc vào", 2)]
MODELS = ("5-12-anulomapaccaniya-tikaduka.md", "5-11-anulomapaccaniya-dukatika.md", "5-10-anulomapaccaniya-duka.md",
          "5-09-anulomapaccaniya-tika.md", "5-08-paccaniya-dukaduka.md", "5-02-anuloma-dukaduka.md",
          "5-20-paccaniyanuloma-dukaduka.md")
MODEL_EXEMPT = set()


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-14 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_model(pali, out_lines):
    """lines identical in Pāli (IDs aside) with the named finished chapters must be identical in Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)                         # noqa: E731
    model = {}
    for name in MODELS:
        pv = S.OUT_DIR / name
        if not pv.exists():
            continue
        try:
            mp = S.read_pali(name).split("\n")
        except (OSError, FileNotFoundError):
            continue
        mv = pv.read_text(encoding="utf-8").split("\n")
        if len(mp) != len(mv):
            continue
        for p, v in zip(mp, mv):
            if p.strip() and not p.startswith("#"):
                model.setdefault(strip(p), (name, strip(v)))
    same, diff = 0, []
    for i, (p, v) in enumerate(zip(pali, out_lines), 1):
        if p.strip() and not p.startswith("#") and strip(p) in model:
            same += 1
            if model[strip(p)][1] != strip(v) and strip(p) not in MODEL_EXEMPT:
                diff.append((i, model[strip(p)], strip(v)))
    for i, (n, a), b in diff:
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  5-14:  {b}")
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
    D8.check_cross_book()
    Z.check_cross_book()
    Y.check_cross_book()
    X.check_cross_book()
    X12.check_cross_book()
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
                                "cho cho ", "….", "{", "}", ":")):
            probs.append(f"doubled word / brace / colon: {v[:70]!r}")
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#"):
            continue
        t = Z.norm(S.ID_TAIL.sub("", p)).strip()
        for s in A.split_sents(t):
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
