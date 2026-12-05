"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-08-parittarammanattika (the limited-object triplet).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-07_vi (this group's frames: install(),
the group notes, and the paritta / mahaggata / appamāṇa words, used here as plain modifiers), both importlib and
read-only. This file gives the three members and the chapter's new strings.

usage: python -I -X utf8 -B build_rails_2-08_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-08_vi.py --show a b (debug)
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
NAME = "2-08-parittarammanattika.md"
MEMBERS = [
    TR.Member("parittarammana", "parittārammaṇ", "có đối tượng hạn hẹp"),
    TR.Member("mahaggatarammana", "mahaggatārammaṇ", "có đối tượng rộng lớn"),
    TR.Member("appamanarammana", "appamāṇārammaṇ", "có đối tượng không thể đo lường"),
]
PAIRS = [   # «parittārammaṇe paritte khandhe»: an object-member with a 2-07 member, joined into one token by SLIPS
    # (as the Pāli's own compound parittārammaṇaparittacittasamaṅgissa); termbase pattern «vừa X vừa Y»
    # (appamāṇārammaṇaappamāṇacittasamaṅgissa «… tâm vừa có đối tượng không thể đo lường vừa không thể đo lường»)
    TR.Member(f"{a.key}_{b.key}", f"{a.pali}a{b.pali}", f"vừa {a.vi} vừa {b.vi}")
    for a in MEMBERS for b in B7.MEMBERS
]
PAIR_SLIP = (rf"(?<!\w)([Pp]arittārammaṇ|[Mm]ahaggatārammaṇ|[Aa]ppamāṇārammaṇ)(e|ā|aṃ|o|assa|ānaṃ|āya) "
             rf"(paritt|mahaggat|appamāṇ)\2(?!\w)")
_REVIEW = {"paṭhamajjhāna": "tầng thiền thứ nhất", "nevasaññānāsaññāyatana":
           "lĩnh vực không phải tri giác cũng không phải không tri giác", "dibbacakkhu": "thiên nhãn",
           "dibbasotadhātu": "yếu tố thiên nhĩ", "iddhividhañāṇa": "hiểu biết về các loại thần thông",
           "cetopariyañāṇa": "hiểu biết bao quát tâm",
           "pubbenivāsānussatiñāṇa": "hiểu biết về sự nhớ lại các đời sống trước",
           "yathākammūpagañāṇa": "hiểu biết về các chúng sinh đi theo nghiệp của mình",
           "anāgataṃsañāṇa": "hiểu biết về phần tương lai", "magga": "con đường", "phala": "thành quả",
           "nibbāna": "Niết-bàn"}
REVIEW = {f"{k}paccavekkhaṇaṃ": f"sự quán xét về {v}" for k, v in _REVIEW.items()}   # termbase paṭhamajjhāna- /
VOCAB = B7.merge(B7.member_vocab(MEMBERS), {                                         # maggapaccavekkhaṇaṃ
    "SLIPS": list(B7.GROUP_SLIPS) + [
        (r"Appamāṇārammaṇaṃ mahaggatā khandhā", "Appamāṇārammaṇā mahaggatā khandhā",
         "slip Appamāṇārammaṇaṃ = Appamāṇārammaṇā (agreement with khandhā, ^7-14-16)"),
        (PAIR_SLIP, r"\1a\3\2", "an object-member and a 2-07 member of one noun joined into one token (as the Pāli "
                                "compound …ārammaṇaparittacittasamaṅgissa)"),
        (r"samāpattiṃ uppādeti appamāṇārammaṇā saddhā", "samāpattiṃ uppādeti. Appamāṇārammaṇā saddhā",
         "missing full stop between two sentences (^7-14-2x), rendered as meant"),
        (r"paccayena paccaya(?=…|\.|$)", "paccayena paccayo", "slip paccaya = paccayo (^7-14-33)"),
    ],
    "HEADINGS": {**B7.GROUP_HEADINGS, "Parittārammaṇattikaṃ": "Bộ ba về những gì có đối tượng hạn hẹp"},
    "ACC_OBJ": {**REVIEW, "rāgaṃ dosaṃ": "sự tham đắm, sự sân hận"},
    "PLEX": {k: ("N", v) for k, v in REVIEW.items()},
    "CLOSING": {"Parittārammaṇattikaṃ niṭṭhitaṃ.": "Bộ ba về những gì có đối tượng hạn hẹp đã hoàn tất."},
    "INLINE_NOTES": {
        "(mahaggatārammaṇe paṭisandhi natthi)": "(ở hiện tượng có đối tượng rộng lớn không có sự kết nối tái sinh)",
        "(napacchājātapaccayañca naāsevanapaccayañca naadhipatisadisaṃ)":
            "(phần không do điều kiện sinh sau và phần không do điều kiện thực hành giống như phần không do điều "
            "kiện chủ đạo)",
    },
})
REUSED = [
    ("parittārammaṇā dhammā", "các hiện tượng có đối tượng hạn hẹp", "1"),
]
EXTRA = [
    ("Pair modifiers (an object-member with a 2-07 member)", [
        (f"{p.pali.replace('ārammaṇa', 'ārammaṇe ', 1)}e khandhe", f"các khối {p.vi}") for p in PAIRS
    ] + [("cetopariyañāṇena parittārammaṇaparittacittasamaṅgissa cittaṃ jānāti",
          "bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm vừa có đối tượng hạn hẹp vừa hạn hẹp")]),
    ("Reviewing objects (termbase paṭhamajjhāna- / maggapaccavekkhaṇaṃ; the others on that pattern: gaps)",
     list(REVIEW.items())),
    ("Unsure Pāli (rendered as meant)", [
        ("rāgaṃ dosaṃ… (^7-14-2x)", "no «…» between the two objects: «sự tham đắm, sự sân hận…»"),
        ("Appamāṇārammaṇaṃ mahaggatā khandhā (^7-14-16)", "read as Appamāṇārammaṇā (agreement slip)"),
        ("samāpattiṃ uppādeti appamāṇārammaṇā saddhā", "missing full stop supplied"),
        ("sampayuttapaccayena paccaya / vigatapaccayena paccaya (^7-14-33)", "slip paccaya = paccayo"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-08.md"


def make_engine():
    E = TR.Triplet("2-08", MEMBERS + PAIRS, VOCAB)
    B7.install(E)
    return E


def notes(e):
    e.members = MEMBERS              # (the build is done; the notes show the three members in the vāra frames)
    return TR.generic_notes(e, NAME, "2-08-parittarammanattika", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-2-08", NOTES_MD, notes, REUSED)


if __name__ == "__main__":
    main()
