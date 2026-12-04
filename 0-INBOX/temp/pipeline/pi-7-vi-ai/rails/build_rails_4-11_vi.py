"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-11-dukatika-upadanaduka (the upādāna cluster's six pairs with the
kusala triplet). The engine is build_rails_4-03_vi.MultiDukatika (4-02's Dukatika with several pairs; read-only,
importlib); the members are 3-10's (build_rails_3-10_vi, read-only).

usage: python -I -X utf8 -B build_rails_4-11_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-11_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__4_11")    # the group module (read-only)
S, D, P = M.S, M.D, M.P
cap, low = S.cap, S.low
G = M.load_builder("3-10")                                          # upādāna cluster members (read-only)

NAME = "4-11-dukatika-upadanaduka.md"
PALIS = ["Upādāna", "Upādāniya", "Upādānasampayutta", "Upādānaupādāniya", "Upādānaupādānasampayutta",
         "Upādānavippayuttaupādāniya"]


def make_pairs():
    return M.gocchaka_dpairs(G.PAIRS, "upādān", "upādāniy", "anupādāniy", PALIS)


_KUS3 = D.TRIPLETS[0].vi_title
_SK = M.TR.T1.SUBKIND
_num = M.TR.T1.num_vi
_NOU = G.PAIRS[0].b.vi                                            # «không phải là sự bám víu» (3-10)
_SAMP, _VIPP = G.PAIRS[2].a.vi, G.PAIRS[2].b.vi                   # «gắn liền / không gắn liền với sự bám víu»
_LOK = "bộ đôi về thế gian"                                       # termbase lokiyadukasadisaṃ / Lokiyaduka
_LOKL = "bộ đôi về những gì thuộc thế gian và vượt thế gian"      # (4-09 Lokiyalokuttaradukasadisaṃ)
_UD = D.pair_fragment(G.PAIRS[0].topic)                           # «bộ đôi về sự bám víu»


def _v(n):
    return M.vara_note(n, _num)[1:-1]


_VR = "(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)"
VOCAB = {
    "SLIPS": [
        (r"\bUpādānañceva upādāniyaṃ akusalañca", "Upādānañceva upādāniyañca akusalañca",
         "slip upādāniyaṃ = upādāniyañca in «Upādānañceva … akusalañca» (^7-45-22), rendered as meant (as 4-06)"),
        (r"\bUpādānañceva upādānasampayuttaṃ akusalañca", "Upādānañceva upādānasampayuttañca akusalañca",
         "slip upādānasampayuttaṃ = upādānasampayuttañca (^7-45-26), rendered as meant (as 4-06)"),
    ],
    "INLINE_NOTES": {
        "(noupādānamūlake tīṇi, sahajātādhipati)":                      # (3-01 «(hetumūlake tīṇi)»)
            f"(trong chuỗi khởi đầu bằng hiện tượng {_NOU} có ba, {_SK['sahajātādhipati']})",
        "(noupādānamūlake)": f"(trong chuỗi khởi đầu bằng hiện tượng {_NOU})",
        "(upādānasampayuttamūlake tīṇi, sahajātādhipati, upādānavippayutte ekaṃ)":      # (locative as 4-13's notes)
            f"(trong chuỗi khởi đầu bằng hiện tượng {_SAMP} có ba, {_SK['sahajātādhipati']}, ở thuật ngữ "
            f"{_VIPP} có một)",
    },
    "NOTES": {
        "(saṃkhittaṃ. Lokiyalokuttaradukakusalasadisaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)":
            f"(đã được tóm lược. Giống như {M.pada_of(0, _LOKL)}. " + _v(_VR) + ")",
        "(saṃkhittaṃ. Lokiyadukaabyākatasadisaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ)":
            f"(đã được tóm lược. Giống như {M.pada_of(2, _LOK)}. " + _v(_VR[:-2] + ")") + ")",
        "(saṃkhittaṃ. Imaṃ gamanaṃ upādānadukaakusalasadisaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ)":
            f"(đã được tóm lược. Hướng đi này giống như {M.pada_of(1, _UD)}. " + _v(_VR[:-2] + ")") + ")",
        "(Imaṃ gamanaṃ upādānadukaakusalasadisaṃ. Idha pana hetupaccayā idaṃ nānaṃ. Sahajātavārepi… pañhāvārepi "
        "sabbattha nava.)":
            f"(Hướng đi này giống như {M.pada_of(1, _UD)}. Nhưng ở đây, điểm khác nằm ở phần {S.abl('hetu')}. "
            + _v("(Sahajātavārepi… pañhāvārepi sabbattha nava.)") + ")",
        "(saṃkhittaṃ. Lokiyadukakusalasadisaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ)":
            f"(đã được tóm lược. Giống như {M.pada_of(0, _LOK)}. " + _v(_VR[:-2] + ")") + ")",
        "(saṃkhittaṃ. Lokiyadukaabyākatasadisaṃ. Sahajātavārampi… pañhāvārampi sabbattha vitthāretabbaṃ)":
            f"(đã được tóm lược. Giống như {M.pada_of(2, _LOK)}. "
            + _v("(Sahajātavārampi… pañhāvārampi sabbattha vitthāretabbaṃ)") + ")",
    },
}
CLOSINGS = {"Upādānagocchakakusalattikaṃ niṭṭhitaṃ.": f"{G.TITLES['Upādānagocchakaṃ']} với {_KUS3} đã hoàn tất."}
TITLES = {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-4-11.md"
EXTRA = [
    ("Group frames used here (build_rails_4-03_vi.vara_note, pada_of)", M.vara_rows([
        "(Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ.)",
    ]) + [
        ("Lokiyadukaabyākatasadisaṃ / upādānadukaakusalasadisaṃ (notes)", "«giống như thuật ngữ không xác định về mặt "
         "đạo đức của bộ đôi về thế gian» / «… thuật ngữ bất thiện của bộ đôi về sự bám víu» (pada_of, as 4-10)"),
    ]),
    ("Termbase notes (reported)", [
        ("Idha pana hetupaccayā idaṃ nānaṃ (note)", "«Nhưng ở đây, điểm khác nằm ở phần do điều kiện gốc rễ» (3-01 imaṃ "
         "nānaṃ «đây là điểm khác»; review r9)"),
        ("Imaṃ gamanaṃ (note)", "«hướng đi này» (termbase gamanā «hướng đi»)"),
        ("Noupādāno (positive pair member)", "«không phải là sự bám víu» (3-10): decision-level"),
    ]),
]


def make_engine():
    E = M.MultiDukatika("4-11", make_pairs(), M.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    M.check_titles(E)
    return E


def notes_md(E):
    return M.multi_notes(E, NAME, "4-11-dukatika-upadanaduka", M.group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-11", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
