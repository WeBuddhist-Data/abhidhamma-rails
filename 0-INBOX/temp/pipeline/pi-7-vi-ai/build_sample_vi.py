# -*- coding: utf-8 -*-
"""pi-7 (Paṭṭhāna) Vietnamese zero-shot SAMPLE builder: preamble.md, 1-00-paccaya.md and the 1-01 preview.

The formulas of the whole book are module constants / helper functions. Chapter agents import this module
and use them VERBATIM:

    import sys; sys.path.insert(0, r"D:\\Work\\OpenPecha\\abhidhamma-rails\\0-INBOX\\temp\\pipeline\\pi-7-vi-ai")
    import build_sample_vi as S
    S.COND["hetu"]            -> "gốc rễ"                       (the bare condition word)
    S.cond_name("hetu")       -> "điều kiện gốc rễ"             (hetupaccayo, heading / list form)
    S.cond_instr("hetu")      -> "bằng điều kiện gốc rễ"        (hetupaccayena, inside «làm điều kiện …»)
    S.cond_abl("hetu")        -> "do điều kiện gốc rễ"          (hetupaccayā after uppajjati)
    S.cond_abl("hetu", True)  -> "không do điều kiện gốc rễ"    (nahetupaccayā / noatthipaccayā …)
    S.cond_neg_name("hetu")   -> "phần không do điều kiện gốc rễ" (nahetupaccayo as a noun / heading)
    S.count_loc("hetu", "nava") -> "trường hợp điều kiện gốc rễ có chín"   (Hetuyā nava)
    S.translate_body_line(pali_line)   (Vibhaṅgavāra lines: frame – distribution (N) (…sadisaṃ.))
    S.translate_question_line(pali_line)  (Pucchāvāra lines: Siyā … uppajjeyya …paccayā …)
    S.translate_heading_text(text)     (headings, without # and block ID; *…* kept)

The parsers raise ValueError on anything they do not know, so a chapter agent sees every new phrase and adds a
rule (never a free rendering).

Importing writes nothing; run  python -I -X utf8 -B build_sample_vi.py  to rebuild the three files.
At build time every string claimed from pi-1 … pi-6 (CROSS_BOOK) is asserted to occur in those rails files, and
every output line is checked against its Pāli line (IDs, heading level, dash count, quotes, "?" count, NFC,
Latin / Pāli letters outside brackets, bad sequences).
"""
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails")
PALI_DIR = ROOT / "AI_translation/pali/pi-7_split_chapters"
OUT_DIR = ROOT / "AI_translation/vietnamese/pi-7-vietnamese-plain-zeroshot_split_chapters"
PREVIEW = ROOT / "0-INBOX/temp/pipeline/pi-7-vi-ai/preview-1-01-vi.md"
PREVIEW_LAST_ID = "7-2-60"
RAILS_DIR = {b: ROOT / f"AI_translation/vietnamese/pi-{b}-vietnamese-plain-rails_split_chapters"
             for b in (1, 2, 3, 4, 5, 6)}


def cap(s):
    return s[:1].upper() + s[1:]


def low(s):
    return s[:1].lower() + s[1:]


def join_and(items):
    """a / a và b / a, b và c"""
    items = list(items)
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " và " + items[-1]


# ================================================================ book frame
HOMAGE = "Kính lễ Đức Thế Tôn, bậc A-la-hán, bậc Tự Giác Ngộ Hoàn Toàn"   # Namo tassa … (pi-1..6 ^T-1)
PITAKA = "Tạng Vi Diệu Pháp"                                               # Abhidhammapiṭake (pi-1..6 ^0)
BOOK_TITLE = "Các quan hệ điều kiện"                                       # Paṭṭhānapāḷi (new, proposed)
BOOK_TITLE_ALTERNATIVES = ("Các mối tương quan điều kiện", "Hai mươi bốn điều kiện")
BOOK_END = f"Bộ “{BOOK_TITLE}” đã hoàn tất."                               # Paṭṭhānapakaraṇaṃ niṭṭhitaṃ (pi-5 frame)
NITTHITA = "đã hoàn tất"                                                   # niṭṭhito / niṭṭhitā (pi-1)
BHAGA = {"Paṭhamo": "nhất", "Dutiyo": "hai", "Tatiyo": "ba", "Catuttho": "tư", "Pañcamo": "năm",
         "Chaṭṭho": "sáu"}
PART = "(Phần thứ {n})"                                                    # (Paṭhamo bhāgo) …

# ================================================================ the 24 conditions
# key = Pāli stem; value = the condition word after «điều kiện». Reused from pi-5 where pi-5 has the name
# (hetu … magga, āsevana); the rest is new (see vi-zeroshot-terms.md).
COND = {
    "hetu": "gốc rễ",                    # pi-5 approved (hetupaccaya «điều kiện gốc rễ»)
    "ārammaṇa": "đối tượng",             # pi-5
    "adhipati": "chủ đạo",               # pi-5 approved
    "anantara": "kế cận",                # pi-5
    "samanantara": "kế cận liền ngay",   # pi-5 approved
    "sahajāta": "cùng sinh",             # pi-5
    "aññamañña": "lẫn nhau",             # pi-5
    "nissaya": "nương tựa",              # new
    "upanissaya": "nương tựa mạnh mẽ",   # new
    "purejāta": "sinh trước",            # new (pi-2 / pi-5 adjective purejāta «đã sinh ra trước»)
    "pacchājāta": "sinh sau",            # new
    "āsevana": "thực hành",              # pi-5 approved
    "kamma": "nghiệp",                   # new (core term kamma «nghiệp»)
    "vipāka": "quả của nghiệp",          # new (core term vipāka «quả của nghiệp»)
    "āhāra": "dưỡng chất",               # pi-5
    "indriya": "năng lực",               # pi-5
    "jhāna": "tầng thiền",               # new (core term jhāna «tầng thiền»)
    "magga": "con đường",                # pi-5
    "sampayutta": "gắn liền",            # new (pi-1..5 sampayutta «gắn liền»)
    "vippayutta": "không gắn liền",      # new (pi-3 / pi-5 vippayutta «không gắn liền»)
    "atthi": "hiện diện",                # new
    "natthi": "vắng mặt",                # new
    "vigata": "đã mất đi",               # new (pi-5 vigataṃ «đã mất đi»)
    "avigata": "chưa mất đi",            # new
}
COND_ORDER = list(COND)
# locative forms of the count lines (Hetuyā nava, ārammaṇe tīṇi …)
COND_LOC = {"hetuyā": "hetu", "ārammaṇe": "ārammaṇa", "adhipatiyā": "adhipati", "anantare": "anantara",
            "samanantare": "samanantara", "sahajāte": "sahajāta", "aññamaññe": "aññamañña",
            "nissaye": "nissaya", "upanissaye": "upanissaya", "purejāte": "purejāta",
            "pacchājāte": "pacchājāta", "āsevane": "āsevana", "kamme": "kamma", "vipāke": "vipāka",
            "āhāre": "āhāra", "indriye": "indriya", "jhāne": "jhāna", "magge": "magga",
            "sampayutte": "sampayutta", "vippayutte": "vippayutta", "atthiyā": "atthi", "natthiyā": "natthi",
            "vigate": "vigata", "avigate": "avigata"}

PACCAYA = "điều kiện"                     # paccaya (pi-5 approved)
COND_NAME = "điều kiện {x}"               # Xpaccayo
COND_INSTR = "bằng điều kiện {x}"         # Xpaccayena (always inside GIVES / GIVES_MUTUAL)
COND_ABL = "do điều kiện {x}"             # Xpaccayā (after uppajjati / uppajjeyya)
COND_ABL_NEG = "không do điều kiện {x}"   # naXpaccayā / noXpaccayā (Paccanīya)
COND_NEG_NAME = "phần không do điều kiện {x}"   # naXpaccayo as a noun or heading
GIVES = "{s} làm điều kiện bằng điều kiện {x}{o}"            # S O Xpaccayena paccayo (pi-5 frame)
GIVES_MUTUAL = "{s} làm điều kiện cho nhau bằng điều kiện {x}"   # S aññamaññaṃ Xpaccayena paccayo
FOR = " cho {o}"                           # dative object (pi-5 «… cho các hiện tượng thiện sau, sau nữa»)
SOMETIMES = "có lúc"                       # kiñci kāle
SOMETIMES_NOT = "có lúc không làm điều kiện bằng điều kiện {x}"   # kiñci kāle na Xpaccayena paccayo
DEF_HEAD = "{n} –"                         # Xpaccayoti –


def cond_name(k):
    return COND_NAME.format(x=COND[k])


def cond_instr(k):
    return COND_INSTR.format(x=COND[k])


def cond_abl(k, neg=False):
    return (COND_ABL_NEG if neg else COND_ABL).format(x=COND[k])


def cond_neg_name(k):
    return COND_NEG_NAME.format(x=COND[k])


STEMS_RE = "|".join(sorted(COND, key=len, reverse=True))
ABL_RE = re.compile(rf"(?P<neg>na|no)?(?P<k>{STEMS_RE})paccayā")
NAME_RE = re.compile(rf"(?P<neg>na|no)?(?P<k>{STEMS_RE})paccay(?:o|aṃ)")


def parse_abl(tok):
    m = ABL_RE.fullmatch(low(tok))
    if not m:
        raise ValueError(f"not a condition ablative: {tok!r}")
    return cond_abl(m["k"], bool(m["neg"]))


