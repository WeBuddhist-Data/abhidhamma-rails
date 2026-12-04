# -*- coding: utf-8 -*-
"""pi-7 Vietnamese zero-shot builder for 5-04-paccaniya-duka.md (Dhammapaccanīye dukapaṭṭhānaṃ).

The negated PAIR members of the Paccanīya duka set, on the 5-03 pattern (build_5-03_vi: NEG, neg_noun):
    na<X> dhammo / na<X>ṃ dhammaṃ / na<X>ssa dhammassa  =  hiện tượng không phải loại <X>
<X> = the pi-1 matrix member (^1-M2-…) after «Các hiện tượng », a leading «là » dropped (5-03 rule).

Pairs whose own second member is already negative (hetu / nahetu, āsava / noāsava, citta / nocitta, upādā /
noupādā, kenaci viññeyya / nakenaci viññeyya, dassanena pahātabba / nadassanena pahātabba …): the Pāli is
followed exactly and the two readings stay apart:
    nahetu        = na + hetu    = hiện tượng không phải loại gốc rễ             (NEG of member a)
    na nahetu     = na + nahetu  = hiện tượng không phải loại không phải là gốc rễ  (NEG of member b, pi-1 b kept)
never collapsed to «gốc rễ» and never merged with pi-1's «không phải là gốc rễ». In the stacked pairs of the
gocchaka frame (nahetu sahetuka, āsavavippayutta sāsava …) the first word is the pair's own word and is NOT
negated by the Paccanīya (the Pāli negates only the second word): «nahetuṃ nasahetukaṃ dhammaṃ» = «hiện tượng vừa
không phải là gốc rễ vừa không phải loại có gốc rễ».

Imports build_sample_vi (S), build_1-01A_vi (A, family A), build_5-03_vi (N, negation), build_4-16_vi (T, pair
headings / notes; it extends A's note table in memory) and build_3-06_vi (G, Xādidukāni heading). Importing this
module writes nothing; run  python -I -X utf8 -B build_5-04_vi.py  to build the chapter.
"""
import importlib
import re
import sys
import unicodedata

HERE = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai"
sys.path.insert(0, HERE)
import build_sample_vi as S  # noqa: E402

A = importlib.import_module("build_1-01A_vi")
N = importlib.import_module("build_5-03_vi")
T = importlib.import_module("build_4-16_vi")
G = importlib.import_module("build_3-06_vi")
B1 = importlib.import_module("build_1-01B_vi")      # family B: the pañhā frame and dative runs (asserted below)

CH = "5-04-paccaniya-duka.md"
cap, low, join_and = S.cap, S.low, S.join_and
P1 = "Các hiện tượng "
assert N.NEG == "không phải loại {x}"

