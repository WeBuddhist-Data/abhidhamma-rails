"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 1-05-sankilitthattika (the defiled triplet).

Built on build_rails_1-02_vi (the triplet-member slots, importlib, read-only), which runs every body frame of
build_rails_1-01_vi in a private instance. This file gives only the three members and the chapter's new strings.

usage: python -I -X utf8 -B build_rails_1-05_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_1-05_vi.py --show a b (debug)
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


TR = _load("build_rails_1-02_vi.py", "build_rails_1_02_vi")      # triplet-slot setter (read-only)
NAME = "1-05-sankilitthattika.md"
MEMBERS = [
    TR.Member("sankilittha", "saṃkiliṭṭhasaṃkilesik", "bị phiền não làm vẩn đục và là đối tượng của phiền não"),
    TR.Member("asankilittha", "asaṃkiliṭṭhasaṃkilesik",
              "không bị phiền não làm vẩn đục nhưng là đối tượng của phiền não"),
    TR.Member("asankilitthaasankilesika", "asaṃkiliṭṭhaasaṃkilesik",
              "không bị phiền não làm vẩn đục và không phải là đối tượng của phiền não"),
]
VOCAB = {
    "SLIPS": [
        (r"\basaṅkiliṭṭhasaṃkilisikassa", "asaṃkiliṭṭhasaṃkilesikassa",
         "slip asaṅkiliṭṭhasaṃkilisikassa = asaṃkiliṭṭhasaṃkilesikassa (^7-6-3x)"),
        (r"vatthuṃ asaṃkiliṭṭhasaṃkilesike khandhe", "vatthuṃ§asaṃkiliṭṭhasaṃkilesike khandhe",
         "vatthuṃ and the khandhas of the object list side by side (^7-6-10, ^7-6-12): a comma (review r2 A11)"),
    ],
    "PREMODS": {"vipākaṃ": "là quả của nghiệp", "vipāko": "là quả của nghiệp", "vipākā": "là quả của nghiệp"},
    "HEADINGS": {"Saṃkiliṭṭhattikaṃ": "Bộ ba về những gì bị phiền não làm vẩn đục",
                 "2-6 Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro":
                     "2-6 Mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và "
                     "mục về sự gắn liền"},
    "CLOSING": {"Saṃkiliṭṭhattikaṃ niṭṭhitaṃ.": "Bộ ba về những gì bị phiền não làm vẩn đục đã hoàn tất.",
                "Paṭṭhānapāḷi paṭhamo bhāgo niṭṭhito.": f"Phần thứ nhất của “{S.BOOK_TITLE}” đã hoàn tất."},
    "NOTES": {
        "(Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi vitthāretabbo.)":
            "(Mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và mục về sự "
            "gắn liền cũng nên được trình bày chi tiết.)",
    },
}
REUSED = []
EXTRA = [
    ("Chapter frames", [
        ("Diṭṭhiṃ assādeti…pe… vicikicchaṃ ārabbha…pe… (cut)", "Thỏa thích quan điểm… lấy sự hoài nghi làm đối tượng…"),
        ("jhānaṃ… vipassanaṃ… abhiññaṃ uppādeti", "tầng thiền… sự thấu suốt… làm phát sinh sự hiểu biết trực tiếp"),
        ("Paṭṭhānapāḷi paṭhamo bhāgo niṭṭhito. (part closing)", "Phần thứ nhất của “Các quan hệ điều kiện” đã hoàn tất."),
    ]),
    ("Unsure Pāli", [
        ("… vipākapaccayena paccayo =19 …pe… (^7-6-2x)", "a stray «=19» in the Pāli, kept as it stands"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-1-05.md"


def make_engine():
    return TR.Triplet("1-05", MEMBERS, VOCAB)


def main():
    E = make_engine()
    E.run(NAME, "adh-1-05", NOTES_MD, lambda e: TR.generic_notes(e, NAME, "1-05-sankilitthattika", VOCAB, EXTRA),
          REUSED)


if __name__ == "__main__":
    main()
