"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-09-hinattika (the inferior triplet).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-07_vi (this group's frames: install(),
the group notes), both importlib and read-only. This file gives the three members and the chapter's new strings.

usage: python -I -X utf8 -B build_rails_2-09_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-09_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402,F401  (read-only import; writes nothing)


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


B7 = _load("build_rails_2-07_vi.py", "build_rails_2_07_vi")       # this group's frames (read-only)
TR = B7.TR                                                          # build_rails_1-02_vi (read-only)
NAME = "2-09-hinattika.md"
HINATTIKA_VI = "bộ ba về những gì thấp kém"                         # termbase Hīnattikaṃ
SANKILITTHATTIKA_VI = "bộ ba về những gì bị phiền não làm vẩn đục"   # termbase Saṃkiliṭṭhattikaṃ (= 1-05's heading)
MEMBERS = [
    TR.Member("hina", "hīn", "thấp kém"),
    TR.Member("majjhima", "majjhim", "trung bình"),
    TR.Member("panita", "paṇīt", "ưu việt"),
]
VOCAB = B7.merge(B7.member_vocab(MEMBERS), {
    "SLIPS": list(B7.GROUP_SLIPS),
    "HEADINGS": {**B7.GROUP_HEADINGS, "Hīnattikaṃ": S.cap(HINATTIKA_VI)},
    "CLOSING": {"Hīnattikaṃ niṭṭhitaṃ.": f"{S.cap(HINATTIKA_VI)} đã hoàn tất."},
    "NOTES": {"(Hīnattikaṃ saṃkiliṭṭhattikasadisaṃ vitthāretabbaṃ paripuṇṇaṃ.)":
              f"({S.cap(HINATTIKA_VI)} nên được trình bày chi tiết đầy đủ, giống như {SANKILITTHATTIKA_VI}.)"},
})
REUSED = [
    ("hīnā dhammā", "các hiện tượng thấp kém", "1"),
    ("majjhimā dhammā", "các hiện tượng trung bình", "1"),
    ("paṇītā dhammā", "các hiện tượng ưu việt", "1"),
]
EXTRA = []
NOTES_MD = RAILS_DIR / "notes-rails-2-09.md"


def make_engine():
    E = TR.Triplet("2-09", MEMBERS, VOCAB)
    B7.install(E)
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-09", NOTES_MD, lambda e: TR.generic_notes(e, NAME, "2-09-hinattika", VOCAB, EXTRA, REUSED),
          REUSED)


if __name__ == "__main__":
    main()
