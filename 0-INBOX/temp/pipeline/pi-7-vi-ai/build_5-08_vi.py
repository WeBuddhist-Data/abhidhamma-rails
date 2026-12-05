# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-08-paccaniya-dukaduka.md (Dhammapaccanīye dukadukapaṭṭhānaṃ).

SETTER of the DUKADUKA COMBINED CATEGORIES (pair member + pair member) for the later chapters (5-02, 5-14, 5-20 …):
    <D1> <D2> dhammo / dhammaṃ          =  hiện tượng vừa <D1> vừa <D2>             (Pāli order; 4-16 / 5-07 chain)
    na<D1> na<D2> dhammo / dhammaṃ      =  hiện tượng vừa không phải loại <D1> vừa không phải loại <D2>
<D> = the pi-1 matrix wording of the pair member; negation = 5-03 «không phải loại <X>» (a leading «là» dropped)
inside the chain, exactly as 5-06 (Tikaduka + negation) and 5-07 (Tikatika + negation). Members are 5-04's /
5-06's tables (N6.PAIR_F, which merges N4.NEG_FORM), so a pair member that is itself negative keeps its pi-1 form
(nanahetu «không phải loại không phải là gốc rễ»). Further rules (all inherited):
  * three members (X ceva Y ca beside the other pair word; a stacked gocchaka pair beside the other pair word)
    merge into one chain «vừa …, vừa …, vừa …» (4-16 / 5-06);
  * a stacked gocchaka pair keeps its first word un-negated (5-04 HEAD_MEMBERS: nahetuṃ nasahetukaṃ / naahetukaṃ,
    āsavavippayuttaṃ nasāsavaṃ / naanāsavaṃ); «nahetuṃ» is read as that head word only where a 3-word item has
    it right before «nasahetukaṃ / naahetukaṃ» (in a 2-word item it is the negated hetu member, D1 or D2);
  * a negated compound pair member (pi-1 «vừa X vừa Y»: nacittasaṃsaṭṭhasamuṭṭhāna…) cannot sit inside the chain:
    5-06 CHAIN_NEG_COMPOUND «hiện tượng không phải loại <D1> cũng không phải loại vừa X vừa Y», in Pāli order also
    when the compound is D1 («… không phải loại vừa X vừa Y cũng không phải loại gốc rễ»);
  * «no» = «na» (5-06): noupādā = naupādā, nocittasampayuttaṃ = nacittasampayuttaṃ; «nano ca X» = nanoX (5-04),
    «nana ca hetu» = nanahetu (na + «na ca hetu», the pi-1 member b of the sahetuka ceva na ca hetu pair).
Other agents: D = importlib.import_module("build_5-08_vi"); D.dukaduka_noun(members); D.comb_list(text);
D.DUKADUKA_HEAD; D.duka_part(word).

Imports build_sample_vi (S), build_1-01A_vi (A), build_1-01B_vi (B1, pañhā frame, asserted), build_4-16_vi (T),
build_5-04_vi (N4), build_5-06_vi (N6), build_5-07_vi (K). Importing writes nothing; run
python -I -X utf8 -B build_5-08_vi.py  to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
B1 = importlib.import_module("build_1-01B_vi")
T = importlib.import_module("build_4-16_vi")
N4 = importlib.import_module("build_5-04_vi")      # also extends A.NOTE_INNER_EXACT in memory (5-04 notes)
N6 = importlib.import_module("build_5-06_vi")
K = importlib.import_module("build_5-07_vi")

CH = "5-08-paccaniya-dukaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ pair member forms (5-04 / 5-06 tables)
JOIN = (("kenaci viññeyy", "kenaci_viññeyy"), ("dassanena pahātabb", "dassanena_pahātabb"),
        ("bhāvanāya pahātabb", "bhāvanāya_pahātabb"))
WORD = {k.replace(" ", "_"): v for k, v in N6.PAIR_F.items() if " ca " not in k}
NO_EQ_NA = {"noupādā": "naupādā", "nocittasampayuttaṃ": "nacittasampayuttaṃ"}   # 5-06 rule «no» = «na»
for _no, _na in NO_EQ_NA.items():
    assert _no not in WORD
    WORD[_no] = WORD[_na]
HEAD = dict(N6.HEAD_F)                      # nahetuṃ / āsavavippayuttaṃ: stacked-pair head words, not negated
STACK_NEXT = {"nahetuṃ": {"nasahetukaṃ", "naahetukaṃ"}, "āsavavippayuttaṃ": {"nasāsavaṃ", "naanāsavaṃ"}}
assert WORD["nahetuṃ"] == "không phải loại gốc rễ" and WORD["nanahetu"] == "không phải loại không phải là gốc rễ"
assert WORD["nasaraṇaṃ"] == "không phải loại có xung đột"


