# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-06-paccaniya-tikaduka.md (Dhammapaccanīye tikadukapaṭṭhānaṃ).

SETTER of the COMBINED + NEGATED categories (Tikaduka in the Paccanīya sets: nakusalaṃ nahetuṃ dhammaṃ …):
    na<T> na<D> dhammo / dhammaṃ  =  hiện tượng vừa không phải loại <T> vừa không phải loại <D>
i.e. the Tikaduka chain of 4-16 (T.combined_pred, «vừa … vừa …», Pāli order) with each member negated as in 5-03
(B5.NEG «không phải loại <X>», <X> = pi-1 matrix wording, a leading «là» dropped). Further rules:
  * three members (nahetuñceva naahetukañca, nahetuṃ nasahetukaṃ, āsavavippayuttaṃ nasāsavaṃ …) merge into one
    chain as 4-16 does: «vừa không phải loại thiện, vừa không phải loại gốc rễ, vừa không phải loại không có gốc rễ»;
  * a member without «na» stays as pi-1 has it (āsavavippayuttaṃ «không gắn liền với ô nhiễm»);
  * a negated compound pair member (nacittasaṃsaṭṭhasamuṭṭhāna…, pi-1 «vừa X vừa Y») cannot sit inside the chain
    (the inner «vừa» would merge with the outer one): «hiện tượng không phải loại thiện cũng không phải loại vừa X
    vừa Y» (pi-1 «không … cũng không …» as in nevavipākanavipākadhamma);
  * «no» before a pair word in this set is the same negation as «na» (noāsavaṃ «không phải loại ô nhiễm»,
    nanoāsavaṃ «không phải loại không phải là ô nhiễm»).
Other agents: neg_comb_noun(pieces) / NEG_PAIR / CHAIN_NEG_COMPOUND.

Imports build_sample_vi (S), family A (build_1-01A_vi), the negation setter 5-03 (build_5-03_vi) and the Tikaduka
setter 4-16 (build_4-16_vi); build_5-04_vi (negated pairs) is used if it exists. This chapter has no Pañhāvāro, so
family B (build_1-01B_vi) is not needed. Importing writes nothing; run  python -I -X utf8 -B build_5-06_vi.py.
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
try:
    N4 = importlib.import_module("build_5-04_vi")
except ImportError:
    N4 = None

CH = "5-06-paccaniya-tikaduka.md"
cap, low, join_and = S.cap, S.low, S.join_and


# ================================================================ negated pair members (pi-1 matrix ^1-M2-…)
def neg(base_pi1):
    """pi-1 member wording -> «không phải loại <X>» (5-03 rule: a leading «là » dropped)"""
    x = base_pi1[len("là "):] if base_pi1.startswith("là ") else base_pi1
    return B5.NEG.format(x=x)