# ================================================================ negated pair members
# (Pāli stem incl. the negation, lower case, multi-word stems joined by "_"; ending class; pi-1 member wording
#  after «Các hiện tượng »). The Vietnamese is N.NEG with a leading «là » dropped.
NEG_MEMBERS = [
    # Hetugocchaka (pi-1 ^1-M2-1 … ^1-M2-5)
    ("nahet", "u", "là gốc rễ"), ("nanahet", "u", "không phải là gốc rễ"),
    ("nasahetuk", "a", "có gốc rễ"), ("naahetuk", "a", "không có gốc rễ"),
    ("nahetusampayutt", "a", "gắn liền với gốc rễ"), ("nahetuvippayutt", "a", "không gắn liền với gốc rễ"),
    # Cūḷantaraduka (^1-M2-7 … ^1-M2-13)
    ("nasappaccay", "a", "có điều kiện"), ("naappaccay", "a", "không có điều kiện"),
    ("naasaṅkhat", "a", "không do điều kiện tạo thành"),
    ("nasanidassan", "a", "thấy được"), ("naanidassan", "a", "không thấy được"),
    ("nasappaṭigh", "a", "có tính va chạm"), ("naappaṭigh", "a", "không có tính va chạm"),
    ("narūp", "ii", "thuộc vật chất"), ("naarūp", "ii", "phi vật chất"),
    ("nalokiy", "a", "thuộc thế gian"), ("nalokuttar", "a", "vượt thế gian"),
    ("nakenaci_viññeyy", "a", T.PAIR["kenaci viññeyya"]),          # 4-16 predicate form of the pi-1 clause
    ("nanakenaci_viññeyy", "a", T.PAIR["nakenaci viññeyya"]),
    # Āsavagocchaka (^1-M2-14 … ^1-M2-18)
    ("noāsav", "a", "là ô nhiễm"), ("naāsav", "a", "là ô nhiễm"), ("nanoāsav", "a", "không phải là ô nhiễm"),
    ("nasāsav", "a", "là đối tượng của ô nhiễm"), ("naanāsav", "a", "không phải là đối tượng của ô nhiễm"),
    ("naāsavasampayutt", "a", "gắn liền với ô nhiễm"), ("naāsavavippayutt", "a", "không gắn liền với ô nhiễm"),
    # Saññojanagocchaka (^1-M2-20 … ^1-M2-24)
    ("nosaññojan", "a", "là xiềng xích"), ("nasaññojan", "a", "là xiềng xích"),
    ("nanosaññojan", "a", "không phải là xiềng xích"),
    ("nasaññojaniy", "a", "là đối tượng của xiềng xích"),
    ("naasaññojaniy", "a", "không phải là đối tượng của xiềng xích"),
    ("nasaññojanasampayutt", "a", "gắn liền với xiềng xích"),
    ("nasaññojanavippayutt", "a", "không gắn liền với xiềng xích"),
    # Ganthagocchaka (^1-M2-26 … ^1-M2-30)
    ("noganth", "a", "là nút thắt"), ("naganth", "a", "là nút thắt"), ("nanoganth", "a", "không phải là nút thắt"),
    ("naganthaniy", "a", "là đối tượng của nút thắt"),
    ("naaganthaniy", "a", "không phải là đối tượng của nút thắt"),
    ("naganthasampayutt", "a", "gắn liền với nút thắt"), ("naganthavippayutt", "a", "không gắn liền với nút thắt"),
    # Ogha / yoga / nīvaraṇa (^1-M2-32, ^1-M2-38, ^1-M2-44)
    ("noogh", "a", "là dòng lũ"), ("noyog", "a", "là ách"), ("nonīvaraṇ", "a", "là chướng ngại"),
    # Parāmāsagocchaka (^1-M2-50 … ^1-M2-53)
    ("noparāmās", "a", "là sự hiểu sai lệch"), ("naparāmās", "a", "là sự hiểu sai lệch"),
    ("nanoparāmās", "a", "không phải là sự hiểu sai lệch"),
    ("naparāmaṭṭh", "a", "bị sự hiểu sai lệch nắm giữ"), ("naaparāmaṭṭh", "a", "không bị sự hiểu sai lệch nắm giữ"),
    ("naparāmāsasampayutt", "a", "gắn liền với sự hiểu sai lệch"),
    # Mahantaraduka (^1-M2-55 … ^1-M2-68)
    ("nasārammaṇ", "a", "có đối tượng"), ("naanārammaṇ", "a", "không có đối tượng"),
    ("nacitt", "a", "là tâm"), ("nanocitt", "a", "không phải là tâm"),
    ("nacetasik", "a", "là yếu tố đồng hành với tâm"), ("naacetasik", "a", "không phải là yếu tố đồng hành với tâm"),
    ("nacittasampayutt", "a", "gắn liền với tâm"), ("nacittavippayutt", "a", "không gắn liền với tâm"),
    ("nacittasaṃsaṭṭh", "a", "hòa lẫn với tâm"), ("nacittasamuṭṭhān", "a", "do tâm sinh ra"),
    ("nacittasahabh", "uu", "cùng tồn tại với tâm"), ("nacittānuparivatt", "i", "vận hành theo tâm"),
    ("nacittasaṃsaṭṭhasamuṭṭhān", "a", "vừa hòa lẫn với tâm vừa do tâm sinh ra"),
    ("nacittasaṃsaṭṭhasamuṭṭhānasahabh", "uu", "vừa hòa lẫn với tâm vừa do tâm sinh ra vừa cùng tồn tại với tâm"),
    ("nacittasaṃsaṭṭhasamuṭṭhānānuparivatt", "i",
     "vừa hòa lẫn với tâm vừa do tâm sinh ra vừa vận hành theo tâm"),
    ("naajjhattik", "a", "thuộc phần bên trong"), ("nabāhir", "a", "thuộc phần bên ngoài"),
    ("naupādā", "ind", "phái sinh"), ("nanoupādā", "ind", "không phải là phái sinh"),
    ("naupādinn", "a", "do nghiệp tạo ra"), ("naanupādinn", "a", "không do nghiệp tạo ra"),
    # Upādānagocchaka (^1-M2-69)
    ("naupādān", "a", "là sự bám víu"),
    # Kilesagocchaka (^1-M2-75 … ^1-M2-81)
    ("nokiles", "a", "là phiền não"), ("nakiles", "a", "là phiền não"), ("nanokiles", "a", "không phải là phiền não"),
    ("nasaṃkilesik", "a", "là đối tượng của phiền não"),
    ("naasaṃkilesik", "a", "không phải là đối tượng của phiền não"),
    ("nasaṃkiliṭṭh", "a", "bị phiền não làm vẩn đục"), ("naasaṃkiliṭṭh", "a", "không bị phiền não làm vẩn đục"),
    ("nakilesasampayutt", "a", "gắn liền với phiền não"), ("nakilesavippayutt", "a", "không gắn liền với phiền não"),
    # Piṭṭhiduka (^1-M2-83 … ^1-M2-100)
    ("nadassanena_pahātabb", "a", "cần dứt bỏ bằng sự thấy chân lý"),
    ("nanadassanena_pahātabb", "a", "không cần dứt bỏ bằng sự thấy chân lý"),
    ("nabhāvanāya_pahātabb", "a", "cần dứt bỏ bằng sự tu tập"),
    ("nanabhāvanāya_pahātabb", "a", "không cần dứt bỏ bằng sự tu tập"),
    ("nadassanena_pahātabbahetuk", "a", "có gốc rễ cần dứt bỏ bằng sự thấy chân lý"),
    ("nanadassanena_pahātabbahetuk", "a", "không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý"),
    ("nabhāvanāya_pahātabbahetuk", "a", "có gốc rễ cần dứt bỏ bằng sự tu tập"),
    ("nanabhāvanāya_pahātabbahetuk", "a", "không có gốc rễ nào cần dứt bỏ bằng sự tu tập"),
    ("nasavitakk", "a", "có sự hướng tâm"), ("naavitakk", "a", "không có sự hướng tâm"),
    ("nasavicār", "a", "có sự duy trì tâm"), ("naavicār", "a", "không có sự duy trì tâm"),
    ("nasappītik", "a", "có sự hân hoan"), ("naappītik", "a", "không có sự hân hoan"),
    ("napītisahagat", "a", "có sự hân hoan đi kèm"), ("nanapītisahagat", "a", "không có sự hân hoan đi kèm"),
    ("nasukhasahagat", "a", "có hạnh phúc đi kèm"), ("nanasukhasahagat", "a", "không có hạnh phúc đi kèm"),
    ("naupekkhāsahagat", "a", "có sự bình thản đi kèm"), ("nanaupekkhāsahagat", "a", "không có sự bình thản đi kèm"),
    ("nakāmāvacar", "a", "thuộc cõi dục lạc"), ("nanakāmāvacar", "a", "không thuộc cõi dục lạc"),
    ("narūpāvacar", "a", "thuộc cõi hình sắc"), ("nanarūpāvacar", "a", "không thuộc cõi hình sắc"),
    ("naarūpāvacar", "a", "thuộc cõi không hình sắc"), ("nanaarūpāvacar", "a", "không thuộc cõi không hình sắc"),
    ("napariyāpann", "a", "nằm trong các cõi tồn tại"), ("naapariyāpann", "a", "không nằm trong các cõi tồn tại"),
    ("naniyyānik", "a", "dẫn đến giải thoát"), ("naaniyyānik", "a", "không dẫn đến giải thoát"),
    ("naniyat", "a", "cố định"), ("naaniyat", "a", "không cố định"),
    ("nasauttar", "a", "còn có điều cao hơn"), ("naanuttar", "a", "không có điều gì cao hơn"),
    ("nasaraṇ", "a", "có xung đột"), ("naaraṇ", "a", "không có xung đột"),
]
# the first word of a stacked gocchaka pair (pi-1 «Trong các hiện tượng X, có những hiện tượng …»): NOT negated
HEAD_MEMBERS = [
    ("nahet", "u", "không phải là gốc rễ"),                       # Nahetusahetukaduka (^1-M2-6)
    ("āsavavippayutt", "a", "không gắn liền với ô nhiễm"),         # ^1-M2-19
    ("saññojanavippayutt", "a", "không gắn liền với xiềng xích"),  # ^1-M2-25
    ("ganthavippayutt", "a", "không gắn liền với nút thắt"),       # ^1-M2-31
    ("parāmāsavippayutt", "a", "không gắn liền với sự hiểu sai lệch"),   # ^1-M2-54
    ("kilesavippayutt", "a", "không gắn liền với phiền não"),      # ^1-M2-82
]
PI1_FROM_4_16 = {T.PAIR["kenaci viññeyya"], T.PAIR["nakenaci viññeyya"]}   # pi-1 clause asserted by 4-16

