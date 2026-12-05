# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-05-paccaniya-dukatika.md (Dhammapaccanīye dukatikapaṭṭhānaṃ).

The negated (Paccanīya) Dukatika: pair member + triplet member, both negated, Pāli order (pair first):
    na<D> na<T> dhammo / dhammaṃ / dhammassa = hiện tượng vừa không phải loại <D> vừa không phải loại <T>
= the Dukatika chain of 4-10 (D.COMBINED_PRED «vừa <D> vừa <T>») with the 5-03 / 5-04 negation of each member
(5-06 tables: F6.PAIR_F, F6.HEAD_F, F6.TRI_F). Three members (X ceva Y ca, stacked gocchaka pairs) = one chain
«vừa …, vừa …, vừa …» (4-16 / 5-06); the stacked first word (nahetuṃ nasahetukaṃ, āsavavippayuttaṃ nasāsavaṃ,
kilesavippayuttaṃ nasaṃkilesikaṃ) keeps its pi-1 wording un-negated (5-04 HEAD_FORM). A negated compound pair
member (nocittasaṃsaṭṭhasamuṭṭhāna…, pi-1 «vừa X vừa Y») = 5-06 CHAIN_NEG_COMPOUND «hiện tượng không phải loại
<T> cũng không phải loại vừa X vừa Y» (the 4-10 Dukatika exception also puts the triplet member first).
«no» before a pair word = «na» (5-06): nocittasamuṭṭhānaṃ «không phải loại do tâm sinh ra».

