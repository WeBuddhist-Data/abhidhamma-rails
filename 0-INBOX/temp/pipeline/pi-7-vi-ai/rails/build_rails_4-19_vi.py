"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-19-tikaduka-kilesaduka (the kusala triplet with the kilesa
cluster's eight pairs). The engine is build_rails_4-16_vi.GroupTikaduka (4-15's Tikaduka with 4-03's note handlers;
read-only, importlib); the members are 4-01's (build_rails_4-01_vi, the kilesa cluster, read-only).

usage: python -I -X utf8 -B build_rails_4-19_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-19_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = _load("build_rails_4-16_vi.py", "build_rails_4_16_vi__4_19")    # the group module (read-only)
S, K, P, TR = G.S, G.K, G.P, G.TR
cap, low = S.cap, S.low
C1 = G.load_builder("4-01")                                         # kilesa cluster members (read-only)
_PD = {pd.title: pd for pd in C1.PAIRS}

NAME = "4-19-tikaduka-kilesaduka.md"
_KUS = K.triplets("kusala")
ROWS = [   # (4-01 pair title, the pair word of the combined heading)
    ("Kilesadukaṃ", "kilesadukaṃ"), ("Saṃkilesikadukaṃ", "saṃkilesikadukaṃ"), ("Saṃkiliṭṭhadukaṃ", "saṃkiliṭṭhadukaṃ"),
    ("Kilesasampayuttadukaṃ", "kilesasampayuttadukaṃ"), ("Kilesasaṃkilesikadukaṃ", "kilesasaṃkilesikadukaṃ"),
    ("Kilesasaṃkiliṭṭhadukaṃ", "kilesasaṃkiliṭṭhadukaṃ"),
    ("Kilesakilesasampayuttadukaṃ", "kilesakilesasampayuttadukaṃ"),
    ("Kilesavippayuttasaṃkilesikadukaṃ", "kilesavippayuttasaṃkilesikadukaṃ"),
]


def make_blocks():
    return G.pair_blocks([_PD[t] for t, _ in ROWS], [p for _, p in ROWS])


_KG = low(C1.TITLES["Kilesagocchakaṃ"])                              # «nhóm về phiền não» (termbase)
VOCAB = {
    "INLINE_NOTES": {
        # «Xdukasadisaṃ» «giống như bộ đôi về …» (termbase kilesadukasadisaṃ / sappaccayadukasadisaṃ; 4-01's topic)
        "(saṃkiliṭṭhadukasadisaṃ)": f"(giống như {low(P.pair_title(_PD['Saṃkiliṭṭhadukaṃ'].topic))})",
    },
}
TITLES = {}
CLOSINGS = G.closing(_KUS[0], "kilesagocchakaṃ", _KG)
REUSED = [
    ("Kilesagocchakaṃ", "Nhóm về phiền não", "1"),
]
NOTES_MD = RAILS_DIR / "notes-rails-4-19.md"
EXTRA = [
    ("Closings", list(CLOSINGS.items())),
    ("Termbase notes (reported)", [
        ("saṃkiliṭṭhadukasadisaṃ (note)", "«giống như bộ đôi về những gì bị phiền não làm vẩn đục» (no entry; termbase "
         "kilesadukasadisaṃ «giống như bộ đôi về phiền não», 4-01's topic)"),
        ("nokilesaṃ / saṃkilesikañceva no ca kilesaṃ …", "4-01's members «không phải là phiền não» / «là đối tượng của "
         "phiền não nhưng không phải là phiền não» (coordinator: noX in the positive pair «không phải là X»)"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Kusalo saṃkilesiko dhammo akusalassa saṃkilesikassa dhammassa hetupaccayena paccayo… tīṇi. (^7-53-8)", "a "
         "wholesome root conditioning an unwholesome state by root condition (kusalassa expected?): kept"),
        ("Abyākataṃ saṃkilesikañceva no ca kilesaṃ … hetupaccayā. (^7-53-22)", "no case count, unlike its neighbours: "
         "kept"),
        ("Kusalaṃ kilesavippayuttaṃ asaṃkilesikaṃ … hetupaccayā. (^7-53-34)", "no case counts on the two lines: kept"),
        ("Pañhāvāra blocks with no «Pañhāvāro» heading (^7-53-4, ^7-53-8 …)", "rendered as the Pañhāvāra frame they "
         "are (4-15's panha_state)"),
    ]),
]


def make_engine():
    E = G.GroupTikaduka("4-19", make_blocks(), G.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    G.check_titles(E)
    return E


def notes_md(E):
    return G.group_notes(E, NAME, "4-19-tikaduka-kilesaduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-19", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