ENDS = {"a": (("aṃ", None), ("o", None), ("assa", None), ("añca", "ca"), ("añceva", "ceva")),
        "u": (("uṃ", None), ("u", None), ("ussa", None), ("uñca", "ca"), ("uñceva", "ceva")),
        "ii": (("iṃ", None), ("ī", None), ("issa", None), ("iñca", "ca"), ("iñceva", "ceva")),
        "uu": (("uṃ", None), ("ū", None)),
        "i": (("iṃ", None), ("i", None)),
        "ind": (("", None),)}


def _drop_la(m):
    return m[len("là "):] if m.startswith("là ") else m


def _forms(table, vi_of):
    out = {}
    for stem, cls, member in table:
        for end, mark in ENDS[cls]:
            f = stem + end
            assert f not in out, f
            out[f] = (vi_of(member), mark)
    return out


NEG_FORM = _forms(NEG_MEMBERS, lambda m: N.NEG.format(x=_drop_la(m)))
HEAD_FORM = _forms(HEAD_MEMBERS, lambda m: m)
JOIN = (("kenaci viññeyy", "kenaci_viññeyy"), ("dassanena pahātabb", "dassanena_pahātabb"),
        ("bhāvanāya pahātabb", "bhāvanāya_pahātabb"))
BOTH = "vừa {x} vừa {y}"                       # X ceva Y ca / stacked X Y (pi-1 «vừa … vừa …»; 4-16 pattern)


