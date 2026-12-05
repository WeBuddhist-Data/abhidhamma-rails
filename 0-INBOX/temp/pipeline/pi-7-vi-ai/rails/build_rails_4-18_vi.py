"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-18-tikaduka-sarammanaduka (the kusala triplet with the mahantara
pairs, and the upādāna cluster cut). The engine is build_rails_4-16_vi.GroupTikaduka (4-15's Tikaduka with 4-03's
note handlers; read-only, importlib); the members are 3-09's (build_rails_3-09_vi) and 3-10's (build_rails_3-10_vi),
read-only.

usage: python -I -X utf8 -B build_rails_4-18_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-18_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = _load("build_rails_4-16_vi.py", "build_rails_4_16_vi__4_18")    # the group module (read-only)
S, K, P, TR, M = G.S, G.K, G.P, G.TR, G.M
cap, low = S.cap, S.low
C9 = G.load_builder("3-09")                                         # mahantara members (read-only)
C10 = G.load_builder("3-10")                                        # upādāna cluster members (read-only)
_PD = {pd.title: pd for pd in C9.PAIRS}

NAME = "4-18-tikaduka-sarammanaduka.md"
_KUS = K.triplets("kusala")
ROWS = [   # (3-09 pair title, the pair word of the combined heading)
    ("Sārammaṇadukaṃ", "sārammaṇadukaṃ"), ("Cittadukaṃ", "cittadukaṃ"), ("Cetasikadukaṃ", "cetasikadukaṃ"),
    ("Cittasampayuttadukaṃ", "cittasampayuttadukaṃ"), ("Cittasaṃsaṭṭhadukaṃ", "cittasaṃsaṭṭhadukaṃ"),
    ("Cittasamuṭṭhānadukaṃ", "cittasamuṭṭhānadukaṃ"), ("Cittasahabhūdukaṃ", "cittasahabhūdukaṃ"),
    ("Cittānuparivattidukaṃ", "cittānuparivattidukaṃ"),
    ("Cittasaṃsaṭṭhasamuṭṭhānadukaṃ", "cittasaṃsaṭṭhasamuṭṭhānadukaṃ"),
    ("Cittasaṃsaṭṭhasamuṭṭhānasahabhūdukaṃ", "cittasaṃsaṭṭhasamuṭṭhānasahabhūdukaṃ"),
    ("Cittasaṃsaṭṭhasamuṭṭhānānuparivattidukaṃ", "cittasaṃsaṭṭhasamuṭṭhānānuparivattidukaṃ"),
    ("Ajjhattikadukaṃ", "ajjhattikadukaṃ"),
]
_UPADA = _PD["Upādādukaṃ"]
_UPADINNA = _PD["Upādinnadukaṃ"]


def _ind(w):
    """«upādā» is indeclinable (3-09 has only its nominative): the same word in every slot, «upādā ca» in a list
    («Kusalaṃ noupādā ca abyākataṃ noupādā ca dhammaṃ», ^7-52-24)."""
    return {"aṃ": [w], "añca": [w + " ca"], "o": [w], "assa": [w]}


def make_blocks():
    out = [K.TikadukaBlock(pali, _PD[t].topic, [K.tside(_PD[t].a, G.pada_of(_PD[t].a)),
                                                 K.tside(_PD[t].b, G.pada_of(_PD[t].b))], _KUS) for t, pali in ROWS]
    out.append(K.TikadukaBlock("upādādukaṃ", _UPADA.topic, [G.side_forms(_UPADA.a, "Upādāpadaṃ", _ind("upādā")),
                                                            G.side_forms(_UPADA.b, "Noupādāpadaṃ", _ind("noupādā"))],
                               _KUS))
    out += G.pair_blocks([_UPADINNA], ["upādinnadukaṃ"])
    # named in the cut cluster (^7-52-35); 3-10's keys «upa» / «noupa» are 3-09's upādā keys too: rekeyed
    out += G.pair_blocks([C10.PAIRS[0]], ["upādānadukaṃ"], prefix="ud_")
    return out


