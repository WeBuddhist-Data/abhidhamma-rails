"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-10-micchattaniyatattika (the triplet of what is fixed in wrongness).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-07_vi (this group's frames: install(),
the group notes), both importlib and read-only. This file gives the three members and the chapter's new strings.

usage: python -I -X utf8 -B build_rails_2-10_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-10_vi.py --show a b (debug)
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


B7 = _load("build_rails_2-07_vi.py", "build_rails_2_07_vi")       # this group's frames (read-only)
TR = B7.TR                                                          # build_rails_1-02_vi (read-only)
NAME = "2-10-micchattaniyatattika.md"
TIKA_VI = "bộ ba về những gì cố định theo hướng sai lầm"            # termbase Micchattaniyatattikaṃ
MEMBERS = [
    TR.Member("micchattaniyata", "micchattaniyat", "cố định theo hướng sai lầm"),
    TR.Member("sammattaniyata", "sammattaniyat", "cố định theo hướng đúng đắn"),
    TR.Member("aniyata", "aniyat", "không cố định"),
]
MICCHA_CAT = "hiện tượng cố định theo hướng sai lầm"
LIKE = {"micchatta": MICCHA_CAT}       # «micchattasadisaṃ»: the short name of the micchattaniyata term
YAM_VATTHUM = ("Yaṃ vatthuṃ parāmasantassa micchattaniyatā khandhā uppajjanti, taṃ vatthu micchattaniyatānaṃ "
               "khandhānaṃ ārammaṇapaccayena paccayo.")
VOCAB = B7.merge(B7.member_vocab(MEMBERS), {
    "SLIPS": list(B7.GROUP_SLIPS) + [
        (r"mahābhūtā,\.", "mahābhūtā.", "stray comma before the full stop dropped (^7-16-3)"),
        (r"ārammaṇādhipati sahajātādhipati\.", "ārammaṇādhipati, sahajātādhipati.",
         "missing comma between the two labels (^7-16-3x), rendered as meant"),
        (r"anattato vipassati assādeti abhinandati", "anattato vipassati, assādeti abhinandati",
         "missing comma between vipassati and assādeti (^7-16-5x), rendered as meant"),
    ],
    "PLEX": {"domanassaṃ": ("N", "nỗi buồn"), "domanassassa": ("D", "nỗi buồn"),        # termbase domanassaṃ
             "aniyatamicchādiṭṭhi": ("N", "quan điểm sai lầm không cố định")},           # (1-01 niyatamicchādiṭṭhi)
    "FRAG": {"pañcaviññāṇaṃ": "năm loại thức"},
    "EXACT": {YAM_VATTHUM:
              "Nơi người hiểu sai lệch về chỗ dựa nào mà các khối cố định theo hướng sai lầm sinh khởi, chỗ dựa ấy "
              "làm điều kiện bằng điều kiện đối tượng cho các khối cố định theo hướng sai lầm."},
    "HEADINGS": {**B7.GROUP_HEADINGS, "Micchattaniyatattikaṃ": S.cap(TIKA_VI)},
    "CLOSING": {"Micchattaniyatattikaṃ niṭṭhitaṃ.": f"{S.cap(TIKA_VI)} đã hoàn tất."},
    "INLINE_NOTES": {
        "(sabbe paccayā iminā kāraṇena vitthāretabbā. Saṃkhittaṃ)":
            "(tất cả các điều kiện nên được trình bày chi tiết theo cách này. Đã được tóm lược)",
        "(saṃkhittaṃ, sabbāni paccayāni vitthāretabbāni)":
            "(đã được tóm lược, tất cả các điều kiện nên được trình bày chi tiết)",
    },
})
REUSED = [
    ("micchattaniyatā dhammā", "các hiện tượng cố định theo hướng sai lầm", "1"),
    ("sammattaniyatā dhammā", "các hiện tượng cố định theo hướng đúng đắn", "1"),
    ("aniyatā dhammā", "các hiện tượng không cố định", "1"),
]
EXTRA = [
    ("Chapter strings", [
        (YAM_VATTHUM, VOCAB["EXACT"][YAM_VATTHUM] + " (hand-written; parāmasati after the termbase parāmāsa «sự hiểu "
         "sai lệch»)"),
        ("(tīṇi pañhā, micchattasadisaṃ)", "(ba câu hỏi, giống như hiện tượng cố định theo hướng sai lầm) (micchatta "
         "read as the short name of the micchattaniyata member)"),
        ("(kusalattikasadisaṃ, pañca kātabbā)", "(giống như bộ ba về thiện, năm câu nên được làm)"),
        ("(dve pañhā micchattaniyatasadisā)", "(hai câu hỏi giống như hiện tượng cố định theo hướng sai lầm)"),
    ]),
    ("Termbase gaps and notes", [
        ("aniyatamicchādiṭṭhi", "«quan điểm sai lầm không cố định» (no entry; built on 1-01's niyatamicchādiṭṭhi "
         "«quan điểm sai lầm cố định» and the member «không cố định»)"),
        ("parāmasantassa", "«người hiểu sai lệch» (no entry; termbase parāmāsa «sự hiểu sai lệch»)"),
        ("Yaṃ vatthuṃ … taṃ vatthu", "termbase vatthu «chỗ dựa» kept (here the thing wrongly grasped)"),
    ]),
    ("Pāli slips rendered as meant", [
        ("dve mahābhūtā,. (^7-16-3)", "stray comma dropped"),
        ("ārammaṇādhipati sahajātādhipati. (^7-16-3x)", "missing comma supplied"),
        ("vatthuṃ aniccato dukkhato anattato vipassati assādeti abhinandati", "missing comma supplied"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-10.md"


def make_engine():
    E = TR.Triplet("2-10", MEMBERS, VOCAB)
    B7.install(E, LIKE)
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-10", NOTES_MD,
          lambda e: TR.generic_notes(e, NAME, "2-10-micchattaniyatattika", VOCAB, EXTRA, REUSED), REUSED)


if __name__ == "__main__":
    main()