def _norm(t):
    t = re.sub(r"\b([Nn])a (?=na)", r"\1a", t)          # «na nahetu» = na + nahetu (one word)
    t = re.sub(r"\b([Nn])ano ca (?=\S)", r"\1ano", t)    # «nano ca āsavo» = nanoāsavo (= na + noāsavo)
    for a, b in JOIN:
        t = t.replace(a, b)
    return t


def cat_items(text):
    """'Nahetuñceva naahetukañca naahetukañceva na nahetuñca' -> [«hiện tượng vừa … vừa …», …]"""
    groups, cur, ceva = [], [], False

    def close():
        nonlocal cur, ceva
        if cur:
            groups.append((cur, ceva))
        cur, ceva = [], False

    for tok in _norm(text.strip()).split():
        w = low(tok)
        if w == "ca":
            close()
            continue
        if w == "ceva":
            ceva = True
            continue
        if w not in NEG_FORM and w not in HEAD_FORM:
            raise ValueError(f"unknown category word {tok!r} in {text!r}")
        cur.append(w)
        mark = (NEG_FORM.get(w) or HEAD_FORM.get(w))[1]
        if mark == "ceva":
            ceva = True
        elif mark == "ca":
            close()
    close()
    out = []
    for words, is_ceva in groups:
        if len(words) == 1:
            q = NEG_FORM[words[0]][0]
        elif len(words) == 2 and is_ceva:
            q = BOTH.format(x=NEG_FORM[words[0]][0], y=NEG_FORM[words[1]][0])
        elif len(words) == 2:                        # stacked: pair's own first word + negated second word
            q = BOTH.format(x=HEAD_FORM[words[0]][0], y=NEG_FORM[words[1]][0])
        else:
            raise ValueError(f"cannot group {words!r} in {text!r}")
        out.append(S.CAT_NOUN.format(a=q))
    return out


def cats_vi(text):
    return join_and(cat_items(text))


# ================================================================ distribution (extend family A in memory)
# the non-negated stacked pair members (pi-1 ^1-1087 «không phải là gốc rễ nhưng có gốc rễ», ^1-1116 «không gắn
# liền với ô nhiễm nhưng là đối tượng của ô nhiễm»; = 4-17): headings and the distribution phrase
NAHETU_SAHETUKA = "không phải là gốc rễ nhưng có gốc rễ"
VIPP_OBJ = "không gắn liền với {w} nhưng là đối tượng của {w}"
NAHETU_ADJ = N.NEG.format(x="gốc rễ")
A.X_ADJ.update({"nahetuṃ": NAHETU_ADJ, "nahetū": NAHETU_ADJ,
                "vicikicchāsahagataṃ uddhaccasahagataṃ": A.SAHAGATA_VU})
A.X_NP.update({"mohaṃ": "sự si mê", "cittaṃ": "tâm"})                     # pi-1 moha «sự si mê»; citta «tâm»
A.Y_NP.update({
    "hetū": S.SUBJ["hetū"],                                                   # «các gốc rễ» (sample)
    "sampayuttakā khandhā": f"các {S.KHANDHA} gắn liền với nó",              # after moha (one element)
    "cittasampayuttakā khandhā": f"các {S.KHANDHA} gắn liền với tâm",
    "sahetukā khandhā": f"các {S.KHANDHA} có gốc rễ",
    "nahetusahetukā khandhā": f"các {S.KHANDHA} {NAHETU_SAHETUKA}",
    "ajjhattikaṃ kaṭattārūpaṃ": f"{S.KATATTARUPA} thuộc phần bên trong",
})

