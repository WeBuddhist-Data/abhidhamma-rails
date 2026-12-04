# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-07-paccaniya-tikatika.md (Dhammapaccanīye tikatikapaṭṭhānaṃ).

SETTER of the TIKATIKA COMBINED CATEGORIES (triplet member + triplet member) for the later chapters
(5-01, 5-13, 5-19 …):
    <T1> <T2> dhammo / dhammaṃ          =  hiện tượng vừa <T1> vừa <T2>            (Pāli order, 4-16 chain)
    na<T1> na<T2> dhammo / dhammaṃ      =  hiện tượng vừa không phải loại <T1> vừa không phải loại <T2>
<T> = the pi-1 matrix wording of the triplet member (5-03 MEMBERS; a leading «là» dropped under the negation),
negation = 5-03 B5.NEG «không phải loại <X>» inside the chain, exactly as 5-06 does for Tikaduka + negation
(N6.neg_comb_noun). No triplet member contains «vừa», so the chain never merges. Other agents:
    K = importlib.import_module("build_5-07_vi"); K.tikatika_noun(t1_vi, t2_vi); K.TIKATIKA_HEAD; K.tika_name(..)

Imports build_sample_vi (S), family A (build_1-01A_vi), 5-03 (negation), 4-16 (Tikaduka chain), 5-06
(combined + negated) and 5-04 (negated-pair notes). No Pañhāvāro in this chapter (family B not needed).
Importing writes nothing; run  python -I -X utf8 -B build_5-07_vi.py  to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
B5 = importlib.import_module("build_5-03_vi")
T = importlib.import_module("build_4-16_vi")
N4 = importlib.import_module("build_5-04_vi")
N6 = importlib.import_module("build_5-06_vi")

CH = "5-07-paccaniya-tikatika.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ the Tikatika combined noun (SET HERE)
TIKATIKA_NOUN = T.COMBINED_NOUN                      # «hiện tượng {a}»
TIKATIKA_PL = T.COMBINED_PL                          # «các hiện tượng {a}»


def tikatika_pred(t1, t2):
    """«vừa <T1> vừa <T2>» (4-16 combined_pred; triplet members never contain «vừa»)"""
    assert " vừa " not in f" {t1} " and " vừa " not in f" {t2} ", (t1, t2)
    return T.combined_pred(t1, t2)


def tikatika_noun(t1, t2):
    return TIKATIKA_NOUN.format(a=tikatika_pred(t1, t2))


# ================================================================ triplet member forms
TRI_F = dict(N6.TRI_F)                               # na<X> forms of 5-03 (+ 5-06's «…dhammadhammaṃ»)
for _f in ("navipākadhammadhammo", "navipākadhammadhammañca"):          # navipākadhamma + dhammo / dhammañca
    TRI_F[_f] = TRI_F["navipākadhamma"]
TRI_F["nanevavipākanavipākadhammadhammo"] = TRI_F["nanevavipākanavipākadhamma"]
TRI_F["nanevāsekkhanāsekkhaṃ"] = TRI_F["nanevasekkhanāsekkhaṃ"]        # ^7-61-52 spelling variant, as meant
# un-negated members, as written (^7-61-68 «anupādinnaanupādāniyaṃ», ^7-61-77 «sanidassanasappaṭighaṃ»)
TRI_F["anupādinnaanupādāniyaṃ"] = B5.MEMBERS["anupādinnaanupādāniya"][2]
TRI_F["sanidassanasappaṭighaṃ"] = B5.MEMBERS["sanidassana"][2]
assert TRI_F["nakusalaṃ"] == "không phải loại thiện"
assert TRI_F["nasukhāya vedanāya sampayuttaṃ"] == "không phải loại gắn liền với cảm giác dễ chịu"
_KEYS = sorted(set(TRI_F) | {"ca"}, key=len, reverse=True)

