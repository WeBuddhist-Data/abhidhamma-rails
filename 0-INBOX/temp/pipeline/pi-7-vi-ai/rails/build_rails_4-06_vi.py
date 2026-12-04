"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-06-dukatika-sannojanaduka (the saññojana cluster's six pairs
with the kusala triplet). The engine is build_rails_4-03_vi.MultiDukatika (4-02's Dukatika with several pairs;
read-only, importlib); the members are 3-04's (build_rails_3-04_vi, read-only).

usage: python -I -X utf8 -B build_rails_4-06_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-06_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__4_06")    # the group module (read-only)
S, D, P = M.S, M.D, M.P
cap, low = S.cap, S.low
G = M.load_builder("3-04")                                          # saññojana cluster members (read-only)
C2 = M.load_builder("3-02")                                         # cūḷantara titles (read-only)

NAME = "4-06-dukatika-sannojanaduka.md"
PALIS = ["Saññojana", "Saññojaniya", "Saññojanasampayutta", "Saññojanasaññojaniya", "Saññojanasaññojanasampayutta",
         "Saññojanavippayuttasaññojaniya"]


def make_pairs():
    return M.gocchaka_dpairs(G.PAIRS, "saññojan", "saññojaniy", "asaññojaniy", PALIS)


_CUL = low(C2.TITLES["Cūḷantaradukaṃ"])                           # termbase cūḷantaraduke «bộ đôi xen giữa nhỏ»
_LOK = "bộ đôi về thế gian"                                       # termbase lokiyadukasadisaṃ / Lokiyaduka
_num = M.TR.T1.num_vi
VOCAB = {
    "SLIPS": [
        (r"\bNahetuyā nava naārammaṇe", "Nahetuyā nava, naārammaṇe", "missing comma in a count line (^7-40-34)"),
        (r"\bSaññojanañceva saññojanasampayuttaṃ akusalañca", "Saññojanañceva saññojanasampayuttañca akusalañca",
         "slip saññojanasampayuttaṃ = saññojanasampayuttañca in «Saññojanañceva … akusalañca» (^7-40-37), rendered "
         "as meant"),
    ],
    "NOTES": {
        "(Yathā cūḷantaraduke lokiyadukagamanaṃ, evaṃ imampi ñātabbaṃ. Sahajātavāropi… pañhāvāropi vitthāretabbā.)":
            f"(Cũng như hướng đi của {_LOK} trong {_CUL}, hướng đi này cũng nên được biết như vậy. "   # imaṃ = gamanaṃ
            + M.vara_note("(Sahajātavāropi… pañhāvāropi vitthāretabbā.)", _num)[1:],
        "(Yathā cūḷantaraduke lokiyadukasadisaṃ. Sahajātavāropi… pañhāvāropi sabbattha vitthāretabbā.)":
            f"(Theo cách giống như {_LOK} trong {_CUL}. "                 # (3-01 «yathā … sadisaṃ» «theo cách giống như»)
            + M.vara_note("(Sahajātavāropi… pañhāvāropi sabbattha vitthāretabbā.)", _num)[1:],
    },
    "EXACT": {
        "Cūḷantaraduke lokiyadukasadisaṃ.": f"Giống như {_LOK} trong {_CUL}.",       # termbase lokiyadukasadisaṃ
    },
}
# «Saññojanagocchakakusalattikaṃ niṭṭhitaṃ.»: the cluster with the kusala triplet (4-02's combined_heading joined
# with «với», the cluster title 3-04's)
CLOSINGS = {"Saññojanagocchakakusalattikaṃ niṭṭhitaṃ.":
            f"{G.TITLES['Saññojanagocchakaṃ']} với {D.TRIPLETS[0].vi_title} đã hoàn tất."}
TITLES = {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-4-06.md"
EXTRA = [
    ("Group frames used here (build_rails_4-03_vi.vara_note)", M.vara_rows([
        "(Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ.)",
        "(Sahajātavāropi…pe… sampayuttavāropi paṭiccavārasadisā vitthāretabbā.)",
        "(Sahajātavāropi…pe… sampayuttavāropi paṭiccavārasadisā.)",
    ])),
    ("Termbase notes (reported)", [
        ("ñātabbaṃ (note)", "«nên được biết» (no termbase entry; jānitvā «sau khi đã biết rõ»)"),
        ("lokiyadukagamanaṃ (note)", "«hướng đi của bộ đôi về thế gian» (no entry; gamana «hướng đi» as "
         "paṭhamagamana, Lokiyaduka «bộ đôi về thế gian»)"),
        ("Nosaññojanaṃ / nosaññojano (positive pair member)", "«không phải là xiềng xích» (3-04; termbase «không phải "
         "loại …» is the paccanīya form): adherence misses, decision-level"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Cūḷantaraduke lokiyadukasadisaṃ. (…) (^7-40-15)", "a remark outside the brackets: kept as a sentence"),
    ]),
]


def make_engine():
    E = M.MultiDukatika("4-06", make_pairs(), M.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    M.check_titles(E)
    return E


def notes_md(E):
    return M.multi_notes(E, NAME, "4-06-dukatika-sannojanaduka", M.group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-06", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