Imports build_sample_vi (S), family A (build_1-01A_vi), family B (build_1-01B_vi; the pañhā frame is asserted equal),
5-03 (B5), 5-04 (N4; it also extends family A's distribution tables in memory), 5-06 (F6), 4-10 (D) and 4-16 (T).
Importing writes nothing; run  python -I -X utf8 -B build_5-05_vi.py  to build the chapter.
"""
import importlib
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
B1 = importlib.import_module("build_1-01B_vi")
B5 = importlib.import_module("build_5-03_vi")
N4 = importlib.import_module("build_5-04_vi")
F6 = importlib.import_module("build_5-06_vi")
D = importlib.import_module("build_4-10_vi")
T = importlib.import_module("build_4-16_vi")

CH = "5-05-paccaniya-dukatika.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ category words
PAIR_F = dict(F6.PAIR_F)                    # negated pair words (5-04 / 5-06), all case forms
HEAD_F = dict(F6.HEAD_F)                    # stacked first word, not negated (5-04 HEAD_FORM)
HEAD_F["kilesavippayuttaṃ"] = N4.HEAD_FORM["kilesavippayuttaṃ"][0]          # «không gắn liền với phiền não»
HEAD_F["nahetu"] = N4.HEAD_FORM["nahetu"][0]               # nominative «nahetu nasahetuko» (^7-59-39 … 41)
assert HEAD_F["nahetu"] == HEAD_F["nahetuṃ"]
TRI_F = dict(F6.TRI_F)                      # negated triplet words (5-03)
# «no» = «na» before a pair word (5-06 rule): the citta pairs written with «no» in ^7-59-61 … 63
for _st in ("cittasamuṭṭhānaṃ", "cittasahabhuṃ", "cittānuparivattiṃ", "cittasaṃsaṭṭhasamuṭṭhānaṃ",
            "cittasaṃsaṭṭhasamuṭṭhānasahabhuṃ", "cittasaṃsaṭṭhasamuṭṭhānānuparivattiṃ"):
    PAIR_F["no" + _st] = PAIR_F["na" + _st]
PAIR_F["nano ca kilesaṃ"] = PAIR_F["nanokilesaṃ"]          # «… ceva nano ca kilesaṃ» = na + nokilesaṃ (5-04 _norm)
PAIR_F["nana ca hetuṃ"] = PAIR_F["nanahetuṃ"]              # «… ceva nana ca hetuṃ / hetu» = na + na ca hetu
PAIR_F["nana ca hetu"] = PAIR_F["nanahetu"]
PAIR_F["naapaccayaṃ"] = PAIR_F["naappaccayaṃ"]            # ^7-59-42 «Naapaccayaṃ» (single p): spelling, as meant
# ^7-59-17 «nanevaācayagāmiṃ nāpacayagāmiṃ» (two words) = 5-03 nanevācayagāmināpacayagāmiṃ
TRI_F["nanevaācayagāmiṃ nāpacayagāmiṃ"] = TRI_F["nanevācayagāmināpacayagāmiṃ"]
# ^7-59-49 «naanāsavaṃ kusalaṃ»: the triplet word without «na», as written (pi-1 / sample «thiện»)
TRI_F["kusalaṃ"] = S.CAT["kusala"]
for _f in set(TRI_F) & set(PAIR_F):
    assert TRI_F[_f] == PAIR_F[_f], _f
_KEYS = sorted(set(TRI_F) | set(PAIR_F) | set(HEAD_F) | {"ca", "ceva"}, key=len, reverse=True)


def _words(text):
    rest, out = low(text.strip()), []
    while rest:
        for k in _KEYS:
            if rest == k or rest.startswith(k + " "):
                break
        else:
            raise ValueError(f"unknown category words: {rest!r} in {text!r}")
        out.append(k)
        rest = rest[len(k):].strip()
    return out


def dukatika_pred(pieces):
    """[<pair piece>(, <pair piece>), <triplet piece>] -> predicate after «hiện tượng»"""
    ds, t = pieces[:-1], pieces[-1]
    if any(" vừa " in d for d in ds):                     # negated compound pair member (pi-1 «vừa X vừa Y»)
        assert len(ds) == 1, pieces
        return F6.CHAIN_NEG_COMPOUND.format(t=t, d=ds[0])
    if len(ds) == 1:
        return D.COMBINED_PRED.format(d=ds[0], t=t)       # «vừa <D> vừa <T>» (4-10)
    return "vừa " + ", vừa ".join(pieces)                 # merged chain (4-16 / 5-06)


def comb_items(text):
    """'Nahetuṃ nakusalañca nanahetuṃ nakusalañca' / 'nahetu ceva naahetuko ca nakusalo' -> [«hiện tượng …», …]
    Each item = pair word(s) closed by one triplet word."""
    items, cur, ceva = [], [], False
    for w in _words(text):
        if w == "ca":
            continue
        if w == "ceva":
            ceva = True
            continue
        if cur and w in TRI_F:
            items.append((cur, w, ceva))
            cur, ceva = [], False
            continue
        if w not in PAIR_F and w not in HEAD_F:
            raise ValueError(f"not a pair word: {w!r} in {text!r}")
        if w.endswith("ceva"):
            ceva = True
        cur.append(w)
    if cur:
        raise ValueError(f"item without a triplet word in {text!r}")
    out = []
    for pw, tw, is_ceva in items:
        if len(pw) == 2 and not is_ceva and pw[0] in HEAD_F:     # stacked: pair's own first word + negated second
            ds = [HEAD_F[pw[0]], PAIR_F[pw[1]]]
        else:
            ds = [PAIR_F[w] for w in pw]
        out.append(S.CAT_NOUN.format(a=dukatika_pred(ds + [TRI_F[tw]])))
    return out


def comb_list(text):
    return join_and(comb_items(text))


def bare_pair(text):
    """«nooghaṃ» / «nonīvaraṇaṃ» (^7-59-55): a pair word alone, cut short by …pe…, as written"""
    w = _words(text)
    if len(w) != 1 or w[0] not in PAIR_F:
        raise ValueError(f"not a bare pair word: {text!r}")
    return PAIR_F[w[0]]


# ================================================================ distribution tables (extend family A in memory)
NAHETU_ADJ = N4.NAHETU_ADJ                                 # «không phải loại gốc rễ» (5-04)
AKU_ABY = B5.AKU_ABY                                       # «bất thiện hay không xác định về mặt đạo đức» (5-03)
KU_ABY = f"{S.CAT['kusala']} hay {S.CAT['abyākata']}"      # kusalaṃ abyākataṃ (one aggregate: «hay», as 5-03)
KU_AKU = f"{S.CAT['kusala']} hay {S.CAT['akusala']}"       # kusalākusalaṃ (one aggregate: «hay»)
SECOND = "{a}, {b}"                                        # a second qualifier takes a comma (1-04 rule)
NEW_X_ADJ = {
    "nahetuṃ akusalaṃ abyākataṃ": SECOND.format(a=NAHETU_ADJ, b=AKU_ABY),
    "nahetū akusale abyākate": SECOND.format(a=NAHETU_ADJ, b=AKU_ABY),
    "nahetuṃ kusalaṃ abyākataṃ": SECOND.format(a=NAHETU_ADJ, b=KU_ABY),
    "nahetū kusale abyākate": SECOND.format(a=NAHETU_ADJ, b=KU_ABY),
    # Pāli order «kusalākusalaṃ nahetuṃ»; the negated qualifier first, as in the other three (no comma chain
    # «thiện hay bất thiện, không phải loại gốc rễ, một khối …» inside the comma-separated distribution)
    "kusalākusalaṃ nahetuṃ": SECOND.format(a=NAHETU_ADJ, b=KU_AKU),
}
for _k, _v in NEW_X_ADJ.items():
    assert A.X_ADJ.get(_k, _v) == _v, _k
A.X_ADJ.update(NEW_X_ADJ)

# ================================================================ notes
VARO = {k: low(S.SECTION[k]) for k in ("Sahajātavāro", "Sampayuttavāro", "Pañhāvāro")}
SAMKHITTA = A.SAMKHITTA                                    # «Đã được tóm lược.»
SABBATTHA_N = F6.SABBATTHA_N                               # «ở mọi chỗ đều có {n}»
VITTHARETABBA = N4.VITTHARETABBA                           # «nên được trình bày chi tiết»
VITTHARO = N4.VITTHARO                                     # «được trình bày chi tiết»
EVAM = "như vậy"                                           # evaṃ (family A «… như vậy»)
SADISA = "{x} giống như {y}"                               # Xdukaṃ Ydukasadisaṃ (4-16 «giống như …»)
VIPAKA_NATTHI = f"không có {S.cond_name('vipāka')}"        # vipākaṃ natthi (family B «Không có điều kiện quả …»)
PANHA = A.PANHA                                            # «câu hỏi»
UPAYA = "theo cách này"                                    # etena upāyena
FITS = "là phù hợp"                                        # vaṭṭati
KUSALAKUSALA_DUKA = S.DUKA_NAME.format(x=S.PADA_X["Kusalākusala"])   # kusalākusaladukaṃ «bộ đôi về thiện và bất thiện»
KUSALA_TIKA = low(S.translate_heading_text("Kusalattikaṃ"))


def _duka(key):
    return low(S.DUKA_NAME.format(x=N4.DUKA_X[key]))


NOTE_INNER = {
    "Saṃkhittaṃ.": SAMKHITTA,
    "Saṃkhittaṃ": SAMKHITTA[:-1],
    "Sabbattha nava.": cap(SABBATTHA_N.format(n="chín")) + ".",
    "Sabbattha ekaṃ.": cap(SABBATTHA_N.format(n="một")) + ".",
    "Sabbattha vitthāro.": N4.NOTES["Sabbattha vitthāro."],
    "Saṃkhittaṃ. Sabbattha ekaṃ.": f"{SAMKHITTA} {cap(SABBATTHA_N.format(n='một'))}.",
    "sabbattha nava, vipākaṃ natthi": f"{SABBATTHA_N.format(n='chín')}, {VIPAKA_NATTHI}",
    "Sahajātavārepi…pe… sampayuttavārepi sabbattha vitthāro.":
        f"Cả trong {VARO['Sahajātavāro']}… lẫn trong {VARO['Sampayuttavāro']}, {N4.SABBATTHA} {VITTHARO}.",
    "Sahajātavārepi…pe… pañhāvārepi sabbattha vitthāro.":
        N4.NOTES["Sahajātavārepi…pe… pañhāvārepi sabbattha vitthāro."],
    "Sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbaṃ.":
        N4.NOTES["Sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbaṃ."],
    "Pañhāvāraṃ evaṃ vitthāretabbaṃ.": f"{S.SECTION['Pañhāvāro']} {VITTHARETABBA} {EVAM}.",
    "Pañhāvāraṃ evaṃ vitthāretabbaṃ": f"{S.SECTION['Pañhāvāro']} {VITTHARETABBA} {EVAM}",
    "Hetusampayuttadukaṃ sahetukadukasadisaṃ.":
        cap(SADISA.format(x=_duka("Hetusampayutta"), y=_duka("Sahetuka"))) + ".",
    "Hetuhetusampayuttadukaṃ hetusahetukadukasadisaṃ.":
        cap(SADISA.format(x=_duka("Hetuhetusampayutta"), y=_duka("Hetusahetuka"))) + ".",
    "Ekapañhameva. Etena upāyena kusalākusaladukaṃ kusalattikameva ettha vaṭṭati.":
        (f"Chỉ có một {PANHA}. {cap(UPAYA)}, ở đây {low(KUSALAKUSALA_DUKA)}, tức là chỉ có {KUSALA_TIKA}, "
         f"{FITS}."),
}
# the shared ones must equal their setters
assert NOTE_INNER["Sabbattha nava."] == N4.NOTES["Sabbattha nava."]
assert SAMKHITTA == "Đã được tóm lược."


def note(t):
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", t)
    if not m or m["i"] not in NOTE_INNER:
        raise ValueError(f"unknown note: {t!r}")
    return f"({NOTE_INNER[m['i']]}){m['d']}"


# ================================================================ body sentences
FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) "
                      r"(?P<c>\S+paccayā)")
FRAG_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca")
PANHA_RE = re.compile(r"(?P<s>.+?) dhammo (?P<o>.+?) dhammassa (?P<k>\S+?)paccayena paccayo")
SINH_END = re.compile(r"\bsinh(?: khởi| ra)?$")           # coordinator comma rule (5-03 / 4-18)
CASES = B5.CASES                                           # «{n} trường hợp»
SEP_RE = re.compile(r"(…pe…|…| – )")


def segment(seg, in_dist):
    """one piece between «…pe…» / «…» / « – »; returns (Vietnamese, distribution mode after it)"""
    m = FRAME_RE.fullmatch(seg)
    if m:
        b = comb_list(m["b"])
        if SINH_END.search(b):
            b += B5.BEFORE_VERB
        return low(S.FRAME.format(a=comb_list(m["a"]), b=b, c=A.cond_chain(m["c"]))), False
    m = FRAG_RE.fullmatch(seg)
    if m:
        return S.PATICCA.format(a=comb_list(m["a"])), False
    m = PANHA_RE.fullmatch(seg)
    if m:
        objs = comb_items(m["o"])
        objs = [S.join_and(objs)] if len(objs) == 2 else objs     # two members on one dhammassa «cho A và B» (= build_1-01B_vi; harmonise 2026-11-27)
        return low(S.GIVES.format(s=comb_list(m["s"]), x=S.COND[low(m["k"])], o=S._dat(objs))), False
    if seg in A.NUM:                                       # «…paccayā… tīṇi»
        return CASES.format(n=S.NUMW[seg]), False
    if in_dist:
        return low(A.distribution(seg)), True
    return bare_pair(seg), False


def render(core):
    parts = SEP_RE.split(core)
    out, in_dist = "", False
    for i, p in enumerate(parts):
        if i % 2:                                          # separator
            if p == " – ":
                out += " – "
                in_dist = True
            else:
                out += "…"
            continue
        if not p.strip():
            continue
        if p.startswith(" "):
            out += " "
        v, in_dist = segment(p.strip(), in_dist)
        out += cap(v) if p.strip()[0].isupper() else v
    return out


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return note(s)
    if low(re.match(r"[^\s,.…]+", s).group(0)) in S.COND_LOC or A._loc(re.match(r"[^\s,.…]+", s).group(0)):
        return D.translate_count_line(s)                   # Hetuyā nava…pe… / Nahetuyā dve. (4-10 / family A)
    tail = ""
    m = re.fullmatch(r"(?P<b>.+?) (?P<n>\([^()]+\))(?P<d>\.?)", s)
    if m and not re.fullmatch(r"\(\d+\)", m["n"]):        # «…pe… (sabbattha nava, vipākaṃ natthi).»
        s, tail = m["b"], " " + note(m["n"] + m["d"])
        dot = ""
    else:
        dot = "." if s.endswith(".") else ""
        if dot:
            s = s[:-1]
    out = render(s)
    if out.endswith("…"):                                  # «…pe….» / «….» -> «…» (no «….»)
        return out + tail
    return out + dot + tail


def body_line(t):
    t = A.normalize(t)                                     # «paṭicca …pe…» / «paṭicca ….»: no space before …
    t = re.sub(r"dhammadhamm(aṃ|o)\b", r"dhamma dhamm\1", t)   # «navipākadhammadhammaṃ» (= 5-03 reading)
    return " ".join(sentence(x) for x in A.split_sents(t.strip()))


# ================================================================ headings and closing
CHA_GOCCHAKA = "Sáu nhóm"                                  # cha gocchakāni (4-17 «Sáu nhóm trong bộ ba về thiện»)
PITTHIDUKA = N4.PITTHI                                     # «Bộ đôi cuối» (pi-1)


def _many_duka(key):
    return "Các " + low(S.ADI.format(x=S.DUKA_NAME.format(x=N4.DUKA_X[key])))


def _many_tika(name):
    return "các " + low(S.ADI.format(x=S.translate_heading_text(name)))


DUKA_HEAD = {
    "Hetuduka": S.DUKA_NAME.format(x=N4.DUKA_X["Hetu"]),                    # = 4-02 HETU_DUKA
    "Sahetukadukādi": _many_duka("Sahetuka"),
    "Hetusahetukadukādi": _many_duka("Hetusahetuka"),
    "Nahetusahetukaduka": S.DUKA_NAME.format(x=N4.DUKA_X["Nahetusahetuka"]),
    "Cūḷantaradukāni": "Các " + low(S.ANTARADUKA["Cūḷantaradukaṃ"]),
    "Āsavagocchaka": S.translate_heading_text("Āsavagocchakaṃ"),
    "Chagocchakāni": CHA_GOCCHAKA,
    "Mahantaraduka": S.ANTARADUKA["Mahantaradukaṃ"],
    "Upādānagocchaka": S.translate_heading_text("Upādānagocchakaṃ"),
    "Kilesagocchaka": S.translate_heading_text("Kilesagocchakaṃ"),
    "Piṭṭhiduka": PITTHIDUKA,
    "Saraṇaduka": S.DUKA_NAME.format(x=N4.DUKA_X["Saraṇa"]),
}
TIKA_HEAD = {
    "kusalattikaṃ": low(S.translate_heading_text("Kusalattikaṃ")),
    "vedanāttikaṃ": low(S.translate_heading_text("Vedanāttikaṃ")),
    "sanidassanattikaṃ": low(S.translate_heading_text("Sanidassanasappaṭighattikaṃ")),   # 5-03 short name
    "vipākādittikāni": _many_tika("Vipākattikaṃ"),
    "ācayagāmādittikāni": _many_tika("Ācayagāmittikaṃ"),
    "vedanādittikāni": _many_tika("Vedanāttikaṃ"),
}
assert DUKA_HEAD["Hetuduka"] == "Bộ đôi về gốc rễ"
assert DUKA_HEAD["Mahantaraduka"] + " với " + TIKA_HEAD["kusalattikaṃ"] == D.CLOSE_X["Mahantaradukakusalattikaṃ"]


def heading(text):
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\.? )(?P<t>.+)", text)          # «1-1.», «1-2 » (no dot, as written)
    num, t = (m["num"], m["t"]) if m else ("", text)
    if t == "Paṭiccavārādi":
        return num + S.ADI.format(x=S.SECTION["Paṭiccavāro"])
    m = re.fullmatch(r"(?P<d>\S+?)-(?P<t>\S+)", t)
    if m and m["d"] in DUKA_HEAD and m["t"] in TIKA_HEAD:
        return num + D.DUKATIKA_HEAD.format(d=DUKA_HEAD[m["d"]], t=TIKA_HEAD[m["t"]])
    return num + A.translate_heading(t)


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


def build(debug=False):
    lines = S.read_pali(CH).split("\n")
    out = []
    for i, x in enumerate(lines, 1):
        if not x.strip():
            out.append("")
            continue
        try:
            out.append(translate_line(x))
        except (ValueError, KeyError) as e:
            if not debug:
                raise
            print(i, type(e).__name__, str(e)[:200])
            out.append("ERR")
    return lines, unicodedata.normalize("NFC", "\n".join(out))


# ================================================================ checks
CROSS_BOOK = [
    ("Các hiện tượng có xung đột.", 1), ("Các hiện tượng không có xung đột.", 1), ("sự si mê", 1),
    ("Bộ đôi xen giữa nhỏ", 1), ("Bộ đôi xen giữa lớn", 1), ("Bộ đôi cuối", 1), ("Nhóm về phiền não", 1),
    ("Nhóm về sự bám víu", 1), ("Nhóm về ô nhiễm", 1), ("Các hiện tượng không gắn liền với phiền não", 1),
    ("vừa hòa lẫn với tâm vừa do tâm sinh ra", 1),
]
MODELS = ("5-03-paccaniya-tika.md", "5-04-paccaniya-duka.md", "5-06-paccaniya-tikaduka.md",
          "5-08-paccaniya-dukaduka.md", "4-02-dukatika-hetuduka.md")


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    assert CHA_GOCCHAKA in (HERE / "build_4-17_vi.py").read_text(encoding="utf-8")
    print(f"5-05 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_model(pali, out_lines):
    """lines identical in Pāli (IDs aside) with finished chapters must be identical in Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)            # noqa: E731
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
            if model[strip(p)][1] != strip(v):
                diff.append((i, model[strip(p)], strip(v)))
    for i, (n, a), b in diff:
        print(f"MODEL DIFF line {i} ({n}):\n  model: {a}\n  5-05:  {b}")
    print(f"lines identical in Pāli with finished chapters: {same}; Vietnamese differs: {len(diff)}")
    return diff


