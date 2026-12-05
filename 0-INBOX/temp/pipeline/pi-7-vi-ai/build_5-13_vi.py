# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-13-anulomapaccaniya-tikatika.md (Dhammānulomapaccanīye tikatikapaṭṭhānaṃ).

Anulomapaccanīya division (frames SET by 5-09, extended by 5-10 pairs, 5-11 Dukatika, 5-12 Tikaduka = closest
model): a POSITIVE combined category is the basis, a NEGATED combined category arises / is conditioned:
    A dhammaṃ paṭicca naB dhammo uppajjati Xpaccayā
        = «Tùy thuộc vào hiện tượng <A> mà hiện tượng <naB> sinh khởi do điều kiện X»
    A dhammaṃ paccayā naB dhammo uppajjati Xpaccayā (family C)
        = «Lấy hiện tượng <A> làm điều kiện mà hiện tượng <naB> sinh khởi do điều kiện X»
    A dhammo naB dhammassa Xpaccayena paccayo
        = whatever build_1-01B_vi's gives_sentence() produces (subject / dative registered in B.LEX in memory,
          as 5-10 … 5-12); two members joined by ca … ca on ONE dhammassa = «cho A và B» (family B)
positive Tikatika (5-01): «hiện tượng vừa <T1> vừa <T2>», Pāli order, pi-1 wording (vipāka keeps «là»)
negated Tikatika (5-07): «hiện tượng vừa không phải loại <T1> vừa không phải loại <T2>»
triplet words = 5-09 FORMS (through 5-11's lexicon); nouns = 5-07 tikatika_noun
headings = 5-07 / 5-01 TIKATIKA_HEAD, Xttikadvaya = 5-15 / 5-19 «Cặp bộ ba về …»
notes / counts = 5-09 … 5-12 note table, family B count_items; mūla notes = 5-17 / 5-18 / 5-19 («chuỗi khởi đầu»).

Imports build_sample_vi (S), build_5-12_vi (R, and through it 5-11, 5-10, 5-09, 1-01A/B/C, 5-03, 5-04, 4-10, 4-16 …),
build_5-07_vi (K), build_5-01_vi (F1), build_5-15_vi (P) and build_5-18_vi (M18). Their tables are extended in memory
only; no other file changes. Importing writes nothing; run
    python -I -X utf8 -B build_5-13_vi.py            builds the chapter
    python -I -X utf8 -B build_5-13_vi.py --debug    prints the lines no rule covers (writes nothing)
"""
import importlib
import re
import sys
import unicodedata

HERE = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import build_sample_vi as S  # noqa: E402

R = importlib.import_module("build_5-12_vi")      # anulomapaccanīya Tikaduka (closest model)
X = R.X                                           # build_5-11_vi (lexicon, counts, notes)
Y, Z, A, B, C, N, D = X.Y, X.Z, X.A, X.B, X.C, X.N, X.D
K = importlib.import_module("build_5-07_vi")      # Tikatika setter (tikatika_noun, TIKATIKA_HEAD, tika_name)
F1 = importlib.import_module("build_5-01_vi")     # anuloma Tikatika (positive form, headings)
P = importlib.import_module("build_5-15_vi")      # DVAYA «Cặp {t}»
M18 = importlib.import_module("build_5-18_vi")    # MULANI «chuỗi khởi đầu», 5-17 MULA
B_STRICT = importlib.import_module("build_1-01B_vi")
assert B is B_STRICT and F1.B is B

CH = "5-13-anulomapaccaniya-tikatika.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ division heading and closing (5-09 pattern)
MODE = "Dhammānulomapaccanīye"
DIVISION = S.PATTHANA_IN_MODE.format(p=S.PATTHANA["tikatika"], m=low(S.DHAMMA_MODE[MODE]))
assert DIVISION == "Các quan hệ điều kiện theo bộ ba với bộ ba trong chiều thuận rồi nghịch theo hiện tượng"
assert DIVISION == F1.DIVISION.replace("chiều thuận", "chiều thuận rồi nghịch")
CLOSE = Z.CLOSE                                                    # «{x} đã hoàn tất.»

# ================================================================ lexicon: triplet words only (5-09 FORMS via 5-11)
LEX = {k: [e for e in v if e[0] in ("T", "CA")] for k, v in X.LEX.items()}
LEX = {k: v for k, v in LEX.items() if v}
MAXW = max(len(k) for k in LEX)
SLIPS = [
    # ^7-67-48 «…hetupaccayā… tīṇi hetuyā cha.»: comma missing between the count and the count line (as meant)
    ("hetupaccayā… tīṇi hetuyā cha.", "hetupaccayā… tīṇi, hetuyā cha."),
]


def _units(words, i):
    for n in range(1, MAXW + 1):
        for e in LEX.get(tuple(words[i:i + n]), ()):
            yield e, i + n


def _ok_case(e_case, case):
    return e_case in (case, "ANY")


def _parse(words, side, case, lenient):
    """all readings of a list of Tikatika categories: [[(pred1, pred2)], …]; item = two triplet words (+ «ca»)"""
    memo = {}
    neg = side == "neg"

    def tword(i):
        for e, j in _units(words, i):
            if e[0] == "T" and _ok_case(e[2], case) and (e[1] == neg or lenient):
                yield e, j

    def items(i):
        if i == len(words):
            return [[]]
        if i not in memo:
            out = []
            for e1, j in tword(i):
                if e1[4]:                                          # the first word never closes the item
                    continue
                for e2, k in tword(j):
                    nxt = [k + 1, k] if k < len(words) and words[k] == "ca" else [k]
                    for kk in nxt:
                        out += [[(e1[3], e2[3])] + r for r in items(kk)]
            memo[i] = out
        return memo[i]

    return items(0)


AS_WRITTEN = []


def comb_items(text, side, case):
    words = low(text.strip()).split()
    for lenient in (False, True):
        res = {tuple(K.tikatika_noun(p1, p2) for p1, p2 in r) for r in _parse(words, side, case, lenient)}
        if res:
            break
    if len(res) != 1:
        raise ValueError(f"{len(res)} readings of {text!r} ({side}, {case})")
    if lenient:
        AS_WRITTEN.append(text)
    return list(res.pop())


def comb_list(text, side, case):
    return join_and(comb_items(text, side, case))


# the combined nouns equal the setters' (5-01 positive, 5-07 negated)
for _ph in ("Kusalaṃ sukhāya vedanāya sampayuttaṃ", "abyākataṃ vipākaṃ", "Kusalaṃ anidassanaappaṭighañca "
            "abyākataṃ anidassanaappaṭighañca", "Anupādinnupādāniyaṃ kusalaṃ", "Vipākadhammadhammaṃ kusalaṃ"):
    assert comb_list(_ph, "pos", "ACC") == F1.comb_list(_ph, "acc"), _ph
for _ph in ("Kusalo anupādinnupādāniyo", "Sukhāya vedanāya sampayutto abyākato"):
    assert comb_list(_ph, "pos", "NOM") == F1.comb_list(_ph, "nom"), _ph
for _ph in ("nakusalo nasukhāya vedanāya sampayutto ca naakusalo nasukhāya vedanāya sampayutto ca",
            "nakusalo navipākadhammadhammo", "nanevavipākanavipākadhammadhammo naabyākato",
            "nasanidassanasappaṭigho nakusalo ca naanidassanasappaṭigho nakusalo ca"):
    assert comb_list(_ph, "neg", "NOM") == K.comb_list(_ph), _ph
assert comb_list("abyākataṃ vipākaṃ", "pos", "ACC") == "hiện tượng vừa không xác định về mặt đạo đức vừa là quả của nghiệp"

# ================================================================ headings (5-07 / 5-01; Xttikadvaya = 5-15 / 5-19)
ADI_TIKA = "{x}ttikādi"                                            # «vitakkattikādi»


def tika_part(word):
    m = re.fullmatch(r"(?P<x>\S+?)ttikadvaya(?:ṃ)?", word)          # = 5-19 tika_part
    if m:
        return P.DVAYA.format(t=low(N.heading(cap(m["x"]) + "ttikaṃ")))
    m = re.fullmatch(r"(?P<x>\S+?)ttikādi", word)                  # Xttikādi «bộ ba về X và các mục khác» (S.ADI)
    if m:
        return S.ADI.format(x=K.tika_name(m["x"] + "ttikaṃ"))
    return K.tika_name(word)


def heading(text):
    if text == f"{MODE} tikatikapaṭṭhānaṃ":
        return DIVISION
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<t>.+)", text)    # «1-1.», «22-6-20.»: digits stay
    num, t = (m["num"], m["t"]) if m else ("", text)
    m = re.fullmatch(r"(?P<t>\S+?ttika)-(?P<u>\S+)", t)
    if m:
        return num + K.TIKATIKA_HEAD.format(t=tika_part(m["t"]), d=low(tika_part(m["u"])))
    if t == "Nahetunaārammaṇapaccayādi":                          # = 5-03 «Hetuārammaṇapaccayādi» with na-
        return num + join_and([cap(S.cond_neg_name("hetu")), S.cond_neg_name("ārammaṇa"), "các mục khác"])
    return X.heading(text)


for _h in ("1-1. Kusalattika-vedanāttikaṃ", "1-8. Kusalattika-dassanahetuttikaṃ", "22-1. Sanidassanattika-kusalattikaṃ",
           "1-14. Kusalattika-micchattaniyatattikaṃ", "2-1. Vedanāttika-kusalattikaṃ"):
    assert heading(_h) == F1.heading(_h), (_h, heading(_h), F1.heading(_h))

# ================================================================ notes (5-09 clause table, extended in memory)
PADA = X.PADA                                                      # «thuật ngữ …»
KATABBA = X.KATABBA                                                # «nên được làm» (family C)
PANHA = X.PANHA                                                    # «câu hỏi»
MULA = M18.M17.MULA                                                # «chuỗi khởi đầu bằng {x}» (5-17 / 5-18 / 5-19)
MULANI = M18.MULANI                                                # «chuỗi khởi đầu» (mūlāni, 5-18)
POS1 = Z.POS_BASE
NUMS_NEW = {"ekavīsati": "hai mươi mốt"}                           # = 5-19
for _k, _v in NUMS_NEW.items():
    assert S.NUMW.get(_k, _v) == _v and B.NUM.get(_k, _v) == _v, _k
    S.NUMW.setdefault(_k, _v)
    B.NUM.setdefault(_k, _v)


def _cases(n):
    return N.CASES.format(n=S.NUMW[n])


def _in(x, n):
    return f"trong {PADA(S.CAT[x])} có {_cases(n)}"                  # locative «Xe N» (5-12 IN_PADA)


NEW_CLAUSE = {
    "dve mūlāni": f"{S.NUMW['dve']} {MULANI}",
    "ekavīsati pañhā": f"{S.NUMW['ekavīsati']} {PANHA}",
    "kusale pañca, akusale pañca, abyākate tīṇi":
        f"{_in('kusala', 'pañca')}, {_in('akusala', 'pañca')}, {_in('abyākata', 'tīṇi')}",
    "uppādī anuppannasadisaṃ": f"{PADA(POS1['uppādī'])} giống như {PADA(POS1['anuppanna'])}",
    "anāgataṃ atītasadisaṃ": Z.NOTE_CLAUSE["anāgato atītasadiso"],  # = 5-11
    # veditaka (from vedita «what is felt»): «liên quan đến cảm giác» (English cross-check; reported as unsure)
    "tīṇi veditakaṃ kātabbaṃ": f"{_cases('tīṇi')} liên quan đến cảm giác {KATABBA}",
    "dukkhāya vedanāya sampayuttaabyākatamūlaṃ adukkhamasukhāya vedanāya sampayuttaabyākatamūlampi kātabbaṃ":
        (f"{MULA.format(x=comb_list('dukkhāya vedanāya sampayuttaṃ abyākataṃ', 'pos', 'ACC'))} và cả "
         f"{MULA.format(x=comb_list('adukkhamasukhāya vedanāya sampayuttaṃ abyākataṃ', 'pos', 'ACC'))} "
         f"cũng {KATABBA}"),
    "vedanāttikasadisaṃ": f"giống như {low(S.translate_heading_text('Vedanāttikaṃ'))}",
}
for _k, _v in NEW_CLAUSE.items():
    assert Z.NOTE_CLAUSE.get(_k, _v) == _v, _k
Z.NOTE_CLAUSE.update(NEW_CLAUSE)
note = R.note
assert note("(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi "
            "paṭiccavārasadisaṃ.)").count("hòa lẫn và mục về sự gắn liền") == 1

# ================================================================ special sentences
ONLY = R.ONLY                                                      # «chỉ có {n}»
EXACT = {
    "Akusale tīṇi.": cap(_in("akusala", "tīṇi")) + ".",
}


def only_in(text):
    """«Abyākataṃ anupādinnupādāniye tīṇiyeva» (locative of a combined category, as written with an accusative
    first word) = «Trong thuật ngữ vừa … vừa … chỉ có ba trường hợp»"""
    m = re.fullmatch(r"(?P<a>\S+ṃ) (?P<b>\S+?)e (?P<n>\S+?)yeva", text)
    if not m:
        return None
    x = comb_list(f"{m['a']} {m['b']}aṃ", "pos", "ACC")[len("hiện tượng "):]
    return f"Trong {PADA(x)} {ONLY.format(n=_cases(m['n']))}"


# ================================================================ sentences
FRAME_RE = re.compile(r"(?P<a>.+?)(?: dhammaṃ|(?<=dhammaṃ)) (?P<v>paṭicca|paccayā) (?P<b>.+?)(?: dhammo| dhammā|"
                      r"(?<=dhammo)) (?:uppajjati|uppajjanti) (?P<c>\S+paccayā)")
PANHA_RE = X.PANHA_RE
NOTE_TAIL = re.compile(r"(?P<b>.+?) (?P<n>\([^()]+\))")
SINH_END = X.SINH_END
TPL = {"paṭicca": S.FRAME, "paccayā": X.PACCAYA_FRAME}
CASE_WORDS = {"ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "satta", "nava"}


def frame(m):
    b = comb_list(m["b"], "neg", "NOM")
    if SINH_END.search(b):
        b += N.BEFORE_VERB
    return TPL[m["v"]].format(a=comb_list(m["a"], "pos", "ACC"), b=b, c=S.parse_abl(m["c"]))


def panha(text):
    """register the subject / dative phrases in family B's lexicon, then let B.gives_sentence() render the line"""
    m = PANHA_RE.fullmatch(text)
    s_key = low(f"{m['s']} {m['sd']}")
    o_key = low(f"{m['o']} dhammassa")
    s_vi = comb_list(m["s"], "pos", "NOM")
    o_vi = comb_list(m["o"], "neg", "DAT")                         # «A ca B ca» on one dhammassa -> «A và B»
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
    m = NOTE_TAIL.fullmatch(p)
    if m and not FRAME_RE.fullmatch(p):                            # «… hetupaccayā (saṃkhittaṃ.)»
        return piece(m["b"]) + " " + note(m["n"])
    if low(p) in CASE_WORDS:                                       # «… tīṇi»
        return _cases(low(p))
    m = FRAME_RE.fullmatch(p)
    if m:
        return frame(m)
    if PANHA_RE.fullmatch(p):
        return panha(p)
    v = only_in(p)
    if v:
        return v
    m = re.fullmatch(r"(?P<n>\S+), (?P<c>.+)", p)                  # «tīṇi, hetuyā cha» (SLIPS)
    if m and low(m["n"]) in CASE_WORDS and X.is_count(m["c"]):
        return _cases(low(m["n"])) + ", " + X.count(m["c"])
    if X.is_count(p):                                              # «… hetuyā nava»
        return X.count(p)
    raise ValueError(f"unknown piece: {p!r}")


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s in X.ONE:
        return X.ONE[s]
    if s in EXACT:
        return EXACT[s]
    if s.endswith(".") and low(s[:-1]) in CASE_WORDS:              # «Tīṇi.» «Pañca.» «Satta.»
        return cap(_cases(low(s[:-1]))) + "."
    m = re.fullmatch(r"(?P<n>\((?:\d+|[^()]+\.)\))…(?P<r>.+)", s)  # «(3)…Hetuyā cha.» «(Saṃkhittaṃ.)… Ārammaṇe …»
    if m:
        return (m["n"] if m["n"][1:-1].isdigit() else note(m["n"])) + "… " + sentence(m["r"])
    if s.startswith("…"):                                         # «…Hetuyā cha.»
        return "…" + sentence(s[1:])
    if s.startswith("("):
        return note(s)
    m = re.fullmatch(r"(?P<x>.+) niṭṭhitaṃ\.", s)
    if m:
        x = DIVISION if m["x"] == f"{MODE} tikatikapaṭṭhānaṃ" else S.translate_heading_text(m["x"])
        return CLOSE.format(x=x)
    if X.is_count(s):                                              # count line: Hetuyā … / Ārammaṇe …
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


def norm(t):
    t = Z.norm(t).strip()                                          # «paccayo ….» / «hetupaccayā … tīṇi»
    for a, b in SLIPS:
        t = t.replace(a, b)
    return re.sub(r"\.…", ". …", t)                                # «tīṇi. …Hetuyā» (Z.norm glued the «…»)


def body_line(t):
    return " ".join(sentence(x) for x in A.split_sents(norm(t)))


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return body_line(t) + sid


def build(debug=False):
    AS_WRITTEN.clear()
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
CROSS_BOOK = [(N.PI1_LINE[k], 1) for k in ("uppādī", "anuppanna", "anidassanaappaṭigha", "bahiddhā",
                                            "nevavipāka", "anupādinna", "sekkha")] + [
    ("Bộ ba về cảm giác", 2), ("đã hoàn tất", 1), ("Tùy thuộc vào", 2)]
MODELS = ("5-12-anulomapaccaniya-tikaduka.md", "5-11-anulomapaccaniya-dukatika.md", "5-09-anulomapaccaniya-tika.md",
          "5-01-anuloma-tikatika.md", "5-07-paccaniya-tikatika.md", "5-10-anulomapaccaniya-duka.md")
MODEL_EXEMPT = set()


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-13 cross-book asserts: {len(CROSS_BOOK)} strings found")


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
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  5-13:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def check_mirror():
    """5-19 (the mirror paccanīyānuloma Tikatika), if its builder imports: same words on the shared headings"""
    try:
        M19 = importlib.import_module("build_5-19_vi")
    except Exception as e:                                         # noqa: BLE001  (a draft that does not import)
        print(f"5-19 builder not usable here ({type(e).__name__}); mirror check skipped")
        return []
    bad = []
    for h in ("1-1. Kusalattika-vedanāttikaṃ", "1-19-20. Kusalattika-ajjhattattikadvayaṃ",
              "22-1. Sanidassanattika-kusalattikaṃ", "1-8. Kusalattika-dassanahetuttikaṃ"):
        if M19.heading(h) != heading(h):
            bad.append((h, M19.heading(h), heading(h)))
    for ph in ("akusalo sukhāya vedanāya sampayutto", "kusalo anuppanno", "sanidassanasappaṭigho abyākato"):
        if M19.pos_list(ph) != comb_list(ph, "pos", "NOM"):
            bad.append((ph, M19.pos_list(ph), comb_list(ph, "pos", "NOM")))
    for ph in ("nakusalo nasukhāya vedanāya sampayutto", "naanidassanaappaṭigho nakusalo"):
        if M19.neg_list(ph) != comb_list(ph, "neg", "NOM"):
            bad.append((ph, M19.neg_list(ph), comb_list(ph, "neg", "NOM")))
    for b in bad:
        print("MIRROR DIFF", b)
    print(f"5-19 mirror check: {len(bad)} differences")
    return bad


def main():
    if "--debug" in sys.argv:
        _, text = build(debug=True)
        print(text)
        print("as written:", sorted(set(AS_WRITTEN)))
        return
    S.check_cross_book()
    N.check_cross_book()
    Z.check_cross_book()
    X.check_cross_book()
    K.check_cross_book()
    F1.check_cross_book()
    R.check_cross_book()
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
                                "cho cho ", "….", "{", "}", "  ", "dhamma", "paccay", "và cho ",
                                "không phải loại không phải loại")):
            probs.append(f"doubled word / brace / Pāli: {v[:70]!r}")
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#"):
            continue
        for s in A.split_sents(norm(S.ID_TAIL.sub("", p))):
            v = sentence(s)
            if seen.setdefault(s, v) != v:
                probs.append(f"same Pāli sentence, different Vietnamese: {s[:60]!r}")
    diff = check_model(pali, out_lines)
    mirror = check_mirror()
    for p in probs:
        print("PROBLEM", p)
    print("as written (lenient readings):", sorted(set(AS_WRITTEN)))
    assert not probs, f"{len(probs)} problems"
    assert not diff, f"{len(diff)} model differences"
    assert not mirror, f"{len(mirror)} mirror differences"
    assert len(out_lines) == len(pali), "line count differs"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
