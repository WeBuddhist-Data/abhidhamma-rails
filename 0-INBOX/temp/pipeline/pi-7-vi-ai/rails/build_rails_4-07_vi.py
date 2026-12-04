"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-07-dukatika-ganthaduka (the gantha cluster's six pairs with the
kusala triplet). The engine is build_rails_4-03_vi.MultiDukatika (4-02's Dukatika with several pairs; read-only,
importlib); the members are 3-05's (build_rails_3-05_vi, read-only), the ogha / yoga titles 3-06's.

usage: python -I -X utf8 -B build_rails_4-07_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-07_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__4_07")    # the group module (read-only)
S, D, P = M.S, M.D, M.P
cap, low = S.cap, S.low
G = M.load_builder("3-05")                                          # gantha cluster members (read-only)
G3 = M.load_builder("3-03")                                         # āsava title (read-only)

NAME = "4-07-dukatika-ganthaduka.md"
PALIS = ["Gantha", "Ganthaniya", "Ganthasampayutta", "Ganthaganthaniya", "Ganthaganthasampayutta",
         "Ganthavippayuttaganthaniya"]


def make_pairs():
    return M.gocchaka_dpairs(G.PAIRS, "ganth", "ganthaniy", "aganthaniy", PALIS)


_KUS3 = D.TRIPLETS[0].vi_title                                    # «bộ ba về thiện»
_OGHA, _YOGA = P.gocchaka_title("dòng lũ"), P.gocchaka_title("ách")   # 3-06's clusters (termbase / pi-1)
_ASAVA = low(G3.TITLES["Āsavagocchakaṃ"])
VOCAB = {
    "SLIPS": [
        (r"\bGanthañceva ganthaniyaṃ akusalañca", "Ganthañceva ganthaniyañca akusalañca",
         "slip ganthaniyaṃ = ganthaniyañca in «Ganthañceva … akusalañca» (^7-41-26), rendered as meant (as 4-06)"),
    ],
    "INLINE_NOTES": {
        "(saṃkhittaṃ, lokiyalokuttaragamanasadisaṃ)":                    # termbase lokiyalokuttaragamanasadisaṃ
            "(đã được tóm lược, giống như hướng đi của những gì thuộc thế gian và vượt thế gian)",
    },
    "NOTES": {
        "(Oghagocchakampi yogagocchakampi āsavagocchakakusalattikasadisaṃ.)":
            f"({_OGHA} và {low(_YOGA)} cũng giống như {_ASAVA} với {_KUS3}.)",
    },
}
CLOSINGS = {"Ganthagocchakakusalattikaṃ niṭṭhitaṃ.": f"{G.TITLES['Ganthagocchakaṃ']} với {_KUS3} đã hoàn tất."}
TITLES = {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"}
REUSED = [
    ("Oghagocchakaṃ", "Nhóm về dòng lũ", "1"),
    ("Yogagocchakaṃ", "Nhóm về ách", "1"),
]
NOTES_MD = RAILS_DIR / "notes-rails-4-07.md"
EXTRA = [
    ("Group frames used here (build_rails_4-03_vi.vara_note)", M.vara_rows([
        "(Sahajātavārepi …pe… pañhāvārepi sabbattha ekaṃ)",
        "(Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ vitthāretabbaṃ.)",
        "(Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ.)",
        "(Sahajātavāropi…pe… pañhāvāropi sabbattha vitthāretabbā.)",
    ])),
    ("Termbase notes (reported)", [
        ("lokiyalokuttaragamanasadisaṃ (note)", "termbase «giống như hướng đi của những gì thuộc thế gian và vượt thế "
         "gian»"),
        ("Gantha cluster with the kusala triplet (closing)", "«Nhóm về nút thắt với bộ ba về thiện đã hoàn tất.» (3-05's "
         "cluster title, 4-02's «với»)"),
        ("Nogantho (positive pair member)", "«không phải là nút thắt» (3-05; termbase «không phải loại …» is the "
         "paccanīya form): decision-level"),
    ]),
]


def make_engine():
    E = M.MultiDukatika("4-07", make_pairs(), M.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    M.check_titles(E)
    return E


def notes_md(E):
    return M.multi_notes(E, NAME, "4-07-dukatika-ganthaduka", M.group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-07", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
