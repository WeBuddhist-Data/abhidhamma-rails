# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 1-01-kusalattika, PART A (Pāli lines 1 … 864: Paṭiccavāro, four modes).

Setter of FRAME FAMILY A (dependent-arising frames, distribution phrases, the four modes, Vibhaṅgavāra and
Saṅkhyāvāra count lines, …mūlakaṃ series, «…sadisaṃ» and «vitthāretabbaṃ» notes). Other agents import this module:

    import sys; sys.path.insert(0, r"D:\\Work\\OpenPecha\\abhidhamma-rails\\0-INBOX\\temp\\pipeline\\pi-7-vi-ai")
    import importlib; A = importlib.import_module("build_1-01A_vi")
    A.translate_body_line(pali)    Vibhaṅgavāra lines (frame – distribution, fragments, elliptic «Khandhe Xpaccayā»)
    A.translate_count_line(pali)   Saṅkhyāvāra lines (Hetuyā nava … / Hetupaccayā ārammaṇe tīṇi … / notes)
    A.translate_heading(text)      headings (sample + «Xtikaṃ» count heading)
    A.translate_line(line)         any line of the Paṭiccavāra family (heading, EXACT, body, count)

Every table extends build_sample_vi (S) without changing it. Importing writes nothing; run
    python -I -X utf8 -B build_1-01A_vi.py
