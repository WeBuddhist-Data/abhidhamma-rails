"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 1-01-kusalattika, the FRAME SETTER for the whole book.

Every later chapter imports this file (importlib: the name contains "-") for the body frames it sets:
  * VARA_LEAD / vara_clause / flow        the six vāra sentences (Paṭicca / Sahajāta / Paccaya / Nissaya / Saṃsaṭṭha /
                                           Sampayutta-vāra), their heads, questions and the explanation after "–"
  * count_item / tr_count / run_vi         the counts, the four counting modes (anuloma, paccanīya, anulomapaccanīya,
                                           paccanīyānuloma) and the ghaṭanā runs ("Hetu-sahajāta-…-avigatanti satta")
  * panha_head / tr_panha / NP machinery   the Pañhāvāra frame «A làm điều kiện bằng điều kiện X cho B», its sub-kinds
                                           (SUBKIND) and the pañhā narratives (CLAUSES, SENTENCES: dāna, sīla, jhāna …)
  * heading_vi                             every heading kind (conditions, na-conditions, dukaṃ / dukāni, -akaṃ (sa-X),
                                           ghaṭanā, sabhāgaṃ …)
  * NOTES / CLOSING_X                      the bracketed notes and closing lines
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_1-01_vi.py            (build, check, write)
"""
import collections
import pathlib
import re
import sys
import unicodedata

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

NAME = "1-01-kusalattika.md"
PE = S.PE
cap, low = S.cap, S.low
COND = S.COND
STEMS = [s for s, _ in S.CONDITIONS]
S.SPELLING_ONLY.add("nānākhaṇikā")      # ^7-2-427 {nānākhaṇikā (ka.)}: differs from nānākkhaṇikā in spelling only
ERRORS = []


class Unplaced(ValueError):
    pass


def need(ok, msg):
    if not ok:
        raise Unplaced(msg)


def num_vi(w):
    w = w.rstrip(".,")
    need(w in S.PALI_NUM, f"number {w!r}")
    return S.VI_NUM[S.PALI_NUM[w]]


# =================================================================================================================
# Pāli normalisation (only spacing and plain slips; every slip is listed in SLIPS and in the notes file)
# =================================================================================================================
SLIPS = [  # (pattern, replacement, note) applied before parsing; the Pāli file itself is never changed
    (r" +…", "…", "stray space before … dropped (approved)"),
    (r"…pe…", "…", "…pe… = …"),
    (r"\bna (ārammaṇe|anantare|indriye|jhāne|adhipatiyā|pacchājāte|āsevane|aññamaññapaccayā)", r"na\1",
     "na + word written apart (na ārammaṇe …) read as one word"),
    (r"\bNadhipatipaccayā", "Naadhipatipaccayā", "slip Nadhipatipaccayā = Naadhipatipaccayā (^7-2-111)"),
    (r"adhipati paccayena", "adhipatipaccayena", "adhipati paccayena written apart (^7-2-415)"),
    (r"naaññamañña-paccayā", "naaññamaññapaccayā", "hyphen inside naaññamañña-paccayā (^7-2-201)"),
    (r" -(?=\w)", "-", "stray space before a hyphen in a run"),
    (r"\bvippassa(ti|nti)\b", r"vipassa\1", "slip vippassati / vippassanti = vipassati / vipassanti"),
    (r"\bSaṅkhitaṃ\b", "Saṃkhittaṃ", "slip Saṅkhitaṃ = Saṃkhittaṃ (^7-2-70)"),
    (r"\bupanissaya dānaṃ", "upanissāya dānaṃ", "slip upanissaya dānaṃ = upanissāya (^7-2-422 area)"),
    (r"\b(na|no) (\w+paccayā)", r"\1\2", "na + condition ablative written apart (na hetupaccayā)"),
    (r"\b(na|no) (hetuyā|adhipatiyā|atthiyā|natthiyā|\w+e)(?= (?:ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava|dasa|"
     r"ekādasa|dvādasa|terasa|cuddasa|pannarasa|soḷasa|sattarasa|aṭṭhārasa|ekūnavīsati|vīsati|ekavīsati|bāvīsati|"
     r"tevīsati)\b)", r"\1\2", "na / no + count locative written apart"),
    (r"upādārūpaṃ khandhe vippayuttapaccayā", "upādārūpaṃ, khandhe vippayuttapaccayā",
     "missing comma before khandhe vippayuttapaccayā (^7-2-267), rendered as meant"),
    (r"\bdve khandha nissāya", "dve khandhe nissāya", "slip dve khandha nissāya = khandhe (^7-2-302)"),
    (r"vipākābyākatā, kiriyābyākatā khandhā", "vipākābyākatā kiriyābyākatā khandhā",
     "comma between the two modifiers of one noun dropped (^7-2-423)"),
    (r"assādeti, abhinandati", "assādeti abhinandati", "comma between assādeti / abhinandati dropped (^7-2-435)"),
    (r"vippayuttaṃ-avigatanti", "vippayutta-avigatanti", "slip vippayuttaṃ- in a run = vippayutta-"),
    (r"vipākaṃ-indriya", "vipāka-indriya", "slip vipākaṃ- in a run = vipāka- (^7-2-5xx)"),
    (r"Avigata āhāra-", "Avigata-āhāra-", "missing hyphen in a run (^7-2-524)"),
    (r"\bna-ārammaṇe", "naārammaṇe", "hyphen in na-ārammaṇe"),
    (r"\bnaṃindriye", "naindriye", "slip naṃindriye = naindriye"),
    (r"\bnaanantare sattaṃ", "naanantare satta", "slip sattaṃ = satta"),
    (r"\bahetukavipākābyākatā kiriyābyākatā", "ahetukā vipākābyākatā kiriyābyākatā",
     "compound ahetukavipākābyākatā read as ahetukā vipākābyākatā (same sense)"),
]


def norm_pali(t):
    for a, b, _ in SLIPS:
        t = re.sub(a, b, t)
    return t


# =================================================================================================================
# Conditions: names, case forms, negation
# =================================================================================================================
def name_of(stem, neg=False):
    """Condition named as a noun (heading / note): «điều kiện X»; negated «phần không do điều kiện X»."""
    return ("phần " + S.nabl(stem)) if neg else S.cname(stem)


LOC = {}                               # count-line locative → stem
for _s in STEMS:
    LOC[_s + "yā" if _s in ("hetu", "adhipati", "atthi", "natthi") else _s[:-1] + "e"] = _s


def loc_word(w):
    """hetuyā / naārammaṇe / noatthiyā … → (stem, neg)."""
    lw = low(w)
    if lw in LOC:
        return LOC[lw], False
    for pre in ("na", "no"):
        if lw.startswith(pre) and lw[len(pre):] in LOC:
            return LOC[lw[len(pre):]], True
    raise Unplaced(f"locative {w!r}")


def is_loc(w):
    try:
        loc_word(w)
        return True
    except Unplaced:
        return False


def abl_word(w):
    """hetupaccayā / naārammaṇapaccayā → (stem, neg); raises if not a condition ablative."""
    m = re.fullmatch(r"(.+?)paccayā", low(w))
    need(m, f"ablative {w!r}")
    s = m.group(1)
    if s in COND:
        return s, False
    for pre in ("na", "no"):
        if s.startswith(pre) and s[len(pre):] in COND:
            return s[len(pre):], True
    raise Unplaced(f"ablative {w!r}")


def is_abl(w):
    try:
        abl_word(w)
        return True
    except Unplaced:
        return False


def abl_vi(stem, neg):
    return S.nabl(stem) if neg else S.abl(stem)


def count_item(stem, neg, n, first=False):
    """Hetuyā nava = «trường hợp điều kiện gốc rễ có chín»; naārammaṇe pañca = «trường hợp không do điều kiện đối
    tượng có năm» (count locative «trường hợp …», APPROVED)."""
    t = f"{count_place(stem, neg)} có {num_vi(n)}"
    return cap(t) if first else t


def count_place(stem, neg=True):
    """The count locative alone: «trường hợp (không do) điều kiện X»."""
    return f"trường hợp {S.nabl(stem) if neg else S.cname(stem)}"


# --- ghaṭanā runs: "Hetu-sahajāta-nissaya-atthi-avigatanti" (hyphens may be missing, sandhi ā / ū at joins) --------
LONG = {"a": "ā", "u": "ū", "i": "ī"}


def seg_run(t):
    """Segment a run of condition stems (no hyphens) into stems; handles sandhi (hetu+adhipati = hetādhipati,
    ārammaṇa+upanissaya = ārammaṇūpanissaya, ārammaṇa+adhipati = ārammaṇādhipati)."""
    t = t.lower()
    order = sorted(STEMS, key=len, reverse=True)

    def rec(i, carry):           # carry: a long vowel that stands for the next stem's first letter
        if i == len(t) and not carry:
            return []
        for s in order:
            first = s[0]
            if carry:
                if LONG.get(first) != carry:
                    continue
                body, j = s[1:], i
            else:
                body, j = s, i
            if t.startswith(body, j):
                r = rec(j + len(body), None)
                if r is not None:
                    return [s] + r
            # this stem's final vowel merges with the next stem's first letter
            if len(body) > 1 and body[-1] in "au" and t.startswith(body[:-1], j):
                k = j + len(body) - 1
                if k < len(t) and t[k] in ("ā", "ū"):
                    r = rec(k + 1, t[k])
                    if r is not None:
                        return [s] + r
        return None

    r = rec(0, None)
    need(r, f"run {t!r}")
    return r


def run_names(stems):
    names = [COND[s] for s in stems]
    return f"{', '.join(names[:-1])} và {names[-1]}" if len(names) > 1 else names[0]


def run_vi(stems, n=None, prefix=False):
    """Standalone run with its count: «Trường hợp các điều kiện A, B … và Z có N» (= S.count_line);
    as a prefix of a count line: «Do các điều kiện A, B … và Z»."""
    if prefix:
        return f"Do các điều kiện {run_names(stems)}"
    return S.count_line(stems, S.PALI_NUM[n])


# =================================================================================================================
# Headings
# =================================================================================================================
COUNT_GROUPS = dict(S.COUNT_GROUPS)
COUNT_GROUPS.update({"Terasakaṃ": "Bộ mười ba", "Cuddasakaṃ": "Bộ mười bốn", "Pannarasakaṃ": "Bộ mười lăm",
                     "Soḷasakaṃ": "Bộ mười sáu", "Sattarasakaṃ": "Bộ mười bảy", "Aṭṭhārasakaṃ": "Bộ mười tám",
                     "Vīsakaṃ": "Bộ hai mươi", "Ekavīsakaṃ": "Bộ hai mươi mốt", "Bāvīsakaṃ": "Bộ hai mươi hai",
                     "Tevīsakaṃ": "Bộ hai mươi ba", "Catuvīsakaṃ": "Bộ hai mươi bốn"})
SA_X = {"sāsevanaṃ": "āsevana", "savipākaṃ": "vipāka", "sāhāraṃ": "āhāra", "saindriyaṃ": "indriya",
        "saupanissayaṃ": "upanissaya", "sakammaṃ": "kamma"}       # (sa-X-ṃ) «(có điều kiện X)»
SA_PREFIX = {"sa": None}
ADHIPATI_KIND = {"citta": "yếu tố chủ đạo là tâm", "vīriya": "yếu tố chủ đạo là tinh tấn",
                 "vīmaṃsa": "yếu tố chủ đạo là sự thẩm xét", "chanda": "yếu tố chủ đạo là ý muốn"}
ADHIPATI_HEAD = {"citta": "tâm chủ đạo", "vīriya": "tinh tấn chủ đạo", "vīmaṃsa": "sự thẩm xét chủ đạo",
                 "chanda": "ý muốn chủ đạo"}     # termbase Cittādhipatighaṭanā «kết hợp với tâm chủ đạo» …
H_EXTRA = {
    "Gaṇanā hetumūlakā": f"Cách đếm theo {low(S.mulaka_of('hetu'))}",
    "Paccanīyuddhāro": "Phần trích xuất cho chiều nghịch",
    "Namaggatikaṃ": f"Bộ ba khởi đầu bằng {name_of('magga', True)}",
}


def cond_heading_name(w):
    """'nahetu' / 'hetu' / 'Naanantara' / 'Naanantar' (before -ādi) / 'Naadhipaty' → name (neg aware)."""
    lw = low(w)
    for cand in (lw, lw + "a", lw + "i", lw[:-1] + "i" if lw.endswith("y") else lw):
        if cand in COND:
            return name_of(cand)
        for pre in ("na", "no"):
            if cand.startswith(pre) and cand[len(pre):] in COND:
                return name_of(cand[len(pre):], True)
    raise Unplaced(f"heading condition {w!r}")


def names_join(parts):
    return f"{', '.join(parts[:-1])} và {parts[-1]}" if len(parts) > 1 else parts[0]


def ghatana_vi(p):
    """<prefix>ghaṭanā → «Kết hợp …» (termbase: Sahajātaghaṭanā «kết hợp với điều kiện cùng sinh», Saindriya
    «có điều kiện năng lực», missaka «hỗn hợp», pakiṇṇaka «hỗn tạp», sāmañña «chung»)."""
    lp = low(p)
    if lp == "pakiṇṇaka":
        return "Kết hợp hỗn tạp"
    if lp == "sāmañña":
        return "Kết hợp chung"
    m = re.fullmatch(r"(.+?)-?(sāmañña|missaka|pakiṇṇaka)", lp)
    if m:
        kind = {"sāmañña": "chung", "missaka": "hỗn hợp", "pakiṇṇaka": "hỗn tạp"}[m.group(2)]
        return f"Kết hợp {kind} với {names_join([S.cname(s) for s in seg_run(m.group(1))])}"
    if lp.startswith("sahajāta") and lp != "sahajāta" and "dhipati" in lp:         # Sahajāta-chandādhipati
        rest = lp.replace("sahajāta", "", 1).lstrip("-")
        k = rest.replace("ādhipati", "") + "a"
        need(k in ADHIPATI_KIND, f"ghaṭanā {p!r}")
        return f"Kết hợp với {S.cname('sahajāta')} và {ADHIPATI_HEAD[k]}"
    if lp.endswith("ādhipati") and (k := lp.replace("ādhipati", "") + "a") in ADHIPATI_KIND:
        return f"Kết hợp với {ADHIPATI_HEAD[k]}"
    if lp.startswith("sa") and not lp.startswith(("sahajāta", "samanantara", "sampayutta")) \
            or lp.startswith("sā"):                                            # Saindriya, Sādhipati, Sāhāra …
        rest = lp[2:].replace("-", "")
        cands = ["a" + rest, "ā" + rest] if lp.startswith("sā") else [rest]
        stems = None
        for body in cands:
            try:
                stems = seg_run(body)
                break
            except Unplaced:
                continue
        need(stems, f"ghaṭanā {p!r}")
        return f"Kết hợp có {names_join([S.cname(s) for s in stems])}"
    stems = seg_run(lp.replace("-", ""))
    return f"Kết hợp với {names_join([S.cname(s) for s in stems])}"


def heading_core(t):
    if t in S.HEADINGS and not re.fullmatch(r"(?:na|no)\w*paccayo", low(t)):
        return S.HEADINGS[t]
    if t in COUNT_GROUPS:
        return COUNT_GROUPS[t]
    if t in H_EXTRA:
        return H_EXTRA[t]
    if (m := re.fullmatch(r"(\S+) \((\w+)\)", t)) and m.group(2) in SA_X:   # Dvādasakaṃ (sāsevanaṃ)
        need(m.group(1) in COUNT_GROUPS, f"heading {t!r}")
        return f"{COUNT_GROUPS[m.group(1)]} (có {S.cname(SA_X[m.group(2)])})"
    if m := re.fullmatch(r"(.+)ghaṭanā(?: (\(\d+\)))?", t):
        return ghatana_vi(m.group(1)) + (f" {m.group(2)}" if m.group(2) else "")
    if m := re.fullmatch(r"(.+)sabhāgaṃ", t):
        return f"Phần tương hợp với {cond_heading_name(m.group(1))}"
    if m := re.fullmatch(r"(\w+)paccayo", t):                     # Nahetupaccayo / Hetupaccayo
        return cap(cond_heading_name(m.group(1)))
    if m := re.fullmatch(r"(\w+)-(\w+)paccayā", t):               # Jhāna-maggapaccayā / Naanantara-nasamanantarapaccayā
        return cap(names_join([cond_heading_name(m.group(1)), cond_heading_name(m.group(2))]))
    if m := re.fullmatch(r"(\w+?)(?:ādipaccayā|paccayādi|yādi|iādipaccayā)", t):   # Ārammaṇādipaccayā, Atthipaccayādi
        x = m.group(1)
        x = {"Naadhipat": "Naadhipati", "Atthi": "Atthi", "Naadhipati": "Naadhipati"}.get(x, x)
        nm = cond_heading_name(x)
        return cap(nm) + (" và các mục khác" if nm.startswith("phần") else " và các điều kiện khác")   # termbase Na…paccayādi
    if m := re.fullmatch(r"(\w+)dukaṃ", t):                       # Hetudukaṃ «Bộ đôi khởi đầu bằng điều kiện gốc rễ»
        return f"Bộ đôi khởi đầu bằng {cond_heading_name(m.group(1))}"
    if m := re.fullmatch(r"(\w+?)(?:ādi|iādi)dukāni", t):         # Ārammaṇādidukāni / Naanantarādidukāni
        return f"Các bộ đôi khởi đầu bằng {cond_heading_name(m.group(1))} và các mục khác"
    if m := re.fullmatch(r"(\w+)-(\w+)dukāni", t):                # Anantara-samanantaradukāni
        return f"Các bộ đôi khởi đầu bằng {names_join([cond_heading_name(m.group(1)), cond_heading_name(m.group(2))])}"
    if m := re.fullmatch(r"(\w+?)(?:ādi|iādi)dukādi", t):         # Atthiādidukādi
        return f"Các bộ đôi khởi đầu bằng {cond_heading_name(m.group(1))} và các điều kiện khác, và các mục khác"
    if m := re.fullmatch(r"(\w+)ādi", t):                         # Tikādi / Chakkādi
        need(m.group(1) + "aṃ" in COUNT_GROUPS, f"heading {t!r}")
        return COUNT_GROUPS[m.group(1) + "aṃ"] + " và các mục khác"
    raise Unplaced(f"heading {t!r}")


def heading_vi(text):
    """Heading text (no #s, no block ID) → Vietnamese; keeps *italics*, a leading (n), and a Pāli dash."""
    star = text.startswith("*") and text.endswith("*")
    t = text.strip("*")
    num = ""
    if m := re.fullmatch(r"(\(\d+\.?\) )(.+)", t):
        num, t = m.group(1), m.group(2)
    if " – " in t:
        a, b = t.split(" – ")
        out = f"{heading_core(a)} – {low(heading_core(b))}"
    else:
        out = heading_core(t)
    out = num + out
    return f"*{out}*" if star else out


# =================================================================================================================
# The six vāras: heads, questions, explanation clauses
# =================================================================================================================
CATW = {"kusal": "thiện", "akusal": "bất thiện", "abyākat": "không xác định về mặt đạo đức"}
VERBS = {   # Pāli verb word of a vāra → (lead before X, after X)   «LEAD X mà có Y»
    "paṭicca": ("tùy thuộc vào ", ""),                  # Paṭiccavāra (approved sample)
    "sahajāto": ("cùng sinh với ", ""), "sahajātā": ("cùng sinh với ", ""), "sahajātaṃ": ("cùng sinh với ", ""),
    "paccayā": ("lấy ", " làm điều kiện"),            # Paccayavāra (termbase paccayā «lấy … làm điều kiện»)
    "nissāya": ("nương tựa vào ", ""),                 # Nissayavāra (termbase nissāya «nương tựa vào»)
    "saṃsaṭṭho": ("hòa lẫn với ", ""), "saṃsaṭṭhā": ("hòa lẫn với ", ""), "saṃsaṭṭhaṃ": ("hòa lẫn với ", ""),
    "sampayutto": ("gắn liền với ", ""), "sampayuttā": ("gắn liền với ", ""), "sampayuttaṃ": ("gắn liền với ", ""),
}
VARA_LEAD = {v: VERBS[v] for v in ("paṭicca", "sahajāto", "paccayā", "nissāya", "saṃsaṭṭho", "sampayutto")}
VERB_RE = "|".join(sorted(map(re.escape, VERBS), key=len, reverse=True))


def lead(verb, x, capital=False):
    a, b = VERBS[verb]
    out = f"{a}{x}{b}"
    return cap(out) if capital else out


def cats(stems):
    return S.cats(stems)


HEAD_TOK = re.compile(rf"""
  (?P<Q>[Ss]iyā)(?=\ )
 |(?P<ACC>(?:(?:[Kk]usal|[Aa]kusal|[Aa]byākat)(?:aṃ|añca)\ )+dhammaṃ\ (?:{VERB_RE}))(?=[\s….,]|$)
 |(?P<ACC0>(?:(?:[Kk]usal|[Aa]kusal|[Aa]byākat)(?:aṃ|añca)\ )+dhammaṃ)(?=…)
 |(?P<NOM>(?:(?:kusal|akusal|abyākat)o\ (?:ca\ )?)+(?:dhammo|dhammā)(?:\ (?:uppajjeyyuṃ|uppajjeyya|uppajjanti|uppajjati))?)
 |(?P<ABL>[A-Za-zāīūṃṅñṭḍṇḷĀĪŪṬḌṆḶ]+paccayā)(?=[\s….,]|$)
 |(?P<CNT>(?:ekaṃ|dve|tīṇi|cattāri|pañca|nava))(?=[\s.]|$)
 |(?P<NOTE>\([^)]*\))
 |(?P<ELL>…)
 |(?P<SP>\ +)
 |(?P<DOT>\.)
""", re.X)


def flow(p):
    """A vāra head (Kusalaṃ dhammaṃ paṭicca kusalo dhammo uppajjati hetupaccayā), a Siyā question, or a bare
    condition chain, token by token; fragments cut by … keep their place (generalises S.tr_flow to the six vāras)."""
    out, last, question, pos = "", None, False, 0
    while pos < len(p):
        m = HEAD_TOK.match(p, pos)
        if not m and last in ("ELL", "SP") and out.endswith((PE, PE + " ")):
            # the head was cut and the explanation clauses follow without a dash
            rest = p[pos:].strip()
            return out.rstrip() + " " + (cap(tr_expl(rest)) if rest[:1].isupper() else tr_expl(rest))
        if not m and p.startswith(", ", pos) and last == "ABL":
            # «… uppajjanti kammapaccayā, akusalaṃ ekaṃ khandhañca …» (explanation after a comma, no dash)
            return out.rstrip() + ", " + tr_expl(p[pos + 2:])
        need(m, f"head at {p[pos:pos + 50]!r}")
        pos = m.end()
        kind, t = m.lastgroup, m.group(0)
        if kind == "SP":
            if out and not out.endswith(" "):
                out += " "
            continue
        if kind == "ELL":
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
        start = not out or out.endswith(". ") or out.endswith("? ")
        if kind == "Q":
            out += "Phải chăng" if t[0] == "S" else "phải chăng"
            question = True
        elif kind == "ACC":
            stems = re.findall(r"(akusal|kusal|abyākat)(?:aṃ|añca)", t.lower())
            verb = t.split(" ")[-1]
            out += lead(verb, cats(stems), capital=t[0].isupper() and not question)
        elif kind == "ACC0":
            stems = re.findall(r"(akusal|kusal|abyākat)(?:aṃ|añca)", t.lower())
            out += cap(cats(stems)) if start else cats(stems)
        elif kind == "NOTE":
            out = out.rstrip() + " " + (INLINE_NOTES.get(t) or note_vi(t))
        elif kind == "NOM":
            stems = re.findall(r"(akusal|kusal|abyākat)o", t)
            verb = " có thể sinh khởi" if "uppajjey" in t else (" sinh khởi" if "uppajj" in t else "")
            out += f"mà {cats(stems)}{verb}"
        elif kind == "ABL":
            stem, neg = abl_word(t)
            v = abl_vi(stem, neg)
            if last == "ABL" and out.endswith(" "):
                out = out[:-1] + ", "
            out += cap(v) if (t[0].isupper() or start) else v
        elif kind == "CNT":
            out += f"có {num_vi(t)}"
        last = kind
    return out.rstrip()


# --- noun phrases of the explanations --------------------------------------------------------------------------
MODS = {}
for _base, _vi in (("kusal", "thiện"), ("akusal", "bất thiện"),
                   ("vipākābyākat", "không xác định về mặt đạo đức thuộc quả của nghiệp"),
                   ("kiriyābyākat", "không xác định về mặt đạo đức mang tính chức năng"),
                   ("abyākat", "không xác định về mặt đạo đức")):
    for _e in ("aṃ", "e", "ā", "o", "āni", "ānaṃ", "assa", "ñca", "añca"):
        MODS[_base + _e] = _vi
for _base, _vi in (("bāhir", "thuộc phần bên ngoài"), ("āhārasamuṭṭhān", "do dưỡng chất sinh ra"),
                   ("utusamuṭṭhān", "do thời tiết sinh ra"), ("vicikicchāsahagat", "có sự hoài nghi đi kèm"),
                   ("uddhaccasahagat", "có sự xao động đi kèm"), ("pañcaviññāṇasahagat", "có năm loại thức đi kèm"),
                   ("sampayuttak", "gắn liền")):
    for _e in ("aṃ", "e", "ā", "o", "ānaṃ", "assa"):
        MODS[_base + _e] = _vi
MODS["asaññasattānaṃ"] = "ở chúng sinh Vô Tưởng"
MODS["vipākānaṃ"] = "là quả của nghiệp"          # vipākānaṃ khandhānaṃ (S: «cho các khối là quả của nghiệp»)
PREMODS = {"ahetukaṃ": "không có gốc rễ", "ahetuke": "không có gốc rễ", "ahetukā": "không có gốc rễ"}
NUMW = {"ekaṃ": "một", "eko": "một", "ekassa": "một", "tayo": "ba", "tiṇṇannaṃ": "ba", "dve": "hai", "dvinnaṃ": "hai"}
NOUNS = {   # word → (template with {M} for modifiers, plural?)
    "khandhaṃ": ("khối{M}", False), "khandho": ("khối{M}", False), "khandhassa": ("khối{M}", False),
    "khandhe": ("khối{M}", True), "khandhā": ("khối{M}", True), "khandhānaṃ": ("khối{M}", True),
    "mahābhūtaṃ": ("yếu tố cơ bản{M}", False), "mahābhūtassa": ("yếu tố cơ bản{M}", False),
    "mahābhūte": ("yếu tố cơ bản{M}", True), "mahābhūtā": ("yếu tố cơ bản{M}", True),
    "mahābhūtānaṃ": ("yếu tố cơ bản{M}", True),
    "vatthu": ("chỗ dựa{M}", False), "vatthuṃ": ("chỗ dựa{M}", False), "vatthussa": ("chỗ dựa{M}", False),
    "cetanā": ("chủ ý{M}", False), "moho": ("sự si mê{M}", False),
    "hetū": ("gốc rễ{M}", True), "āhārā": ("dưỡng chất{M}", True), "indriyā": ("năng lực{M}", True),
    "jhānaṅgāni": ("chi phần{M} của tầng thiền", True), "maggaṅgāni": ("chi phần{M} của con đường", True),
}
FIXED_NP = {   # whole noun phrases (any case) → Vietnamese
    "cittasamuṭṭhānaṃ rūpaṃ": "vật chất do tâm sinh ra", "kaṭattārūpaṃ": "vật chất do nghiệp đã tạo sinh ra",
    "upādārūpaṃ": "vật chất phái sinh", "rūpajīvitindriyaṃ": "năng lực sống thuộc vật chất",
    "cittasamuṭṭhānānaṃ rūpānaṃ": "vật chất do tâm sinh ra", "kaṭattārūpānaṃ": "vật chất do nghiệp đã tạo sinh ra",
    "upādārūpānaṃ": "vật chất phái sinh", "imassa kāyassa": "thân này",
    "purejātassa imassa kāyassa": "thân này đã sinh ra trước",
    "kabaḷīkāro āhāro": "thức ăn trong vai trò dưỡng chất",
}
for _vin, _ay, _ind, _vi, _objp, _objvi in S.SENSE:
    FIXED_NP[f"{_ay}āyatanaṃ"] = f"lĩnh vực {_vi}"
    FIXED_NP[f"{_objp}āyatanaṃ"] = f"lĩnh vực {_objvi}"
    FIXED_NP[f"{_vin}viññāṇaṃ"] = f"thức qua {_vi}"
    FIXED_NP[f"{_vin}viññāṇassa"] = f"thức qua {_vi}"
    FIXED_NP[f"{'cakkhu' if _ind == 'cakkhu' else _ind}{'ndriyaṃ' if _ind == 'cakkhu' else 'indriyaṃ'}"] = \
        f"năng lực {_vi}"
FIXED_NP["ghāṇaviññāṇaṃ"] = FIXED_NP["ghānaviññāṇaṃ"]
CA_PRODUCTS = {   # "X-ñca rūpaṃ" / "kaṭattā ca rūpaṃ" / "vatthu ca" — the second member of «Y và Z»
    "cittasamuṭṭhānañca rūpaṃ": "vật chất do tâm sinh ra", "kaṭattā ca rūpaṃ": "vật chất do nghiệp đã tạo sinh ra",
    "vatthu ca": "chỗ dựa", "cittasamuṭṭhānānañca rūpānaṃ": "vật chất do tâm sinh ra",
    "kaṭattā ca rūpānaṃ": "vật chất do nghiệp đã tạo sinh ra", "vatthussa ca": "chỗ dựa",
}
TIME = dict(S.TIME)
TIME.update({"ahetukapaṭisandhikkhaṇe": "khoảnh khắc kết nối tái sinh không có gốc rễ",
             "arūpe": "ở cõi không hình sắc"})


def before_cut(s):
    """Text before a cut «…»: a time word keeps no comma there (Pāli «paṭisandhikkhaṇe…pe…» has none), so
    «khoảnh khắc kết nối tái sinh…», never «…tái sinh,…»; the comma after a time word stays everywhere else."""
    s = s.rstrip()
    if s.endswith(",") and s[:-1].lower().endswith(tuple(v.lower() for v in TIME.values())):
        s = s[:-1]
    return s


def np_simple(words):
    """[premods] [mods] [num] noun → «[num | các] noun-with-mods»; mods cut by … keep their «…»."""
    mods, pre, num, noun = [], [], None, None
    for w in words:
        bare = w.rstrip("…")
        if bare in PREMODS:
            pre.append(PREMODS[bare])
        elif bare in MODS:
            mods.append((MODS[bare], w.endswith("…")))
        elif w in NUMW:
            num = NUMW[w]
        elif w in NOUNS:
            need(noun is None, f"two nouns in {words!r}")
            noun = NOUNS[w]
        else:
            raise Unplaced(f"np word {w!r} in {' '.join(words)!r}")
    need(noun, f"no noun in {' '.join(words)!r}")
    m_txt = ""
    own = {MODS[x + "aṃ"] for x in CUT_LIST} | {MODS["asaññasattānaṃ"]}
    for i, (v, ell) in enumerate(mods):                  # bāhiraṃ āhārasamuṭṭhānaṃ utusamuṭṭhānaṃ …: a list, no «hay»
        sep = ", " if v in own and mods[min(i + 1, len(mods) - 1)][0] in own else " hay "
        m_txt += v + (PE + " " if ell else (sep if i < len(mods) - 1 else ""))
    m_txt = m_txt.strip()
    if pre:
        m_txt = ", ".join(pre) + (", " + m_txt if m_txt else "")
    body = put_mods(noun[0], m_txt)
    head = f"{num} {body}" if num else (f"các {body}" if noun[1] else body)
    return head


def put_mods(template, m_txt):
    """The noun template with its modifiers: «khối{M}»; the factors take the modifier before their genitive («các chi
    phần thiện của tầng thiền», review A4), except an «là …» modifier, which stays last."""
    if " của " in template and m_txt.startswith("là "):
        template = template.replace("{M}", "") + "{M}"
    return template.replace("{M}", (" " + m_txt) if m_txt else "")


LONG_MOD = re.compile(r"\b(?:với|bằng|có|không phải là) ")     # a modifier whose object list the next noun could join


def long_mod(a):
    """True if the phrase ENDS in a «với / bằng / có / không phải là» modifier (APPROVED D1)."""
    return bool(LONG_MOD.search(re.split(r", | nhưng ", a)[-1].replace("không có gì cả", "")))


def join_and(a, b):
    """«A và B»; after a long modifier of A «A, cùng với B» (APPROVED D1: «các khối không gắn liền với sự bám víu, cùng
    với sự tham lam», one marker for two or more members)."""
    if ", cùng với " in a:
        return f"{a} và {b}"
    return f"{a}, cùng với {b}" if long_mod(a) else f"{a} và {b}"


def join_items(vs):
    """Two or more «ca» items: «A và B», «A, B và C»; after a long modifier of the first «A, cùng với B (, C) và D» (D1); a
    second group of aggregates after such a group: «A, cùng với B, và C, cùng với D»."""
    groups = [[vs[0]]]
    for v in vs[1:]:
        g = groups[-1]
        if len(g) > 1 and long_mod(g[0]) and re.match(r"(?:các|một|hai|ba) khối ", v):
            groups.append([v])
        else:
            g.append(v)
    outs = []
    for g in groups:
        if len(g) == 1:
            outs.append(g[0])
        elif len(g) == 2:
            outs.append(join_and(g[0], g[1]))
        else:
            head, rest = (g[0] + ", cùng với ", g[1:]) if long_mod(g[0]) else ("", g)
            outs.append(f"{head}{', '.join(rest[:-1])} và {rest[-1]}")
    return ", và ".join(outs)


def np_vi(p):
    """A noun phrase with optional coordination (X ca Y ca / Xñca Yñca / fixed phrases)."""
    p = p.strip()
    if p in FIXED_NP:
        return FIXED_NP[p]
    if m := re.fullmatch(r"(.+?) ca (.+?) ca", p):                 # kusale khandhe ca mahābhūte ca
        return join_and(np_vi(m.group(1)), np_vi(m.group(2)))
    if m := re.fullmatch(r"(.+?)ñca (.+?)ñca", p):                 # ekaṃ khandhañca vatthuñca
        a, b = m.group(1) + "ṃ", m.group(2) + "ṃ"
        return join_and(np_vi(a), np_vi(b))
    if m := re.fullmatch(r"(.+?) ca (.+?)ñca", p):                 # tayo khandhe ca vatthuñca
        return join_and(np_vi(m.group(1)), np_vi(m.group(2) + 'ṃ'))
    return np_simple(p.split(" "))


def products_vi(p):
    """What arises: «ba khối và vật chất do tâm sinh ra», «vật chất do tâm sinh ra, vật chất phái sinh» …"""
    items, rest = [], p.strip()
    while rest:
        for pali, vi in sorted(CA_PRODUCTS.items(), key=lambda x: -len(x[0])):
            if rest.startswith(pali) and (len(rest) == len(pali) or rest[len(pali)] == " "):
                items.append((True, vi))
                rest = rest[len(pali):].lstrip()
                break
        else:
            for pali, vi in sorted(FIXED_NP.items(), key=lambda x: -len(x[0])):
                if rest.startswith(pali) and (len(rest) == len(pali) or rest[len(pali)] == " "):
                    items.append((False, vi))
                    rest = rest[len(pali):].lstrip()
                    break
            else:
                # one simple NP: [mods] [num] noun
                ws = rest.split(" ")
                k = 0
                while k < len(ws) and (ws[k].rstrip("…") in MODS or ws[k] in PREMODS or ws[k] in NUMW):
                    k += 1
                need(k < len(ws) and ws[k] in NOUNS, f"product {rest!r}")
                items.append((False, np_simple(ws[:k + 1])))
                rest = " ".join(ws[k + 1:])
    out = items[0][1]
    for with_ca, vi in items[1:]:
        out = join_and(out, vi) if with_ca else out + ", " + vi
    return out


ACC_FINAL = ("vatthuṃ", "khandhe", "mahābhūte")


def vara_clause(c):
    """One explanation clause: [time] X VERB [Y] → «[time, ]LEAD X mà có Y» (Y absent: «LEAD X»);
    [Y] X Zpaccayā (no verb) → «[Y ]LEAD X, do điều kiện Z» (D3); a lone time word; a lone count «có N»."""
    c = c.strip()
    if c[:1].isupper() and low(c) != c:
        return cap(vara_clause(low(c)))
    if c in TIME:
        return TIME[c]
    if re.fullmatch(r"(?:ekaṃ|dve|tīṇi|cattāri|pañca|nava)", c):
        return f"có {num_vi(c)}"
    time = ""
    if c.startswith("arūpe {āruppe (sabbattha)} "):                # ^7-2-352: variant valid everywhere
        time, c = TIME["arūpe"] + " [dị bản (ở mọi chỗ): āruppe], ", c[len("arūpe {āruppe (sabbattha)} "):]
    first = c.split(" ", 1)[0]
    if first in TIME and " " in c:
        time, c = TIME[first] + ", ", c.split(" ", 1)[1]
    ws = [x.rstrip("…") for x in c.split()]
    if ws and all(x in MODS for x in ws):                          # a cut modifier only («vipākābyākataṃ…»)
        cut = all(x.startswith(CUT_LIST) or x == "asaññasattānaṃ" for x in ws)
        return time + "".join(MODS[x] + ("… " if y.endswith("…") else ", " if cut else " ")
                              for x, y in zip(ws, c.split())).rstrip(" ,")
    m = re.fullmatch(rf"(.+?) ({VERB_RE})(?: (.+))?", c)
    if m and m.group(2) in VERBS:
        x, verb, y = m.group(1), m.group(2), m.group(3)
        out = time + lead(verb, np_vi(x))
        if y:
            out += f" mà có {products_vi(y)}"
        return out
    m = re.fullmatch(r"(?:(.+) )?(\S+)paccayā", c)                 # vatthuṃ purejātapaccayā / khandhā vatthuṃ …
    if m and (m.group(2) + "paccayā") and is_abl(m.group(2) + "paccayā"):
        stem, neg = abl_word(m.group(2) + "paccayā")
        np_ = m.group(1) or ""
        ws = np_.split(" ") if np_ else []
        need(ws and ws[-1] in ACC_FINAL, f"relation clause {c!r}")
        acc = ws[-1]
        acc_vi = np_vi(acc) if acc != "khandhe" else "các khối"
        if acc == "mahābhūte":
            acc_vi = "các yếu tố cơ bản"
        nom = " ".join(ws[:-1])
        rel = lead(VARA_STATE["verb"], acc_vi) + ","     # APPROVED D3 (aṭṭhakathā ^7-334: khandhe / vatthuṃ nissāya …)
        out = (products_vi(nom) + " " if nom else "") + f"{rel} {abl_vi(stem, neg)}"
        return time + out
    try:                                                           # what arises, after a cut («… dve khandhā»)
        return time + products_vi(c)
    except Unplaced:
        pass
    raise Unplaced(f"clause {c!r}")


VARA_HEAD = {"paṭicca": "paṭicca", "sahajāta": "sahajātā", "paccaya": "paccayā", "nissaya": "nissāya",
             "saṃsaṭṭha": "saṃsaṭṭhā", "sampayutta": "sampayuttā"}
VARA_STATE = {"verb": "paṭicca", "head": None}       # the vāra of the line being translated (for the cut «vatthuṃ Xpaccayā», D3)


def set_vara(body):
    """«tùy thuộc vào chỗ dựa, do …» by default; paccaya-vāra «lấy chỗ dựa làm điều kiện, do …»; nissaya-vāra «nương
    tựa vào chỗ dựa, do …» (a line without a vāra word keeps the vāra before it; a vāra heading resets it)."""
    if body.startswith("#"):
        if re.search(r"vār(?:o|ādi)\b", body):
            key = next((v for k, v in VARA_HEAD.items() if k in body.lower()), None)
            if key or "pañhā" in body.lower():
                VARA_STATE.update(verb="paṭicca", head=key)
    elif m := re.search(r"(?<!\w)(paṭicca|paccayā|nissāya|sahajāt(?:o|ā|aṃ)|saṃsaṭṭh(?:o|ā|aṃ)|sampayutt(?:o|ā|aṃ))(?=[\s…]) ?(?:…|\w)",
                        body):
        VARA_STATE["verb"] = m.group(1) if m.group(1) in ("paccayā", "nissāya") else "paṭicca"


CUT_LIST = ("bāhir", "āhārasamuṭṭhān", "utusamuṭṭhān")


def list_clause(c):
    """A clause after the cut list «bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… X»: the list joins its own noun
    («… ekaṃ mahābhūtaṃ»); before another noun (vatthuṃ, khandhe, plural mahābhūte, āpodhātuṃ …) its members stand
    alone as cut pieces, and asaññasattānaṃ keeps only the noun whose product belongs to it (kaṭattārūpa,
    rūpajīvitindriya)."""
    if c[:1].isupper() and low(c) != c:
        return cap(list_clause(low(c)))
    ws, k = c.split(), 0
    while k < len(ws) and ws[k].startswith(CUT_LIST):        # (a list without cuts inside: cut only after its last word)
        k += 1
    while k and not ws[k - 1].endswith("…"):
        k -= 1
    rest = " ".join(ws[k:])
    bare = re.fullmatch(r"(?:\S+ )*mahābhūtaṃ", rest)      # cut before its verb: no noun to join
    if not k or not rest or re.match(r"(?:\S+ ){0,4}(?:ekaṃ )?mahābhūt(?:aṃ|assa)\b", rest) and not bare \
            or all(x.rstrip("…") in MODS or x.rstrip("…") in NUMW for x in ws[k:]):
        return vara_clause(c)
    out = "".join(MODS[x.rstrip("…")] + (PE + " " if x.endswith("…") else ", ") for x in ws[:k]).rstrip()
    if ws[k].startswith("asaññasattānaṃ") and not bare and not re.search(r"kaṭattārūp|rūpajīvitindriya", rest):
        out += " " + MODS["asaññasattānaṃ"] + (PE if ws[k].endswith("…") else ",")
        rest = " ".join(ws[k + 1:])
    return f"{out} {vara_clause(rest)}"


def tr_expl(e):
    """The explanation after the dash (or a clause sentence): clauses split at «, » / «; » (kept); cut points «…»
    inside a clause keep their place; a final «.» is kept (absorbed after «…»)."""
    if m := re.fullmatch(r"(.*?)\s*(\([^()]*\))(\.?)", e):          # trailing inline note
        if m.group(1):
            main = tr_expl(m.group(1))
            return main + " " + (INLINE_NOTES.get(m.group(2)) or note_vi(m.group(2))) + m.group(3)
    end = ""
    if e.endswith("…."):
        e, end = e[:-1], ""
    elif e.endswith("."):
        e, end = e[:-1], "."
    out = []
    for part in re.split(r"(, |; )", e):
        if part in (", ", "; "):
            out.append(part)
            continue
        # cut fragments; a fragment that is a single modifier joins the next (bāhiraṃ… āhārasamuṭṭhānaṃ… X)
        frags = re.split(r"(…)", part)
        pieces, buf = [], ""
        for f in frags:
            if f == "…":
                bw = [x.rstrip("…") for x in buf.split()]
                if bw and all(x in MODS or low(x) in MODS and low(x).startswith(CUT_LIST) for x in bw) \
                        and not any("viññāṇasahagat" in x for x in bw):   # «kāyaviññāṇasahagataṃ…» is its own cut member
                    buf = buf.strip() + "… "
                    continue
                pieces.append(buf)
                pieces.append("…")
                buf = ""
            else:
                buf += f
        pieces.append(buf)
        txt = ""
        for pc in pieces:
            if pc == "…":
                txt = before_cut(txt) + PE
            elif pc.strip():
                txt += (" " if txt and not txt.endswith(" ") else "") + list_clause(re.sub(r"… +", "… ", pc.strip()))
            elif pc.startswith(" "):
                txt += " "
        out.append(txt.strip())
    return "".join(out).rstrip() + end


# =================================================================================================================
# Counts (Saṅkhyāvāra): Hetuyā nava, … / Hetupaccayā ārammaṇe tīṇi, … / runs / nahetu …
# =================================================================================================================
INLINE_NOTES = {
    "(saṃkhittaṃ)": "(đã được tóm lược)", "(saṃkhittaṃ.)": "(đã được tóm lược.)",
    "(Saṃkhittaṃ)": "(Đã được tóm lược)", "(Saṃkhittaṃ.)": "(Đã được tóm lược.)",
    "(mūlakaṃ saṃkhittaṃ)": "(chuỗi khởi đầu đã được tóm lược)", "(kātabbaṃ)": "(nên được làm)",
    "(sabbattha)": "(ở mọi chỗ)", "(sabbattha dve)": "(ở mọi chỗ đều có hai)",
    "(sabbattha ekaṃ)": "(ở mọi chỗ đều có một)",
    "(sabbattha satta)": "(ở mọi chỗ đều có bảy)",
    "(naārammaṇapaccayasadisaṃ)": f"(giống như {name_of('ārammaṇa', True)})",
}


def tr_count(s):
    """A count sentence (with its final «.» or «…»). Prefix: condition ablatives (cut by …) or a run «…-Xnti»;
    then items «Xe N» separated by «, » (a missing comma is supplied: rendered as meant)."""
    end = "."
    body = s
    if body.endswith("…."):
        body, end = body[:-2], PE
    elif body.endswith("…"):
        body, end = body[:-1], PE
    elif body.endswith("."):
        body = body[:-1]
    else:
        end = ""
    toks = re.findall(r"\((?:[^(){}]|\{[^{}]*\})*\)|[^\s,;…]+|…|,|;", body)
    items = []          # (text, sep_before) ; sep_before in {None, ',', ';', ' '}
    sep, i, n_items = None, 0, 0
    while i < len(toks):
        t = toks[i]
        if t in (",", ";"):
            sep = t
            i += 1
            continue
        if t == "…":
            need(items, f"count starts with … {s[:60]!r}")
            items[-1] = (items[-1][0] + PE, items[-1][1])
            sep = " "
            i += 1
            continue
        if t.startswith("("):
            items.append((INLINE_NOTES.get(t) or note_vi(t), sep or " "))
            sep = " "                    # «…, (sabbattha ekaṃ) novigate …»: no comma after the note
            i += 1
            continue
        if run_word(t):
            stems = seg_run(run_word(t))
            if i + 1 < len(toks) and toks[i + 1] in S.PALI_NUM:
                items.append((run_vi(stems, toks[i + 1]), sep))
                i += 2
            else:
                items.append((run_vi(stems, prefix=True), sep))
                i += 1
            sep = None
            continue
        if is_abl(t):
            stem, neg = abl_word(t)
            items.append((abl_vi(stem, neg), sep or ","))
            sep = None
            i += 1
            continue
        if is_loc(t):
            need(i + 1 < len(toks) and toks[i + 1] in S.PALI_NUM, f"count without number at {t!r}")
            stem, neg = loc_word(t)
            items.append((count_item(stem, neg, toks[i + 1]), sep or ","))
            sep = None
            i += 2
            continue
        raise Unplaced(f"count token {t!r} in {s[:80]!r}")
    res = ""
    for k, (txt, sp) in enumerate(items):
        if k == 0:
            res = cap(txt) if s[:1].isupper() else txt
        elif res.endswith(PE) or sp == " ":
            res += " " + txt
        elif sp == ";":
            res += "; " + txt
        else:
            res += ", " + txt
    if end == PE:
        res = res if res.endswith(PE) else res + PE
    else:
        res += end
    return res


def run_word(t):
    """A ghaṭanā run word 'Hetu-sahajāta-…-avigatanti' / 'Upanissaya-ārammaṇādhipatīti' → the stems string, or ''."""
    lt = low(t)
    m = re.fullmatch(r"(.+?)(nti|īti|ūti)", lt)
    if not m:
        return ""
    body = m.group(1) + {"nti": "", "īti": "i", "ūti": "u"}[m.group(2)]
    body = body.replace("-", "")
    return body if seg_ok(body) else ""


def seg_ok(t):
    try:
        seg_run(t.replace("-", ""))
        return True
    except Unplaced:
        return False


def is_count_sentence(s):
    w = re.findall(r"[^\s,;…]+", re.sub(r"\([^)]*\)", " ", s))
    if not w:
        return False
    w0 = w[0].rstrip(".")
    if is_loc(w0):
        return len(w) > 1 and w[1].rstrip(".") in S.PALI_NUM
    if run_word(w0):
        return True
    if is_abl(w0):
        rest = [x.rstrip(".") for x in w[1:]]
        k = 0
        while k < len(rest) and is_abl(rest[k]):
            k += 1
        return k < len(rest) and is_loc(rest[k])
    return False


# =================================================================================================================
# Pañhāvāra: «A làm điều kiện bằng điều kiện X cho B», sub-kinds, narratives
# =================================================================================================================
SUBKIND = {   # sub-kind labels (termbase; coordinator rules)
    "ārammaṇādhipati": "chủ đạo theo đối tượng", "sahajātādhipati": "chủ đạo theo sự cùng sinh",
    "ārammaṇūpanissayo": "nương tựa mạnh mẽ theo đối tượng",
    "anantarūpanissayo": "nương tựa mạnh mẽ theo sự kế cận", "pakatūpanissayo": "nương tựa mạnh mẽ tự nhiên",
    "ārammaṇapurejātaṃ": "sinh trước theo đối tượng", "vatthupurejātaṃ": "sinh trước theo chỗ dựa",
    "sahajātā": "cùng sinh", "sahajātaṃ": "cùng sinh", "sahajāto": "cùng sinh",
    "nānākkhaṇikā": "khác thời điểm", "purejātaṃ": "sinh trước", "pacchājātaṃ": "sinh sau",
    "pacchājātā": "sinh ra sau", "āhāraṃ": "dưỡng chất", "indriyaṃ": "năng lực",
}
PANHA_HEAD = re.compile(r"(Kusalo|Akusalo|Abyākato)(?: ca (abyākato) ca)? dhamm(?:o|ā) "
                        r"(kusalassa|akusalassa|abyākatassa)(?: ca (abyākatassa) ca)? dhammassa")


def panha_head(m):
    subj = [m.group(1).lower()[:-1]] + ([m.group(2)[:-1]] if m.group(2) else [])
    obj = [m.group(3)[:-4]] + ([m.group(4)[:-4]] if m.group(4) else [])
    return cap(cats(subj)), "cho " + cats(obj)


def labels_vi(t):
    """'ārammaṇūpanissayo, anantarūpanissayo' / 'sahajātā, nānākkhaṇikā {…}' → Vietnamese label list."""
    out = []
    for part in t.split(", "):
        var = ""
        if m := re.fullmatch(r"(\S+) (\{.+\})", part):
            part, var = m.group(1), " " + S.variant(m.group(2))
        need(low(part) in SUBKIND, f"label {part!r}")
        v = SUBKIND[low(part)]
        out.append((cap(v) if part[0].isupper() else v) + var)
    return ", ".join(out)


# --- Pañhā noun phrases: (case, Vietnamese). Case N = subject, D = object («cho …»), G = genitive (« của …») -----
PLEX = {}


def _p(case, vi, *forms):
    for f in forms:
        PLEX[f] = (case, vi)


for _ay, _vi in (("cakkhāyatanaṃ", "lĩnh vực mắt"), ("sotāyatanaṃ", "lĩnh vực tai"), ("ghānāyatanaṃ", "lĩnh vực mũi"),
                 ("jivhāyatanaṃ", "lĩnh vực lưỡi"), ("kāyāyatanaṃ", "lĩnh vực thân"),
                 ("rūpāyatanaṃ", "lĩnh vực hình sắc"), ("saddāyatanaṃ", "lĩnh vực âm thanh"),
                 ("gandhāyatanaṃ", "lĩnh vực mùi"), ("rasāyatanaṃ", "lĩnh vực vị"),
                 ("phoṭṭhabbāyatanaṃ", "lĩnh vực vật xúc chạm")):
    _p("N", _vi, _ay)
for _vin, _vi in (("cakkhu", "mắt"), ("sota", "tai"), ("ghāna", "mũi"), ("jivhā", "lưỡi"), ("kāya", "thân")):
    _p("D", f"thức qua {_vi}", f"{_vin}viññāṇassa")
for _ind, _vi in (("cakkhundriyaṃ", "năng lực mắt"), ("sotindriyaṃ", "năng lực tai"), ("ghānindriyaṃ", "năng lực mũi"),
                  ("jivhindriyaṃ", "năng lực lưỡi"), ("kāyindriyaṃ", "năng lực thân")):
    _p("N", _vi, _ind)
_ARUPA = {"ākāsānañcāyatana": "lĩnh vực không gian vô tận", "viññāṇañcāyatana": "lĩnh vực thức vô tận",
          "ākiñcaññāyatana": "lĩnh vực không có gì cả",
          "nevasaññānāsaññāyatana": "lĩnh vực không phải tri giác cũng không phải không tri giác"}
for _k, _vi in _ARUPA.items():
    _p("N", _vi, _k + "ṃ")
    _p("D", _vi, _k + "ssa")
    _p("N", f"tâm thiện thuộc {_vi}", _k + "kusalaṃ")          # «tâm» made explicit (the Pāli neuter = citta)
    _p("D", f"tâm thiện thuộc {_vi}", _k + "kusalassa")
    _p("N", f"tâm mang tính chức năng thuộc {_vi}", _k + "kiriyaṃ")
    _p("D", f"tâm mang tính chức năng thuộc {_vi}", _k + "kiriyassa")
    _p("D", f"tâm là quả của nghiệp thuộc {_vi}", _k + "vipākassa")
    _p("N", f"công việc chuẩn bị của {_vi}", _k + "ssa parikammaṃ")
_ORD = {"paṭham": "thứ nhất", "dutiy": "thứ hai", "tatiy": "thứ ba", "catutth": "thứ tư"}
for _k, _vi in _ORD.items():
    _p("N", f"tầng thiền {_vi}", f"{_k}aṃ jhānaṃ")
    _p("D", f"tầng thiền {_vi}", f"{_k}assa jhānassa")
    _p("N", f"công việc chuẩn bị của tầng thiền {_vi}", f"{_k}assa jhānassa parikammaṃ")
    _p("N", f"con đường {_vi}", f"{_k}o maggo")
    _p("D", f"con đường {_vi}", f"{_k}assa maggassa")
    _p("N", f"công việc chuẩn bị của con đường {_vi}", f"{_k}assa maggassa parikammaṃ")
_ABHI = {"iddhividhañāṇ": "hiểu biết về các loại thần thông", "cetopariyañāṇ": "hiểu biết bao quát tâm",
         "pubbenivāsānussatiñāṇ": "hiểu biết về sự nhớ lại các đời sống trước",
         "yathākammūpagañāṇ": "hiểu biết về các chúng sinh đi theo nghiệp của mình",
         "anāgataṃsañāṇ": "hiểu biết về phần tương lai"}
for _k, _vi in _ABHI.items():
    _p("N", _vi, _k + "aṃ")
    _p("D", _vi, _k + "assa")
    _p("N", f"công việc chuẩn bị của {_vi}", _k + "assa parikammaṃ")
_p("N", "thiên nhãn", "dibbacakkhu")
_p("N", "yếu tố thiên nhĩ", "dibbasotadhātu")
_p("D", "yếu tố thiên nhĩ", "dibbāya sotadhātuyā")
_p("N", "công việc chuẩn bị của thiên nhãn", "dibbassa cakkhussa parikammaṃ")
_p("D", "thiên nhãn", "dibbassa cakkhussa")
_p("N", "công việc chuẩn bị của yếu tố thiên nhĩ", "dibbāya sotadhātuyā parikammaṃ")
_PATI = {"attha": "ý nghĩa", "dhamma": "các hiện tượng", "nirutti": "cách diễn đạt", "paṭibhāna": "tài ứng đáp"}
for _k, _vi in _PATI.items():
    _p("D", f"hiểu biết thông suốt về {_vi}", f"{_k}ppaṭisambhidāya")
_p("D", "sự thông thạo về điều có thể xảy ra và điều không thể xảy ra", "ṭhānāṭhānakosallassa")
_p("G", "những người còn đang tu học", "sekkhānaṃ")
_p("G", "bậc A-la-hán", "arahato")
for _f, _case, _vi in (
        ("nibbānaṃ", "N", "Niết-bàn"), ("phalassa", "D", "thành quả"), ("āvajjanāya", "D", "sự hướng đến"),
        ("gotrabhussa", "D", "sự chuyển đổi dòng dõi"), ("vodānassa", "D", "sự trong sạch"),
        ("maggassa", "D", "con đường"), ("anulomaṃ", "N", "sự thuận theo"), ("gotrabhu", "N", "sự chuyển đổi dòng dõi"),
        ("vodānaṃ", "N", "sự trong sạch"), ("maggo", "N", "con đường"), ("kusalaṃ", "N", "điều thiện"),
        ("akusalaṃ", "N", "điều bất thiện"), ("vuṭṭhānassa", "D", "sự xuất khỏi"),
        ("phalasamāpattiyā", "D", "thành tựu thiền thuộc thành quả"),
        ("sekkhāya phalasamāpattiyā", "D", "thành tựu thiền thuộc thành quả của người còn đang tu học"),
        ("arahato anulomaṃ", "N", "sự thuận theo của bậc A-la-hán"),
        ("nirodhā vuṭṭhahantassa nevasaññānāsaññāyatanakusalaṃ", "N",
         "tâm thiện thuộc lĩnh vực không phải tri giác cũng không phải không tri giác của người đang xuất khỏi sự "
         "chấm dứt"),
        ("nirodhā vuṭṭhahantassa nevasaññānāsaññāyatanakiriyaṃ", "N",
         "tâm mang tính chức năng thuộc lĩnh vực không phải tri giác cũng không phải không tri giác của người đang "
         "xuất khỏi sự chấm dứt"),
        ("bhavaṅgaṃ", "N", "dòng sống tiềm tàng"), ("kiriyaṃ", "N", "tâm mang tính chức năng"),
        ("āvajjanā", "N", "sự hướng đến"), ("vatthu", "N", "chỗ dựa"), ("vatthussa", "D", "chỗ dựa"),
        ("vatthussa ca", "D+", "chỗ dựa"), ("khandhā", "N", "các khối"), ("khandhānaṃ", "D", "các khối"),
        ("mahābhūtā", "N", "các yếu tố cơ bản"), ("cetanā", "N", "chủ ý"),
        ("kabaḷīkāro āhāro", "N", "thức ăn trong vai trò dưỡng chất"),
        ("kabaḷīkāro āhāro ca", "N+", "thức ăn trong vai trò dưỡng chất"),
        ("rūpajīvitindriyaṃ", "N", "năng lực sống thuộc vật chất"),
        ("rūpajīvitindriyañca", "N+", "năng lực sống thuộc vật chất"),
        ("imassa kāyassa", "D", "thân này"), ("purejātassa imassa kāyassa", "D", "thân này đã sinh ra trước"),
        ("cittasamuṭṭhānānaṃ rūpānaṃ", "D", "vật chất do tâm sinh ra"),
        ("cittasamuṭṭhānānañca rūpānaṃ", "D+", "vật chất do tâm sinh ra"),
        ("kaṭattā ca rūpānaṃ", "D+", "vật chất do nghiệp đã tạo sinh ra"),
        ("kaṭattārūpānaṃ", "D", "vật chất do nghiệp đã tạo sinh ra"), ("upādārūpānaṃ", "D", "vật chất phái sinh"),
        ("kusalādhipati", "N", "yếu tố chủ đạo thiện"), ("akusalādhipati", "N", "yếu tố chủ đạo bất thiện"),
        ("vipākābyākatakiriyābyākatādhipati", "N",
         "yếu tố chủ đạo không xác định về mặt đạo đức thuộc quả của nghiệp hay không xác định về mặt đạo đức "
         "mang tính chức năng"),
        ("kusalaṃ kammaṃ", "N", "nghiệp thiện"), ("akusalaṃ kammaṃ", "N", "nghiệp bất thiện"),
        ("vipākassa", "D", "quả của nghiệp"), ("kiriyassa ca", "D+", "tâm mang tính chức năng"),
        ("saddhā", "N", "niềm tin"), ("sīlaṃ", "N", "giới hạnh"), ("sutaṃ", "N", "sự học hỏi"),
        ("cāgo", "N", "sự xả bỏ"), ("paññā", "N", "trí tuệ"), ("saddhāya", "D", "niềm tin"),
        ("sīlassa", "D", "giới hạnh"), ("sutassa", "D", "sự học hỏi"), ("cāgassa", "D", "sự xả bỏ"),
        ("paññāya", "D", "trí tuệ"), ("rāgo", "N", "sự tham đắm"), ("doso", "N", "sự sân hận"),
        ("moho", "N", "sự si mê"), ("māno", "N", "sự kiêu mạn"), ("diṭṭhi", "N", "quan điểm"),
        ("patthanā", "N", "sự mong ước"), ("rāgassa", "D", "sự tham đắm"), ("dosassa", "D", "sự sân hận"),
        ("mohassa", "D", "sự si mê"), ("mānassa", "D", "sự kiêu mạn"), ("diṭṭhiyā", "D", "quan điểm"),
        ("patthanāya", "D", "sự mong ước"), ("kāyikaṃ sukhaṃ", "N", "sự dễ chịu nơi thân"),
        ("kāyikaṃ dukkhaṃ", "N", "sự khó chịu nơi thân"), ("kāyikassa sukhassa", "D", "sự dễ chịu nơi thân"),
        ("kāyikassa dukkhassa", "D", "sự khó chịu nơi thân"), ("utu", "N", "thời tiết"), ("bhojanaṃ", "N", "thức ăn"),
        ("senāsanaṃ", "N", "chỗ ở"), ("phalasamāpatti", "N", "thành tựu thiền thuộc thành quả"),
        ("pāṇātipāto", "N", "việc sát hại sinh mạng"), ("pāṇātipātassa", "D", "việc sát hại sinh mạng"),
        ("adinnādānaṃ", "N", "việc lấy của không được cho"), ("adinnādānassa", "D", "việc lấy của không được cho"),
        ("kāmesumicchācāro", "N", "hành vi sai trái trong các dục lạc"),
        ("kāmesumicchācārassa", "D", "hành vi sai trái trong các dục lạc"),
        ("musāvādo", "N", "việc nói dối"), ("musāvādassa", "D", "việc nói dối"),
        ("pisuṇavācā", "N", "lời nói chia rẽ"), ("pisuṇāya vācāya", "D", "lời nói chia rẽ"),
        ("pharusavācā", "N", "lời nói thô ác"), ("pharusāya vācāya", "D", "lời nói thô ác"),
        ("samphappalāpo", "N", "việc nói lời phù phiếm"), ("samphappalāpassa", "D", "việc nói lời phù phiếm"),
        ("abhijjhā", "N", "sự thèm muốn"), ("abhijjhāya", "D", "sự thèm muốn"),
        ("byāpādo", "N", "ác ý"), ("byāpādassa", "D", "ác ý"),
        ("micchādiṭṭhi", "N", "quan điểm sai lầm"), ("micchādiṭṭhiyā", "D", "quan điểm sai lầm"),
        ("mātughātikammaṃ", "N", "nghiệp giết mẹ"), ("mātughātikammassa", "D", "nghiệp giết mẹ"),
        ("pitughātikammaṃ", "N", "nghiệp giết cha"), ("pitughātikammassa", "D", "nghiệp giết cha"),
        ("arahantaghātikammaṃ", "N", "nghiệp giết bậc A-la-hán"),
        ("arahantaghātikammassa", "D", "nghiệp giết bậc A-la-hán"),
        ("ruhiruppādakammaṃ", "N", "nghiệp làm chảy máu Như Lai"),
        ("ruhiruppādakammassa", "D", "nghiệp làm chảy máu Như Lai"),
        ("saṅghabhedakammaṃ", "N", "nghiệp chia rẽ Tăng đoàn"),
        ("saṅghabhedakammassa", "D", "nghiệp chia rẽ Tăng đoàn"),
        ("niyatamicchādiṭṭhi", "N", "quan điểm sai lầm cố định"),
        ("niyatamicchādiṭṭhiyā", "D", "quan điểm sai lầm cố định"),
):
    PLEX[_f] = (_case, _vi)
NUM_CASE = {"eko": "N", "ekaṃ": "N", "tayo": "N", "dve": "N", "ekassa": "D", "tiṇṇannaṃ": "D", "dvinnaṃ": "D"}
NOUN_CASE = {"khandho": "N", "khandhā": "N", "khandhassa": "D", "khandhānaṃ": "D", "mahābhūtaṃ": "N",
             "mahābhūtā": "N", "mahābhūtassa": "D", "mahābhūtānaṃ": "D", "hetū": "N", "āhārā": "N", "indriyā": "N",
             "jhānaṅgāni": "N", "maggaṅgāni": "N", "cetanā": "N", "vatthu": "N", "vatthussa": "D"}
PURIMA = {"purimā purimā": "trước, trước nữa", "pacchimānaṃ pacchimānaṃ": "sau, sau nữa",
          "pacchājātā": "sinh ra sau"}   # post-modifiers (pacchājātā «sinh ra sau», termbase)


def panha_chunks(words):
    """Greedy chunker: words → list of (case, vi, with_ca, kind) where kind is 'np' | 'ell' | 'comma' | 'note' |
    'trunc'. Compositional NPs: [purimā purimā] [mods] [num] noun [ca]."""
    out, i = [], 0
    while i < len(words):
        w = words[i]
        if w == "…":
            out.append(("", PE, False, "ell"))
            i += 1
            continue
        if w == ",":
            out.append(("", ",", False, "comma"))
            i += 1
            continue
        if w.startswith("("):
            out.append(("", INLINE_NOTES.get(w) or note_vi(w), False, "note"))
            i += 1
            continue
        if w in ("upanissaya",):                     # "upanissaya…pe…": the verb cut short (rendered once, at the end)
            out.append(("", "", False, "trunc"))
            i += 1
            continue
        hit = None
        for L in (6, 5, 4, 3, 2, 1):
            ph = " ".join(words[i:i + L])
            if low(ph) in PLEX and "…" not in words[i:i + L] and "," not in words[i:i + L]:
                hit = (L, PLEX[low(ph)])
                break
        if hit:
            L, (case, vi) = hit
            with_ca = case.endswith("+")
            i += L
            if i < len(words) and words[i] == "ca":
                with_ca = True
                i += 1
            out.append((case.rstrip("+"), vi, with_ca, "np"))
            continue
        if low(w) in TIME and not out:                   # Paṭisandhikkhaṇe … at the head of the sentence
            out.append(("T", TIME[low(w)], False, "time"))
            i += 1
            continue
        # compositional
        j, pur = i, ""
        if " ".join(words[j:j + 2]).lower() in PURIMA:
            pur = PURIMA[" ".join(words[j:j + 2]).lower()]
            j += 2
        elif low(words[j]) in PURIMA:
            pur = PURIMA[low(words[j])]
            j += 1
        k, ws = j, []
        while k < len(words) and (low(words[k]) in MODS or low(words[k]) in NUMW or low(words[k]) in PREMODS):
            if low(words[k]) in MODS and k + 1 < len(words) and words[k + 1] == "…":   # bāhiraṃ… āhāra…
                ws.append(low(words[k]) + "…")
                k += 2
                continue
            ws.append(low(words[k]))
            k += 1
        need(k < len(words) and low(words[k]) in NOUN_CASE, f"pañhā word {words[i]!r} in {' '.join(words)[:90]!r}")
        ws.append(low(words[k]))
        case = NOUN_CASE[ws[-1]]
        if not ws[-1].startswith("mahābhūt") or ws[-1] == "mahābhūtā" or words[k + 1:k + 2] == ["…"] \
                or "viññāṇasahagat" in ws[0]:              # bāhiraṃ… āhāra… utu… before another noun: cut pieces alone
            while len(ws) > 1 and ws[0].endswith("…") and (ws[0].startswith(CUT_LIST) or "viññāṇasahagat" in ws[0]):
                out += [("", MODS[ws[0].rstrip("…")], False, "note"), ("", PE, False, "ell")]
                ws = ws[1:]
        vi = np_simple([w_ for w_ in ws])
        if pur:
            vi += " " + pur
        with_ca = any(x.endswith("ñca") for x in ws[:-1])
        i = k + 1
        if i < len(words) and words[i] == "ca":
            with_ca = True
            i += 1
        out.append((case, vi, with_ca, "np"))
    return out


def tr_panha(s):
    """One Pañhā sentence ending «Xpaccayena paccayo» (possibly with cut groups and lists)."""
    end = ""
    if s.endswith("."):
        s, end = s[:-1], "."
    m = re.fullmatch(r"(.*?)\s*(\w+)paccayena paccayo", s)
    need(m, f"pañhā {s[:60]!r}")
    stem = m.group(2)
    need(stem in COND, f"pañhā condition {stem!r}")
    words = re.findall(r"\([^)]*\)|…|,|[^\s,…]+", m.group(1))
    capital = bool(words) and words[0][0].isupper()
    chunks = panha_chunks(words)
    # groups split at ell
    groups, cur = [], []
    for c in chunks:
        if c[3] == "ell":
            groups.append(cur)
            cur = []
        else:
            cur.append(c)
    groups.append(cur)
    nd = [[c[0] for c in g if c[3] == "np"] for g in groups]
    flat = [x for g in nd for x in g]
    need(flat and flat[0] == "N", f"pañhā without subject {s[:70]!r}")
    verb = f"làm điều kiện {S.instr(stem)}"
    # where the verb goes: before the first D if every N precedes every D; else before the D of the last group
    all_n_first = "D" not in flat or (flat.index("D") > max(i for i, x in enumerate(flat) if x == "N"))
    gen = []                                                       # the owner of the whole frame (maggo sekkhānaṃ …)
    for g in groups:
        for k, c in enumerate(g):
            j = k + 2 if k + 2 < len(g) and g[k + 1][3] == "comma" else k + 1
            if c[0] == "G" and j < len(g) and g[j][0] == "N":      # sekkhānaṃ anulomaṃ: the owner of that noun
                g[j] = ("N", f"{g[j][1]} của {c[1]}", *g[j][2:])
                if j == k + 2:
                    g[k + 1] = ("", "", False, "trunc")
            elif c[0] == "G":
                gen.append(c[1])
    parts, verb_done = [], False
    for gi, g in enumerate(groups):
        txt, prev, run = "", None, []
        for c in g:
            case, vi, with_ca, kind = c
            if kind in ("trunc",) or case == "G":
                continue
            if kind == "comma":
                prev = "commaD" if prev == "D" else "comma"
                continue
            if kind == "note":
                txt += (" " if txt else "") + vi
                continue
            if kind == "time":
                txt += vi + ","
                prev = None
                continue
            if case == "D":
                if not verb_done and (all_n_first or gi == len(groups) - 1):
                    txt += (" " if txt else "") + verb
                    verb_done = True
                    prev = "verb"
                piece = "cho " + vi
                if prev in ("D", "comma", "commaD"):
                    txt += (" và " if with_ca else ", ") + piece
                else:
                    txt += (" " if txt else "") + piece
                prev = "D"
            else:   # N
                if prev == "N" and with_ca and run:                # «A ca B ca (C ca)»: one run, joined by join_items (D1)
                    txt = txt[:-len(join_items(run))]
                    run.append(vi)
                    txt += join_items(run)
                elif prev == "commaD" and txt:                     # «… Yassa, Aṃ ca Bṃ ca …»: a new pair begins
                    txt += ", " + vi
                    run = [vi]
                elif prev == "N" or (prev == "comma" and txt):
                    txt += (" và " if with_ca else ", ") + vi
                    run = []
                else:
                    txt += (" " if txt else "") + vi
                    run = [vi]
                prev = "N"
        parts.append(txt)
    if not verb_done:
        parts[-1] = parts[-1] + " " + verb
    out = ""
    for gi, ptxt in enumerate(parts):
        if gi == 0:
            out = ptxt
        else:
            out = before_cut(out) + PE + (" " + ptxt if ptxt else "")
    out = out.strip()
    if gen:
        out = f"đối với {' và '.join(gen)}, {low(out)}"
    return (cap(out) if capital else out) + end


def tr_panha_line_sentence(s):
    """Pañhāvāra sentences: head frames, labels, «Label – …», narratives, explanation frames."""
    if m := PANHA_HEAD.match(s):
        subj, obj = panha_head(m)
        rest = s[m.end():]
        if rest in ("", "."):
            return f"{subj} {obj}{rest}"
        if m2 := re.fullmatch(r" ((?:\w+paccayena paccayo…\s*)*\w+paccayena paccayo)(\.?)", rest):
            items = re.findall(r"(\w+)paccayena paccayo(…?)", m2.group(1))
            txt = " ".join(f"làm điều kiện {S.instr(st)}{ell}" for st, ell in items)
            txt = txt.replace(f"{PE} ", f"{PE} ")
            return f"{subj} {txt} {obj}{m2.group(2)}"
        if m2 := re.fullmatch(r" (\w+)paccayena paccayo(?: – (.+?))?(\.?)", rest):
            need(m2.group(1) in COND, f"pañhā condition {m2.group(1)!r}")
            frame = f"{subj} làm điều kiện {S.instr(m2.group(1))} {obj}"
            body, dot = m2.group(2), m2.group(3)
            if body is None:
                return frame + dot
            if all(low(re.sub(r" \{.*\}$", "", x)) in SUBKIND for x in body.split(", ")):
                return f"{frame} – {labels_vi(body)}{dot}"
            return f"{frame} – {tr_panha_body(body + dot)}"
        if m2 := re.fullmatch(r",? (\w+)paccayena paccayo, (.+?)(\.?)", rest):   # «…kammapaccayā, akusalaṃ …»
            raise Unplaced(f"pañhā head rest {rest[:60]!r}")
        if m2 := re.fullmatch(r" ((?:\w+, )*\w+)(\.?)", rest):           # «… dhammassa sahajātaṃ, purejātaṃ.»
            return f"{subj} {obj}: {labels_vi(m2.group(1))}{m2.group(2)}"
        raise Unplaced(f"pañhā head rest {rest[:60]!r}")
    if m := re.fullmatch(r"([\w, ]+?)(\.?)", s):                          # «Ārammaṇādhipati, sahajātādhipati.»
        if all(low(x) in SUBKIND for x in m.group(1).split(", ")):
            return labels_vi(m.group(1)) + m.group(2)
    if m := re.fullmatch(r"(\w+) – (.+)", s):                             # «Ārammaṇādhipati – …»
        need(low(m.group(1)) in SUBKIND, f"label {m.group(1)!r}")
        return f"{labels_vi(m.group(1))} – {tr_panha_body(m.group(2))}"
    return tr_panha_body(s)


def tr_panha_body(s):
    """A Pañhā explanation: a frame sentence («… Xpaccayena paccayo.») or a narrative (clauses at «, » / «; »)."""
    if low(s).startswith("purejātaṃ "):                       # label without its dash (^7-2-434 / ^7-2-435)
        lab = SUBKIND["purejātaṃ"]
        return f"{cap(lab) if s[0].isupper() else lab}: {tr_panha_body(s.split(' ', 1)[1])}"
    core = s[:-1] if s.endswith(".") else s
    # several frames in one sentence: split after «… paccayena paccayo» at «; », «, » or «…»
    parts = re.split(r"(?<=paccayena paccayo)(; |, |…\s*)(?=\S)", s)
    if len(parts) > 1:
        out = ""
        for k in range(0, len(parts), 2):
            seg = parts[k]
            sep = parts[k - 1] if k else ""
            vi = tr_panha_body(seg)
            if sep.startswith("…"):
                out = before_cut(out) + PE + " " + vi
            else:
                out += sep + vi
        return out
    if re.search(r"\w+paccayena paccayo$", core) and not narrative_like(core):
        return tr_panha(s)
    return tr_narrative(s)


def narrative_like(core):
    return bool(re.search(r"\b(paccavekkh|vipass|assādeti|uppajjati|upanissāya|jānā|jānanti|passa|suṇ)", core))


# --- narrative clauses --------------------------------------------------------------------------------------------
ACC_OBJ = {   # objects in the narratives (accusative) → Vietnamese
    "cakkhuṃ": "mắt", "sotaṃ": "tai", "ghānaṃ": "mũi", "jivhaṃ": "lưỡi", "kāyaṃ": "thân", "rūpe": "các hình sắc",
    "sadde": "các âm thanh", "gandhe": "các mùi", "rase": "các vị", "phoṭṭhabbe": "các vật xúc chạm",
    "vatthuṃ": "chỗ dựa", "vipākābyākate kiriyābyākate khandhe":
        "các khối không xác định về mặt đạo đức thuộc quả của nghiệp hay không xác định về mặt đạo đức mang tính "
        "chức năng",
    "rāgaṃ": "sự tham đắm", "diṭṭhiṃ": "quan điểm", "vicikicchaṃ": "sự hoài nghi", "uddhaccaṃ": "sự xao động",
    "domanassaṃ": "nỗi buồn", "kusalaṃ": "điều thiện", "akusalaṃ": "điều bất thiện", "saddhaṃ": "niềm tin",
    "sīlaṃ": "giới hạnh", "sutaṃ": "sự học hỏi", "cāgaṃ": "sự xả bỏ", "paññaṃ": "trí tuệ", "dosaṃ": "sự sân hận",
    "mohaṃ": "sự si mê", "mānaṃ": "sự kiêu mạn", "patthanaṃ": "sự mong ước", "kāyikaṃ sukhaṃ": "sự dễ chịu nơi thân",
    "kāyikaṃ dukkhaṃ": "sự khó chịu nơi thân", "utuṃ": "thời tiết", "bhojanaṃ": "thức ăn", "senāsanaṃ": "chỗ ở",
    "maggaṃ": "con đường", "phalaṃ": "thành quả", "nibbānaṃ": "Niết-bàn", "jhānaṃ": "tầng thiền",
    "gotrabhuṃ": "sự chuyển đổi dòng dõi", "vodānaṃ": "sự trong sạch", "taṃ": "việc ấy",
    "pubbe suciṇṇāni": "những việc đã khéo làm trước đây", "saṅkhāre": "các tạo tác",
}
SUBJ_N = {"sekkhā": "những người còn đang tu học", "arahā": "bậc A-la-hán",
          "sekkhā vā puthujjanā vā": "những người còn đang tu học hay những người phàm phu"}
VP = {   # verb phrases (3rd sg / pl alike in Vietnamese)
    "dānaṃ deti": "bố thí", "sīlaṃ samādiyati": "thọ trì giới hạnh", "uposathakammaṃ karoti": "thực hành ngày trai giới",
    "jhānaṃ uppādeti": "làm phát sinh tầng thiền", "vipassanaṃ uppādeti": "làm phát sinh sự thấu suốt",
    "maggaṃ uppādeti": "làm phát sinh con đường", "abhiññaṃ uppādeti": "làm phát sinh sự hiểu biết trực tiếp",
    "samāpattiṃ uppādeti": "làm phát sinh thành tựu thiền", "mānaṃ jappeti": "nuôi dưỡng sự kiêu mạn",
    "diṭṭhiṃ gaṇhāti": "chấp giữ quan điểm", "attānaṃ ātāpeti paritāpeti": "làm khổ, hành hạ chính mình",
    "pariyiṭṭhimūlakaṃ dukkhaṃ paccanubhoti": "trải qua khổ đau bắt nguồn từ sự tìm cầu",
    "anuppannaṃ samāpattiṃ uppādenti": "làm phát sinh thành tựu thiền chưa sinh khởi",
    "anuppannaṃ kiriyasamāpattiṃ uppādeti": "làm phát sinh thành tựu thiền mang tính chức năng chưa sinh khởi",
    "uppannaṃ samāpajjanti": "nhập vào thành tựu thiền đã sinh khởi",
    "uppannaṃ samāpajjati": "nhập vào thành tựu thiền đã sinh khởi",
    "pāṇaṃ hanati": "sát hại sinh mạng", "adinnaṃ ādiyati": "lấy của không được cho", "musā bhaṇati": "nói dối",
    "pisuṇaṃ bhaṇati": "nói lời chia rẽ", "pharusaṃ bhaṇati": "nói lời thô ác", "samphaṃ palapati": "nói lời phù phiếm",
    "sandhiṃ chindati": "đột nhập nhà", "nillopaṃ harati": "cướp bóc", "ekāgārikaṃ karoti": "cướp một ngôi nhà",
    "paripanthe tiṭṭhati": "mai phục bên đường", "paradāraṃ gacchati": "đi lại với vợ người khác",
    "gāmaghātaṃ karoti": "cướp phá làng", "nigamaghātaṃ karoti": "cướp phá thị trấn",
    "mātaraṃ jīvitā voropeti": "tước đoạt mạng sống của mẹ", "pitaraṃ jīvitā voropeti": "tước đoạt mạng sống của cha",
    "arahantaṃ jīvitā voropeti": "tước đoạt mạng sống của bậc A-la-hán",
    "duṭṭhena cittena tathāgatassa lohitaṃ uppādeti": "làm cho máu Như Lai chảy với tâm độc ác",
    "saṅghaṃ bhindati": "chia rẽ Tăng đoàn",
}
ABS = {   # absolutives «sau khi …»
    "pāṇaṃ hantvā": "sau khi sát hại sinh mạng", "adinnaṃ ādiyitvā": "sau khi lấy của không được cho",
    "musā bhaṇitvā": "sau khi nói dối", "pisuṇaṃ bhaṇitvā": "sau khi nói lời chia rẽ",
    "pharusaṃ bhaṇitvā": "sau khi nói lời thô ác", "samphaṃ palapitvā": "sau khi nói lời phù phiếm",
    "sandhiṃ chinditvā": "sau khi đột nhập nhà", "nillopaṃ haritvā": "sau khi cướp bóc",
    "ekāgārikaṃ karitvā": "sau khi cướp một ngôi nhà", "paripanthe ṭhatvā": "sau khi mai phục bên đường",
    "paradāraṃ gantvā": "sau khi đi lại với vợ người khác", "gāmaghātaṃ karitvā": "sau khi cướp phá làng",
    "nigamaghātaṃ karitvā": "sau khi cướp phá thị trấn",
    "mātaraṃ jīvitā voropetvā": "sau khi tước đoạt mạng sống của mẹ",
    "pitaraṃ jīvitā voropetvā": "sau khi tước đoạt mạng sống của cha",
    "arahantaṃ jīvitā voropetvā": "sau khi tước đoạt mạng sống của bậc A-la-hán",
    "duṭṭhena cittena tathāgatassa lohitaṃ uppādetvā": "sau khi làm cho máu Như Lai chảy với tâm độc ác",
    "saṅghaṃ bhinditvā": "sau khi chia rẽ Tăng đoàn",
}
NOMS = {"rāgo": "sự tham đắm", "diṭṭhi": "quan điểm", "vicikicchā": "sự hoài nghi", "uddhaccaṃ": "sự xao động",
        "domanassaṃ": "nỗi buồn"}
INSIGHT = "là vô thường, là khổ đau, là cái không phải tự ngã"     # aniccato dukkhato anattato
GIFT = "sau khi bố thí, thọ trì giới hạnh, thực hành ngày trai giới"  # dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā
CLAUSES = {   # whole clauses (explicit table: the pañhā narratives)
    "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā": GIFT,
    "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā taṃ paccavekkhati": f"{GIFT} thì quán xét việc ấy",
    "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā taṃ assādeti abhinandati":
        f"{GIFT} thì thỏa thích, vui thích việc ấy",
    "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā taṃ garuṃ katvā assādeti abhinandati":
        f"{GIFT} thì lấy việc ấy làm điều trân trọng mà thỏa thích, vui thích",
    "cetopariyañāṇena kusalacittasamaṅgissa cittaṃ jānanti":
        "bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm thiện",
    "cetopariyañāṇena kusalacittasamaṅgissa cittaṃ jānāti":
        "bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm thiện",
    "cetopariyañāṇena akusalacittasamaṅgissa cittaṃ jānanti":
        "bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm bất thiện",
    "cetopariyañāṇena akusalacittasamaṅgissa cittaṃ jānāti":
        "bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm bất thiện",
    "cetopariyañāṇena vipākābyākatakiriyābyākatacittasamaṅgissa cittaṃ jānāti":     # termbase form
        "bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm không xác định về mặt đạo đức thuộc quả của "
        "nghiệp hay mang tính chức năng",
    "cetopariyañāṇena vipākābyākatakiriyābyākatacittasamaṅgissa cittaṃ jānanti":
        "bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm không xác định về mặt đạo đức thuộc quả của "
        "nghiệp hay mang tính chức năng",
    "jhāne parihīne vippaṭisārissa domanassaṃ uppajjati":
        "khi tầng thiền đã suy thoái, nỗi buồn sinh khởi nơi người ân hận",
    "kusale niruddhe vipāko tadārammaṇatā uppajjati":
        "khi điều thiện đã chấm dứt, quả của nghiệp sinh khởi theo cách lấy cùng đối tượng ấy",
    "akusale niruddhe vipāko tadārammaṇatā uppajjati":
        "khi điều bất thiện đã chấm dứt, quả của nghiệp sinh khởi theo cách lấy cùng đối tượng ấy",
    "sekkhā pahīne kilese {pahīnakilese (syā.)} paccavekkhanti":
        f"những người còn đang tu học quán xét các phiền não đã được dứt bỏ {S.variant('{pahīnakilese (syā.)}')}",
    "vikkhambhite kilese {vikkhambhitakilese (syā.)} paccavekkhanti":
        f"quán xét các phiền não đã bị đè nén {S.variant('{vikkhambhitakilese (syā.)}')}",
    "pubbe samudāciṇṇe kilese jānanti": "biết các phiền não đã từng quen khởi lên trước đây",
    "pubbe samudāciṇṇe kilese jānāti": "biết các phiền não đã từng quen khởi lên trước đây",
    "arahā pahīne kilese paccavekkhati": "bậc A-la-hán quán xét các phiền não đã được dứt bỏ",
    "dibbena cakkhunā rūpaṃ passati": "bằng thiên nhãn thấy hình sắc",
    "dibbena cakkhunā rūpaṃ passanti": "bằng thiên nhãn thấy hình sắc",
    "dibbāya sotadhātuyā saddaṃ suṇāti": "bằng yếu tố thiên nhĩ nghe âm thanh",
    "dibbāya sotadhātuyā saddaṃ suṇanti": "bằng yếu tố thiên nhĩ nghe âm thanh",
    "tassa paṭighātatthāya dānaṃ deti": "nhằm hóa giải việc ấy mà bố thí",
}


def obj_list(t):
    """'Sotaṃ… ghānaṃ… vatthuṃ… vipākābyākate kiriyābyākate khandhe' → Vietnamese with the «…» kept."""
    items = [x.strip() for x in t.split("…")]
    out = []
    for x in items:
        if not x:
            out.append("")
            continue
        need(low(x) in ACC_OBJ, f"narrative object {x!r}")
        out.append(ACC_OBJ[low(x)])
    return (PE + " ").join(out).replace(f"{PE} {PE}", PE).strip()


def vp_list(t):
    items = [x.strip() for x in t.split("…")]
    out = []
    for x in items:
        if not x:
            out.append("")
            continue
        need(x in VP, f"verb phrase {x!r}")
        out.append(VP[x])
    return (PE + " ").join(out).strip()


def narr_clause(c):
    c = c.strip()
    capital = c[:1].isupper()
    lc = low(c)
    try:
        res = narr_clause1(lc)
    except Unplaced:
        res = None
        # a clause list cut by «…»: try every cut point (left and right must both be clauses)
        for k in [i for i, ch in enumerate(lc) if ch == "…"]:
            left, right = lc[:k], lc[k + 1:].strip()
            if not right:
                continue
            try:
                res = narr_clause1(left) + PE + " " + narr_clause(right)
                break
            except Unplaced:
                continue
        need(res is not None, f"narrative clause {c!r}")
    return cap(res) if capital else res


def narr_clause1(lc):
    res = None
    if m := re.fullmatch(r"((?:\S+ upanissāya… )+)(\S+) upanissāya (.+)", lc):   # X upanissāya… Y upanissāya …
        firsts = [x.replace(" upanissāya", "").strip() for x in m.group(1).split("…") if x.strip()]
        lead_ = (PE + " ").join(f"nương tựa vào {obj_list(x)}" for x in firsts)
        return f"{lead_}{PE} nương tựa vào {obj_list(m.group(2))} mà {vp_list(m.group(3))}"
    if lc in CLAUSES:
        res = CLAUSES[lc]
    elif lc in VP:
        res = VP[lc]
    elif m := re.fullmatch(r"(.+?) uppajjati", lc):                      # rāgo uppajjati / taṃ ārabbha rāgo uppajjati
        x = m.group(1)
        if x in NOMS:
            res = f"{NOMS[x]} sinh khởi"
        elif m2 := re.fullmatch(r"(.+) (ārabbha|garuṃ katvā) (\S+)", x):
            need(m2.group(3) in NOMS, f"narrative clause {lc!r}")
            how = "làm đối tượng" if m2.group(2) == "ārabbha" else "làm điều trân trọng"
            res = f"lấy {obj_list(m2.group(1))} {how} mà {NOMS[m2.group(3)]} sinh khởi"
    elif m := re.fullmatch(r"(?:(sekkhā|arahā) )?(jhānā|maggā) vuṭṭhahitvā (.+)", lc):
        sj = SUBJ_N[m.group(1)] + " " if m.group(1) else ""
        src = "tầng thiền" if m.group(2) == "jhānā" else "con đường"
        res = f"{sj}sau khi xuất khỏi {src} thì {narr_clause1(m.group(3))}"
    elif m := re.fullmatch(r"(?:(sekkhā vā puthujjanā vā|sekkhā|arahā) )?(.+) aniccato dukkhato anattato vipassa(?:ti|nti)",
                           lc):
        sj = SUBJ_N[m.group(1)] + " " if m.group(1) else ""
        res = f"{sj}nhìn thấy rõ {obj_list(m.group(2))} {INSIGHT}"
    elif m := re.fullmatch(r"(?:(sekkhā|arahā) )?(.+) garuṃ katvā (paccavekkha(?:ti|nti)|assādeti abhinandati)", lc):
        sj = SUBJ_N[m.group(1)] + " " if m.group(1) else ""
        vv = "quán xét" if m.group(3).startswith("paccavekkh") else "thỏa thích, vui thích"
        res = f"{sj}lấy {obj_list(m.group(2))} làm điều trân trọng mà {vv}"
    elif m := re.fullmatch(r"(?:(sekkhā|arahā) )?(.+) paccavekkha(?:ti|nti)", lc):
        sj = SUBJ_N[m.group(1)] + " " if m.group(1) else ""
        res = f"{sj}quán xét {obj_list(m.group(2))}"
    elif m := re.fullmatch(r"(.+?) assādeti,? abhinandati", lc):
        res = f"thỏa thích, vui thích {obj_list(m.group(1))}"
    elif m := re.fullmatch(r"(?:(sekkhā|arahā) )?(.+?) upanissāya (.+)", lc):
        sj = SUBJ_N[m.group(1)] + " " if m.group(1) else ""
        vp = m.group(3)
        vtxt = VP.get(vp) or CLAUSES.get(vp) or vp_list(vp)
        res = f"{sj}nương tựa vào {obj_list(m.group(2))} mà {vtxt}"
    elif m := re.fullmatch(r"(.+) (tassa paṭighātatthāya dānaṃ deti)", lc):  # absolutive list + purpose
        res = f"{abs_list(m.group(1))}, {CLAUSES[m.group(2)]}"
    elif lc.rstrip("…") in ABS or "…" in lc and all(x.strip() in ABS or not x.strip() for x in lc.split("…")):
        res = abs_list(lc)
    elif "…" in lc and all(x.strip() in VP or not x.strip() for x in lc.split("…")):
        res = vp_list(lc)
    need(res is not None, f"narrative clause {lc!r}")
    return res


def abs_list(t):
    items = [x.strip() for x in t.split("…")]
    out = []
    for x in items:
        if not x:
            out.append("")
            continue
        need(x in ABS, f"absolutive {x!r}")
        out.append(ABS[x])
    return (PE + " ").join(out).strip()


def tr_narrative(s):
    """Narrative sentence: clauses at «, » / «; » (kept); a final «.» kept; inline «(saṃkhittaṃ.)» kept."""
    end = ""
    if m := re.fullmatch(r"(.+?) (\([^)]*\))", s):                      # trailing inline note
        need(m.group(2) in INLINE_NOTES, f"inline note {m.group(2)!r}")
        return tr_narrative(m.group(1)).rstrip(".") + " " + INLINE_NOTES[m.group(2)]
    if s.endswith("…."):
        s, end = s[:-1], ""
    elif s.endswith("."):
        s, end = s[:-1], "."
    parts = re.split(r"(, |; )", s)
    out = []
    for p in parts:
        if p in (", ", "; "):
            out.append(p)
        elif re.search(r"\w+paccayena paccayo$", p):
            out.append(tr_panha(p))
        else:
            out.append(narr_clause(p))
    return "".join(out) + end


# =================================================================================================================
# Notes, closings
# =================================================================================================================
def sadisam(a, b, also=False):
    return f"({cap(a)}{' cũng' if also else ''} giống như {b}.)"


VARA_LOC = {"paṭiccavāre": "trong mục về sự tùy thuộc", "paccayavāre": "trong mục về sự làm điều kiện"}


def ref_vi(w):
    """A thing referred to in a note: hetumūlakaṃ, nahetumūlakaṃ, hetupaccayaṃ, ārammaṇapaccayā, paṭiccavāre …"""
    lw = low(w)
    if lw in VARA_LOC:
        return VARA_LOC[lw]
    if lw == "paṭiccavāragaṇanā":
        return f"cách đếm {VARA_LOC['paṭiccavāre']}"
    if m := re.fullmatch(r"(\w+?)(?:paccaya)?mūlakaṃ", lw):
        return f"chuỗi khởi đầu bằng {cond_heading_name(m.group(1))}"
    if m := re.fullmatch(r"(\w+?)paccay(?:aṃ|ā|o)", lw):
        return cond_heading_name(m.group(1))
    raise Unplaced(f"note reference {w!r}")


def note_vi(n):
    """Bracketed notes (whole sentence «(…)» or inline). Pattern families first, then the exact table."""
    if n in NOTES:
        return NOTES[n]
    if n in INLINE_NOTES:
        return INLINE_NOTES[n]
    m = re.fullmatch(r"\(([Yy])athā ((?:anulome )?\w+?)(?: (\w+))?,? evaṃ (?:(\w+) )?(vitthāretabbaṃ|gaṇetabbaṃ)(\.?)\)",
                     n)
    if m:
        y, ref, ref2, what, verb, dot = m.groups()
        if ref.startswith("anulome "):
            r = f"{ref_vi(ref.split(' ')[1])} trong chiều thuận"
        else:
            r = ref_vi(ref)
        if ref2:
            r = f"{ref_vi(ref2)} {r}" if low(ref) in VARA_LOC else f"{r} {ref_vi(ref2)}"
        v = "nên được trình bày chi tiết" if verb == "vitthāretabbaṃ" else "nên đếm"
        obj = f"{ref_vi(what)} cũng " if what else ""
        return f"({'C' if y == 'Y' else 'c'}ũng như {r}, {obj}{v} như vậy{dot})"
    m = re.fullmatch(r"\((\w+?)(?:paccayaṃ|paccayampi) (?:(\w+?)paccayampi )?(\w+?)paccayasadisaṃ(\.?)\)", n)
    if m:
        a, b, c, dot = m.groups()
        if b:
            return f"({cap(cond_heading_name(a))} và {cond_heading_name(b)} cũng giống như {cond_heading_name(c)}{dot})"
        return f"({cap(cond_heading_name(a))} giống như {cond_heading_name(c)}{dot})"
    m = re.fullmatch(r"\(([Nn]?\w+?)paccayasadisaṃ(\.?)\)", n)
    if m:
        g = "Giống" if m.group(1)[0].isupper() else "giống"
        return f"({g} như {cond_heading_name(m.group(1))}{m.group(2)})"
    raise Unplaced(f"note {n!r}")


NOTES = {}
NOTES.update(S.NOTES)
NOTES.update({
    "(Saṃkhittaṃ.)": "(Đã được tóm lược.)", "(Saṃkhittaṃ)": "(Đã được tóm lược)",
    "(saṃkhittaṃ)": "(đã được tóm lược)", "(saṃkhittaṃ.)": "(đã được tóm lược.)",
    "(Paripuṇṇaṃ.)": "(Đầy đủ.)", "(saṃkhittaṃ. Paripuṇṇaṃ.)": "(đã được tóm lược. Đầy đủ.)",
    "(mūlakaṃ saṃkhittaṃ)": "(chuỗi khởi đầu đã được tóm lược)", "(kātabbaṃ)": "(nên được làm)",
    "(sabbattha)": "(ở mọi chỗ)", "(sabbattha dve)": "(ở mọi chỗ đều có hai)",
    "(Cakkaṃ bandhitabbaṃ.)": "(Nên kết thành vòng xoay.)", "(Cakkaṃ kātabbaṃ.)": "(Vòng xoay nên được làm.)",
    "(Ime tevīsatipaccayā sajjhāyantena vitthāretabbā.)":
        "(Hai mươi ba điều kiện này nên được trình bày chi tiết trong khi tụng đọc.)",
    "(Ārammaṇe ṭhitena sabbattha tīṇeva pañhā.)":
        f"(Khi xuất phát từ {S.cname('ārammaṇa')}, ở mọi chỗ chỉ có ba câu hỏi.)",
    "(Āsevanamūlake vipākaṃ natthi.)": f"(Trong {low(S.mulaka_of('āsevana'))} không có {S.cname('vipāka')}.)",
    "(Vipākamūlake āsevanaṃ natthi.)": f"(Trong {low(S.mulaka_of('vipāka'))} không có {S.cname('āsevana')}.)",
    "(Ekekaṃ paccayaṃ mūlakaṃ kātūna sajjhāyantena gaṇetabbāti.)":
        "(Lấy từng điều kiện làm chuỗi khởi đầu, nên đếm trong khi tụng đọc.)",
    "(Yāvāsevanā sabbaṃ sadisaṃ, nakamme gaṇite pañca pañhā honti.)":
        f"(Cho đến {S.cname('āsevana')}, tất cả đều giống nhau; khi đếm đến {name_of('kamma', True)} thì có năm câu hỏi.)",
    "(Anantarapaccayā samanantarapaccayā yathā ārammaṇapaccayā, evaṃ vitthāretabbā.)":
        f"({cap(S.cname('anantara'))}, {S.cname('samanantara')}: cũng như {S.cname('ārammaṇa')}, nên được trình bày "
        f"chi tiết như vậy.)",
    "(Nissayapaccayā yathā sahajātamūlakaṃ. Upanissayapaccayā yathā ārammaṇamūlakaṃ.)":
        f"({cap(S.cname('nissaya'))} như {low(S.mulaka_of('sahajāta'))}. {cap(S.cname('upanissaya'))} như "
        f"{low(S.mulaka_of('ārammaṇa'))}.)",
    "(Saṃkhittaṃ. Atthipaccayaṃ sahajātapaccayasadisaṃ.)":
        f"(Đã được tóm lược. {cap(S.cname('atthi'))} giống như {S.cname('sahajāta')}.)",
    "(Paṭiccattaṃ nāma sahajātattaṃ, sahajātattaṃ nāma paṭiccattaṃ.)":
        "(Cái gọi là sự tùy thuộc chính là sự cùng sinh, cái gọi là sự cùng sinh chính là sự tùy thuộc.)",
    "(Paccayattaṃ nāma nissayattaṃ, nissayattaṃ nāma paccayattaṃ.)":
        "(Cái gọi là sự làm điều kiện chính là sự nương tựa, cái gọi là sự nương tựa chính là sự làm điều kiện.)",
    "(Saṃsaṭṭhattaṃ nāma sampayuttattaṃ, sampayuttattaṃ nāma saṃsaṭṭhattaṃ.)":
        "(Cái gọi là sự hòa lẫn chính là sự gắn liền, cái gọi là sự gắn liền chính là sự hòa lẫn.)",
    "(Indriyapaccayā yathā kammapaccayā, evaṃ vitthāretabbaṃ.)":
        f"({cap(S.cname('indriya'))}: cũng như {S.cname('kamma')}, nên được trình bày chi tiết như vậy.)",
    "(Jhānapaccayāpi maggapaccayāpi yathā hetupaccayā, evaṃ vitthāretabbaṃ.)":
        f"({cap(S.cname('jhāna'))} và {S.cname('magga')} cũng vậy: cũng như {S.cname('hetu')}, nên được trình bày "
        f"chi tiết như vậy.)",
    "(atthipaccayā sahajātapaccayasadisaṃ kātabbaṃ. Natthipaccayā vigatapaccayā ārammaṇapaccayasadisaṃ, "
    "avigatapaccayā sahajātapaccayasadisaṃ.)":
        f"({S.cname('atthi')} nên được làm giống như {S.cname('sahajāta')}. {cap(S.cname('natthi'))}, "
        f"{S.cname('vigata')} giống như {S.cname('ārammaṇa')}, {S.cname('avigata')} giống như {S.cname('sahajāta')}.)",
    "(abyākataṃ paripuṇṇaṃ kātabbaṃ)": "(hiện tượng không xác định về mặt đạo đức nên được làm đầy đủ)",
    "(napacchājātapaccayampi naāsevanapaccayampi paripuṇṇaṃ, sattarasa.)":
        f"({name_of('pacchājāta', True)} và {name_of('āsevana', True)} cũng đầy đủ, mười bảy.)",
    "(Vipākaṃ ṭhapetvā sabbattha vitthāretabbaṃ.)":
        f"(Trừ {S.cname('vipāka')} ra, ở mọi chỗ nên được trình bày chi tiết.)",
    "(Na jhāne idaṃ nānākaraṇaṃ.)": f"(Trong {count_place('jhāna')}, đây là điểm khác biệt.)",
    "(Namagge idaṃ nānākaraṇaṃ.)": f"(Trong {count_place('magga')}, đây là điểm khác biệt.)",
    "(Avasesaṃ yathā paṭiccavāre paccanīyaṃ, evaṃ vitthāretabbaṃ.)":
        "(Phần còn lại, cũng như chiều nghịch trong mục về sự tùy thuộc, nên được trình bày chi tiết như vậy.)",
    "(Nissayapaccayā yathā sahajātapaccayā.)": f"({cap(S.cname('nissaya'))} như {S.cname('sahajāta')}.)",
    "(Upanissayapaccayā ārammaṇapaccayasadisaṃ.)": f"({cap(S.cname('upanissaya'))} giống như {S.cname('ārammaṇa')}.)",
    "(adhipati paṭisandhikkhaṇe natthi.)": f"({S.cname('adhipati')} không có vào khoảnh khắc kết nối tái sinh.)",
    "(Sabbāni padāni hetumūlakasadisāni)": f"(Tất cả các thuật ngữ đều giống như {low(S.mulaka_of('hetu'))})",
    "(Imāni padāni hetupaccayasadisāni.)": f"(Các thuật ngữ này giống như {S.cname('hetu')}.)",
    "(Hetumūlakaṃ vitthāretabbaṃ.)": f"({S.mulaka_of('hetu')} nên được trình bày chi tiết.)",
    "(Saṃsaṭṭhavāre paccanīyavibhaṅge nakamme ca navipāke ca paṭisandhi natthi; avasesesu sabbattha atthi.)":
        f"(Trong phần phân tích chiều nghịch của mục về sự hòa lẫn, ở {name_of('kamma', True)} và "
        f"{name_of('vipāka', True)} không có sự kết nối tái sinh; ở các phần còn lại, ở mọi chỗ đều có.)",
    "(Navippayutte paṭisandhi natthi.)": f"(Ở {name_of('vippayutta', True)} không có sự kết nối tái sinh.)",
    "(Navipākaṃ namaggaṃ navippayuttaṃ nakammapaccayasadisaṃ.)":
        f"({cap(name_of('vipāka', True))}, {name_of('magga', True)}, {name_of('vippayutta', True)} giống như "
        f"{name_of('kamma', True)}.)",
    "(Naadhipatimūlakaṃ nahetumhi ṭhitena nahetumūlakasadisaṃ kātabbaṃ.)":
        f"(Chuỗi khởi đầu bằng {name_of('adhipati', True)}, khi xuất phát từ {name_of('hetu', True)}, nên được làm "
        f"giống như chuỗi khởi đầu bằng {name_of('hetu', True)}.)",
    "(Avasesāni padāni etenupāyena vitthāretabbāni. Saṃkhittaṃ.)":
        "(Các thuật ngữ còn lại nên được trình bày chi tiết theo phương pháp này. Đã được tóm lược.)",
    "(Navipākamūlake idaṃ nānākaraṇaṃ, avasesāni yathā nahetumūlakaṃ.)":
        f"(Trong chuỗi khởi đầu bằng {name_of('vipāka', True)}, đây là điểm khác biệt; các phần còn lại như "
        f"chuỗi khởi đầu bằng {name_of('hetu', True)}.)",
    "(naāsevanapaccayamūlakampi nahetumūlakasadisaṃ.)":
        f"(chuỗi khởi đầu bằng {name_of('āsevana', True)} cũng giống như chuỗi khởi đầu bằng {name_of('hetu', True)}.)",
    "(imāni tīṇi mūlāni ekasadisāni)": "(ba chuỗi khởi đầu này đều giống nhau)",
    "(Natthipaccayampi vigatapaccayampi anantarapaccayasadisaṃ.)":
        f"({cap(S.cname('natthi'))} và {S.cname('vigata')} cũng giống như {S.cname('anantara')}.)",
    "(Yathā atthipaccayo vitthārito evaṃ avigatapaccayo vitthāretabbo.)":
        S.NOTE_YATHA(S.cname("atthi"), S.cname("avigata")),
    "(Naindriyapaccayā kamme satta pañhā.)":
        f"({cap(abl_vi('indriya', True))}, {count_place('kamma', False)} có bảy câu hỏi.)",
    "(yathā nahetumūlakaṃ {nahetumūlake (syā.)}. Saṃkhittaṃ)":
        f"(như chuỗi khởi đầu bằng {name_of('hetu', True)} {S.variant('{nahetumūlake (syā.)}')}. Đã được tóm lược)",
    "(ārammaṇamūlakaṃ yathā hetumūlakaṃ, evaṃ vitthāretabbaṃ.)":
        f"({low(S.mulaka_of('ārammaṇa'))}: cũng như {low(S.mulaka_of('hetu'))}, nên được trình bày chi tiết như vậy.)",
    "(Sabbāni padāni vitthāretabbāni, imāni alikhitesu padesu tīṇi pañhā. Napurejātamūlake nahetuyā ṭhitena āsevane "
    "ca magge ca eko pañho kātabbo, avasesāni nahetupaccayasadisāni. Napacchājātapaccayā paripuṇṇaṃ "
    "naadhipatipaccayasadisaṃ.)":
        f"(Tất cả các thuật ngữ nên được trình bày chi tiết; ở những thuật ngữ không được viết ra này có ba câu hỏi. "
        f"Trong chuỗi khởi đầu bằng {name_of('purejāta', True)}, khi xuất phát từ {name_of('hetu', True)}, ở "
        f"{S.cname('āsevana')} và {S.cname('magga')} nên làm một câu hỏi; các phần còn lại giống như "
        f"{name_of('hetu', True)}. {cap(name_of('pacchājāta', True))} đầy đủ, giống như {name_of('adhipati', True)}.)",
    "(Yathā nahetumūlakaṃ, evaṃ najhānamūlakaṃ vitthāretabbaṃ.)":
        f"(Cũng như chuỗi khởi đầu bằng {name_of('hetu', True)}, chuỗi khởi đầu bằng {name_of('jhāna', True)} cũng "
        f"nên được trình bày chi tiết như vậy.)",
})
CLOSING_X = dict(S.CLOSING)
CLOSING_X.update({
    "Anulomaṃ.": "Chiều thuận.", "Paccanīyaṃ.": "Chiều nghịch.", "Paccanīyaṃ": "Chiều nghịch.",
    "Anulomapaccanīyaṃ.": "Chiều thuận rồi nghịch.", "Paccanīyānulomaṃ.": "Chiều nghịch rồi thuận.",
    "Anulomapaccanīyagaṇanā.": "Cách đếm theo chiều thuận rồi nghịch.",
    "Gaṇanā hetumūlakā.": f"Cách đếm theo {low(S.mulaka_of('hetu'))}.",
    "Paccayavāre anulomaṃ.": "Chiều thuận trong mục về sự làm điều kiện.",
    "Pañhāvārassa vibhaṅgo.": "Phần phân tích của mục hỏi đáp.",
    "Pañhāvārassa paccanīyuddhāro.": "Phần trích xuất cho chiều nghịch của mục hỏi đáp.",
    "Kusalattikaṃ niṭṭhitaṃ.": "Bộ ba về thiện đã hoàn tất.",
})
for _v, _vi in S.VARA.items():
    CLOSING_X[_v + "."] = _vi + "."


MODE_LOW = {"anulomaṃ": "chiều thuận", "paccanīyaṃ": "chiều nghịch", "anulomapaccanīyaṃ": "chiều thuận rồi nghịch",
            "paccanīyānulomaṃ": "chiều nghịch rồi thuận"}
GANANA = {"anulomagaṇanā": "cách đếm theo chiều thuận", "paccanīyagaṇanā": "cách đếm theo chiều nghịch",
          "anulomapaccanīyagaṇanā": "cách đếm theo chiều thuận rồi nghịch",
          "paccanīyānulomagaṇanā": "cách đếm theo chiều nghịch rồi thuận"}


def closing_vi(s):
    if s in CLOSING_X:
        return CLOSING_X[s]
    if m := re.fullmatch(r"(\w+?)(?:paccaya)?mūlakaṃ\.", s):
        try:
            return f"Chuỗi khởi đầu bằng {cond_heading_name(m.group(1))}."
        except Unplaced:
            return None
    if m := re.fullmatch(r"(\w+)vāre (\w+)\.", s):                 # Paccayavāre paccanīyaṃ.
        vara = S.VARA.get(m.group(1) + "vāro")
        if vara and m.group(2) in MODE_LOW:
            return f"{cap(MODE_LOW[m.group(2)])} trong {low(vara)}."
    if m := re.fullmatch(r"Pañhāvārassa (\w+)\.", s):
        if m.group(1) in GANANA:
            return f"{cap(GANANA[m.group(1)])} của mục hỏi đáp."
        if m.group(1) in MODE_LOW:
            return f"{cap(MODE_LOW[m.group(1)])} của mục hỏi đáp."
    if m := re.fullmatch(r"(\w+gaṇanā)\.", s):
        if low(m.group(1)) in GANANA:
            return cap(GANANA[low(m.group(1))]) + "."
    return None


# =================================================================================================================
# Sentence dispatcher and file build
# =================================================================================================================
def split_sentences(body):
    """Top-level split at «. » / «) » / «…» + space before a capital or «(» (paren-aware)."""
    out, depth, start = [], 0, 0
    i = 0
    while i < len(body):
        ch = body[i]
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if depth == 0 and ch == " " and i > 0 and body[i - 1] in ".)?" and i + 1 < len(body) \
                and (body[i + 1].isupper() or body[i + 1] == "("):
            out.append(body[start:i])
            start = i + 1
        i += 1
    out.append(body[start:])
    return out


def tr_sentence(s, ctx):
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if m := re.fullmatch(r"\((Avipākaṃ|Savipākaṃ) – (\d+)\)", s):
        return f"({'Không có' if m.group(1) == 'Avipākaṃ' else 'Có'} {S.cname('vipāka')} – {m.group(2)})"
    if (m := re.fullmatch(r"(\([^()]*\)) (.+)", s)) and not s.endswith(")"):    # «(Saṃkhittaṃ) avigatapaccayā …»
        return f"{INLINE_NOTES.get(m.group(1)) or note_vi(m.group(1))} {tr_sentence(m.group(2), ctx)}"
    if s.startswith("(") and s.endswith(")") or s.startswith("(") and s.endswith(")."):
        tail = "." if s.endswith(").") else ""
        return note_vi(s[:-1] if tail else s) + tail
    if (c := closing_vi(s)) is not None:
        return c
    if s in EXACT:
        return EXACT[s]
    if is_count_sentence(s):
        return tr_count(s)
    if is_abl_chain(s):
        return flow(s)
    if ctx.get("panha"):
        return tr_panha_line_sentence(s)
    if " – " in s:
        head, expl = s.split(" – ", 1)
        # a second head inside the explanation after «, » (a comma written for a full stop, ^7-2-267)
        if m := re.search(rf", ((?:kusal|akusal|abyākat)(?:aṃ|añca) (?:(?:kusal|akusal|abyākat)añca )?dhammaṃ "
                          rf"(?:{VERB_RE}) .+)$", expl):
            first = expl[:m.start()]
            return f"{flow(head)} – {tr_expl(first)}, {tr_sentence(m.group(1), ctx)}"
        return f"{flow(head)} – {tr_expl(expl)}"
    if HEAD_TOK.match(s) and HEAD_TOK.match(s).lastgroup in ("Q", "ACC", "ACC0", "ABL"):
        try:
            return flow(s)
        except Unplaced:
            pass
    return tr_expl(s)


def is_abl_chain(s):
    """A sentence made only of condition ablatives, cuts and bracketed notes (Naadhipatipaccayā… (…))."""
    t = re.sub(r"\([^)]*\)", " ", s).replace("…", " ").replace(".", " ")
    w = t.split()
    return bool(w) and all(is_abl(x) for x in w)


EXACT = {   # sentences that fit no frame (explicit table)
    "Nonatthiyā ca, novigate ca (nahetupaccayasadisaṃ).":
        f"{cap(count_place('natthi'))} và {count_place('vigata')} "
        f"(giống như {name_of('hetu', True)}).",
}


# --- taṃ ārabbha / taṃ garuṃ katvā (APPROVED D2): «điều ấy», but «việc ấy» where the antecedent is a deed -----------
TAM_RE = re.compile(r"(?<!\w)[Tt]aṃ (ārabbha|garuṃ katvā)")
TAM_VI = re.compile(r"việc ấy (làm (?:đối tượng|điều trân trọng))")
DEED_RE = re.compile(r"(?<!\w)(?:[Dd]ānaṃ (?:datvā|deti)|[Dd]ānaṃ(?=…)|sīlaṃ samādiyi\w+|uposathakammaṃ|suciṇṇāni)")
THING_RE = re.compile(r"(?<!\w)(?![Tt]aṃ )\S+ (?:assād\w+|ārabbha|garuṃ katvā|paccavekkh\w+|aniccato|vipass\w+|passa(?:ti|nti))"
                      r"|(?<!\w)(?:jhān|magg|phal|cakkhu|vatthu|khandh|nibbān|gotrabhu|vodān|diṭṭhi|rāg)\w*", re.I)


def tam_is_deed(pali, pos):
    """The antecedent of «taṃ» at pos: the nearest object or deed named before it in the line."""
    deeds = [m.end() for m in DEED_RE.finditer(pali, 0, pos)]
    if not deeds:
        return False
    things = [m.start() for m in THING_RE.finditer(pali, 0, pos)
              if not re.match(r"(?:suciṇṇāni|katvā,?|cittena|uposathakammaṃ|dānaṃ|sīlaṃ|taṃ) ", m.group(0), re.I)
              and not re.match(r"(?:…pe… )?(?:paccavekkh|vipass|assād|abhinand)", m.group(0))]
    return not any(t >= deeds[-1] for t in things)


def dieu_ay(pali, vi):
    occ = list(TAM_RE.finditer(pali))
    hits = list(TAM_VI.finditer(vi))
    if not occ or not hits:
        return vi
    need(len(occ) == len(hits), f"taṃ ārabbha / garuṃ katvā: {len(occ)} in the Pāli, {len(hits)} in the Vietnamese")
    out, last = "", 0
    for o, h in zip(occ, hits):
        out += vi[last:h.start()] + (h.group(0) if tam_is_deed(pali, o.start()) else f"điều ấy {h.group(1)}")
        last = h.end()
    return out + vi[last:]


# --- a verb after the cut object list moves before it («nhìn thấy rõ mắt… chỗ dựa», review) -------------------------
_SENSE_OBJ = (r"(?:mắt|tai|mũi|lưỡi|thân|các hình sắc|các âm thanh|các mùi|các vị|các vật xúc chạm|vật xúc chạm|chỗ dựa)"
              r"(?! là )[^.;–,…]{0,90}").replace("|chỗ dựa)", "|chỗ dựa|năng lực nữ tính|năng lực nam tính|năng lực sống|"
                                                 "yếu tố nước|thức ăn trong vai trò dưỡng chất)")
_FRONT = re.compile(rf"(?P<pre>^|[.;–:,] |\) |… )(?P<list>(?:{_SENSE_OBJ}… )+)"
                    rf"(?P<verb>nhìn thấy rõ|thỏa thích, vui thích|thỏa thích|lấy) "
                    rf"(?=(?:chỗ dựa|các khối|các vật xúc chạm|các vị|các mùi|các âm thanh|các hình sắc|thân|lưỡi|mũi|tai)\b)",
                    re.I)


_ANICCA = re.compile(rf"(?P<pre>^|[.;–:,] |\) |… )(?P<list>(?:{_SENSE_OBJ}… )+)(?P<verb>)(?=là vô thường)", re.I)
_GOVERNED = re.compile(r"(?:nhìn thấy rõ|thích|lấy) [^.;–:,…]{1,90}$")


def front_verb(vi):
    def f(m):
        if not re.match(r"(?:mắt|tai|mũi|lưỡi|thân|các hình sắc|chỗ dựa)", m.group("list"), re.I):
            return m.group(0)
        if m.group("pre") == "… " and _GOVERNED.search(vi[:m.start()]) and "là vô thường" not in vi[:m.start()][-90:]:
            return m.group(0)                                      # the list continues the object of a verb before it
        if not m.group("verb"):                                    # «mắt… thân… là vô thường» (vipassati cut)
            lst = m.group("list")
            return f"{m.group('pre')}{'Nhìn' if lst[0].isupper() else 'nhìn'} thấy rõ {low(lst)}"
        if m.group("verb") == "lấy" and "làm điều kiện mà" in vi[m.end():m.end() + 260].split("…")[0]:
            return m.group(0)                                      # the paccaya-vāra lead, not a narrative
        lst = m.group("list")
        if lst[:1].isupper():
            return f"{m.group('pre')}{cap(m.group('verb'))} {low(lst)}"
        return f"{m.group('pre')}{m.group('verb')} {lst}"
    vi = _ANICCA.sub(f, _FRONT.sub(f, vi))
    return _UPANISSAYA.sub(lambda m: f"{m.group(1)}{'Nương' if m.group(2)[0].isupper() else 'nương'} tựa vào "
                           f"{low(m.group(2))}", vi)


# «giới hạnh… trí tuệ… nương tựa vào sự tham đắm mà …» → «nương tựa vào giới hạnh… trí tuệ… sự tham đắm mà …»
_UPANISSAYA = re.compile(r"((?:^|[.;–,] ))((?:giới hạnh|niềm tin|trí tuệ)(?:(?! làm | mà | cho | nhập |sinh khởi|ngày trai giới|"
                         r"nương tựa|chấp giữ|nuôi dưỡng|bố thí)[^.;–])*?(?:…|,) )nương tựa vào ", re.I)


SECOND_CUT = re.compile(r"aniccato ?…(?:pe…)? ?vipassa(?:ti|nti) ?…")


def second_cut(body, out):
    """«X aniccato…pe… vipassati…pe…» has two cuts: the verb keeps its Pāli place between them («X là vô thường… nhìn thấy
    rõ…», 2-13's rule), so that neither «…» is lost."""
    if not SECOND_CUT.search(body) or "là vô thường… nhìn thấy rõ…" in out:
        return out
    n = len(re.findall(r"aniccato", body[:SECOND_CUT.search(body).start()]))
    ends = [m.end() for m in re.finditer(r"là vô thường", out)]
    need(len(ends) == len(re.findall(r"aniccato", body)) and out[ends[n]] == PE, "two cuts: là vô thường")
    k = out.lower().rindex("nhìn thấy rõ ", 0, ends[n])
    lst = out[k + len("nhìn thấy rõ "):ends[n]]
    return out[:k] + (cap(lst) if out[k] == "N" else lst) + f"{PE} nhìn thấy rõ" + out[ends[n]:]


# --- word order and cut words, whole line (review r5 … r8) ------------------------------------------------------------
_DEEDS = re.compile(r"((?:với tâm [^,;.…–]+? )?)(lấy|quán xét|thỏa thích, vui thích|thỏa thích) "
                    r"((?:(?:giới hạnh|(?:thực hành )?ngày trai giới)… )+)(?=\S)")
_BARE_OBJ = re.compile(r"thì (tầng thiền|con đường|thành quả)…")
_LATE_VERB = re.compile(r", (làm điều kiện (?:%s)) (?=cho )" % "|".join(
    re.escape(S.instr(s)) for s in sorted(STEMS, key=lambda x: -len(x))))
_GEN_WORDS = {k: PLEX[k][1] for k in [x[:-len(" parikammaṃ")] for x in PLEX if x.endswith(" parikammaṃ")]}
_UPPADETI = re.compile(r"(?<!phát sinh )(tầng thiền(?! thứ)[^;,.…]*… (?:(?:sự thấu suốt|con đường|sự hiểu biết trực tiếp)… )+)"
                       r"làm phát sinh thành tựu thiền")        # «jhānaṃ…pe… abhiññaṃ…pe… samāpattiṃ uppādeti»: verb first
_DVE = re.compile(r"(?<!\w)dve khandh(?:e|ā)( ca)?(?=…)")


def tidy_line(body, out, ctx):
    """* «lấy / quán xét / thỏa thích» never before the cut deeds («giới hạnh… ngày trai giới… thỏa thích, vui thích việc
      ấy»); * «thì tầng thiền…»: the cut verb (paccavekkhati; garuṃ katvā paccavekkhati under adhipati) before its object;
      * a verb wedged into a dative list moves before the list; * a genitive cut before its parikammaṃ is «của X…», not
      «cho X…»; * «hai khối và…» exactly where the Pāli has «dve khandhe / khandhā ca…pe…»."""
    b = body.replace("…pe…", "…").replace(" …", "…")
    out = _UPPADETI.sub(r"làm phát sinh \1thành tựu thiền", out)
    out = _DEEDS.sub(lambda m: m.group(3) + m.group(1) + m.group(2) + " ", out)
    garu = "Ārammaṇādhipati" in b or "ārammaṇādhipati" in b
    out = _BARE_OBJ.sub(r"thì lấy \1 làm điều trân trọng…" if garu else r"thì quán xét \1…", out)
    pos = 0
    while m := _LATE_VERB.search(out, pos):
        start = max(out.rfind(c, 0, m.start()) for c in ".;–…(") + 1
        seg = out[start:m.start()]
        k = re.search(r"(?<!\w)cho ", seg)
        if not k or "làm điều kiện" in seg:
            pos = m.end()
            continue
        out = out[:start + k.start()] + m.group(1) + " " + out[start + k.start():m.start()] + ", " + out[m.end():]
        pos = m.end()
    if "parikammaṃ" in b:
        pp, vv = b.split("…"), out.split(PE)
        if len(pp) == len(vv):
            for i in range(len(pp) - 1):
                w = re.split(r"(?:[.;,] )", pp[i].strip())[-1]
                g, before = _GEN_WORDS.get(low(w)), "…".join(pp[:i + 1])[:-len(w)]
                if g and "parikammaṃ" in before and "parikammaṃ" in " ".join(pp[i + 1:]) and vv[i].endswith("cho " + g):
                    vv[i] = vv[i][:-len("cho " + g)] + ("Của " if w[0].isupper() else "của ") + g
            out = PE.join(vv)
    if re.search(r"\wñca cittasamuṭṭhān(?:ānaṃ rūpānaṃ|aṃ rūpaṃ)", b):     # «A Bñca C»: «A, B và C» (the «ca» of the list)
        out = re.sub(r" và ((?:cho )?[^,.;…–]{3,60}), ((?:cho )?vật chất do tâm sinh ra)(?=[.;…]| \(|$|, hai khối)",
                     r", \1 và \2", out)
    if "asaññasattānaṃ ekaṃ…" in b:                         # the cut number keeps its noun (1-02's cut-word rule)
        out = out.replace(f"ở chúng sinh Vô Tưởng, một{PE}", f"một yếu tố cơ bản ở chúng sinh Vô Tưởng{PE}")
    want = _DVE.findall(b)
    have = re.findall(r"(?<!cho )(?<!Cho )hai khối( và)?(?=…)", out)          # (not dvinnaṃ khandhānaṃ)
    if len(want) == len(have):
        it = iter(want)
        out = re.sub(r"(?<!cho )(?<!Cho )hai khối(?: và)?(?=…)", lambda m: "hai khối" + (" và" if next(it) else ""), out)
    # «… uppajjati hetupaccayā ekaṃ.» (no stop before the count): «…, có một»
    return re.sub(r"(sinh khởi (?:không )?do điều kiện [^,.…;()–]+?) (?=có (?:một|hai|ba|bốn|năm|sáu|bảy|tám|chín)[.…])",
                  r"\1, ", out)


def cut_heads(body, out, ctx):
    """Cut pieces that lost the verb which governs them (review r3): «Xaṃ…pe… Ypaccayā» takes the vāra's verb; «sīlaṃ…pe…
    paññaṃ. Rāgaṃ … upanissāya» takes «nương tựa vào»; no comma after a cut («là vô thường…, thỏa thích»)."""
    if VARA_STATE["head"] and not ctx.get("panha") and out.startswith("Hiện tượng ") and PE in out \
            and re.match(r"[^.;–,…]*(?:aṃ|iṃ|ñca)(?: dhammaṃ)?…", body):
        k = out.index(PE)
        out = lead(VARA_STATE["head"], low(out[:k]), capital=True) + out[k:]
    if VARA_STATE["head"] and not ctx.get("panha"):            # the same cut basis later in the line («… Akusalaṃ dhammaṃ…»)
        bare = r"(?:(?<=… )|(?<=\. ))([Hh]iện tượng [^.;–,…()]+)(?=…)"
        if len(re.findall(r"(?:…(?:pe…)? ?|\. )[^\s.;–,…()]+aṃ dhammaṃ…", body)) == len(re.findall(bare, out)):
            out = re.sub(bare, lambda m: lead(VARA_STATE["head"], low(m.group(1)), capital=m.group(1)[0] == "H"), out)
    if re.search(r"sīlaṃ…[^.;–]*paññaṃ\. \S+… ?\S+ upanissāya", body.replace("…pe…", "…")):
        out = re.sub(r"([.;–] )Giới hạnh([^.;–]*trí tuệ\. Nương tựa vào )", r"\1Nương tựa vào giới hạnh\2", out)
    if not re.search(r"…[,;]", body):
        out = re.sub(r"…[,;](?= )", PE, out)
    # a final stop missing before the case number (also «… (1) (đã được tóm lược.)»)
    return re.sub(r"(?<=[\w\]])(?= \(\d+\)(?: \([^()]*\)\.?)?$)", ".", out)


def tr_body(body, ctx):
    body = norm_pali(body)
    return " ".join(tr_sentence(x, ctx) for x in split_sentences(body))


def tr_line(p, ctx):
    m = re.search(r" (\^\S+)$", p)
    bid = m.group(1) if m else None
    body = p[:m.start()] if m else p
    if body.startswith("#"):
        hashes, text = body.split(" ", 1)
        set_vara(body)
        out = f"{hashes} {heading_vi(text)}"
    else:
        set_vara(body)
        out = second_cut(body, cut_heads(body, front_verb(dieu_ay(body, tr_body(body, ctx))), ctx))
        out = tidy_line(body, out, ctx)
    return f"{out} {bid}" if bid else out


def build():
    segs = S.segments_of(NAME)
    res, lineno, panha = [], 0, False
    for seg in segs:
        bid = re.search(r"\^\S+$", seg[-1]).group(0)
        outseg = []
        for ln in seg:
            lineno += 1
            if ln.startswith("#") and "*Pañhāvāro*" in ln:
                panha = True
            try:
                outseg.append(tr_line(ln, {"bid": bid, "panha": panha}))
            except (Unplaced, KeyError) as e:
                ERRORS.append((lineno, bid, f"{type(e).__name__}: {e}"))
                outseg.append("<<ERR>>")
        res.append(outseg)
    return res


def debug_show(a, b, width=100000):
    """--show a b: print Pāli and Vietnamese for non-empty source lines a … b (1-based, non-empty count)."""
    pl = [x for x in (S.PALI_DIR / NAME).read_text(encoding="utf-8").splitlines() if x.strip()]
    width = int(width)
    first_panha = next(i for i, x in enumerate(pl, 1) if x.startswith("#") and "*Pañhāvāro*" in x)
    for k in range(int(a), int(b) + 1):
        p = pl[k - 1]
        print(f"[{k}] PI: {p[:width]}")
        try:
            print(f"[{k}] VI: {tr_line(p, {'panha': k >= first_panha})[:width]}")
        except Unplaced as e:
            print(f"[{k}] ERR: {e}")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--show":
        debug_show(*sys.argv[2:])
        return
    if len(sys.argv) > 1 and sys.argv[1] == "--headings":       # distinct heading texts → Vietnamese
        seen = {}
        for ln in (x for x in (S.PALI_DIR / NAME).read_text(encoding="utf-8").splitlines() if x.startswith("#")):
            t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1]
            seen.setdefault(t, heading_vi(t))
        for k, v in seen.items():
            print(f"{k} = {v}")
        return
    segs = build()
    if ERRORS:
        c = collections.Counter(e[2][:90] for e in ERRORS)
        ex = {}
        for e in ERRORS:
            ex.setdefault(e[2][:90], e[0])
        for k, v in c.most_common(60):
            print(v, f"[line {ex[k]}]", k)
        print(len(ERRORS), "unplaced lines")
        sys.exit(1)
    check_preview(segs)
    check_reused()
    S.check_against_pali(NAME, segs)
    check_extra(segs)
    S.write(NAME, segs)
    adh = RAILS_DIR / "adh-1-01"                     # termbase-adherence copy (the brief's rails\adh-<N>\)
    adh.mkdir(exist_ok=True)
    (adh / NAME).write_text(S.render(segs), encoding="utf-8", newline="\n")
    print("wrote", adh / NAME)
    NOTES_MD.write_text(unicodedata.normalize("NFC", notes_md()), encoding="utf-8", newline="\n")
    print("wrote", NOTES_MD)