SS = "vừa hòa lẫn với tâm vừa do tâm sinh ra"                     # pi-1 ^1-M2-63 (a)
# surface stem (with its «na» / «no») -> (stem class, pi-1 wording after «Các hiện tượng », negated?)
NEG_PAIR = {
    # Hetugocchaka (^1-M2-1 … 6)
    "nahet": ("u", "là gốc rễ", True), "nanahet": ("u", "không phải là gốc rễ", True),
    "nasahetuk": ("a", "có gốc rễ", True), "naahetuk": ("a", "không có gốc rễ", True),
    "nahetusampayutt": ("a", "gắn liền với gốc rễ", True), "nahetuvippayutt": ("a", "không gắn liền với gốc rễ", True),
    # Cūḷantaraduka (^1-M2-7 … 13)
    "naappaccay": ("a", "không có điều kiện", True), "naasaṅkhat": ("a", "không do điều kiện tạo thành", True),
    "nasanidassan": ("a", "thấy được", True),
    "nasappaṭigh": ("a", "có tính va chạm", True), "naappaṭigh": ("a", "không có tính va chạm", True),
    "narūp": ("i", "thuộc vật chất", True), "naarūp": ("i", "phi vật chất", True),
    "nalokiy": ("a", "thuộc thế gian", True), "nalokuttar": ("a", "vượt thế gian", True),
    # kenaci viññeyya: 4-16 predicate form (pi-1 has a «mà» clause)
    "nakenaci viññeyy": ("a", T.PAIR["kenaci viññeyya"], True),
    "nanakenaci viññeyy": ("a", T.PAIR["nakenaci viññeyya"], True),
    # Āsavagocchaka (^1-M2-14 … 19; ^1-1116 for āsavavippayutta sāsava)
    "noāsav": ("a", "là ô nhiễm", True), "nanoāsav": ("a", "không phải là ô nhiễm", True),
    "nano ca āsav": ("a", "không phải là ô nhiễm", True),          # «… ceva nano ca āsavaṃ» (= nanoāsavaṃ)
    "nasāsav": ("a", "là đối tượng của ô nhiễm", True),
    "naanāsav": ("a", "không phải là đối tượng của ô nhiễm", True),
    "naāsavasampayutt": ("a", "gắn liền với ô nhiễm", True),
    "naāsavavippayutt": ("a", "không gắn liền với ô nhiễm", True),
    # the other gocchakas (^1-M2-20 / 26 / 32 / 38 / 44 / 50 / 69 / 75)
    "nosaññojan": ("a", "là xiềng xích", True), "noganth": ("a", "là nút thắt", True),
    "noogh": ("a", "là dòng lũ", True), "noyog": ("a", "là ách", True),
    "nonīvaraṇ": ("a", "là chướng ngại", True), "noparāmās": ("a", "là sự hiểu sai lệch", True),
    "noupādān": ("a", "là sự bám víu", True), "nanoupādān": ("a", "không phải là sự bám víu", True),
    "nokiles": ("a", "là phiền não", True), "nanokiles": ("a", "không phải là phiền não", True),
    # Mahantaraduka (^1-M2-55 … 68)
    "nasārammaṇ": ("a", "có đối tượng", True), "naanārammaṇ": ("a", "không có đối tượng", True),
    "nacitt": ("a", "là tâm", True), "nacetasik": ("a", "là yếu tố đồng hành với tâm", True),
    "nacittasampayutt": ("a", "gắn liền với tâm", True), "nacittasaṃsaṭṭh": ("a", "hòa lẫn với tâm", True),
    "nacittasamuṭṭhān": ("a", "do tâm sinh ra", True), "nacittasahabh": ("u", "cùng tồn tại với tâm", True),
    "nacittānuparivatt": ("i", "vận hành theo tâm", True),
    "nacittasaṃsaṭṭhasamuṭṭhān": ("a", SS, True),
    "nacittasaṃsaṭṭhasamuṭṭhānasahabh": ("u", SS + " vừa cùng tồn tại với tâm", True),
    "nacittasaṃsaṭṭhasamuṭṭhānānuparivatt": ("i", SS + " vừa vận hành theo tâm", True),
    "naajjhattik": ("a", "thuộc phần bên trong", True), "nabāhir": ("a", "thuộc phần bên ngoài", True),
    "naupādā": ("ind", "phái sinh", True),
    "naupādinn": ("a", "do nghiệp tạo ra", True), "naanupādinn": ("a", "không do nghiệp tạo ra", True),
    # Piṭṭhiduka (^1-M2-83 … 99 and the saraṇa pair)
    "nadassanena pahātabb": ("a", "cần dứt bỏ bằng sự thấy chân lý", True),
    "nanadassanena pahātabb": ("a", "không cần dứt bỏ bằng sự thấy chân lý", True),
    "nabhāvanāya pahātabb": ("a", "cần dứt bỏ bằng sự tu tập", True),
    "nanabhāvanāya pahātabb": ("a", "không cần dứt bỏ bằng sự tu tập", True),
    "nadassanena pahātabbahetuk": ("a", "có gốc rễ cần dứt bỏ bằng sự thấy chân lý", True),
    "nanadassanena pahātabbahetuk": ("a", "không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý", True),
    "nabhāvanāya pahātabbahetuk": ("a", "có gốc rễ cần dứt bỏ bằng sự tu tập", True),
    "nanabhāvanāya pahātabbahetuk": ("a", "không có gốc rễ nào cần dứt bỏ bằng sự tu tập", True),
    "nasavitakk": ("a", "có sự hướng tâm", True), "naavitakk": ("a", "không có sự hướng tâm", True),
    "nasavicār": ("a", "có sự duy trì tâm", True), "naavicār": ("a", "không có sự duy trì tâm", True),
    "nasappītik": ("a", "có sự hân hoan", True), "naappītik": ("a", "không có sự hân hoan", True),
    "napītisahagat": ("a", "có sự hân hoan đi kèm", True),
    "nanapītisahagat": ("a", "không có sự hân hoan đi kèm", True),
    "nasukhasahagat": ("a", "có hạnh phúc đi kèm", True),
    "nanasukhasahagat": ("a", "không có hạnh phúc đi kèm", True),
    "naupekkhāsahagat": ("a", "có sự bình thản đi kèm", True),
    "nanaupekkhāsahagat": ("a", "không có sự bình thản đi kèm", True),
    "nakāmāvacar": ("a", "thuộc cõi dục lạc", True), "nanakāmāvacar": ("a", "không thuộc cõi dục lạc", True),
    "narūpāvacar": ("a", "thuộc cõi hình sắc", True), "nanarūpāvacar": ("a", "không thuộc cõi hình sắc", True),
    "naarūpāvacar": ("a", "thuộc cõi không hình sắc", True),
    "nanaarūpāvacar": ("a", "không thuộc cõi không hình sắc", True),
    "napariyāpann": ("a", "nằm trong các cõi tồn tại", True),
    "naapariyāpann": ("a", "không nằm trong các cõi tồn tại", True),
    "naniyyānik": ("a", "dẫn đến giải thoát", True), "naaniyyānik": ("a", "không dẫn đến giải thoát", True),
    "naniyat": ("a", "cố định", True), "naaniyat": ("a", "không cố định", True),
    "nasauttar": ("a", "còn có điều cao hơn", True), "naanuttar": ("a", "không có điều gì cao hơn", True),
    "nasaraṇ": ("a", "có xung đột", True), "naaraṇ": ("a", "không có xung đột", True),
}
PAIR_ENDS = {"a": ("aṃ", "añca", "añceva", "o"), "i": ("iṃ", "iñca", "iñceva", "ī"),
             "u": ("uṃ", "uñca", "uñceva", "u"), "ind": ("",)}


