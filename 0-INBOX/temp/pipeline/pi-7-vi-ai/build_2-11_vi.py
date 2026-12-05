# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-11-maggarammanattika (Maggārammaṇattikaṃ, whole chapter).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames (sahajāta / paccaya / nissaya / saṃsaṭṭha / sampayutta), notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    1-03/1-05/2-05             the line driver of a later triplet chapter (A + C + B) and its extensions, as they are
What is new here: the three members of the maggārammaṇa triplet (pi-1 matrix ^1-M1-16; a-stem maggārammaṇa /
maggahetuka, i-stem maggādhipati) and the phrases built on them, the member pairs that this triplet allows
(«maggārammaṇo ca maggādhipati ca»: the same aggregates are both), plus the notes this chapter has and the
earlier chapters have not (all in notes-2-11.md).

    python -I -X utf8 -B build_2-11_vi.py           writes AI_translation/vietnamese/…/2-11-maggarammanattika.md
    python -I -X utf8 -B build_2-11_vi.py --debug   prints the lines no rule covers (writes nothing)
Importing writes nothing.
"""
import importlib
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai")
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
M25 = importlib.import_module("build_2-05_vi")     # later-triplet driver stack (1-03 + 1-05 + 2-05 layers)
M3, M5 = M25.M3, M25.M5
C, A, S, B = M3.C, M3.A, M3.S, M3.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "2-11-maggarammanattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU

# ================================================================ the maggārammaṇa triplet (pi-1 matrix ^1-M1-16)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "maggārammaṇa": "lấy con đường làm đối tượng",
    "maggahetuka": "lấy con đường làm gốc rễ",
    "maggādhipati": "lấy con đường làm yếu tố chủ đạo",
}
PI1_MATRIX = [f"({l}) Các hiện tượng {v}." for l, v in zip("abc", MEM.values())]
AR_V, HE_V, AD_V = MEM.values()
AHETUKA = M5.AHETUKA                                      # «không có gốc rễ»
ADHIPATI = "yếu tố chủ đạo {v}"                           # Xādhipati / X adhipati (= 1-03 / 1-05 / 2-05 / 2-10)
CETANA = A.CETANA                                         # «chủ ý {a}»
TAMSAMP_Q = "{s}, {v}"                                    # «các khối gắn liền với nó / chúng, <member>» (1-04 comma)


def F(k):
    """case forms: acc sg, acc + ca, nom sg, nom pl (= acc pl adjective of khandhe for the i-stem), acc pl (a-stem
    khandhe), dat sg, gen/dat pl, gen/dat pl + ca"""
    if k.endswith("i"):                                   # maggādhipati (i-stem)
        return {"acc": k + "ṃ", "acca": k + "ñca", "nom": k, "pl": k[:-1] + "ī", "accpl": k[:-1] + "ī",
                "dat": k + "ssa", "gen": k[:-1] + "īnaṃ", "genca": k[:-1] + "īnañca"}
    st = k[:-1]
    return {"acc": st + "aṃ", "acca": st + "añca", "nom": st + "o", "pl": st + "ā", "accpl": st + "e",
            "dat": st + "assa", "gen": st + "ānaṃ", "genca": st + "ānañca"}


def both(a, b):
    """two members of one group of aggregates: «lấy con đường làm đối tượng và lấy con đường làm yếu tố chủ đạo»"""
    return f"{MEM[a]} và {MEM[b]}"


PAIRS = [("maggārammaṇa", "maggādhipati"), ("maggahetuka", "maggādhipati")]   # the pairs this chapter has

S.CAT.update(MEM)
for _k, _v in MEM.items():
    _f = F(_k)
    S.ACC[_f["acc"]] = _k
    S.ACC[_f["acca"]] = _k
    S.NOM[_f["nom"]] = _k
    A.X_ADJ[_f["acc"]] = _v                               # «một khối lấy con đường làm đối tượng»
    A.X_ADJ[_f["accpl"]] = _v                             # «maggārammaṇe / maggādhipatī khandhe» «các khối …»
    A.X_ADJ[f"ahetukaṃ {_f['acc']}"] = f"{AHETUKA}, {_v}"     # = 1-03 / 2-05 / 2-10 «không có gốc rễ, …»
    A.Y_NP[f"{_f['pl']} khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"{_f['pl']} tayo khandhā"] = f"ba {K} {_v}"
    A.Y_NP[f"{_f['pl']} cetanā"] = CETANA.format(a=_v)
    A.Y_NP[f"{_f['nom']} cetanā"] = CETANA.format(a=_v)   # «maggādhipati cetanā» (sg)
    A.Y_NP[f"{_k[:-1]}ādhipati" if not _k.endswith("i") else f"{_k} adhipati"] = ADHIPATI.format(v=_v)
    A.Y_NP[f"{_f['nom']} adhipati"] = ADHIPATI.format(v=_v)   # «maggahetuko adhipati» (two words)
A.Y_NP["maggahetukādhipati"] = ADHIPATI.format(v=HE_V)    # one word (^7-17-10 (1))
for _a, _b in PAIRS:
    _fa, _fb, _ab = F(_a), F(_b), both(_a, _b)
    A.X_ADJ[f"{_fa['acca']} {_fb['acca']}"] = _ab         # «… ekaṃ khandhaṃ» «một khối … và …»
    A.X_ADJ[f"{_fa['accpl']} ca {_fb['accpl']} ca"] = _ab   # «… khandhe» «các khối … và …»
    A.Y_NP[f"{_fa['pl']} ca {_fb['pl']} ca tayo khandhā"] = f"ba {K} {_ab}"
    A.Y_NP[f"{_fa['pl']} ca {_fb['nom']} ca cetanā"] = CETANA.format(a=_ab)
    A.Y_NP[f"{_fa['nom']} ca {_fb['nom']} ca cetanā"] = CETANA.format(a=_ab)
    A.Y_NP[f"{_fa['nom']} ca {_fb['nom']} ca adhipati"] = ADHIPATI.format(v=_ab)

# numbers of these counts
for _n in ("ekavīsa", "sattarasa"):
    A.NUM.add(_n)
S.NUMW.setdefault("ekavīsa", "hai mươi mốt")             # coordinator rules (5-06 ekavīsa «hai mươi mốt»)
assert S.NUMW["ekavīsa"] == "hai mươi mốt" and S.NUMW["sattarasa"] == "mười bảy"
B.NUM.update({n: S.NUMW[n] for n in ("sattarasa", "ekavīsa")})

# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("maggāhetukānañca", "maggahetukānañca"),             # ^7-17-33 (5) «maggā-» for «magga-»
]
_normalize_prev = M3.normalize


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _normalize_prev(t)


M3.normalize = normalize

# ================================================================ family B extensions (Pañhāvāro)
for _k, _v in MEM.items():
    _f = F(_k)
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_f['nom']} dhammo", noun, True)
    B.dat(f"{_f['dat']} dhammassa", noun)
    B.nom(f"{_f['pl']} hetū", f"các gốc rễ {_v}")
    B.nom(f"{_f['pl']} khandhā", f"các {K} {_v}")
    B.nom(f"{_k[:-1]}ādhipati" if not _k.endswith("i") else f"{_k} adhipati", ADHIPATI.format(v=_v), True)
    B.nom(f"purimā purimā {_f['pl']} khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_f['gen']} khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.dat(f"{_f['gen']} khandhānaṃ", f"các {K} {_v}")
    B.SAMANGI_C[_k] = _v
for _a, _b in PAIRS:
    _fa, _fb, _ab = F(_a), F(_b), both(_a, _b)
    B.nom(f"{_fa['nom']} ca {_fb['nom']} ca dhammā", S.cats_vi([_a, _b]))
    B.dat(f"{_fa['dat']} ca {_fb['dat']} ca dhammassa", S.cats_vi([_a, _b]))
    B.dat(f"{_fa['dat']} ca {_fb['dat']} ca", S.cats_vi([_a, _b]))    # ^7-17-33 (4) «dhammassa» left out
    B.nom(f"{_fa['pl']} ca {_fb['pl']} ca adhipati", ADHIPATI.format(v=_ab), True)
    B.nom(f"{_fa['pl']} ca {_fb['pl']} ca khandhā", f"các {K} {_ab}")
    B.nom(f"purimā purimā {_fa['pl']} ca {_fb['pl']} ca khandhā", f"các {K} {_ab} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_fa['genca']} {_fb['genca']} khandhānaṃ", f"các {K} {_ab} sau, sau nữa")
    B.dat(f"{_fa['genca']} {_fb['genca']} khandhānaṃ", f"các {K} {_ab}")
    B.SAMANGI_C[_a + _b] = _ab                            # «maggahetukamaggādhipaticittasamaṅgissa»
PACCAVEKKHANA = "sự quán xét"                             # paccavekkhaṇā (2-08 «sự quán xét về {x}»; B «quán xét»)
B.nom("paccavekkhaṇā", PACCAVEKKHANA, True)
B.dat("paccavekkhaṇāya", PACCAVEKKHANA)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)

# «sampayuttakānaṃ <member> khandhānaṃ»: B's DYN «các khối gắn liền với nó / chúng» plus the member after a comma
SAMP_Q = {}
for _k, _v in MEM.items():
    SAMP_Q[f"sampayuttakānaṃ {F(_k)['gen']} khandhānaṃ"] = _v
for _a, _b in PAIRS:
    SAMP_Q[f"sampayuttakānaṃ {F(_a)['genca']} {F(_b)['genca']} khandhānaṃ"] = both(_a, _b)
SAMP_Q_RE = re.compile("|".join(re.escape(k) for k in sorted(SAMP_Q, key=len, reverse=True)))
SAMP_OUT_RE = re.compile(re.escape(f"các {K} gắn liền với ") + r"(?:nó|chúng)")
_gives_prev = B.gives


def gives(text):
    quals = []

    def keep(m):
        quals.append(SAMP_Q.get(m.group(0)))
        return "sampayuttakānaṃ khandhānaṃ"

    marked = re.sub(r"sampayuttakānaṃ (?:\S+ )*?khandhānaṃ",
                    lambda m: keep(m) if (m.group(0) in SAMP_Q or m.group(0) == "sampayuttakānaṃ khandhānaṃ")
                    else m.group(0), text)
    out = _gives_prev(marked)
    if not any(quals):
        return out
    it = iter(quals)
    res = SAMP_OUT_RE.sub(lambda m: (lambda q: TAMSAMP_Q.format(s=m.group(0), v=q) if q else m.group(0))(next(it)),
                          out)
    return res


B.gives = gives

# ================================================================ notes new in this chapter
PANHA = A.PANHA                                           # «câu hỏi»
KATABBA = C.KATABBA                                       # «nên được làm»
PARIPUNNA = C.PARIPUNNA                                   # «đầy đủ»
CASES = C.CASES                                           # «{n} trường hợp»
GHATANA_ORD = "ở kết hợp thứ {o}"                         # paṭhama- / dutiyaghaṭane (2-01 «Ở kết hợp thứ nhất»)
NIYAMETABBA = "nên được xác định là {x}"                  # Xnti niyāmetabbaṃ (2-01 «nên được xác định là …»)
ARUPA = "cõi không hình sắc"                              # arūpaṃ (A ARUPE «ở cõi không hình sắc», 2-02)
assert A.ARUPE.endswith(ARUPA)
VARA_N = {w: low(S.SECTION[w]) for w in C.VARA}
FIVE = ("Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro")
FIVE_VI = join_and([VARA_N[v] for v in FIVE])            # = 1-05 / 2-02 / 2-08 heading
NOTE_11 = {   # inner text of «( … )» -> Vietnamese inner text
    "paripuṇṇā dvepi": f"cả hai đều {PARIPUNNA}",
    "pañca pañhā": f"năm {PANHA}",
    "paṭhamaghaṭane tīṇi": f"{GHATANA_ORD.format(o='nhất')} có {CASES.format(n=S.NUMW['tīṇi'])}",
    "dutiyaghaṭane tīṇi pañhā": f"{GHATANA_ORD.format(o='hai')} có ba {PANHA}",
    "paripuṇṇaṃ, arūpanti niyāmetabbaṃ": f"{PARIPUNNA}, {NIYAMETABBA.format(x=ARUPA)}",
    "iminā kāraṇena sattarasa pañhā kātabbā": f"theo cách này, mười bảy {PANHA} {KATABBA}",   # 2-02 IMINA
    "tīsupi sattarasa pañhā kātabbā": f"ở cả ba, mười bảy {PANHA} {KATABBA}",
    "anantarasadisaṃ. Nava pañhā kātabbā, āvajjanā na kātabbā":
        f"giống như {S.cond_name('anantara')}. Chín {PANHA} {KATABBA}, {B.AVAJJANA} không {KATABBA}",
    "nānākkhaṇikā natthi, sattarasa pañhā kātabbā":
        f"không có loại {B.LABELS['nānākkhaṇikā']}, mười bảy {PANHA} {KATABBA}",
    "ime satta paccayā sattarasa pañhā hetusadisā":
        f"bảy {S.PACCAYA} này, mười bảy {PANHA}, giống như {S.cond_name('hetu')}",
    "anantarasadisā": f"giống như {S.cond_name('anantara')}",
    "anantarasadisaṃ": f"giống như {S.cond_name('anantara')}",
    "sattarasa pañhā": f"mười bảy {PANHA}",
    "Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadiso.":
        "Cả " + ", ".join(VARA_N[v] for v in FIVE[:-1]) + f" và {VARA_N['Sampayuttavāro']} đều giống như "
        f"{VARA_N['Paṭiccavāro']}.",                       # = 2-02 / 2-08 (… paṭiccavārasadisā / -sadiso)
    ("naārammaṇe gahite pakatārammaṇampi upanissayārammaṇampi dvepi chijjanti"):
        (f"khi lấy {C.case_loc('naārammaṇe')}, "
         f"cả đối tượng tự nhiên lẫn đối tượng nương tựa mạnh mẽ, cả hai đều bị cắt bỏ"),
}
_note_inner_prev = A.note_inner


def note_inner(t):
    if t.strip() in NOTE_11:
        return NOTE_11[t.strip()]
    return _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    if t[1:-1].strip() in NOTE_11:
        return "(" + NOTE_11[t[1:-1].strip()] + ")"
    return _note_b_prev(t)


B.note_b = note_b

# ================================================================ headings and exact lines
TIKA_HEAD = S.translate_heading_text("Maggārammaṇattikaṃ")
M3.HEAD_03["Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro"] = cap(FIVE_VI)   # = 2-08
M3.EXACT_03.update({
    "Maggārammaṇattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
    "Paccayānulomaṃ.": S.PACCAYA_MODE["Paccayānulomaṃ"] + ".",   # ^7-17-26 as written (Paccanīyānulomaṃ expected)
})


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-11 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    debug = "--debug" in sys.argv
    pali = unicodedata.normalize("NFC", PALI.read_text(encoding="utf-8")).split("\n")
    out_lines, errs = build(pali, debug)
    if debug:
        for i, e in errs:
            print(i, e)
        print(len(errs), "errors")
        if "--show" in sys.argv:
            for i, (p, v) in enumerate(zip(pali, out_lines), 1):
                if p.strip():
                    print(f"{i} PI: {p}\n{i} VI: {v}")
        return
    S.check_cross_book()
    A.check_cross_book()
    C.check_cross_book()
    B.check_cross_book_b()
    M5.check_cross_book()
    M25.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = M5.check_model(pali, out_lines)
    probs = S.check_lines(pali, text, "2-11")
    for p in probs[:80]:
        print("PROBLEM", p)
    if probs or diff:
        sys.exit(1)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {OUT.name}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
