"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-14-dukatika-saranaduka (the saraṇa pair with the triplets vedanā …
sanidassana). The engine is build_rails_4-03_vi.MultiDukatika (4-02's Dukatika with several pairs; read-only,
importlib); the members are 4-01's saraṇa pair (build_rails_4-01_vi) and 4-02's TRIPLETS (read-only); the kusalattika
Pañhāvāra note 4-15's.

usage: python -I -X utf8 -B build_rails_4-14_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-14_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__4_14")    # the group module (read-only)
S, D, P = M.S, M.D, M.P
cap, low = S.cap, S.low
F = M.load_builder("4-01")                                          # the saraṇa pair (read-only)
K = _load("build_rails_4-15_vi.py", "build_rails_4_15_vi__4_14")    # tikaduka setter: its Pañhāvāra note (read-only)
SAR = F.PITTHI["Saraṇadukaṃ"]

NAME = "4-14-dukatika-saranaduka.md"
TRIPLET_KEYS = [   # (4-02 TRIPLETS key, the Pāli word of this chapter's headings where it abbreviates the triplet)
    ("vedana", None), ("vipaka", None), ("upadinna", None), ("sankilittha", None), ("vitakka", None),
    ("piti", None), ("dassana", None), ("dassanahetuka", None), ("acaya", None), ("sekkha", None), ("paritta", None),
    ("parittarammana", None), ("hina", None), ("micchatta", "micchattattikaṃ"), ("maggarammana", None),
    ("uppanna", None), ("atita", None), ("atitarammana", None), ("ajjhatta", None), ("ajjhattarammana", None),
    ("sanidassana", "sanidassanattikaṃ"),
]


def side_pf(pm):
    """A side from a 4-01 final-pair member (3-01's compound: one surface per ending)."""
    return M.side_from(pm, {e: pm.pforms[e][0] for e in ("aṃ", "o", "assa")})


def make_pairs():
    trs = [M.triplet(k, p) for k, p in TRIPLET_KEYS]
    return [M.DPair("Saraṇa", SAR.topic, [side_pf(SAR.a), side_pf(SAR.b)], trs)]


_T1 = M.TR.T1
_KT_PV = K.TIKADUKA_NOTES["(Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ.)"]            # (4-15)


def _cnt(stems):
    return ", ".join(f"{_T1.count_place(st, False)} có một" for st in stems)


VOCAB = {
    "INLINE_NOTES": {
        "(Sabbattha vitthāretabbaṃ.)": "(Ở mọi chỗ đều nên được trình bày chi tiết.)",   # (= 5-01, 5-07, 5-09)
        "(aññamaññe ekaṃ, nissaye ekaṃ, atthiyā ekaṃ, avigate ekaṃ. Saṃkhittaṃ)":
            f"({_cnt(['aññamañña', 'nissaya', 'atthi', 'avigata'])}. Đã được tóm lược)",
        "(Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ.)": _KT_PV,           # (4-15's note)
    },
    "HEADINGS": {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"},          # (italic, as 4-09)
}
TITLES = {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"}
_DKT = "Dhammānulome dukatikapaṭṭhānaṃ"
CLOSINGS = {}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-4-14.md"
EXTRA = [
    ("Group frames used here (build_rails_4-03_vi.vara_note)", M.vara_rows([
        "(saṃkhittaṃ. Sahajātavāropi…pe… pañhāvāropi sabbattha vitthāretabbā)",
        "(saṃkhittaṃ. Sahajātavārepi…pe… pañhāvārepi vitthāretabbo)",
        "(Sahajātavārepi…pe… pañhāvārepi sabbattha vitthāretabbo.)",
    ])),
    ("Termbase notes (reported)", [
        ("Saraṇaduka-micchattattikaṃ / -sanidassanattikaṃ (headings)", "the triplet named short: 4-02's titles «bộ ba về "
         "những gì cố định theo hướng sai lầm» / «… thấy được và có tính va chạm» (one Vietnamese title)"),
        ("araṇo (pair member)", "4-01's «không có xung đột»"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Saraṇaṃ nevadassanena … pahātabbahetukaṃ dhammaṃ paṭicca araṇo … (^7-48-33)", "saraṇa → araṇa as written"),
        ("Araṇaṃ bahiddhā dhammaṃ … hetupaccayā. (^7-48-66, no case count)", "kept"),
    ]),
]


def make_engine():
    E = M.MultiDukatika("4-14", make_pairs(), M.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    T = E.T
    # «Dhammānulome dukatikapaṭṭhānaṃ niṭṭhitaṃ.» (the end of the dukatika book): 4-02's heading + «đã hoàn tất.»
    T.CLOSING_X[f"{_DKT} niṭṭhitaṃ."] = f"{T.H_EXTRA[_DKT]} đã hoàn tất."
    M.check_titles(E)
    return E


def notes_md(E):
    return M.multi_notes(E, NAME, "4-14-dukatika-saranaduka", M.group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-14", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