# ================================================================ categories (kusala triad)
CAT = {"kusala": "thiện", "akusala": "bất thiện", "abyākata": "không xác định về mặt đạo đức"}   # pi-1
CAT_NOUN = "hiện tượng {a}"               # kusalo dhammo / kusalaṃ dhammaṃ (pi-1 / pi-6 «hiện tượng …» unbroken)
CAT_PL = "các hiện tượng {a}"             # kusalā dhammā (subject / dative plural)
PURIMA = "các hiện tượng {a} trước, trước nữa"     # purimā purimā X dhammā (pi-5)
PACCHIMA = "các hiện tượng {a} sau, sau nữa"       # pacchimānaṃ pacchimānaṃ X dhammānaṃ (pi-5)
PACCHIMA_SOME = "một số hiện tượng {a} sau, sau nữa"   # … X dhammānaṃ kesañci
KIRIYA = "không xác định về mặt đạo đức mang tính chức năng"    # kiriyābyākata (pi-1 / pi-5)
VIPAKA_ABY = "không xác định về mặt đạo đức thuộc quả của nghiệp"  # vipākābyākata (pi-5)
ACC = {"kusalaṃ": "kusala", "akusalaṃ": "akusala", "abyākataṃ": "abyākata",
       "kusalañca": "kusala", "akusalañca": "akusala", "abyākatañca": "abyākata"}
NOM = {"kusalo": "kusala", "akusalo": "akusala", "abyākato": "abyākata"}


def cats_vi(cats):
    return join_and(CAT_NOUN.format(a=CAT[c]) for c in cats)


# ================================================================ body frame (Paṭiccavāra and the rest)
PATICCA = "tùy thuộc vào {a}"             # A paṭicca (pi-2 «Tùy thuộc vào mắt và các hình sắc, sinh khởi …»)
UPPAJJATI = "sinh khởi"                   # uppajjati / uppajjanti (pi-1)
UPPAJJEYYA = "có thể sinh khởi"           # uppajjeyya / uppajjeyyuṃ (Pucchāvāra)
SIYA = "phải chăng"                       # Siyā … ? (question word)
MA = "mà"                                 # joins «tùy thuộc vào A» to the clause «B sinh khởi …»
FRAME = "Tùy thuộc vào {a} mà {b} sinh khởi {c}"           # A dhammaṃ paṭicca B dhammo uppajjati C –
QFRAME = "Phải chăng tùy thuộc vào {a} mà {b} có thể sinh khởi {c}?"   # Siyā A dhammaṃ paṭicca B … uppajjeyya C.
VERB = {"uppajjati": UPPAJJATI, "uppajjanti": UPPAJJATI, "uppajjeyya": UPPAJJEYYA, "uppajjeyyuṃ": UPPAJJEYYA}

# distribution phrases: "<X> paṭicca <Y>" is rendered «<Y> tùy thuộc vào <X>» (Y first: what arises, then what
# it depends on), so every item says plainly which aggregates arise dependent on which.
DIST = "{y} tùy thuộc vào {x}"
DIST_ELL = "tùy thuộc vào {x}…"            # "<X> paṭicca…" (what arises is left out)
NUMW = {"ekaṃ": "một", "eko": "một", "dve": "hai", "tayo": "ba", "tīṇi": "ba", "cattāro": "bốn",
        "cattāri": "bốn", "pañca": "năm", "cha": "sáu", "satta": "bảy", "aṭṭha": "tám", "nava": "chín",
        "dasa": "mười", "ekādasa": "mười một", "dvādasa": "mười hai", "terasa": "mười ba"}
KHANDHA = "khối"                          # khandha (core term; pi-1 / pi-2 «khối»)
MAHABHUTA = "yếu tố cơ bản"               # mahābhūta (pi-1 «bốn yếu tố cơ bản»)
VATTHU = "chỗ dựa"                        # vatthu (pi-2 / pi-5 «chỗ dựa»)
CITTASAMUTTHANA = "vật chất do tâm sinh ra"          # cittasamuṭṭhānaṃ rūpaṃ (pi-1)
KATATTARUPA = "vật chất do nghiệp đã tạo sinh ra"    # kaṭattārūpaṃ / kaṭattā ca rūpaṃ (new)
UPADARUPA = "vật chất phái sinh"                     # upādārūpaṃ (pi-1 «vật chất phái sinh»)
PATISANDHI = "vào khoảnh khắc kết nối tái sinh"      # paṭisandhikkhaṇe (new; pi-2 upapattikkhaṇe = «tái sinh»)
AHETUKA_PATISANDHI = "vào khoảnh khắc kết nối tái sinh không có gốc rễ"   # ahetukapaṭisandhikkhaṇe
OKKANTI = "vào khoảnh khắc nhập thai"                # okkantikkhaṇe (pi-2 okkanti «sự nhập thai»)
MOD = {"bāhiraṃ": "thuộc phần bên ngoài",            # pi-1 bāhiraṃ
       "āhārasamuṭṭhānaṃ": "do dưỡng chất sinh ra",  # new (āhāra «dưỡng chất»)
       "utusamuṭṭhānaṃ": "do thời tiết sinh ra",      # new
       "asaññasattānaṃ": "của chúng sinh Vô Tưởng"}   # pi-6 «chúng sinh Vô Tưởng»
PRE = {"paṭisandhikkhaṇe": PATISANDHI, "ahetukapaṭisandhikkhaṇe": AHETUKA_PATISANDHI}

# accusative (what is depended on) noun phrases
X_NP = {
    "ekaṃ khandhaṃ": f"một {KHANDHA}", "tayo khandhe": f"ba {KHANDHA}", "dve khandhe": f"hai {KHANDHA}",
    "khandhe": f"các {KHANDHA}", "vatthuṃ": VATTHU,
    "ekaṃ mahābhūtaṃ": f"một {MAHABHUTA}", "tayo mahābhūte": f"ba {MAHABHUTA}",
    "dve mahābhūte": f"hai {MAHABHUTA}", "mahābhūte": f"các {MAHABHUTA}",
}
X_ADJ = {"kusalaṃ": CAT["kusala"], "akusalaṃ": CAT["akusala"], "kusale": CAT["kusala"],
         "akusale": CAT["akusala"], "vipākābyākataṃ": VIPAKA_ABY,
         "vipākābyākataṃ kiriyābyākataṃ": "không xác định về mặt đạo đức thuộc quả của nghiệp hay mang tính chức năng",
         "ahetukaṃ vipākābyākataṃ kiriyābyākataṃ":
             "không có gốc rễ, không xác định về mặt đạo đức thuộc quả của nghiệp hay mang tính chức năng"}
# nominative (what arises) noun phrases; a trailing ca / -ñca joins with «và»
Y_NP = {
    "tayo khandhā": f"ba {KHANDHA}", "eko khandho": f"một {KHANDHA}", "dve khandhā": f"hai {KHANDHA}",
    "khandhā": f"các {KHANDHA}", "vatthu": VATTHU,
    "tayo mahābhūtā": f"ba {MAHABHUTA}", "ekaṃ mahābhūtaṃ": f"một {MAHABHUTA}",
    "dve mahābhūtā": f"hai {MAHABHUTA}",
    "cittasamuṭṭhānaṃ rūpaṃ": CITTASAMUTTHANA, "cittasamuṭṭhānañca rūpaṃ": CITTASAMUTTHANA,
    "kaṭattā ca rūpaṃ": KATATTARUPA, "kaṭattārūpaṃ": KATATTARUPA, "upādārūpaṃ": UPADARUPA,
    "vatthu ca": VATTHU,
}


def _np_seq(text, table):
    """Split a run of known noun phrases (longest first) into their translations."""
    out, rest = [], text.strip()
    keys = sorted(table, key=len, reverse=True)
    while rest:
        for k in keys:
            if rest == k or rest.startswith(k + " "):
                out.append(table[k])
                rest = rest[len(k):].strip()
                break
        else:
            raise ValueError(f"unknown noun phrase: {rest!r} (in {text!r})")
    return out


def x_phrase(text):
    """kusalaṃ ekaṃ khandhaṃ / vipākābyākataṃ kiriyābyākataṃ ekaṃ khandhaṃ / kusale khandhe ca mahābhūte ca …"""
    text = text.strip()
    if text.endswith(" ca") and " ca " in text:            # A ca B ca
        parts = [p.strip() for p in text[:-3].split(" ca ")]
        return join_and(x_phrase(p) for p in parts)
    for adj in sorted(X_ADJ, key=len, reverse=True):
        if text.startswith(adj + " "):
            head = text[len(adj) + 1:]
            np = X_NP[head]
            return f"{np} {X_ADJ[adj]}"
    if text in X_NP:
        return X_NP[text]
    raise ValueError(f"unknown dependency phrase: {text!r}")


def y_phrase(text):
    return join_and(_np_seq(text, Y_NP))


def dist_item(item):
    """One distribution item: [pre ][mod… mod… ]X paṭicca[ Y | …]"""
    item = item.strip()
    pre = ""
    for p in sorted(PRE, key=len, reverse=True):
        if item.startswith(p + " "):
            pre, item = PRE[p] + ", ", item[len(p) + 1:]
            break
    mods = []
    while True:
        m = re.match(r"(?P<m>\S+?)(?:… | )", item)
        if m and m["m"] in MOD:
            mods.append(MOD[m["m"]])
            item = item[m.end():]
        else:
            break
    m = re.fullmatch(r"(?P<x>.+?) paṭicca(?P<ell>…)?(?: (?P<y>.+))?", item)
    if not m:
        raise ValueError(f"unknown distribution item: {item!r}")
    x = x_phrase(m["x"])
    if mods:
        x = x + " " + "… ".join(mods)
    if m["ell"]:
        return pre + DIST_ELL.format(x=x)
    return pre + DIST.format(y=y_phrase(m["y"]), x=x)


