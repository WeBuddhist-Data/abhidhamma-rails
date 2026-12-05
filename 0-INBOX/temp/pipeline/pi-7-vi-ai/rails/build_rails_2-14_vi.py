"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-14-atitarammanattika (the past-object triplet).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-13_vi (this group's count frame, shared
vocabulary and the time words atīta / anāgata / paccuppanna), both by importlib, read-only. The three members are
the ārammaṇa members; the 2-13 time words are added as members too, so they stand as modifiers in the pañhā NPs and
narratives («atītārammaṇā atītā khandhā» = «các khối có đối tượng thuộc quá khứ, thuộc quá khứ»: modifiers in Pāli
order, joined with «, » as 1-02 joins a member to another modifier).

usage: python -I -X utf8 -B build_rails_2-14_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-14_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


B13 = _load("build_rails_2-13_vi.py", "build_rails_2_13_vi")      # this group's 2-13 (read-only)
TR = B13.TR
PE = S.PE
NAME = "2-14-atitarammanattika.md"
AR_VI = {f"{k}ārammaṇ": f"có đối tượng {v}" for k, v in B13.TIME_VI.items()}      # termbase / pi-1 rails
AR_MEMBERS = [TR.Member(k, k, v) for k, v in AR_VI.items()]
MEMBERS = AR_MEMBERS[:2] + B13.MEMBERS + AR_MEMBERS[2:]        # (first and last: the ārammaṇa members, for the notes)
T0 = TR.T1                                                       # pristine 1-01 names

ACC_NEW = {   # narrative objects (accusative): the 1-01 PLEX words as objects of paccavekkhati
    "viññāṇañcāyatanaṃ": "lĩnh vực thức vô tận", "nevasaññānāsaññāyatanaṃ":
        "lĩnh vực không phải tri giác cũng không phải không tri giác",
    "iddhividhañāṇaṃ": "hiểu biết về các loại thần thông", "cetopariyañāṇaṃ": "hiểu biết bao quát tâm",
    "pubbenivāsānussatiñāṇaṃ": "hiểu biết về sự nhớ lại các đời sống trước",
    "yathākammūpagañāṇaṃ": "hiểu biết về các chúng sinh đi theo nghiệp của mình",
    "anāgataṃsañāṇaṃ": "hiểu biết về phần tương lai",
    "dibbaṃ cakkhuṃ": "thiên nhãn", "dibbaṃ sotadhātuṃ": "yếu tố thiên nhĩ",   # termbase dibbaṃ / sotadhātuṃ; 1-01
}
ANUPASSANA = {"anicc": "sự quán sát về vô thường", "dukkh": "sự quán sát về khổ đau",
              "anatt": "sự quán sát về cái không phải tự ngã"}   # termbase aniccānupassanā; the other two as siblings
PLEX_NEW = {"paṭisandhicittaṃ": ("N", "tâm kết nối tái sinh"), "paṭisandhicittassa": ("D", "tâm kết nối tái sinh")}
for _k, _v in ANUPASSANA.items():
    PLEX_NEW[f"{_k}ānupassanā"] = ("N", _v)
    PLEX_NEW[f"{_k}ānupassanāya"] = ("D", _v)