# editorial note in braces (^7-61-45) -> square brackets (style: editorial notes in square brackets)
ED_NOTE = {
    ("{ito paṭṭhāya yāva ajjhattārammaṇattikā sabbapotthakesu akusalābyākatapadāni na dissanti, "
     "vedanāttika sanidassanattikesu viya nanu tehipi bhavitabbaṃ}"):
        (f"[từ đây cho đến {low(S.translate_heading_text('Ajjhattārammaṇattikaṃ'))}, trong mọi bản đều không "
         f"thấy các {low(S.PADA.format(x=S.PADA_X['Akusalābyākata']))}; như trong "
         f"{low(S.translate_heading_text('Vedanāttikaṃ'))} và "
         f"{low(S.translate_heading_text('Sanidassanasappaṭighattikaṃ'))}, chẳng phải các thuật ngữ ấy cũng nên "
         f"có?]"),
}
# pi-2 ^2-619 «trong mọi bản» (sabbapotthakesu); pi-5 nanu «Chẳng phải …?»


def comb_list(text):
    """'Nakusalaṃ nasukhāya vedanāya sampayuttañca naabyākataṃ nasukhāya vedanāya sampayuttañca' ->
    «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …». Each item = two triplet words."""
    text, note = text.strip(), ""
    m = re.fullmatch(r"(?P<t>.+?) (?P<n>\{[^}]*\})", text)
    if m:
        text, note = m["t"], " " + ED_NOTE[m["n"]]
    rest, words = low(text), []
    while rest:
        for k in _KEYS:
            if rest == k or rest.startswith(k + " "):
                break
        else:
            raise ValueError(f"unknown category words: {rest!r} in {text!r}")
        rest = rest[len(k):].strip()
        if k != "ca":
            words.append(k)
    if len(words) % 2:
        raise ValueError(f"odd number of triplet words in {text!r}")
    items = [tikatika_noun(TRI_F[words[i]], TRI_F[words[i + 1]]) for i in range(0, len(words), 2)]
    return join_and(items) + note


# ================================================================ notes and counts
NUMS_NEW = {"ekūnapaññāsa": "bốn mươi chín", "aṭṭhacattālīsa": "bốn mươi tám"}
for _k, _v in NUMS_NEW.items():
    assert N6.NUMS.get(_k, _v) == _v
    N6.NUMS[_k] = _v                                  # run-time extension (N6.count_sentence reads N6.NUMS)
BOTH_IN = N4.IN_BOTH                                  # «Cả trong mục về sự cùng sinh… lẫn trong mục hỏi đáp»
VARO6 = N6.VARO5 + ["Pañhāvāro"]
NOTES_NEW = {
    "Saṃkhittaṃ": A.SAMKHITTA[:-1],                                         # «(Saṃkhittaṃ).» ^7-61-10
    "Sabbattha nava.": N4.NOTES["Sabbattha nava."],
    "sabbattha nava.": low(N4.NOTES["Sabbattha nava."]),
    "Sabbattha vitthāretabbaṃ.": f"{cap(N4.SABBATTHA)} {N4.VITTHARETABBA}.",    # = 5-04 / family A
    "Sahajātavārepi…pe… pañhāvārepi vitthāro.": f"{BOTH_IN} đều {N4.VITTHARO}.",   # = 4-20 BOTH_IN_VITTH frame
    "Sahajātavārepi paccayavārepi nissayavārepi saṃsaṭṭhavārepi sampayuttavārepi pañhāvārepi vitthāro.":
        f"Cả trong {join_and(low(S.SECTION[v]) for v in VARO6)} đều {N4.VITTHARO}.",
}
for _k, _v in NOTES_NEW.items():
    assert N6.NOTE_INNER.get(_k, _v) == _v, _k
    N6.NOTE_INNER[_k] = _v                            # run-time extension (N6.note reads N6.NOTE_INNER)
note = N6.note
count_sentence = N6.count_sentence
BODY_NUM = N6.BODY_NUM
CASES = N6.CASES
SLIPS = [
    # ^7-61-65 «Hetuyā. Nava (sabbattha nava.)»: stray full stop / capital inside the count, rendered as meant
    ("Hetuyā. Nava (sabbattha nava.)", "Hetuyā nava (sabbattha nava.)"),
]

