"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: sample builder (preamble, 1-00-paccaya, 1-01 preview through ^7-2-60)
and the shared formula module.

Later chapter agents IMPORT this file for its fixed strings and slot helpers (CONDITIONS, cname / instr / abl /
nabl / loc, define, CATS / cats, paticca_q / paticca_a, QuestionLine (tr_flow), explanation (tr_expl), count_line,
HEADINGS / heading, MODES, COUNT_GROUPS, PATTHANA_TITLES, NOTE_YATHA, verse, var / var_sp …) and its checks
(dash_ok, quotes_ok, nfc_ok, check_against_pali, write). Importing does not rewrite anything: the outputs are
written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_sample_vi.py
"""
import pathlib
import re
import unicodedata

ROOT = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails")
PALI_DIR = ROOT / "AI_translation/pali/pi-7_split_chapters"
OUT_DIR = ROOT / "AI_translation/vietnamese/pi-7-vietnamese-plain-rails_split_chapters"
RAILS_DIR = ROOT / "0-INBOX/temp/pipeline/pi-7-vi-ai/rails"
PREVIEW = RAILS_DIR / "preview-1-01-rails-vi.md"
FORMULAS_MD = RAILS_DIR / "vi-rails-formulas.md"
RAILS = {b: ROOT / f"AI_translation/vietnamese/pi-{b}-vietnamese-plain-rails_split_chapters" for b in "123456"}
PREVIEW_LINES = 55          # 1-01-kusalattika.md lines 1 … 55 (through ^7-2-60)


def cap(s):
    return s[:1].upper() + s[1:]


def low(s):
    return s[:1].lower() + s[1:]


# ---------------------------------------------------------------------------------------------------------------
# Book frame
# ---------------------------------------------------------------------------------------------------------------
HOMAGE = "Kính lễ Đức Thế Tôn, bậc A-la-hán, bậc Tự Giác Ngộ Hoàn Toàn"   # Namo tassa bhagavato … (pi-1)
H_ABHI = "# Tạng Vi Diệu Pháp"                                           # # Abhidhammapiṭake (pi-1)
H_BOOK = "## Các quan hệ điều kiện"                                      # ## Paṭṭhānapāḷi
BOOK_TITLE = "Các quan hệ điều kiện"                                     # Paṭṭhānapakaraṇaṃ (mid-sentence “…”)
PATTHANA_TITLES = {                                                      # the six paṭṭhānas
    "Tikapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ ba",
    "Dukapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ đôi",
    "Dukatikapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ đôi với bộ ba",
    "Tikadukapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ ba với bộ đôi",
    "Tikatikapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ ba với bộ ba",
    "Dukadukapaṭṭhānaṃ": "Các quan hệ điều kiện theo bộ đôi với bộ đôi",
}
LABEL = {"Ka": "(a)", "Kha": "(b)", "Ga": "(c)", "Gha": "(d)", "Ṅa": "(đ)", "Ca": "(e)", "Cha": "(g)", "Ja": "(h)"}
PE = "…"                                   # …pe… (never «.…» / «….»; a final «.» after …pe… is absorbed)

# ---------------------------------------------------------------------------------------------------------------
# The 24 conditions and their case forms
# ---------------------------------------------------------------------------------------------------------------
CONDITIONS = [
    ("hetu", "gốc rễ"), ("ārammaṇa", "đối tượng"), ("adhipati", "chủ đạo"), ("anantara", "kế cận"),
    ("samanantara", "kế cận liền ngay"), ("sahajāta", "cùng sinh"), ("aññamañña", "lẫn nhau"),
    ("nissaya", "nương tựa"), ("upanissaya", "nương tựa mạnh mẽ"), ("purejāta", "sinh trước"),
    ("pacchājāta", "sinh sau"), ("āsevana", "thực hành"), ("kamma", "nghiệp"), ("vipāka", "quả của nghiệp"),
    ("āhāra", "dưỡng chất"), ("indriya", "năng lực"), ("jhāna", "tầng thiền"), ("magga", "con đường"),
    ("sampayutta", "gắn liền"), ("vippayutta", "không gắn liền"), ("atthi", "hiện diện"), ("natthi", "vắng mặt"),
    ("vigata", "đã mất đi"), ("avigata", "chưa mất đi"),
]
COND = dict(CONDITIONS)


def cname(stem):                 # Xpaccayo (name, also a heading «Điều kiện X»)
    return f"điều kiện {COND[stem]}"


def instr(stem):                 # Xpaccayena «bằng điều kiện X»
    return f"bằng {cname(stem)}"


def abl(stem):                   # Xpaccayā «do điều kiện X»
    return f"do {cname(stem)}"


def nabl(stem):                  # naXpaccayā / noXpaccayā «không do điều kiện X»
    return f"không do {cname(stem)}"


def loc(stem):                   # count-line locative Hetuyā «trường hợp điều kiện gốc rễ»
    return f"trường hợp {cname(stem)}"


def cond_word(word):
    """Pāli condition word (any case form ending -paccayo/-paccayā/-paccayoti, with or without na-/no-) → (stem, neg)."""
    w = low(word)
    m = re.fullmatch(r"(.+?)paccay(?:o|ā|oti|opi)", w)
    if not m:
        raise ValueError(word)
    s = m.group(1)
    if s in COND:
        return s, False
    for pre in ("na", "no"):
        if s.startswith(pre) and s[len(pre):] in COND:
            return s[len(pre):], True
    raise ValueError(word)


VI_NUM = {1: "một", 2: "hai", 3: "ba", 4: "bốn", 5: "năm", 6: "sáu", 7: "bảy", 8: "tám", 9: "chín", 10: "mười",
          11: "mười một", 12: "mười hai", 13: "mười ba", 14: "mười bốn", 15: "mười lăm", 16: "mười sáu",
          17: "mười bảy", 18: "mười tám", 19: "mười chín", 20: "hai mươi", 21: "hai mươi mốt", 22: "hai mươi hai",
          23: "hai mươi ba", 24: "hai mươi bốn", 25: "hai mươi lăm"}
PALI_NUM = {"eka": 1, "ekaṃ": 1, "dve": 2, "tīṇi": 3, "cattāri": 4, "pañca": 5, "cha": 6, "satta": 7, "aṭṭha": 8,
            "nava": 9, "dasa": 10, "ekādasa": 11, "dvādasa": 12, "terasa": 13, "cuddasa": 14, "pannarasa": 15,
            "soḷasa": 16, "sattarasa": 17, "aṭṭhārasa": 18, "ekūnavīsati": 19, "vīsati": 20, "ekavīsati": 21,
            "bāvīsati": 22, "tevīsati": 23, "catuvīsati": 24}


def count_line(stems, n):
    """Hetuyā nava = Trường hợp điều kiện gốc rễ có chín; a run: «Trường hợp các điều kiện A, B … và Z có N»."""
    num = VI_NUM[n] if isinstance(n, int) else VI_NUM[PALI_NUM[n]]
    if len(stems) == 1:
        return f"{cap(loc(stems[0]))} có {num}"
    names = [COND[s] for s in stems]
    return f"Trường hợp các điều kiện {', '.join(names[:-1])} và {names[-1]} có {num}"


# ---------------------------------------------------------------------------------------------------------------
# Headings, modes, count groups
# ---------------------------------------------------------------------------------------------------------------
MODES = {
    "Dhammānulome": "Chiều thuận theo hiện tượng",
    "Paccayānulomaṃ": "Chiều thuận theo điều kiện",
    "Paccayapaccanīyaṃ": "Chiều nghịch theo điều kiện",
    "Paccayānulomapaccanīyaṃ": "Chiều thuận rồi nghịch theo điều kiện",
    "Paccayapaccanīyānulomaṃ": "Chiều nghịch rồi thuận theo điều kiện",
    "Anulomaṃ": "Chiều thuận",
    "Paccanīyaṃ": "Chiều nghịch",
}
VARA = {
    "Pucchāvāro": "Mục hỏi", "Niddesavāro": "Mục giải thích", "Vibhaṅgavāro": "Mục phân tích",
    "Saṅkhyāvāro": "Mục đếm số", "Paṭiccavāro": "Mục về sự tùy thuộc", "Sahajātavāro": "Mục về sự cùng sinh",
    "Paccayavāro": "Mục về sự làm điều kiện", "Nissayavāro": "Mục về sự nương tựa",
    "Saṃsaṭṭhavāro": "Mục về sự hòa lẫn", "Sampayuttavāro": "Mục về sự gắn liền", "Pañhāvāro": "Mục hỏi đáp",
}
MULAKA = {"Ekamūlakaṃ": "Chuỗi một điều kiện", "Dumūlakaṃ": "Chuỗi hai điều kiện", "Timūlakaṃ": "Chuỗi ba điều kiện",
          "Catumūlakaṃ": "Chuỗi bốn điều kiện", "Pañcamūlakaṃ": "Chuỗi năm điều kiện",
          "Sabbamūlakaṃ": "Chuỗi tất cả các điều kiện",
          "Dumūlakādi": "Chuỗi hai điều kiện và các mục khác",
          "Pañcamūlakādikā": "Chuỗi năm điều kiện và các mục khác",
          "Tevīsatimūlakaṃ": "Chuỗi hai mươi ba điều kiện"}


def mulaka_of(stem, adi=False):  # Hetumūlakaṃ «Chuỗi khởi đầu bằng điều kiện gốc rễ» (+ «và các mục khác»)
    return f"Chuỗi khởi đầu bằng {cname(stem)}" + (" và các mục khác" if adi else "")


COUNT_GROUPS = {"Dukaṃ": "Bộ đôi", "Tikaṃ": "Bộ ba", "Catukkaṃ": "Bộ bốn", "Pañcakaṃ": "Bộ năm", "Chakkaṃ": "Bộ sáu",
                "Sattakaṃ": "Bộ bảy", "Aṭṭhakaṃ": "Bộ tám", "Navakaṃ": "Bộ chín", "Dasakaṃ": "Bộ mười",
                "Ekādasakaṃ": "Bộ mười một", "Dvādasakaṃ": "Bộ mười hai"}
PADA = {   # <X>padaṃ «Thuật ngữ X»
    "Kusalapadaṃ": "Thuật ngữ thiện", "Akusalapadaṃ": "Thuật ngữ bất thiện",
    "Abyākatapadaṃ": "Thuật ngữ không xác định về mặt đạo đức",
    "Kusalābyākatapadaṃ": "Thuật ngữ thiện và không xác định về mặt đạo đức",
    "Akusalābyākatapadaṃ": "Thuật ngữ bất thiện và không xác định về mặt đạo đức",
    "Kusalākusalapadaṃ": "Thuật ngữ thiện và bất thiện",
    "Kusalākusalābyākatapadaṃ": "Thuật ngữ thiện, bất thiện và không xác định về mặt đạo đức",
}
HEADINGS = {
    "(Paṭhamo bhāgo)": "(Phần thứ nhất)",
    "Paccayuddeso": "Phần nêu đề mục các điều kiện",
    "Paccayaniddeso": "Phần giải thích các điều kiện",
    "Kusalattikaṃ": "Bộ ba về thiện",
    "Suddhaṃ": "Đơn thuần",
    "Anantara-samanantarapaccayā": f"{cap(cname('anantara'))} và {cname('samanantara')}",
    "Hetumūlakaṃ": mulaka_of("hetu"),
    "Ārammaṇamūlakādi": mulaka_of("ārammaṇa", adi=True),
    **PATTHANA_TITLES, **MODES, **VARA, **MULAKA, **COUNT_GROUPS, **PADA,
}


def heading(text):
    """Heading text (no #s, no block ID) → Vietnamese; keeps *italics*, a leading (n) / (n.), and a Pāli dash."""
    star = text.startswith("*") and text.endswith("*")
    t = text.strip("*")
    num = ""
    if m := re.fullmatch(r"(\(\d+\.?\) )(.+)", t):
        num, t = m.group(1), m.group(2)
    if " – " in t:
        a, b = t.split(" – ")
        out = f"{heading(a)} – {low(heading(b))}"
    elif t in HEADINGS:
        out = HEADINGS[t]
    else:
        out = cap(cname(cond_word(t)[0]))
    out = num + out
    return f"*{out}*" if star else out


CLOSING = {   # closing lines inside a segment
    "Paccayaniddeso.": "Phần giải thích các điều kiện.",
    "Hetupaccayavāro.": f"Mục về {cname('hetu')}.",
    "Ekamūlakaṃ.": "Chuỗi một điều kiện.", "Dumūlakaṃ.": "Chuỗi hai điều kiện.",
    "Timūlakaṃ.": "Chuỗi ba điều kiện.", "Catumūlakaṃ.": "Chuỗi bốn điều kiện.",
    "Hetumūlakaṃ.": mulaka_of("hetu") + ".",
    "Pucchāvāro.": "Mục hỏi.",
    "Niddesavāre tevīsatipaccayā.": "Trong mục giải thích có hai mươi ba điều kiện.",
}

# ---------------------------------------------------------------------------------------------------------------
# Categories and the dependent-arising (Paṭiccavāra) frame
# ---------------------------------------------------------------------------------------------------------------
CATS = {"kusal": "thiện", "akusal": "bất thiện", "abyākat": "không xác định về mặt đạo đức"}
CATEGORIES = [   # approved category words (for the formula file)
    ("kusala", "thiện"), ("akusala", "bất thiện"), ("abyākata", "không xác định về mặt đạo đức"),
    ("dhamma", "hiện tượng"), ("khandha", "khối"), ("mahābhūta", "yếu tố cơ bản"), ("vatthu", "chỗ dựa"),
    ("cittasamuṭṭhāna", "do tâm sinh ra"), ("kaṭattārūpa", "vật chất do nghiệp đã tạo sinh ra"),
    ("upādārūpa", "vật chất phái sinh"), ("vipāka", "quả của nghiệp"),
    ("vipākābyākata", "không xác định về mặt đạo đức thuộc quả của nghiệp"),
    ("kiriyābyākata", "không xác định về mặt đạo đức mang tính chức năng"),
    ("cittacetasikā", "tâm và các yếu tố đồng hành với tâm"), ("taṃsampayuttaka", "gắn liền với nó"),
    ("rūpī / arūpī", "thuộc vật chất / phi vật chất"), ("nāmarūpa", "phần tinh thần và vật chất"),
]


def cats(stems):
    """['kusal', 'abyākat'] → «hiện tượng thiện và hiện tượng không xác định về mặt đạo đức»."""
    parts = [f"hiện tượng {CATS[s]}" for s in stems]
    return parts[0] if len(parts) == 1 else f"{', '.join(parts[:-1])} và {parts[-1]}"


def paticca_a(acc, nom, conds):   # Kusalaṃ dhammaṃ paṭicca kusalo dhammo uppajjati hetupaccayā
    return f"Tùy thuộc vào {cats(acc)} mà {cats(nom)} sinh khởi {conds}"


def paticca_q(acc, nom, conds):   # Siyā kusalaṃ dhammaṃ paṭicca kusalo dhammo uppajjeyya hetupaccayā
    return f"Phải chăng tùy thuộc vào {cats(acc)} mà {cats(nom)} có thể sinh khởi {conds}?"


TOK = re.compile(r"""
  (?P<Q>[Ss]iyā)(?=\ )
 |(?P<ACC>(?:(?:[Kk]usal|[Aa]kusal|[Aa]byākat)(?:aṃ|añca)\ )+dhammaṃ\ paṭicca)
 |(?P<NOM>(?:(?:kusal|akusal|abyākat)o\ (?:ca\ )?)+(?:dhammo|dhammā)\ (?:uppajjeyyuṃ|uppajjeyya|uppajjanti|uppajjati))
 |(?P<ABL>[A-Za-zāīūṃṅñṭḍṇḷ]+paccayā)
 |(?P<PE>…pe…)
 |(?P<ELL>…)
 |(?P<SP>\ +)
 |(?P<DOT>\.)
""", re.X)


def tr_flow(p):
    """A Siyā question line / Paṭicca head / bare condition chain, token by token (fragments cut by … / …pe… keep
    their place: «tùy thuộc vào X…», «mà Y có thể sinh khởi…», «do điều kiện Z…»)."""
    out, last, question, pos = "", None, False, 0
    while pos < len(p):
        m = TOK.match(p, pos)
        if not m:
            raise ValueError(f"cannot tokenise at {p[pos:pos + 40]!r} in {p[:60]!r}")
        pos = m.end()
        kind, t = m.lastgroup, m.group(0)
        if kind == "SP":
            if out and not out.endswith(" "):
                out += " "
            continue
        if kind in ("PE", "ELL"):
            out = out.rstrip() + PE
            last = "ELL"
            continue
        if kind == "DOT":
            out = out.rstrip()
            if question:
                out += "?"
            elif last != "ELL":
                out += "."
            question = False
            last = "DOT"
            continue
        if kind == "Q":
            out += "Phải chăng" if t[0] == "S" else "phải chăng"
            question = True
        elif kind == "ACC":
            stems = re.findall(r"(akusal|kusal|abyākat)(?:aṃ|añca)", t.lower())
            out += ("Tùy thuộc vào " if t[0].isupper() and not question else "tùy thuộc vào ") + cats(stems)
        elif kind == "NOM":
            stems = re.findall(r"(akusal|kusal|abyākat)o", t)
            verb = "có thể sinh khởi" if "uppajjey" in t else "sinh khởi"
            out += f"mà {cats(stems)} {verb}"
        elif kind == "ABL":
            stem, neg = cond_word(t)
            v = nabl(stem) if neg else abl(stem)
            if last == "ABL" and out.endswith(" "):
                out = out[:-1] + ", "
            out += cap(v) if t[0].isupper() else v
        last = kind
    return out.rstrip()


# --- the explanation after the Pāli dash (Paṭiccavāra answers) ---------------------------------------------------
MODS = {"kusalaṃ": "thiện", "kusale": "thiện", "akusalaṃ": "bất thiện", "akusale": "bất thiện",
        "vipākābyākataṃ": "không xác định về mặt đạo đức thuộc quả của nghiệp",
        "kiriyābyākataṃ": "không xác định về mặt đạo đức mang tính chức năng",
        "bāhiraṃ": "thuộc phần bên ngoài", "āhārasamuṭṭhānaṃ": "do dưỡng chất sinh ra",
        "utusamuṭṭhānaṃ": "do thời tiết sinh ra", "asaññasattānaṃ": "ở chúng sinh Vô Tưởng"}
NUMS = {"ekaṃ": "một", "eko": "một", "tayo": "ba", "dve": "hai"}
NOUNS = {"khandhaṃ": ("khối", False), "khandhe": ("khối", True), "khandhā": ("khối", True),
         "khandho": ("khối", False), "mahābhūtaṃ": ("yếu tố cơ bản", False), "mahābhūte": ("yếu tố cơ bản", True),
         "mahābhūtā": ("yếu tố cơ bản", True), "vatthu": ("chỗ dựa", False), "vatthuṃ": ("chỗ dựa", False)}
PRODUCTS = [("cittasamuṭṭhānañca rūpaṃ", True, "vật chất do tâm sinh ra"),
            ("kaṭattā ca rūpaṃ", True, "vật chất do nghiệp đã tạo sinh ra"),
            ("vatthu ca", True, "chỗ dựa"),
            ("cittasamuṭṭhānaṃ rūpaṃ", False, "vật chất do tâm sinh ra"),
            ("kaṭattārūpaṃ", False, "vật chất do nghiệp đã tạo sinh ra"),
            ("upādārūpaṃ", False, "vật chất phái sinh")]
TIME = {"paṭisandhikkhaṇe": "khoảnh khắc kết nối tái sinh", "okkantikkhaṇe": "khoảnh khắc nhập thai"}


def np_vi(p):
    """Pāli noun phrase of a Paṭiccavāra explanation → Vietnamese ([num] [các] noun [modifiers])."""
    if m := re.fullmatch(r"(.+?) ca (.+?) ca", p):            # kusale khandhe ca mahābhūte ca
        return f"{np_vi(m.group(1))} và {np_vi(m.group(2))}"
    words = p.split(" ")
    mods, num, noun = [], None, None
    for w in words:
        if w.rstrip("…") in MODS:
            mods.append((MODS[w.rstrip("…")], w.endswith("…")))
        elif w in NUMS:
            num = NUMS[w]
        elif w in NOUNS:
            noun = NOUNS[w]
        else:
            raise ValueError(f"unknown word {w!r} in {p!r}")
    head = f"{num} {noun[0]}" if num else (f"các {noun[0]}" if noun[1] else noun[0])
    if mods:
        m_txt = ""
        for i, (v, ell) in enumerate(mods):
            m_txt += v + (PE + " " if ell else (" hay " if i < len(mods) - 1 else ""))
        head += " " + m_txt.strip()
    return head


def products_vi(p):
    """What arises: «ba khối và vật chất do tâm sinh ra», «vật chất do tâm sinh ra, vật chất phái sinh» …"""
    items, rest = [], p
    while rest:
        for pali, with_ca, vi in PRODUCTS:
            if rest.startswith(pali):
                items.append((with_ca, vi))
                rest = rest[len(pali):].lstrip()
                break
        else:
            m = re.match(r"(?:(ekaṃ|eko|tayo|dve) )?(\S+)", rest)
            items.append((False, np_vi(m.group(0))))
            rest = rest[m.end():].lstrip()
    out = items[0][1]
    for with_ca, vi in items[1:]:
        out += (" và " if with_ca else ", ") + vi
    return out


def clause_vi(c):
    """One clause: [time] X paṭicca Y → «[time, ]tùy thuộc vào X mà có Y»; a cut clause keeps its «…»."""
    time = ""
    first = c.split(" ", 1)[0]
    if first in TIME:
        time, c = TIME[first] + ", ", c.split(" ", 1)[1]
    acc, rest = c.split(" paṭicca", 1)
    if rest.startswith("…"):
        return f"{time}tùy thuộc vào {np_vi(acc)}{PE}"
    return f"{time}tùy thuộc vào {np_vi(acc)} mà có {products_vi(rest.strip())}"


def tr_expl(e):
    """The explanation after the dash: clauses split at «, » and «; » (kept), final «.» or «….» kept as «.» / «…»."""
    end = "."
    if e.endswith("…."):
        e, end = e[:-1], ""
    elif e.endswith("."):
        e = e[:-1]
    parts = re.split(r"(, |; )", e)
    return "".join(p if p in (", ", "; ") else clause_vi(p) for p in parts) + end


NOTES = {   # fixed notes in brackets
    "(Anantarampi samanantarampi ārammaṇapaccayasadisaṃ.)":
        f"({cap(cname('anantara'))} và {cname('samanantara')} cũng giống như {cname('ārammaṇa')}.)",
    "(Nissayapaccayaṃ sahajātapaccayasadisaṃ.)": f"({cap(cname('nissaya'))} giống như {cname('sahajāta')}.)",
    "(Upanissayapaccayaṃ ārammaṇapaccayasadisaṃ.)": f"({cap(cname('upanissaya'))} giống như {cname('ārammaṇa')}.)",
}


def sentence_1_01(s):
    if s in NOTES:
        return NOTES[s]
    if re.fullmatch(r"\(\d+\)", s):
        return s
    head, expl = s.split(" – ", 1)
    return f"{tr_flow(head)} – {tr_expl(expl)}"


def tr_line_1_01(body):
    parts = re.split(r"(?<=[.)]) (?=[A-ZĀĪŪ(])", body)
    return " ".join(sentence_1_01(x) for x in parts)


# ---------------------------------------------------------------------------------------------------------------
# The definition frame (1-00 Paccayaniddeso): «A làm điều kiện bằng điều kiện X cho B»
# ---------------------------------------------------------------------------------------------------------------
SENSE = [("cakkhu", "cakkh", "cakkhu", "mắt", "rūp", "hình sắc"), ("sota", "sot", "sot", "tai", "sadd", "âm thanh"),
         ("ghāna", "ghān", "ghān", "mũi", "gandh", "mùi"), ("jivhā", "jivh", "jivh", "lưỡi", "ras", "vị"),
         ("kāya", "kāy", "kāy", "thân", "phoṭṭhabb", "vật xúc chạm")]
SUBJ, OBJ = {}, {}
for vin, ay, ind, vi, obj_p, obj_vi in SENSE:
    SUBJ[f"{vin}viññāṇadhātu taṃsampayuttakā ca dhammā"] = f"yếu tố thức qua {vi} và các hiện tượng gắn liền với nó"
    SUBJ[f"{ay}āyatanaṃ"] = f"lĩnh vực {vi}"
    SUBJ[f"{ind}indriyaṃ"] = f"năng lực {vi}"
    SUBJ[f"{obj_p}āyatanaṃ"] = f"lĩnh vực {obj_vi}"
    OBJ[f"{vin}viññāṇadhātuyā taṃsampayuttakānañca dhammānaṃ"] = f"cho yếu tố thức qua {vi} và cho các hiện tượng gắn liền với nó"
SUBJ["cakkhundriyaṃ"] = SUBJ.pop("cakkhuindriyaṃ")
SUBJ["sotindriyaṃ"] = SUBJ.pop("sotindriyaṃ")
SUBJ["ghāṇaviññāṇadhātu taṃsampayuttakā ca dhammā"] = SUBJ["ghānaviññāṇadhātu taṃsampayuttakā ca dhammā"]  # slip (^7-1-5)
SUBJ.update({
    "hetū": "các gốc rễ",
    "rūpāyatanaṃ saddāyatanaṃ gandhāyatanaṃ rasāyatanaṃ phoṭṭhabbāyatanaṃ":
        "lĩnh vực hình sắc, lĩnh vực âm thanh, lĩnh vực mùi, lĩnh vực vị và lĩnh vực vật xúc chạm",
    "sabbe dhammā": "tất cả các hiện tượng",
    "chandādhipati": "yếu tố chủ đạo là ý muốn", "vīriyādhipati": "yếu tố chủ đạo là tinh tấn",
    "cittādhipati": "yếu tố chủ đạo là tâm", "vīmaṃsādhipati": "yếu tố chủ đạo là sự thẩm xét",
    "manodhātu taṃsampayuttakā ca dhammā": "yếu tố ý và các hiện tượng gắn liền với nó",
    "cattāro khandhā arūpino": "bốn khối phi vật chất",
    "cattāro mahābhūtā": "bốn yếu tố cơ bản",
    "okkantikkhaṇe nāmarūpaṃ": "khoảnh khắc nhập thai, phần tinh thần và vật chất",
    "cittacetasikā dhammā": "các hiện tượng tâm và các yếu tố đồng hành với tâm",
    "mahābhūtā": "các yếu tố cơ bản",
    "rūpino dhammā": "các hiện tượng thuộc vật chất", "arūpino dhammā": "các hiện tượng phi vật chất",
    "utubhojanampi": "thời tiết và thức ăn cũng", "puggalopi": "người cũng", "senāsanampi": "chỗ ở cũng",
    "pacchājātā cittacetasikā dhammā": "các hiện tượng tâm và các yếu tố đồng hành với tâm sinh ra sau",
    "kusalākusalaṃ kammaṃ": "nghiệp thiện và bất thiện",
    "cetanā": "chủ ý",
    "vipākā cattāro khandhā arūpino": "bốn khối phi vật chất là quả của nghiệp",
    "kabaḷīkāro {kabaḷiṅkāro (ka. sī. syā.)} āhāro": None,   # filled below (needs var_sp)
    "arūpino āhārā": "các dưỡng chất phi vật chất",
    "rūpajīvitindriyaṃ": "năng lực sống thuộc vật chất",
    "arūpino indriyā": "các năng lực phi vật chất",
    "jhānaṅgāni": "các chi phần của tầng thiền", "maggaṅgāni": "các chi phần của con đường",
    "samanantaraniruddhā cittacetasikā dhammā":
        "các hiện tượng tâm và các yếu tố đồng hành với tâm đã chấm dứt liền ngay trước đó",
    "samanantaravigatā cittacetasikā dhammā":
        "các hiện tượng tâm và các yếu tố đồng hành với tâm đã mất đi liền ngay trước đó",
})
PURIMA = {"kusalā": "thiện", "akusalā": "bất thiện", "abyākatā": "không xác định về mặt đạo đức",
          "kiriyābyākatā": "không xác định về mặt đạo đức mang tính chức năng"}
for k, v in PURIMA.items():   # Purimā purimā X dhammā … pacchimānaṃ pacchimānaṃ Y dhammānaṃ (pi-5)
    SUBJ[f"purimā purimā {k} dhammā"] = f"các hiện tượng {v} trước, trước nữa"
    OBJ[f"pacchimānaṃ pacchimānaṃ {k[:-1]}ānaṃ dhammānaṃ"] = f"cho các hiện tượng {v} sau, sau nữa"
ASSOC = {"hetu": "gốc rễ", "chanda": "ý muốn", "vīriya": "tinh tấn", "citta": "tâm", "vīmaṃsa": "sự thẩm xét",
         "jhāna": "tầng thiền", "magga": "con đường"}
for k, v in ASSOC.items():
    OBJ[f"{k}sampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ"] = \
        f"cho các hiện tượng gắn liền với {v} và cho vật chất do nó sinh ra"
OBJ.update({
    "sampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ": "cho các hiện tượng gắn liền và cho vật chất do nó sinh ra",
    "manodhātuyā taṃsampayuttakānañca dhammānaṃ": "cho yếu tố ý và cho các hiện tượng gắn liền với nó",
    "manoviññāṇadhātuyā taṃsampayuttakānañca dhammānaṃ": "cho yếu tố ý thức và cho các hiện tượng gắn liền với nó",
    "manodhātuyā ca manoviññāṇadhātuyā ca taṃsampayuttakānañca dhammānaṃ":
        "cho yếu tố ý, cho yếu tố ý thức và cho các hiện tượng gắn liền với nó",
    "aññamaññaṃ": "cho nhau",
    "cittasamuṭṭhānānaṃ rūpānaṃ": "cho vật chất do tâm sinh ra",
    "upādārūpānaṃ": "cho vật chất phái sinh",
    "arūpīnaṃ dhammānaṃ": "cho các hiện tượng phi vật chất", "rūpīnaṃ dhammānaṃ": "cho các hiện tượng thuộc vật chất",
    "purejātassa imassa kāyassa": "cho thân này đã sinh ra trước",
    "vipākānaṃ khandhānaṃ kaṭattā ca rūpānaṃ": "cho các khối là quả của nghiệp và cho vật chất do nghiệp đã tạo sinh ra",
    "imassa kāyassa": "cho thân này",
    "kaṭattārūpānaṃ": "cho vật chất do nghiệp đã tạo sinh ra",
    "paṭuppannānaṃ cittacetasikānaṃ dhammānaṃ":
        "cho các hiện tượng tâm và các yếu tố đồng hành với tâm thuộc hiện tại",
})

SIGLA = {"ka.": "Ka.", "sī.": "Sī.", "syā.": "Syā.", "pī.": "Pī."}
SPELLING_ONLY = {"kabaḷiṅkāro"}       # variants that differ only in spelling


def var(sigla, word):                  # form variant
    return f"[dị bản ({sigla}): {word}]"


def var_sp(sigla, word):               # spelling-only variant
    return f"[khác chính tả ({sigla}): {word}]"


def variant(braced):
    """{word (ka. sī.)} → [dị bản (Ka., Sī.): word] / [khác chính tả (…): word] (pi-1 … pi-6 bracket style)."""
    m = re.fullmatch(r"\{(.+?) \((.+?)\)\}", braced)
    word, sig = m.group(1), ", ".join(SIGLA[s] for s in m.group(2).split())
    return var_sp(sig, word) if word in SPELLING_ONLY else var(sig, word)


SUBJ["kabaḷīkāro {kabaḷiṅkāro (ka. sī. syā.)} āhāro"] = \
    f"thức ăn {variant('{kabaḷiṅkāro (ka. sī. syā.)}')} trong vai trò dưỡng chất"   # pi-1 «thức ăn trong vai trò dưỡng chất»
SUBJ["kabaḷīkāro āhāro"] = "thức ăn trong vai trò dưỡng chất"
DEF_HEAD = "{name} – "                 # Xpaccayoti – (the term defined)


def define(subj, stem, obj=None, var_txt=""):
    """The definition frame: «A làm điều kiện bằng điều kiện X cho B» (paccayo «làm điều kiện»)."""
    return f"{subj} làm điều kiện {instr(stem)}" + (f" {obj}" if obj else "") + var_txt


YAM_LEAD = {"Yaṃ yaṃ dhammaṃ ārabbha": "Lấy bất cứ hiện tượng nào làm đối tượng",
            "Yaṃ yaṃ dhammaṃ garuṃ katvā": "Lấy bất cứ hiện tượng nào làm điều trân trọng",
            "Yesaṃ yesaṃ dhammānaṃ anantarā": "Ngay sau bất cứ hiện tượng nào",
            "Yesaṃ yesaṃ dhammānaṃ samanantarā": "Liền sau bất cứ hiện tượng nào"}
YAM_TAIL = " ye ye dhammā uppajjanti cittacetasikā dhammā, te te dhammā tesaṃ tesaṃ dhammānaṃ"


def yam_frame(lead, stem):
    """Yaṃ yaṃ … ye ye dhammā uppajjanti cittacetasikā dhammā, te te dhammā tesaṃ tesaṃ dhammānaṃ Xpaccayena paccayo."""
    return (f"{lead} mà những hiện tượng sinh khởi, tức các hiện tượng tâm và các yếu tố đồng hành với tâm, "
            f"thì chính những hiện tượng đó làm điều kiện {instr(stem)} cho những hiện tượng sinh khởi ấy")


YAM_RUPA = ("Yaṃ rūpaṃ nissāya manodhātu ca manoviññāṇadhātu ca vattanti, taṃ rūpaṃ",
            "Nương tựa vào vật chất nào mà yếu tố ý và yếu tố ý thức vận hành, thì vật chất ấy")


def def_sentence(s):
    """One definition sentence (without its final «.») → Vietnamese (without «.»)."""
    for lead, vi in YAM_LEAD.items():
        if s.startswith(lead + YAM_TAIL):
            stem = cond_word(s.split()[-2].replace("paccayena", "paccayo"))[0]
            return yam_frame(vi, stem)
    pre = ""
    if s.startswith(YAM_RUPA[0] + " "):
        pre, s = YAM_RUPA[1] + " ", s[len(YAM_RUPA[0]) + 1:]
    if m := re.fullmatch(r"(.+?) kiñci kāle( \{[^}]*\})? (\S+)paccayena paccayo, kiñci kāle na \3paccayena paccayo", s):
        h, stem = m.group(1), cond_word(m.group(3) + "paccayo")[0]
        vt = " " + variant(m.group(2).strip()) if m.group(2) else ""
        if low(h) in OBJ:                              # no subject (^7-1-10): «Đối với B, có lúc …»
            b = OBJ[low(h)].replace("cho ", "", 1).replace(" và cho ", " và ").replace(", cho ", ", ")
            return (f"Đối với {b}, có lúc làm điều kiện {instr(stem)}, "
                    f"có lúc không làm điều kiện {instr(stem)}")
        subj, obj = split_so(h)
        return (f"{subj} có lúc{vt} làm điều kiện {instr(stem)} {obj}, "
                f"có lúc không làm điều kiện {instr(stem)}")
    m = re.fullmatch(r"(.+?) (\S+)paccayena paccayo( \{[^}]*\})?", s)
    h, stem = m.group(1), cond_word(m.group(2) + "paccayo")[0]
    vt = " " + variant(m.group(3).strip()) if m.group(3) else ""
    some = False
    if h.endswith(" kesañci"):                         # «cho một số …»
        h, some = h[:-len(" kesañci")], True
    if pre:
        subj, obj = "", OBJ[h]
    else:
        subj, obj = split_so(h)
    if some:
        obj = obj.replace("cho các ", "cho một số ", 1)
    out = define(subj, stem, obj, vt)
    if pre:
        out = pre + out.lstrip()
    return out


def split_so(h):
    """Split «subject object» by the longest known object at the end (or none)."""
    for k in sorted(OBJ, key=len, reverse=True):
        if h.endswith(" " + k):
            subj = h[:-len(k) - 1]
            return subj_vi(subj), OBJ[k]
    return subj_vi(h), None


def subj_vi(p):
    v = SUBJ.get(low(p))
    if v is None:
        raise ValueError(f"unknown subject {p!r}")
    return cap(v) if p[0].isupper() else v


def tr_def_line(body):
    """A Paccayaniddesa line: optional «Xpaccayoti – », then sentences split at «. » + capital."""
    out = ""
    if m := re.match(r"(\S+paccayoti) – ", body):
        out = f"{cap(cname(cond_word(m.group(1))[0]))} – "
        body = body[m.end():]
    sents = re.split(r"(?<=\.) (?=[A-ZĀĪŪ])", body)
    res = []
    for s in sents:
        if s in CLOSING:
            res.append(CLOSING[s])
        else:
            res.append(def_sentence(s[:-1]) + ".")
    return out + " ".join(res)


# ---------------------------------------------------------------------------------------------------------------
# Notes, verse, list line (1-00 Pucchāvāra)
# ---------------------------------------------------------------------------------------------------------------
def NOTE_YATHA(done, todo, where_done="", where_todo="", recit=False):
    """(Yathā [anulome] X vitthārito, evaṃ [paccanīyepi] Y(pi) vitthāretabbo [vācanāmaggena].)"""
    wd = f" trong {low(where_done)}" if where_done else ""
    wt = f" trong {low(where_todo)}" if where_todo else ""
    rc = " theo lối tụng đọc" if recit else ""
    return f"(Cũng như {done} đã được trình bày chi tiết{wd}, {todo} cũng nên được trình bày chi tiết như vậy{wt}{rc}.)"


SERIES5 = "chuỗi một điều kiện, chuỗi hai điều kiện, chuỗi ba điều kiện, chuỗi bốn điều kiện, chuỗi năm điều kiện"
VERSE_MODE = {"anulomamhi": "trong chiều thuận", "paccanīyamhi": "trong chiều nghịch",
              "anulomapaccanīyamhi": "trong chiều thuận rồi nghịch",
              "paccanīyānulomamhi": "trong chiều nghịch rồi thuận"}


def verse(label, mode):
    """(Ka) tikañca paṭṭhānavaraṃ dukuttamaṃ, / Dukaṃ tikañceva tikaṃ dukañca; / Tikaṃ tikañceva dukaṃ dukañca, /
    Cha <mode>mhi nayā sugambhīrāti."""
    return [f"{LABEL[label]} Quan hệ điều kiện cao quý theo bộ ba, bộ đôi tối thượng,",
            "Bộ đôi với bộ ba và bộ ba với bộ đôi;",
            "Bộ ba với bộ ba và bộ đôi với bộ đôi,",
            f"Sáu phương pháp {VERSE_MODE[mode]} vô cùng sâu xa."]


FIXED = {
    "(Yathā hetupaccayo vitthārito, evaṃ ārammaṇapaccayopi vitthāretabbo vācanāmaggena.)":
        NOTE_YATHA(cname("hetu"), cname("ārammaṇa"), recit=True),
    "(Yathā hetupaccayo vitthārito, evaṃ avigatapaccayopi vitthāretabbo vācanāmaggena.)":
        NOTE_YATHA(cname("hetu"), cname("avigata"), recit=True),
    "(Pañcamūlakādikā saṃkhittā. Ekamūlakaṃ, dumūlakaṃ, timūlakaṃ, catumūlakaṃ, pañcamūlakaṃ, sabbamūlakaṃ "
    "asammuyhantena vitthāretabbaṃ.)":
        f"({MULAKA['Pañcamūlakādikā']} đã được tóm lược. {cap(SERIES5)}, chuỗi tất cả các điều kiện nên được "
        f"trình bày chi tiết một cách không nhầm lẫn.)",
    "(Ekekassa padassa ekamūlakaṃ, dumūlakaṃ, timūlakaṃ, catumūlakaṃ, pañcamūlakaṃ, sabbamūlakaṃ asammuyhantena "
    "vitthāretabbaṃ. )":
        f"(Đối với từng thuật ngữ, {SERIES5}, chuỗi tất cả các điều kiện nên được trình bày chi tiết một cách "
        f"không nhầm lẫn.)",
    "(Yathā anulome hetupaccayo vitthārito, evaṃ paccanīyepi nahetupaccayo vitthāretabbo.)":
        NOTE_YATHA(cname("hetu"), "phần " + nabl("hetu"), "chiều thuận", "chiều nghịch"),
    "(Yathā anulome ekekassa padassa ekamūlakaṃ, dumūlakaṃ, timūlakaṃ, catumūlakaṃ, yāva tevīsatimūlakaṃ evaṃ "
    "paccanīyepi vitthāretabbaṃ. )":
        ("(Cũng như trong chiều thuận, đối với từng thuật ngữ, chuỗi một điều kiện, chuỗi hai điều kiện, "
         "chuỗi ba điều kiện, chuỗi bốn điều kiện cho đến chuỗi hai mươi ba điều kiện, trong chiều nghịch "
         "cũng nên được trình bày chi tiết như vậy.)"),
    "(Yathā anulome hetupaccayo vitthārito, evaṃ anulomapaccanīyepi padaṃ vitthāretabbaṃ.)":
        NOTE_YATHA(cname("hetu"), "thuật ngữ", "chiều thuận", "chiều thuận rồi nghịch"),
    "Dukaṃ tikañceva tikaṃ dukañca;": "Bộ đôi với bộ ba và bộ ba với bộ đôi;",
    "Tikaṃ tikañceva dukaṃ dukañca,": "Bộ ba với bộ ba và bộ đôi với bộ đôi,",
    **CLOSING,
}
for lab, mode in (("Ka", "anulomamhi"), ("Kha", "paccanīyamhi"), ("Ga", "anulomapaccanīyamhi"),
                  ("Gha", "paccanīyānulomamhi")):
    v = verse(lab, mode)
    FIXED[f"({lab}) tikañca paṭṭhānavaraṃ dukuttamaṃ,"] = v[0]
    FIXED[f"Cha {mode} nayā sugambhīrāti."] = v[3]


def tr_list_line(body):          # ^7-U1: Hetupaccayo, ārammaṇapaccayo, … avigatapaccayoti.
    words = body.rstrip(".").split(", ")
    return ", ".join(cap(cname(cond_word(w)[0])) if i == 0 else cname(cond_word(w)[0])
                     for i, w in enumerate(words)) + "."


def tr_line_1_00(body):
    if body in FIXED:
        return FIXED[body]
    if body.startswith("Hetupaccayo, ārammaṇapaccayo"):
        return tr_list_line(body)
    if re.match(r"\S+paccayoti – ", body) or re.search(r"\S+paccayena paccayo", body):
        return tr_def_line(body)
    return tr_flow(body)


# ---------------------------------------------------------------------------------------------------------------
# Files
# ---------------------------------------------------------------------------------------------------------------
def tr_line(p, kind):
    m = re.search(r" (\^\S+)$", p)
    bid = m.group(1) if m else None
    body = p[:m.start()] if m else p
    if body.startswith("#"):
        hashes, text = body.split(" ", 1)
        out = f"{hashes} {heading(text)}"
    elif kind == "1-00":
        out = tr_line_1_00(body)
    else:
        out = tr_line_1_01(body)
    return f"{out} {bid}" if bid else out


def segments_of(name, limit=None):
    """Pāli file → list of segments (lists of non-empty lines); limit = number of file lines read."""
    segs, cur = [], []
    lines = (PALI_DIR / name).read_text(encoding="utf-8").splitlines()
    for ln in lines[:limit] if limit else lines:
        if not ln.strip():
            continue
        cur.append(ln)
        if re.search(r"\^\S+$", ln):
            segs.append(cur)
            cur = []
    assert not cur, (name, cur)
    return segs


def build(name, kind, limit=None):
    return [[tr_line(ln, kind) for ln in seg] for seg in segments_of(name, limit)]


def build_preamble():
    return [[f"{HOMAGE} ^T-1"], [f"{H_ABHI} ^0"], [f"{H_BOOK} ^7-0"]]


# ---------------------------------------------------------------------------------------------------------------
# Checks (per line: dash count vs the Pāli line, balanced quotes per segment, NFC, ids, labels; reuse assertion)
# ---------------------------------------------------------------------------------------------------------------
DASHES = ("–", "—")


def dash_count(t):
    return sum(t.count(d) for d in DASHES)


def dash_ok(pali_line, vi_line):
    return dash_count(pali_line) == dash_count(vi_line)


def quotes_ok(text):
    return text.count("“") == text.count("”") and text.count("‘") == text.count("’")


def nfc_ok(t):
    return unicodedata.normalize("NFC", t) == t


def check_against_pali(name, segs, limit=None):
    pl = [x for x in (PALI_DIR / name).read_text(encoding="utf-8").splitlines()[:limit or None] if x.strip()]
    vl = [x for s in segs for x in s]
    assert len(pl) == len(vl), (name, len(pl), len(vl))
    probs = []
    for k, (p, v) in enumerate(zip(pl, vl), 1):
        if not dash_ok(p, v):
            probs.append(f"line {k}: dashes pali {dash_count(p)} vi {dash_count(v)}")
        if not nfc_ok(v):
            probs.append(f"line {k}: not NFC")
        pid, vid = re.search(r"\^\S+$", p), re.search(r"\^\S+$", v)
        if (pid and pid.group(0)) != (vid and vid.group(0)):
            probs.append(f"line {k}: id {pid and pid.group(0)} vs {vid and vid.group(0)}")
        if p.startswith("#") and p.split(" ", 1)[0] != v.split(" ", 1)[0]:
            probs.append(f"line {k}: heading level")
        for lab_p, lab_v in LABEL.items():
            if p.startswith(f"({lab_p}) ") and not v.startswith(f"{lab_v} "):
                probs.append(f"line {k}: label ({lab_p}) not {lab_v}")
        for bad in ("—", ":-", "….", ".…", "…?…", "  ", "chánh niệm", " là là ", "{", "}", " ,", " .", "( ", " )"):
            if bad in v:
                probs.append(f"line {k}: {bad!r}")
        if re.search(r"[āīūṃṅñṭḍṇḷĀĪŪṂṄÑṬḌṆḶfjwzFJWZ]", re.sub(r"\[[^\]]*\]", "", re.sub(r"\^\S+$", "", v))):
            probs.append(f"line {k}: foreign letter")
        if p.count("(") != v.count("(") or p.count("[") + p.count("{") != v.count("["):
            probs.append(f"line {k}: brackets")
    for s in segs:
        if not quotes_ok("\n".join(s)):
            probs.append(f"unbalanced quotes in segment ending {s[-1][-12:]}")
    assert not probs, f"{name}:\n" + "\n".join(probs[:40])


def render(segs):
    text = unicodedata.normalize("NFC", "\n\n".join("\n".join(s) for s in segs) + "\n")
    assert "\n\n\n" not in text and "\r" not in text
    return text


def write(name, segs, path=None, limit=None):
    check_against_pali(name, segs, limit)
    path = path or OUT_DIR / name
    path.write_text(render(segs), encoding="utf-8", newline="\n")
    print("wrote", path, f"({len(segs)} segments, {sum(map(len, segs))} lines)")


# ---------------------------------------------------------------------------------------------------------------
# Strings taken unchanged from the pi-1 … pi-6 Vietnamese rails (asserted at build time)
# ---------------------------------------------------------------------------------------------------------------
REUSED = [
    ("Namo tassa bhagavato arahato sammāsambuddhassa", HOMAGE, "1"),
    ("# Abhidhammapiṭake", H_ABHI, "1"),
    ("uddeso (in Paccayuddeso)", "Phần nêu đề mục", "1"),
    ("(Ka) / (Kha) / (Ga) / (Gha)", "(a) (b) (c) (d) labels", "1"),
    ("Xpaccayena paccayo", "làm điều kiện bằng điều kiện", "5"),
    ("Hetupaccayena paccayo", "làm điều kiện bằng điều kiện gốc rễ", "5"),
    ("ārammaṇapaccayena paccayo", "làm điều kiện bằng điều kiện đối tượng", "5"),
    ("adhipatipaccayena paccayo", "làm điều kiện bằng điều kiện chủ đạo", "5"),
    ("anantarapaccayena paccayo", "làm điều kiện bằng điều kiện kế cận", "5"),
    ("samanantarapaccayena paccayo", "làm điều kiện bằng điều kiện kế cận liền ngay", "5"),
    ("sahajātapaccayena paccayo", "làm điều kiện bằng điều kiện cùng sinh", "5"),
    ("āsevanapaccayena paccayo", "làm điều kiện bằng điều kiện thực hành", "5"),
    ("āhārapaccayena paccayo", "làm điều kiện bằng điều kiện dưỡng chất", "5"),
    ("indriyapaccayena paccayo", "làm điều kiện bằng điều kiện năng lực", "5"),
    ("maggapaccayena paccayo", "làm điều kiện bằng điều kiện con đường", "5"),
    ("aññamaññapaccayā (pi-5 «là điều kiện lẫn nhau»)", "điều kiện lẫn nhau", "5"),
    ("Purimā purimā kusalā dhammā pacchimānaṃ pacchimānaṃ kusalānaṃ dhammānaṃ anantarapaccayena paccayo",
     "các hiện tượng thiện trước, trước nữa làm điều kiện bằng điều kiện kế cận cho các hiện tượng thiện sau, sau nữa",
     "5"),
    ("Purimā purimā kiriyābyākatā dhammā pacchimānaṃ pacchimānaṃ kiriyābyākatānaṃ dhammānaṃ",
     "các hiện tượng không xác định về mặt đạo đức mang tính chức năng trước, trước nữa làm điều kiện bằng điều kiện "
     "kế cận cho các hiện tượng không xác định về mặt đạo đức mang tính chức năng sau, sau nữa", "5"),
    ("cattāro khandhā arūpino", "bốn khối phi vật chất", "5"),
    ("garuṃ katvā", "làm điều trân trọng", "5"),
    ("maggaṅga", "chi phần của con đường", "5"),
    ("vīmaṃsā", "sự thẩm xét", "5"),
    ("kabaḷīkāro āhāro", "thức ăn trong vai trò dưỡng chất", "1"),
    ("nāmarūpaṃ", "phần tinh thần và vật chất", "1"),
    ("upādārūpa", "vật chất phái sinh", "1"),
    ("cittasamuṭṭhāna", "do tâm sinh ra", "1"),
    ("bāhiraṃ", "thuộc phần bên ngoài", "1"),
    ("paṭicca (paṭiccasamuppanna)", "tùy thuộc vào", "1"),
    ("rūpajīvitindriyaṃ", "năng lực sống thuộc vật chất", "2"),
    ("cakkhāyatana / sotāyatana / ghānāyatana / jivhāyatana / kāyāyatana",
     "lĩnh vực mắt, lĩnh vực tai, lĩnh vực mũi, lĩnh vực lưỡi, lĩnh vực thân", "1"),
    ("rūpāyatana … phoṭṭhabbāyatana", "lĩnh vực hình sắc, lĩnh vực âm thanh, lĩnh vực mùi, lĩnh vực vị", "1"),
    ("cakkhuviññāṇadhātu", "yếu tố thức qua mắt", "2"),
    ("ghānaviññāṇadhātu", "yếu tố thức qua mũi", "2"),
    ("jivhāviññāṇadhātu", "yếu tố thức qua lưỡi", "2"),
    ("manodhātu / manoviññāṇadhātu", "yếu tố ý thức", "2"),
    ("cakkhundriya", "năng lực mắt", "2"),
    ("jivhindriya", "năng lực lưỡi", "2"),
    ("senāsanaṃ", "chỗ ở", "2"),
    ("[X (ka.)] form variant", "[dị bản (", "1"),
    ("[X (ka.)] spelling-only variant", "[khác chính tả (", "1"),
    ("…pe…", "…", "5"),
]
CHECK_TEXT = {"(a) (b) (c) (d) labels": "(a)"}


_TEXTS = {}


def rails_texts():
    if not _TEXTS:
        for b, d in RAILS.items():
            _TEXTS[b] = unicodedata.normalize(
                "NFC", "\n".join(p.read_text(encoding="utf-8") for p in sorted(d.glob("*.md")))).lower()
    return _TEXTS


def found_in(v):
    """Earliest pi-1 … pi-6 rails book whose text contains v as whole words (or None)."""
    pat = re.compile(r"(?<!\w)" + re.escape(unicodedata.normalize("NFC", v).lower()) + r"(?!\w)")
    for b, t in rails_texts().items():
        if pat.search(t):
            return b
    return None


def check_reused():
    texts = rails_texts()
    bad = [(p, v, b) for p, v, b in REUSED
           if unicodedata.normalize("NFC", CHECK_TEXT.get(v, v)).lower() not in texts[b]]
    assert not bad, "reused strings not found in their rails: " + repr(bad)


# ---------------------------------------------------------------------------------------------------------------
# Formula file
# ---------------------------------------------------------------------------------------------------------------
def formulas():
    tagged = {v: b for _, v, b in REUSED}
    out = []

    def row(p, v, b=None, auto=False):
        """auto: tag (pi-N) when the whole Vietnamese string occurs in an earlier book's rails (same Pāli)."""
        b = b or tagged.get(v) or (found_in(v) if auto and not v.endswith(" cũng") else None)
        out.append(f"{p} = {v}" + (f" (pi-{b})" if b else ""))

    def h(t):
        out.extend(["", f"## {t}", ""])

    out += ["# pi-7 Paṭṭhāna: Vietnamese rails formulas and fixed strings (binding for chapters 1-01 … 5-20)", "",
            "Format: Pāli = tiếng Việt, one per line; (pi-1) … (pi-6) = taken unchanged from that book's approved "
            "Vietnamese rails (asserted by the builder). Generated by build_rails_sample_vi.py: import its constants "
            "and slot helpers (CONDITIONS, cname, instr, abl, nabl, loc, count_line, define, cats, paticca_a, "
            "paticca_q, tr_flow, tr_expl, np_vi, heading, HEADINGS, MODES, VARA, MULAKA, mulaka_of, COUNT_GROUPS, "
            "PADA, NOTE_YATHA, verse, variant, var, var_sp …) rather than retyping. X = a condition name, A / B = "
            "slots. Termbase: AI_translation/vietnamese/pi-7-pali-vietnamese-termbase-plain.md (+ pi-7-vi-ai/termbase/"
            "APPROVED.md). Style: 0-INBOX/temp/pipeline/vietnamese-style.md."]
    h("Book frame and titles")
    row("Namo tassa bhagavato arahato sammāsambuddhassa", HOMAGE)
    row("# Abhidhammapiṭake", H_ABHI)
    row("## Paṭṭhānapāḷi", H_BOOK)
    row("Paṭṭhānapakaraṇaṃ (mid-sentence: “…”)", BOOK_TITLE)
    for p, v in PATTHANA_TITLES.items():
        row(p, v)
    row("(Paṭhamo bhāgo)", HEADINGS["(Paṭhamo bhāgo)"])
    row("(Ka) (Kha) (Ga) (Gha) (Ṅa) (Ca) (Cha) (Ja)", " ".join(LABEL.values()) + "  (never f / j / w / z)")
    h("The 24 conditions (Xpaccayo = «điều kiện X»; heading «Điều kiện X»)")
    for s, v in CONDITIONS:
        row(f"{s}paccayo", cname(s), auto=True)
    h("Condition case frames")
    row("Xpaccayena (instrumental)", "bằng điều kiện X")
    row("Xpaccayā (ablative)", "do điều kiện X")
    row("naXpaccayā / noXpaccayā", "không do điều kiện X")
    row("Xpaccayā Ypaccayā (a chain)", "do điều kiện X, do điều kiện Y  (each ablative keeps «do»; «, » between)")
    row("Hetuyā (count-line locative)", loc("hetu"))
    row("Hetuyā nava", count_line(["hetu"], "nava"))
    row("Hetuyā sahajāte … avigate tīṇi (a run)",
        "Trường hợp các điều kiện gốc rễ, cùng sinh, … và chưa mất đi có ba  (bare names; «các điều kiện» once)")
    row("Xpaccayoti – (the term defined)", "Điều kiện X – …")
    row("Hetupaccayo, ārammaṇapaccayo, … avigatapaccayoti. (^7-U1)", tr_list_line(
        "Hetupaccayo, ārammaṇapaccayo, avigatapaccayoti.").replace("điều kiện đối tượng, ", "điều kiện đối tượng, …, "))
    h("Headings, modes, sections")
    for t in ("Paccayuddeso", "Paccayaniddeso"):
        row(t, HEADINGS[t])
    for p, v in {**MODES, **VARA}.items():
        row(p, v, auto=True)
    for p, v in {**MULAKA}.items():
        row(p, v)
    row("Hetumūlakaṃ / Ārammaṇamūlakādi", f"{mulaka_of('hetu')} / {mulaka_of('ārammaṇa', True)}")
    row("Kusalattikaṃ", HEADINGS["Kusalattikaṃ"])
    for p, v in PADA.items():
        row(p, v)
    row("Suddhaṃ", HEADINGS["Suddhaṃ"])
    for p, v in COUNT_GROUPS.items():
        row(p, v)
    row("*Anulomaṃ – hetupaccayo* (dash kept)", heading("*Anulomaṃ – hetupaccayo*"))
    row("*Anantara-samanantarapaccayā*", heading("*Anantara-samanantarapaccayā*"))
    row("headings in running text", "lower case; the first letter capitalised at the start of a heading line")
    h("Closing lines")
    for p, v in CLOSING.items():
        row(p, v)
    h("The definition frame (Paccayaniddesa)")
    row("A B Xpaccayena paccayo.", define("A", "hetu", "cho B").replace("gốc rễ", "X") + ".")
    row("A aññamaññaṃ Xpaccayena paccayo.", define("A", "sahajāta", "cho nhau").replace("cùng sinh", "X") + ".")
    row("A Xpaccayena paccayo. (no B)", define("A", "aññamañña").replace("lẫn nhau", "X") + ".")
    row("A B kesañci Xpaccayena paccayo.", "A làm điều kiện bằng điều kiện X cho một số B.")
    row("A B kiñci kāle Xpaccayena paccayo, kiñci kāle na Xpaccayena paccayo.",
        "A có lúc làm điều kiện bằng điều kiện X cho B, có lúc không làm điều kiện bằng điều kiện X.")
    row("B kiñci kāle … (no A, ^7-1-10)", "Đối với B, có lúc làm điều kiện bằng điều kiện X, có lúc không …")
    row("Hetupaccayoti – hetū hetusampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ hetupaccayena paccayo.",
        tr_def_line("Hetupaccayoti – hetū hetusampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ hetupaccayena paccayo."))
    row("rūpāyatanaṃ cakkhuviññāṇadhātuyā taṃsampayuttakānañca dhammānaṃ ārammaṇapaccayena paccayo.",
        tr_def_line("rūpāyatanaṃ cakkhuviññāṇadhātuyā taṃsampayuttakānañca dhammānaṃ ārammaṇapaccayena paccayo."))
    row("chandādhipati chandasampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ adhipatipaccayena paccayo.",
        tr_def_line("chandādhipati chandasampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ adhipatipaccayena paccayo."))
    row("cakkhuviññāṇadhātu taṃsampayuttakā ca dhammā manodhātuyā taṃsampayuttakānañca dhammānaṃ anantarapaccayena paccayo.",
        tr_def_line("cakkhuviññāṇadhātu taṃsampayuttakā ca dhammā manodhātuyā taṃsampayuttakānañca dhammānaṃ "
                    "anantarapaccayena paccayo."))
    row("Purimā purimā kusalā dhammā pacchimānaṃ pacchimānaṃ kusalānaṃ dhammānaṃ anantarapaccayena paccayo.",
        tr_def_line("Purimā purimā kusalā dhammā pacchimānaṃ pacchimānaṃ kusalānaṃ dhammānaṃ anantarapaccayena paccayo."),
        "5")
    for k, v in (("cattāro khandhā arūpino aññamaññaṃ sahajātapaccayena paccayo.", None),
                 ("Okkantikkhaṇe nāmarūpaṃ aññamaññaṃ sahajātapaccayena paccayo.", None),
                 ("Cittacetasikā dhammā cittasamuṭṭhānānaṃ rūpānaṃ sahajātapaccayena paccayo.", None),
                 ("Mahābhūtā upādārūpānaṃ sahajātapaccayena paccayo.", None),
                 ("Utubhojanampi upanissayapaccayena paccayo.", None),
                 ("pacchājātā cittacetasikā dhammā purejātassa imassa kāyassa pacchājātapaccayena paccayo.", None),
                 ("kusalākusalaṃ kammaṃ vipākānaṃ khandhānaṃ kaṭattā ca rūpānaṃ kammapaccayena paccayo.", None),
                 ("Cetanā sampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ kammapaccayena paccayo.", None),
                 ("vipākā cattāro khandhā arūpino aññamaññaṃ vipākapaccayena paccayo.", None),
                 ("Rūpajīvitindriyaṃ kaṭattārūpānaṃ indriyapaccayena paccayo.", None),
                 ("jhānaṅgāni jhānasampayuttakānaṃ dhammānaṃ taṃsamuṭṭhānānañca rūpānaṃ jhānapaccayena paccayo.", None),
                 ("rūpino dhammā arūpīnaṃ dhammānaṃ vippayuttapaccayena paccayo.", None),
                 ("samanantaraniruddhā cittacetasikā dhammā paṭuppannānaṃ cittacetasikānaṃ dhammānaṃ natthipaccayena paccayo.", None),
                 ("samanantaravigatā cittacetasikā dhammā paṭuppannānaṃ cittacetasikānaṃ dhammānaṃ vigatapaccayena paccayo.", None)):
        row(k, tr_def_line(k))
    row("Yaṃ yaṃ dhammaṃ ārabbha ye ye dhammā uppajjanti cittacetasikā dhammā, te te dhammā tesaṃ tesaṃ dhammānaṃ "
        "ārammaṇapaccayena paccayo.", yam_frame(YAM_LEAD["Yaṃ yaṃ dhammaṃ ārabbha"], "ārammaṇa") + ".")
    for lead in list(YAM_LEAD)[1:]:
        row(f"{lead} … (same frame)", YAM_LEAD[lead] + " …")
    row(YAM_RUPA[0] + " … nissayapaccayena paccayo.",
        tr_def_line(YAM_RUPA[0] + " manodhātuyā ca manoviññāṇadhātuyā ca taṃsampayuttakānañca dhammānaṃ "
                    "nissayapaccayena paccayo."))
    h("Subjects and objects of the definitions (A / B slots)")
    for k in sorted(SUBJ):
        row(k + " (A)", SUBJ[k], auto=True)
    for k in sorted(OBJ):
        row(k + " (B)", OBJ[k], auto=True)
    h("The dependent-arising (Paṭiccavāra) frame")
    row("Kusalaṃ dhammaṃ paṭicca kusalo dhammo uppajjati hetupaccayā", paticca_a(["kusal"], ["kusal"], abl("hetu")))
    row("Siyā kusalaṃ dhammaṃ paṭicca kusalo dhammo uppajjeyya hetupaccayā.",
        paticca_q(["kusal"], ["kusal"], abl("hetu")))
    row("kusalañca abyākatañca dhammaṃ paṭicca / kusalo ca abyākato ca dhammā",
        f"tùy thuộc vào {cats(['kusal', 'abyākat'])} / mà {cats(['kusal', 'abyākat'])} …")
    row("kusalo ca akusalo ca abyākato ca dhammā", cats(["kusal", "akusal", "abyākat"]))
    row("uppajjati / uppajjanti / uppajjeyya / uppajjeyyuṃ", "sinh khởi / sinh khởi / có thể sinh khởi / có thể sinh khởi")
    row("Siyā … (Pāli «.»)", "Phải chăng … ?  (the question takes «?», also after a cut «…»: «…?»)")
    row("fragments cut by … / …pe…", "«tùy thuộc vào X…», «mà Y có thể sinh khởi…», «do điều kiện Z…» in the Pāli order")
    row("Hetupaccayā ārammaṇapaccayā … (a line with no Siyā)", "Do điều kiện gốc rễ, do điều kiện đối tượng … (ends «.»)")
    row("– (the explanation after the dash)", "– (same spot); clauses keep the Pāli «, » / «; »")
    row("X paṭicca Y (explanation clause)", "tùy thuộc vào X mà có Y")
    for c in ("kusalaṃ ekaṃ khandhaṃ paṭicca tayo khandhā", "tayo khandhe paṭicca eko khandho",
              "dve khandhe paṭicca dve khandhā", "kusale khandhe paṭicca cittasamuṭṭhānaṃ rūpaṃ",
              "kusalaṃ ekaṃ khandhaṃ paṭicca tayo khandhā cittasamuṭṭhānañca rūpaṃ",
              "vipākābyākataṃ kiriyābyākataṃ ekaṃ khandhaṃ paṭicca tayo khandhā cittasamuṭṭhānañca rūpaṃ",
              "paṭisandhikkhaṇe vipākābyākataṃ ekaṃ khandhaṃ paṭicca tayo khandhā kaṭattā ca rūpaṃ",
              "paṭisandhikkhaṇe vipākābyākataṃ ekaṃ khandhaṃ paṭicca tayo khandhā vatthu ca",
              "khandhe paṭicca vatthu", "vatthuṃ paṭicca khandhā",
              "ekaṃ mahābhūtaṃ paṭicca tayo mahābhūtā", "tayo mahābhūte paṭicca ekaṃ mahābhūtaṃ",
              "dve mahābhūte paṭicca dve mahābhūtā",
              "mahābhūte paṭicca cittasamuṭṭhānaṃ rūpaṃ kaṭattārūpaṃ upādārūpaṃ",
              "kusale khandhe ca mahābhūte ca paṭicca cittasamuṭṭhānaṃ rūpaṃ",
              "bāhiraṃ ekaṃ mahābhūtaṃ paṭicca tayo mahābhūtā",
              "āhārasamuṭṭhānaṃ ekaṃ mahābhūtaṃ paṭicca tayo mahābhūtā",
              "utusamuṭṭhānaṃ ekaṃ mahābhūtaṃ paṭicca tayo mahābhūtā",
              "asaññasattānaṃ ekaṃ mahābhūtaṃ paṭicca tayo mahābhūtā",
              "bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… asaññasattānaṃ ekaṃ mahābhūtaṃ paṭicca tayo mahābhūtā",
              "kusalaṃ ekaṃ khandhaṃ paṭicca…"):
        row(c, clause_vi(c))
    row("(3) / (1) (case counts)", "kept as written")
    for p, v in NOTES.items():
        row(p, v)
    h("Notes and the verse (Pucchāvāra)")
    row("(Yathā X vitthārito, evaṃ Ypi vitthāretabbo vācanāmaggena.)",
        NOTE_YATHA("X", "Y", recit=True))
    row("(Yathā anulome X vitthārito, evaṃ paccanīyepi Y vitthāretabbo.)",
        NOTE_YATHA("X", "Y", "chiều thuận", "chiều nghịch"))
    for p, v in FIXED.items():
        if p.startswith("(") or p.startswith("Cha ") or p.startswith("Dukaṃ") or p.startswith("Tikaṃ"):
            row(p, v)
    row("nahetupaccayo (a noun in a note)", "phần " + nabl("hetu"))
    row("sabbamūlakaṃ", MULAKA["Sabbamūlakaṃ"].lower())
    row("ekekassa padassa", "đối với từng thuật ngữ")
    row("asammuyhantena", "một cách không nhầm lẫn")
    row("vācanāmaggena", "theo lối tụng đọc")
    h("Approved fixed words (user 2026-11-27 / 28)")
    row("okkantikkhaṇe / paṭisandhikkhaṇe (no «vào»)", f"{TIME['okkantikkhaṇe']} / {TIME['paṭisandhikkhaṇe']}")
    row("kiñci kāle", "có lúc")
    row("saṃkhittaṃ / (Saṃkhittaṃ.)", "đã được tóm lược / (Đã được tóm lược.)")
    row("vitthāretabbaṃ / vitthāretabbo / vitthārito", "nên được trình bày chi tiết / nên được trình bày chi tiết / "
        "đã được trình bày chi tiết")
    row("…pe…", PE + "  (same spot; never «.…» / «….»; a final «.» after …pe… is absorbed)")
    for p, v in CATEGORIES:
        row(p, v, auto=True)
    row("aññamaññaṃ", "cho nhau")
    row("paccayo (verb)", "làm điều kiện")
    row("purimā purimā … pacchimānaṃ pacchimānaṃ", "… trước, trước nữa … sau, sau nữa", "5")
    row("anantarā / samanantarā (Yesaṃ yesaṃ …)", "ngay sau / liền sau")
    row("ārabbha / garuṃ katvā", "lấy … làm đối tượng / lấy … làm điều trân trọng")
    row("chandādhipati / vīriyādhipati / cittādhipati / vīmaṃsādhipati",
        "yếu tố chủ đạo là ý muốn / … là tinh tấn / … là tâm / … là sự thẩm xét  (termbase cittādhipati)")
    row("Distinct pairs", "anantara kế cận / samanantara kế cận liền ngay; nissaya nương tựa / upanissaya nương tựa "
        "mạnh mẽ; purejāta sinh trước / pacchājāta sinh sau; sampayutta gắn liền / saṃsaṭṭha hòa lẫn; natthi vắng "
        "mặt / vigata đã mất đi; atthi hiện diện / avigata chưa mất đi; rūpa vật chất / hình sắc (the eye's object)")
    h("Variants")
    row("{X (ka.)} form variant", var("Ka.", "X"), "1")
    row("{X (ka. sī. syā.)} spelling-only variant", var_sp("Ka., Sī., Syā.", "X"))
    row("braces in the pi-7 Pāli", "become square brackets as in pi-1 … pi-6")
    out.append("")
    return "\n".join(out)


def main():
    check_reused()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    write("preamble.md", build_preamble())
    write("1-00-paccaya.md", build("1-00-paccaya.md", "1-00"))
    write("1-01-kusalattika.md", build("1-01-kusalattika.md", "1-01", PREVIEW_LINES), PREVIEW, PREVIEW_LINES)
    FORMULAS_MD.write_text(unicodedata.normalize("NFC", formulas()), encoding="utf-8", newline="\n")
    print("wrote", FORMULAS_MD)


if __name__ == "__main__":
    main()
