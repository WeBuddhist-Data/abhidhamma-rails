"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-08-dukatika-nivaranaduka (the nīvaraṇa cluster's six pairs with
the kusala triplet). The engine is build_rails_4-03_vi.MultiDukatika (4-02's Dukatika with several pairs; read-only,
importlib); the members, the cluster nouns and the kinds are 3-07's (build_rails_3-07_vi) with 3-03's cluster_vocab /
kinds_vocab / gocchaka_vocab (build_rails_3-03_vi, read-only).

usage: python -I -X utf8 -B build_rails_4-08_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-08_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__4_08")    # the group module (read-only)
S, D, P = M.S, M.D, M.P
cap, low = S.cap, S.low
G = M.load_builder("3-07")                                          # nīvaraṇa cluster members (read-only)
G3 = M.load_builder("3-03")                                         # the gocchaka setter (read-only)

NAME = "4-08-dukatika-nivaranaduka.md"
PALIS = ["Nīvaraṇa", "Nīvaraṇiya", "Nīvaraṇasampayutta", "Nīvaraṇanīvaraṇiya", "Nīvaraṇanīvaraṇasampayutta",
         "Nīvaraṇavippayuttanīvaraṇiya"]


def make_pairs():
    return M.gocchaka_dpairs(G.PAIRS, "nīvaraṇ", "nīvaraṇiy", "anīvaraṇiy", PALIS)


_KUS3 = D.TRIPLETS[0].vi_title
CLUSTER = M.TR.merge_vocab(G3.cluster_vocab(G.NIV), G3.kinds_vocab(G.KINDS, neuter=True))
_VIC, _UDD = G.KINDS["vicikicchānīvaraṇ"], G.KINDS["uddhaccanīvaraṇ"]   # 3-07 kinds
_KH = "các khối gắn liền"                                                  # 3-01 sampayuttake khandhe
VOCAB = M.TR.merge_vocab(CLUSTER, {
    # two kinds side by side with no «ca» (as 3-07's «… thinamiddhanīvaraṇaṃ uddhaccanīvaraṇaṃ …» «A, B»); with «ca»
    # three items «A, B và C» (3-01)
    "FIXED_NP": {"vicikicchānīvaraṇaṃ uddhaccanīvaraṇaṃ": f"{_VIC}, {_UDD}",
                 "vicikicchānīvaraṇañca uddhaccanīvaraṇañca sampayuttake ca khandhe": f"{_VIC}, {_UDD} và {_KH}"},
    "SLIPS": [
        (r"\bNīvaraṇañca nonīvaraṇañca akusalaṃ dhammaṃ", "Nīvaraṇaṃ akusalañca nonīvaraṇaṃ akusalañca dhammaṃ",
         "«Nīvaraṇañca nonīvaraṇañca akusalaṃ dhammaṃ» (^7-42-5): the two pair members joined before one triplet "
         "word, rendered as the usual slot list (same meaning)"),
        (r"\bNīvaraṇañceva nīvaraṇiyaṃ akusalañca", "Nīvaraṇañceva nīvaraṇiyañca akusalañca",
         "slip nīvaraṇiyaṃ = nīvaraṇiyañca in «Nīvaraṇañceva … akusalañca» (^7-42-25), as 4-06 / 4-07"),
        (r"\bpaṭicca nīvaraṇo ca nīvaraṇiyo ca akusalo", "paṭicca nīvaraṇo ceva nīvaraṇiyo ca akusalo",
         "slip «nīvaraṇo ca nīvaraṇiyo ca» = «nīvaraṇo ceva nīvaraṇiyo ca» (^7-42-25), rendered as meant"),
    ],
})
CLOSINGS = {"Nīvaraṇagocchakakusalattikaṃ niṭṭhitaṃ.": f"{G.TITLES['Nīvaraṇagocchakaṃ']} với {_KUS3} đã hoàn tất."}
TITLES = {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-4-08.md"
EXTRA = [
    ("Group frames used here (build_rails_4-03_vi.vara_note)", M.vara_rows([
        "(Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ)",
        "(Sahajātavārepi… sampayuttavārepi sabbattha nava.)",
        "(Sahajātavāropi…pe… pañhāvāropi vitthāretabbā)",
        "(Sahajātavārepi …pe… pañhāvārepi sabbattha vitthāretabbaṃ.)",
    ])),
    ("Termbase notes (reported)", [
        ("Nīvaraṇasampayuttaduka-kusalattikaṃ (heading)", "termbase gap (no Nīvaraṇasampayuttaduka / -dukaṃ entry): "
         "3-07's pair title «Bộ đôi về những gì gắn liền với chướng ngại» used"),
        ("Nonīvaraṇo (positive pair member)", "«không phải là chướng ngại» (3-07; termbase «không phải loại …» is the "
         "paccanīya form): decision-level"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
    ]),
]


def make_engine():
    E = M.MultiDukatika("4-08", make_pairs(), M.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    M.check_titles(E, fragment_misfits=("Nīvaraṇasampayutta",))        # termbase gap: no Nīvaraṇasampayutta entry
    return E


def notes_md(E):
    return M.multi_notes(E, NAME, "4-08-dukatika-nivaranaduka", M.group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-08", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
