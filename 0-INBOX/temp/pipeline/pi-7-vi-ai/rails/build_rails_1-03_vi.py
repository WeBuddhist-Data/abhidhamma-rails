"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 1-03-vipakattika (triplet of results).

Built on build_rails_1-02_vi (the triplet-member slots, importlib, read-only), which itself runs every body frame of
build_rails_1-01_vi in a private instance. This file gives only the three members and the chapter's new strings.

usage: python -I -X utf8 -B build_rails_1-03_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_1-03_vi.py --show a b (debug)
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


TR = _load("build_rails_1-02_vi.py", "build_rails_1_02_vi")      # triplet-slot setter (read-only)
NAME = "1-03-vipakattika.md"
MEMBERS = [
    TR.Member("vipaka", "vipāk", "là quả của nghiệp"),
    TR.Member("vipakadhamma", "vipākadhammadhamm", "có khả năng sinh ra quả"),
    TR.Member("nevavipaka", "nevavipākanavipākadhammadhamm",
              "không phải là quả của nghiệp cũng không có khả năng sinh ra quả"),
]
VOCAB = {
    "SLIPS": [
        (r"nevavipākanavipākadhamma-dhammo", "nevavipākanavipākadhammadhammo",
         "hyphen inside nevavipākanavipākadhamma-dhammo (^7-4-6x)"),
        (r"\bsappayuttakānaṃ", "sampayuttakānaṃ", "slip sappayuttakānaṃ = sampayuttakānaṃ (^7-4-87)"),
        (r"\bpaṭisandhikhaṇe", "paṭisandhikkhaṇe", "slip paṭisandhikhaṇe = paṭisandhikkhaṇe (^7-4-116)"),
        (r"\bvitthāratabbaṃ", "vitthāretabbaṃ", "slip vitthāratabbaṃ = vitthāretabbaṃ (^7-U278)"),
        (r"uppajjati,\.", "uppajjati.", "stray comma before the full stop dropped (^7-4-95)"),
    ],
    "VP": {"anuppannaṃ kusalasamāpattiṃ uppādenti": "làm phát sinh thành tựu thiền thiện chưa sinh khởi"},
    "PLEX": {"saṅghabhedakakammassa": ("D", "nghiệp chia rẽ Tăng đoàn")},
    "HEADINGS": {"Vipākattikaṃ": "Bộ ba về quả của nghiệp"},
    "CLOSING": {"Vipākattikaṃ niṭṭhitaṃ.": "Bộ ba về quả của nghiệp đã hoàn tất."},
    "INLINE_NOTES": {
        "(sahajātaṃ sabbaṃ hetupaccayasadisaṃ)":
            f"({S.cname('sahajāta')}, tất cả đều giống như {S.cname('hetu')})",
        "(idaṃ nānattaṃ)": "(đây là sự khác nhau)",
        "(adhipatiyā paṭisandhikkhaṇe natthi)":
            "(điều kiện chủ đạo không có vào khoảnh khắc kết nối tái sinh)",
    },
    "NOTES": {
        "(Yathā anulomaṃ sahajātasadisaṃ.)": f"(Cũng như chiều thuận, giống như {S.cname('sahajāta')}.)",
        "(Asammohantena eso sajjhāyamaggo.)": "(Đối với người không nhầm lẫn thì đây là lối tụng đọc.)",
        "(Paṭisandhipi imesaṃ tiṇṇannaṃ kātabbā.)": "(Sự kết nối tái sinh cũng nên được làm cho ba mục này.)",
        "(paṭisandhi kātabbā {kātabbaṃ (sī.)}.)":
            f"(sự kết nối tái sinh nên được làm {S.variant('{kātabbaṃ (sī.)}')}.)",
        "(Natthi-vigataṃ anantarasadisaṃ, avigataṃ atthisadisaṃ.)":
            f"({S.cap(S.cname('natthi'))} và {S.cname('vigata')} giống như {S.cname('anantara')}, "
            f"{S.cname('avigata')} giống như {S.cname('atthi')}.)",
    },
    "FRAG": {
        "vipāko ca ubhayañca": "hiện tượng là quả của nghiệp và cả hai",
    },
}
REUSED = []
EXTRA = [
    ("Frames set here for abbreviated pañhā lines (build_rails_1-02_vi: panha_loose, head_loose, frag_vi)", [
        ("cakkhuṃ aniccato…pe… (a cut insight clause)", "nhìn thấy rõ mắt là vô thường… (the verb that stands before "
         "its object in Vietnamese is kept with the object)"),
        ("sekkhā vā puthujjanā vā cakkhuṃ…pe…", "những người còn đang tu học hay những người phàm phu nhìn thấy rõ mắt…"),
        ("ārabbha rāgo…pe…", "lấy làm đối tượng mà sự tham đắm…"),
        ("vipāko eko khandho tiṇṇannaṃ…pe…", "một khối là quả của nghiệp cho ba…"),
        ("A dhammo B dhammassa…pe… sahajātaṃ, pacchājātaṃ.", "A cho B… cùng sinh, sinh sau."),
        ("paṭhamassa jhānassa parikammaṃ paṭhamassa…pe…", "công việc chuẩn bị của tầng thiền thứ nhất cho tầng thiền "
         "thứ nhất… (the cut ordinal takes the noun of its pair, as meant)"),
        ("Rūpāyatanaṃ cakkhuviññāṇassa purejāta…pe… (^7-4-104)", "lĩnh vực hình sắc làm điều kiện bằng điều kiện sinh "
         "trước cho thức qua mắt… (the cut condition word completed, as meant)"),
        ("… uppajjati nahetupaccayā ahetukaṃ … (^7-4-55, no dash)", "the explanation after «, » (no dash added)"),
    ]),
    ("Suspected slips (translated as meant)", [
        ("assādenti abhinandati (^7-4-94)", "plural / singular mixed; «thỏa thích, vui thích»"),
        ("saṅghabhedakakammassa (^7-4-103)", "= saṅghabhedakammassa «nghiệp chia rẽ Tăng đoàn»"),
        ("cittasamuṭṭhānañca rūpānaṃ (^7-4-110)", "= cittasamuṭṭhānānañca rūpānaṃ «vật chất do tâm sinh ra»"),
    ]),
    ("Termbase notes", [
        ("Naanantarapaccayādi (heading)", "1-01's «Phần không do điều kiện kế cận và các phần khác» (termbase "
         "«… và các mục khác»); 1-01's heading frame kept"),
        ("1-4. Paccayacatukkaṃ (heading)", "«1-4. Bộ bốn về điều kiện» (termbase)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-1-03.md"


def make_engine():
    return TR.Triplet("1-03", MEMBERS, VOCAB)


def main():
    E = make_engine()
    E.run(NAME, "adh-1-03", NOTES_MD, lambda e: TR.generic_notes(e, NAME, "1-03-vipakattika", VOCAB, EXTRA), REUSED)


if __name__ == "__main__":
    main()