NO_RELINK = "không có sự kết nối tái sinh"
VOCAB = B13.merge(B13.SHARED, {
    "SLIPS": [
        (r"paccayo…\(tayopi", "paccayo… (tayopi", "missing space between … and the note (^7-20-30)"),
        (r"moho natthi \)", "moho natthi)", "stray space before ) dropped (^7-20-14)"),
    ],
    "ACC_OBJ": ACC_NEW,
    "PLEX": PLEX_NEW,
    "FRAG": {"diṭṭhi": "quan điểm"},
    "HEADINGS": {"Atītārammaṇattikaṃ": "Bộ ba về những gì có đối tượng thuộc quá khứ",
                 "2-6. Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro":
                     "2-6. Mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và "
                     "mục về sự gắn liền"},                                                          # 1-05's heading
    "CLOSING": {"Atītārammaṇattikaṃ niṭṭhitaṃ.": "Bộ ba về những gì có đối tượng thuộc quá khứ đã hoàn tất."},
    "CLAUSES": {
        f"cetopariyañāṇena {a}ārammaṇapaccuppannacittasamaṅgissa cittaṃ jānāti":
            f"bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm vừa có đối tượng {v} vừa thuộc hiện tại"
        for a, v in B13.TIME_VI.items()},      # (the termbase pattern of ajjhattārammaṇabahiddhācittasamaṅgissa)
    "INLINE_NOTES": {
        "(adhipatiyā paṭisandhi natthi)": TR.VOCAB["INLINE_NOTES"]["(adhipatiyā paṭisandhi natthi)"],     # 1-02
        "(purejātepi āsevanepi paṭisandhi natthi)":
            f"(trong {T0.count_place('purejāta', False)} và {T0.count_place('āsevana', False)} cũng {NO_RELINK})",
        "(vipākaṃ atītārammaṇaṃ ekaṃ khandhaṃ, tissopi pañhā paripuṇṇā. Pavattipaṭisandhi kātabbā)":
            "(một khối là quả của nghiệp, có đối tượng thuộc quá khứ, cả ba câu hỏi đều đầy đủ. Đời sống và sự kết "
            "nối tái sinh nên được làm)",
        "(anulomasahajātasadisaṃ)": f"(giống như {S.cname('sahajāta')} trong chiều thuận)",
        "(naadhipatisadisā)": f"(giống như {T0.name_of('adhipati', True)})",
        "(navipāke paṭisandhi natthi)": f"(trong {T0.count_place('vipāka', True)} {NO_RELINK})",
        "(nahetusadisā tisso pañhā, moho natthi)":
            f"(ba câu hỏi giống như {T0.name_of('hetu', True)}, không có sự si mê)",
        "(tayopi paccayā paṭiccavārasadisā)": "(cả ba điều kiện đều giống như mục về sự tùy thuộc)",
        "(sabbattha tīṇi)": "(ở mọi chỗ đều có ba)",
        "(saṃkhittaṃ, sabbattha nava)": "(đã được tóm lược, ở mọi chỗ đều có chín)",
        "(sabbattha tīṇi, saṃkhittaṃ)": "(ở mọi chỗ đều có ba, đã được tóm lược)",
    },
    "NOTES": {
        "(Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadisā.)":
            "(Mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và mục về sự "
            "gắn liền cũng giống như mục về sự tùy thuộc.)",
    },
})
REUSED = [
    ("atītārammaṇā dhammā", "các hiện tượng có đối tượng thuộc quá khứ", "1"),
]
EXTRA = [
    ("Member slots with two members (2-14 … : the ārammaṇa member and a 2-13 time word)", [
        ("atītārammaṇā atītā khandhā", "các khối có đối tượng thuộc quá khứ, thuộc quá khứ (Pāli order, «, »)"),
        ("atītārammaṇaṃ atītaṃ iddhividhañāṇaṃ paccavekkhati", "quán xét hiểu biết về các loại thần thông có đối tượng "
         "thuộc quá khứ, thuộc quá khứ"),
        ("cetopariyañāṇena atītārammaṇapaccuppannacittasamaṅgissa cittaṃ jānāti", "bằng hiểu biết bao quát tâm mà biết "
         "tâm của người có được tâm vừa có đối tượng thuộc quá khứ vừa thuộc hiện tại (the termbase pattern of "
         "ajjhattārammaṇabahiddhācittasamaṅgissa «tâm vừa có đối tượng ở nơi bản thân vừa ở bên ngoài bản thân»)"),
    ]),
    ("Termbase gaps (filled from the sibling entries, reported)", [
        ("dukkhānupassanā / anattānupassanā", "«sự quán sát về khổ đau» / «sự quán sát về cái không phải tự ngã» "
         "(termbase aniccānupassanā «sự quán sát về vô thường»; dukkhato «là khổ đau», anattato «là cái không phải tự "
         "ngã»)"),
        ("paṭisandhicittassa (D)", "as paṭisandhicittaṃ «tâm kết nối tái sinh»"),
        ("tissopi pañhā / tayopi paccayā", "«cả ba câu hỏi» / «cả ba điều kiện» (termbase sattapi «cả bảy»)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-14.md"


def add_double_members(E):
    """«A B noun» with an ārammaṇa member A and a time word B (narrative objects and pañhā NPs): «noun A, B»."""
    T = E.T
    tms = B13.MEMBERS
    base_acc = [(k, v) for k, v in T.ACC_OBJ.items() if "_" not in k and " " not in k.replace("dibbaṃ ", "")
                and not any(k.startswith(m.tok) for m in E.members)]
    for ar in AR_MEMBERS:
        for tm in tms:
            for k, v in base_acc:
                for e in ("aṃ", "e"):
                    T.ACC_OBJ.setdefault(f"{ar.tok}{e} {tm.tok}{e} {k}", f"{v} {ar.vi}, {tm.vi}")


def make_engine():
    E = B13.make_engine("2-14", MEMBERS, VOCAB)
    add_double_members(E)
    B13.category_first(E)
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-14", NOTES_MD,
          lambda e: TR.generic_notes(e, NAME, "2-14-atitarammanattika", VOCAB, EXTRA, REUSED), REUSED)


if __name__ == "__main__":
    main()