def distribution(text):
    """Groups split by '; ', items by ', '."""
    groups = []
    for g in text.split("; "):
        groups.append(", ".join(dist_item(i) for i in g.split(", ")))
    return "; ".join(groups)


def _cats_from(words, table):
    cats = []
    for w in words:
        if w == "ca":
            continue
        c = table.get(low(w))
        if not c:
            raise ValueError(f"unknown category word: {w!r}")
        cats.append(c)
    return cats


def cond_chain(text):
    """hetupaccayā / anantarapaccayā… samanantarapaccayā / nahetupaccayā ārammaṇapaccayā"""
    frags = re.split(r"\s*…(?:pe…)?\s*", text.strip())
    return "… ".join(", ".join(parse_abl(t) for t in f.split()) for f in frags if f)


# ----- notes in brackets
SADISA = "({x} giống như {y}.)"           # (XpaccayaṃYpaccayasadisaṃ.)
SADISA_ONLY = "(Giống như {y}.)"          # (Ypaccayasadisaṃ.) / (NaYpaccayasadisaṃ.)
SADISA_BOTH = "(Cả {x} lẫn {z} đều giống như {y}.)"   # (Xampi Zampi Ypaccayasadisaṃ.)
NOTE_EXACT = {
    "Anantarampi samanantarampi ārammaṇapaccayasadisaṃ.":
        SADISA_BOTH.format(x=cond_name("anantara"), z=cond_name("samanantara"), y=cond_name("ārammaṇa")),
}


def _cond_noun(word):
    """hetupaccayo / hetupaccayaṃ / nahetupaccaya(ṃ) -> «điều kiện …» / «phần không do điều kiện …»"""
    m = re.fullmatch(rf"(?P<neg>na|no)?(?P<k>{STEMS_RE})paccay(?:aṃ|o|a)", low(word))
    if not m:
        raise ValueError(f"not a condition noun: {word!r}")
    return cond_neg_name(m["k"]) if m["neg"] else cond_name(m["k"])


def note(text):
    """text = inside of '( … )'"""
    if text in NOTE_EXACT:
        return NOTE_EXACT[text]
    m = re.fullmatch(r"(?P<x>\S+?) (?P<y>\S+?)sadisaṃ\.", text)
    if m:
        return SADISA.format(x=cap(_cond_noun(m["x"])), y=_cond_noun(m["y"]))
    m = re.fullmatch(r"(?P<y>\S+?)sadisaṃ\.", text)
    if m:
        return SADISA_ONLY.format(y=_cond_noun(m["y"]))
    raise ValueError(f"unknown note: {text!r}")


BODY_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?P<v>uppajjati|uppajjanti) "
                     r"(?P<c>.+?) – (?P<d>.+)")


def body_sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):                       # count (3) / (1)
        return s
    if s.startswith("(") and s.endswith(")"):
        return note(s[1:-1])
    ell = s.endswith("….")
    core = s[:-1] if s.endswith(".") else s
    m = BODY_RE.fullmatch(core)
    if not m:
        raise ValueError(f"unmatched body sentence: {s!r}")
    a = cats_vi(_cats_from(m["a"].split(), ACC))
    b = cats_vi(_cats_from(m["b"].split(), NOM))
    out = FRAME.format(a=a, b=b, c=cond_chain(m["c"])) + " – " + distribution(m["d"])   # 'paṭicca…' -> DIST_ELL
    return out if ell else out + "."


def translate_body_line(text):
    """Vibhaṅgavāra line (without block ID)."""
    sents = re.split(r"(?<=[.)]) (?=\S)", text.strip())
    return " ".join(body_sentence(s) for s in sents)


# ================================================================ question frame (Pucchāvāra)
def _q_fragment(frag):
    toks = frag.split()
    parts, q = [], False
    if toks and toks[0] in ("Siyā", "siyā"):
        q, toks = True, toks[1:]
        parts.append(SIYA)
    a = b = None
    if "paṭicca" in toks:
        i = toks.index("paṭicca")
        assert toks[i - 1] == "dhammaṃ", frag
        a, toks = toks[:i - 1], toks[i + 1:]
    vi = next((i for i, t in enumerate(toks) if t in VERB), None)
    if vi is not None:
        assert toks[vi - 1] in ("dhammo", "dhammā"), frag
        b, verb, toks = toks[:vi - 1], VERB[toks[vi]], toks[vi + 1:]
    if a is not None:
        parts.append(PATICCA.format(a=cats_vi(_cats_from(a, ACC))) + (" " + MA if b is not None else ""))
    if b is not None:
        parts.append(f"{cats_vi(_cats_from(b, NOM))} {verb}")
    if toks:
        parts.append(", ".join(parse_abl(t) for t in toks))
    return " ".join(parts), q


def question_sentence(s):
    s = s.strip()
    is_q = s.startswith("Siyā")
    body = s[:-1] if s.endswith(".") else s
    ell = body.endswith("…")
    frags = [f for f in re.split(r"\s*…(?:pe…)?\s*", body) if f.strip()]
    out = "… ".join(_q_fragment(f)[0] for f in frags)
    if ell:
        out += "…"
    out = cap(out)
    if is_q:
        return out + "?"
    return out if ell else out + "."


def translate_question_line(text):
    sents = re.split(r"(?<=\.) (?=Siyā)", text.strip())
    return " ".join(question_sentence(s) for s in sents)


# ================================================================ headings
DHAMMA_MODE = {"Dhammānulome": "Chiều thuận theo hiện tượng",          # pi-6 anulomaṃ «Chiều thuận»
               "Dhammapaccanīye": "Chiều nghịch theo hiện tượng",      # pi-6 paccanīkaṃ «Chiều nghịch»
               "Dhammānulomapaccanīye": "Chiều thuận rồi nghịch theo hiện tượng",
               "Dhammapaccanīyānulome": "Chiều nghịch rồi thuận theo hiện tượng"}
PACCAYA_MODE = {"Paccayānulomaṃ": "Chiều thuận theo điều kiện",
                "Paccayapaccanīyaṃ": "Chiều nghịch theo điều kiện",
                "Paccayānulomapaccanīyaṃ": "Chiều thuận rồi nghịch theo điều kiện",
                "Paccayapaccanīyānulomaṃ": "Chiều nghịch rồi thuận theo điều kiện",
                "Anulomaṃ": "Chiều thuận", "Paccanīyaṃ": "Chiều nghịch"}
TIKA = "bộ ba"                            # tika (pi-1 «Ma trận bộ ba»)
DUKA = "bộ đôi"                           # duka (pi-1 «Ma trận bộ đôi»)
PATTHANA = {"tika": f"{BOOK_TITLE} theo {TIKA}", "duka": f"{BOOK_TITLE} theo {DUKA}",
            "dukatika": f"{BOOK_TITLE} theo {DUKA} với {TIKA}", "tikaduka": f"{BOOK_TITLE} theo {TIKA} với {DUKA}",
            "tikatika": f"{BOOK_TITLE} theo {TIKA} với {TIKA}", "dukaduka": f"{BOOK_TITLE} theo {DUKA} với {DUKA}"}
PATTHANA_IN_MODE = "{p} trong {m}"        # "Dhammānulome dukapaṭṭhānaṃ" -> «Các quan hệ … theo bộ đôi trong chiều thuận …»
VARO = "Mục về {x}"                       # <X>vāro (pi-6 VARO)
SECTION = {
    "Pucchāvāro": "Mục hỏi",                          # pi-6 dhātupucchāvāro «mục hỏi …»
    "Niddesavāro": "Mục giải thích",                  # pi-6 Niddesavāro
    "Paṭiccavāro": VARO.format(x="sự tùy thuộc"),
    "Sahajātavāro": VARO.format(x="sự cùng sinh"),
    "Paccayavāro": VARO.format(x="sự làm điều kiện"),
    "Nissayavāro": VARO.format(x="sự nương tựa"),
    "Saṃsaṭṭhavāro": VARO.format(x="sự hòa lẫn"),     # pi-1 saṃsaṭṭha «hòa lẫn»
    "Sampayuttavāro": VARO.format(x="sự gắn liền"),
    "Pañhāvāro": "Mục hỏi đáp",                       # pi-2 Pañhāpucchakaṃ «Phần hỏi đáp»
    "Vibhaṅgavāro": "Mục phân tích",                  # pi-2 vibhaṅga «Phân tích»
    "Saṅkhyāvāro": "Mục đếm số",
    "Suddhaṃ": "Đơn thuần",
    "Paccayacatukkaṃ": f"Bộ bốn về {PACCAYA}",
    "Paccayuddeso": f"Phần nêu đề mục các {PACCAYA}",   # pi-3 Uddeso «Phần nêu đề mục»
    "Paccayaniddeso": f"Phần giải thích các {PACCAYA}",  # pi-4 Niddeso «Phần giải thích»
}
ADI = "{x} và các mục khác"               # <X>ādi (pi-3 / pi-6 ādi «mục khác»)
MULAKA_NUM = {"eka": "một", "du": "hai", "ti": "ba", "catu": "bốn", "pañca": "năm", "sabba": "tất cả các",
              "tevīsati": "hai mươi ba"}
