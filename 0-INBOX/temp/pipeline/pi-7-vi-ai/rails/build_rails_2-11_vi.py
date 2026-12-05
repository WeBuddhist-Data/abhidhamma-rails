"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-11-maggarammanattika (the path-object triplet).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-07_vi (this group's frames: install(),
the group notes), both importlib and read-only. This file gives the three members and the chapter's new strings.

The third member maggādhipati is an i-stem (maggādhipati / -iṃ / -iñca / -ī / -issa / -īnaṃ / -īnañca) while 1-02's
member slots take a-stem endings: before parsing, its forms are mapped onto the internal stem «maggādhipatik» with
the matching a-stem endings (SLIPS; the Pāli file is unchanged and the Vietnamese is the termbase's «lấy con đường
làm yếu tố chủ đạo» for every form). Two members of one noun («maggārammaṇā ca maggādhipatī ca tayo khandhā»,
«maggārammaṇañca maggādhipatiñca ekaṃ khandhaṃ») are joined into one pair token, as the Pāli's own compound
maggahetukamaggādhipaticittasamaṅgissa (2-08's pair pattern «vừa X vừa Y»).

usage: python -I -X utf8 -B build_rails_2-11_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-11_vi.py --show a b (debug)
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
NAME = "2-11-maggarammanattika.md"
TIKA_VI = "bộ ba về những gì lấy con đường làm đối tượng"            # termbase Maggārammaṇattikaṃ
MEMBERS = [
    TR.Member("maggarammana", "maggārammaṇ", "lấy con đường làm đối tượng"),
    TR.Member("maggahetuka", "maggahetuk", "lấy con đường làm gốc rễ"),
    TR.Member("maggadhipati", "maggādhipatik", "lấy con đường làm yếu tố chủ đạo"),     # internal stem (see above)
]
PAIRS = [TR.Member(f"{a.key}_{b.key}", f"{a.pali}a{b.pali}", f"vừa {a.vi} vừa {b.vi}")
         for a in MEMBERS for b in MEMBERS if a is not b]
_A = "|".join(f"[{m.pali[0].upper()}{m.pali[0]}]{m.pali[1:]}" for m in MEMBERS)
I_STEM = [   # maggādhipati (i-stem) → the internal a-stem token, longest forms first
    (r"(?<!\w)([Mm])aggādhipatīnañca(?!\w)", r"\1aggādhipatikānañca"),
    (r"(?<!\w)([Mm])aggādhipatīnaṃ(?!\w)", r"\1aggādhipatikānaṃ"),
    (r"(?<!\w)([Mm])aggādhipatissa(?!\w)", r"\1aggādhipatikassa"),
    (r"(?<!\w)([Mm])aggādhipatiñca(?!\w)", r"\1aggādhipatikañca"),
    (r"(?<!\w)([Mm])aggādhipatiṃ(?!\w)", r"\1aggādhipatikaṃ"),
    (r"(?<!\w)([Mm])aggādhipatī( ca)? khandhe(?!\w)", r"\1aggādhipatike\2 khandhe"),       # accusative plural
    (r"(?<!\w)([Mm])aggādhipatī(?!\w)", r"\1aggādhipatikā"),
    (r"(?<!\w)([Mm])aggādhipati( ca)? cetanā(?!\w)", r"\1aggādhipatikā\2 cetanā"),         # with a feminine noun
    (r"([Mm])aggādhipaticitta", r"\1aggādhipatikacitta"),                                # (inside a compound)
    (r"(?<!\w)([Mm])aggādhipati(?!\w)", r"\1aggādhipatiko"),
]
JOIN = [   # two members of one noun (not «… dhammaṃ / dhammā»: two phenomena) → one pair token
    (rf"(?<!\w)({_A})(o|ā|e|aṃ|assa|ānaṃ) ca ({_A})\2 ca(?= (?!dhamm)\S)", r"\1a\3\2"),
    (rf"(?<!\w)({_A})(a|āna)ñca ({_A})\2ñca(?= (?!dhamm)\S)", r"\1a\3\2ṃ"),
]
VOCAB = B7.merge(B7.member_vocab(MEMBERS), {
    "SLIPS": list(B7.GROUP_SLIPS)
    + [(r"maggārammaṇassa ca maggādhipatissa ca adhipatipaccayena",
        "maggārammaṇassa ca maggādhipatissa ca dhammassa adhipatipaccayena",
        "dhammassa missing after the two members (^7-17-33 (4)), read as the head frame of its twins"),
       (r"\bmaggāhetukānañca", "maggahetukānañca", "slip maggāhetukānañca = maggahetukānañca (^7-17-33)"),
       (r"\bekavīsa\b", "ekavīsati", "ekavīsa = ekavīsati (short form of the number, termbase «hai mươi mốt»)"),
       (r"maggahetuko ca maggādhipati ca cetanā", "maggahetukā ca maggādhipati ca cetanā",
        "slip maggahetuko = maggahetukā (agreement with cetanā, ^7-17-19)")]
    + [(a, b, "maggādhipati (i-stem) read on the internal a-stem token (parsing only)") for a, b in I_STEM]
    + [(a, b, "two members of one noun joined into a pair token («vừa X vừa Y»)") for a, b in JOIN],
    "NOUN_CASE": {"adhipati": "N"},
    "PLEX": {"paccavekkhaṇā": ("N", "sự quán xét"), "paccavekkhaṇāya": ("D", "sự quán xét")},   # termbase
    "HEADINGS": {**B7.GROUP_HEADINGS, "Maggārammaṇattikaṃ": S.cap(TIKA_VI)},
    "CLOSING": {"Maggārammaṇattikaṃ niṭṭhitaṃ.": f"{S.cap(TIKA_VI)} đã hoàn tất.",
                "Paccayānulomaṃ.": "Chiều thuận theo điều kiện."},
    "INLINE_NOTES": {
        "(iminā kāraṇena sattarasa pañhā kātabbā)": "(theo cách này, mười bảy câu hỏi nên được làm)",
        "(paṭhamaghaṭane tīṇi)": "(ở kết hợp thứ nhất có ba)",
        "(dutiyaghaṭane tīṇi pañhā)": "(ở kết hợp thứ hai có ba câu hỏi)",
        "(paripuṇṇaṃ, arūpanti niyāmetabbaṃ)": "(đầy đủ, nên được xác định là “ở cõi không hình sắc”)",
        "(tīsupi sattarasa pañhā kātabbā)": "(ở cả ba, mười bảy câu hỏi nên được làm)",
        "(Nava pañhā kātabbā, āvajjanā na kātabbā)": "(Chín câu hỏi nên được làm, sự hướng đến không nên được làm)",
        "(nānākkhaṇikā natthi, sattarasa pañhā kātabbā)":
            "(không có khác thời điểm, mười bảy câu hỏi nên được làm)",
        "(ime satta paccayā sattarasa pañhā hetusadisā)":
            f"(bảy điều kiện này có mười bảy câu hỏi, giống như {S.cname('hetu')})",
        "(naārammaṇe gahite pakatārammaṇampi upanissayārammaṇampi dvepi chijjanti)":
            f"(khi lấy {B7.TR.T1.name_of('ārammaṇa', True)} thì đối tượng tự nhiên và đối tượng nương tựa mạnh mẽ, "
            f"cả hai đều bị cắt bỏ)",
    },
})
REUSED = [
    ("maggārammaṇā dhammā", "các hiện tượng lấy con đường làm đối tượng", "1"),
    ("maggahetukā dhammā", "các hiện tượng lấy con đường làm gốc rễ", "1"),
    ("maggādhipatino dhammā", "các hiện tượng lấy con đường làm yếu tố chủ đạo", "1"),
]
EXTRA = [
    ("Chapter frames", [
        ("maggārammaṇaṃ ekaṃ khandhaṃ paṭicca maggādhipatī tayo khandhā",
         "tùy thuộc vào một khối lấy con đường làm đối tượng mà có ba khối lấy con đường làm yếu tố chủ đạo"),
        ("maggārammaṇā ca maggādhipatī ca tayo khandhā / maggārammaṇañca maggādhipatiñca ekaṃ khandhaṃ",
         "ba khối / một khối vừa lấy con đường làm đối tượng vừa lấy con đường làm yếu tố chủ đạo"),
        ("maggādhipati adhipati", "yếu tố chủ đạo lấy con đường làm yếu tố chủ đạo"),
        ("maggārammaṇā ca maggādhipatī ca adhipati", "yếu tố chủ đạo vừa lấy con đường làm đối tượng vừa lấy con "
         "đường làm yếu tố chủ đạo"),
        ("paccavekkhaṇā paccavekkhaṇāya upanissayapaccayena paccayo",
         "sự quán xét làm điều kiện bằng điều kiện nương tựa mạnh mẽ cho sự quán xét"),
    ]),
    ("Pāli slips rendered as meant", [
        ("maggahetuko ca maggādhipati ca cetanā (^7-17-19)", "maggahetukā (agreement with cetanā)"),
        ("maggāhetukānañca (^7-17-33)", "= maggahetukānañca"),
        ("ekavīsa", "= ekavīsati «hai mươi mốt» (short form; termbase)"),
    ]),
    ("Unsure Pāli", [
        ("(naārammaṇe gahite pakatārammaṇampi upanissayārammaṇampi dvepi chijjanti)", "pakatārammaṇa / "
         "upanissayārammaṇa (no termbase entry) read as «đối tượng tự nhiên» / «đối tượng nương tựa mạnh mẽ»"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-11.md"


def make_engine():
    E = TR.Triplet("2-11", MEMBERS + PAIRS, VOCAB)
    B7.install(E)
    return E


def notes(e):
    e.members = MEMBERS              # (the build is done; the notes show the three members in the vāra frames)
    return TR.generic_notes(e, NAME, "2-11-maggarammanattika", VOCAB, EXTRA, REUSED).replace(
        "maggādhipatika- (member)", "maggādhipati- (member; i-stem, parsed on the internal stem maggādhipatik-)")


def main():
    E = make_engine()
    E.run(NAME, "adh-2-11", NOTES_MD, notes, REUSED)


if __name__ == "__main__":
    main()
