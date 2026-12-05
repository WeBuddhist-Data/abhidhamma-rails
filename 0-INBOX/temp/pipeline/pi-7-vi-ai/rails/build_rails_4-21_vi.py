"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-21-tikaduka-sauttaraduka (the sauttara pair with the kusala
triplet, the saraṇa pair with all 22 triplets; the end of the tikaduka book and of the fourth part). The engine is
build_rails_4-16_vi.GroupTikaduka (4-15's Tikaduka with 4-03's note handlers; read-only, importlib); the pair members
are 4-01's (build_rails_4-01_vi, read-only), the triplet members 4-02's TRIPLETS (via 4-15 / 4-03).

usage: python -I -X utf8 -B build_rails_4-21_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-21_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = _load("build_rails_4-16_vi.py", "build_rails_4_16_vi__4_21")    # the group module (read-only)
S, K, P, TR, M, D = G.S, G.K, G.P, G.TR, G.M, G.D
cap, low = S.cap, S.low
C1 = G.load_builder("4-01")                                         # piṭṭhi pair members (read-only)
_PD = {pd.title: pd for pd in C1.PAIRS}

NAME = "4-21-tikaduka-sauttaraduka.md"
_KUS = K.triplets("kusala")
# the 22 triplets under the heading words the chapter uses (4-03's triplet(key, pali): «Dassanattika-»,
# «Dassanahetuttika-», «Sanidassanattika-» abbreviate the triplet names; one Vietnamese title each)
_ABBR = {"dassana": "dassanattikaṃ", "dassanahetuka": "dassanahetuttikaṃ", "sanidassana": "sanidassanattikaṃ"}
TRIPS = [M.triplet(t.key, _ABBR.get(t.key)) for t in D.TRIPLETS]


def make_blocks():
    return (G.pair_blocks([_PD["Sauttaradukaṃ"]], ["sauttaradukaṃ"])
            + G.pair_blocks([_PD["Saraṇadukaṃ"]], ["saraṇadukaṃ"], trips=TRIPS))


_SRN = low(P.pair_title(_PD["Saraṇadukaṃ"].topic))                  # «bộ đôi về những gì có xung đột» (4-01)
_num = TR.T1.num_vi


def _vitthara(n):
    """«(… sabbattha vitthāro.)»: 4-03's vara_note with «vitthāro» «được trình bày chi tiết» (termbase) where its
    «vitthāretabbo» has «nên được trình bày chi tiết»: «… cũng được trình bày chi tiết ở mọi chỗ»."""
    v = M.vara_note(n.replace("sabbattha vitthāro", "sabbattha vitthāretabbo"), _num)
    assert v and "cũng nên được trình bày chi tiết ở mọi chỗ" in v, n
    return v.replace("cũng nên được trình bày chi tiết ở mọi chỗ", "cũng được trình bày chi tiết ở mọi chỗ")


_VTH = ["(Sahajātavārepi… pañhāvārepi sabbattha vitthāro.)", "(Saṃkhittaṃ. Sahajātavārepi… pañhāvārepi sabbattha vitthāro.)"]
_SV, _PV = low(S.VARA["Sahajātavāro"]), low(S.VARA["Pañhāvāro"])
VOCAB = {
    "INLINE_NOTES": {
        **{n: _vitthara(n) for n in _VTH},
        # «tattakāva pañhā» «chỉ có chừng ấy câu hỏi» (4-10 «tattakā eva pañhā»)
        "(Sahajātavārepi… pañhāvārepi tattakāva pañhā.)":
            f"(Trong {_SV} cũng… trong {_PV} cũng chỉ có chừng ấy câu hỏi.)",
    },
    "HEADINGS": {
        # «*Araṇapadaṃ*» in italics (3-01's titles serve the plain heading only): 4-15's pada_vi of 4-01's member
        "Araṇapadaṃ": f"Thuật ngữ {_PD['Saraṇadukaṃ'].b.vi}",
        # the numbers written with a space before the hyphen («11 -100.»): the stray space dropped (review r10); the title
        # is 4-15's heading (Tikaduka's numbered-title reading expects «11-100.»)
        **{f"{n} {cap(td.pali[:-1])}-saraṇadukaṃ": f"{n.replace(' ', '')} {K.tikaduka_heading(td, _SRN)}"
           for n, td in (("11 -100.", TRIPS[11]), ("13 -100.", TRIPS[12]), ("14 -100.", TRIPS[13]))},
    },
}
TITLES = {}
CLOSINGS = {
    **G.closing(_KUS[0], "piṭṭhidukaṃ", low(C1.TITLES["Piṭṭhidukaṃ"])),          # «bộ đôi cuối» (4-01)
    # the end of the tikaduka book: 4-15's heading + «đã hoàn tất.» (as 4-14 «Dhammānulome dukatikapaṭṭhānaṃ
    # niṭṭhitaṃ.»)
    "Dhammānulome tikadukapaṭṭhānaṃ niṭṭhitaṃ.":
        f"{S.PATTHANA_TITLES['Tikadukapaṭṭhānaṃ']} trong {low(S.MODES['Dhammānulome'])} đã hoàn tất.",
    # APPROVED §6 part closings «Phần thứ hai / ba / tư đã hoàn tất» (4-01 «(Catuttho bhāgo)» «(Phần thứ tư)»)
    "Catuttho bhāgo niṭṭhito.": "Phần thứ tư đã hoàn tất.",
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-4-21.md"
EXTRA = [
    ("Closings", list(CLOSINGS.items())),
    ("Notes of the chapter (built from 4-03's vara_note)", [(n, _vitthara(n)) for n in _VTH]),
    ("Termbase notes (reported)", [
        ("vitthāro (note)", "«được trình bày chi tiết» (termbase), in 4-03's vara_note frame «… cũng được trình bày chi "
         "tiết ở mọi chỗ»"),
        ("tattakāva pañhā (note)", "«chỉ có chừng ấy câu hỏi» (4-10 «tattakā eva pañhā»; termbase pañhā «câu hỏi»)"),
        ("Dassanattika- / Dassanahetuttika- / Sanidassanattika- (headings)", "the abbreviated triplet words = the "
         "termbase triplet titles (4-03's triplet(key, pali))"),
        ("Kusalattikapiṭṭhidukaṃ niṭṭhitaṃ.", "«Bộ ba về thiện với bộ đôi cuối đã hoàn tất.» (4-01's Piṭṭhidukaṃ)"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("11 -100. Parittattika-saraṇadukaṃ (^7-4-3-7-25-0)", "numbered 11 like the Sekkhattika heading before it "
         "(12 expected; as 4-15's «11-1. Parittattika-»), kept; the space before the hyphen (also 13 -100., 14 -100.) dropped"),
        ("Sekkhaṃ araṇañca nevasekkhanāsekkhaṃ araṇañca dhammaṃ…pe… hetupaccayā. (^7-54-104)", "the verb and the "
         "arising category cut: kept"),
        ("Hīnaṃ saraṇaṃ … Hetuyā ekaṃ…pe… avigate ekaṃ (saṃkhittaṃ). (^7-54-113)", "no vāra note, unlike its "
         "neighbours: kept"),
        ("Pañhāvāra blocks with no «Pañhāvāro» heading", "rendered as the Pañhāvāra frame they are (4-15's "
         "panha_state)"),
    ]),
]


def make_engine():
    E = G.GroupTikaduka("4-21", make_blocks(), G.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    G.check_titles(E)
    return E


def notes_md(E):
    return G.group_notes(E, NAME, "4-21-tikaduka-sauttaraduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-21", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