CHAIN_N = "Chuỗi {n} {p}"                 # Ekamūlakaṃ … Sabbamūlakaṃ (series of N conditions)
CHAIN_FROM = "Chuỗi khởi đầu bằng {c}"    # Hetumūlakaṃ / Ārammaṇamūlakaṃ / Nahetumūlakaṃ
GROUP_N = {"Dukaṃ": "Bộ đôi", "Tikaṃ": "Bộ ba", "Catukkaṃ": "Bộ bốn", "Pañcakaṃ": "Bộ năm", "Chakkaṃ": "Bộ sáu",
           "Sattakaṃ": "Bộ bảy", "Aṭṭhakaṃ": "Bộ tám", "Navakaṃ": "Bộ chín", "Dasakaṃ": "Bộ mười",
           "Ekādasakaṃ": "Bộ mười một", "Dvādasakaṃ": "Bộ mười hai", "Terasakaṃ": "Bộ mười ba",
           "Cuddasakaṃ": "Bộ mười bốn", "Pannarasakaṃ": "Bộ mười lăm", "Soḷasakaṃ": "Bộ mười sáu",
           "Sattarasakaṃ": "Bộ mười bảy", "Aṭṭhārasakaṃ": "Bộ mười tám", "Vīsakaṃ": "Bộ hai mươi",
           "Ekavīsakaṃ": "Bộ hai mươi mốt", "Bāvīsakaṃ": "Bộ hai mươi hai", "Tevīsakaṃ": "Bộ hai mươi ba",
           "Catuvīsakaṃ": "Bộ hai mươi bốn"}
GROUP_ADI = {"Tikādi": "Tikaṃ", "Chakkādi": "Chakkaṃ"}
DUKA_FROM = "Bộ đôi khởi đầu bằng {c}"    # Āsevanadukaṃ / Nahetudukaṃ (count section)
GANANA_FROM = "Cách đếm khởi đầu bằng {c}"   # Gaṇanā hetumūlakā
PADA = "Thuật ngữ {x}"                    # Kusalapadaṃ (pi-6 pada «thuật ngữ»)
TIKA_NAME = "Bộ ba về {x}"                # Kusalattikaṃ (pi-2 «Bộ ba về thiện»)
DUKA_NAME = "Bộ đôi về {x}"               # Rūpadukaṃ (pi-2 «Bộ đôi về vật chất»)
GOCCHAKA_NAME = "Nhóm về {x}"             # Hetugocchakaṃ (pi-1 «Nhóm về gốc rễ»)
TIKA_X = {"Kusala": "thiện", "Vedanā": "cảm giác", "Vipāka": "quả của nghiệp",
          "Upādinna": "những gì do nghiệp tạo ra", "Saṃkiliṭṭha": "những gì bị phiền não làm vẩn đục",
          "Vitakka": "sự hướng tâm", "Pīti": "sự hân hoan",
          "Dassanenapahātabba": "những gì cần dứt bỏ bằng sự thấy chân lý",
          "Dassanenapahātabbahetuka": "những gì có gốc rễ cần dứt bỏ bằng sự thấy chân lý",
          "Ācayagāmi": "những gì dẫn đến sự tích lũy", "Sekkha": "những gì thuộc về người còn đang tu học",
          "Paritta": "những gì hạn hẹp", "Parittārammaṇa": "những gì có đối tượng hạn hẹp",
          "Hīna": "những gì thấp kém", "Micchattaniyata": "những gì cố định theo hướng sai lầm",
          "Maggārammaṇa": "những gì lấy con đường làm đối tượng", "Uppanna": "những gì đã sinh khởi",
          "Atīta": "những gì thuộc quá khứ", "Atītārammaṇa": "những gì có đối tượng thuộc quá khứ",
          "Ajjhatta": "những gì ở nơi bản thân", "Ajjhattārammaṇa": "những gì có đối tượng ở nơi bản thân",
          "Sanidassanasappaṭigha": "những gì thấy được và có tính va chạm"}
GOCCHAKA_X = {"Hetu": "gốc rễ", "Āsava": "ô nhiễm", "Saññojana": "xiềng xích", "Gantha": "nút thắt",
              "Oghayoga": "dòng lũ và ách", "Nīvaraṇa": "chướng ngại", "Parāmāsa": "sự hiểu sai lệch",
              "Upādāna": "sự bám víu", "Kilesa": "phiền não"}
ANTARADUKA = {"Cūḷantaradukaṃ": "Bộ đôi xen giữa nhỏ", "Mahantaradukaṃ": "Bộ đôi xen giữa lớn"}   # pi-1
PADA_X = {"Kusala": "thiện", "Akusala": "bất thiện", "Abyākata": "không xác định về mặt đạo đức",
          "Kusalābyākata": "thiện và không xác định về mặt đạo đức",
          "Akusalābyākata": "bất thiện và không xác định về mặt đạo đức",
          "Kusalākusala": "thiện và bất thiện",
          "Kusalākusalābyākata": "thiện, bất thiện và không xác định về mặt đạo đức"}


def _cond_heading(word):
    """Ārammaṇapaccayo / Anantara-samanantarapaccayā / Naanantara-nasamanantarapaccayā / Jhāna-maggapaccayā"""
    m = re.fullmatch(r"(?P<a>\S+?)-(?P<b>\S+?)paccayā", word)
    if m:
        return cap(join_and([_cond_noun(m["a"] + "paccayo"), _cond_noun(m["b"] + "paccayo")]))
    return cap(_cond_noun(word))


SUFFIX = {f"(s{'ā' + k[1:] if k[0] == 'ā' else 'a' + k}ṃ)": f"(có {cond_name(k)})"
          for k in ("āsevana", "vipāka", "āhāra", "indriya", "upanissaya", "kamma")}
# (sāsevanaṃ) (savipākaṃ) (sāhāraṃ) (saindriyaṃ) (saupanissayaṃ) (sakammaṃ)


def _adi_stem(text):
    """'ārammaṇādi…' / 'atthiādi…' / 'naadhipatyādi' -> (stem key, neg, rest after 'ādi') or None"""
    t = low(text)
    neg = ""
    for n in ("na", "no"):
        if t.startswith(n) and not any(t.startswith(s) for s in COND if s.startswith(n)):
            neg, t = n, t[len(n):]
            break
    for k in sorted(COND, key=len, reverse=True):
        for form in (k[:-1] + "ādi", k + "ādi", k[:-1] + "yādi"):
            if t.startswith(form):
                return k, neg, t[len(form):]
    return None


def _adi_heading(text):
    r = _adi_stem(text)
    if not r:
        return None
    k, neg, rest = r
    c = cond_neg_name(k) if neg else cond_name(k)
    if rest in ("dukāni", "dukādi"):
        return "Các " + low(ADI.format(x=DUKA_FROM.format(c=c)))
    if rest in ("paccayā", ""):
        return ADI.format(x=cap(c))
    return None


def translate_heading_text(text, italic=False):
    """Heading text without '#' and ID; keeps *…* and a leading '(N)' / '(N.)'.
    Inside *…* (the count sections of the Paṭṭhāna) a condition + dukaṃ is a pair of CONDITIONS (DUKA_FROM);
    a plain «Hetudukaṃ» chapter heading is a matrix pair (DUKA_NAME, e.g. «Bộ đôi về gốc rễ»), set by the agent."""
    if text.startswith("*") and text.endswith("*"):
        return "*" + translate_heading_text(text[1:-1], italic=True) + "*"
    if text in GROUP_ADI:
        return ADI.format(x=GROUP_N[GROUP_ADI[text]])
    if italic and _adi_heading(text):
        return _adi_heading(text)
    m = re.fullmatch(r"(?P<t>.+) (?P<s>\(\S+\))", text)
    if m and m["s"] in SUFFIX:
        return translate_heading_text(m["t"], italic) + " " + SUFFIX[m["s"]]
    m = re.fullmatch(r"Gaṇanā (?P<c>\S+)mūlakā", text)
    if m:
        return GANANA_FROM.format(c=_cond_noun(m["c"] + "paccayo"))
    if italic:
        m = re.fullmatch(rf"(?P<c>(?:na|no)?(?:{STEMS_RE}))(?P<adi>ādi)?duk(?:aṃ|āni)", low(text))
        if m:
            h = DUKA_FROM.format(c=_cond_noun(m["c"] + "paccayo"))
            return f"Các {low(h)} và các mục khác" if m["adi"] else h
        m = re.fullmatch(r"(?P<a>\S+?)-(?P<b>\S+?)duk(?:aṃ|āni)", text)
        if m:
            return "Các " + low(DUKA_FROM.format(c=join_and([_cond_noun(m["a"] + "paccayo"),
                                                              _cond_noun(m["b"] + "paccayo")])))
    m = re.fullmatch(r"\((?P<n>\S+) bhāgo\)", text)
    if m:
        return PART.format(n=BHAGA[m["n"]])
    m = re.fullmatch(r"(?P<num>\(\d+\.?\) )(?P<t>.+)", text)
    if m:
        return m["num"] + translate_heading_text(m["t"], italic)
    if text in SECTION:
        return SECTION[text]
    if text in DHAMMA_MODE:
        return DHAMMA_MODE[text]
    if text in PACCAYA_MODE:
        return PACCAYA_MODE[text]
    if text in GROUP_N:
        return GROUP_N[text]
    if text in ANTARADUKA:
        return ANTARADUKA[text]
    m = re.fullmatch(r"(?P<x>tika|duka|dukatika|tikaduka|tikatika|dukaduka)paṭṭhānaṃ", low(text))
    if m:
        return PATTHANA[m["x"]]
    m = re.fullmatch(r"(?P<mode>Dhamma\S+) (?P<x>\S+)paṭṭhānaṃ", text)
    if m:
        return PATTHANA_IN_MODE.format(p=PATTHANA[m["x"]], m=low(DHAMMA_MODE[m["mode"]]))
    m = re.fullmatch(r"(?P<a>.+?) – (?P<b>.+)", text)               # Anulomaṃ – hetupaccayo
    if m:
        return translate_heading_text(m["a"], italic) + " – " + low(translate_heading_text(cap(m["b"]), italic))
    m = re.fullmatch(r"(?P<x>\S+)padaṃ", text)
    if m and m["x"] in PADA_X:
        return PADA.format(x=PADA_X[m["x"]])
    m = re.fullmatch(r"(?P<x>\S+?)t?tikaṃ", text)
    if m and m["x"] in TIKA_X:
        return TIKA_NAME.format(x=TIKA_X[m["x"]])
    m = re.fullmatch(r"(?P<x>\S+)gocchakaṃ", text)
    if m and m["x"] in GOCCHAKA_X:
        return GOCCHAKA_NAME.format(x=GOCCHAKA_X[m["x"]])
    m = re.fullmatch(r"(?P<n>eka|du|ti|catu|pañca|sabba|tevīsati)mūlakaṃ", low(text))
    if m:
        return CHAIN_N.format(n=MULAKA_NUM[m["n"]], p=PACCAYA)
    m = re.fullmatch(r"(?P<n>eka|du|ti|catu|pañca|sabba)mūlakādi", low(text))
    if m:
        return ADI.format(x=CHAIN_N.format(n=MULAKA_NUM[m["n"]], p=PACCAYA))
    m = re.fullmatch(rf"(?P<c>(?:na|no)?(?:{STEMS_RE}))mūlak(?P<adi>aṃ|ādi)", low(text))
    if m:
        h = CHAIN_FROM.format(c=_cond_noun(m["c"] + "paccayo"))
        return ADI.format(x=h) if m["adi"] == "ādi" else h
    if re.fullmatch(rf"(?:na|no)?(?:{STEMS_RE})paccay(?:o|ā)|\S+-\S+paccayā", low(text)):
        return _cond_heading(text)
    raise ValueError(f"unknown heading: {text!r}")


