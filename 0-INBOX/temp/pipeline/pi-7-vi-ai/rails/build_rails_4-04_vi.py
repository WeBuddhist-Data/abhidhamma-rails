"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-04-dukatika-sappaccayaduka (the cūḷantara pairs with the kusala
triplet). The engine is build_rails_4-03_vi.MultiDukatika (4-02's Dukatika with several pairs; read-only, importlib);
the members are 3-02's (build_rails_3-02_vi, read-only).

usage: python -I -X utf8 -B build_rails_4-04_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-04_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__4_04")    # the group module (read-only)
S, D, P = M.S, M.D, M.P
cap, low = S.cap, S.low
C2 = M.load_builder("3-02")                                         # cūḷantara members (read-only)
_PD = {pd.title: pd for pd in C2.PAIRS}

NAME = "4-04-dukatika-sappaccayaduka.md"


def _a(title, pali, sa, sb):
    pd = _PD[title]
    return M.DPair(pali, pd.topic, [M.side_a(pd.a, sa), M.side_a(pd.b, sb)])


def make_pairs():
    rupi = _PD["Rūpīdukaṃ"]
    kv = _PD["Kenaciviññeyyadukaṃ"]
    return [
        _a("Sappaccayadukaṃ", "Sappaccaya", "sappaccay", "appaccay"),
        _a("Saṅkhatadukaṃ", "Saṅkhata", "saṅkhat", "asaṅkhat"),
        _a("Sanidassanadukaṃ", "Sanidassana", "sanidassan", "anidassan"),
        _a("Sappaṭighadukaṃ", "Sappaṭigha", "sappaṭigh", "appaṭigh"),
        M.DPair("Rūpī", rupi.topic, [M.side_from(rupi.a, {"aṃ": "rūpiṃ", "o": "rūpī", "assa": "rūpissa"}),
                                     M.side_from(rupi.b, {"aṃ": "arūpiṃ", "o": "arūpī", "assa": "arūpissa"})]),
        _a("Lokiyadukaṃ", "Lokiya", "lokiy", "lokuttar"),
        M.DPair("Kenaciviññeyya", kv.topic, [M.side_a(kv.a, "kenaci viññeyy"), M.side_a(kv.b, "kenaci naviññeyy")]),
    ]


_KT_P, _KT = D._KT_P, D._KT
_TERM = "thuật ngữ"                                             # (4-02: a member named alone in a note)
_KUS = D.TRIPLETS[0].members                                    # kusala / akusala / abyākata (1-01)
_KV = _PD["Kenaciviññeyyadukaṃ"].a.vi


def _kv(tm):
    return D.combined_vi(_KV, tm.vi)


VOCAB = {
    "NOTES": {
        "(Appaccayampi asaṅkhatampi sanidassanampi na labbhati.)":
            f"({cap(_TERM)} {_PD['Sappaccayadukaṃ'].b.vi}, {_TERM} {_PD['Saṅkhatadukaṃ'].b.vi} và {_TERM} "
            f"{_PD['Sanidassanadukaṃ'].a.vi} đều không thể có.)",                       # termbase labbhati
        f"({_KT_P} Kenaci viññeyyaṃ akusalampi kenaci viññeyyaṃ abyākatampi kenaci viññeyyakusalasadisaṃ "
        "vitthāretabbaṃ)":
            f"({_KT} {cap(_TERM)} {_kv(_KUS[1])} và {_TERM} {_kv(_KUS[2])} cũng nên được trình bày chi tiết giống như "
            f"{_TERM} {_kv(_KUS[0])})",
    },
    "INLINE_NOTES": {
        "(saṃkhittaṃ. Sappaccayasadisaṃ vitthāretabbaṃ)":
            "(đã được tóm lược. Nên được trình bày chi tiết giống như phần về những gì có điều kiện)",  # termbase
    },
}
TITLES = {"1-2. Kusalākusalapadaṃ": f"1-2. {M.KUS_AKUS}", "1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"}
CLOSINGS = {"Cūḷantaradukaṃ niṭṭhitaṃ.": f"{C2.TITLES['Cūḷantaradukaṃ']} đã hoàn tất."}
REUSED = [
    ("Cūḷantaradukaṃ", "Bộ đôi xen giữa nhỏ", "1"),
]
NOTES_MD = RAILS_DIR / "notes-rails-4-04.md"
EXTRA = [
    ("Termbase notes (reported)", [
        ("Kenaciviññeyyaduka-kusalattikaṃ (heading)", "«Bộ đôi về những gì có thể được một loại thức nào đó nhận biết "
         "với bộ ba về thiện» (3-02's pair title, APPROVED §6; the termbase fragment «… một loại thức nào đó có thể "
         "nhận biết»): misfit, kept byte-identical with 3-02"),
        ("sappaccayasadisaṃ (note)", "«giống như phần về những gì có điều kiện» (termbase)"),
        ("Appaccayampi … na labbhati / Kenaci viññeyyaṃ akusalampi … (notes)", "a member named alone = «thuật ngữ "
         "<member>» (4-02's Imamhi dukatike note)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Pañhāvāra blocks with no «Pañhāvāro» heading (^7-38-5, ^7-38-11, ^7-38-41 …)", "rendered as the Pañhāvāra "
         "frame they are"),
        ("(Saṃkhittaṃ). (^7-38-1)", "the full stop after the note kept as the Pāli has it"),
    ]),
]


def make_engine():
    E = M.MultiDukatika("4-04", make_pairs(), M.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    M.check_titles(E, fragment_misfits=("Kenaciviññeyya",))
    return E


def notes_md(E):
    return M.multi_notes(E, NAME, "4-04-dukatika-sappaccayaduka", M.group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-04", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
