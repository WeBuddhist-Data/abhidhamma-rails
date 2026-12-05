# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot, chapter 2-17-sanidassanasappatighattika (Sanidassanasappaṭighattikaṃ, whole chapter;
the last chapter of the Tika part: it closes with «Dhammānulome tikapaṭṭhānaṃ niṭṭhitaṃ. Dutiyo bhāgo niṭṭhito.»).

Every repeated frame comes from the frame setters (imported, extended in memory only; no other file is edited):
    family A  build_1-01A_vi   Paṭiccavāra frames, distribution phrases, Saṅkhyāvāra count lines, notes
    family C  build_1-01C_vi   vāra frames, notes
    family B  build_1-01B_vi   Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», LEX, prose clauses
    2-14      build_2-14_vi    the last finished triplet chapter (on 2-08's stack: 1-03 driver, 1-05 / 2-03 layers)
What is new here: the sanidassana triplet members (pi-1 matrix ^1-M1-22), the kinds of matter this triplet sorts
(«thuộc loại …», = 1-04 KAYA), the matter words of pi-1's Rūpakaṇḍa (yếu tố nước, năng lực nữ tính …) and the
phrases and notes this chapter has and the models have not (all in notes-2-17.md).

    python -I -X utf8 -B build_2-17_vi.py           writes AI_translation/vietnamese/…/2-17-sanidassanasappatighattika.md
    python -I -X utf8 -B build_2-17_vi.py --debug   prints the lines no rule covers (writes nothing)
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
M214 = importlib.import_module("build_2-14_vi")    # last finished triplet chapter (on 2-08's stack)
M28 = M214.M28
M3, M5, M23 = M28.M3, M28.M5, M28.M23
C, A, S, B = M3.C, M3.A, M3.S, M3.B
cap, low, join_and = S.cap, S.low, S.join_and

NAME = "2-17-sanidassanasappatighattika.md"
PALI = S.PALI_DIR / NAME
OUT = S.OUT_DIR / NAME
K, MB, VAT = S.KHANDHA, S.MAHABHUTA, S.VATTHU
MODELS = M214.MODELS + ["2-11-maggarammanattika.md", "2-12-uppannattika.md", "2-13-atitattika.md",
                        "2-14-atitarammanattika.md"]

# ================================================================ the sanidassana triplet (pi-1 matrix ^1-M1-22)
MEM = {   # category key -> pi-1 matrix wording after «Các hiện tượng »
    "sanidassanasappaṭigha": "thấy được và có tính va chạm",
    "anidassanasappaṭigha": "không thấy được nhưng có tính va chạm",
    "anidassanaappaṭigha": "không thấy được và không có tính va chạm",
}
KEYS = list(MEM)
PI1_MATRIX = [f"({l}) Các hiện tượng {v}" for l, v in zip("abc", MEM.values())]
STEM = {k: k[:-1] for k in MEM}
SA, AS, AA = KEYS
LOAI = "loại {m}"                                         # a kind of matter (= 1-04 LOAI; 1-04 is not imported:
KIND = "{x} thuộc {l}"                                    #   it re-hooks the shared tables) «X thuộc loại …» (= 1-04 KAYA)
_SRC_1_04 = (HERE / "build_1-04_vi.py").read_text(encoding="utf-8")
assert 'LOAI = "loại {m}"' in _SRC_1_04 and 'KAYA = "thân thuộc {l}"' in _SRC_1_04
AHETUKA = M28.AHETUKA                                     # «không có gốc rễ»
VIPAKA_AND = M28.VIPAKA_AND                               # «là quả của nghiệp và {c}»


def loai(keys):
    return join_and(LOAI.format(m=MEM[k]) for k in keys)


def kind(x, keys):
    return KIND.format(x=x, l=loai(keys))


S.CAT.update(MEM)
for _k, _st in STEM.items():
    _v = MEM[_k]
    S.ACC[_st + "aṃ"] = _k
    S.ACC[_st + "añca"] = _k
    S.NOM[_st + "o"] = _k
    A.X_ADJ[_st + "aṃ"] = _v
    A.X_ADJ[_st + "e"] = _v
    A.X_ADJ[f"ahetukaṃ {_st}aṃ"] = f"{AHETUKA}, {_v}"
    A.X_ADJ[f"ahetuke {_st}e"] = f"{AHETUKA}, {_v}"
    A.Y_NP[f"{_st}ā khandhā"] = f"các {K} {_v}"
    A.Y_NP[f"{_st}ā cetanā"] = A.CETANA.format(a=_v)
    C.BARE_ADJ[_st + "aṃ"] = S.CAT_NOUN.format(a=_v)

# ================================================================ matter words (pi-1 Rūpakaṇḍa / matrix)
APO = "yếu tố nước"                                       # āpodhātu (pi-1 ^1-M? «yếu tố nước»)
ITTHI = "năng lực nữ tính"                                # itthindriya (pi-1)
PURISA = "năng lực nam tính"                              # purisindriya (pi-1)
JIVITA = "năng lực sống"                                  # jīvitindriya (pi-1)
KABALI = B.LEX["kabaḷīkāro āhāro"][1]                     # «thức ăn trong vai trò dưỡng chất» (pi-1)
INDRIYA_BARE = "năng lực"                                 # «indriyaṃ…pe…» (cut short; core indriya)
AY = {_oay: S.AYATANA.format(s=_ow) for _s, _ay, _ind, _w, _oay, _ow in B.SENSES}
AY.update({_ay: S.AYATANA.format(s=_w) for _s, _ay, _ind, _w, _oay, _ow in B.SENSES})
RUPA_NOM = {   # what arises (nominative), matter words of this chapter
    "āpodhātu": APO, "itthindriyaṃ": ITTHI, "purisindriyaṃ": PURISA, "indriyaṃ": INDRIYA_BARE,
    "kabaḷīkāro āhāro": KABALI,
}
RUPA_NOM.update(AY)
for _w, _wv in RUPA_NOM.items():
    A.Y_NP.setdefault(_w, _wv)
A.Y_NP["āpodhātu ca"] = APO
A.X_NP["āpodhātuṃ"] = APO
A.X_NP["phoṭṭhabbāyatanaṃ"] = AY["phoṭṭhabbāyatanaṃ"]

# ----- matter qualified by triplet members: «<members> cittasamuṭṭhānaṃ rūpaṃ kaṭattārūpaṃ upādārūpaṃ»
#       = «vật chất do tâm sinh ra, vật chất do nghiệp đã tạo sinh ra và vật chất phái sinh thuộc loại …»
RUPA_RUNS = {   # Pāli run (nominative) -> sample nouns (joined by join_and, = the unqualified sample run)
    "cittasamuṭṭhānaṃ rūpaṃ kaṭattārūpaṃ upādārūpaṃ": [S.CITTASAMUTTHANA, S.KATATTARUPA, S.UPADARUPA],
    "cittasamuṭṭhānaṃ rūpaṃ kaṭattārūpaṃ": [S.CITTASAMUTTHANA, S.KATATTARUPA],
    "cittasamuṭṭhānaṃ rūpaṃ upādārūpaṃ": [S.CITTASAMUTTHANA, S.UPADARUPA],
    "kaṭattārūpaṃ upādārūpaṃ": [S.KATATTARUPA, S.UPADARUPA],
    "cittasamuṭṭhānaṃ rūpaṃ": [S.CITTASAMUTTHANA], "cittasamuṭṭhānañca rūpaṃ": [S.CITTASAMUTTHANA],
    "kaṭattārūpaṃ": [S.KATATTARUPA], "kaṭattā ca rūpaṃ": [S.KATATTARUPA], "upādārūpaṃ": [S.UPADARUPA],
}
assert A.y_phrase("cittasamuṭṭhānaṃ rūpaṃ kaṭattārūpaṃ upādārūpaṃ") == join_and(
    RUPA_RUNS["cittasamuṭṭhānaṃ rūpaṃ kaṭattārūpaṃ upādārūpaṃ"])
MEMBER_SETS = [[k] for k in KEYS] + [[a, b] for i, a in enumerate(KEYS) for b in KEYS[i + 1:]] + [KEYS]


def adj_forms(keys):
    """the Pāli spellings of the members before a matter noun: «Xaṃ», «Xañca» (one), «Xañca Yañca [Zañca]»"""
    if len(keys) == 1:
        return [STEM[keys[0]] + "aṃ", STEM[keys[0]] + "añca"]
    return [" ".join(STEM[k] + "añca" for k in keys)]


for _ks in MEMBER_SETS:
    for _adj in adj_forms(_ks):
        for _run, _nouns in RUPA_RUNS.items():
            A.Y_NP[f"{_adj} {_run}"] = kind(join_and(_nouns), _ks)
for _k, _st in STEM.items():
    A.Y_NP[f"{_st}ā mahābhūtā"] = f"các {MB} {MEM[_k]}"     # «āpodhātuṃ paṭicca anidassanasappaṭighā mahābhūtā»
_x_phrase_prev = A.x_phrase


def x_phrase(text):
    """+ «X ca āpodhātuñca» / «Xñca āpodhātuñca» (what is depended on: X and the water element)"""
    t = text.strip()
    if t.endswith("āpodhātuñca") and t != "āpodhātuñca":
        head = t[:-len("āpodhātuñca")].strip()
        if head.endswith(" ca"):
            head = head[:-3]
        elif head.endswith("ñca"):
            head = head[:-3] + "ṃ"
        return join_and([_x_phrase_prev(head), APO])
    return _x_phrase_prev(t)


A.x_phrase = x_phrase
_dist_sub_prev = A.dist_sub
MODS_LEAD = re.compile(r"(?P<m>(?:\S+… )*\S+)…(?P<r> .+)?")


def dist_sub(item):
    """keep the «…» the Pāli has after the last of the leading modifiers («utusamuṭṭhānaṃ… anidassana… ekaṃ
    mahābhūtaṃ paṭicca …» ^7-23-23 / -24; «utusamuṭṭhānaṃ…,» ^7-23-25): the modifiers stand after the noun in
    Vietnamese, so the «…» goes after the last modifier"""
    out = _dist_sub_prev(item)
    m = MODS_LEAD.fullmatch(item.strip())
    if m and all(w in A.MOD for w in m["m"].split("… ")):
        mods_vi = "… ".join(A.MOD[w] for w in m["m"].split("… "))
        if mods_vi in out and mods_vi + "…" not in out:
            out = out.replace(mods_vi, mods_vi + "…", 1)
    return out


_dist_item_prev = A.dist_item


def dist_item(item):
    """two ellipses that meet once the modifiers stand after the noun are written once (= 2-14 rule; ^7-23-24)"""
    return _dist_item_prev(item).replace("……", "…")


A.dist_item = dist_item


A.dist_sub = dist_sub
RLIST_TOK = re.compile(r"…pe… ?|, | ")
RLIST_X = re.compile(r"(?P<x>phoṭṭhabbāyatanaṃ|āpodhātuṃ|phoṭṭhabbāyatanañca āpodhātuñca) paṭicca (?P<y>.+)")


def rupa_list(y):
    """«cakkhāyatanaṃ…pe… rasāyatanaṃ, āpodhātu, itthindriyaṃ…pe… kabaḷīkāro āhāro[…pe…]» (matter that arises)"""
    out, rest = [], y.strip()
    keys = sorted(RUPA_NOM, key=len, reverse=True)
    while rest:
        for k in keys:
            if rest.startswith(k) and (len(rest) == len(k) or rest[len(k)] in " ,…"):
                out.append(RUPA_NOM[k])
                rest = rest[len(k):]
                break
        else:
            raise ValueError(f"matter list: {rest!r}")
        m = RLIST_TOK.match(rest)
        if m:
            sep = m.group(0)
            out.append("… " if sep.startswith("…") else ", ")   # « » between two items: comma missing (^7-23-2)
            rest = rest[m.end():]
    s = "".join(out)
    return s.rstrip() if s.endswith("… ") else s


_distribution_prev = A.distribution


def distribution(text):
    """+ «Phoṭṭhabbāyatanaṃ / Āpodhātuṃ paṭicca <list of matter>» (the list is not a run of distribution items)"""
    m = RLIST_X.fullmatch(text.strip())
    if m:
        try:
            y = rupa_list(m["y"])
        except ValueError:
            # «… rasāyatanaṃ… bāhiraṃ… <item>» (^7-23-23): the list, then «…», then a new distribution item
            parts = m["y"].split("… ")
            for j in range(len(parts) - 1, 0, -1):
                try:
                    left = rupa_list("… ".join(parts[:j]).replace("…pe… ", "…pe… "))
                    right = _distribution_prev("… ".join(parts[j:]))
                except (ValueError, KeyError):
                    continue
                return S.DIST.format(y=left, x=A.x_phrase(m["x"])) + "… " + right
            return _distribution_prev(text)
        if y.endswith("…"):                               # «… rasāyatanaṃ…pe….»: the ellipsis stays after the list
            return y + " " + S.PATICCA.format(a=A.x_phrase(m["x"]))
        return S.DIST.format(y=y, x=A.x_phrase(m["x"]))
    return _distribution_prev(text)


A.distribution = distribution

# ================================================================ number words new in this chapter
NUMS = {"ekavīsa": "hai mươi mốt", "pañcavīsa": "hai mươi lăm", "bāvīsa": "hai mươi hai", "dvāvīsa": "hai mươi hai",
        "catuvīsa": "hai mươi bốn", "tevīsa": "hai mươi ba", "dvādasa": "mười hai"}
for _n, _v in NUMS.items():
    assert S.NUMW.setdefault(_n, _v) == _v
    assert B.NUM.setdefault(_n, _v) == _v
A.NUM.update(NUMS)


# ================================================================ slips (rendered as meant; listed in the notes)
SLIPS = [
    ("kaṭatārūpaṃ", "kaṭattārūpaṃ"),                                    # ^7-23-3 (5) spelling
    ("upanissāya dānaṃ deti sīlaṃ samādiyati.", "upanissāya dānaṃ deti, sīlaṃ samādiyati."),   # ^7-23-37 comma
    ("samāpattiṃ uppādeti pāṇaṃ hanati", "samāpattiṃ uppādeti, pāṇaṃ hanati"),               # ^7-23-37 comma
    ("āhārasamuṭṭhānaṃ…, utusamuṭṭhānaṃ… asaññasattānaṃ anidassana",
     "āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… asaññasattānaṃ anidassana"),                         # ^7-23-20 stray comma
]
_normalize_prev = M3.normalize


def normalize(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _normalize_prev(t)


M3.normalize = normalize
_translate_vara_prev = M3.translate_vara


def translate_vara(t, name):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return _translate_vara_prev(t, name)


M3.translate_vara = translate_vara
# ^7-23-23: chains, two dashes, distributions and notes in one line (each piece by the family A / C frames)
LINE_23 = re.compile(r"(?P<c1>Naupanissayapaccayā… .+? nakammapaccayā) – (?P<d1>.+?)\. (?P<d2>Anidassana.+?) "
                     r"(?P<n1>\([^()]+\)), (?P<c2>navipākapaccayā) (?P<n2>\([^()]+\)), (?P<c3>naāhārapaccayā) – "
                     r"(?P<d3>.+?) (?P<n3>\([^()]+\))\.")
_translate_vara_23 = M3.translate_vara


def translate_vara_23(t, name):
    m = LINE_23.fullmatch(normalize(t).strip())
    if not m:
        out = _translate_vara_23(t, name).replace("……", "…")      # two ellipses that meet: once (= 2-14)
        # ^7-23-25 «… Moho natthi). Nasampayuttapaccayā…»: a new sentence after «).», capital as in the Pāli
        return re.sub(r"(?<=\)\. )(\w)", lambda x: x.group(1).upper(), out) if "). Na" in t else out
    d3 = A.distribution(m["d3"])
    return (f"{cap(A.cond_chain(low(m['c1'])))} – {A.distribution(m['d1'])}. {cap(A.distribution(low(m['d2'])))} "
            f"{A.note(m['n1'])}, {A.cond_chain(m['c2'])} {A.note(m['n2'])}, {A.cond_chain(m['c3'])} – {d3} "
            f"{A.note(m['n3'])}.")


M3.translate_vara = translate_vara_23

# ================================================================ family B extensions (Pañhāvāro)
COMBO = "{a}, {m}"                                        # «là quả của nghiệp, <member>» (coordinator, from 1-05:
VIPAKA_W = "là quả của nghiệp"                            #  comma where the member has «và»; = 1-04 COMBO)
KAYA = "thân thuộc {l}"                                   # Xssa kāyassa (= 1-04 KAYA)
KAYA_P = "thân này đã sinh ra trước, thuộc {l}"           # purejātassa imassa Xssa kāyassa (= 1-04 KAYA_P)
KAYA_I = "thân này thuộc {l}"                             # imassa Xssa kāyassa (B «imassa kāyassa» «thân này»)
assert B.LEX["imassa kāyassa"][1] == "thân này" and 'KAYA_P = "thân này đã sinh ra trước, thuộc {l}"' in _SRC_1_04
RUPA_DAT = {   # dative matter runs -> nouns (B: «cho a, cho b và cho c»)
    "cittasamuṭṭhānānaṃ rūpānaṃ kaṭattārūpānaṃ upādārūpānaṃ": [S.CITTASAMUTTHANA, S.KATATTARUPA, S.UPADARUPA],
    "kaṭattārūpānaṃ upādārūpānaṃ": [S.KATATTARUPA, S.UPADARUPA],
    "cittasamuṭṭhānānaṃ rūpānaṃ": [S.CITTASAMUTTHANA], "cittasamuṭṭhānānañca rūpānaṃ": [S.CITTASAMUTTHANA],
    "kaṭattārūpānaṃ": [S.KATATTARUPA], "upādārūpānaṃ": [S.UPADARUPA],
}


def cho_run(nouns, keys):
    """a qualified dative run: the qualifier closes the run («cho a, cho b và cho c thuộc loại …»); returned without
    the first «cho» (B's CHO adds it)"""
    s = nouns[0] if len(nouns) == 1 else (", ".join(nouns[:-1]).replace(", ", ", cho ") + " và cho " + nouns[-1])
    if len(nouns) > 1:
        s = nouns[0] + "".join((", cho " if i < len(nouns) - 1 else " và cho ") + n
                               for i, n in enumerate(nouns[1:], 1))
    return kind(s, keys)


def nomf(k):
    return STEM[k] + "o"


def datf(k):
    return STEM[k] + "assa"


for _k, _st in STEM.items():
    _v = MEM[_k]
    noun = S.CAT_NOUN.format(a=_v)
    B.nom(f"{_st}o dhammo", noun, True)
    B.dat(f"{_st}assa dhammassa", noun)
    B.nom(f"{_st}ā hetū", f"các gốc rễ {_v}")
    B.nom(f"{_st}o eko khandho", f"một {K} {_v}", True)
    B.nom(f"vipāko {_st}o eko khandho", f"một {K} {COMBO.format(a=VIPAKA_W, m=_v)}", True)
    B.nom(f"{_st}ā khandhā", f"các {K} {_v}")
    B.nom(f"vipākā {_st}ā khandhā", f"các {K} {COMBO.format(a=VIPAKA_W, m=_v)}")
    B.nom(f"pacchājātā {_st}ā khandhā", f"các {K} {_v} sinh ra sau")
    B.nom(f"{_st}ā khandhā ca mahābhūtā ca", f"các {K} {_v} và các {MB}")
    B.nom(f"{_st}ādhipati", f"yếu tố chủ đạo {_v}", True)
    B.nom(f"{_st}ā cetanā", A.CETANA.format(a=_v), True)
    B.nom(f"{_st}ā āhārā", f"các dưỡng chất {_v}")
    B.nom(f"{_st}ā indriyā", f"các năng lực {_v}")
    B.nom(f"purimā purimā {_st}ā khandhā", f"các {K} {_v} trước, trước nữa")
    B.dat(f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ khandhānaṃ", f"các {K} {_v} sau, sau nữa")
    B.dat(f"{_st}ānaṃ khandhānaṃ", f"các {K} {_v}")
    B.nom(f"{_st}aṃ ekaṃ mahābhūtaṃ", f"một {MB} {_v}", True)
    B.nom(f"{_st}ā mahābhūtā", f"các {MB} {_v}")
    B.dat(f"{_st}assa kāyassa", KAYA.format(l=loai([_k])))
    B.dat(f"imassa {_st}assa kāyassa", KAYA_I.format(l=loai([_k])))
    B.dat(f"purejātassa imassa {_st}assa kāyassa", KAYA_P.format(l=loai([_k])))
    B.ACC[f"{_st}e khandhe"] = f"các {K} {_v}"
    B.SAMANGI_C[_k] = _v
    for _run, _nouns in RUPA_DAT.items():
        for _form in (f"{_st}ānaṃ", f"{_st}ānañca"):
            B.dat(f"{_form} {_run}", cho_run(_nouns, [_k]))
for _a in KEYS:
    for _b in KEYS:
        if _a != _b:
            B.nom(f"{nomf(_a)} ca {nomf(_b)} ca dhammā", S.cats_vi([_a, _b]))
            B.dat(f"{datf(_a)} ca {datf(_b)} ca dhammassa", S.cats_vi([_a, _b]))
B.nom(" ca ".join(nomf(k) for k in KEYS) + " ca dhammā", S.cats_vi(KEYS))
B.dat(" ca ".join(datf(k) for k in KEYS) + " ca dhammassa", S.cats_vi(KEYS))
# matter words in the pañhā frame
B.nom("āpodhātu", APO, True)
B.dat("itthindriyassa", ITTHI)
B.dat("kabaḷīkārāhārassa ca", KABALI)
B.nom("utusamuṭṭhānā mahābhūtā", f"các {MB} {S.MOD['utusamuṭṭhānaṃ']}")
_MODS3 = ("bāhiraṃ", "āhārasamuṭṭhānaṃ", "utusamuṭṭhānaṃ")
_MODS3_VI = "… ".join(S.MOD[_m] for _m in _MODS3)
B.nom("… ".join(_MODS3) + " ekaṃ mahābhūtaṃ", f"một {MB} {_MODS3_VI}", True)        # = 1-04 (noun, then modifiers)
B.nom("… ".join(_MODS3) + "… ekaṃ mahābhūtaṃ", f"một {MB} {_MODS3_VI}…", True)      # ^7-23-51 «utusamuṭṭhānaṃ… ekaṃ»
B.nom("… ".join(_MODS3) + "… asaññasattānaṃ āpodhātu", f"{APO} {_MODS3_VI}… {S.MOD['asaññasattānaṃ']}", True)
for _k, _st in STEM.items():
    B.nom(f"asaññasattānaṃ {_st}aṃ ekaṃ mahābhūtaṃ", f"một {MB} {MEM[_k]} {S.MOD['asaññasattānaṃ']}", True)
for _s, _ay, _ind, _w, _oay, _ow in B.SENSES:
    B.dat(_ay[:-1] + "ssa", AY[_ay])                                   # cakkhāyatanassa …
    B.dat(_oay[:-1] + "ssa", AY[_oay])
    B.nom(f"{_ay[:-1]}ñca vatthu ca", f"{AY[_ay]} và {VAT}", True)
    B.nom(f"{_oay[:-1]}ñca vatthu ca", f"{AY[_oay]} và {VAT}", True)
B.nom("rūpāyatanañca cakkhāyatanañca", f"{AY['rūpāyatanaṃ']} và {AY['cakkhāyatanaṃ']}", True)
B.nom("rūpāyatanañca cakkhāyatanañca cakkhuviññāṇañca",
      join_and([AY["rūpāyatanaṃ"], AY["cakkhāyatanaṃ"], B.VINNANA.format(s="mắt")]), True)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)


# ----- prose material: the objects of the object / predominance / prenascence conditions
ACC_RUPA = {"itthindriyaṃ": ITTHI, "purisindriyaṃ": PURISA, "jīvitindriyaṃ": JIVITA, "āpodhātuṃ": APO,
            "kabaḷīkāraṃ āhāraṃ": KABALI, "rūpaṃ": "hình sắc"}       # rūpaṃ (object) = B CLAUSE «thấy hình sắc»
for _w, _wv in ACC_RUPA.items():
    B.ACC.setdefault(_w, _wv)
assert B.CLAUSE["dibbena cakkhunā rūpaṃ passati"].startswith("thấy " + B.ACC["rūpaṃ"])
# the «sampadā» series (= 2-13, finished; copied, as 2-13 is not on this stack: its strings are asserted below)
SAMPADA = "sự thành tựu về {x}"                           # pi-1 sīlasampadā «Sự thành tựu về giới hạnh» (= 2-13)
VANNA = "vẻ đẹp"                                          # vaṇṇa (= 2-13)
SAMPADA_X = {"cakkhu": "mắt", "sota": "tai", "ghāna": "mũi", "jivhā": "lưỡi", "kāya": "thân", "vaṇṇa": VANNA,
             "sadda": "âm thanh", "gandha": "mùi", "rasa": "vị", "phoṭṭhabba": "vật xúc chạm"}
PATTHAYA_V = "trong khi mong ước {x}, {v}"                # X patthayamāno V (= 2-13 / 2-12)
PATTHAYA = PATTHAYA_V.split(", ")[0]                      # «X patthayamāno…pe…» «trong khi mong ước X…»
_SRC_2_13 = (HERE / "build_2-13_vi.py").read_text(encoding="utf-8")
assert all(s in _SRC_2_13 for s in (f'SAMPADA = "{SAMPADA}"', f'VANNA = "{VANNA}"', f'PATTHAYA_V = "{PATTHAYA_V}"',
                                    '"sadda": "âm thanh", "gandha": "mùi", "rasa": "vị", "phoṭṭhabba": "vật xúc chạm"'))
for _s, _sv in SAMPADA_X.items():
    B.ACC[f"{_s}sampadaṃ"] = SAMPADA.format(x=_sv)
    B.nom(f"{_s}sampadā", SAMPADA.format(x=_sv), True)
B.nom("utu", B.UTU, True)
B.nom("senāsanaṃ", B.SENASANA, True)
B.LEX_KEYS[:] = sorted(B.LEX, key=len, reverse=True)
SEE_SHORT = M3.SEE_SHORT                                  # «nhìn thấy rõ {x} là vô thường» (1-03)
OBJ_CUT = re.compile(r"(?P<x>.+?)… (?P<v>aniccato|garuṃ katvā)(?P<r>…(?:pe…)? .+| .+)")
_clause_prev = B.clause


def patthaya_item(p):
    """= 2-13 patthaya_item"""
    p = p.strip()
    m = re.fullmatch(r"(?P<x>.+?) patthayamāno(?: (?P<v>.+))?", p)
    if m:
        x = B.acc(m["x"])
        return PATTHAYA_V.format(x=x, v=B.prose(m["v"])) if m["v"] else PATTHAYA.format(x=x)
    return ", ".join(B.ACC[q] for q in p.split(", "))


def clause(c):
    """+ «A…pe… B… C… aniccato…pe… V» / «A…pe… B… C… garuṃ katvā assādeti abhinandati» (objects cut short, each
    with «…», then the verb): «nhìn thấy rõ A… B… C… là vô thường… V» / «lấy A… B… C… làm điều trân trọng mà …»;
    + «X patthayamāno…pe… Y… Z patthayamāno V» (= 2-13)"""
    cs = c.strip()
    m = OBJ_CUT.fullmatch(cs)
    if m:
        try:
            x = B.acc(m["x"]) + "…"
            if m["v"] == "aniccato":
                rest = m["r"].lstrip("…").removeprefix("pe…").strip()
                return SEE_SHORT.format(x=x + " ").replace("  ", " ").replace("… là", "… là") + "… " + B.clause(rest)
            return B.clause("ZZOBJ garuṃ katvā" + m["r"]).replace(B.ACC.get("ZZOBJ", "ZZOBJ"), x)
        except (KeyError, ValueError):
            pass
    if "patthayamāno" in cs:
        try:
            return "… ".join(patthaya_item(p) for p in re.split(r"…(?:pe…)? ", cs))
        except (KeyError, ValueError):
            pass
    return _clause_prev(c)


B.ACC["ZZOBJ"] = "ZZOBJ"                                   # placeholder object (replaced at once by the cut list)
B.clause = clause
# clauses cut short by «…pe…» (verbs as the full clauses of B / 1-02)
B.CLAUSE["jhānā"] = "từ tầng thiền"                        # «jhānā…pe…» (= 2-10: vuṭṭhahitvā cut off; ablative)
_VUTTHA = dict(B.ADV_PREFIX)
B.CLAUSE["jhānā vuṭṭhahitvā"] = _VUTTHA["jhānā vuṭṭhahitvā"]       # «sau khi xuất khỏi tầng thiền» (= 2-15)
B.CLAUSE["maggā vuṭṭhahitvā"] = _VUTTHA["maggā vuṭṭhahitvā"]       # «sau khi xuất khỏi con đường»
B.CLAUSE["phalā vuṭṭhahitvā"] = _VUTTHA["maggā vuṭṭhahitvā"].replace("con đường", B.PHALA)   # = 1-02 PHALA_VUTTHAHITVA
GARU = "lấy {x} làm điều trân trọng"                       # «X garuṃ katvā…pe…» (B «lấy X làm điều trân trọng mà …»)
assert B.CLAUSE_RE[0][1].startswith(GARU) or any(t and t.startswith(GARU) for _, t in B.CLAUSE_RE)
B.CLAUSE_RE.append((r"(?P<x>.+) garuṃ katvā", GARU))       # = 2-15
_clause_prev2 = B.clause


def clause2(c):
    """«uposathakammaṃ… <clause>»: the object of the cut verb before it («ngày trai giới…», = 2-08 ACC), then the
    clause (^7-23-37, -38)"""
    cs = c.strip()
    m = re.fullmatch(r"uposathakammaṃ… (?P<r>.+)", cs)
    if m:
        try:
            return B.ACC["uposathakammaṃ"] + "… " + B.clause(m["r"])
        except (KeyError, ValueError):
            pass
    return _clause_prev2(c)


B.clause = clause2
_prose_prev = B.prose
ACC_SEP = re.compile(r"(, |…(?:pe…)? )")
SEE_LIST = re.compile(r"(?P<x>[^;]+?) aniccato…pe… (?P<r>.+)")


def prose(text):
    """+ «A…pe… B, C…pe… D aniccato…pe… V» (objects, with or without a comma, then the cut verb): the whole object
    list after «nhìn thấy rõ» («nhìn thấy rõ mắt… thân, các âm thanh… các vật xúc chạm là vô thường… V»; = 2-13)"""
    m = SEE_LIST.fullmatch(text.strip())
    if m:
        parts = ACC_SEP.split(m["x"])
        if len(parts) > 1 and all(p in B.ACC for p in parts[::2]):
            x = "".join(B.ACC[p] if i % 2 == 0 else ("… " if p.startswith("…") else p) for i, p in enumerate(parts))
            return SEE_SHORT.format(x=x) + "… " + prose(m["r"])
    return _prose_prev(text)


B.prose = prose

# ================================================================ notes new in this chapter
PANHA = A.PANHA                                           # «câu hỏi»
IMINA = "theo cách này"                                   # iminā kāraṇena (= 2-02 IMINA, 2-01 VIBHAJ)
VIBHAJ = M3.VIBHAJITABBA                                  # «nên được phân tích» (1-03)
VITTH = "nên được trình bày chi tiết"                     # vitthāretabbā (= 2-01 VITTH)
KATABBA = C.KATABBA                                       # «nên được làm»
EVAM = "như vậy"                                          # evaṃ … (C VERB_EVAM «nên … như vậy»)
ASAMMUYHA = "mà không nhầm lẫn"                           # asammohantena (= 1-04 / 2-01)
SAMKHITTA = B.SAMKHITTA                                   # «đã được tóm lược»
PARIPUNNA = C.PARIPUNNA                                   # «đầy đủ»
PATISANDHI_N = C.PATISANDHI_N                             # «sự kết nối tái sinh»
PAVATTI = "đời sống"                                      # pavatti (= 2-01 / 2-04 / 2-14)
PAVATTI_PAT = f"{PAVATTI} và {PATISANDHI_N}"              # pavattipaṭisandhi (= 2-04 / 2-07)
MOHA = B.KILESA_W["moh"]                                  # «si mê»
SADISA = "giống như {y}"                                  # Xsadisaṃ (= 2-04 SIMILAR / 2-14)
NINNANA = "không có sự khác biệt"                         # ninnānākaraṇā (= 3-06 / 2-04)
VARA_N = {w: low(S.SECTION[w]) for w in C.VARA}
IN_PATICCA = C.in_vara("paṭiccavāre")                     # «trong mục về sự tùy thuộc»
AVASESA = "{n} {p} còn lại"                               # avasesā N pañhā (= 2-01 «những câu hỏi còn lại»)
GHATANA = low(B.GHAT_H)                                   # ghaṭane «các kết hợp» (B; = 2-01 GHATANA)
SABBATTHA_N = A.SABBATTHA_EKAM.replace(" một", " {n}")    # (sabbattha N) «ở mọi chỗ đều có N» (= 2-14)
RUPASANGAHA = "sự phân loại vật chất theo nhóm ba"        # tividharūpasaṅgaho (pi-1 «phân loại vật chất theo nhóm ba»)
PADA_N = low(S.PADA.split(" {x}")[0])                     # pada «thuật ngữ» (pi-6)
PARIYOSANA = f"không có các {PADA_N} cuối cùng"           # pariyosānapadā natthi
NITTHANA = f"không có các {PADA_N} kết thúc"              # niṭṭhānapadā natthi
SADHUKAM = "một cách kỹ lưỡng"                            # sādhukaṃ (pi-2 «một cách kỹ lưỡng»)
PANCAVOKARA = "ở sự hiện hữu gồm năm khối"                # pañcavokāre (pi-2 / pi-3 pañcavokārabhava)
ASANNA = "chúng sinh Vô Tưởng"                            # asaññasattā (pi-6; sample «của chúng sinh Vô Tưởng»)
assert S.MOD["asaññasattānaṃ"] == "của " + ASANNA
YAVA = "cho đến {x}"                                      # yāva X (= 5-04 «(yāva mahābhūtā)» «cho đến …»)
GAMANA = "hướng đi"                                       # gamana (= 4-10 / 4-07 GAMANA)
ONLY = "chỉ "                                             # -eva / -yeva (pañcavokāreyeva, arūpeyeva, mūlakeyeva)
NUMV = {"satta": "bảy", "sattapi": "bảy", "ekavīsa": "hai mươi mốt", "pañca": "năm", "cattāro": "bốn",
        "catasso": "bốn", "cha": "sáu"}


def mula_in(k):
    """Xmūlake «trong phần khởi đầu bằng <hiện tượng X>» (= 2-01 «Trong phần khởi đầu bằng …»)"""
    return f"trong phần khởi đầu bằng {S.CAT_NOUN.format(a=MEM[k])}"


def mula_pl(k, n):
    """N Xmūlakā pañhā «N câu hỏi khởi đầu bằng <hiện tượng X>» (= 2-01 MULAKA)"""
    return f"{n} {PANHA} khởi đầu bằng {S.CAT_NOUN.format(a=MEM[k])}"


def all_n(n):
    """sattapi pañhā «cả bảy câu hỏi đều» (= 2-01 «Cả bảy … đều»)"""
    return f"cả {n} {PANHA} đều"


_SRC_2_01 = (HERE / "build_2-01_vi.py").read_text(encoding="utf-8")
assert 'MULAKA = "các câu hỏi khởi đầu bằng {c}"' in _SRC_2_01 and "(Trong phần khởi đầu bằng {mv_cat" in _SRC_2_01
_SRC_2_02 = (HERE / "build_2-02_vi.py").read_text(encoding="utf-8")
assert 'IMINA = "theo cách này"' in _SRC_2_02
AS_IN, AA_IN = mula_in(AS), mula_in(AA)
NOTE_17 = {   # inner text of «( … )» -> Vietnamese inner text
    # ---- Paṭiccavāro
    "Anidassanasappaṭighamūlake iminā kāraṇena satta pañhā vibhajitabbā, pariyosānapadā natthi.":
        f"{cap(AS_IN)}, bảy {PANHA} {VIBHAJ} {IMINA}, {PARIYOSANA}.",
    "Iminā kāraṇena anidassanaappaṭighamūlake satta pañhā vibhajitabbā, niṭṭhānapadā natthi.":
        f"{cap(IMINA)}, {AA_IN}, bảy {PANHA} {VIBHAJ}, {NITTHANA}.",
    "Iminā kāraṇena sattapi pañhā vibhajitabbā.": f"{cap(IMINA)}, {all_n('bảy')} {VIBHAJ}.",
    "Anidassanasappaṭighamūlakā satta pañhā iminā kāraṇena vibhajitabbā.":
        f"{cap(mula_pl(AS, 'bảy'))} {VIBHAJ} {IMINA}.",                     # = 2-01 «(Bảy … nên được phân tích theo cách này.)»
    "Anidassanaappaṭighamūlake satta pañhā iminā kāraṇena kātabbā.":
        f"{cap(AA_IN)}, bảy {PANHA} {KATABBA} {IMINA}.",
    "Iminā kāraṇena satta pañhā vibhajitabbā.": f"{cap(IMINA)}, bảy {PANHA} {VIBHAJ}.",
    "Anidassanasappaṭighamūlake iminā kāraṇena sattapi pañhā vibhajitabbā.":
        f"{cap(AS_IN)}, {all_n('bảy')} {VIBHAJ} {IMINA}.",
    "Anidassanaappaṭighamūlakā iminā kāraṇena satta pañhā vibhajitabbā.":
        f"{cap(mula_pl(AA, 'bảy'))} {VIBHAJ} {IMINA}.",                     # = 2-01 (word order of the Pāli aside)
    "Iminā kāraṇena satta pañhā vitthāretabbā asammohantena.":
        f"{cap(IMINA)}, bảy {PANHA} {VITTH} {ASAMMUYHA}.",
    "Anidassanasappaṭighamūlakā iminā kāraṇena sattapi pañhā vitthāretabbā.":
        f"Cả {mula_pl(AS, 'bảy')} đều {VITTH} {IMINA}.",
    "Anidassanaappaṭighamūlake iminā kāraṇena sattapi pañhā vitthāretabbā.":
        f"{cap(AA_IN)}, {all_n('bảy')} {VITTH} {IMINA}.",
    "Ghaṭane iminā kāraṇena sattapi pañhā vibhajitabbā.":
        f"Trong {GHATANA}, {all_n('bảy')} {VIBHAJ} {IMINA}.",
    "Iminā kāraṇena ekavīsa pañhā vibhajitabbā.": f"{cap(IMINA)}, {NUMV['ekavīsa']} {PANHA} {VIBHAJ}.",
    "kammaṃ vibhajitvā nakammeneva ekavīsa pañhā kātabbā":
        (f"sau khi phân tích {S.cond_name('kamma')}, {NUMV['ekavīsa']} {PANHA} {KATABBA} "
         f"{ONLY}với {S.cond_neg_name('kamma')}"),
    "paṭisandhipi kaṭattāpi natthi, pañcavokāreyeva kātabbā":
        f"không có cả {PATISANDHI_N} lẫn {S.KATATTARUPA}, {ONLY}{KATABBA} {PANCAVOKARA}",
    "iminā kāraṇena vibhajitabbā ekavīsāpi": f"{IMINA}, cả {NUMV['ekavīsa']} đều {VIBHAJ}",
    "saṃkhittaṃ, sabbe pañhā vibhajitabbā": f"{SAMKHITTA}, tất cả các {PANHA} {VIBHAJ}",
    "saṃkhittaṃ, sattapi pañhā vibhajitabbā": f"{SAMKHITTA}, {all_n('bảy')} {VIBHAJ}",
    "Evaṃ sattapi pañhā vibhajitabbā.": f"Cả bảy {PANHA} đều {VIBHAJ} {EVAM}.",
    "Evaṃ sattapi pañhā vibhajitabbā": f"Cả bảy {PANHA} đều {VIBHAJ} {EVAM}",
    "nahetusadisaṃ kātabbaṃ. Paripuṇṇaṃ. Moho natthi":
        f"{KATABBA} {SADISA.format(y=S.cond_neg_name('hetu'))}. {cap(PARIPUNNA)}. Không có {MOHA}",
    "paripuṇṇaṃ": PARIPUNNA,
    "saṃkhittaṃ, sabbattha ekavīsa": f"{SAMKHITTA}, {SABBATTHA_N.format(n=NUMV['ekavīsa'])}",
    ("Sahajātavāropi paccayavāropi nissayavāropi paṭiccavārasadisā, saṃsaṭṭhavāropi sampayuttavāropi "
     "arūpeyeva kātabbā."):
        (f"Cả {VARA_N['Sahajātavāro']}, {VARA_N['Paccayavāro']} và {VARA_N['Nissayavāro']} đều "
         f"{SADISA.format(y=VARA_N['Paṭiccavāro'])}, cả {VARA_N['Saṃsaṭṭhavāro']} và {VARA_N['Sampayuttavāro']} "
         f"đều {ONLY}{KATABBA} {A.ARUPE}."),                                 # «Cả … và … đều» (= 1-04: no «lẫn lẫn»)
    # ---- Pañhāvāro
    "Anidassanaappaṭighamūlakeyeva iminā kāraṇena satta pañhā vibhajitabbā.":
        f"{cap(ONLY)}{AA_IN}, bảy {PANHA} {VIBHAJ} {IMINA}.",
    "Anidassanaappaṭighamūlake sattapi pañhā vibhajitabbā, adhipati tividharūpasaṅgahena.":
        f"{cap(AA_IN)}, {all_n('bảy')} {VIBHAJ}, {S.cond_name('adhipati')} với {RUPASANGAHA}.",
    "paṭiccavārasadisaṃ sādhukaṃ kātabbaṃ. Aññamaññapaccaye paṭiccavāre aññamaññasadisaṃ, nissayapaccaye "
    "paṭiccavārasadisaṃ":
        (f"{KATABBA} {SADHUKAM}, {SADISA.format(y=VARA_N['Paṭiccavāro'])}. Ở {S.cond_name('aññamañña')} thì "
         f"{SADISA.format(y=S.cond_name('aññamañña') + ' ' + IN_PATICCA)}, ở {S.cond_name('nissaya')} thì "
         f"{SADISA.format(y=VARA_N['Paṭiccavāro'])}"),
    "Evaṃ satta pañhā vibhajitabbā, tividharūpasaṅgaho.": f"Bảy {PANHA} {VIBHAJ} {EVAM}, {RUPASANGAHA}.",
    "Evaṃ satta pañhā sahajātā nānākkhaṇikā iminā kāraṇena vibhajitabbā, tividharūpasaṅgaho.":
        (f"Bảy {PANHA} {EVAM}, {B.LABELS['sahajātā']}, {B.LABELS['nānākkhaṇikā']}, {VIBHAJ} {IMINA}, "
         f"{RUPASANGAHA}."),
    "Evaṃ satta pañhā vitthāretabbā, pavattipaṭisandhi.": f"Bảy {PANHA} {VITTH} {EVAM}, {PAVATTI_PAT}.",
    "Evaṃ satta pañhā pavattipaṭisandhi vibhajitabbā, sattasupi kabaḷīkāro āhāro kātabbo.":
        f"Bảy {PANHA} {EVAM}, {PAVATTI_PAT}, {VIBHAJ}, ở cả bảy, {KABALI} đều {KATABBA}.",
    "Evaṃ pavattipaṭisandhi satta pañhā vibhajitabbā, rūpajīvitindriyañca ante ante.":
        f"{cap(PAVATTI_PAT)}, bảy {PANHA} {VIBHAJ} {EVAM}, và {B.LEX['rūpajīvitindriyaṃ'][1]} ở từng chỗ cuối.",
    "Avasesā pañca pañhā evaṃ vitthāretabbā. Sahajātā, pacchājātā.":
        f"{cap(AVASESA.format(n='Năm', p=PANHA))} {VITTH} {EVAM}. {cap(B.LABELS['sahajātā'])}, "
        f"{B.LABELS['pacchājātā']}.",
    "Paṭiccavāre nissayapaccayasadisaṃ.": cap(SADISA.format(y=f"{S.cond_name('nissaya')} {IN_PATICCA}")) + ".",
    "yāva asaññasattā vitthāretabbā": f"{VITTH} {YAVA.format(x=ASANNA)}",
    "yāva asaññasattā kātabbā": f"{KATABBA} {YAVA.format(x=ASANNA)}",
    "Avasesā cattāro pañhā vitthāretabbā. Paṭiccavāre sahajātapaccayasadisā, ninnānākaraṇā.":
        (f"{cap(AVASESA.format(n='bốn', p=PANHA))} {VITTH}. "
         f"{cap(SADISA.format(y=S.cond_name('sahajāta') + ' ' + IN_PATICCA))}, {NINNANA}."),
    "evaṃ avasesā cha pañhā vibhajitabbā. Sahajātaṃ, pacchājātaṃ, āhāraṃ, indriyampi kātabbā":
        (f"{AVASESA.format(n='sáu', p=PANHA)} {VIBHAJ} {EVAM}. {cap(B.LABELS['sahajātaṃ'])}, "
         f"{B.LABELS['pacchājātaṃ']}, {B.LABELS['āhāraṃ']}, {B.LABELS['indriyaṃ']} cũng {KATABBA}"),
    "saṃkhittaṃ, asaññasattānañca kātabbā": f"{SAMKHITTA}, cũng {KATABBA} cho {ASANNA}",
    "saṃkhittaṃ": SAMKHITTA,
    "Avasesā catasso pañhā vibhajitabbā.": f"{cap(AVASESA.format(n='bốn', p=PANHA))} {VIBHAJ}.",
    "Natthivigatapaccayaṃ anantarasadisaṃ. Avigatapaccayaṃ atthisadisaṃ.":
        (f"{cap(S.cond_name('natthi'))} và {S.cond_name('vigata')} {SADISA.format(y=S.cond_name('anantara'))}. "
         f"{cap(S.cond_name('avigata'))} {SADISA.format(y=S.cond_name('atthi'))}."),   # = 2-01 (natthi … vigata …)
    "Evaṃ sabbo gaṇanavāro gaṇetabbo.": f"Toàn bộ mục đếm số nên đếm {EVAM}.",
    "paṭhamagamanasadisaṃ": SADISA.format(y=f"{GAMANA} thứ nhất"),
    "idhāpi saṃkhittaṃ": f"ở đây cũng {SAMKHITTA}",
    "sabbattha ekaṃ": A.SABBATTHA_EKAM,
}
assert low(S.SECTION["Saṅkhyāvāro"]) == "mục đếm số"
_note_inner_prev = A.note_inner


def note_inner(t):
    if t.strip() in NOTE_17:
        return NOTE_17[t.strip()]
    return _note_inner_prev(t)


A.note_inner = note_inner
_note_b_prev = B.note_b


def note_b(t):
    if t[1:-1].strip() in NOTE_17:
        return "(" + NOTE_17[t[1:-1].strip()] + ")"
    return _note_b_prev(t)


B.note_b = note_b
_note03_prev = M3.note03


def note03(t):
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", t.strip())
    if m and m["i"].strip() in NOTE_17:
        return f"({NOTE_17[m['i'].strip()]}){m['d']}"
    return _note03_prev(t)


M3.note03 = note03

# ================================================================ headings and exact lines
TIKA_HEAD = S.translate_heading_text("Sanidassanasappaṭighattikaṃ")
TIKA_PATTHANA = S.PATTHANA_IN_MODE.format(p=S.PATTHANA["tika"], m=low(S.DHAMMA_MODE["Dhammānulome"]))
assert TIKA_PATTHANA == "Các quan hệ điều kiện theo bộ ba trong chiều thuận theo hiện tượng"
PART_END = "Phần thứ {n} {d}."                             # «Dutiyo bhāgo niṭṭhito.» (coordinator part-closing form
#   «Phần thứ <N> của bộ “Các quan hệ điều kiện” đã hoàn tất.» without the title, which this Pāli line does not have)
M3.EXACT_03.update({
    "Sanidassanasappaṭighattikaṃ niṭṭhitaṃ.": f"{TIKA_HEAD} {S.NITTHITA}.",
    "Pañhāvāro niṭṭhito.": f"{S.SECTION['Pañhāvāro']} {S.NITTHITA}.",
    "Dhammānulome tikapaṭṭhānaṃ niṭṭhitaṃ.": f"{TIKA_PATTHANA} {S.NITTHITA}.",
    "Dutiyo bhāgo niṭṭhito.": PART_END.format(n=S.BHAGA["Dutiyo"], d=S.NITTHITA),
})
M3.HEAD_03["Nahetutikaṃ"] = A.translate_heading("*Nahetutikaṃ*")[1:-1]   # family A «Bộ ba khởi đầu bằng …»
WITHOUT_VIPAKA = "({c}: {n})"                              # (avipākaṃ-4) / (savipākaṃ-5): a hyphen, not B's «–»
VIPAKA_NOTE = {"a": f"không có {S.cond_name('vipāka')}", "sa": f"có {S.cond_name('vipāka')}"}
_count_line_b_prev = M3.count_line_b
GHAT_NOTE = re.compile(r"(?P<s>.+?) \((?P<a>a|sa)vipākaṃ-(?P<n>\d+)\)\.")


def count_line_b(text):
    """+ a ghaṭanā count closed by «(avipākaṃ-4)» / «(savipākaṃ-5)»"""
    t = normalize(text).strip()
    if t in M3.EXACT_03:
        return M3.EXACT_03[t]
    if GHAT_NOTE.search(t):
        out = []
        for s in B.split_sents(B.norm(t)):
            m = GHAT_NOTE.fullmatch(s)
            if m:
                out.append(B.count_sentence(m["s"] + ".")[:-1] + " "
                           + WITHOUT_VIPAKA.format(c=VIPAKA_NOTE[m["a"]], n=m["n"]) + ".")
            else:
                out.append(B.count_sentence(s))
        return " ".join(out)
    return _count_line_b_prev(text)


M3.count_line_b = count_line_b


# ================================================================ line driver (= 1-03 driver)
def build(lines, debug=False):
    return M3.build(lines, debug)


# ================================================================ checks
CROSS_BOOK = [(x, 1) for x in PI1_MATRIX] + [(x, 1) for x in (APO, ITTHI, PURISA, JIVITA, KABALI)] + [
    ("phân loại vật chất theo nhóm ba", 1), ("một cách kỹ lưỡng", 2), ("gồm năm khối", 2), ("Vô Tưởng", 6)]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing
    print(f"2-17 cross-book asserts: {len(CROSS_BOOK)} strings found")


def check_models(pali, out_lines):
    """identical Pāli lines (IDs aside) in the finished triplet chapters must have identical Vietnamese"""
    strip = lambda s: S.ID_TAIL.sub("", s)                 # noqa: E731
    model = {}
    for name in MODELS:
        mp = (S.PALI_DIR / name).read_text(encoding="utf-8").split("\n")
        mv = (S.OUT_DIR / name).read_text(encoding="utf-8").split("\n")
        for p, v in zip(mp, mv):
            if p.strip():
                model.setdefault(strip(p), (name, strip(v)))
    same, diff = 0, []
    for i, (p, v) in enumerate(zip(pali, out_lines), 1):
        if p.strip() and strip(p) in model:
            same += 1
            if model[strip(p)][1] != strip(v):
                diff.append((i, model[strip(p)], strip(v)))
    for i, (name, a), b in diff:
        print(f"MODEL DIFF line {i}:\n  {name}: {a}\n  2-17: {b}")
    print(f"lines identical in Pāli with the models: {same}; Vietnamese differs: {len(diff)}")
    return diff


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
    M3.check_cross_book()
    M5.check_cross_book()
    M23.check_cross_book()
    M28.check_cross_book()
    M214.check_cross_book()
    check_cross_book()
    out_lines = [unicodedata.normalize("NFC", x) for x in out_lines]
    text = "\n".join(out_lines)
    assert len(out_lines) == len(pali)
    assert all(bool(a.strip()) == bool(b.strip()) for a, b in zip(pali, out_lines))
    diff = check_models(pali, out_lines)
    probs = S.check_lines(pali, text, "2-17")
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
