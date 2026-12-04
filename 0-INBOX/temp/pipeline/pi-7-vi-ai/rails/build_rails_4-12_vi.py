"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-12-dukatika-kilesaduka (the kilesa cluster's eight pairs with the
kusala triplet). The engine is build_rails_4-03_vi.MultiDukatika (4-02's Dukatika with several pairs; read-only,
importlib); the members, the cluster nouns and the kilesa words are 4-01's (build_rails_4-01_vi, read-only) with 3-03's
cluster_vocab / gocchaka_vocab.

usage: python -I -X utf8 -B build_rails_4-12_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-12_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__4_12")    # the group module (read-only)
S, D, P = M.S, M.D, M.P
cap, low = S.cap, S.low
F = M.load_builder("4-01")                                          # kilesa cluster and final pairs (read-only)
G3 = M.load_builder("3-03")                                         # the gocchaka setter (read-only)

NAME = "4-12-dukatika-kilesaduka.md"
KP = F.KILESA_PAIRS          # 4-01's eight pairs: X, sāX, obj2, Xsampayutta, X ceva sāX, X ceva obj2, X ceva Xsamp, vipp


def make_pairs():
    six = M.gocchaka_dpairs([KP[0], KP[1], KP[3], KP[4], KP[6], KP[7]], "kiles", "saṃkilesik", "asaṃkilesik",
                            ["Kilesa", "Saṃkilesika", "Kilesasampayutta", "Saṃkilesasaṃkilesika",
                             "Kilesakilesasampayutta", "Kilesavippayuttasaṃkilesika"])
    third = M.DPair("Saṃkiliṭṭha", KP[2].topic, [M.side_a(KP[2].a, "saṃkiliṭṭh"), M.side_a(KP[2].b, "asaṃkiliṭṭh")])
    sixth = M.DPair("Kilesasaṃkiliṭṭha", KP[5].topic, [
        M.side_from(KP[5].a, {"aṃ": "kilesañceva saṃkiliṭṭhañca", "o": "kileso ceva saṃkiliṭṭho ca",
                              "assa": "kilesassa ceva saṃkiliṭṭhassa ca"}),
        M.side_from(KP[5].b, {"aṃ": "saṃkiliṭṭhañceva no ca kilesaṃ", "o": "saṃkiliṭṭho ceva no ca kileso",
                              "assa": "saṃkiliṭṭhassa ceva no ca kilesassa"})])
    return [six[0], six[1], third, six[2], six[3], sixth, six[4], six[5]]


_KUS3 = D.TRIPLETS[0].vi_title
_SK = M.TR.T1.SUBKIND
M.like_pair("Kilesa", D.pair_fragment(KP[0].topic))                # «bộ đôi về phiền não» (4-01)
CLUSTER = M.TR.merge_vocab(M.TR.merge_vocab(G3.gocchaka_vocab(), G3.cluster_vocab(F.KILESA)),
                           F.things_vocab(F.THINGS))
VOCAB = M.TR.merge_vocab(CLUSTER, {
    "SLIPS": [
        (r"\bKilesañceva saṃkilesikaṃ akusalañca", "Kilesañceva saṃkilesikañca akusalañca",
         "slip saṃkilesikaṃ = saṃkilesikañca in «Kilesañceva … akusalañca» (^7-46-21), rendered as meant (as 4-06)"),
        (r"\bKilesañceva saṃkiliṭṭhaṃ akusalañca", "Kilesañceva saṃkiliṭṭhañca akusalañca",
         "slip saṃkiliṭṭhaṃ = saṃkiliṭṭhañca (^7-46-24), rendered as meant"),
        (r"\bKilesañceva kilesasampayuttaṃ akusalañca", "Kilesañceva kilesasampayuttañca akusalañca",
         "slip kilesasampayuttaṃ = kilesasampayuttañca (^7-46-26), rendered as meant"),
    ],
    "INLINE_NOTES": {
        "(majjhe tīṇi sahajātādhipati)":                               # (4-05 «majjhe tiṇṇaṃ …»)
            f"(trong ba câu hỏi ở giữa, {_SK['sahajātādhipati']})",
    },
})
CLOSINGS = {"Kilesagocchakakusalattikaṃ niṭṭhitaṃ.": f"{F.TITLES['Kilesagocchakaṃ']} với {_KUS3} đã hoàn tất."}
TITLES = {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-4-12.md"
_num = M.TR.T1.num_vi
EXTRA = [
    ("Group frames used here (build_rails_4-03_vi.vara_note, sadisa_note)", M.vara_rows([
        "(Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ.)",
    ]) + [(n, M.sadisa_note(n.replace("…pe…", "…"), _num)) for n in (
        "(saṃkhittaṃ, kilesadukaakusalasadisaṃ. Sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbaṃ)",
        "(saṃkhittaṃ. Kilesadukaakusalasadisaṃ. Sahajātavārampi…pe… pañhāvārampi sabbattha vitthāretabbaṃ)",
        "(saṃkhittaṃ. Lokiyadukakusalasadisaṃ. Sahajātavārepi…pe… pañhāvārepi vitthāretabbaṃ)",
        "(saṃkhittaṃ. Lokiyadukaabyākatasadisaṃ. Sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbaṃ)",
    )]),
    ("Termbase notes (reported)", [
        ("Nokileso (positive pair member)", "«không phải là phiền não» (4-01; termbase «không phải loại …» is the "
         "paccanīya form): decision-level"),
        ("majjhe tīṇi (note)", "«trong ba câu hỏi ở giữa» (termbase majjhe «ở giữa»; as 4-05)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("79-1. Saṃkilesasaṃkilesikaduka-kusalattikaṃ (heading)", "the pair word «Saṃkilesasaṃkilesika» for 4-01's "
         "Kilesasaṃkilesikadukaṃ: the pair's title used («… vừa là phiền não vừa là đối tượng của phiền não»)"),
    ]),
]


def make_engine():
    E = M.MultiDukatika("4-12", make_pairs(), M.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    M.check_titles(E)
    return E


def notes_md(E):
    return M.multi_notes(E, NAME, "4-12-dukatika-kilesaduka", M.group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-12", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