def norm(t):
    t = re.sub(r"\b([Nn])ano ca (?=\S)", r"\1ano", t)     # «nano ca āsavaṃ» = nanoāsavaṃ (5-04 _norm)
    t = re.sub(r"\b([Nn])ana ca (?=\S)", r"\1ana", t)     # «nana ca hetuṃ» = nanahetuṃ (same rule)
    for a, b in JOIN:
        t = t.replace(a, b)
    return t


# ================================================================ the Dukaduka combined noun (SET HERE)
DUKADUKA_NOUN = T.COMBINED_NOUN                         # «hiện tượng {a}» (= 5-07 TIKATIKA_NOUN)
assert DUKADUKA_NOUN == K.TIKATIKA_NOUN


def dukaduka_pred(members):
    """[«không phải loại gốc rễ», «không phải loại có gốc rễ»(, …)] -> «vừa … vừa …» / merged chain / compound"""
    assert len(members) >= 2, members
    if any(" vừa " in f" {m} " for m in members):          # negated compound member: 5-06 exception, Pāli order
        assert len(members) == 2, members
        return N6.CHAIN_NEG_COMPOUND.format(t=members[0], d=members[1])
    return N6.neg_comb_pred(members)                       # 4-16 / 5-06 chain «vừa …, vừa …, vừa …»


def dukaduka_noun(members):
    return DUKADUKA_NOUN.format(a=dukaduka_pred(members))


def _items(text):
    """category words -> list of items; an item = list of pieces, a piece = [word] or [word, word] (ceva … ca)"""
    items, cur = [], []
    ceva = None                     # open «X ceva» piece waiting for its partner
    after_partner = False           # partner just added: a following bare «ca» closes the ceva, not the item

    def close():
        nonlocal cur
        if cur:
            items.append(cur)
        cur = []

    for tok in norm(text.strip()).split():
        w = low(tok)
        if w == "ca":
            if after_partner:
                after_partner = False
                continue
            close()
            continue
        after_partner = False
        if w == "ceva":
            ceva = cur[-1]
            continue
        if w not in WORD and w not in HEAD:
            raise ValueError(f"unknown category word {tok!r} in {text!r}")
        if ceva is not None:                                # partner of «X ceva»
            ceva.append(w)
            ceva = None
            if w.endswith("ñca"):
                continue
            after_partner = True
            continue
        cur.append([w])
        if w.endswith("ñceva"):
            ceva = cur[-1]
        elif w.endswith("ñca"):
            close()
    close()
    return items


def _members(item, text):
    words = [w for piece in item for w in piece]
    single = [len(p) == 1 for p in item]
    vi = [WORD.get(w) for w in words]
    heads = [i for i, w in enumerate(words) if w in HEAD and all(single)
             and i + 1 < len(words) and words[i + 1] in STACK_NEXT[w]]
    if len(words) == 3 and all(single):                     # stacked gocchaka pair beside the other pair word
        if len(heads) == 1:
            vi[heads[0]] = HEAD[words[heads[0]]]
    elif heads and len(words) != 2:
        raise ValueError(f"stacked pair in an unexpected item: {item!r} in {text!r}")
    if None in vi:
        raise ValueError(f"head word outside a stacked pair: {item!r} in {text!r}")
    return vi


def comb_items(text):
    return [dukaduka_noun(_members(it, text)) for it in _items(text)]


def comb_list(text):
    return join_and(comb_items(text))


# ================================================================ headings
DUKADUKA_HEAD = K.TIKATIKA_HEAD                         # «{t} với {d}» (= 4-16 TIKADUKA_HEAD)
assert DUKADUKA_HEAD == T.TIKADUKA_HEAD == "{t} với {d}"


def _duka(x):
    return S.DUKA_NAME.format(x=x)


def _many(h):
    return "Các " + low(S.ADI.format(x=h))              # Xādidukāni / Xādigocchakāni (3-06 / 5-06 _many)


