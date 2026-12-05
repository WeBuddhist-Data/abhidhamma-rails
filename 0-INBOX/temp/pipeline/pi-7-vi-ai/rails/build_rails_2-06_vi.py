"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-06-sekkhattika (the trainee triplet).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-01_vi (the group's shared vocabulary and
frames: install_shared, group_vocab), both importlib, read-only. This file gives the three members and the chapter's
new strings.

usage: python -I -X utf8 -B build_rails_2-06_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-06_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402,F401  (read-only import; writes nothing)


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


W = _load("build_rails_2-01_vi.py", "build_rails_2_01_vi")       # the group's first chapter (read-only)
TR = W.TR                                                         # build_rails_1-02_vi (triplet-slot setter)
NAME = "2-06-sekkhattika.md"
SEKKHA = "thuộc về người còn đang tu học"
ASEKKHA = "thuộc về người đã hoàn tất tu học"
NEVA = "không thuộc về người còn đang tu học cũng không thuộc về người đã hoàn tất tu học"
MEMBERS = [
    TR.Member("sekkha", "sekkh", SEKKHA),
    TR.Member("asekkha", "asekkh", ASEKKHA),
    TR.Member("neva", "nevasekkhanāsekkh", NEVA),
]
SMEM = f"hiện tượng {SEKKHA}"


def MUL_M(vi):              # noqa: N802   «trong chuỗi khởi đầu bằng hiện tượng X»
    return f"trong chuỗi khởi đầu bằng hiện tượng {vi}"