NOTES_MD = RAILS_DIR / "notes-rails-1-01.md"


def notes_md():
    """notes-rails-1-01.md: every frame this chapter sets, «Pāli = tiếng Việt», generated from the live functions."""
    out = []

    def row(p, v):
        out.append(f"{p} = {v}")

    def h(t):
        out.extend(["", f"## {t}", ""])

    out += ["# pi-7 rails 1-01-kusalattika: the body frames (setter for every later chapter)", "",
            "Generated by build_rails_1-01_vi.py (do not edit by hand). Later chapters import it with importlib "
            "(spec_from_file_location on rails\\build_rails_1-01_vi.py) and call: heading_vi, flow, tr_expl, "
            "vara_clause, np_vi, products_vi, VERBS / VARA_LEAD, tr_count, count_item, count_place, run_vi, seg_run, "
            "run_word, panha_head, labels_vi, SUBKIND, tr_panha, tr_panha_body, tr_narrative, narr_clause, PLEX, "
            "CLAUSES, VP, ABS, ACC_OBJ, NOMS, SUBJ_N, note_vi, NOTES, INLINE_NOTES, closing_vi, CLOSING_X, "
            "norm_pali / SLIPS, tr_line, tr_body. Format: Pāli = tiếng Việt. Preview lines 1 … 55 reproduced byte "
            "for byte (asserted)."]
    h("The six vāras: head, question, explanation clause (LEAD X mà có Y)")
    for verb, (a, b) in VARA_LEAD.items():
        row(f"Kusalaṃ dhammaṃ {verb} kusalo dhammo uppajjati hetupaccayā",
            flow(f"Kusalaṃ dhammaṃ {verb} kusalo dhammo uppajjati hetupaccayā"))
        row(f"Siyā kusalaṃ dhammaṃ {verb} kusalo dhammo uppajjeyya hetupaccayā.",
            flow(f"Siyā kusalaṃ dhammaṃ {verb} kusalo dhammo uppajjeyya hetupaccayā."))
        row(f"kusalaṃ ekaṃ khandhaṃ {verb} tayo khandhā", vara_clause(f"kusalaṃ ekaṃ khandhaṃ {verb} tayo khandhā"))
    row("sahajātā / sahajātaṃ (clause verb forms)", "cùng sinh với")
    row("saṃsaṭṭhā / sampayuttā (clause verb forms)", "hòa lẫn với / gắn liền với")
    row("Kusalaṃ dhammaṃ…pe… akusalaṃ dhammaṃ…pe… (a cut head, no verb)", flow("Kusalaṃ dhammaṃ… akusalaṃ dhammaṃ…"))
    row("uppajjati kammapaccayā, akusalaṃ … (explanation after a comma)", "… do điều kiện nghiệp, lấy … làm điều kiện …")
    h("Explanation clauses and noun phrases")
    for c in ("vatthuṃ paccayā kusalā khandhā", "cakkhāyatanaṃ paccayā cakkhuviññāṇaṃ",
              "kusalaṃ ekaṃ khandhañca vatthuñca paccayā tayo khandhā", "tayo khandhe ca vatthuñca paccayā eko khandho",
              "vicikicchāsahagate uddhaccasahagate khandhe paṭicca vicikicchāsahagato uddhaccasahagato moho",
              "ahetukaṃ vipākābyākataṃ kiriyābyākataṃ ekaṃ khandhaṃ paṭicca tayo khandhā",
              "ahetukapaṭisandhikkhaṇe vipākābyākataṃ ekaṃ khandhaṃ paṭicca tayo khandhā",
              "arūpe kusalaṃ ekaṃ khandhaṃ paṭicca tayo khandhā", "kusale khandhe paṭicca kusalā cetanā",
              "pañcaviññāṇasahagataṃ ekaṃ khandhaṃ paṭicca tayo khandhā",
              "asaññasattānaṃ mahābhūte paṭicca rūpajīvitindriyaṃ",
              "vatthuṃ nissāya ahetukā vipākābyākatā kiriyābyākatā khandhā",
              "bāhire mahābhūte paṭicca upādārūpaṃ", "kiriyābyākate khandhe paṭicca kiriyābyākatā cetanā"):
        row(c, vara_clause(c))
    for c in ("Vatthuṃ purejātapaccayā", "Khandhe vippayuttapaccayā", "khandhā vatthuṃ vippayuttapaccayā",
              "cittasamuṭṭhānaṃ rūpaṃ khandhe vippayuttapaccayā", "vatthu khandhe vippayuttapaccayā"):
        row(c + " (relation clause)", vara_clause(c))
    row("kusalaṃ ekaṃ khandhaṃ paṭicca… tīṇi.", tr_expl("kusalaṃ ekaṃ khandhaṃ paṭicca… tīṇi."))
    row("… dve khandhā (what arises, after a cut)", vara_clause("dve khandhā"))
    row("vipākābyākataṃ…pe… (a cut modifier only)", tr_expl("vipākābyākataṃ…."))
    for k, v in TIME.items():
        row(k + " (time / place before a clause)", v + ",")
    h("Counts and the four counting modes")
    for s in ("Hetuyā nava, ārammaṇe tīṇi.", "Hetupaccayā ārammaṇe tīṇi, adhipatiyā nava.",
              "Hetupaccayā ārammaṇapaccayā adhipatiyā tīṇi…pe….", "Nahetuyā dve, naārammaṇe pañca.",
              "Nahetupaccayā naārammaṇe ekaṃ, noatthiyā nava.", "Hetupaccayā naārammaṇe pañca.",
              "Nahetupaccayā ārammaṇe dve.", "Nahetupaccayā naārammaṇapaccayā naadhipatiyā ekaṃ, (sabbattha ekaṃ) "
              "novigate ekaṃ.", "Avigatapaccayā hetuyā nava, ārammaṇe tīṇi; adhipatiyā nava.",
              "Hetu-sahajāta-nissaya-atthi-avigatanti satta.", "Upanissaya-ārammaṇādhipatīti satta.",
              "Hetu-sahajāta-nissaya-atthi-avigatanti naārammaṇe satta, naadhipatiyā satta.",
              "Hetupaccayā adhipatiyā cattāri, sahajāte satta. (11)"):
        row(s, tr_body(s, {}))
    row("(Avipākaṃ – 4) / (Savipākaṃ – 5)", tr_sentence("(Avipākaṃ – 4)", {}) + " / " +
        tr_sentence("(Savipākaṃ – 5)", {}))
    row("Nonatthiyā ca, novigate ca (nahetupaccayasadisaṃ).", EXACT["Nonatthiyā ca, novigate ca (nahetupaccayasadisaṃ)."])
    row("ghaṭanā runs: sandhi joins (Hetādhipati, Ārammaṇādhipati, ārammaṇūpanissaya), missing hyphens",
        "segmented into the condition stems (seg_run)")
    h("Pañhāvāra frame, sub-kinds, explanations")
    for s in ("Kusalo dhammo kusalassa dhammassa hetupaccayena paccayo – kusalā hetū sampayuttakānaṃ khandhānaṃ "
              "hetupaccayena paccayo.",
              "Kusalo ca abyākato ca dhammā kusalassa dhammassa sahajātaṃ, purejātaṃ.",
              "Kusalo dhammo kusalassa dhammassa ārammaṇapaccayena paccayo… sahajātapaccayena paccayo.",
              "Kusalo dhammo abyākatassa dhammassa kammapaccayena paccayo – sahajātā, nānākkhaṇikā.",
              "Ārammaṇādhipati, sahajātādhipati."):
        row(s, tr_panha_line_sentence(norm_pali(s)))
    for k, v in SUBKIND.items():
        row(k + " (sub-kind label)", v)
    for s in ("Kusalo eko khandho tiṇṇannaṃ khandhānaṃ cittasamuṭṭhānānañca rūpānaṃ sahajātapaccayena paccayo.",
              "Paṭisandhikkhaṇe vipākābyākato eko khandho tiṇṇannaṃ khandhānaṃ vatthussa ca aññamaññapaccayena paccayo.",
              "Purimā purimā kusalā khandhā pacchimānaṃ pacchimānaṃ kusalānaṃ khandhānaṃ anantarapaccayena paccayo.",
              "Pacchājātā kusalā khandhā purejātassa imassa kāyassa pacchājātapaccayena paccayo.",
              "Kusalā cetanā vipākānaṃ khandhānaṃ kaṭattā ca rūpānaṃ kammapaccayena paccayo.",
              "Kusalāni jhānaṅgāni sampayuttakānaṃ khandhānaṃ jhānapaccayena paccayo.",
              "Anulomaṃ gotrabhussa… vodānaṃ maggassa anantarapaccayena paccayo.",
              "Saddhā… paññā saddhāya… paññāya upanissayapaccayena paccayo.",
              "Paṭhamassa jhānassa parikammaṃ paṭhamassa jhānassa upanissayapaccayena paccayo.",
              "Maggo sekkhānaṃ atthappaṭisambhidāya, ṭhānāṭhānakosallassa upanissayapaccayena paccayo."):
        row(s, tr_panha(s))
    row("upanissaya…pe… (the verb cut short inside a list)", "rendered once, with the final verb")
    h("Pañhā narratives (explicit tables)")
    for k, v in CLAUSES.items():
        row(k, v)
    for k, v in VP.items():
        row(k, v)
    for k, v in ABS.items():
        row(k, v)
    for k, v in ACC_OBJ.items():
        row(k + " (object)", v)
    for k, v in {**NOMS, **SUBJ_N}.items():
        row(k + " (subject)", v)
    row("X aniccato dukkhato anattato vipassati", f"nhìn thấy rõ X {INSIGHT}")
    row("X garuṃ katvā paccavekkhati / assādeti abhinandati",
        "lấy X làm điều trân trọng mà quán xét / thỏa thích, vui thích")
    row("taṃ ārabbha / taṃ garuṃ katvā rāgo uppajjati", "lấy điều ấy làm đối tượng / làm điều trân trọng mà sự tham đắm "
        "sinh khởi (APPROVED D2; «việc ấy» where the antecedent is a deed: dāna, sīla, uposatha, suciṇṇāni)")
    row("A ca B ca after a long modifier of A", "A, cùng với B (và C) (APPROVED D1; long_mod, join_and)")
    row("vatthuṃ Xpaccayā", "tùy thuộc vào chỗ dựa, do điều kiện X; paccaya-vāra «lấy chỗ dựa làm điều kiện, do …»; "
        "nissaya-vāra «nương tựa vào chỗ dựa, do …» (APPROVED D3; set_vara)")
    row("bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… before another noun than mahābhūtaṃ", "the members stand alone as cut "
        "pieces; asaññasattānaṃ stays with the noun of kaṭattārūpa / rūpajīvitindriya (list_clause)")
    row("cakkhuṃ… vatthuṃ X (a cut object list)", "the verb before the list: nhìn thấy rõ mắt… chỗ dựa (front_verb)")
    row("X upanissāya VP", "nương tựa vào X mà VP")
    row("jhānā / maggā vuṭṭhahitvā …", "sau khi xuất khỏi tầng thiền / con đường thì …")
    row("ABS… tassa paṭighātatthāya dānaṃ deti", "sau khi …, nhằm hóa giải việc ấy mà bố thí")
    for k, (case, v) in PLEX.items():
        row(f"{k} ({case.rstrip('+')})", v)
    h("Headings (every heading of 1-01)")
    seen = {}
    for ln in (x for x in (S.PALI_DIR / NAME).read_text(encoding="utf-8").splitlines() if x.startswith("#")):
        t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
        if t not in seen:
            seen[t] = heading_vi(t)
            row(t, seen[t])
    h("Notes and closings")
    for k, v in {**INLINE_NOTES, **NOTES}.items():
        row(k, v)
    for k, v in CLOSING_X.items():
        row(k, v)
    for s in ("(Yathā hetumūlakaṃ, evaṃ vitthāretabbaṃ.)", "(Yathā paṭiccavāre, evaṃ vitthāretabbaṃ.)",
              "(Yathā paṭiccavāragaṇanā, evaṃ gaṇetabbaṃ.)", "(Yathā anulome sahajātapaccayaṃ, evaṃ gaṇetabbaṃ.)",
              "(Naārammaṇapaccayasadisaṃ.)", "(Indriyapaccayaṃ kammapaccayasadisaṃ.)",
              "(Naanantarapaccayampi nasamanantarapaccayampi naārammaṇapaccayasadisaṃ.)"):
        row(s + " (pattern)", note_vi(s))
    for s in ("Nahetumūlakaṃ.", "Paccayavāre paccanīyaṃ.", "Pañhāvārassa anulomagaṇanā.", "Paccanīyagaṇanā."):
        row(s + " (pattern)", closing_vi(s) or "")
    h("Pāli slips and spacing read as meant (the Pāli file is unchanged)")
    for a, b, note in SLIPS:
        row(f"/{a}/ → {b}", note)
    row("adhipatiyā tīṇi anantare tīṇi samanantare tīṇi (^7-2-75)", "missing commas supplied")
    row("Adhipatisahajāta-…-atthi-vigatanti tīṇi (^7-2-451)", "translated as written (vigata, not avigata): suspected slip")
    row("Pacchājātā kusalā khandhā ca rūpajīvitindriyañca … (^7-2-435, first)", "no dash: read as an adjective "
        "«sinh ra sau» (the akusala twin has «Pacchājātā –»)")
    row("upanissayapaccayena paccayo… / upanissaya…pe… (^7-2-423)", "the cut verb is rendered once")
    h("Termbase misfits (reported)")
    row("nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (frame «trường hợp» as every count "
        "locative, termbase naārammaṇe «trường hợp không do …»); termbase form «phần không do điều kiện gốc rễ» kept for "
        "the heading / note noun")
    row("run stems in ghaṭanā lines (sahajāta, nissaya, …)", "bare names after «các điều kiện» (approved run frame)")
    row("Na jhāne (note, na written apart)", f"«{count_place('jhāna')}»")
    row("ākāsānañcāyatanakusalaṃ / -kiriyaṃ / -vipākassa", "«tâm thiện / tâm mang tính chức năng / tâm là quả của "
        "nghiệp thuộc …» («tâm» made explicit for the plain reader; the termbase term is contained)")
    row("lohitaṃ uppādeti / uppādetvā", "«làm cho máu Như Lai chảy với tâm độc ác» / «sau khi làm cho máu Như Lai "
        "chảy với tâm độc ác» (termbase uppādetvā «sau khi làm cho … chảy»)")
    h("Reuse from pi-1 … pi-6 (asserted)")
    for p, v, b in REUSED:
        row(f"{p} (pi-{b})", v)
    out.append("")
    return "\n".join(out)