_T1 = TR.T1
_V = S.VARA
_UPG = low(C10.TITLES["Upādānagocchakaṃ"])                          # «nhóm về sự bám víu» (termbase)


def _pf(title):
    return low(P.pair_title(_PD[title].topic))


VOCAB = {
    "INLINE_NOTES": {
        "(sabbattha ekaṃ. Saṃkhittaṃ.)": "(ở mọi chỗ đều có một. Đã được tóm lược.)",   # (4-03 «(sabbattha ekaṃ)»)
        # («-vārampi … evaṃ vitthāretabbaṃ»: the group's TIKA_GROUP_NOTES)
        "(upādānagocchakaṃ vitthāretabbaṃ)": f"({_UPG} nên được trình bày chi tiết)",   # termbase vitthāretabbaṃ
    },
    "HEADINGS": {
        # termbase «điều kiện gốc rễ điều kiện cùng sinh và các mục khác» (the comma between the names as 4-03 / 4-15)
        "Hetusahajātapaccayādi": (f"{cap(TR.T1.cond_heading_name('Hetu'))}, {TR.T1.cond_heading_name('sahajāta')} và "
                                  "các mục khác"),
        **G.adi_heading("1-58-65.", _KUS[0], "cittasampayuttādidukāni", _pf("Cittasampayuttadukaṃ")),
        **G.adi_heading("1-69-74.", _KUS[0], "upādānādidukāni", low(P.pair_title(C10.PAIRS[0].topic))),
    },
}
TITLES = {}
CLOSINGS = {
    **G.closing(_KUS[0], "mahantaradukaṃ", low(C9.TITLES["Mahantaradukaṃ"])),
    **G.closing(_KUS[0], "upādānagocchakaṃ", _UPG),
}
REUSED = [
    ("Mahantaradukaṃ", "Bộ đôi xen giữa lớn", "1"),
    ("Upādānagocchakaṃ", "Nhóm về sự bám víu", "1"),
]
NOTES_MD = RAILS_DIR / "notes-rails-4-18.md"
EXTRA = [
    ("Closings", list(CLOSINGS.items())),
    ("Termbase notes (reported)", [
        ("Hetusahajātapaccayādi (heading)", "«Điều kiện gốc rễ, điều kiện cùng sinh và các mục khác» (termbase, with "
         "a comma between the two names; 4-03 / 4-15 «Hetu-ārammaṇapaccayādi» has «… và các điều kiện khác», no "
         "termbase entry)"),
        ("cittasampayuttādidukāni / upādānādidukāni (headings)", "«bộ đôi về … và các mục khác» (no entries; termbase "
         "saññojanādidukāni / hetvādidukāni)"),
        ("Kusalattika-cittadukaṃ (heading)", "«Bộ ba về thiện với bộ đôi về tâm» (3-09's topic «tâm»; no termbase "
         "Cittaduka entry, as 4-10)"),
        ("upādā / noupādā (indeclinable)", "3-09's members «phái sinh» / «không phải là phái sinh» in every slot"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Kusalo citto dhammo … ārammaṇapaccayena paccayo (saṃkhittaṃ). (^7-52-7)", "a Pañhāvāra line under the "
         "vāra headings: rendered as the Pañhāvāra frame it is (4-15's panha_state)"),
        ("Āhāre ekaṃ, indriye atthiyā avigate ekaṃ (^7-52-23)", "several locatives sharing one number (coordinator: "
         "«trường hợp …» repeated)"),
    ]),
]
FRAGMENT_MISFITS = (_PD["Cittadukaṃ"].topic,)                       # (4-10: no Cittaduka entry; 3-09's «tâm»)


def make_engine():
    E = G.GroupTikaduka("4-18", make_blocks(), G.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    G.check_titles(E, fragment_misfits=FRAGMENT_MISFITS, named_only=(C10.PAIRS[0].topic,))
    return E


def notes_md(E):
    return G.group_notes(E, NAME, "4-18-tikaduka-sarammanaduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-18", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