_PART = {
    "hetuduka": _duka(N4.DUKA_X["Hetu"]),
    "sahetukādidukāni": _many(_duka(N4.DUKA_X["Sahetuka"])),
    "cūḷantaraduka": S.ANTARADUKA["Cūḷantaradukaṃ"],
    "cūḷantaradukāni": "Các " + low(S.ANTARADUKA["Cūḷantaradukaṃ"]),
    "mahantaraduka": S.ANTARADUKA["Mahantaradukaṃ"],
    "mahantaradukāni": "Các " + low(S.ANTARADUKA["Mahantaradukaṃ"]),
    "āsavagocchaka": S.translate_heading_text("Āsavagocchakaṃ"),
    "āsavādigocchakāni": _many(S.GOCCHAKA_NAME.format(x=S.GOCCHAKA_X["Āsava"])),
    "saññojanādidukāni": _many(_duka(S.GOCCHAKA_X["Saññojana"])),
    "upādānādidukāni": _many(_duka(S.GOCCHAKA_X["Upādāna"])),
    "piṭṭhiduka": N4.PITTHI,
    "saraṇaduka": _duka(N4.DUKA_X["Saraṇa"]),
    "dassanādidukāni": _many(_duka(N4.DUKA_X["Dassanenapahātabba"])),
}
# the second-position names agree with 5-06's (DUKA_HEAD keys in -ṃ)
for _k, _v in N6.DUKA_HEAD.items():
    _kk = _k[:-1] if _k.endswith("ṃ") else _k
    if _kk in _PART:
        assert low(_PART[_kk]) == _v, (_k, _PART[_kk], _v)


def duka_part(word):
    """'Hetuduka' / 'hetudukaṃ' / 'sahetukādidukāni' / 'āsavagocchakaṃ' -> name (capitalised)"""
    w = low(word)
    w = w[:-1] if w.endswith("ṃ") else w
    if w not in _PART:
        raise ValueError(f"unknown pair-group name: {word!r}")
    return _PART[w]


def heading(text):
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<t>.+)", text)          # «1-1-5.» «100-83.» digits stay
    num, t = (m["num"], m["t"]) if m else ("", text)
    m = re.fullmatch(r"(?P<a>[^-\s]+)-(?P<b>[^-\s]+)", t)
    if m and not t.endswith("paccayā"):
        return num + DUKADUKA_HEAD.format(t=duka_part(m["a"]), d=low(duka_part(m["b"])))
    return num + S.translate_heading_text(t)                             # main heading, Hetu-ārammaṇapaccayā


# ================================================================ notes
VARO6 = N6.VARO5 + ["Pañhāvāro"]
NOTES_NEW = {
    "Sabbattha ekaṃ.": cap(A.SABBATTHA_EKAM) + ".",                         # = family A «(sabbattha ekaṃ)»
    "Nava.": cap(N6.CASES.format(n=S.NUMW["nava"])) + ".",                   # = 5-03 «Năm trường hợp.»
    "Yāva pañhāvārepi ekaṃ.": f"Cho đến cả trong {low(S.SECTION['Pañhāvāro'])} cũng có {S.NUMW['ekaṃ']}.",
    "Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi pañhāvārampi "
    "vitthāretabbaṃ.":
        f"Cả {join_and(low(S.SECTION[v]) for v in VARO6)} đều {N4.VITTHARETABBA}.",
}
# yāva «cho đến» (5-04 «(yāva mahābhūtā)»); «có một» (family A); «Cả … đều …» (4-18 / 5-07)
assert N4.NOTES["yāva mahābhūtā"].startswith("cho đến ")
for _k, _v in NOTES_NEW.items():
    assert A.NOTE_INNER_EXACT.get(_k, _v) == _v, _k
    A.NOTE_INNER_EXACT[_k] = _v                     # run-time extension (A.note_inner reads it)
for _k in ("Saṃkhittaṃ.", "Sabbattha nava.", "Sabbattha vitthāro."):
    assert _k in A.NOTE_INNER_EXACT, _k
note = A.note

# ================================================================ body sentences
FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) "
                      r"(?P<c>\S+?paccayā)(?P<rest>.*)")