# ================================================================ body sentences
_D = r"(?: |(?<=dhamma))"                             # «…dhammadhammaṃ paṭicca» / «…dhammadhammo uppajjati»
FRAME_RE = re.compile(rf"(?P<a>.+?){_D}dhammaṃ paṭicca (?P<b>.+?){_D}(?:dhammo|dhammā) "
                      r"(?:uppajjati|uppajjanti) (?P<c>\S+?paccayā)(?P<rest>.*)")
FRAG_RE = re.compile(rf"(?P<a>[^…\s][^…]*?){_D}dhammaṃ paṭicca")
TAIL_RE = re.compile(r"…(?:pe…)?(?: hetuyā (?P<h>\S+)| (?P<n>\S+))?")
SINH_END = re.compile(r"\bsinh(?: khởi| ra)?$")       # coordinator rule (5-03 / 4-18 / 5-04)


def tail(rest):
    """after «…paccayā» / «…paṭicca»: «…», «…pe…», «… pañca», «…pe… satta», «… hetuyā tiṃsa»"""
    if not rest:
        return ""
    m = TAIL_RE.fullmatch(rest)
    if not m:
        raise ValueError(f"unknown tail: {rest!r}")
    if m["h"]:
        return "… " + S.COUNT_LOC.format(c=S.cond_name("hetu"), n=N6.NUMS[m["h"]])
    if m["n"]:
        if m["n"] not in BODY_NUM:
            raise ValueError(f"unknown count word in tail: {rest!r}")
        return "… " + CASES.format(n=S.NUMW[m["n"]])
    return "…"


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return note(s)
    if s.startswith("Hetuyā "):
        return count_sentence(s)
    dot = s.endswith(".")
    core = s[:-1] if dot else s
    semi = core.endswith(";")
    if semi:
        core = core[:-1]
    after = ""
    m = re.fullmatch(r"(?P<b>.+) \((?P<n>saṃkhittaṃ)\)", core)          # «… cha (saṃkhittaṃ).»
    if m:
        core, after = m["b"], " (" + N6.NOTE_INNER["saṃkhittaṃ."][:-1] + ")"
    m = FRAME_RE.fullmatch(core)
    if m:
        b = comb_list(m["b"])
        if SINH_END.search(b):
            b += B5.BEFORE_VERB
        out = S.FRAME.format(a=comb_list(m["a"]), b=b, c=A.cond_chain(m["c"])) + tail(m["rest"])
    else:
        out, pos = "", 0                              # fragment chain «A dhammaṃ paṭicca…pe… B dhammaṃ paṭicca…»
        for fm in FRAG_RE.finditer(core):
            sep = core[pos:fm.start()]
            if pos and sep not in ("…pe… ", "… "):
                raise ValueError(f"unknown separator {sep!r} in {s!r}")
            if pos:
                out += "… "
            elif sep:
                raise ValueError(f"unmatched start in {s!r}")
            out += S.PATICCA.format(a=comb_list(fm["a"]))
            pos = fm.end()
        if not out:
            raise ValueError(f"unmatched sentence: {s!r}")
        out = cap(out) + tail(core[pos:])
    out += after
    if semi:
        return out + ";"
    return out + "." if dot and not out.endswith("…") else out


def body_line(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) (…)", r"\1", t)
    return " ".join(sentence(x) for x in A.split_sents(t.strip()))


# ================================================================ headings and closings
SHORT = {"Dassana": "Dassanenapahātabba", "Sanidassana": "Sanidassanasappaṭigha"}   # 5-03: full sample headings
ADI_STEM = {"Dassan": "Dassanenapahātabba", "Vedan": "Vedanā", "Hīn": "Hīna", "Vitakk": "Vitakka"}
TIKATIKA_HEAD = T.TIKADUKA_HEAD                      # «{t} với {d}»: <Bộ ba về X> với <bộ ba về Y>


