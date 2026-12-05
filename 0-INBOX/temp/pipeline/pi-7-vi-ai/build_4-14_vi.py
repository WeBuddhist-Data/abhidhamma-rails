# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 4-14-dukatika-saranaduka.md (the Saraṇa pair of the Piṭṭhiduka with the
triplets 2 … 22, then the close of the Dukatika in the Dhammānulome).

Imports build_sample_vi (S), family A (build_1-01A_vi: frames, notes, count lines), family B (build_1-01B_vi: the
pañhā frame «A làm điều kiện bằng điều kiện X cho B», two members on one dhammassa «cho A và B», count lines compared at build
time), family C (build_1-01C_vi; no vāra text of its own here), the Dukatika setter (build_4-10_vi: «hiện tượng vừa
<pair member> vừa <triplet member>», headings, note clauses, count lines), 4-07 and 4-12 (note clauses, added to
4-10's table when they are imported), 4-16 (the «Yathā kusalattike pañhāvāraṃ …» note), 5-03 (the pi-1 triplet
members) and 5-04 (Saraṇa pair heading word, «ở mọi chỗ đều»). Their tables are extended at run time only; nothing
in their files changes.
Pair members: pi-1 ^1-M2 (Ka) saraṇā «Các hiện tượng có xung đột.» / (Kha) araṇā «… không có xung đột.» (= 5-04).

Importing this module writes nothing; run
    python -I -X utf8 -B build_4-14_vi.py
to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
B = importlib.import_module("build_1-01B_vi")
C = importlib.import_module("build_1-01C_vi")         # noqa: F841  (family C: no sahajāta / paccaya … vāra text here)
D = importlib.import_module("build_4-10_vi")
G = importlib.import_module("build_4-07_vi")          # extends D.CLAUSE on import («… vāropi … vitthāretabbā»)
K12 = importlib.import_module("build_4-12_vi")        # extends D.CLAUSE on import («… vārepi … vitthāretabbaṃ»)
T = importlib.import_module("build_4-16_vi")          # YATHA_KUSALA_PANHA
B5 = importlib.import_module("build_5-03_vi")         # MEMBERS: pi-1 triplet members
N4 = importlib.import_module("build_5-04_vi")         # SABBATTHA, VITTHARETABBA
CH = "4-14-dukatika-saranaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ categories
PAIR = {"saraṇ": "có xung đột", "araṇ": "không có xung đột"}          # pi-1 matrix (Ka) / (Kha), = 5-04
PAIR_FORMS = {"acc": "aṃ", "nom": "o", "gen": "assa"}

TRI = {k: v[2] for k, v in B5.MEMBERS.items()}       # pi-1 wording after «Các hiện tượng »
TRI["vipāka"] = "là quả của nghiệp"                   # positive member keeps its «là» (pi-1 ^1-M1-3; 5-03 PI1_LINE)
TRI_ENDINGS = {   # stem class -> case -> endings (a «ca» form for the accusative and genitive lists)
    "a": {"acc": ("aṃ", "añca"), "nom": ("o",), "gen": ("assa", "assa ca")},
    "i": {"acc": ("iṃ", "iñca"), "nom": ("ī", "i"), "gen": ("ino", "issa")},   # maggādhipati (nom «-i», as written)
    "cpd": {"acc": ("a",), "nom": ("a",), "gen": ("a",)},                     # vipākadhamma- + dhammaṃ (split below)
    "ind": {"acc": ("", " ca"), "nom": ("",), "gen": ("",)},                  # bahiddhā / bahiddhā ca
}

ITEMS = {"acc": {}, "nom": {}, "gen": {}}            # «<pair form> <triplet form>» -> Vietnamese noun phrase
for _case in ITEMS:
    for _p, _pv in PAIR.items():
        for _t, (_stem, _cls, _x) in B5.MEMBERS.items():
            _noun = D.dukatika_noun(_pv, TRI[_t])
            for _e in TRI_ENDINGS[_cls][_case]:
                _k = f"{_p}{PAIR_FORMS[_case]} {_stem}{_e}"
                assert ITEMS[_case].get(_k, _noun) == _noun, _k
                ITEMS[_case][_k] = _noun