def pair_vi(stem):
    cls, base, negated = NEG_PAIR[stem]
    return neg(base) if negated else base


PAIR_F = {}
for _st, (_cls, _b, _n) in NEG_PAIR.items():
    for _e in PAIR_ENDS[_cls]:
        _f = _st + _e
        assert _f not in PAIR_F, _f
        PAIR_F[_f] = pair_vi(_st)
# the first word of a stacked gocchaka pair (pi-1 «Trong các hiện tượng X, có những hiện tượng …»): NOT negated by
# the Paccanīya, pi-1 wording (5-04 HEAD_MEMBERS): nahetuṃ nasahetukaṃ, āsavavippayuttaṃ nasāsavaṃ
HEAD_F = {"nahetuṃ": "không phải là gốc rễ", "āsavavippayuttaṃ": "không gắn liền với ô nhiễm"}
if N4 is not None:                                       # 5-04 (negated pairs) is the source where it exists
    for _f, (_v, _mark) in N4.NEG_FORM.items():
        _f = _f.replace("_", " ")
        if _f in PAIR_F:
            assert PAIR_F[_f] == _v, (_f, PAIR_F[_f], _v)
        PAIR_F[_f] = _v
    for _f in HEAD_F:
        assert N4.HEAD_FORM[_f][0] == HEAD_F[_f], _f
