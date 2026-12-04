"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-11-anulomapaccaniya-dukatika (the anulomapaccanīya pair x triplet
categories: «Hetuṃ kusalaṃ dhammaṃ paṭicca nahetu nakusalo dhammo …»).

Built on build_rails_5-09_vi (the anulomapaccanīya setter; importlib, read-only): the positive combined categories are
4-02's join of the finished pair member and the finished triplet member («hiện tượng là gốc rễ, thiện»), the negated ones
5-03's neg_both, byte-identical with 5-05's (asserted); headings 5-05's dukatika_title. Exposed: POSITIVES, NEGATIVES,
chapter_titles, ABY_MULA notes.

usage: python -I -X utf8 -B build_rails_5-11_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-11_vi.py --brief a b w (debug)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

cap, low = S.cap, S.low


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


A9 = _load("build_rails_5-09_vi.py", "build_rails_5_09_vi__a11")      # anulomapaccanīya setter (read-only)
N5 = _load("build_rails_5-05_vi.py", "build_rails_5_05_vi__a11")      # paccanīya dukatika (read-only): titles, members
N4, N3, P, D, D5 = A9.N4, A9.N3, A9.P, A9.D, A9.D5
NAME = "5-11-anulomapaccaniya-dukatika.md"

# =================================================================================================================
# Combined categories (pair x triplet)
# =================================================================================================================
KUS = ["kusala"]
ALL_T = [t.key for t in N3.TRIPLETS]
FULL = ("Hetudukaṃ", "Saraṇadukaṃ")                                   # these two pairs with every triplet


def pos_pairs(title):
    return [A9.pair_pos(title, "a"), A9.pair_pos(title, "b")]


def neg_pairs(title):
    ms = list(N4.NEG_PAIRS.get(title, []))                            # (a pair 5-04 does not write has none)
    if title == "Hetusahetukadukaṃ":                                  # 5-05's «naahetuko ceva nana ca hetu»
        ms.append(N3.neg_ceva_noca("hetusahetuka_n", N4.neg_of("Sahetukadukaṃ", "b"), P.HETU, P.NAHETU.vi,
                                   noca="nana ca"))
    return ms


def build_members():
    pos, neg = [], []
    for t in N4.POS:
        for tk in (ALL_T if t in FULL else KUS):
            pos += A9.combos(pos_pairs(t), A9.POS_TRIPLETS[tk])
            neg += A9.combos(neg_pairs(t), N3.NEG_TRIPLETS[tk], neg=True)
    return pos, neg


POSITIVES, NEGATIVES = build_members()
# «nasappītiko akusalo dhammo» (^7-65-68): the triplet word positive, as written
_AK = A9.POS_BY_KEY["pkusala_akusala"]
NEGATIVES.append(N3.neg_both(N4.neg_of("Sappītikadukaṃ", "a"), _AK))
A9.check_surfaces(POSITIVES)
A9.check_surfaces(NEGATIVES)
_N5 = {f: mb.vi for mb in N5.MEMBERS for fs in mb.pforms.values() for f in map(low, fs)}     # = 5-05, byte for byte
for _mb in NEGATIVES:
    for _fs in _mb.pforms.values():
        for _f in _fs:
            assert _N5.get(low(_f), _mb.vi) == _mb.vi, (_f, _mb.vi, _N5[low(_f)])

# =================================================================================================================
# Headings
# =================================================================================================================
_ADI = " và các mục khác"
PAIR_FRAG = dict(N5.PAIR_FRAG)
for _t, _b in (("hetusahetuk", "hetusahetukaduka"), ("sappaccay", "sappaccayaduka"), ("sanidassan", "sanidassanaduka"),
               ("āsavasāsav", "āsavasāsavaduka"), ("saññojan", "saññojanaduka")):
    PAIR_FRAG[_t + "ādidukāni"] = PAIR_FRAG[_b] + _ADI          # termbase sahetukādidukāni «bộ đôi về … và các mục khác»
PAIR_FRAG["dvigocchakāni"] = "hai nhóm"                          # dve «hai», termbase gocchaka «nhóm» (5-05 «sáu nhóm»)