# ================================================================ notes (extend family A's note table in memory)
VARO = {k: low(S.SECTION[k]) for k in ("Sahajātavāro", "Sampayuttavāro", "Paṭiccavāro", "Pañhāvāro")}
VITTHARETABBA = "nên được trình bày chi tiết"          # vitthāretabbaṃ (= sample / family A)
VITTHARO = "được trình bày chi tiết"                   # vitthāro (noun: «the exposition in full»)
SABBATTHA = "ở mọi chỗ đều"                            # sabbattha … (= family A «ở mọi chỗ đều có một»)
IN_BOTH = f"Cả trong {VARO['Sahajātavāro']}… lẫn trong {VARO['Pañhāvāro']}"   # = 4-16 SABBATTHA_IN
AMASANA = "sự đề cập"                                  # āmasanaṃ (new)
NOTES = {
    "Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ evaṃ vitthāretabbaṃ.":
        f"{T.SAHAJATA_ADI}, {VITTHARETABBA} như vậy.",
    "Sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbaṃ.": f"{IN_BOTH}, {SABBATTHA} {VITTHARETABBA}.",
    "Sahajātavārepi…pe… pañhāvārepi sabbattha vitthāro.": f"{IN_BOTH}, {SABBATTHA} {VITTHARO}.",
    "Sabbattha vitthāro.": f"{cap(SABBATTHA)} {VITTHARO}.",
    "sabbattha vitthāro": f"{SABBATTHA} {VITTHARO}",
    "Sabbattha nava.": f"{cap(SABBATTHA)} có chín.",
    "Sabbattha pañca.": f"{cap(SABBATTHA)} có năm.",
    "sabbattha pañca": f"{SABBATTHA} có năm",
    "Sappaccayadukasadisaṃ.": cap(T.NOTES["sappaccayadukasadisaṃ"]) + ".",
    "yāva mahābhūtā": f"cho đến các {S.MAHABHUTA}",       # yāva «cho đến» (sample)
    "oghagocchakayogagocchakesu āmasanaṃ āsavagocchake āmasanasadisaṃ":
        f"trong {low(S.GOCCHAKA_NAME.format(x='dòng lũ'))} và {low(S.GOCCHAKA_NAME.format(x='ách'))}, {AMASANA} "
        f"giống như {AMASANA} trong {low(S.translate_heading_text('Āsavagocchakaṃ'))}",
    "Nīvaraṇagocchake āmasanaṃ saññojanagocchake āmasanasadisaṃ.":
        f"Trong {low(S.translate_heading_text('Nīvaraṇagocchakaṃ'))}, {AMASANA} giống như {AMASANA} trong "
        f"{low(S.translate_heading_text('Saññojanagocchakaṃ'))}.",
    "Paccanīyadukamattāni na vattabbaṃ dhammaṃ pūretuṃ nava nava pañhāni karotu.":
        f"Chỉ các {S.DUKA} theo chiều nghịch: để làm đầy đủ hiện tượng không nên nói đến, hãy lập mỗi phần chín "
        f"{A.PANHA}.",
}
for _k in NOTES:
    assert _k not in A.NOTE_INNER_EXACT or A.NOTE_INNER_EXACT[_k] == NOTES[_k], _k
A.NOTE_INNER_EXACT.update(NOTES)
assert T.SAHAJATA_ADI == "Cả mục về sự cùng sinh… lẫn mục về sự gắn liền đều giống như mục về sự tùy thuộc"