PAIR_F["nano ca āsavaṃ"] = PAIR_F["nanoāsavaṃ"]          # «… ceva nano ca āsavaṃ» = na + noāsavaṃ (= 5-04 _norm)

# triplet members: 5-03's negated forms (B5.FORMS) + the two «…dhammadhammaṃ» compounds of ^7-60-53
TRI_F = {f: neg(B5.PI1_LINE[k][len(B5.P1):]) for f, k in B5.FORMS.items()}
assert TRI_F["nakusalaṃ"] == "không phải loại thiện" and TRI_F["navipāko"] == "không phải loại quả của nghiệp"
TRI_F["navipākadhammadhammaṃ"] = TRI_F["navipākadhamma"]
TRI_F["nanevavipākanavipākadhammadhammaṃ"] = TRI_F["nanevavipākanavipākadhamma"]
# a word of both tables has the same Vietnamese (naaniyata, nadassanena pahātabba, napītisahagata …)
for _f in set(TRI_F) & set(PAIR_F):
    assert TRI_F[_f] == PAIR_F[_f], _f
_KEYS = sorted(set(TRI_F) | set(PAIR_F) | set(HEAD_F) | {"ca"}, key=len, reverse=True)

# ================================================================ the combined negated noun (SET HERE)
CHAIN_NEG_COMPOUND = "{t} cũng {d}"     # «không phải loại thiện cũng không phải loại vừa X vừa Y»


def neg_comb_pred(pieces):
    """[«không phải loại thiện», «không phải loại gốc rễ»(, …)] -> predicate after «hiện tượng»"""
    t, ds = pieces[0], pieces[1:]
    if len(ds) == 1:
        d = ds[0]
        if " vừa " in d:                                   # negated compound pair member (pi-1 «vừa X vừa Y»)
            return CHAIN_NEG_COMPOUND.format(t=t, d=d)
        return T.combined_pred(t, d)                       # «vừa <T> vừa <D>» (4-16)
    assert not any(" vừa " in d for d in ds), pieces
    return T.combined_pred(t, " ".join("vừa " + d for d in ds))   # 4-16 merged chain «vừa T, vừa D1, vừa D2»


def neg_comb_noun(pieces):
    return T.COMBINED_NOUN.format(a=neg_comb_pred(pieces))


def comb_list(text):
    """'Nakusalaṃ nahetuñca naabyākataṃ nahetuñca' / 'nakusalo nahetu ca naabyākato nahetu ca' ->
    «hiện tượng vừa … vừa … và hiện tượng vừa … vừa …». Each item = one triplet word + its pair word(s)."""
    rest, items = low(text.strip()), []
    while rest:
        for k in _KEYS:
            if rest == k or rest.startswith(k + " "):
                break
        else:
            raise ValueError(f"unknown category words: {rest!r} in {text!r}")
        rest = rest[len(k):].strip()
        if k == "ca":
            continue
        starts_item = not items or (len(items[-1]) > 1 and k in TRI_F)
        if starts_item:
            if k not in TRI_F:
                raise ValueError(f"item without a triplet word: {k!r} in {text!r}")
            items.append([k])
        else:
            if k not in PAIR_F and k not in HEAD_F:
                raise ValueError(f"not a pair word: {k!r} in {text!r}")
            items[-1].append(k)
    out = []
    for words in items:
        pw = words[1:]
        if not pw:
            raise ValueError(f"item without a pair word in {text!r}")
        if len(pw) == 2 and pw[0] in HEAD_F:            # stacked pair: its own first word + the negated second
            pieces = [HEAD_F[pw[0]], PAIR_F[pw[1]]]
        else:
            pieces = [PAIR_F[w] for w in pw]
        out.append(neg_comb_noun([TRI_F[words[0]]] + pieces))
    return join_and(out)


