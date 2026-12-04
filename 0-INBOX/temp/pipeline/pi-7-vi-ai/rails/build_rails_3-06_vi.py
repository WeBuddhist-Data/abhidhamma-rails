"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 3-06-oghayogagocchaka (the flood and yoke clusters, cut short).

Built on build_rails_3-03_vi (the gocchaka-pattern setter: Cluster, gocchaka_pairs, Gocchaka; importlib, read-only)
and the strings of 3-05 (build_rails_3-05_vi, read-only). The Pāli gives only the first pair of each cluster and refers
the rest to the āsava cluster; this file gives the two clusters (ogha «dòng lũ», yoga «ách», pi-1 / termbase).

usage: python -I -X utf8 -B build_rails_3-06_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_3-06_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

cap, low = S.cap, S.low


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = _load("build_rails_3-03_vi.py", "build_rails_3_03_vi__s6")         # gocchaka-pattern setter (read-only)
H = _load("build_rails_3-05_vi.py", "build_rails_3_05_vi__s6")         # 3-05's strings (read-only)
P, G7 = G.P, G.G7
NAME = "3-06-oghayogagocchaka.md"
OGHA = G.Cluster("ogha", "ogh", "dòng lũ", obj=("oghaniy", "anoghaniy"),                   # pi-1 / termbase
                 obj_vi=("là đối tượng của dòng lũ", "không phải là đối tượng của dòng lũ"))
YOGA = G.Cluster("yoga", "yog", "ách", obj=("yoganiy", "ayoganiy"),                        # pi-1 / termbase
                 obj_vi=("là đối tượng của ách", "không phải là đối tượng của ách"))
PAIRS = (G.gocchaka_pairs(OGHA, ["Oghadukaṃ"], which=(0,))                                 # the pairs the Pāli
         + G.gocchaka_pairs(YOGA, ["Yogadukaṃ"], which=(0,)))                              # gives
OY = "dòng lũ và ách"                                                                         # termbase
TITLES = {"Oghayogagocchakaṃ": P.gocchaka_title(OY)}
VOCAB = G7.merge(H.VOCAB, {
    "SLIPS": [],
    "HEADINGS": {"6-7. Oghayogagocchakaṃ": f"6-7. {P.gocchaka_title(OY)}",
                 "32-43. Oghādidukāni": "32-43. Các bộ đôi về dòng lũ và các mục khác"},   # (1-01 «… -ādidukāni»)
    "INLINE_NOTES": {"(dvepi gocchakā āsavagocchakasadisā ninnānākaraṇā)":
                     "(cả hai nhóm cũng giống như nhóm về ô nhiễm, không có sự khác biệt)"},   # termbase dvepi, ninnānākaraṇā
})
REUSED = [
    ("oghā dhammā", "Các hiện tượng là dòng lũ", "1"),
    ("yogā dhammā", "Các hiện tượng là ách", "1"),
    ("Oghagocchakaṃ", "Nhóm về dòng lũ", "1"),
    ("Yogagocchakaṃ", "Nhóm về ách", "1"),
]
EXTRA = [
    ("Termbase notes (reported)", [
        ("32-43. Oghādidukāni (heading)", "«32-43. Các bộ đôi về dòng lũ và các mục khác» (no entry; 1-01's «-ādidukāni … "
         "và các mục khác»)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-3-06.md"


def make_engine():
    return G.Gocchaka("3-06", OGHA, PAIRS, VOCAB, titles=TITLES)


def main():
    E = make_engine()
    E.run(NAME, "adh-3-06", NOTES_MD, lambda e: G.gocchaka_notes(e, NAME, "3-06-oghayogagocchaka", VOCAB, EXTRA,
                                                                   REUSED), REUSED)


if __name__ == "__main__":
    main()
