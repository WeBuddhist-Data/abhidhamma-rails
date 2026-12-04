"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-03-dassanenapahatabbattika (abandoned by seeing / development).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-01_vi (the group's shared vocabulary and
frames: install_shared, group_vocab), both importlib, read-only. This file gives the three members and the chapter's
new strings; 2-04 imports it.

usage: python -I -X utf8 -B build_rails_2-03_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-03_vi.py --show a b (debug)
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
NAME = "2-03-dassanenapahatabbattika.md"
DASSANA = "cần dứt bỏ bằng sự thấy chân lý"
BHAVANA = "cần dứt bỏ bằng sự tu tập"
NEVA = "không cần dứt bỏ bằng sự thấy chân lý cũng không cần dứt bỏ bằng sự tu tập"
MEMBERS = [
    TR.Member("dassana", "dassanena pahātabb", DASSANA),
    TR.Member("bhavana", "bhāvanāya pahātabb", BHAVANA),
    TR.Member("neva", "nevadassanena nabhāvanāya pahātabb", NEVA),
]
CHANDA = "sự tham đắm do ý muốn"         # chandarāgo (pi-2, pi-5 rails)
VOCAB = W.group_vocab({
    "SLIPS": [
        (r"utusamuṭṭhāna…", "utusamuṭṭhānaṃ…", "slip utusamuṭṭhāna… = utusamuṭṭhānaṃ… (^7-9-26)"),
        (r"rāgassa\.\. dosassa", "rāgassa… dosassa", "slip «..» = «…pe…» (^7-9-8x)"),
        (r"kāyikaṃ… sukhaṃ…", "kāyikaṃ sukhaṃ…", "a stray «…» inside kāyikaṃ sukhaṃ dropped, as meant (^7-9-8x)"),
    ],
    "FRAG": {"nevadassanena nabhāvanāya": NEVA},
    "CUT_MEMBER": {"nevadassanena nabhāvanāya": "neva", "nevadassanena": "neva", "bhāvanāya": "bhavana",
                   "dassanena": "dassana"},
    "PLEX": {"sakabhaṇḍe chandarāgo": ("N", f"{CHANDA} đối với tài sản của mình"),
             "parabhaṇḍe chandarāgassa": ("D", f"{CHANDA} đối với tài sản của người khác"),
             "sakapariggahe chandarāgo": ("N", f"{CHANDA} đối với những gì mình chiếm hữu"),
             "parapariggahe chandarāgassa": ("D", f"{CHANDA} đối với những gì người khác chiếm hữu")},
    "HEADINGS": {"Dassanenapahātabbattikaṃ": "Bộ ba về những gì cần dứt bỏ bằng sự thấy chân lý"},
    "CLOSING": {"Dassanenapahātabbattikaṃ niṭṭhitaṃ.":
                "Bộ ba về những gì cần dứt bỏ bằng sự thấy chân lý đã hoàn tất."},
    "NOTES": {
        "(Nissayavāro paccayasadiso kātabbo.)":
            "(Mục về sự nương tựa nên được làm giống như mục về sự làm điều kiện.)",
    },
    "INLINE_NOTES": {
        "(vipākapaṭisandhi natthi)": "(không có sự kết nối tái sinh là quả của nghiệp)",
        "(paripuṇṇaṃ. Ajjhattikā ca asaññasattānañca mahābhūtā)":
            "(đầy đủ. Các yếu tố cơ bản thuộc phần bên trong và ở chúng sinh Vô Tưởng)",
        "(paripuṇṇaṃ, ajjhattikā mahābhūtā ca āhārasamuṭṭhānañca)":
            "(đầy đủ, các yếu tố cơ bản thuộc phần bên trong và những gì do dưỡng chất sinh ra)",
        "(kusalattike vippayuttapaccayasadisaṃ)": f"(giống như {S.cname('vippayutta')} trong bộ ba về thiện)",
        "(imāni padāni anumajjantena anulomaṃ gaṇetabbaṃ)":
            "(nên đếm chiều thuận bằng cách rà soát lần lượt các thuật ngữ này)",
        "(naadhipatipaccayasadisaṃ, paṭisandhi natthi)":
            f"(giống như {W.NAME_NEG('adhipati')}, không có sự kết nối tái sinh)",
        "(paṭisandhi natthi, vipākañca)": "(không có sự kết nối tái sinh và quả của nghiệp)",
        "(sabbāni padāni vitthāretabbāni tīṇi, tīṇi)": "(tất cả các thuật ngữ nên được trình bày chi tiết, ba, ba)",
        "(sampayuttavāro saṃsaṭṭhavārasadiso)": "(mục về sự gắn liền giống như mục về sự hòa lẫn)",
        "(idampi dassanena sadisaṃ)": f"(điều này cũng giống như hiện tượng {DASSANA})",
        "(dassanena sadisaṃ kātabbaṃ)": f"(nên được làm giống như hiện tượng {DASSANA})",
    },
})
REUSED = [
    ("chandarāgo", CHANDA, "2"),
    ("dassanena pahātabbā dhammā", DASSANA, "1"),
    ("bhāvanāya pahātabbā dhammā", BHAVANA, "1"),
    ("neva dassanena na bhāvanāya pahātabbā dhammā", NEVA, "1"),
]
EXTRA = [
    ("Chapter frames (2-01's group frames, first used here)", [
        ("X dhammaṃ paṭicca nevadassanena nabhāvanāya…pe… nonatthipaccayā… (the arising member cut)",
         "«Tùy thuộc vào hiện tượng X mà hiện tượng không cần dứt bỏ bằng sự thấy chân lý cũng không cần dứt bỏ bằng "
         "sự tu tập… không do điều kiện vắng mặt…» (CUT_MEMBER; the cut member completed, as meant)"),
        ("… navipākapaccayā… – nevadassanena nabhāvanāya…pe… (explanation cut)", "«… – không cần dứt bỏ bằng sự thấy "
         "chân lý cũng không cần dứt bỏ bằng sự tu tập…»"),
        ("bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… ekaṃ mahābhūtaṃ…pe… (no verb)", "«thuộc phần bên ngoài… do dưỡng "
         "chất sinh ra… do thời tiết sinh ra… một yếu tố cơ bản…» (only where 1-01's merge would put «……»)"),
        ("ahetukaṃ X…pe… / … asaññasattānaṃ ekaṃ…pe…", "«không có gốc rễ, X…» / «… ở chúng sinh Vô Tưởng, một…»"),
        ("ariyā X pahīne kilese paccavekkhanti", "«các bậc thánh quán xét các phiền não X đã được dứt bỏ»"),
        ("… pacchimānaṃ pacchimānaṃ…pe… (cut before its noun)", "«cho những gì sau, sau nữa…»"),
        ("Sakabhaṇḍe chandarāgo parabhaṇḍe chandarāgassa …", "«Sự tham đắm do ý muốn đối với tài sản của mình … cho "
         "sự tham đắm do ý muốn đối với tài sản của người khác» (chandarāga as pi-2 / pi-5 rails)"),
    ]),
    ("Termbase notes (reported)", [
        ("nevadassanena nabhāvanāya pahātabba (member)", "«không cần dứt bỏ bằng sự thấy chân lý cũng không cần dứt bỏ "
         "bằng sự tu tập» (pi-1 rails, termbase Nevadassanenanabhāvanāyapahātabbapadaṃ); the termbase row nabhāvanāya "
         "«không phải loại … sự tu tập» is the negative chapters' form: every adherence miss on nabhāvanāya here is "
         "this member"),
        ("(idampi dassanena sadisaṃ) / (dassanena sadisaṃ kātabbaṃ)", "dassanena read as the member «hiện tượng cần "
         "dứt bỏ bằng sự thấy chân lý» (the noun is not written)"),
        ("Naadhipatipaccayādi / Navipākapaccayādi (headings)", "1-01's «Phần không do điều kiện … và các phần khác»"),
    ]),
    ("Suspected slips (rendered as meant)", [
        ("^7-9-91: (saṃkhittaṃ) kabaḷīkāro… satta pañhā… indriyapaccayena paccayo… …", "a pañhā head cut into a list; "
         "explicit table, Pāli order"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-03.md"


def pali_line(bid):
    """The Pāli line that ends with block ID bid (without the ID)."""
    for ln in (S.PALI_DIR / NAME).read_text(encoding="utf-8").splitlines():
        if ln.endswith(" " + bid):
            return ln[:-len(bid) - 1]
    raise KeyError(bid)


def make_engine():
    E = W.install_shared(TR.Triplet("2-03", MEMBERS, VOCAB))
    T = E.T
    # ^7-9-91: a pañhā head cut into a list of conditions and counts (explicit table)
    T.EXACT[T.norm_pali(pali_line("^7-9-91"))] = (
        f"{E.panha_frame(['dassana'], 'āhāra', ['dassana'])} {T.INLINE_NOTES['(saṃkhittaṃ)']} thức ăn{S.PE} có bảy "
        f"câu hỏi{S.PE} làm điều kiện {S.instr('indriya')}{S.PE} năng lực mắt và{S.PE} năng lực sống thuộc vật chất "
        f"và{S.PE} có bảy câu hỏi làm điều kiện {S.instr('jhāna')}{S.PE} làm điều kiện {S.instr('magga')}{S.PE} làm "
        f"điều kiện {S.instr('sampayutta')}.")
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-03", NOTES_MD,
          lambda e: TR.generic_notes(e, NAME, "2-03-dassanenapahatabbattika", VOCAB, EXTRA, REUSED), REUSED)


if __name__ == "__main__":
    main()
