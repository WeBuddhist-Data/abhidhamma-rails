"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-02-pitittika (the rapture triplet).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-01_vi (the group's shared vocabulary and
frames: install_shared, group_vocab), both importlib, read-only. This file gives the three members and the chapter's
new strings.

usage: python -I -X utf8 -B build_rails_2-02_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-02_vi.py --show a b (debug)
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
NAME = "2-02-pitittika.md"
MEMBERS = [
    TR.Member("piti", "pītisahagat", "có sự hân hoan đi kèm"),
    TR.Member("sukha", "sukhasahagat", "có hạnh phúc đi kèm"),
    TR.Member("upekkha", "upekkhāsahagat", "có sự bình thản đi kèm"),
]
KAYA_SUKHA = TR.KAYA_SUKHA            # sukhasahagataṃ kāyaviññāṇaṃ «thức qua thân có sự dễ chịu đi kèm» (1-02, termbase)
BODY_MOD = "sukhasahagataṃ¦kāyaviññāṇasahagataṃ"   # one modifier token (with body-consciousness: «có sự dễ chịu đi kèm»)
VOCAB = W.group_vocab({
    "SLIPS": [
        (r"\bsukhasahagataṃ kāyaviññāṇasahagataṃ\b", BODY_MOD,
         "sukhasahagataṃ before kāyaviññāṇasahagataṃ is bodily pleasure (termbase): one modifier token, as 1-02"),
        (r"maggā vuṭṭhahitvā phalā vuṭṭhahitvā, taṃ", "maggā vuṭṭhahitvā, phalā vuṭṭhahitvā taṃ",
         "the comma of the jhānā / maggā / phalā chain written one place late (^7-8-20), read as the chain"),
        (r"anantarapaccayena paccayo sukhasahagataṃ bhavaṅgaṃ", "anantarapaccayena paccayo. Sukhasahagataṃ bhavaṅgaṃ",
         "missing full stop between two sentences supplied, as meant (^7-8-2x)"),
        (r"pacchimānaṃ pītisahagatānañca sukhasahagatānañca āsevanapaccayena",
         "pacchimānaṃ pītisahagatānañca sukhasahagatānañca khandhānaṃ āsevanapaccayena",
         "khandhānaṃ missing after the members (its twin ^7-8-26 has it), supplied as meant (^7-8-37)"),
    ],
    "CLAUSES": {"cetopariyañāṇena pītisahagatasukhasahagatacittasamaṅgissa cittaṃ jānāti":
                "bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm có sự hân hoan đi kèm và có hạnh phúc "
                "đi kèm"},
    "NOTES": {
        "(Evaṃ anulomagaṇanā gaṇetabbā.)": "(Cách đếm theo chiều thuận nên đếm như vậy.)",
        "(Iminā kāraṇena dasa pañhā vitthāretabbā.)": "(Theo cách này, mười câu hỏi nên được trình bày chi tiết.)",
        "(Namaggapaccayā nahetupaccayasadisaṃ.)":
            f"({S.cap(W.NAME_NEG('magga'))} giống như {W.NAME_NEG('hetu')}.)",
        "(Moho natthi.)": "(Không có sự si mê.)",
        "(Navippayuttapaccayā paripuṇṇaṃ arūpapañhameva.)":
            f"({S.cap(W.NAME_NEG('vippayutta'))} đầy đủ, chỉ có câu hỏi về cõi không hình sắc.)",
        "(Anulomapaccanīyaṃ vitthārena gaṇetabbaṃ.)": "(Chiều thuận rồi nghịch nên đếm một cách chi tiết.)",
        "(Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadisā.)":
            "(Mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và mục về sự gắn "
            "liền cũng giống như mục về sự tùy thuộc.)",
        "(Iminā kāraṇena sabbesaṃ padānaṃ paccayoti dīpetabbo)":
            "(Theo cách này, nên chỉ ra điều kiện cho tất cả các thuật ngữ)",
        "(Tāniyeva ca gamanāni niyāmetabbāni.)": "(Và chính những hướng đi ấy nên được xác định.)",
        "(Pītinayaṃ passitvā kātabbaṃ)": "(Nên được làm sau khi xem xét phương pháp về sự hân hoan)",
        "(Yathā paṭiccavāre hetupaccaye evaṃ vitthāretabbā dasa pañhā.)":
            f"(Cũng như {S.cname('hetu')} trong mục về sự tùy thuộc, mười câu hỏi nên được trình bày chi tiết như "
            "vậy.)",
        "(Kusalattikaṃ anulomaṃ anumajjantena gaṇetabbaṃ.)":
            "(Nên đếm bằng cách rà soát lần lượt chiều thuận của bộ ba về thiện.)",
        "(Paccanīyaṃ anumajjantena gaṇetabbaṃ.)": "(Chiều nghịch nên đếm bằng cách rà soát lần lượt.)",
        "(Anulomapaccanīyaṃ anumajjantena gaṇetabbaṃ.)":
            "(Chiều thuận rồi nghịch nên đếm bằng cách rà soát lần lượt.)",
        "(Paccanīyānulomaṃ anumajjantena gaṇetabbaṃ.)":
            "(Chiều nghịch rồi thuận nên đếm bằng cách rà soát lần lượt.)",
    },
    "INLINE_NOTES": {
        "(paṭisandhikkhaṇe natthi)": "(không có vào khoảnh khắc kết nối tái sinh)",
        "(purejāte paṭisandhikkhaṇe natthi)":
            f"({S.cname('purejāta')} không có vào khoảnh khắc kết nối tái sinh)",
        "(āsevane vipākaṃ natthi)": f"(trong {S.loc('āsevana')} không có quả của nghiệp)",
        "(naadhipatipaṭisandhikkhaṇe paripuṇṇaṃ)":
            f"(ở {W.NAME_NEG('adhipati')}, khoảnh khắc kết nối tái sinh đầy đủ)",
        '("arūpe"ti niyāmetabbaṃ "paṭisandhikkhaṇe"ti ca)':
            "(nên được xác định là “ở cõi không hình sắc” và “khoảnh khắc kết nối tái sinh”)",
        "(paripuṇṇaṃ, paṭisandhi natthi)": "(đầy đủ, không có sự kết nối tái sinh)",
        "(paccanīyaṃ paripuṇṇaṃ kātabbaṃ)": "(chiều nghịch nên được làm đầy đủ)",
        "(sukhamūle tīṇi)": f"(trong chuỗi khởi đầu bằng hiện tượng {MEMBERS[1].vi} có ba)",
        "(paṭiccasadisaṃ sahajāte dasa pañhā)":
            f"(giống như mục về sự tùy thuộc, {S.loc('sahajāta')} có mười câu hỏi)",
        "(dasa pañhā kātabbā)": "(mười câu hỏi nên được làm)",
        "(cattāripi gaṇanāni passitvā kātabbāni)": "(cả bốn cách đếm nên được làm sau khi xem xét)",
        "(cattāri kātabbāni, pītisahagataṃ anumajjantena vibhajitabbaṃ)":
            f"(bốn mục nên được làm, nên được phân tích bằng cách rà soát lần lượt hiện tượng {MEMBERS[0].vi})",
        "(dasa pañhā vitthāretabbā)": "(mười câu hỏi nên được trình bày chi tiết)",
        "(natthipi vigatampi anantarasadisaṃ)":
            f"({S.cname('natthi')} và {S.cname('vigata')} cũng giống như {S.cname('anantara')})",
    },
    "PREMODS": {"catuviññāṇasahagataṃ": "có bốn loại thức đi kèm",
                BODY_MOD: "có sự dễ chịu đi kèm, có thức qua thân đi kèm"},
    "FIXED_NP": {"sukhasahagataṃ kāyaviññāṇaṃ": KAYA_SUKHA},
    "PLEX": {"sukhasahagataṃ kāyaviññāṇaṃ": ("N", KAYA_SUKHA), "sukhasahagatassa kāyaviññāṇassa": ("D", KAYA_SUKHA)},
    "ACC_OBJ": {"sukhasahagataṃ kāyaviññāṇaṃ": KAYA_SUKHA},
    "HEADINGS": {"Pītittikaṃ": "Bộ ba về sự hân hoan",
                 "2-6. Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro":
                     "2-6. Mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và "
                     "mục về sự gắn liền"},
    "CLOSING": {"Pītittikaṃ niṭṭhitaṃ.": "Bộ ba về sự hân hoan đã hoàn tất."},
})
REUSED = [
    ("pītisahagatā dhammā", "có sự hân hoan đi kèm", "1"),
    ("sukhasahagatā dhammā", "có hạnh phúc đi kèm", "1"),
    ("upekkhāsahagatā dhammā", "có sự bình thản đi kèm", "1"),
]
EXTRA = [
    ("Chapter frames (2-01's group frames, first used here)", [
        ("pītisahagatā ca sukhasahagatā ca tayo khandhā / pītisahagatañca sukhasahagatañca ekaṃ khandhaṃ",
         "«ba khối có sự hân hoan đi kèm và có hạnh phúc đi kèm» / «một khối có sự hân hoan đi kèm và có hạnh phúc "
         "đi kèm» (two members qualifying one noun: «X và Y»)"),
        ("pītisahagatena ca sukhasahagatena ca cittena", "«với tâm có sự hân hoan đi kèm và có hạnh phúc đi kèm»"),
        ("… vipākapaccayā… āhāra…pe… indriya… jhāna… … avigatapaccayā.", "the cut bare stems read as the ablatives "
         "«do điều kiện dưỡng chất… do điều kiện năng lực…», as meant"),
        ("patthanaṃ sukhasahagataṃ kāyaviññāṇaṃ upanissāya (two objects, no comma)", "«sự mong ước, thức qua thân có "
         "sự dễ chịu đi kèm» (comma supplied)"),
    ]),
    ("Termbase notes (reported)", [
        ("sukhasahagata (member)", "«có hạnh phúc đi kèm»; with body-consciousness (sukhasahagataṃ kāyaviññāṇaṃ, "
         "sukhasahagataṃ kāyaviññāṇasahagataṃ) «có sự dễ chịu đi kèm» as the termbase and 1-02"),
        ("Najhānapaccayādi (heading)", "1-01's «Phần không do điều kiện tầng thiền và các phần khác» (termbase «… và "
         "các mục khác»)"),
        ("arūpapañhameva (note, ^7-8-13)", "«chỉ là những câu hỏi về phần phi vật chất» (termbase arūpaṃ «phần phi vật "
         "chất»)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-02.md"


def make_engine():
    E = W.install_shared(TR.Triplet("2-02", MEMBERS, VOCAB))
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-02", NOTES_MD, lambda e: TR.generic_notes(e, NAME, "2-02-pitittika", VOCAB, EXTRA, REUSED),
          REUSED)


if __name__ == "__main__":
    main()