# ================================================================ headings
DUKA_X = {   # «Bộ đôi về …» (pi-1 member (a) wording; abstract nouns plain, as the sample's TIKA_X / 4-16 DUKA_X)
    "Hetu": "gốc rễ", "Sahetuka": "những gì có gốc rễ", "Hetusampayutta": "những gì gắn liền với gốc rễ",
    "Hetusahetuka": "những gì vừa là gốc rễ vừa có gốc rễ",
    "Hetuhetusampayutta": "những gì vừa là gốc rễ vừa gắn liền với gốc rễ",
    "Nahetusahetuka": "những gì " + NAHETU_SAHETUKA,
    "Sappaccaya": T.DUKA_X["sappaccaya"], "Saṅkhata": T.DUKA_X["saṅkhata"],
    "Sanidassana": T.DUKA_X["sanidassana"], "Sappaṭigha": T.DUKA_X["sappaṭigha"], "Rūpī": T.DUKA_X["rūpī"],
    "Lokiya": T.DUKA_X["lokiya"], "Kenaciviññeyya": T.DUKA_X["kenaciviññeyya"],
    "Sārammaṇa": "những gì có đối tượng", "Citta": "tâm", "Cetasika": "yếu tố đồng hành với tâm",
    "Cittasampayutta": "những gì gắn liền với tâm", "Cittasaṃsaṭṭha": "những gì hòa lẫn với tâm",
    "Cittasamuṭṭhāna": "những gì do tâm sinh ra", "Cittasahabhū": "những gì cùng tồn tại với tâm",
    "Cittānuparivatti": "những gì vận hành theo tâm",
    "Cittasaṃsaṭṭhasamuṭṭhāna": "những gì vừa hòa lẫn với tâm vừa do tâm sinh ra",
    "Cittasaṃsaṭṭhasamuṭṭhānasahabhū": "những gì vừa hòa lẫn với tâm vừa do tâm sinh ra vừa cùng tồn tại với tâm",
    "Cittasaṃsaṭṭhasamuṭṭhānānuparivatti":
        "những gì vừa hòa lẫn với tâm vừa do tâm sinh ra vừa vận hành theo tâm",
    "Ajjhattika": "những gì thuộc phần bên trong", "Upādā": "những gì phái sinh",
    "Upādinna": "những gì do nghiệp tạo ra",
    "Dassanenapahātabba": "những gì cần dứt bỏ bằng sự thấy chân lý",
    "Bhāvanāyapahātabba": "những gì cần dứt bỏ bằng sự tu tập",
    "Dassanenapahātabbahetuka": "những gì có gốc rễ cần dứt bỏ bằng sự thấy chân lý",
    "Bhāvanāyapahātabbahetuka": "những gì có gốc rễ cần dứt bỏ bằng sự tu tập",
    "Savitakka": "những gì có sự hướng tâm", "Savicāra": "những gì có sự duy trì tâm",
    "Sappītika": "những gì có sự hân hoan", "Pītisahagata": "những gì có sự hân hoan đi kèm",
    "Sukhasahagata": "những gì có hạnh phúc đi kèm", "Upekkhāsahagata": "những gì có sự bình thản đi kèm",
    "Kāmāvacara": "những gì thuộc cõi dục lạc", "Rūpāvacara": "những gì thuộc cõi hình sắc",
    "Arūpāvacara": "những gì thuộc cõi không hình sắc", "Pariyāpanna": "những gì nằm trong các cõi tồn tại",
    "Niyyānika": "những gì dẫn đến giải thoát", "Niyata": "những gì cố định",
    "Sauttara": "những gì còn có điều cao hơn", "Saraṇa": "những gì có xung đột",
}
for _g, _w, _obj, _cpl in (("Āsava", "ô nhiễm", "Sāsava", "Āsavaāsavasampayutta"),
                           ("Saññojana", "xiềng xích", "Saññojaniya", "Saññojanasaññojanasampayutta"),
                           ("Gantha", "nút thắt", "Ganthaniya", "Ganthaganthasampayutta"),
                           ("Kilesa", "phiền não", "Saṃkilesika", "Kilesakilesasampayutta")):
    DUKA_X[_g] = _w
    DUKA_X[_obj] = f"những gì là đối tượng của {_w}"
    DUKA_X[_g + "sampayutta"] = f"những gì gắn liền với {_w}"
    DUKA_X[_g + _obj[0].lower() + _obj[1:]] = f"những gì vừa là {_w} vừa là đối tượng của {_w}"
    DUKA_X[_cpl] = f"những gì vừa là {_w} vừa gắn liền với {_w}"
    DUKA_X[_g + "vippayutta" + _obj[0].lower() + _obj[1:]] = f"những gì {VIPP_OBJ.format(w=_w)}"
DUKA_X["Saṃkiliṭṭha"] = "những gì bị phiền não làm vẩn đục"
DUKA_X["Kilesasaṃkiliṭṭha"] = "những gì vừa là phiền não vừa bị phiền não làm vẩn đục"
GROUP_X = {"Ogha": G.DUKA_X["Ogha"], "Parāmāsa": S.GOCCHAKA_X["Parāmāsa"]}   # Xādidukāni (3-06 pattern)
PITTHI = "Bộ đôi cuối"                                                     # Piṭṭhidukaṃ (pi-1)


def heading(text):
    m = re.fullmatch(r"(?P<num>\d+(?:-\d+)?\. )(?P<t>.+)", text)             # «1-7. …», «32-49. …»: digits stay
    num, t = (m["num"], m["t"]) if m else ("", text)
    if t == "Paṭiccavārādi":
        return num + S.ADI.format(x=S.SECTION["Paṭiccavāro"])
    m = re.fullmatch(r"(?P<x>\S+?)ādidukāni", t)
    if m and m["x"] + "a" in GROUP_X:
        return num + G.ADI_DUKANI.format(x=low(S.ADI.format(x=S.DUKA_NAME.format(x=GROUP_X[m["x"] + "a"]))))
    m = re.fullmatch(r"(?P<x>\S+)dukaṃ", t)
    if m and m["x"] in DUKA_X:
        return num + S.DUKA_NAME.format(x=DUKA_X[m["x"]])
    if t == "Piṭṭhidukaṃ":
        return num + PITTHI
    return num + A.translate_heading(t)