# ================================================================ notes and counts
NUMS = dict(B5.NUMS, **{"pannarasa": "mười lăm",            # 4-16
                        "sattarasa": "mười bảy",            # 1-01-C
                        "ekavīsa": "hai mươi mốt", "pañcavīsa": "hai mươi lăm"})
CASES = B5.CASES                                            # «{n} trường hợp» (5-03 / 2-09)
BODY_NUM = {"pañca", "cha", "tīṇi", "satta"}
SABBATTHA_N = "ở mọi chỗ đều có {n}"                        # = A.SABBATTHA_EKAM / 4-10 «(sabbattha N)»
assert SABBATTHA_N.format(n="một") == A.SABBATTHA_EKAM
SABBATTHA_VITTHARO = "ở mọi chỗ đều được trình bày chi tiết"   # (sabbattha vitthāro) = 5-04
if N4 is not None:
    assert N4.NOTES["sabbattha vitthāro"] == SABBATTHA_VITTHARO
    assert N4.NOTES["Sabbattha nava."] == cap(SABBATTHA_N.format(n="chín")) + "."
    assert N4.PITTHI == "Bộ đôi cuối"
NA_LABBHATI = "không có {x}"                                # X na labbhati (pi-6 «… thì không có …»)
NANOCITTA_PADA = S.PADA.format(x=neg("không phải là tâm"))   # nanocittapadaṃ (sample PADA; 5-04 nanocitta)
if N4 is not None:
    assert N4.NEG_FORM["nanocittaṃ"][0] == neg("không phải là tâm")
VARO5 = ["Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro"]
PITTHIDUKA = "Bộ đôi cuối"                                  # Piṭṭhidukaṃ (pi-1 ^1-M-2-13-0)
NOTE_INNER = {
    "Saṃkhittaṃ.": A.SAMKHITTA,                                                 # family A
    "saṃkhittaṃ.": low(A.SAMKHITTA),
    "saṃkhittaṃ, nanocittapadaṃ na labbhati":
        f"{low(A.SAMKHITTA[:-1])}, {NA_LABBHATI.format(x=low(NANOCITTA_PADA))}",
    "Nanocittapadaṃ na labbhati.": cap(NA_LABBHATI.format(x=low(NANOCITTA_PADA))) + ".",
    "sabbattha vitthāro": SABBATTHA_VITTHARO,
    "Sabbattha vitthāro.": cap(SABBATTHA_VITTHARO) + ".",
    "Piṭṭhidukaṃ vitthāretabbaṃ.": f"{PITTHIDUKA} nên được trình bày chi tiết.",   # family A «nên được trình bày chi tiết»
    "Sahajātavārepi paccayavārepi nissayavārepi saṃsaṭṭhavārepi sampayuttavārepi sabbattha nava.":
        f"Cả trong {join_and(low(S.SECTION[v]) for v in VARO5)}, {SABBATTHA_N.format(n=NUMS['nava'])}.",
    "nava": NUMS["nava"],                                                       # «… (nava).» (count word)
}


def note(t):
    m = re.fullmatch(r"\((?P<i>.*)\)(?P<d>\.?)", t)
    if not m or m["i"] not in NOTE_INNER:
        raise ValueError(f"unknown note: {t!r}")
    return f"({NOTE_INNER[m['i']]}){m['d']}"


def count_sentence(t):
    """Hetuyā ekūnatiṃsa, ārammaṇe catuvīsa…pe… avigate ekūnatiṃsa (sabbattha vitthāro)."""
    toks = re.findall(r"…pe…|…|\([^)]*\)|[,.]|[^\s,.…()]+", t)
    out, prev, i = "", None, 0
    while i < len(toks):
        tk = toks[i]
        if low(tk) in S.COND_LOC and i + 1 < len(toks) and toks[i + 1] in NUMS:
            if prev in ("P", "E", "N"):
                out += " "
            elif prev == "C":
                raise ValueError(f"count items without comma: {t!r}")
            out += S.COUNT_LOC.format(c=S.cond_name(S.COND_LOC[low(tk)]), n=NUMS[toks[i + 1]])
            prev, i = "C", i + 2
            continue
        if tk in ("…pe…", "…"):
            out, prev = out + "…", "E"
        elif tk in ",.":
            out, prev = out + tk, "P"
        elif tk.startswith("("):
            out, prev = out + " " + note(tk), "N"
        else:
            raise ValueError(f"unknown count token {tk!r} in {t!r}")
        i += 1
    return cap(out)


