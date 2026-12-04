"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-05-dukatika-asavaduka (the āsava cluster's six pairs with the
kusala triplet). The engine is build_rails_4-03_vi.MultiDukatika (4-02's Dukatika with several pairs; read-only,
importlib); the members are 3-03's (build_rails_3-03_vi, the gocchaka setter, read-only).

usage: python -I -X utf8 -B build_rails_4-05_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-05_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__4_05")    # the group module (read-only)
S, D, P = M.S, M.D, M.P
cap, low = S.cap, S.low
G = M.load_builder("3-03")                                          # āsava cluster members (read-only)

NAME = "4-05-dukatika-asavaduka.md"
PALIS = ["Āsava", "Sāsava", "Āsavasampayutta", "Āsavasāsava", "Āsavaāsavasampayutta", "Āsavavippayuttasāsava"]


def make_pairs():
    return M.gocchaka_dpairs(G.PAIRS, "āsav", "sāsav", "anāsav", PALIS)


_TB = M.TR.T1
VOCAB = {
    "SLIPS": [
        (r"\bsāsavoca\b", "sāsavo ca", "missing space in «āsavo ceva sāsavoca» (^7-39-36), rendered as meant"),
    ],
    "INLINE_NOTES": {
        "(majjhe tiṇṇaṃ sahajātādhipati labbhati)":                      # termbase majjhe «ở giữa», labbhati
            f"(trong ba câu hỏi ở giữa có thể có {_TB.SUBKIND['sahajātādhipati']})",
    },
}
CLOSINGS = {"Āsavagocchakaṃ niṭṭhitaṃ.": f"{G.TITLES['Āsavagocchakaṃ']} đã hoàn tất."}
TITLES = {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"}
REUSED = [
    ("Āsavagocchakaṃ", "Nhóm về ô nhiễm", "1"),
]
NOTES_MD = RAILS_DIR / "notes-rails-4-05.md"
EXTRA = [
    ("Group frames used here (build_rails_4-03_vi.vara_note)", M.vara_rows([
        "(Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ.)",
        "(Sahajātavāropi…pe… sampayuttavāropi sabbattha vitthāretabbo.)",
        "(Saṃkhittaṃ. Sahajātavārepi paccayavārepi…pe… pañhāvārepi sabbattha ekaṃ.)",
        "(Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi vitthāretabbā.)",
        "(saṃkhittaṃ. Paccanīyaṃ. Sahajātavārepi…pe… sampayuttavārepi sabbattha dve)",
        "(Sahajātavāropi…pe… pañhāvāropi vitthāretabbo.)",
    ])),
    ("Termbase notes (reported)", [
        ("majjhe tiṇṇaṃ (note)", "«trong ba câu hỏi ở giữa» (termbase majjhe «ở giữa»; «câu hỏi» for the cases, as "
         "pañhā; no entry for tiṇṇaṃ here)"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("(Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi vitthāretabbā.) (^7-39-35)",
         "the usual «paṭiccavārasadisā» missing: translated as written"),
        ("nakamme…pe… namagge ekaṃ / kamme…pe… magge cattāri (^7-39-17, ^7-39-18)", "a locative cut before its "
         "count: kept"),
    ]),
]


def make_engine():
    E = M.MultiDukatika("4-05", make_pairs(), M.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    M.check_titles(E)
    return E


def notes_md(E):
    return M.multi_notes(E, NAME, "4-05-dukatika-asavaduka", M.group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-05", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