# ================================================================ sentences
SLIPS = [
    # ^7-58-37: «nanoasaññojano» (extra «a») = nanosaññojano (cf. «nano ca saññojano» in the same line)
    ("naasaññojaniyo ceva nanoasaññojano ca", "naasaññojaniyo ceva nanosaññojano ca"),
    # ^7-58-88 / 89 / 90: full stop missing before «ekaṃ» (= «hetupaccayā. Ekaṃ.» in the same sections)
    (" hetupaccayā ekaṃ.", " hetupaccayā. Ekaṃ."),
]
FRAME_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca (?P<b>.+?) (?:dhammo|dhammā) (?:uppajjati|uppajjanti) "
                      r"(?P<c>\S+paccayā)")
PATICCA_RE = re.compile(r"(?P<a>.+?) dhammaṃ paṭicca")
PANHA_RE = re.compile(r"(?P<s>.+?) (?:dhammo|dhammā) (?P<o>.+?) dhammassa (?P<k>\S+?)paccayena paccayo")
CLOSE_RE = re.compile(r"(?P<x>\S+(?: \S+)?) niṭṭhitaṃ\.")
CLOSE = "{x} " + S.NITTHITA + "."
SINH_END = re.compile(r"\bsinh(?: khởi| ra)?$")   # coordinator rule (5-03 / 4-18): «… phái sinh, sinh khởi …»
#                                                  (harmonise 2026-11-27: «sinh ra» added, «… do tâm sinh ra, sinh khởi …»)
ONE = {"Ekaṃ.": cap(N.CASES.format(n=S.NUMW["ekaṃ"])) + "."}             # = 5-03 «Năm trường hợp.»


def fragment(f):
    f = f.strip()
    m = FRAME_RE.fullmatch(f)
    if m:
        b = cats_vi(m["b"])
        if SINH_END.search(b):                 # «… do tâm sinh ra, sinh khởi …» / «… phái sinh, sinh khởi …»
            b += N.BEFORE_VERB                 # (= 5-03 comma before the verb after «… sinh khởi»)
        return S.FRAME.format(a=cats_vi(m["a"]), b=b, c=S.parse_abl(m["c"]))
    m = PATICCA_RE.fullmatch(f)
    if m:
        return cap(S.PATICCA.format(a=cats_vi(m["a"])))
    m = PANHA_RE.fullmatch(f)
    if m:
        objs = cat_items(m["o"])
        objs = [S.join_and(objs)] if len(objs) == 2 else objs     # two members on one dhammassa «cho A và B» (= build_1-01B_vi; harmonise 2026-11-27)
        return cap(S.GIVES.format(s=cats_vi(m["s"]), x=S.COND[low(m["k"])], o=S._dat(objs)))
    raise ValueError(f"unknown fragment: {f!r}")


def render(body):
    """body without its final full stop"""
    if " – " in body:
        f, d = body.split(" – ", 1)
        m = re.fullmatch(r"(?P<d>.+?)…pe… (?P<f>\S+ dhammaṃ paṭicca .+)", d)   # «…; paṭisandhikkhaṇe…pe… A dhammaṃ …»
        dist = (A.distribution(m["d"]) + "… " + low(fragment(m["f"]))) if m else A.distribution(d)
        return fragment(f) + " – " + dist
    trail = body.endswith("…")
    frags = [x for x in re.split(r"…(?:pe…)?", body) if x.strip()]
    out = "… ".join(fragment(x) if i == 0 else low(fragment(x)) for i, x in enumerate(frags))
    return out + ("…" if trail else "")


def sentence(s):
    s = s.strip()
    if re.fullmatch(r"\(\d+\)", s):
        return s
    if s.startswith("("):
        return A.note(s)
    if low(re.match(r"[^\s,.…]+", s).group(0)) in S.COND_LOC:
        return A.translate_count_line(s)
    if s in ONE:
        return ONE[s]
    m = CLOSE_RE.fullmatch(s)
    if m:
        return CLOSE.format(x=heading(m["x"]) if m["x"] == "Piṭṭhidukaṃ" else S.translate_heading_text(m["x"]))
    note = ""
    m = re.fullmatch(r"(?P<b>.+?) \((?P<n>[^()]+)\)(?P<d>\.?)", s)
    if m and not m["n"].isdigit():
        body, note, dot = m["b"], " (" + A.note_inner(m["n"]) + ")", m["d"]
    else:
        body, dot = (s[:-1], ".") if s.endswith(".") else (s, "")
    count = ""
    m = re.fullmatch(r"(?P<b>.+…) tīṇi", body)
    if m:
        body, count = m["b"], " " + A.TINI
    m = re.fullmatch(r"(?P<b>.+…) (?P<c>hetuyā .+)", body)
    if m:
        body, count = m["b"], " " + low(A.translate_count_line(m["c"]))
    out = cap(render(body)) + count + note
    if out.endswith("…"):
        return out
    return out + dot