# ================================================================ body sentences
FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) "
                      r"(?P<c>\S+?paccayā)(?P<rest>.*)")
FRAG_RE = re.compile(r"(?P<a>[^…\s][^…]*?) dhammaṃ paṭicca")
SINH_END = N4.SINH_END if N4 is not None else re.compile(r"\bsinh(?: khởi)?$")
TAIL_RE = re.compile(r"(?P<e>…(?:pe…)?)(?: (?P<n>\S+|\(\S+\)))?")   # «… pañca» «…pe… satta» «… (nava)» «…»


def tail(rest):
    """the part after «…paccayā» / «…paṭicca»: ellipsis, then a count word or a bracketed count"""
    if not rest:
        return ""
    m = TAIL_RE.fullmatch(rest)
    if not m:
        raise ValueError(f"unknown tail: {rest!r}")
    if m["n"] is None:
        return "…"
    if m["n"] in BODY_NUM:
        return "… " + CASES.format(n=S.NUMW[m["n"]])
    return "… " + note(m["n"])


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return note(s)
    if s.startswith("Hetuyā "):
        return count_sentence(s)
    if s.endswith(".") and low(s[:-1]) in BODY_NUM:                       # Pañca. / Cha. / Tīṇi.
        return cap(CASES.format(n=S.NUMW[low(s[:-1])])) + "."
    after = ""
    m = re.fullmatch(r"(?P<b>.+?…) (?P<n>\(saṃkhittaṃ[^)]*\))\.?", s)    # «paṭicca… (saṃkhittaṃ …)»
    if m:
        s, after = m["b"], " " + note(m["n"] + ("." if s.endswith(".") else ""))
    dot = s.endswith(".")
    core = s[:-1] if dot else s                                           # «….» -> «…» (no dot after …)
    m = FRAME_RE.fullmatch(core)
    if m:
        b = comb_list(m["b"])
        if SINH_END.search(b):                              # 5-03 / 5-04: comma before the verb after «… sinh»
            b += B5.BEFORE_VERB
        out = S.FRAME.format(a=comb_list(m["a"]), b=b, c=A.cond_chain(m["c"])) + tail(m["rest"])
    else:
        out, pos = "", 0                                                  # fragment chain «A dhammaṃ paṭicca…pe… …»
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
    if after:
        return out + after
    return out if out.endswith("…") else out + "."


def body_line(t):
    t = re.sub(r"(?<=\S) (…)", r"\1", t)                 # «paṭicca …pe…» (^7-60-85): no space before …
    return " ".join(sentence(x) for x in A.split_sents(t.strip()))


# ================================================================ headings and closings
TRI_HEAD = {
    "Kusalattika": S.translate_heading_text("Kusalattikaṃ"),
    "Vedanāttika": S.translate_heading_text("Vedanāttikaṃ"),
    "Sanidassanattika": S.translate_heading_text("Sanidassanasappaṭighattikaṃ"),   # 5-03: short name = full heading
    "Vipākādittikāni": "Các " + low(S.ADI.format(x=S.translate_heading_text("Vipākattikaṃ"))),
}


def _duka(x):
    return low(S.DUKA_NAME.format(x=x))


def _many(h):
    return "các " + low(S.ADI.format(x=h))                 # Xādidukāni / Xādigocchakāni (3-06 / 4-17)