_KEYS = {c: sorted(ITEMS[c], key=len, reverse=True) for c in ITEMS}


def comb_list(text, case):
    """'Saraṇaṃ parittañca araṇaṃ parittañca' -> «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …»"""
    rest, out = low(text.strip()), []
    while rest:
        for k in _KEYS[case]:
            if rest == k or rest.startswith(k + " "):
                out.append(ITEMS[case][k])
                rest = rest[len(k):].strip()
                break
        else:
            raise ValueError(f"unknown combined category ({case}): {rest!r} in {text!r}")
    return join_and(out)


# family B lexicon: subjects «… dhammo», datives «… dhammassa»; two members on one dhammassa
# «Xassa Yassa ca X'assa Y'assa ca dhammassa» = «cho A và B» (= build_1-01B_vi «kusalassa ca abyākatassa ca
# dhammassa»; harmonise 2026-11-27, was cut into two datives «cho A và cho B»)
for _k, _noun in ITEMS["nom"].items():
    B.nom(f"{_k} dhammo", _noun, True)
for _k, _noun in ITEMS["gen"].items():
    if _k.endswith(" ca"):
        B.dat(_k, _noun)
        B.dat(f"{_k} dhammassa", _noun)
    else:
        B.dat(f"{_k} dhammassa", _noun)
_CA = [_k for _k in ITEMS["gen"] if _k.endswith(" ca")]
for _k1 in _CA:
    for _k2 in _CA:
        if _k1 != _k2:
            B.dat(f"{_k1} {_k2} dhammassa", join_and([ITEMS["gen"][_k1], ITEMS["gen"][_k2]]))
B.LEX_KEYS = sorted(B.LEX, key=len, reverse=True)

# ================================================================ headings
SARANA_X = "những gì " + PAIR["saraṇ"]               # coordinator pair-heading rule (= 5-04 «Saraṇa»)
SARANA_DUKA = S.DUKA_NAME.format(x=SARANA_X)          # «Bộ đôi về những gì có xung đột»
SHORT = {"Micchatta": "Micchattaniyata", "Sanidassana": "Sanidassanasappaṭigha"}   # full sample headings (5-03)


def tika_name(t):
    x = cap(t)
    return S.translate_heading_text(SHORT.get(x, x) + "ttikaṃ")


def dukatika_head(t):
    return D.DUKATIKA_HEAD.format(d=SARANA_DUKA, t=low(tika_name(t)))


def heading(text):
    if text.startswith("*") and text.endswith("*"):
        return "*" + heading(text[1:-1]) + "*"
    m = re.fullmatch(r"(?P<num>\d+-\d+\. )(?P<t>.+)", text)            # «100-2. …», «1-7. …»: digits stay
    if m:
        return m["num"] + heading(m["t"])
    m = re.fullmatch(r"Saraṇaduka-(?P<t>\S+?)t?tikaṃ", text)
    if m:
        return dukatika_head(m["t"])
    return D.heading(text)


CLOSE = D.CLOSE                                       # «{x} đã hoàn tất.»


def closing(t):
    m = re.fullmatch(r"Saraṇaduka(?P<t>\S+?)t?tikaṃ niṭṭhitaṃ\.", t)
    if m:
        return CLOSE.format(x=dukatika_head(m["t"]))
    m = re.fullmatch(r"(?P<m>Dhamm\S+) (?P<x>\S+)paṭṭhānaṃ niṭṭhitaṃ\.", t)
    if m:   # terms file «Dhammānulome dukapaṭṭhānaṃ» pattern (sample PATTHANA_IN_MODE; 5-08 closing frame)
        return CLOSE.format(x=S.PATTHANA_IN_MODE.format(p=S.PATTHANA[m["x"]], m=low(S.DHAMMA_MODE[m["m"]])))
    return None