def body_line(t):
    for a, b in SLIPS:
        t = t.replace(a, b)
    return " ".join(sentence(x) for x in A.split_sents(t.strip()))


def translate_line(line):
    m = S.LINE_RE.match(line)
    h, t, sid = m["h"] or "", m["t"], m["id"] or ""
    if h:
        return h + heading(t) + sid
    return body_line(t) + sid


def build():
    lines = S.read_pali(CH).splitlines()
    out = [translate_line(l) if l.strip() else "" for l in lines]
    text = "\n".join(out).rstrip("\n") + "\n"
    return lines, unicodedata.normalize("NFC", re.sub(r"\n{3,}", "\n\n", text))


# ================================================================ cross-book asserts
CROSS_BOOK = sorted({(P1 + m, 1) for _, _, m in NEG_MEMBERS + HEAD_MEMBERS if m not in PI1_FROM_4_16}) + [
    ("các hiện tượng không phải là gốc rễ, có những hiện tượng có gốc rễ", 1),
    ("Trong các hiện tượng không gắn liền với ô nhiễm, có những hiện tượng là đối tượng của ô nhiễm", 1),
    (NAHETU_SAHETUKA, 1), (VIPP_OBJ.format(w="ô nhiễm"), 1), (VIPP_OBJ.format(w="xiềng xích"), 1),
    (VIPP_OBJ.format(w="nút thắt"), 1), (VIPP_OBJ.format(w="phiền não"), 1),
    ("Bộ đôi cuối", 1), ("Nhóm về dòng lũ", 1), ("Nhóm về ách", 1), ("sự si mê", 1), ("vừa là gốc rễ vừa có gốc rễ", 1),
    ("Các hiện tượng thuộc phần bên trong", 1), ("đã hoàn tất", 1), ("giống như", 6), ("Tùy thuộc vào", 2),
]


def check_cross_book():
    texts = {b: "\n".join(p.read_text(encoding="utf-8") for p in sorted(S.RAILS_DIR[b].glob("*.md")))
             for b in {b for _, b in CROSS_BOOK}}
    missing = [(s, b) for s, b in CROSS_BOOK if s not in texts[b]]
    for s, b in missing:
        print(f"CROSS-BOOK MISSING in pi-{b}: {s}")
    assert not missing, f"{len(missing)} cross-book strings not found"
    print(f"5-04 cross-book asserts: {len(CROSS_BOOK)} strings found")


def main():
    S.check_cross_book()
    A.check_cross_book()
    N.check_cross_book()
    T.check_cross_book()
    check_cross_book()
    assert not any(_drop_la(m).startswith("không phải loại") for _, _, m in NEG_MEMBERS)
    # the two readings stay apart
    assert cats_vi("nahetu") == "hiện tượng không phải loại gốc rễ"
    assert cats_vi("na nahetu") == "hiện tượng không phải loại không phải là gốc rễ"
    assert cats_vi("nahetu nasahetuko") == "hiện tượng vừa không phải là gốc rễ vừa không phải loại có gốc rễ"
    assert heading("32-43. Oghādidukāni") == G.heading("32-43. Oghādidukāni")
    # pañhā lines = family B frame «A làm điều kiện bằng điều kiện X cho B»; S._dat for separate datives
    assert S.GIVES.format(s="A", x="gốc rễ", o=S._dat(["B"])) == f"A {B1.VERB_GIVES.format(x='gốc rễ')} " \
        + B1.CHO.format(o="B")
    assert S._dat(["B", "C"]) == " cho B và cho C"
    pali, text = build()
    probs = S.check_lines(pali, text, CH)
    for p, v in zip([l for l in pali if l.strip()], [l for l in text.splitlines() if l.strip()]):
        if p.count("…pe…") + p.replace("…pe…", "").count("…") != v.count("…"):
            probs.append(f"ellipsis count differs: {v[:70]!r}")
        if "không phải loại không phải loại" in v:
            probs.append(f"doubled negation: {v[:70]!r}")
    for p in probs:
        print("PROBLEM", p)
    assert not probs, f"{len(probs)} problems"
    assert len(text.splitlines()) == len(pali), "line count differs"
    S._write(S.OUT_DIR / CH, text)
    segs = len(re.findall(r"\^[0-9A-Za-z-]+\s*$", text, flags=re.M))
    print(f"wrote {CH}: {len(text.splitlines())} lines, {segs} segments; line checks OK")


if __name__ == "__main__":
    main()