def check_preview(segs):
    """The approved preview (rails/preview-1-01-rails-vi.md, lines 1 … 55) must come out byte for byte."""
    text = S.render(segs)
    prev = S.PREVIEW.read_text(encoding="utf-8")
    lines_t, lines_p = text.split("\n"), prev.rstrip("\n").split("\n")
    assert lines_t[:len(lines_p)] == lines_p, next(
        (k + 1, a[:200], b[:200]) for k, (a, b) in enumerate(zip(lines_t, lines_p)) if a != b)
    print(f"preview: {len(lines_p)} lines identical")


REUSED = [   # (Pāli, Vietnamese, book): strings taken unchanged from the pi-1 … pi-6 rails (asserted)
    ("pāṇaṃ hanati", "sát hại sinh mạng", "5"), ("adinnaṃ ādiyati", "lấy của không được cho", "5"),
    ("musā bhaṇati", "nói dối", "5"), ("pisuṇaṃ bhaṇati", "nói lời chia rẽ", "5"),
    ("pharusaṃ bhaṇati", "nói lời thô ác", "5"), ("samphaṃ palapati", "nói lời phù phiếm", "5"),
    ("sandhiṃ chindati", "đột nhập nhà", "5"), ("nillopaṃ harati", "cướp bóc", "5"),
    ("ekāgārikaṃ karoti", "cướp một ngôi nhà", "5"), ("paripanthe tiṭṭhati", "mai phục bên đường", "5"),
    ("paradāraṃ gacchati", "đi lại với vợ người khác", "5"), ("gāmaghātaṃ karoti", "cướp phá làng", "5"),
    ("nigamaghātaṃ karoti", "cướp phá thị trấn", "5"), ("aniccato", "là vô thường", "5"),
]