# ================================================================ notes (extend 4-10's clause table at run time)
SAMKHITTA_LOW = low(A.SAMKHITTA[:-1])                 # «đã được tóm lược»
NEW_CLAUSE = {
    # -o forms = the -aṃ forms of 4-12 (same words)
    "sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbo":
        D.CLAUSE["sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbaṃ"],
    "sahajātavārepi…pe… pañhāvārepi vitthāretabbo": D.CLAUSE["sahajātavārepi…pe… pañhāvārepi vitthāretabbaṃ"],
    # (Sabbattha vitthāretabbaṃ.) = 5-07 «(Ở mọi chỗ đều nên được trình bày chi tiết.)»
    "sabbattha vitthāretabbaṃ": f"{N4.SABBATTHA} {N4.VITTHARETABBA}",
    # (Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ.) = 4-16
    "yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ": low(T.YATHA_KUSALA_PANHA),
}
for _k, _v in NEW_CLAUSE.items():
    assert _k not in D.CLAUSE or D.CLAUSE[_k] == _v, _k
D.CLAUSE.update(NEW_CLAUSE)


def note_inner(t):
    """4-10 note_inner; a sentence that is a run of counts («aññamaññe ekaṃ, nissaye ekaṃ, …», ^7-48-71) is a
    count line in lower case."""
    sents = re.split(r"(?<=\.) ", t.strip())
    out = []
    for s in sents:
        try:
            out.append(D.note_inner(s))
        except ValueError:
            dot = "." if s.endswith(".") else ""
            v = D.translate_count_line(s[:-1] if dot else s)
            out.append((low(v) if s[:1].islower() else v) + dot)
    return " ".join(out)


# ================================================================ body sentences
NOTE_TAIL = re.compile(r"(?P<body>.+?) \((?P<n>[^()]+)\)")


def body_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", s)
        return f"({note_inner(m['i'])}){m['d']}"
    dot = s.endswith(".")
    core = s[:-1] if dot else s
    tail = ""
    m = NOTE_TAIL.fullmatch(core)
    if m:                                             # «… hetupaccayā (saṃkhittaṃ)» / «… ekaṃ (aññamaññe ekaṃ, …)»
        core, tail = m["body"], " (" + note_inner(m["n"]) + ")"
    count = ""
    m = re.fullmatch(r"(?P<c>.+)… (?P<n>\S+)", core)
    if m and m["n"] in S.NUMW:                        # «…paccayā… tīṇi» / «…paccayo… ekaṃ»
        core, count = m["c"], "… " + D.CASES.format(n=S.NUMW[m["n"]])
    core = core.replace("dhammadhamm", "dhamma dhamm")   # «vipākadhammadhammaṃ» = vipākadhamma + dhammaṃ
    m = D.FRAME_RE.fullmatch(core)
    if m:
        out = S.FRAME.format(a=comb_list(m["a"], "acc"), b=comb_list(m["b"], "nom"), c=A.cond_chain(m["c"]))
        if m["d"]:
            raise ValueError(f"distribution not expected: {s!r}")
    else:
        if "paccayena paccayo" not in core:
            raise ValueError(f"unmatched sentence: {s!r}")
        out = B.gives_sentence(core)                  # family B pañhā frame
    return out + count + tail + ("." if dot else "")


def body_line(t):
    return " ".join(body_sentence(x) for x in A.split_sents(t.strip()))


COUNT_LINES = []                                      # (pali, vietnamese) for the family-B comparison


def text_line(t):
    t = A.normalize(t)                                # «(Sahajātavārepi …pe…»: no space before … (= family A)
    c = closing(t)
    if c:
        return c
    if "dhammaṃ paṭicca" in t or "dhammadhammaṃ paṭicca" in t or "paccayena paccayo" in t:
        return body_line(t)
    if t.startswith("("):                             # a line that is only a note (^7-48-44 …)
        return body_line(t)
    v = D.translate_count_line(t)
    COUNT_LINES.append((t, v))
    return v


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build():
    COUNT_LINES.clear()
    lines = S.read_pali(CH).splitlines()
    out = [translate_line(x) if x.strip() else "" for x in lines]
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text))