to write parts\\vi\\1-01-kusalattika-A.md. The approved preview (through ^7-2-60) is taken over byte for byte and the
builder asserts that its own parser reproduces it.
"""
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
sys.path.insert(0, str(HERE))
import build_sample_vi as S  # noqa: E402

PALI = HERE / "parts/pali/1-01-kusalattika-A.md"
OUT = HERE / "parts/vi/1-01-kusalattika-A.md"
cap, low, join_and = S.cap, S.low, S.join_and

# ================================================================ spelling / spacing slips (rendered as meant)
SLIPS = [
    # ^7-2-75: commas missing between three count items
    ("adhipatiyā tīṇi anantare tīṇi samanantare tīṇi,", "adhipatiyā tīṇi, anantare tīṇi, samanantare tīṇi,"),
    # ^7-2-111: «Nadhipati-» for «Naadhipati-»
    ("Nadhipatipaccayā nahetupaccayā", "Naadhipatipaccayā nahetupaccayā"),
    # ^7-2-201: hyphen inside the word
    ("naaññamañña-paccayā", "naaññamaññapaccayā"),
]


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    t = re.sub(r"(?<=\S) (…)", r"\1", t)            # «bāhiraṃ … utu-» / «Naāhārapaccayā …pe…»: no space before …
    t = re.sub(r"(?<![^\s,(–])na (?=[a-zāīū])", "na", t)   # «na aññamañña-» «na anantare» «na jhāne» …: one word
    return t


# ================================================================ distribution tables (extend the sample)
MOD = dict(S.MOD, **{
    "bāhire": S.MOD["bāhiraṃ"],                       # bāhire mahābhūte (plural)
    "āhārasamuṭṭhāne": S.MOD["āhārasamuṭṭhānaṃ"],
    "utusamuṭṭhāne": S.MOD["utusamuṭṭhānaṃ"],
})
ARUPE = "ở cõi không hình sắc"                         # arūpe (pi-6 «ở cõi không hình sắc»)
PRE = dict(S.PRE, **{"arūpe": ARUPE})
SAHAGATA_VU = "có sự hoài nghi đi kèm hay có sự xao động đi kèm"   # vicikicchāsahagata uddhaccasahagata (pi-1)
PANCAVINNANA_SAHAGATA = "có năm loại thức đi kèm"                  # pañcaviññāṇasahagata (pi-1 «năm loại thức»)
X_ADJ = dict(S.X_ADJ, **{
    "vipākābyākate": S.VIPAKA_ABY,
    "kiriyābyākataṃ": S.KIRIYA, "kiriyābyākate": S.KIRIYA,
    "vipākābyākate kiriyābyākate": S.X_ADJ["vipākābyākataṃ kiriyābyākataṃ"],
    "vicikicchāsahagate uddhaccasahagate": SAHAGATA_VU,
    "pañcaviññāṇasahagataṃ": PANCAVINNANA_SAHAGATA,
})
X_NP = dict(S.X_NP)
CETANA = "chủ ý {a}"                                  # kusalā / akusalā / kiriyābyākatā cetanā (pi-2 «Chủ ý bất thiện»)
Y_NP = dict(S.Y_NP, **{
    "vicikicchāsahagato uddhaccasahagato moho": f"sự si mê {SAHAGATA_VU}",   # pi-1 «sự si mê có sự hoài nghi đi kèm»
    "kusalā cetanā": CETANA.format(a=S.CAT["kusala"]),
    "akusalā cetanā": CETANA.format(a=S.CAT["akusala"]),
    "kiriyābyākatā cetanā": CETANA.format(a=S.KIRIYA),
    "rūpajīvitindriyaṃ": "năng lực sống thuộc vật chất",                     # sample SUBJ Rūpajīvitindriyaṃ
})
# elliptic sentences without paṭicca (the commentary reads «vatthuṃ paṭicca … uppajjanti»):
#   [Y] X Xpaccayā  =  «[Y ]tùy thuộc vào X, do điều kiện …»
ELL_X = {"vatthuṃ": S.VATTHU, "khandhe": f"các {S.KHANDHA}"}
ELL_Y = {"khandhā": f"các {S.KHANDHA}", "cittasamuṭṭhānaṃ rūpaṃ": S.CITTASAMUTTHANA,
         "kaṭattārūpaṃ": S.KATATTARUPA, "vatthu": S.VATTHU}
ELL_FRAME = "{y}tùy thuộc vào {x}, {c}"
TINI = "ba trường hợp"                                # «… tīṇi.» after an abbreviated frame (= 2-09)


def x_phrase(text):
    text = text.strip()
    if text.endswith(" ca") and " ca " in text:
        return join_and(x_phrase(p.strip()) for p in text[:-3].split(" ca "))
    for adj in sorted(X_ADJ, key=len, reverse=True):
        if text.startswith(adj + " "):
            return f"{X_NP[text[len(adj) + 1:]]} {X_ADJ[adj]}"
    if text in X_NP:
        return X_NP[text]
    raise ValueError(f"unknown dependency phrase: {text!r}")


def y_phrase(text):
    return join_and(S._np_seq(text, Y_NP))


def dist_sub(item):
    """One piece of a distribution item (between …pe…)."""
    item = item.strip()
    if item in PRE:                                   # «paṭisandhikkhaṇe…pe…»
        return PRE[item]
    m = re.fullmatch(r"(?:(?P<y>.+?) )?(?P<x>vatthuṃ|khandhe) (?P<c>(?:na|no)?\S+paccayā)", item)
    if m and (m["y"] is None or m["y"] in ELL_Y):
        y = ELL_Y[m["y"]] + " " if m["y"] else ""
        return ELL_FRAME.format(y=y, x=ELL_X[m["x"]], c=S.parse_abl(m["c"]))
    pre = ""
    for p in sorted(PRE, key=len, reverse=True):
        if item.startswith(p + " "):
            pre, item = PRE[p] + ", ", item[len(p) + 1:]
            break
    mods = []
    while True:
        mm = re.match(r"(?P<m>\S+?)(?:… | )", item)
        if mm and mm["m"] in MOD:
            mods.append(MOD[mm["m"]])
            item = item[mm.end():]
        else:
            break
    m = re.fullmatch(r"(?P<x>.+?) paṭicca(?P<ell>…)?(?: (?P<y>.+))?", item)
    if m:
        x = x_phrase(m["x"])
        if mods:
            x = x + " " + "… ".join(mods)
        if m["ell"]:
            return pre + S.DIST_ELL.format(x=x)
        if m["y"] is None:                            # «X paṭicca…pe…»
            return pre + S.PATICCA.format(a=x)
        return pre + S.DIST.format(y=y_phrase(m["y"]), x=x)
    x = x_phrase(item)                                # bare accusative «dve khandhe…pe…» (= 2-09)
    if mods:
        x = x + " " + "… ".join(mods)
    return pre + S.PATICCA.format(a=x)


def dist_item(item):
    subs = item.split("…pe…")
    out = "… ".join(dist_sub(s) for s in subs if s.strip())
    return out + "…" if item.rstrip().endswith("…pe…") else out


def distribution(text):
    return "; ".join(", ".join(dist_item(i) for i in g.split(", ")) for g in text.split("; "))


def cond_chain(text):
    """hetupaccayā / anantarapaccayā… samanantarapaccayā / navipākapaccayā… (trailing … kept)"""
    text = text.strip()
    trail = text.endswith("…")
    frags = [f for f in re.split(r"\s*…(?:pe…)?\s*", text) if f.strip()]
    out = "… ".join(", ".join(S.parse_abl(t) for t in f.split()) for f in frags)
    return out + "…" if trail else out


# ================================================================ body sentences
FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) "
                      r"(?P<c>.+?)(?: – (?P<d>.+))?")
FRAG_RE = re.compile(r"(?P<a>\S+(?: \S+)?) dhammaṃ paṭicca(?P<rest>….*)")


def _cats(words, table):
    return S.cats_vi(S._cats_from(words.split(), table))


def split_sents(text):
    out, depth, start = [], 0, 0
    for i, ch in enumerate(text):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch == " " and depth == 0 and i and text[i - 1] in ".)":
            out.append(text[start:i])
            start = i + 1
    out.append(text[start:])
    return out


# ----- notes
SAMKHITTA = "Đã được tóm lược."                       # Saṃkhittaṃ. / Saṅkhitaṃ. (sample saṃkhittā «đã được tóm lược»)
SABBATTHA_EKAM = "ở mọi chỗ đều có một"               # (sabbattha ekaṃ)
YATHA = "(Như {x}, {s}nên được trình bày chi tiết như vậy.)"   # (Yathā X, evaṃ [S] vitthāretabbaṃ / -ā.)
YATHA_THI = "{s} thì như {x}."                        # Nissayapaccayā yathā sahajātamūlakaṃ.
NATTHI_IN = "(Trong {m} không có {c}.)"               # (Āsevanamūlake vipākaṃ natthi.)
PANHA = "câu hỏi"                                     # pañhā


def chain_from(k, neg=False):
    return low(S.CHAIN_FROM.format(c=S.cond_neg_name(k) if neg else S.cond_name(k)))


NOTE_INNER_EXACT = {
    "Saṃkhittaṃ.": SAMKHITTA, "Saṅkhitaṃ.": SAMKHITTA,
    "sabbattha ekaṃ": SABBATTHA_EKAM,
}


def note_inner(t):
    """inside of '( … )' -> Vietnamese inside (no parens)"""
    if t in NOTE_INNER_EXACT:
        return NOTE_INNER_EXACT[t]
    if f"({t})" in EXACT:
        return EXACT[f"({t})"][1:-1]
    if ". " in t:
        return " ".join(note_inner(x) for x in re.split(r"(?<=\.) ", t))
    if t in S.NOTE_EXACT:
        return S.NOTE_EXACT[t][1:-1]
    dot = "." if t.endswith(".") else ""
    core = t[:-1] if dot else t
    m = re.fullmatch(r"(?P<x>\S+?)paccayampi (?P<z>\S+?)paccayampi (?P<y>\S+?)sadisaṃ", core)
    if m:
        return S.SADISA_BOTH.format(x=S._cond_noun(m["x"] + "paccaya"), z=S._cond_noun(m["z"] + "paccaya"),
                                    y=S._cond_noun(m["y"]))[1:-2] + dot
    m = re.fullmatch(r"(?P<x>\S+?) (?P<y>\S+?)sadisaṃ", core)
    if m:
        return S.SADISA.format(x=cap(S._cond_noun(m["x"])), y=S._cond_noun(m["y"]))[1:-2] + dot
    m = re.fullmatch(r"(?P<y>\S+?)sadisaṃ", core)
    if m:
        s = S.SADISA_ONLY.format(y=S._cond_noun(m["y"]))[1:-2]
        return (s if core[0].isupper() else low(s)) + dot
    raise ValueError(f"unknown note: {t!r}")


def note(t):
    """'(…)' or '(…).'"""
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", t)
    if not m:
        raise ValueError(f"not a note: {t!r}")
    return f"({note_inner(m['i'])}){m['d']}"


def body_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return note(s)
    core = s[:-1] if s.endswith(".") else s
    tini = core.endswith("… tīṇi")
    if tini:
        core = core[:-len(" tīṇi")]
    m = FRAME_RE.fullmatch(core)
    if m:
        out = S.FRAME.format(a=_cats(m["a"], S.ACC), b=_cats(m["b"], S.NOM), c=cond_chain(m["c"]))
        if m["d"]:
            out += " – " + distribution(m["d"])
    else:
        m = FRAG_RE.fullmatch(core)
        if m:                                         # «A dhammaṃ paṭicca…pe… …» / «A dhammaṃ paṭicca… tīṇi»
            out = cap(S.PATICCA.format(a=_cats(m["a"], S.ACC)))
            rest = m["rest"]
            if rest.startswith("…pe…"):
                rest = rest[len("…pe…"):]
            else:
                rest = rest[1:]
            rest = rest.strip()
            out += "…" + (" " + distribution(rest) if rest else "")
        else:                                         # a standalone distribution / elliptic sentence
            out = cap(distribution(low(core)))
    if tini:
        return out + " " + TINI + "."
    return out if out.endswith("…") else out + "."


def translate_body_line(text):
    return " ".join(body_sentence(x) for x in split_sents(normalize(text).strip()))


# ================================================================ count lines (Saṅkhyāvāra)
NUM = {"ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "satta", "aṭṭha", "nava"}


def _loc(tok):
    t = low(tok)
    if t in S.COND_LOC:
        return S.COND_LOC[t], False
    for n in ("na", "no"):
        if t.startswith(n) and t[len(n):] in S.COND_LOC:
            return S.COND_LOC[t[len(n):]], True
    return None


def translate_count_line(text):
    toks = re.findall(r"…pe…|…|\([^)]*\)|[,;.]|[^\s,;.…()]+", normalize(text))
    items, i = [], 0
    while i < len(toks):
        t = toks[i]
        if S.ABL_RE.fullmatch(low(t)):
            items.append(("A", S.parse_abl(t)))
        elif _loc(t) and i + 1 < len(toks) and toks[i + 1] in NUM:
            k, neg = _loc(t)
            items.append(("C", S.count_loc(k, toks[i + 1], neg)))
            i += 1
        elif t in ("…pe…", "…"):
            items.append(("E", "…"))
        elif t in ",;.":
            items.append(("P", t))
        elif t.startswith("("):
            items.append(("N", f"({note_inner(t[1:-1])})"))
        else:
            raise ValueError(f"unknown count token {t!r} in {text!r}")
        i += 1
    out, prev = "", None
    for typ, val in items:
        if typ in "AC":
            if prev and prev[0] in "AC":
                if typ == "C" and prev[0] == "C":
                    raise ValueError(f"count items without comma: {text!r}")
                out += ", "
            elif prev and (prev[0] in "EN" or prev[0] == "P"):
                out += " "
            out += val
        elif typ == "E":
            out += "…"
        elif typ == "P":
            if val == "." and prev and prev[0] == "E":
                prev = (typ, val)
                continue
            out += val
        elif typ == "N":
            if prev:
                out += " "
            out += val
        prev = (typ, val)
    return cap(out)


# ================================================================ headings and exact lines
TIKA_FROM = "Bộ ba khởi đầu bằng {c}"                 # *Namaggatikaṃ* (count section heading)


def translate_heading(text):
    m = re.fullmatch(rf"\*(?P<c>(?:na|no)?(?:{S.STEMS_RE}))tikaṃ\*", "*" + low(text[1:]))
    if m:
        return "*" + TIKA_FROM.format(c=S._cond_noun(m["c"] + "paccayo")) + "*"
    return S.translate_heading_text(text)


YATHA_X = {"hetumūlakaṃ": chain_from("hetu"), "ārammaṇamūlakaṃ": chain_from("ārammaṇa"),
           "nahetumūlakaṃ": chain_from("hetu", True), "sahajātamūlakaṃ": chain_from("sahajāta")}
EXACT = {
    "(Ime tevīsatipaccayā sajjhāyantena vitthāretabbā.)":
        f"(Hai mươi ba {S.PACCAYA} này nên được trình bày chi tiết trong khi tụng đọc.)",
    "(Ārammaṇe ṭhitena sabbattha tīṇeva pañhā.)":
        f"(Khi xuất phát từ {S.cond_name('ārammaṇa')}, ở mọi chỗ chỉ có ba {PANHA}.)",
    "(Āsevanamūlake vipākaṃ natthi.)": NATTHI_IN.format(m=chain_from("āsevana"), c=S.cond_name("vipāka")),
    "(Vipākamūlake āsevanaṃ natthi.)": NATTHI_IN.format(m=chain_from("vipāka"), c=S.cond_name("āsevana")),
    "(Ekekaṃ paccayaṃ mūlakaṃ kātūna sajjhāyantena gaṇetabbāti.)":
        f"(Lấy từng {S.PACCAYA} làm điểm khởi đầu của chuỗi, nên đếm trong khi tụng đọc.)",
    "(Anantarapaccayā samanantarapaccayā yathā ārammaṇapaccayā, evaṃ vitthāretabbā.)":
        YATHA.format(x=S.cond_name("ārammaṇa"),
                     s=join_and([S.cond_name("anantara"), S.cond_name("samanantara")]) + " "),
    "(Nissayapaccayā yathā sahajātamūlakaṃ. Upanissayapaccayā yathā ārammaṇamūlakaṃ.)":
        "(" + YATHA_THI.format(s=cap(S.cond_name("nissaya")), x=chain_from("sahajāta")) + " "
        + YATHA_THI.format(s=cap(S.cond_name("upanissaya")), x=chain_from("ārammaṇa")) + ")",
    "(Yāvāsevanā sabbaṃ sadisaṃ, nakamme gaṇite pañca pañhā honti.)":
        f"(Cho đến {S.cond_name('āsevana')}, tất cả đều giống nhau, khi đếm đến "
        f"{S.count_loc('kamma', 'pañca', True).rsplit(' có ', 1)[0]} thì có năm {PANHA}.)",
    "Anulomaṃ.": S.PACCAYA_MODE["Anulomaṃ"] + ".",
    "Paccanīyaṃ.": S.PACCAYA_MODE["Paccanīyaṃ"] + ".",
    "Paccanīyānulomaṃ.": "Chiều nghịch rồi thuận.",
    "Anulomapaccanīyagaṇanā.": "Cách đếm theo chiều thuận rồi nghịch.",
    "Paṭiccavāro.": S.SECTION["Paṭiccavāro"] + ".",
}
EXACT["Paccanīyaṃ"] = EXACT["Paccanīyaṃ."]      # ^7-2-130: full stop missing in the Pāli, rendered as meant
for _k, _v in YATHA_X.items():
    EXACT[f"(Yathā {_k}, evaṃ vitthāretabbaṃ.)"] = YATHA.format(x=_v, s="")


def translate_text(t):
    nt = normalize(t)
    if nt in EXACT:
        return EXACT[nt]
    if nt in S.EXACT_1_00:
        return S.EXACT_1_00[nt]
    if re.fullmatch(r"\S+mūlakaṃ\.|Gaṇanā \S+mūlakā\.", nt):
        return S.translate_heading_text(nt[:-1]) + "."
    if "dhammaṃ paṭicca" in nt:
        return translate_body_line(t)
    return translate_count_line(t)


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + translate_heading(t) + sid
    return translate_text(t) + sid


def build(lines):
    """same line count as the Pāli; blank where the Pāli is blank"""
    return [translate_line(l) if l.strip() else "" for l in lines]


# ================================================================ cross-book asserts (strings new in this part)
CROSS_BOOK = [
    ("sự si mê có sự hoài nghi đi kèm", 1), ("sự si mê có sự xao động đi kèm", 1), ("năm loại thức", 1),
    ("ở cõi không hình sắc", 6), ("Chủ ý bất thiện", 2), ("không có gốc rễ", 1), ("năng lực sống", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"part-A cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    check_cross_book()
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    out_lines = [unicodedata.normalize("NFC", x) for x in build(pali)]
    # the approved preview: byte for byte, and our parser must reproduce it
    prev = S.PREVIEW.read_text(encoding="utf-8")
    prev_lines = prev.rstrip("\n").split("\n")
    n = len(prev_lines)
    diff = [i + 1 for i in range(n) if out_lines[i] != prev_lines[i]]
    assert not diff, f"parser differs from the approved preview on lines {diff[:10]}"
    out_lines[:n] = prev_lines
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    assert text.startswith(prev.rstrip("\n") + "\n")
    probs = S.check_lines(pali, text, "1-01-A")
    for p in probs[:80]:
        print("PROBLEM", p)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments; preview lines kept: {n}")
    print("line checks:", "OK" if not probs else f"{len(probs)} problems")
    sys.exit(1 if probs else 0)


if __name__ == "__main__":
    main()
