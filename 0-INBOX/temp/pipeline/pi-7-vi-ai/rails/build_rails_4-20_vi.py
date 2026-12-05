"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-20-tikaduka-dassanenapahatabbaduka (the kusala triplet with the
piṭṭhi pairs dassanena pahātabba … niyata). The engine is build_rails_4-16_vi.GroupTikaduka (4-15's Tikaduka with
4-03's note handlers; read-only, importlib); the members are 4-01's (build_rails_4-01_vi, the piṭṭhi pairs,
read-only).

usage: python -I -X utf8 -B build_rails_4-20_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-20_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = _load("build_rails_4-16_vi.py", "build_rails_4_16_vi__4_20")    # the group module (read-only)
S, K, P, TR = G.S, G.K, G.P, G.TR
cap, low = S.cap, S.low
C1 = G.load_builder("4-01")                                         # piṭṭhi pair members (read-only)
_PD = {pd.title: pd for pd in C1.PAIRS}

NAME = "4-20-tikaduka-dassanenapahatabbaduka.md"
_KUS = K.triplets("kusala")
TITLES_4_01 = ["Dassanenapahātabbadukaṃ", "Bhāvanāyapahātabbadukaṃ", "Dassanenapahātabbahetukadukaṃ",
               "Bhāvanāyapahātabbahetukadukaṃ", "Savitakkadukaṃ", "Savicāradukaṃ", "Sappītikadukaṃ",
               "Pītisahagatadukaṃ", "Sukhasahagatadukaṃ", "Upekkhāsahagatadukaṃ", "Kāmāvacaradukaṃ",
               "Rūpāvacaradukaṃ", "Arūpāvacaradukaṃ", "Pariyāpannadukaṃ", "Niyyānikadukaṃ", "Niyatadukaṃ"]


def make_blocks():
    return G.pair_blocks([_PD[t] for t in TITLES_4_01], [low(t) for t in TITLES_4_01])


def _pf(title):
    return low(P.pair_title(_PD[title].topic))


_TERM = "thuật ngữ"                                                 # termbase atītasadisaṃ «giống như thuật ngữ …»
VOCAB = {
    "INLINE_NOTES": {
        # «kusala-savitakka» = the combined category «thiện, có sự hướng tâm» (THE JOIN) named alone: «thuật ngữ …»
        "(kusalasavitakkasadisaṃ)":
            f"(giống như {_TERM} {K.tikaduka_vi(_KUS[0].members[0].vi, _PD['Savitakkadukaṃ'].a.vi)})",
        "(rūpāvacaradukasadisaṃ)": f"(giống như {_pf('Rūpāvacaradukaṃ')})",   # (termbase kilesadukasadisaṃ pattern)
    },
    "HEADINGS": G.adi_heading("1-90-92.", _KUS[0], "pītisahagatādidukāni", _pf("Pītisahagatadukaṃ")),
}
TITLES = {}
CLOSINGS = {}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-4-20.md"
EXTRA = [
    ("Termbase notes (reported)", [
        ("kusalasavitakkasadisaṃ (note)", "«giống như thuật ngữ thiện, có sự hướng tâm» (no entry; the combined "
         "category named alone «thuật ngữ …», as 4-04 / 4-10's notes)"),
        ("rūpāvacaradukasadisaṃ (note)", "«giống như bộ đôi về những gì thuộc cõi hình sắc» (no entry; termbase "
         "arūpāvacaradukasadisaṃ «giống như bộ đôi về những gì thuộc cõi không hình sắc»)"),
        ("pītisahagatādidukāni (heading)", "«bộ đôi về những gì có sự hân hoan đi kèm và các mục khác» (no entry; "
         "termbase saññojanādidukāni pattern)"),
        ("nadassanena / nabhāvanāya pahātabba (pair members)", "4-01's «không cần dứt bỏ bằng …» (APPROVED §6 «không "
         "phải loại …» is the paccanīya form)"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Akusalo kāmāvacaro dhammo kusalassa kāmāvacarassa dhammassa hetupaccayena paccayo… tīṇi. (^7-54-30)",
         "an unwholesome root conditioning a wholesome state by root condition (akusalassa expected?): kept"),
        ("… avigate nava. (Saṃkhittaṃ.) (Sahajātavārampi…pe… pañhāvārampi vitthāretabbaṃ.) (^7-54-7)", "kept"),
        ("(saṃkhittaṃ.) (Sahajātavārampi…pe… pañhāvārampi evaṃ vitthāretabbaṃ). (^7-54-51, ^7-54-52)", "kept"),
        ("Kusalaṃ naupekkhāsahagataṃ dhammaṃ paṭicca… (saṃkhittaṃ). (^7-54-27)", "the six members cut after "
         "«paṭicca»: each «tùy thuộc vào hiện tượng thiện, ……»"),
    ]),
]


FRAGMENT_MISFITS = ("Bhāvanāyapahātabbadukaṃ",)   # termbase gap (no Bhāvanāyapahātabbaduka): 4-01's topic (as 4-13)


def make_engine():
    E = G.GroupTikaduka("4-20", make_blocks(), G.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    G.check_titles(E, fragment_misfits=tuple(_PD[t].topic for t in FRAGMENT_MISFITS))
    return E


def notes_md(E):
    return G.group_notes(E, NAME, "4-20-tikaduka-dassanenapahatabbaduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-20", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