DUKA_HEAD = {
    "hetudukaṃ": _duka(S.GOCCHAKA_X["Hetu"]),                             # gocchaka word bare (4-17 āsava)
    "sahetukadukaṃ": _duka("những gì " + NEG_PAIR["nasahetuk"][1]),      # 4-16 «những gì <member>»
    "hetusampayuttādidukāni": _many(_duka("những gì " + NEG_PAIR["nahetusampayutt"][1])),
    "hetvādidukāni": _many(_duka(S.GOCCHAKA_X["Hetu"])),
    "cūḷantaradukāni": "các " + low(S.ANTARADUKA["Cūḷantaradukaṃ"]),
    "mahantaradukāni": "các " + low(S.ANTARADUKA["Mahantaradukaṃ"]),
    "āsavagocchakaṃ": low(S.translate_heading_text("Āsavagocchakaṃ")),
    "saññojanādigocchakāni": _many(S.GOCCHAKA_NAME.format(x=S.GOCCHAKA_X["Saññojana"])),
    "āsavādigocchakāni": _many(S.GOCCHAKA_NAME.format(x=S.GOCCHAKA_X["Āsava"])),
    "upādānādidukāni": _many(_duka(S.GOCCHAKA_X["Upādāna"])),
    "piṭṭhidukaṃ": low(PITTHIDUKA),
}


def heading(text):
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)*\. )(?P<t>.+)", text)          # «1-1.» «3-21-1.» digits stay
    num, t = (m["num"], m["t"]) if m else ("", text)
    if t == "Paṭiccavārādi":
        return num + S.ADI.format(x=S.SECTION["Paṭiccavāro"])
    m = re.fullmatch(r"(?P<t>\S+?)-(?P<d>\S+)", t)
    if m and m["t"] in TRI_HEAD:
        return num + T.TIKADUKA_HEAD.format(t=TRI_HEAD[m["t"]], d=DUKA_HEAD[m["d"]])
    return num + S.translate_heading_text(t)


CLOSE = "{x} " + S.NITTHITA + "."


def text_line(t):
    if t == "Kusalattikapiṭṭhidukaṃ niṭṭhitaṃ.":
        return CLOSE.format(x=T.TIKADUKA_HEAD.format(t=TRI_HEAD["Kusalattika"], d=DUKA_HEAD["piṭṭhidukaṃ"]))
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
CROSS_BOOK = sorted({(f"Các hiện tượng {v[1]}.", 1) for k, v in NEG_PAIR.items() if not k.startswith("nakenaci")
                     and not k.startswith("nanakenaci")}) + [
    ("Bộ đôi cuối", 1), ("thì không có", 6), ("không phải là quả của nghiệp cũng không", 1),
    ("đã được trình bày chi tiết", 2), ("Nhóm về sự bám víu", 1), ("Nhóm về xiềng xích", 1),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK
               if s not in texts[b] and not (s.endswith(".") and s[:-1] + " [" in texts[b])]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-06 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    A.check_cross_book()
    B5.check_cross_book()
    T.check_cross_book()
    check_cross_book()
    assert neg_comb_noun(["không phải loại thiện", "không phải loại gốc rễ"]) == \
        "hiện tượng vừa không phải loại thiện vừa không phải loại gốc rễ"            # coordinator default
    pali, text = build()
    assert len(text.split("\n")) == len(pali)
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([x for x in pali if x.strip()], [x for x in text.split("\n") if x.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if p.count("(") != v.count("(") or p.count(")") != v.count(")"):
            probs.append(f"bracket count differs: {v[:70]!r}")
    # identical Pāli sentence = identical Vietnamese
    seen = {}
    for p in pali:
        if not p.strip() or p.startswith("#"):
            continue
        body = re.sub(r"(?<=\S) (…)", r"\1", S.ID_TAIL.sub("", p).strip())
        for s in A.split_sents(body):
            if "niṭṭhitaṃ" in s:
                continue
            assert seen.setdefault(s, sentence(s)) == sentence(s), s
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK"
          f"{' (build_5-04_vi present)' if N4 else ''}")


if __name__ == "__main__":
    main()
