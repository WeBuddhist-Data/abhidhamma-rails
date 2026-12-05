"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-09-dukatika-paramasaduka (the parāmāsa cluster's five pairs with
the kusala triplet). The engine is build_rails_4-03_vi.MultiDukatika (4-02's Dukatika with several pairs; read-only,
importlib); the members are 3-08's (build_rails_3-08_vi, read-only).

usage: python -I -X utf8 -B build_rails_4-09_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-09_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__4_09")    # the group module (read-only)
S, D, P = M.S, M.D, M.P
cap, low = S.cap, S.low
G = M.load_builder("3-08")                                          # parāmāsa cluster members (read-only)

NAME = "4-09-dukatika-paramasaduka.md"
PALIS = ["Parāmāsa", "Parāmaṭṭha", "Parāmāsasampayutta", "Parāmāsaparāmaṭṭha", "Parāmāsavippayuttaparāmaṭṭha"]


def make_pairs():
    return M.gocchaka_dpairs(G.PAIRS, "parāmās", "parāmaṭṭh", "aparāmaṭṭh", PALIS, which=(0, 1, 2, 3, 5))


_KUS3 = D.TRIPLETS[0].vi_title
_SK = M.TR.T1.SUBKIND
_num = M.TR.T1.num_vi


def _v(n):
    return M.vara_note(n, _num)[1:-1]


VOCAB = {
    "SLIPS": [
        (r"\bParāmāsañceva parāmaṭṭhaṃ akusalañca", "Parāmāsañceva parāmaṭṭhañca akusalañca",
         "slip parāmaṭṭhaṃ = parāmaṭṭhañca in «Parāmāsañceva … akusalañca» (^7-43-25), rendered as meant (as 4-06)"),
    ],
    "INLINE_NOTES": {
        "(majjhime ca ante ca ārammaṇādhipati)":                    # (4-05 «majjhe tiṇṇaṃ» «trong ba câu hỏi ở giữa»)
            f"(ở câu hỏi giữa và ở câu hỏi cuối, {_SK['ārammaṇādhipati']})",
    },
    "NOTES": {
        "(saṃkhittaṃ. Lokiyalokuttaradukasadisaṃ. Sahajātavāropi… pañhāvāropi vitthāretabbā.)":
            "(đã được tóm lược. Giống như bộ đôi về những gì thuộc thế gian và vượt thế gian. "
            + _v("(Sahajātavāropi… pañhāvāropi vitthāretabbā.)") + ")",      # termbase lokiyalokuttaragamanasadisaṃ
        "(saṃkhittaṃ. Lokiyadukasadisaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)":
            "(đã được tóm lược. Giống như bộ đôi về thế gian. "                    # termbase lokiyadukasadisaṃ
            + _v("(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)") + ")",
    },
    "HEADINGS": {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"},
}
CLOSINGS = {"Parāmāsagocchakakusalattikaṃ niṭṭhitaṃ.": f"{G.TITLES['Parāmāsagocchakaṃ']} với {_KUS3} đã hoàn tất."}
TITLES = {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-4-09.md"
EXTRA = [
    ("Group frames used here (build_rails_4-03_vi.vara_note)", M.vara_rows([
        "(Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ.)",
        "(Sahajātavārampi…pe… sampayuttavārampi vitthāretabbaṃ.)",
        "(Sahajātavāropi …pe… pañhāvāropi vitthāretabbā.)",
    ])),
    ("Termbase notes (reported)", [
        ("Parāmāsaduka-kusalattikaṃ (heading)", "termbase gap (no Parāmāsaduka / Parāmāsadukaṃ entry): 3-08's pair "
         "title «Bộ đôi về sự hiểu sai lệch» used"),
        ("Lokiyalokuttaradukasadisaṃ (note)", "«giống như bộ đôi về những gì thuộc thế gian và vượt thế gian» (no entry; "
         "the pair is 3-02's Lokiyadukaṃ «bộ đôi về thế gian», named here by its two members as termbase "
         "lokiyalokuttaragamanasadisaṃ)"),
        ("majjhime ca ante ca (note)", "«ở câu hỏi giữa và ở câu hỏi cuối» (no entry)"),
        ("Noparāmāso (positive pair member)", "«không phải là sự hiểu sai lệch» (3-08; termbase «không phải loại …» is "
         "the paccanīya form): decision-level"),
    ]),
]


def make_engine():
    E = M.MultiDukatika("4-09", make_pairs(), M.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    M.check_titles(E, fragment_misfits=("Parāmāsa",))                  # termbase gap (3-08's topic used)
    return E


def notes_md(E):
    return M.multi_notes(E, NAME, "4-09-dukatika-paramasaduka", M.group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-09", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
