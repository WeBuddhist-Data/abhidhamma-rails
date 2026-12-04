"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-12-uppannattika (the arisen triplet; Pañhāvāra only).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-07_vi (this group's frames: install(),
the group notes), both importlib and read-only. This file gives the three members and the chapter's new strings.

The third member uppādī is an i-stem (uppādī / uppādiṃ): as 2-11's maggādhipati, its forms are read on the internal
a-stem token «uppādik» before parsing (SLIPS; the Pāli file is unchanged, the Vietnamese is the termbase's «sẽ sinh
khởi» for every form).

usage: python -I -X utf8 -B build_rails_2-12_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-12_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402,F401  (read-only import; writes nothing)


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


B7 = _load("build_rails_2-07_vi.py", "build_rails_2_07_vi")       # this group's frames (read-only)
TR = B7.TR                                                          # build_rails_1-02_vi (read-only)
NAME = "2-12-uppannattika.md"
TIKA_VI = "bộ ba về những gì đã sinh khởi"                           # termbase Uppannattikaṃ
MEMBERS = [
    TR.Member("uppanna", "uppann", "đã sinh khởi"),
    TR.Member("anuppanna", "anuppann", "chưa sinh khởi"),
    TR.Member("uppadi", "uppādik", "sẽ sinh khởi"),       # internal stem of the i-stem uppādī (see above)
]
I_STEM = [
    (r"(?<!\w)([Uu])ppādiṃ(?!\w)", r"\1ppādikaṃ"),
    (r"(?<!\w)([Uu])ppādī (dhammo)(?!\w)", r"\1ppādiko \2"),
    (r"(?<!\w)([Uu])ppādī (khandhe)(?!\w)", r"\1ppādike \2"),
    (r"(?<!\w)([Uu])ppādī(?!\w)", r"\1ppādikā"),                     # nominative plural / feminine
]
_SAMPADA = {"vaṇṇa": "vẻ đẹp", "sadda": "âm thanh", "gandha": "mùi", "rasa": "vị", "phoṭṭhabba": "vật xúc chạm",
            "cakkhu": "mắt", "sota": "tai", "ghāna": "mũi", "jivhā": "lưỡi", "kāya": "thân"}   # termbase …sampadaṃ
SAMPADA_ACC = {f"{k}sampadaṃ": f"sự thành tựu về {v}" for k, v in _SAMPADA.items()}
SAMPADA_NOM = {f"{k}sampadā": ("N", f"sự thành tựu về {v}") for k, v in _SAMPADA.items()}
PATTHAYA = "trong khi mong ước"                                    # termbase patthayamāno
VOCAB = B7.merge(B7.member_vocab(MEMBERS), {
    "SLIPS": list(B7.GROUP_SLIPS)
    + [(r"\bsotudhātuyā", "sotadhātuyā", "slip sotudhātuyā = sotadhātuyā (^7-18-17)"),
       (r"domanassaṃ uppajjati dibbena", "domanassaṃ uppajjati, dibbena",
        "missing comma before dibbena (^7-18-10), rendered as meant"),
       (r"jhānaṃ uppādeti vipassanaṃ", "jhānaṃ uppādeti, vipassanaṃ",
        "missing comma before vipassanaṃ (^7-18-9), rendered as meant"),
       (r"upādārūpānaṃ cakkhāyatanaṃ cakkhuviññāṇassa", "upādārūpānaṃ, cakkhāyatanaṃ cakkhuviññāṇassa",
        "missing separator between two pañhā lists (^7-18-8), rendered as meant with a comma")]
    + [(a, b, "uppādī (i-stem) read on the internal a-stem token (parsing only)") for a, b in I_STEM],
    "ACC_OBJ": dict(SAMPADA_ACC),
    "PLEX": dict(SAMPADA_NOM),
    "NOUN_CASE": {"adhipati": "N"},
    "HEADINGS": {**B7.GROUP_HEADINGS, "Uppannattikaṃ": S.cap(TIKA_VI),
                 "Paccanīyānulomaṃ": "Chiều nghịch rồi thuận"},
    "CLOSING": {"Uppannattikaṃ niṭṭhitaṃ.": f"{S.cap(TIKA_VI)} đã hoàn tất."},
})
REUSED = [
    ("uppannā dhammā", "các hiện tượng đã sinh khởi", "1"),
    ("anuppannā dhammā", "các hiện tượng chưa sinh khởi", "1"),
    ("uppādino dhammā", "các hiện tượng sẽ sinh khởi", "1"),
]
EXTRA = [
    ("Chapter frames", [
        ("X patthayamāno dānaṃ deti, sīlaṃ samādiyati, uposathakammaṃ karoti",
         f"{PATTHAYA} X mà bố thí, thọ trì giới hạnh, thực hành ngày trai giới (termbase patthayamāno; «mà» as 2-13, "
         f"2-17 and 3-02, review r4)"),
    ]),
    ("Termbase gaps", [
        ("kāyasampadaṃ / jivhāsampadaṃ (and the nominatives …sampadā)", "«sự thành tựu về thân / lưỡi» (no entry; "
         "built on the termbase cakkhu- / sota- / ghānasampadaṃ)"),
    ]),
    ("Pāli slips rendered as meant", [
        ("sotudhātuyā (^7-18-17)", "= sotadhātuyā"),
        ("domanassaṃ uppajjati dibbena (^7-18-10)", "missing comma supplied"),
        ("jhānaṃ uppādeti vipassanaṃ (^7-18-9)", "missing comma supplied"),
        ("upādārūpānaṃ cakkhāyatanaṃ (^7-18-8)", "missing separator: a comma"),
        ("uppannā adhipati (^7-18-5)", "translated as written: «yếu tố chủ đạo đã sinh khởi» (expected uppannādhipati)"),
        ("…pe… pakatūpanissayo – (^7-18-9, lower case, no full stop)", "kept as written"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-12.md"


def make_engine():
    E = TR.Triplet("2-12", MEMBERS, VOCAB)
    B7.install(E)
    T = E.T
    base = E.narr1

    def narr1(lc):
        """«X patthayamāno VP» (X: objects, cut lists kept)."""
        if m := re.fullmatch(r"(.+?) patthayamāno (.+)", lc):
            E.fired["patthayamāno"] += 1
            return f"{PATTHAYA} {T.obj_list(m.group(1))} mà {E.narr_any(m.group(2))}"
        return base(lc)

    E.narr1 = narr1
    T.narr_clause1 = narr1
    return E


def notes(e):
    return TR.generic_notes(e, NAME, "2-12-uppannattika", VOCAB, EXTRA, REUSED).replace(
        "uppādika- (member)", "uppādī- (member; i-stem, parsed on the internal stem uppādik-)")


def main():
    E = make_engine()
    E.run(NAME, "adh-2-12", NOTES_MD, notes, REUSED)


if __name__ == "__main__":
    main()