# ================================================================ counts (Saṅkhyāvāra)
COUNT_LOC = "trường hợp {c} có {n}"       # Hetuyā nava -> «trường hợp điều kiện gốc rễ có chín»


def count_loc(k, n, neg=False):
    c = cond_neg_name(k).replace("phần ", "", 1) if neg else cond_name(k)
    return COUNT_LOC.format(c=c, n=NUMW[n])


COUNT_KEEP = "({n})"                      # (3) / (1) stay as digits

# ================================================================ chapter 1-00: the definitions (Paccayaniddeso)
SENSE = [("cakkhu", "cakkhāyatanaṃ", "cakkhundriyaṃ", "mắt", "rūpāyatanaṃ", "hình sắc"),
         ("sota", "sotāyatanaṃ", "sotindriyaṃ", "tai", "saddāyatanaṃ", "âm thanh"),
         ("ghāna", "ghānāyatanaṃ", "ghānindriyaṃ", "mũi", "gandhāyatanaṃ", "mùi"),
         ("jivhā", "jivhāyatanaṃ", "jivhindriyaṃ", "lưỡi", "rasāyatanaṃ", "vị"),
         ("kāya", "kāyāyatanaṃ", "kāyindriyaṃ", "thân", "phoṭṭhabbāyatanaṃ", "vật xúc chạm")]
# pi-1 / pi-2: lĩnh vực mắt / hình sắc …, yếu tố thức qua mắt …, năng lực mắt …
TAMSAMP = "các hiện tượng gắn liền với nó"     # taṃsampayuttakā / -kānaṃ dhammā(naṃ) after one element
TAMSAMP_PL = "các hiện tượng gắn liền với chúng"   # after two elements / bare sampayuttakānaṃ
TAMSAMUTTHANA = "vật chất do chúng sinh ra"        # taṃsamuṭṭhānānaṃ rūpānaṃ (pi-1 taṃsamuṭṭhānaṃ «do chúng sinh ra»)
CITTACETASIKA = "tâm và các yếu tố đồng hành với tâm"   # cittacetasikā dhammā (pi-1)
MANODHATU = "yếu tố ý"                         # pi-1 / pi-2
MANOVINNANADHATU = "yếu tố ý thức"             # pi-1 / pi-2
VINNANADHATU = "yếu tố thức qua {s}"           # cakkhuviññāṇadhātu …
AYATANA = "lĩnh vực {s}"                       # cakkhāyatanaṃ / rūpāyatanaṃ …
INDRIYA = "năng lực {s}"                       # cakkhundriyaṃ …
NISSAYA_RUPA = f"Vật chất mà {MANODHATU} và {MANOVINNANADHATU} dựa vào để vận hành"   # Yaṃ rūpaṃ nissāya … vattanti
# (pi-2 «Vật chất mà yếu tố ý thức dựa vào để vận hành»)

SUBJ = {
    "hetū": "các gốc rễ",
    "Sabbe dhammā": "tất cả các hiện tượng",
    "chandādhipati": "ý muốn chủ đạo", "Vīriyādhipati": "tinh tấn chủ đạo",      # pi-5
    "Cittādhipati": "tâm chủ đạo", "Vīmaṃsādhipati": "sự thẩm xét chủ đạo",      # pi-5
    "Manodhātu taṃsampayuttakā ca dhammā": f"{MANODHATU} và {TAMSAMP}",
    "cattāro khandhā arūpino": f"bốn {KHANDHA} phi vật chất",
    "Cattāro mahābhūtā": f"bốn {MAHABHUTA}",
    "Okkantikkhaṇe nāmarūpaṃ": f"{OKKANTI}, phần tinh thần và vật chất",          # pi-1 nāmarūpa
    "Cittacetasikā dhammā": CITTACETASIKA,
    "Mahābhūtā": f"các {MAHABHUTA}",
    "Rūpino dhammā": "các hiện tượng thuộc vật chất", "rūpino dhammā": "các hiện tượng thuộc vật chất",
    "Arūpino dhammā": "các hiện tượng phi vật chất",
    "taṃ rūpaṃ": "vật chất ấy",
    "Utubhojanampi": "thời tiết và thức ăn cũng", "Puggalopi": "người cũng", "Senāsanampi": "chỗ ở cũng",
    "pacchājātā cittacetasikā dhammā": "tâm và các yếu tố đồng hành với tâm sinh ra sau",
    "kusalākusalaṃ kammaṃ": "nghiệp thiện và bất thiện",
    "Cetanā": "chủ ý",
    "vipākā cattāro khandhā arūpino": f"bốn {KHANDHA} phi vật chất là quả của nghiệp",
    "kabaḷīkāro {kabaḷiṅkāro (ka. sī. syā.)} āhāro":
        "thức ăn trong vai trò dưỡng chất [khác chính tả (Ka., Sī., Syā.): kabaḷiṅkāro]",   # pi-1
    "Arūpino āhārā": "các dưỡng chất phi vật chất",
    "Rūpajīvitindriyaṃ": "năng lực sống thuộc vật chất",
    "Arūpino indriyā": "các năng lực phi vật chất",
    "jhānaṅgāni": "các chi phần của tầng thiền", "maggaṅgāni": "các chi phần của con đường",   # pi-1 maggaṅga
    "samanantaraniruddhā cittacetasikā dhammā": f"{CITTACETASIKA} vừa chấm dứt liền trước",
    "samanantaravigatā cittacetasikā dhammā": f"{CITTACETASIKA} vừa mất đi liền trước",
}
OBJ = {   # value: list of dative members (joined «cho a và cho b»; «Đối với a và b» in the kiñci kāle frame)
    "hetusampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ":
        ["các hiện tượng gắn liền với gốc rễ", TAMSAMUTTHANA],
    "manodhātuyā taṃsampayuttakānañca dhammānaṃ": [MANODHATU, TAMSAMP],
    "manoviññāṇadhātuyā taṃsampayuttakānañca dhammānaṃ": [MANOVINNANADHATU, TAMSAMP],
    "Manoviññāṇadhātuyā taṃsampayuttakānañca dhammānaṃ": [MANOVINNANADHATU, TAMSAMP],
    "manodhātuyā ca manoviññāṇadhātuyā ca taṃsampayuttakānañca dhammānaṃ":
        [MANODHATU, MANOVINNANADHATU, TAMSAMP_PL],
    "cittasamuṭṭhānānaṃ rūpānaṃ": [CITTASAMUTTHANA],
    "upādārūpānaṃ": [UPADARUPA],
    "arūpīnaṃ dhammānaṃ": ["các hiện tượng phi vật chất"],
    "rūpīnaṃ dhammānaṃ": ["các hiện tượng thuộc vật chất"],
    "purejātassa imassa kāyassa": ["thân này đã sinh ra trước"],          # pi-5 purejāta «đã sinh ra trước»
    "imassa kāyassa": ["thân này"],
    "vipākānaṃ khandhānaṃ kaṭattā ca rūpānaṃ": [f"các {KHANDHA} là quả của nghiệp", KATATTARUPA],
    "sampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ": [TAMSAMP_PL, TAMSAMUTTHANA],
    "kaṭattārūpānaṃ": [KATATTARUPA],
    "jhānasampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ":
        ["các hiện tượng gắn liền với tầng thiền", TAMSAMUTTHANA],
    "maggasampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ":
        ["các hiện tượng gắn liền với con đường", TAMSAMUTTHANA],
    "paṭuppannānaṃ cittacetasikānaṃ dhammānaṃ": [f"{CITTACETASIKA} thuộc hiện tại"],   # pi-1 «thuộc hiện tại»
    "": [],
}
for _p, _w in (("chanda", "ý muốn"), ("vīriya", "tinh tấn"), ("citta", "tâm"), ("vīmaṃsa", "sự thẩm xét")):
    OBJ[f"{_p}sampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ"] = [f"các hiện tượng gắn liền với {_w}",
                                                                          TAMSAMUTTHANA]
