"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-13-anulomapaccaniya-tikatika (the anulomapaccanīya triplet x triplet
categories: «Kusalaṃ sukhāya vedanāya sampayuttaṃ dhammaṃ paṭicca nakusalo nasukhāya vedanāya sampayutto dhammo …»).

Built on build_rails_5-09_vi (the anulomapaccanīya setter; importlib, read-only): the positive combined categories are
5-01's join of two finished triplet members, the negated ones 5-03's neg_both, byte-identical with 5-07's (asserted);
headings 5-07's tikatika_title.

usage: python -I -X utf8 -B build_rails_5-13_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-13_vi.py --brief a b w (debug)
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


A9 = _load("build_rails_5-09_vi.py", "build_rails_5_09_vi__a13")      # anulomapaccanīya setter (read-only)
N7 = _load("build_rails_5-07_vi.py", "build_rails_5_07_vi__a13")      # paccanīya tikatika (read-only): titles, members
N4, N3, P, D = A9.N4, A9.N3, A9.P, A9.D
NAME = "5-13-anulomapaccaniya-tikatika.md"
PK = A9.POS_BY_KEY

# =================================================================================================================
# Combined categories (triplet x triplet)
# =================================================================================================================
ALL_T = [t.key for t in N3.TRIPLETS]
PAIRS = ([("kusala", k) for k in ALL_T if k != "kusala"] + [(k, "kusala") for k in ALL_T if k != "kusala"]
         + [("sanidassana", k) for k in ALL_T if k not in ("sanidassana", "kusala")])
POSITIVES, NEGATIVES = [], []
for _a, _b in PAIRS:
    POSITIVES += A9.combos(A9.POS_TRIPLETS[_a], A9.POS_TRIPLETS[_b])
    NEGATIVES += A9.combos(N3.NEG_TRIPLETS[_a], N3.NEG_TRIPLETS[_b], neg=True)
_NAK = N3.NEG_BY_KEY["nakusala_akusala"]
_NANS = next(mb for mb in N3.NEG_TRIPLETS["sanidassana"] if mb.tm.key == "ans")
_NEVA = next(mb for mb in A9.POS_TRIPLETS["vipaka"] if mb.tm.forms("o")[0].startswith("neva"))
NEGATIVES += [
    # «naakusalo nevavipākanavipākadhammadhammo ca» (^7-67-11): the second word positive, as written
    N3.neg_both(_NAK, _NEVA),
    # «kusalo naanidassanasappaṭigho dhammo» (^7-67-34): the first word positive, as written
    N3.neg_both(PK["pkusala_kusala"], _NANS),
]
A9.check_surfaces(POSITIVES)
A9.check_surfaces(NEGATIVES)
_N7 = {f: mb.vi for mb in N7.MEMBERS for fs in mb.pforms.values() for f in map(low, fs)}     # = 5-07, byte for byte
for _mb in NEGATIVES:
    for _fs in _mb.pforms.values():
        for _f in _fs:
            assert _N7.get(low(_f), _mb.vi) == _mb.vi, (_f, _mb.vi, _N7[low(_f)])

# =================================================================================================================
# Headings
# =================================================================================================================
_T = {k: N3.BY_KEY[k].vi_title for k in ALL_T}
TITLES = {
    # termbase ajjhattattikadvayaṃ «cặp bộ ba về những gì ở nơi bản thân»
    "1-19-20. Kusalattika-ajjhattattikadvayaṃ": f"1-19-20. {cap(_T['kusala'])} với cặp {_T['ajjhatta']}",
    "22-6-20. Sanidassanattika-vitakkattikādi":
        f"22-6-20. {N7.D.title_join(cap(_T['sanidassana']), _T['vitakka'])} và các mục khác",
    "Akusalapadaṃ": S.PADA["Akusalapadaṃ"], "Abyākatapadaṃ": S.PADA["Abyākatapadaṃ"],
}