def check_reused():
    texts = S.rails_texts()
    bad = [(p, v, b) for p, v, b in REUSED if unicodedata.normalize("NFC", v).lower() not in texts[b]]
    assert not bad, "reused strings not found in their rails: " + repr(bad)
    assert all(VP[p] == v for p, v, b in REUSED if p in VP), "VP differs from the reused string"


def check_extra(segs):
    """Extra per-line checks: no «là là» / «được được», no doubled spaces, no empty brackets, «?» only after
    a Siyā question, no Latin letters left outside variant brackets (S checks diacritics)."""
    probs = []
    for k, ln in enumerate((x for s in segs for x in s), 1):
        body = re.sub(r" ?\[[^\]]*\]", "", re.sub(r"\^\S+$", "", ln))
        for bad in (" là là ", "được được", "  ", "()", " ,", " ;", "……", "… …", ",,", "..", "mà mà", "cho cho"):
            if bad in body:
                probs.append(f"line {k}: {bad!r}")
        if re.search(r"\b(?:paccay|dhamm|khandh|kusal|abyākat|uppajj|paṭicca|hetu|vatthu)\w*", body):
            probs.append(f"line {k}: Pāli word left: {body[:80]!r}")
    assert not probs, "\n".join(probs[:40])


if __name__ == "__main__":
    main()