for _s, _ayatana, _indriya, _w, _obj_ayatana, _ow in SENSE:
    _vd = VINNANADHATU.format(s=_w)
    OBJ[f"{_s}viññāṇadhātuyā taṃsampayuttakānañca dhammānaṃ"] = [_vd, TAMSAMP]
    SUBJ[f"{_s}viññāṇadhātu taṃsampayuttakā ca dhammā"] = f"{_vd} và {TAMSAMP}"
    SUBJ[_ayatana] = AYATANA.format(s=_w)
    SUBJ[_obj_ayatana] = AYATANA.format(s=_ow)
    SUBJ[_indriya] = INDRIYA.format(s=_w)
SUBJ.update({cap(k): v for k, v in list(SUBJ.items())})
SUBJ["Ghāṇaviññāṇadhātu taṃsampayuttakā ca dhammā"] = SUBJ["Ghānaviññāṇadhātu taṃsampayuttakā ca dhammā"]
# ^7-1-5 «Ghāṇa-» (with ṇ) is a spelling slip of the source for Ghāna-: rendered as meant
SUBJ["Rūpāyatanaṃ saddāyatanaṃ gandhāyatanaṃ rasāyatanaṃ phoṭṭhabbāyatanaṃ"] = join_and(
    AYATANA.format(s=w) for w in ("hình sắc", "âm thanh", "mùi", "vị", "vật xúc chạm"))
