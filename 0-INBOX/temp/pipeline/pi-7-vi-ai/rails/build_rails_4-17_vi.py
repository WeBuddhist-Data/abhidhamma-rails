"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-17-tikaduka-asavaduka (the kusala triplet with the āsava
cluster's six pairs). The engine is build_rails_4-16_vi.GroupTikaduka (4-15's Tikaduka with 4-03's note handlers;
read-only, importlib); the members are 3-03's (build_rails_3-03_vi, the gocchaka setter, read-only), the other
clusters' members named in the closing lines 3-04 … 3-08's.

usage: python -I -X utf8 -B build_rails_4-17_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-17_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = _load("build_rails_4-16_vi.py", "build_rails_4_16_vi__4_17")    # the group module (read-only)
S, K, P, TR = G.S, G.K, G.P, G.TR
cap, low = S.cap, S.low
C3 = G.load_builder("3-03")                                         # āsava cluster members (read-only)
C4, C5, C6, C7, C8 = (G.load_builder(c) for c in ("3-04", "3-05", "3-06", "3-07", "3-08"))

NAME = "4-17-tikaduka-asavaduka.md"
PALIS = ["āsavadukaṃ", "sāsavadukaṃ", "āsavasampayuttadukaṃ", "āsavasāsavadukaṃ", "āsavaāsavasampayuttadukaṃ",
         "āsavavippayuttasāsavadukaṃ"]
_KUS = K.triplets("kusala")
_PARA = C8.PAIRS[0]                                                 # Parāmāsadukaṃ (3-08): «Kusalaṃ noparāmāsaṃ …»


def make_blocks():
    # the parāmāsa pair named once in the closing lines (^7-51-34): 3-08's members in the same slots
    return G.pair_blocks(C3.PAIRS, PALIS) + G.pair_blocks([_PARA], ["parāmāsadukaṃ"])


_AK = K.tikaduka_vi(_KUS[0].members[1].vi, "{}")                    # «bất thiện, {}» (THE JOIN)


def _x(pd):
    return pd.a.vi                                                   # the X member («là xiềng xích» …)


_V = S.VARA
VOCAB = {
    "SLIPS": [
        (r"\bāmammaṇe\b", "ārammaṇe", "slip āmammaṇe = ārammaṇe (^7-51-14)"),
    ],
    "INLINE_NOTES": {
        "(Āsavagocchakasadisaṃ.)": f"(Giống như {low(C3.TITLES['Āsavagocchakaṃ'])}.)",   # termbase Āsavagocchakaṃ
    },
    "EXACT": {
        # the other clusters' X members cut after the first (3-04 … 3-07's members; THE JOIN; the verb cut by …pe…
        # keeps its place, the cut objects bare as 1-02's FRAG)
        "Akusalaṃ saññojanaṃ dhammaṃ paṭicca… akusalaṃ ganthaṃ… oghaṃ… yogaṃ… nīvaraṇaṃ….":
            f"Tùy thuộc vào hiện tượng {_AK.format(_x(C4.PAIRS[0]))}… hiện tượng {_AK.format(_x(C5.PAIRS[0]))}… "
            f"{_x(C6.PAIRS[0])}… {_x(C6.PAIRS[1])}… {_x(C7.PAIRS[0])}…",
        # «diṭṭhi» = «quan điểm» (termbase diṭṭhi / diṭṭhiṃ); the Paṭiccavāra lead «Tùy thuộc vào … mà … sinh khởi»
        # with «na» «không» (pi-2 rails «na uppajjati» «không sinh khởi»)
        "Diṭṭhiṃ paṭicca diṭṭhi na uppajjati.": "Tùy thuộc vào quan điểm mà quan điểm không sinh khởi.",
    },
    "HEADINGS": G.adi_heading("1-20-54.", _KUS[0], "saññojanādidukāni",          # termbase saññojanādidukāni
                              low(P.pair_title(C4.PAIRS[0].topic))),
}
TITLES = {}
CLOSINGS = {
    **G.closing(_KUS[0], "āsavagocchakaṃ", low(C3.TITLES["Āsavagocchakaṃ"])),
    # «Kusalattike cha gocchakaṃ niṭṭhitaṃ.»: termbase kusalattike «bộ ba về thiện» (locative «trong …», as 4-15's
    # «trong bộ ba về thiện»), cha «sáu», gocchaka «nhóm»
    "Kusalattike cha gocchakaṃ niṭṭhitaṃ.": f"Trong {_KUS[0].vi_title}, {TR.T1.num_vi('cha')} nhóm đã hoàn tất.",
}
REUSED = [
    ("Āsavagocchakaṃ", "Nhóm về ô nhiễm", "1"),
]
NOTES_MD = RAILS_DIR / "notes-rails-4-17.md"
EXTRA = [
    ("Closings", list(CLOSINGS.items())),
    ("Termbase notes (reported)", [
        ("Āsavagocchakasadisaṃ (note)", "«Giống như nhóm về ô nhiễm» (termbase Āsavagocchakaṃ; «-sadisaṃ» «giống như» "
         "as termbase lokiyadukasadisaṃ)"),
        ("Kusalattike cha gocchakaṃ niṭṭhitaṃ.", "«Trong bộ ba về thiện, sáu nhóm đã hoàn tất.» (no termbase entry for "
         "the line; kusalattike «bộ ba về thiện», gocchakaṃ «nhóm»)"),
        ("1-20-54. Kusalattika-saññojanādidukāni (heading)", "«1-20-54. Bộ ba về thiện với bộ đôi về xiềng xích và các "
         "mục khác» (termbase saññojanādidukāni; 4-15's heading join)"),
        ("Diṭṭhiṃ paṭicca diṭṭhi na uppajjati.", "«Tùy thuộc vào quan điểm mà quan điểm không sinh khởi.» (termbase "
         "diṭṭhi / diṭṭhiṃ «quan điểm», paṭicca «tùy thuộc vào»)"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Akusalaṃ saññojanaṃ dhammaṃ paṭicca…pe… akusalaṃ ganthaṃ… oghaṃ… yogaṃ… nīvaraṇaṃ…. (^7-51-34)", "the other "
         "clusters' X members cut: each «… là X…» with the member of its finished chapter (3-04 … 3-07); the closing "
         "«….» rendered «…» (1-02's «Paṭisandhikkhaṇe….»)"),
        ("(Sahajātavārepi…pe… sampayuttavārepi pañhāvārepi sabbattha ekaṃ) (^7-51-1 …)", "4-03's vara_note: «(Trong mục "
         "về sự cùng sinh cũng… trong mục về sự gắn liền, trong mục hỏi đáp cũng ở mọi chỗ đều có một)»"),
        ("… avigate dasa (saṃkhittaṃ.) (^7-51-18)", "the full stop inside the note kept"),
        ("Pañhāvāra blocks with no «Pañhāvāro» heading (^7-51-5, ^7-51-9 …)", "rendered as the Pañhāvāra frame they "
         "are (4-15's panha_state)"),
    ]),
]


def make_engine():
    E = G.GroupTikaduka("4-17", make_blocks(), G.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    G.check_titles(E, named_only=(_PARA.topic,))
    return E


def notes_md(E):
    return G.group_notes(E, NAME, "4-17-tikaduka-asavaduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-17", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