def tika_name(word):
    """'Kusalattika' / 'vedanāttikaṃ' / 'dassanādittikāni' / 'Vitakkādittikāni' -> heading (capitalised)"""
    m = re.fullmatch(r"(?P<x>\S+?)ādittikāni", word)
    if m:                                             # sandhi stem: dassan-ādi, vedan-ādi, hīn-ādi, vitakk-ādi
        x = ADI_STEM[cap(m["x"])]
        return "Các " + low(S.ADI.format(x=S.translate_heading_text(x + "ttikaṃ")))
    m = re.fullmatch(r"(?P<x>\S+?)t?tika(?:ṃ)?", word)
    if not m:
        raise ValueError(f"unknown triplet name: {word!r}")
    x = cap(m["x"])
    return S.translate_heading_text(SHORT.get(x, x) + "ttikaṃ")


PADA_HEAD = {"Dukkhāyavedanāyasampayuttapadaṃ": S.PADA.format(x=B5.MEMBERS["dukkha"][2]),
             "Tatiyapadaṃ": S.PADA.format(x="thứ ba")}


def heading(text):
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<t>.+)", text)          # «1-1.» «6-21-1.» digits stay
    num, t = (m["num"], m["t"]) if m else ("", text)
    if t == "Paṭiccavārādi":
        return num + S.ADI.format(x=S.SECTION["Paṭiccavāro"])
    if t in PADA_HEAD:
        return num + PADA_HEAD[t]
    m = re.fullmatch(r"(?P<t>\S+?)-(?P<u>\S+)", t)
    if m:
        return num + TIKATIKA_HEAD.format(t=tika_name(m["t"]), d=low(tika_name(m["u"])))
    return num + S.translate_heading_text(t)


CLOSE = "{x} " + S.NITTHITA + "."


def text_line(t):
    m = re.fullmatch(r"(?P<x>Dhamma\S+ \S+paṭṭhānaṃ) niṭṭhitaṃ\.", t)
    if m:
        return CLOSE.format(x=S.translate_heading_text(m["x"]))
    return body_line(t)


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return text_line(t) + sid


def build():
    lines = S.read_pali(CH).split("\n")
    out = [translate_line(x) if x.strip() else "" for x in lines]
    return lines, unicodedata.normalize("NFC", "\n".join(out))


# ================================================================ cross-book asserts
CROSS_BOOK = [(B5.PI1_LINE[k], 1) for k in ("anupādinnaanupādāniya", "sanidassana", "nevasekkha", "dukkha")] + [
    ("trong mọi bản", 2), ("Chẳng phải", 5), ("Bộ ba về thiện", 2), ("thuật ngữ", 6),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-07 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    A.check_cross_book()
    B5.check_cross_book()
    T.check_cross_book()
    N6.check_cross_book()
    check_cross_book()
    assert tikatika_noun(TRI_F["nakusalaṃ"], TRI_F["navipākaṃ"]) == \
        "hiện tượng vừa không phải loại thiện vừa không phải loại quả của nghiệp"          # coordinator rule
    assert tikatika_noun(S.CAT["kusala"], B5.MEMBERS["sukha"][2]) == \
        "hiện tượng vừa thiện vừa gắn liền với cảm giác dễ chịu"                          # plain Tikatika (5-01)
    assert N6.neg_comb_noun([TRI_F["nakusalaṃ"], TRI_F["navipākaṃ"]]) == \
        tikatika_noun(TRI_F["nakusalaṃ"], TRI_F["navipākaṃ"])                              # = 5-06 chain
    pali, text = build()
    assert len(text.split("\n")) == len(pali)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in text.split("\n") if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
        if p.count("{") != v.count("[") or "{" in v:
            probs.append(f"editorial note brackets differ: {v[:70]!r}")
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#"):
            continue
        body = re.sub(r"(?<=\S) (…)", r"\1", S.ID_TAIL.sub("", p).strip())
        for a, b in SLIPS:
            body = body.replace(a, b)
        for s in A.split_sents(body):
            if "niṭṭhitaṃ" in s:
                continue
            assert seen.setdefault(s, sentence(s)) == sentence(s), s
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