for _c in CAT:
    _st = _c[:-1]                                   # kusal-
    SUBJ[f"Purimā purimā {_st}ā dhammā"] = PURIMA.format(a=CAT[_c])
    SUBJ[f"purimā purimā {_st}ā dhammā"] = PURIMA.format(a=CAT[_c])
    OBJ[f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ dhammānaṃ"] = [PACCHIMA.format(a=CAT[_c])]
    OBJ[f"pacchimānaṃ pacchimānaṃ {_st}ānaṃ dhammānaṃ kesañci"] = [PACCHIMA_SOME.format(a=CAT[_c])]
SUBJ["Purimā purimā kiriyābyākatā dhammā"] = PURIMA.format(a=KIRIYA)                          # = pi-5
OBJ["pacchimānaṃ pacchimānaṃ kiriyābyākatānaṃ dhammānaṃ"] = [PACCHIMA.format(a=KIRIYA)]     # = pi-5

VAR = "dị bản"                            # word / form variant label (pi-1..6)
SPELL = "khác chính tả"                   # spelling-only variant label (pi-1..6)
VARIANT_KIND = {"paccayoti": VAR, "kañci kālaṃ": VAR, "kabaḷiṅkāro": SPELL}


def variant(text):
    """'{w (syā.)}' -> '[dị bản (Syā.): w]'"""
    m = re.fullmatch(r"\{(?P<w>.+?) \((?P<s>[^)]+)\)\}", text.strip())
    sig = ", ".join(cap(x.strip()) + "." for x in m["s"].split(".") if x.strip())
    return f"[{VARIANT_KIND[m['w']]} ({sig}): {m['w']}]"


def _dat(members):
    """«cho a» / «cho a và cho b» / «cho a, cho b và cho c»"""
    if not members:
        return ""
    if len(members) == 1:
        return FOR.format(o=members[0])
    return FOR.format(o=", cho ".join(members[:-1]) + " và cho " + members[-1])


def def_sentence(s):
    """One sentence of the Paccayaniddeso (no leading «Xpaccayoti –»)."""
    s = s.strip()
    assert s.endswith("."), s
    core = s[:-1]
    pre = ""
    if core.startswith("Yaṃ rūpaṃ nissāya manodhātu ca manoviññāṇadhātu ca vattanti, "):
        pre, core = NISSAYA_RUPA + ", ", core[len("Yaṃ rūpaṃ nissāya manodhātu ca manoviññāṇadhātu ca vattanti, "):]
    m = re.fullmatch(r"(?P<body>.+?) kiñci kāle(?P<var> \{[^}]*\})? (?P<k>\S+)paccayena paccayo, "
                     r"kiñci kāle na (?P=k)paccayena paccayo", core)
    if m:
        k, var = m["k"], (" " + variant(m["var"]) if m["var"] else "")
        body = m["body"]
        if body in OBJ:                                       # no subject: «Đối với … thì có lúc …»
            return (f"Đối với {join_and(OBJ[body])} thì {SOMETIMES}{var} làm điều kiện bằng điều kiện {COND[k]}, "
                    f"{SOMETIMES_NOT.format(x=COND[k])}.")
        subj, obj = _split_subj_obj(body)
        return cap(f"{pre}{subj} {SOMETIMES}{var} làm điều kiện bằng điều kiện {COND[k]}{_dat(obj)}, "
                   f"{SOMETIMES_NOT.format(x=COND[k])}.")
    m = re.fullmatch(r"(?P<body>.+?) (?P<k>\S+)paccayena paccayo(?P<var> \{[^}]*\})?", core)
    if not m:
        raise ValueError(f"unmatched definition sentence: {s!r}")
    k, body = m["k"], m["body"]
    var = " " + variant(m["var"]) if m["var"] else ""
    if body.endswith(" aññamaññaṃ"):
        subj = SUBJ[body[:-len(" aññamaññaṃ")]]
        return cap(pre + GIVES_MUTUAL.format(s=subj, x=COND[k]) + var + ".")
    subj, obj = _split_subj_obj(body)
    return cap(pre + GIVES.format(s=subj, x=COND[k], o=_dat(obj)) + var + ".")


SINGULAR_SUBJ = {"Cetanā"}   # bare sampayuttakānaṃ after one subject: «gắn liền với nó», not «… với chúng»


def _split_subj_obj(body):
    for o in sorted(OBJ, key=len, reverse=True):
        if o and body.endswith(" " + o):
            sj = body[:-len(o) - 1]
            if sj in SUBJ:
                obj = OBJ[o]
                if sj in SINGULAR_SUBJ:
                    obj = [TAMSAMP if x == TAMSAMP_PL else x for x in obj]
                return SUBJ[sj], obj
    if body in SUBJ:
        return SUBJ[body], []
    raise ValueError(f"cannot split subject / object: {body!r}")


YAM = {   # the closing sentence of ^7-1-2 … ^7-1-5 (ye ye dhammā uppajjanti cittacetasikā dhammā …)
    "Yaṃ yaṃ dhammaṃ ārabbha": "khi lấy bất cứ hiện tượng nào làm đối tượng",      # pi-1 ārabbha «lấy … làm đối tượng»
    "Yaṃ yaṃ dhammaṃ garuṃ katvā": "khi lấy bất cứ hiện tượng nào làm điều trân trọng",   # pi-5 garuṃ katvā
    "Yesaṃ yesaṃ dhammānaṃ anantarā": "ngay sau bất cứ hiện tượng nào",
    "Yesaṃ yesaṃ dhammānaṃ samanantarā": "liền sau bất cứ hiện tượng nào",        # pi-4 / pi-5 samanantarā «liền sau»
}
YAM_FRAME = ("{cc} nào sinh khởi {how}, thì từng hiện tượng ấy làm điều kiện bằng điều kiện {x} "
             "cho từng hiện tượng sinh khởi đó.")


def def_line(text):
    """A whole line of the Paccayaniddeso (without ID)."""
    if text == "Paccayaniddeso.":
        return SECTION["Paccayaniddeso"] + "."
    m = re.fullmatch(r"(?P<how>.+?) ye ye dhammā uppajjanti cittacetasikā dhammā, te te dhammā tesaṃ tesaṃ "
                     r"dhammānaṃ (?P<k>\S+)paccayena paccayo\.", text)
    if m:
        return cap(YAM_FRAME.format(cc=CITTACETASIKA, how=YAM[m["how"]], x=COND[m["k"]]))
    head = ""
    m = re.match(r"(?P<k>\S+)paccayoti – ", text)
    if m:
        head, text = DEF_HEAD.format(n=cap(cond_name(low(m["k"])))) + " ", text[m.end():]
    sents = re.split(r"(?<=\.) (?=[A-ZĀĪŪ])", text)
    out = " ".join(def_sentence(x) for x in sents)
    return head + (low(out) if head else out)


# ================================================================ chapter 1-00: lists, notes, verse, closings
UDDESA_LIST = ", ".join(cond_name(k) for k in COND_ORDER)        # ^7-U1 (Hetupaccayo, … avigatapaccayoti.)
VITTHARA = "(Như {x} đã được trình bày chi tiết{w}, {y} cũng nên được trình bày chi tiết như vậy{z}.)"
# (Yathā X vitthārito, evaṃ Ypi vitthāretabbo …) (pi-2 «Như bộ ba về thiện đã được trình bày chi tiết, …»)
VACANAMAGGA = " theo lối tụng đọc"        # vācanāmaggena
IN_ANULOMA = " trong chiều thuận"         # anulome
VERSE_1 = "{l} {t} cao quý theo {tika}, và theo {duka} tối thượng,"   # (Ka) tikañca paṭṭhānavaraṃ dukuttamaṃ,
VERSE_2 = "Theo {duka} với {tika}, và theo {tika} với {duka};"          # Dukaṃ tikañceva tikaṃ dukañca;
VERSE_3 = "Theo {tika} với {tika}, và theo {duka} với {duka},"          # Tikaṃ tikañceva dukaṃ dukañca,
VERSE_4 = "Sáu phương pháp {m} thật vô cùng sâu xa."                    # Cha <m>mhi nayā sugambhīrāti.
VERSE_MODE = {"anuloma": "trong chiều thuận", "paccanīya": "trong chiều nghịch",
              "anulomapaccanīya": "trong chiều thuận rồi nghịch", "paccanīyānuloma": "trong chiều nghịch rồi thuận"}
# Vietnamese alphabet order (pi-6 rule): a b c d đ e g h
LABEL = {"Ka": "(a)", "Kha": "(b)", "Ga": "(c)", "Gha": "(d)", "Ṅa": "(đ)", "Ca": "(e)", "Cha": "(g)", "Ja": "(h)"}


def verse_lines(label, mode):
    kw = dict(tika=TIKA, duka=DUKA)
    return [VERSE_1.format(l=LABEL[label], t=BOOK_TITLE, **kw), VERSE_2.format(**kw), VERSE_3.format(**kw),
            VERSE_4.format(m=VERSE_MODE[mode])]


def _chain(n):
    return low(CHAIN_N.format(n=MULAKA_NUM[n], p=PACCAYA))


_CHAINS_6 = ", ".join(_chain(n) for n in ("eka", "du", "ti", "catu", "pañca", "sabba"))
_CHAINS_4 = ", ".join(_chain(n) for n in ("eka", "du", "ti", "catu"))
EXACT_1_00 = {
    ("Hetupaccayo, ārammaṇapaccayo, adhipatipaccayo, anantarapaccayo, samanantarapaccayo, sahajātapaccayo, "
     "aññamaññapaccayo, nissayapaccayo, upanissayapaccayo, purejātapaccayo, pacchājātapaccayo, āsevanapaccayo, "
     "kammapaccayo, vipākapaccayo, āhārapaccayo, indriyapaccayo, jhānapaccayo, maggapaccayo, sampayuttapaccayo, "
     "vippayuttapaccayo, atthipaccayo, natthipaccayo, vigatapaccayo, avigatapaccayoti."): cap(UDDESA_LIST) + ".",
    "Hetupaccayavāro.": VARO.format(x=cond_name("hetu")) + ".",
    "(Yathā hetupaccayo vitthārito, evaṃ ārammaṇapaccayopi vitthāretabbo vācanāmaggena.)":
        VITTHARA.format(x=cond_name("hetu"), w="", y=cond_name("ārammaṇa"), z=VACANAMAGGA),
    "(Yathā hetupaccayo vitthārito, evaṃ avigatapaccayopi vitthāretabbo vācanāmaggena.)":
        VITTHARA.format(x=cond_name("hetu"), w="", y=cond_name("avigata"), z=VACANAMAGGA),
    "Ekamūlakaṃ.": CHAIN_N.format(n="một", p=PACCAYA) + ".",
    "Dumūlakaṃ.": CHAIN_N.format(n="hai", p=PACCAYA) + ".",
    "Timūlakaṃ.": CHAIN_N.format(n="ba", p=PACCAYA) + ".",
    "Catumūlakaṃ.": CHAIN_N.format(n="bốn", p=PACCAYA) + ".",
    "Hetumūlakaṃ.": CHAIN_FROM.format(c=cond_name("hetu")) + ".",
    ("(Pañcamūlakādikā saṃkhittā. Ekamūlakaṃ, dumūlakaṃ, timūlakaṃ, catumūlakaṃ, pañcamūlakaṃ, sabbamūlakaṃ "
     "asammuyhantena vitthāretabbaṃ.)"):
        f"({ADI.format(x=CHAIN_N.format(n='năm', p=PACCAYA))} "
        f"đã được tóm lược. {cap(_CHAINS_6)} nên được trình bày chi tiết mà không nhầm lẫn.)",
    ("(Ekekassa padassa ekamūlakaṃ, dumūlakaṃ, timūlakaṃ, catumūlakaṃ, pañcamūlakaṃ, sabbamūlakaṃ "
     "asammuyhantena vitthāretabbaṃ. )"):
        f"(Đối với từng thuật ngữ, {_CHAINS_6} nên được trình bày chi tiết mà không nhầm lẫn.)",
    "(Yathā anulome hetupaccayo vitthārito, evaṃ paccanīyepi nahetupaccayo vitthāretabbo.)":
        VITTHARA.format(x=cond_name("hetu"), w=IN_ANULOMA, y=cond_neg_name("hetu"), z=" trong chiều nghịch"),
    ("(Yathā anulome ekekassa padassa ekamūlakaṃ, dumūlakaṃ, timūlakaṃ, catumūlakaṃ, yāva tevīsatimūlakaṃ "
     "evaṃ paccanīyepi vitthāretabbaṃ. )"):
        f"(Như trong chiều thuận, đối với từng thuật ngữ có {_CHAINS_4}, cho đến "
        f"{_chain('tevīsati')}, trong chiều nghịch cũng nên được trình bày chi tiết như vậy.)",
    "(Yathā anulome hetupaccayo vitthārito, evaṃ anulomapaccanīyepi padaṃ vitthāretabbaṃ.)":
        VITTHARA.format(x=cond_name("hetu"), w=IN_ANULOMA, y="từng thuật ngữ", z=" trong chiều thuận rồi nghịch"),
    "Pucchāvāro.": SECTION["Pucchāvāro"] + ".",
    "Niddesavāre tevīsatipaccayā.": f"Trong {low(SECTION['Niddesavāro'])} có hai mươi ba {PACCAYA}.",
}
for _lab, _mode in (("Ka", "anuloma"), ("Kha", "paccanīya"), ("Ga", "anulomapaccanīya"), ("Gha", "paccanīyānuloma")):
    _v = verse_lines(_lab, _mode)
    EXACT_1_00[f"({_lab}) tikañca paṭṭhānavaraṃ dukuttamaṃ,"] = _v[0]
    EXACT_1_00["Dukaṃ tikañceva tikaṃ dukañca;"] = _v[1]
    EXACT_1_00["Tikaṃ tikañceva dukaṃ dukañca,"] = _v[2]
    EXACT_1_00[f"Cha {_mode}mhi nayā sugambhīrāti."] = _v[3]


# ================================================================ line translator
LINE_RE = re.compile(r"^(?P<h>#+ )?(?P<t>.*?)(?P<id> \^[0-9A-Za-z-]+)?$")


def translate_line(line, mode):
    m = LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + translate_heading_text(t) + sid
    if t in EXACT_1_00:
        return EXACT_1_00[t] + sid
    if mode == "1-00":
        if re.match(r"(?:Siyā|[A-Z]\S*paccayā )", t):
            return translate_question_line(t) + sid
        return def_line(t) + sid
    if mode == "body":
        return translate_body_line(t) + sid
    raise ValueError(f"unknown mode {mode}")


def translate_lines(lines, mode):
    out = [translate_line(l, mode) if l.strip() else "" for l in lines]
    text = "\n".join(out).rstrip("\n") + "\n"
    return re.sub(r"\n{3,}", "\n\n", text)


def read_pali(name):
    return unicodedata.normalize("NFC", (PALI_DIR / name).read_text(encoding="utf-8"))


def build_preamble():
    return f"{HOMAGE} ^T-1\n\n# {PITAKA} ^0\n\n## {BOOK_TITLE} ^7-0\n"


def build_1_00():
    return translate_lines(read_pali("1-00-paccaya.md").splitlines(), "1-00")


def preview_pali_lines():
    lines = read_pali("1-01-kusalattika.md").splitlines()
    end = next(i for i, l in enumerate(lines) if l.rstrip().endswith("^" + PREVIEW_LAST_ID))
    return lines[:end + 1]


def build_preview():
    return translate_lines(preview_pali_lines(), "body")


# ================================================================ cross-book asserts
CROSS_BOOK = [
    (HOMAGE, 1), (PITAKA, 1), (HOMAGE, 6), (PITAKA, 6), ("Bộ “Các vấn đề tranh luận” đã hoàn tất.", 5),
    # conditions (pi-5)
    ("làm điều kiện bằng điều kiện gốc rễ", 5), ("làm điều kiện bằng điều kiện đối tượng", 5),
    ("làm điều kiện bằng điều kiện chủ đạo", 5), ("làm điều kiện bằng điều kiện kế cận", 5),
    ("làm điều kiện bằng điều kiện kế cận liền ngay", 5), ("làm điều kiện bằng điều kiện cùng sinh", 5),
    ("điều kiện lẫn nhau", 5), ("làm điều kiện bằng điều kiện thực hành", 5),
    ("làm điều kiện bằng điều kiện dưỡng chất", 5), ("làm điều kiện bằng điều kiện năng lực", 5),
    ("làm điều kiện bằng điều kiện con đường", 5), ("điều kiện", 5),
    ("các hiện tượng thiện trước, trước nữa làm điều kiện bằng điều kiện kế cận cho các hiện tượng thiện sau, sau nữa", 5),
    ("các hiện tượng bất thiện trước, trước nữa", 5),
    ("các hiện tượng không xác định về mặt đạo đức mang tính chức năng trước, trước nữa", 5),
    ("cho các hiện tượng không xác định về mặt đạo đức mang tính chức năng sau, sau nữa", 5),
    ("không xác định về mặt đạo đức thuộc quả của nghiệp", 5), ("không xác định về mặt đạo đức mang tính chức năng", 1),
    ("ý muốn chủ đạo", 5), ("tinh tấn chủ đạo", 5), ("tâm chủ đạo", 5), ("sự thẩm xét chủ đạo", 5),
    ("làm điều trân trọng", 5), ("liền sau", 4), ("liền sau", 5), ("đã sinh ra trước", 5), ("đã mất đi", 5),
    ("gắn liền", 3), ("không gắn liền", 3), ("cùng sinh", 5), ("thực hành", 5),
    # categories, frame
    ("Các hiện tượng thiện", 1), ("Các hiện tượng bất thiện", 1), ("Các hiện tượng không xác định về mặt đạo đức", 1),
    ("sinh khởi", 1), ("Tùy thuộc vào mắt và các hình sắc, sinh khởi", 2), ("sinh khởi tùy thuộc vào điều kiện", 1),
    # matter, aggregates, bases, elements
    ("khối", 1), ("các khối", 2), ("khối thức", 1), ("Bốn yếu tố cơ bản", 1), ("yếu tố cơ bản", 1),
    ("vật chất phái sinh", 1), ("vật chất do tâm sinh ra", 1), ("do chúng sinh ra", 1), ("chỗ dựa", 2),
    ("phần tinh thần và vật chất", 1), ("sự nhập thai", 2), ("thuộc phần bên ngoài", 1),
    ("thức ăn trong vai trò dưỡng chất", 1), ("chúng sinh Vô Tưởng", 6), ("hiện tượng phi vật chất", 1),
    ("thuộc vật chất", 1), ("phi vật chất", 1), ("quả của nghiệp", 1), ("nghiệp thiện", 1), ("chủ ý", 1),
    ("Tâm và các yếu tố đồng hành với tâm sinh khởi khi lấy", 1), ("làm đối tượng", 1),
    ("Vật chất mà yếu tố ý thức dựa vào để vận hành", 2), ("thuộc hiện tại", 1), ("sự chấm dứt", 1),
    ("lĩnh vực mắt", 1), ("lĩnh vực tai", 1), ("lĩnh vực mũi", 1), ("lĩnh vực lưỡi", 1), ("lĩnh vực thân", 1),
    ("lĩnh vực hình sắc", 1), ("lĩnh vực âm thanh", 1), ("lĩnh vực mùi", 1), ("lĩnh vực vị", 1),
    ("lĩnh vực vật xúc chạm", 1),
    ("yếu tố thức qua mắt", 2), ("yếu tố thức qua tai", 2), ("yếu tố thức qua mũi", 2), ("yếu tố thức qua lưỡi", 2),
    ("yếu tố thức qua thân", 2), ("yếu tố ý thức", 2), ("yếu tố ý", 2),
    ("năng lực mắt", 1), ("năng lực tai", 1), ("năng lực mũi", 1), ("năng lực lưỡi", 1), ("năng lực thân", 1),
    ("năng lực sống", 1), ("chi phần của con đường", 1), ("tầng thiền", 1), ("chỗ ở", 2), ("người", 4),
    ("thức ăn", 1),
    # headings and notes
    ("Bộ ba về thiện", 2), ("Bộ ba về quả của nghiệp", 2), ("Bộ ba về những gì do nghiệp tạo ra", 2),
    ("Bộ ba về sự hướng tâm", 2), ("Bộ đôi về vật chất", 2), ("Ma trận bộ ba", 1), ("Ma trận bộ đôi", 1),
    ("Nhóm về gốc rễ", 1), ("Nhóm về ô nhiễm", 1), ("Bộ đôi xen giữa nhỏ", 1), ("Bộ đôi xen giữa lớn", 1),
    ("Chiều thuận", 6), ("Chiều nghịch", 6), ("Phần nêu đề mục", 3), ("Phần giải thích", 4), ("Mục giải thích", 6),
    ("Mục hỏi", 6), ("Phần hỏi đáp", 2), ("Phân tích", 2), ("hòa lẫn với tâm", 1), ("Mục về", 1),
    ("đã được trình bày chi tiết", 2), ("cũng nên được trình bày chi tiết như vậy", 2), ("mục khác", 3),
    ("phương pháp", 3), ("thuật ngữ", 6), ("Phần tụng đọc", 1), ("dị bản", 1), ("khác chính tả", 1),
    ("cần dứt bỏ bằng sự thấy chân lý", 1), ("dẫn đến sự tích lũy", 1),
    ("bị phiền não làm vẩn đục", 1), ("người còn đang tu học", 1), ("cố định theo hướng sai lầm", 1),
    ("lấy con đường làm đối tượng", 1), ("có đối tượng ở nơi bản thân", 1), ("thấy được và có tính va chạm", 1),
    ("xiềng xích", 1), ("nút thắt", 1), ("dòng lũ", 1), ("ách", 1), ("chướng ngại", 1), ("sự hiểu sai lệch", 1),
    ("sự bám víu", 1), ("phiền não", 1), ("sự hân hoan", 1), ("cảm giác", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(d.glob("*.md"))) for b, d in RAILS_DIR.items()}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"cross-book asserts: {len(CROSS_BOOK)} strings found in pi-1..6 rails")