VOCAB = W.group_vocab({
    "SLIPS": [
        (r"\bmaggapaccaya…", "maggapaccayā…", "slip maggapaccaya… = maggapaccayā… (^7-12-5)"),
        (r"\baññamaññapaccaya…", "aññamaññapaccayā…", "slip aññamaññapaccaya… = aññamaññapaccayā… (^7-12-2x)"),
        (r"upanissayapaccayena paccaya –", "upanissayapaccayena paccayo –", "slip paccaya = paccayo (^7-12-53)"),
        (r"pahīne kilese paccavekkhanti vikkhambhite", "pahīne kilese paccavekkhanti, vikkhambhite",
         "missing comma between two clauses supplied, as meant (^7-12-4x)"),
    ],
    "PLEX": {"sekkhā phalasamāpattiyā": ("N", f"thành tựu thiền thuộc thành quả {SEKKHA}"),    # = ^7-12-54's
             "sekkhāya phalasamāpattiyā": ("D", f"thành tựu thiền thuộc thành quả {SEKKHA}")},  # review M11
    # «sekkhā phalasamāpatti» (nominative): the slip phalasamāpattiyā read as meant
    "HEADINGS": {"Sekkhattikaṃ": "Bộ ba về những gì thuộc về người còn đang tu học"},
    "CLOSING": {"Sekkhattikaṃ niṭṭhitaṃ.": "Bộ ba về những gì thuộc về người còn đang tu học đã hoàn tất."},
    "NOTES": {},
    "INLINE_NOTES": {
        "(dve kātabbā)": "(hai mục nên được làm)",
        "(sekkhasadisaṃ)": f"(giống như {SMEM})", "(sekkhasadisā)": f"(giống như {SMEM})",
        "(sabbe mahābhūtā kātabbā)": "(tất cả các yếu tố cơ bản nên được làm)",
        "(paripuṇṇaṃ, paṭisandhi natthi )": "(đầy đủ, không có sự kết nối tái sinh)",
        "(sekkhamūlake tīṇi)": f"({MUL_M(SEKKHA)} có ba)", "(sekkhamūlake tīṇi )": f"({MUL_M(SEKKHA)} có ba)",
        "(asekkhamūlake tīṇi)": f"({MUL_M(ASEKKHA)} có ba)",
        "(nevasekkhanāsekkhamūlake tīṇi)": f"({MUL_M(NEVA)} có ba)",
        "(sekkhaghaṭanesu tīṇi)": f"(trong các kết hợp với {SMEM} có ba)",
        "(paripuṇṇaṃ, ekaṃ)": "(đầy đủ, có một)",
        "(anantarasadisaṃ, aṭṭha pañhā)": f"(giống như {S.cname('anantara')}, tám câu hỏi)",
        "(paṭiccavāre aññamaññasadisaṃ, tīṇi.)":
            f"(giống như {S.cname('aññamañña')} trong mục về sự tùy thuộc, có ba.)",
        "(dve pañhā kātabbā, sekkhasadisā)": f"(hai câu hỏi nên được làm, giống như {SMEM})",
        "(tīṇi, paripuṇṇaṃ)": "(có ba, đầy đủ)",
        "(paripuṇṇaṃ, paṭisandhipi mahābhūtāpi sabbe)":
            "(đầy đủ, cả sự kết nối tái sinh, cả các yếu tố cơ bản, tất cả)",
        "(ekaṃ, paripuṇṇaṃ, sekkhañca, nevasekkhanāsekkhañca, ghaṭanā paripuṇṇā, dvepi kātabbā.)":
            f"(có một, đầy đủ, {SMEM} và hiện tượng {NEVA}, các kết hợp đầy đủ, cả hai cũng nên được làm.)",
        "(Nava)": "(Chín)",
        "(paṭiccavāre sahajātasadisaṃ, nava pañhā)":
            f"(giống như {S.cname('sahajāta')} trong mục về sự tùy thuộc, chín câu hỏi)",
        "(Nissayapaccaye kusalattike nissayapaccayasadisaṃ, terasa pañhā)":
            f"(Trong {S.cname('nissaya')}, giống như {S.cname('nissaya')} trong bộ ba về thiện, mười ba câu hỏi)",
    },
})
REUSED = [
    ("sekkhā dhammā", SEKKHA, "1"),
    ("asekkhā dhammā", ASEKKHA, "1"),
    ("nevasekkhanāsekkhā", NEVA, "1"),
]
EXTRA = [
    ("Chapter frames (2-01's group frames, first used here)", [
        ("Sekkhaṃ dhammaṃ paṭicca nevasekkhanāsekkho {nevasekhānāsekho (sī.), nevasekkhānāsekkho (syā. ka.)} dhammo …",
         "«… mà hiện tượng không thuộc về … [dị bản (Sī.): nevasekhānāsekho; (Syā., Ka.): nevasekkhānāsekkho] sinh "
         "khởi …» (a variant after a member in a head: after its Vietnamese, one bracket)"),
        ("… naadhipatipaccayā (paripuṇṇaṃ) asaññasattānaṃ…pe… (explanation after a note, no dash)",
         "«… không do điều kiện chủ đạo (đầy đủ) ở chúng sinh Vô Tưởng…»"),
    ]),
    ("Suspected slips (rendered as meant)", [
        ("Sekkhā phalasamāpattiyā kāyikassa sukhassa upanissayapaccayena paccayo (^7-12-53)", "the subject in the "
         "dative; its twin ^7-12-54 has sekkhā phalasamāpatti: rendered as that subject"),
        ("maggapaccaya… / aññamaññapaccaya… / paccaya –", "the final -ā / -o missing, supplied"),
    ]),
    ("Termbase notes (reported)", [
        ("{nevasekhānāsekho …} variants", "written «dị bản» by the sample's rule (pi-1 rails write the matika's "
         "nevasekkhānāsekkhā as «khác chính tả»)"),
        ("sekkhā (member, nom. pl.) / sekkhā (persons, SUBJ_N)", "the member after a noun; «những người còn đang tu học» "
         "only as the subject of a narrative"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-06.md"


def make_engine():
    E = W.install_shared(TR.Triplet("2-06", MEMBERS, VOCAB))
    T = E.T
    # ^7-12-1x: a cut accusative member with a long note before the next condition and its explanation (explicit)
    s = ("Nevasekkhanāsekkhaṃ dhammaṃ paṭicca nevasekkhanāsekkho dhammo uppajjati naāsevanapaccayā… "
         "nevasekkhanāsekkhaṃ (ekaṃ, paripuṇṇaṃ, sekkhañca, nevasekkhanāsekkhañca, ghaṭanā paripuṇṇā, dvepi kātabbā. "
         "Nava) nakammapaccayā – sekkhe khandhe paṭicca sekkhā cetanā.")
    note = "(ekaṃ, paripuṇṇaṃ, sekkhañca, nevasekkhanāsekkhañca, ghaṭanā paripuṇṇā, dvepi kātabbā. Nava)"
    T.EXACT[T.norm_pali(s)] = (
        f"{T.flow('Nevasekkhanāsekkhaṃ dhammaṃ paṭicca nevasekkhanāsekkho dhammo uppajjati naāsevanapaccayā…')} "
        f"{E.cat('neva')} {E.note_vi(note)} {T.abl_vi('kamma', True)} – "
        f"{T.tr_expl('sekkhe khandhe paṭicca sekkhā cetanā.')}")
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-06", NOTES_MD, lambda e: TR.generic_notes(e, NAME, "2-06-sekkhattika", VOCAB, EXTRA, REUSED),
          REUSED)


if __name__ == "__main__":
    main()
