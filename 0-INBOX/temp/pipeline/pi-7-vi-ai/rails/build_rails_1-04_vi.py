"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 1-04-upadinnattika (the clung-to triplet).

Built on build_rails_1-02_vi (the triplet-member slots, importlib, read-only), which runs every body frame of
build_rails_1-01_vi in a private instance. This file gives only the three members and the chapter's new strings.

usage: python -I -X utf8 -B build_rails_1-04_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_1-04_vi.py --show a b (debug)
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
NAME = "1-04-upadinnattika.md"
MEMBERS = [
    TR.Member("upadinnupadaniya", "upādinnupādāniy", "do nghiệp tạo ra và là đối tượng của sự bám víu"),
    TR.Member("anupadinnupadaniya", "anupādinnupādāniy", "không do nghiệp tạo ra nhưng là đối tượng của sự bám víu"),
    TR.Member("anupadinnaanupadaniya", "anupādinnaanupādāniy",
              "không do nghiệp tạo ra và không phải là đối tượng của sự bám víu"),
]
VOCAB = {
    "SLIPS": [
        (r"\btayokhandhā", "tayo khandhā", "tayokhandhā written as one word (^7-5-2x)"),
        (r"\btevīsa\b", "tevīsati", "tevīsa = tevīsati (short form of the number, ^7-5-88)"),
        (r"\bpakatūnissayo", "pakatūpanissayo", "slip pakatūnissayo = pakatūpanissayo (^7-5-6x)"),
    ],
    "PREMODS": {"vipākaṃ": "là quả của nghiệp", "vipāko": "là quả của nghiệp", "vipākā": "là quả của nghiệp"},
    "INLINE_NOTES": {"(hetupaccayasadisā nava)": f"(giống như {S.cname('hetu')}, có chín)",
                     "(paṭisandhi paripuṇṇaṃ)": "(sự kết nối tái sinh đầy đủ)"},
    "NOTES": {"(Catuvīsatipaccayā vitthāretabbā, avigatapaccayā.)":
              f"(Hai mươi bốn điều kiện nên được trình bày chi tiết, {S.abl('avigata')}.)",
              "(Kusalattikassa gaṇanato upādinnattike gaṇanā gambhīrā sukhumatarā ca, evaṃ kātūna asammohantena "
              "gaṇetabbaṃ.)":
              "(Cách đếm trong bộ ba về những gì do nghiệp tạo ra sâu xa và vi tế hơn cách đếm của bộ ba về thiện, "
              "sau khi làm như vậy thì nên đếm một cách không nhầm lẫn.)"},
    "FRAG": {"rūpaṃ": "vật chất",
             "vatthuṃ khandhā": "tùy thuộc vào chỗ dựa mà có các khối"},   # ^7-5-1 «khandhe paṭicca vatthu, vatthuṃ khandhā»
    "HEADINGS": {"Upādinnattikaṃ": "Bộ ba về những gì do nghiệp tạo ra"},
    "CLOSING": {"Upādinnattikaṃ niṭṭhitaṃ.": "Bộ ba về những gì do nghiệp tạo ra đã hoàn tất."},
}
REUSED = []
EXTRA = [
    ("Member slots inside noun phrases (set in build_rails_1-02_vi, first used here)", [
        ("purejātassa imassa upādinnupādāniyassa kāyassa", "thân này do nghiệp tạo ra và là đối tượng của sự bám víu "
         "đã sinh ra trước"),
        ("purejātassa imassa A ca B ca kāyassa", "thân này A và B đã sinh ra trước"),
        ("upādinnupādāniyo kabaḷīkāro āhāro", "thức ăn trong vai trò dưỡng chất do nghiệp tạo ra và là đối tượng của "
         "sự bám víu"),
        ("vipākaṃ anupādinnaanupādāniyaṃ ekaṃ khandhaṃ", "một khối là quả của nghiệp, không do nghiệp tạo ra và không "
         "phải là đối tượng của sự bám víu"),
        ("nānākkhaṇikā … (a label without its dash, ^7-5-69)", "«khác thời điểm, …» (as 1-01's «sinh trước, …»)"),
        ("… navipākapaccayā; vatthuṃ … (explanation after «;», ^7-5-3x)", "kept after «;»"),
        ("ekā / tisso (feminine numbers)", "một / ba"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("(Catuvīsatipaccayā vitthāretabbā, avigatapaccayā.) (^7-5-3x)", "the final ablative read as «do điều kiện "
         "chưa mất đi»"),
        ("purejātassa imassa upādinnupādāniyassa ca kāyassa (^7-5-8x)", "the single «ca» joins the body to the "
         "khandhas: «cho ba khối và cho thân này …»"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-1-04.md"


def make_engine():
    return TR.Triplet("1-04", MEMBERS, VOCAB)


def main():
    E = make_engine()
    E.run(NAME, "adh-1-04", NOTES_MD, lambda e: TR.generic_notes(e, NAME, "1-04-upadinnattika", VOCAB, EXTRA), REUSED)


if __name__ == "__main__":
    main()