# ================================================================ line checks against the Pāli
FOREIGN = re.compile(r"[āīūṃṅñṭḍṇḷĀĪŪṂṄÑṬḌṆḶfjwzFJWZ]")
ID_TAIL = re.compile(r"\s*\^[0-9A-Za-z-]+\s*$")
BAD = ("là là", ". .", "….", ".…", "?…", ",…", "  ", ":-", '"', "'", " ,", " .", "—", " ?", ",,", "( ", " )",
       "điều kiện điều kiện", "và và")


def _strip(line):
    return ID_TAIL.sub("", re.sub(r"\{[^}]*\}|\[[^\]]*\]", "", line))


def check_lines(pali_lines, vi_text, name):
    pl = [l for l in pali_lines if l.strip()]
    vl = [l for l in vi_text.splitlines() if l.strip()]
    probs = []
    if len(pl) != len(vl):
        probs.append(f"{name}: line count {len(pl)} vs {len(vl)}")
    for i, (p, v) in enumerate(zip(pl, vl), 1):
        pid, vid = re.search(r"\^([0-9A-Za-z-]+)\s*$", p), re.search(r"\^([0-9A-Za-z-]+)\s*$", v)
        if (pid and pid.group(1)) != (vid and vid.group(1)):
            probs.append(f"{name} line {i}: ID {pid and pid.group(1)} vs {vid and vid.group(1)}")
        if (p.count("–") + p.count("—")) != (v.count("–") + v.count("—")):
            probs.append(f"{name} line {i}: dash count {p.count('–')} vs {v.count('–')}")
        sp, sv = _strip(p), _strip(v)
        qp = (sp.count('"') + sp.count("“") + sp.count("”"), sp.count("‘") + sp.count("’"))
        qv = (sv.count("“") + sv.count("”"), sv.count("‘") + sv.count("’"))
        if qp != qv:
            probs.append(f"{name} line {i}: quotes pali {qp} vs vi {qv}")
        want_q = sp.count("?") + len(re.findall(r"(?:^|(?<=\. ))Siyā\b", sp))
        if sv.count("?") != want_q:
            probs.append(f"{name} line {i}: '?' count {sv.count('?')} (want {want_q})")
        hp, hv = re.match(r"#*", p).group(0), re.match(r"#*", v).group(0)
        if hp != hv or (p.startswith("#") and (sp.count("*") != sv.count("*"))):
            probs.append(f"{name} line {i}: heading level / italics differ")
        if re.findall(r"\(\d+\.?\)", sp) != re.findall(r"\(\d+\.?\)", sv):
            probs.append(f"{name} line {i}: digit brackets differ")
        if FOREIGN.search(sv):
            probs.append(f"{name} line {i}: foreign letter {FOREIGN.search(sv).group(0)!r}")
        for b in BAD:
            if b in v:
                probs.append(f"{name} line {i}: bad sequence {b!r}")
        if v != unicodedata.normalize("NFC", v):
            probs.append(f"{name} line {i}: not NFC")
        if "chánh niệm" in v.lower():
            probs.append(f"{name} line {i}: «chánh niệm»")
    return probs


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main():
    check_cross_book()
    allprobs = []
    jobs = [("preamble.md", build_preamble, read_pali("preamble.md").splitlines(), OUT_DIR / "preamble.md"),
            ("1-00-paccaya.md", build_1_00, read_pali("1-00-paccaya.md").splitlines(), OUT_DIR / "1-00-paccaya.md"),
            ("preview-1-01", build_preview, preview_pali_lines(), PREVIEW)]
    for name, builder, pali_lines, out in jobs:
        text = unicodedata.normalize("NFC", builder())
        allprobs += check_lines(pali_lines, text, name)
        _write(out, text)
        segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
        print(f"wrote {out.name}: {len([l for l in text.splitlines() if l.strip()])} non-empty lines, "
              f"{len(text.splitlines())} lines, {segs} segments")
    for p in allprobs[:80]:
        print("PROBLEM", p)
    print("line checks:", "OK" if not allprobs else f"{len(allprobs)} problems")
    sys.exit(1 if allprobs else 0)


if __name__ == "__main__":
    main()
