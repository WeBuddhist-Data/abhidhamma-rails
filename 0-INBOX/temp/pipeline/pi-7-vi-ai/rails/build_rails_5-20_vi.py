"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-20-paccaniyanuloma-dukaduka (the paccanīyānuloma pair x pair
categories: «Nahetuṃ nasahetukaṃ dhammaṃ paṭicca hetu sahetuko dhammo …»; the last chapter of the book).

Built on build_rails_5-18_vi (the «nana ca hetuṃ» member) → 5-17 (the engine with note sentences) → 5-16 → 5-15 (the
paccanīyānuloma setter), importlib, read-only; 5-03's neg_both and 5-15's pos_both (5-02's dukaduka order and COINCIDE).

usage: python -I -X utf8 -B build_rails_5-20_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-20_vi.py --brief a b w (debug: Vietnamese lines a … b, cut to w characters)
"""
import importlib.util
import pathlib
import re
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


B18 = _load("build_rails_5-18_vi.py", "build_rails_5_18_vi__20")     # (read-only)
B17, B16, PN = B18.B17, B18.B16, B18.PN
N4, N3, D5, P = PN.N4, PN.N3, PN.D5, PN.P
_PT = N4.PAIR_TITLES
NAME = "5-20-paccaniyanuloma-dukaduka.md"
TEXT = PN.pali_text(NAME)

# =================================================================================================================
# Members
# =================================================================================================================
# «Nahetuñceva naahetukaṃ nahetuṃ dhammaṃ» (^7-74-50): «ca» of the member not written (naahetukañca), as meant
HS_A3 = B17.variant_pm("nahs_a3", B17._HSA, {"aṃ": ["nahetuñceva naahetukaṃ"]})
EXTRA_NEG = {
    "Hetuhetusampayuttadukaṃ": [B18.HHN], "Cittadukaṃ": [B17.NOCITTA], "Hetusahetukadukaṃ": [HS_A3],
}
ALL_P = B17.ALL_P
OTHERS = [t for t in ALL_P if t != "Hetudukaṃ"]
BLOCKS = ([("Hetudukaṃ", t) for t in OTHERS] + [(t, "Hetudukaṃ") for t in OTHERS]
          + [("Saraṇadukaṃ", t) for t in OTHERS if t != "Saraṇadukaṃ"])
MEMBERS, POSITIVES = [], []
for _a, _b in BLOCKS:
    for _x in B16.NEG[_a] + EXTRA_NEG.get(_a, []):
        MEMBERS += [N3.neg_both(_x, _y) for _y in B16.NEG[_b] + EXTRA_NEG.get(_b, [])]
    for _x in B16.POSM[_a]:
        POSITIVES += [PN.pos_both(_x, _y) for _y in B16.POSM[_b]]
MEMBERS, POSITIVES = PN.occurring(MEMBERS, TEXT), PN.occurring(POSITIVES, TEXT)

# =================================================================================================================
# Headings
# =================================================================================================================
_MORE = " và các mục khác"
FRAG20 = {**D5.FRAG, **B18.FRAG18, **B17.FRAG17}
FRAG20.update({
    "hetusahetukadukādi": low(_PT["Hetusahetukadukaṃ"]) + _MORE,                    # termbase
    "āsavagocchakādi": D5.FRAG["āsavagocchakaṃ"] + _MORE,
})


def dukaduka_heading(text):
    """«1-2-5. Hetuduka-hetusampayuttādidukāni», «100-14-54. Saraṇaduka-āsavagocchakādi», «14-1.
    Āsavagocchaka-hetudukaṃ» (5-02's / 5-08's heading)."""
    m = re.fullmatch(r"(\d+(?:-\d+)*\.) (\w+)-(\w+)", text)
    if not m or low(m.group(2)) not in FRAG20 or low(m.group(3)) not in FRAG20:
        return None
    return f"{m.group(1)} " + D5.D.title_join(cap(FRAG20[low(m.group(2))]), FRAG20[low(m.group(3))])


# =================================================================================================================
# Chapter 5-20-paccaniyanuloma-dukaduka
# =================================================================================================================
_SAN = B17._SAN
_POS = N4.POS
TITLES = {
    "Anuttaradukaṃ": None,
    "Anuttarapadaṃ": f"Thuật ngữ {_POS['Sauttaradukaṃ'].b.vi}",                      # (= 4-21)
    # 5-08's «Paccanīyapaṭṭhānaṃ niṭṭhitaṃ.» with Paccanīyānulomaṃ (termbase «chiều nghịch rồi thuận»)
    "Paccanīyānulomapaṭṭhānaṃ": f"{S.BOOK_TITLE} trong chiều nghịch rồi thuận",
    "Paṭṭhānapakaraṇaṃ": f"Bộ “{S.BOOK_TITLE}”",                                     # pi-1 … pi-6 «Bộ “…” đã hoàn tất.»
}
TITLES.pop("Anuttaradukaṃ")
SENTENCES = {
    **B17.NOTE,
    "(Saṅkhataṃ sappaccayasadisaṃ.)": B18.SENTENCES["(Saṅkhataṃ sappaccayasadisaṃ.)"],
    "(gaṇitakena tīṇi.)": "(khi tính gộp có ba.)",                                    # user decision D10
    "(Sahetukadukasadisaṃ.)": f"(Giống như {low(_PT['Sahetukadukaṃ'])}.)",
    "(Antimadukaṃ na labbhati.)": "(Không thể có bộ đôi sau cùng.)",
    "(Sabbattha saṃkhittaṃ.)": f"(Ở mọi chỗ đều {_SAN}.)",
    "(Hetuhetusampayuttadukaṃ saṃkhittaṃ.)": f"({_PT['Hetuhetusampayuttadukaṃ']} {_SAN}.)",
    # termbase Anulomadukatikapaṭṭhānato, yāva «cho đến»; bhāṇavāra «phần tụng đọc» (pi-1)
    "Anulomadukatikapaṭṭhānato paṭṭhāya yāva pariyosānā tiṃsamattehi bhāṇavārehi paṭṭhānaṃ.":
        f"Bắt đầu từ {low(S.PATTHANA_TITLES['Dukatikapaṭṭhānaṃ'])} trong chiều thuận cho đến cuối cùng, “{S.BOOK_TITLE}” "
        "gồm chừng ba mươi phần tụng đọc.",
}
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]),
    "INLINE_NOTES": {},
    "NOTES": {},
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-20.md"
EXTRA = [
    ("Note sentences of the chapter (SENTENCES)", list(SENTENCES.items())),
    ("Closings (reported)", [
        ("Paccanīyānulomapaṭṭhānaṃ niṭṭhitaṃ.", "«Các quan hệ điều kiện trong chiều nghịch rồi thuận đã hoàn tất.» (5-08's "
         "frame; no termbase entry)"),
        ("Paṭṭhānapakaraṇaṃ niṭṭhitaṃ.", "«Bộ “Các quan hệ điều kiện” đã hoàn tất.» (the closing of pi-1 … pi-6)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Nahetu sahetuko (positive) (^7-74-1 …)", "«không phải là gốc rễ, có gốc rễ» (5-02's join, user decision D8); the "
         "basis Nahetuṃ nasahetukaṃ = 5-08's «không phải loại gốc rễ, không phải loại có gốc rễ»"),
        ("Nahetuñceva naahetukaṃ nahetuṃ dhammaṃ (^7-74-50)", "= naahetukañca: as meant"),
        ("Nahetuṃ nalokiyaṃ … hetupaccayā (gaṇitakena tīṇi.) (^7-74-12)", "no full stop before the note: kept"),
        ("uppajjanti hetupaccayā tīṇi. (^7-74-14)", "no stop before the count: «…, có ba.» (as 5-04)"),
        ("Naaraṇaṃ noyogaṃ beside naāsavaṃ, naoghaṃ (^7-74-74 … ^7-74-78)", "«na-» / «no-»: one negated member"),
        ("(Antimadukaṃ na labbhati.) (^7-74-51)", "antima «sau cùng» (no entry; «cuối» is piṭṭhi)"),
        ("Anulomadukatikapaṭṭhānato paṭṭhāya … tiṃsamattehi bhāṇavārehi paṭṭhānaṃ. (^7-74-92)", "-mattehi «chừng»; "
         "paṭṭhānaṃ = the book title in quotes: please review"),
    ]),
]


def make_engine():
    E = B17.Sentences("5-20", MEMBERS, VOCAB, name=NAME,
                      titles={**TITLES, **PN.pn_titles(NAME, dukaduka_heading)},
                      positives=POSITIVES, sentences=SENTENCES)
    PN.check_titles(E, NAME)
    return E


def notes_md(E):
    return PN.pn_notes(E, NAME, "5-20-paccaniyanuloma-dukaduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-20", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