PANHA_RE = re.compile(r"(?P<s>.+?) (?:dhammo|dhammā) (?P<o>.+?) dhammassa (?P<k>\S+?)paccayena paccayo")
FRAG_RE = re.compile(r"(?P<a>[^…\s][^…]*?) dhammaṃ paṭicca")
SINH_END = K.SINH_END                                  # coordinator comma rule (5-03 / 4-18 / 5-04)
tail = N6.tail                                         # «…», «… tīṇi» -> «… ba trường hợp»


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)\.?", s):                 # (1) / (3) / «(3).» kept as written
        return s
    if s.startswith("("):
        return note(s)
    if A._loc(re.match(r"[^\s,.…]+", s).group(0)):     # Hetuyā … / Nahetuyā … count sentence
        return A.translate_count_line(s)
    dot = s.endswith(".")
    core = s[:-1] if dot else s
    m = FRAME_RE.fullmatch(core)
    if m:
        b = comb_list(m["b"])
        if SINH_END.search(b):
            b += N6.B5.BEFORE_VERB
        out = S.FRAME.format(a=comb_list(m["a"]), b=b, c=A.cond_chain(m["c"])) + tail(m["rest"])
        return out if out.endswith("…") else out + "."
    m = PANHA_RE.fullmatch(core)
    if m:                                              # family B / 1-00 frame «A làm điều kiện bằng điều kiện X cho B»
        out = cap(S.GIVES.format(s=comb_list(m["s"]), x=S.COND[low(m["k"])], o=S._dat(comb_items(m["o"]))))
        return out + "."
    out, pos = "", 0                                   # fragment chain «A dhammaṃ paṭicca…pe… B dhammaṃ paṭicca…»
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
    return out if out.endswith("…") else out + "."


SPELL = [("naupādādhammaṃ", "naupādā dhammaṃ")]       # ^7-62-11: word space missing (no effect in Vietnamese)


def body_line(t):
    for a, b in SPELL:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) (…)", r"\1", t)              # «paṭicca …pe…» (^7-62-37 / -54): no space before …
    return " ".join(sentence(x) for x in A.split_sents(t.strip()))


CLOSE = "{x} " + S.NITTHITA + "."
PACCANIYA_PATTHANA = f"{S.BOOK_TITLE} {S.VERSE_MODE['paccanīya']}"   # Paccanīyapaṭṭhānaṃ (sample PATTHANA_IN_MODE)


def text_line(t):
    if t == "Paccanīyapaṭṭhānaṃ niṭṭhitaṃ.":
        return CLOSE.format(x=PACCANIYA_PATTHANA)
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
CROSS_BOOK = [("Các hiện tượng có xung đột", 1), ("Các hiện tượng không có xung đột", 1),
              ("Các hiện tượng phái sinh", 1), ("Các hiện tượng gắn liền với tâm", 1), ("Bộ đôi cuối", 1),
              ("Nhóm về ô nhiễm", 1), ("Các hiện tượng cần dứt bỏ bằng sự thấy chân lý", 1)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-08 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    A.check_cross_book()
    N4.check_cross_book()
    N6.check_cross_book()
    K.check_cross_book()
    check_cross_book()
    # the Dukaduka frame (coordinator rule) and the inherited exceptions
    assert comb_list("nahetuṃ nasahetukaṃ") == "hiện tượng vừa không phải loại gốc rễ vừa không phải loại có gốc rễ"
    assert comb_list("nanahetu naahetuko") == \
        "hiện tượng vừa không phải loại không phải là gốc rễ vừa không phải loại không có gốc rễ"
    assert comb_list("nahetuṃ nasahetukaṃ nahetuṃ") == \
        "hiện tượng vừa không phải là gốc rễ, vừa không phải loại có gốc rễ, vừa không phải loại gốc rễ"
    assert comb_list("nahetuṃ nacittasaṃsaṭṭhasamuṭṭhānaṃ") == \
        "hiện tượng không phải loại gốc rễ cũng không phải loại vừa hòa lẫn với tâm vừa do tâm sinh ra"
    assert comb_list("nahetuṃ nahetuñceva naahetukañca") == N6.neg_comb_noun(
        [WORD["nahetuṃ"], WORD["nahetuñceva"], WORD["naahetukañca"]])
    assert comb_list("nahetu nahetu ceva naahetuko ca") == comb_list("nahetuṃ nahetuñceva naahetukañca")
    # pañhā lines = family B frame, two datives «cho A và cho B»
    assert S.GIVES.format(s="A", x="gốc rễ", o=S._dat(["B"])) == f"A {B1.VERB_GIVES.format(x='gốc rễ')} " \
        + B1.CHO.format(o="B")
    pali, text = build()
    assert len(text.split("\n")) == len(pali)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in text.split("\n") if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
        if "không phải loại không phải loại" in v or " vừa vừa " in v:
            probs.append(f"doubled word: {v[:70]!r}")
    # identical Pāli sentence = identical Vietnamese
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#"):
            continue
        body = re.sub(r"(?<=\S) (…)", r"\1", S.ID_TAIL.sub("", p).strip())
        for a, b in SPELL:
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