def title_of(text):
    m = N5.DUKATIKA_TITLE_RE.fullmatch(text)
    if not m or low(m.group(2)) not in PAIR_FRAG or low(m.group(3)) not in N5.TRIP_FRAG:
        return None
    return f"{m.group(1)} " + D.title_join(cap(PAIR_FRAG[low(m.group(2))]), N5.TRIP_FRAG[low(m.group(3))])


def chapter_titles(name, fn):
    tt = {}
    for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
        if ln.startswith("#"):
            t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
            v = fn(t)
            if v:
                tt[t] = v
    return tt


# =================================================================================================================
# Notes
# =================================================================================================================
_V = S.VARA
_AB = N3.BY_KEY["kusala"].members[2].vi                              # «không xác định về mặt đạo đức»
_KU, _AKU = N3.BY_KEY["kusala"].members[0].vi, N3.BY_KEY["kusala"].members[1].vi
MULA = f"chuỗi khởi đầu bằng thuật ngữ {_AB}"                          # termbase Abyākatamūlaṃ / Abyākatamūle
PV = "theo sự làm điều kiện"                                         # termbase paccayavasena
_T = {k: v for k, v in N4.PAIR_TITLES.items()}
NOTES_5_11 = {
    # «X natthi» «không có …» (5-05 «(sabbattha nava, vipākaṃ natthi)»); termbase ārammaṇaṃ «điều kiện đối tượng»
    "(cittasamuṭṭhānameva, ārammaṇaṃ natthi)":
        f"(chỉ có những gì do tâm sinh ra, không có {S.cname('ārammaṇa')})",
    "(Sahajātavārampi… nissayavārampi paṭiccavārasadisaṃ.)":
        f"({_V['Sahajātavāro']}… {low(_V['Nissayavāro'])} cũng giống như {D._PAT}.)",
    "(Nissayavārampi… pañhāvārampi vitthāretabbaṃ.)":
        f"({_V['Nissayavāro']}… {low(_V['Pañhāvāro'])} cũng nên được trình bày chi tiết.)",
    # etena upāyena «theo phương pháp này» (1-01, 5-05), termbase kātabbā «nên được làm», pañhā «câu hỏi»
    "(Etena upāyena nava pañhā kātabbā.)": "(Theo phương pháp này, chín câu hỏi nên được làm.)",
    "(Nava pañhā kātabbā.)": "(Chín câu hỏi nên được làm.)",
    "(Nava pañhā.)": "(Chín câu hỏi.)",
    "(Saṃkhittaṃ, hetuhetusampayuttadukaṃ hetusahetukadukasadisaṃ.)":
        f"(Đã được tóm lược, {low(_T['Hetuhetusampayuttadukaṃ'])} giống như {low(_T['Hetusahetukadukaṃ'])}.)",
    "(Āsavaāsavasampayuttadukaṃ āsavasāsavadukasadisaṃ.)":
        f"({_T['Āsavaāsavasampayuttadukaṃ']} giống như {low(_T['Āsavasāsavadukaṃ'])}.)",
    # termbase sappaccayasadisaṃ
    "(saṃkhittaṃ sappaccayasadisaṃ)":
        f"(đã được tóm lược, giống như phần về những gì {N4.POS['Sappaccayadukaṃ'].a.vi})",
    # termbase atītasadisaṃ «giống như thuật ngữ thuộc quá khứ»
    "(Akusalaṃ kusalasadisaṃ.)": f"(Thuật ngữ {_AKU} giống như thuật ngữ {_KU}.)",
    "(Anāgato atītasadiso.)": f"(Thuật ngữ {A9.POS_BY_KEY['patita_anagata'].vi} giống như thuật ngữ "
                              f"{A9.POS_BY_KEY['patita_atita'].vi}.)",
    "(Abyākatamūlaṃ tīṇiyeva paccayavasena.)": f"({cap(MULA)} chỉ có ba {PV}.)",
    "(Abyākatamūlaṃ tīṇiyeva.)": f"({cap(MULA)} chỉ có ba.)",
    "(Abyākatamūlaṃ ekaṃyeva.)": f"({cap(MULA)} chỉ có một.)",
    "(Abyākatamūlaṃ dve.)": f"({cap(MULA)} có hai.)",
    "(Abyākatamūle dve.)": f"(Ở {MULA} có hai.)",
    "(Abyākatavāre sabbattha paccayavasena gaṇetabbaṃ.)":
        f"(Trong mục về thuật ngữ {_AB}, ở mọi chỗ nên đếm {PV}.)",
    "(Ekaṃ.)": "(Có một.)",
}
VOCAB = N3.G7.merge(D5.P09.citta_vocab(), {
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"\bceva sahetuko (?=kusalo ca)", "ceva sahetuko ca ", "missing «ca» in «Hetu ceva sahetuko kusalo ca» "
         "(^7-65-32), read as meant"),
        (r"\bceva naahetukassa (?=nakusalassa)", "ceva naahetukassa ca ", "missing «ca» in «nahetussa ceva naahetukassa "
         "nakusalassa» (^7-65-32), read as meant"),
        (r"\bceva naahetukassa naakusalassa ca(?= dhammassa)", "ceva naahetukassa ca naakusalassa", "misplaced «ca» in "
         "«nahetussa ceva naahetukassa naakusalassa ca dhammassa» (^7-65-33), read as meant"),
        (r"\bnana (?=hetussa)", "nana ca ", "missing «ca» in «naahetukassa ceva nana hetussa» (^7-65-32), read as meant"),
    ],
    "INLINE_NOTES": dict(NOTES_5_11),
    "NOTES": {},
    "EXACT": {"Abyākato ekaṃ.": f"Thuật ngữ {_AB} có một."},        # ^7-65-37 (the abyākata term's count)
})
POSITIVES = A9.used(POSITIVES, NAME, VOCAB["SLIPS"])
NEGATIVES = A9.used(NEGATIVES, NAME, VOCAB["SLIPS"])
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-11.md"
EXTRA = [
    ("Frames (5-09's engine)", [
        ("Hetuṃ kusalaṃ dhammaṃ paṭicca nahetu nakusalo dhammo", "«Tùy thuộc vào hiện tượng là gốc rễ, thiện mà hiện tượng "
         "không phải loại gốc rễ, không phải loại thiện …» (4-02's join; 5-05's negated categories, asserted)"),
        ("… paccayo… ārammaṇe nava, adhipatiyā upanissaye nava.", "«… trường hợp điều kiện đối tượng có chín, trường hợp "
         "điều kiện chủ đạo, trường hợp điều kiện nương tựa mạnh mẽ có chín.» (AnulomaPaccaniya.PANHA_COUNT)"),
        ("Abyākato ekaṃ. (^7-65-37)", f"«Thuật ngữ {_AB} có một.»"),
        ("Xādidukāni / Dvigocchakāni (headings)", "«… và các mục khác» (termbase sahetukādidukāni) / «hai nhóm» (as 5-05's "
         "«sáu nhóm»; no termbase entry)"),
    ]),
    ("Termbase gaps (reported)", [
        ("cittasamuṭṭhānameva", "no entry; «chỉ có những gì do tâm sinh ra» (termbase Cittasamuṭṭhānarūpameva «chỉ có vật "
         "chất do tâm sinh ra», cittasamuṭṭhāna «do tâm sinh ra»)"),
        ("Abyākatavāre", "no entry; «trong mục về thuật ngữ không xác định về mặt đạo đức»"),
        ("tīṇiyeva, ekaṃyeva", "«chỉ có ba», «chỉ có một» (termbase ekāyeva «chỉ một»)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("nasappītiko akusalo dhammo (^7-65-68)", "«akusalo» without «na» (expected naakusalo): «không phải loại có sự hân "
         "hoan, bất thiện» as written"),
        ("naahetukassa ceva nana ca hetussa (^7-65-32)", "5-05's «nana ca» frame"),
        ("Saraṇaṃ / Araṇaṃ anidassana… (^7-65-102); 100-21 after 100-19 (the number 100-20 absent)", "as written"),
        ("noāsavo ceva naanāsavo ca (^7-65-44)", "«no-» where the line above has «na-»: the same Vietnamese"),
    ]),
]


def make_engine():
    E = A9.AnulomaPaccaniya("5-11", POSITIVES, NEGATIVES, VOCAB, name=NAME,
                            titles={**N4.titles(), **chapter_titles(NAME, title_of)})
    A9.check_titles(E, NAME)
    return E


def notes_md(E):
    return A9.ap_notes(E, NAME, "5-11-anulomapaccaniya-dukatika", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-11", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