# =================================================================================================================
# Notes and short lines
# =================================================================================================================
_KU, _AKU, _AB = (m.vi for m in N3.BY_KEY["kusala"].members)
TERM = "thuật ngữ"
_DU, _ADU = PK["pvedana_dukkha"].vi, A9.POS_TRIPLETS["vedana"][2].vi
_UP = {mb.tm.key: mb.vi for mb in A9.POS_TRIPLETS["uppanna"]}
_AT = [mb.vi for mb in A9.POS_TRIPLETS["atita"]]
_ANU = next(mb.vi for mb in A9.POS_TRIPLETS["upadinna"] if mb.tm.forms("o")[0] == "anupādinnupādāniyo")
NOTES_5_13 = {
    "(Kusale pañca, akusale pañca, abyākate tīṇi.)":                # termbase abyākate; 4-13 «ở thuật ngữ …»
        f"(Ở {TERM} {_KU} có năm, ở {TERM} {_AKU} có năm, ở {TERM} {_AB} có ba.)",
    "(Dve mūlāni.)": "(Hai chuỗi khởi đầu.)",                          # 1-01 «ba chuỗi khởi đầu này»
    # termbase atītasadisaṃ «giống như thuật ngữ thuộc quá khứ» (5-11)
    "(Uppādī anuppannasadisaṃ.)": f"({cap(TERM)} {_UP['uppadi']} giống như {TERM} {_UP['anuppanna']}.)",
    "(Anāgataṃ atītasadisaṃ.)": f"({cap(TERM)} {_AT[1]} giống như {TERM} {_AT[0]}.)",
    "(Ekavīsati pañhā.)": "(Hai mươi mốt câu hỏi.)",
    "(Vedanāttikasadisaṃ.)": f"(Giống như {_T['vedana']}.)",
    "(Tīṇi veditakaṃ kātabbaṃ.)": "(Cả ba nên được làm cho rõ.)",
    "(Dukkhāya vedanāya sampayuttaabyākatamūlaṃ adukkhamasukhāya vedanāya sampayuttaabyākatamūlampi kātabbaṃ.)":
        f"(Chuỗi khởi đầu bằng {TERM} {_DU}, {_AB} và chuỗi khởi đầu bằng {TERM} {_ADU}, {_AB} cũng nên được làm.)",
}
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"\btīṇi hetuyā cha\b", "tīṇi, hetuyā cha", "missing punctuation «… tīṇi hetuyā cha» (^7-67-40), read as meant"),
        (r"\btīṇi\.\s*…\s*Hetuyā cha\b", "tīṇi… hetuyā cha", "«tīṇi. …Hetuyā cha» (^7-67-14) written as «tīṇi… hetuyā cha» "
         "(^7-67-16): never «.…»"),
    ],
    "INLINE_NOTES": dict(NOTES_5_13),
    "NOTES": {},
}
LINES = {
    "Akusale tīṇi. Abyākataṃ anupādinnupādāniye tīṇiyeva…pe….":
        lambda E, ctx: f"Ở {TERM} {_AKU} có ba. {cap(TERM)} {_AB} ở {TERM} {_ANU} chỉ có ba…",
}
POSITIVES = A9.used(POSITIVES, NAME, VOCAB["SLIPS"])
NEGATIVES = A9.used(NEGATIVES, NAME, VOCAB["SLIPS"])
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-13.md"
EXTRA = [
    ("Frames (5-09's engine) and hand-set lines (LINES)", [
        ("Kusalaṃ sukhāya vedanāya sampayuttaṃ dhammaṃ paṭicca nakusalo nasukhāya vedanāya sampayutto dhammo", "«Tùy thuộc "
         "vào hiện tượng thiện, gắn liền với cảm giác dễ chịu mà hiện tượng không phải loại thiện, không phải loại gắn "
         "liền với cảm giác dễ chịu …» (5-01's join; 5-07's negated categories, asserted)"),
        ("Akusale tīṇi. Abyākataṃ anupādinnupādāniye tīṇiyeva…pe…. (^7-67-13)", f"«Ở {TERM} {_AKU} có ba. {cap(TERM)} {_AB} "
         f"ở {TERM} {_ANU} chỉ có ba…» (4-13 «ở thuật ngữ …»)"),
        ("Kusalattika-ajjhattattikadvayaṃ / vitakkattikādi (headings)", "termbase «cặp bộ ba về …» / «… và các mục khác»"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("(Tīṇi veditakaṃ kātabbaṃ.) (^7-67-33)", "veditakaṃ: no termbase entry; read as «to be made known»: «Cả ba nên được "
         "làm cho rõ.» (review r12)"),
        ("naakusalo nevavipākanavipākadhammadhammo ca (^7-67-11)", "the second word without «na»: «…, không phải là quả của "
         "nghiệp cũng không có khả năng sinh ra quả» as written"),
        ("kusalo naanidassanasappaṭigho dhammo (^7-67-34)", "the first word without «na» (expected nakusalo): «thiện, không "
         "phải loại …» as written"),
        ("naajjhattassa nakusalassa / nabahiddhā nakusalassa (^7-67-31)", "the pair's words in the other order in the dative: "
         "as written"),
        ("Sukhāya vedanāya sampayuttaṃ akusalaṃ … nakusalo (^7-67-37); Anidassanaappaṭighaṃ akusalaṃ … nasanidassanasappaṭigho "
         "nakusalo (^7-67-44)", "«nakusalo» where «naakusalo» is expected: as written"),
        ("… hetupaccayā… tīṇi hetuyā cha. (^7-67-40); … hetupaccayā (saṃkhittaṃ.) Hetuyā cha (^7-67-44)", "a missing comma "
         "supplied in the first; the second as written"),
    ]),
]


def make_engine():
    E = A9.AnulomaPaccaniya("5-13", POSITIVES, NEGATIVES, VOCAB, name=NAME,
                            titles={**TITLES, **N7.chapter_titles(NAME)}, lines=LINES)
    A9.check_titles(E, NAME)
    return E


def notes_md(E):
    return A9.ap_notes(E, NAME, "5-13-anulomapaccaniya-tikatika", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-13", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