def main():
    S.check_cross_book()
    A.check_cross_book()
    B5.check_cross_book()
    N4.check_cross_book()
    F6.check_cross_book()
    check_cross_book()
    # pañhā frame = family B «A làm điều kiện bằng điều kiện X cho B»; S._dat for separate datives
    assert S.GIVES.format(s="A", x="gốc rễ", o=S._dat(["B"])) == f"A {B1.VERB_GIVES.format(x='gốc rễ')} " \
        + B1.CHO.format(o="B")
    assert S._dat(["B", "C"]) == " cho B và cho C"
    assert comb_list("nahetuṃ nakusalaṃ") == "hiện tượng vừa không phải loại gốc rễ vừa không phải loại thiện"
    assert comb_list("nahetuñceva naahetukañca nakusalaṃ") == \
        "hiện tượng vừa không phải loại gốc rễ, vừa không phải loại không có gốc rễ, vừa không phải loại thiện"
    assert comb_list("nahetuṃ nasahetukaṃ nakusalaṃ") == \
        "hiện tượng vừa không phải là gốc rễ, vừa không phải loại có gốc rễ, vừa không phải loại thiện"
    pali, text = build()
    out_lines = text.split("\n")
    assert len(out_lines) == len(pali)
    diff = check_model(pali, out_lines)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in out_lines if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:80]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:80]!r}")
        for bad in ("sinh khởi sinh khởi", "sinh ra sinh khởi", "hòa lẫn lẫn", " là là ", "không phải loại không phải loại",
                    "….", "…."):
            if bad in v:
                probs.append(f"bad sequence {bad!r}: {v[:80]!r}")
    # identical Pāli sentence = identical Vietnamese
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#") or "niṭṭhitaṃ" in p:
            continue
        body = S.ID_TAIL.sub("", p).strip()
        body = re.sub(r"dhammadhamm(aṃ|o)\b", r"dhamma dhamm\1", A.normalize(body))
        for s in A.split_sents(body):
            assert seen.setdefault(s, sentence(s)) == sentence(s), s
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert not diff, f"{len(diff)} model differences"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(out_lines)} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