# ================================================================ cross-book asserts
USED_TRI = ["sukha", "dukkha", "adukkhamasukha", "vipākadhamma", "nevavipāka", "upādinna", "anupādinna",
            "anupādinnaanupādāniya", "saṃkiliṭṭha", "asaṃkiliṭṭha", "asaṃkiliṭṭhaasaṃkilesika", "savitakka",
            "avitakkavicāramatta", "avitakkaavicāra", "pīti", "sukhasahagata", "upekkhā", "dassana", "bhāvanā",
            "nevadassana", "dassanahetu", "bhāvanāhetu", "nevadassanahetu", "ācaya", "apacaya", "nevācaya", "sekkha",
            "asekkha", "nevasekkha", "paritta", "mahaggata", "appamāṇa", "parittārammaṇa", "mahaggatārammaṇa",
            "appamāṇārammaṇa", "hīna", "majjhima", "paṇīta", "micchatta", "sammatta", "aniyata", "maggārammaṇa",
            "maggahetuka", "maggādhipati", "uppanna", "paccuppanna", "atītārammaṇa", "anāgatārammaṇa",
            "paccuppannārammaṇa", "ajjhatta", "bahiddhā", "ajjhattārammaṇa", "bahiddhārammaṇa",
            "anidassanasappaṭigha", "anidassanaappaṭigha"]
CROSS_BOOK = [(f"Các hiện tượng {v}.", 1) for v in PAIR.values()] + [
    ("Những hiện tượng nào có xung đột?", 1),                                       # pi-1 ^1-1301
    (f"Các hiện tượng {TRI['vipāka']}", 1)] + [(B5.PI1_LINE[k], 1) for k in USED_TRI]
PI7 = [   # strings shared with finished pi-7 files (identical Pāli = identical Vietnamese)
    ("5-04-paccaniya-duka.md", f"##### {SARANA_DUKA} ^"),
    ("4-16-tikaduka-sappaccayaduka.md", f"({cap(T.YATHA_KUSALA_PANHA)}.)"),
    ("4-08-dukatika-nivaranaduka.md",
     f"({cap(D.CLAUSE['sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbaṃ'])}.)"),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK
               if s not in texts[b] and not (s.endswith(".") and s[:-1] + " [" in texts[b])]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    miss7 = []
    for f, s in PI7:
        p = S.OUT_DIR / f
        if not p.exists():
            print(f"PI-7 file not present (skipped): {f}")
            continue
        if s not in p.read_text(encoding="utf-8"):
            miss7.append((f, s))
    for f, s in miss7:
        print(f"PI-7 MISSING in {f}: {s}")
    assert not miss7, f"{len(miss7)} pi-7 shared strings not found"
    print(f"4-14 cross-book asserts: {len(CROSS_BOOK)} pi-1 strings, {len(PI7)} pi-7 strings checked")


def check_family_b():
    """count lines: where family B's count_line can parse the line, it must agree."""
    diffs, same = [], 0
    for p, v in COUNT_LINES:
        try:
            b = B.count_line(p)
        except (ValueError, KeyError):
            continue
        if b == v:
            same += 1
        else:
            diffs.append((p, v, b))
    for p, v, b in diffs:
        print("FAMILY-B DIFF", p, "\n   ours:", v, "\n   B:   ", b)
    assert not diffs, f"{len(diffs)} count lines differ from family B"
    print(f"family-B count lines: {same} identical, {len(COUNT_LINES) - same} not parsable by B (runs / notes)")


def main():
    S.check_cross_book()
    A.check_cross_book()
    D.check_cross_book()
    check_cross_book()
    assert D.dukatika_noun(PAIR["saraṇ"], TRI["sukha"]) == \
        "hiện tượng vừa có xung đột vừa gắn liền với cảm giác dễ chịu"
    pali, text = build()
    check_family_b()
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in text.splitlines() if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
        if " là là " in v or "sinh khởi sinh khởi" in v or "sinh ra sinh khởi" in v or "hòa lẫn lẫn" in v:
            probs.append(f"doubled word: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert len(text.splitlines()) == len(pali)
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
