"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-16-paccaniyanuloma-duka (the paccanīyānuloma pairs: «Nahetuṃ dhammaṃ
paṭicca hetu dhammo …», «Nadassanena pahātabbaṃ dhammaṃ paṭicca nadassanena pahātabbo dhammo …»).

Built on build_rails_5-15_vi (the paccanīyānuloma setter: the roles of the slots, pos_pair_member; importlib, read-only)
and, through it, 5-04's negated pair members (NEG_PAIRS) and titles. Exposed for 5-17 … 5-20: NEG (title → [negated
members]), POSM (title → [positive members]), GROUP_HEADS, pair_heading.

usage: python -I -X utf8 -B build_rails_5-16_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-16_vi.py --brief a b w (debug: Vietnamese lines a … b, cut to w characters)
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


PN = _load("build_rails_5-15_vi.py", "build_rails_5_15_vi__16")       # paccanīyānuloma setter (read-only)
N5, N4, N3, D5, P = PN.N5, PN.N4, PN.N3, PN.D5, PN.P

# =================================================================================================================
# The members of both roles
# =================================================================================================================
NEG = {t: N5.pair_members(t) for t in N4.NEG_PAIRS}
# surfaces written otherwise in this family (as written, read as 5-02 / 5-04 read them)
POS_EXTRA = {
    # «nakenaci viññeyyo dhammo» = kenaci naviññeyyo (5-02, 5-04's nanakenaci)
    ("Kenaciviññeyyadukaṃ", "b"): {e: ["nakenaci viññeyy" + e] for e in N3.SLOT_ENDS},
}
POSM = {t: [PN.pos_pair_member(t, s, POS_EXTRA.get((t, s))) for s in "ab"] for t in N4.POS}
# «Naāsavañceva anāsavañca dhammaṃ» (^7-70-17): the second word without «na»: as written, 5-03's neg_ceva_ca frame
_AS = N3.neg_pair_member("asavawritten", N4.POS["Sāsavadukaṃ"].b, prefixes=("",))
_AS.vi, _AS.pos_vi = N4.POS["Sāsavadukaṃ"].b.vi, N4.POS["Sāsavadukaṃ"].b.vi
NEG_WRITTEN = N3.neg_ceva_ca("asavasasava_w", N4.neg_of("Āsavadukaṃ", "a"), _AS)

# =================================================================================================================
# Headings
# =================================================================================================================
GROUP_HEADS = {
    "Cūḷantaradukādi": f"{cap(D5.FRAG['cūḷantaradukaṃ'])} và các mục khác",       # (termbase mahantaradukādi)
    "Saññojanādichagocchakāni": f"Sáu nhóm: {low(N4.GROUP_TITLES['Saññojanagocchakaṃ'])} và các mục khác",   # termbase
    "Mahantaradukādi": f"{cap(D5.FRAG['mahantaradukaṃ'])} và các mục khác",       # termbase
    "Piṭṭhidukaṃ": cap(D5.FRAG["piṭṭhidukaṃ"]),
    "Upādānagocchakaṃ": N4.GROUP_TITLES["Upādānagocchakaṃ"],
}
for _t in ("Hetugocchakaṃ", "Āsavagocchakaṃ", "Kilesagocchakaṃ"):
    GROUP_HEADS[_t] = N4.GROUP_TITLES[_t]


def pair_heading(text):
    """«14-19. Āsavagocchakaṃ», «20-54. Saññojanādichagocchakāni», «Saraṇadukaṃ» …"""
    m = re.fullmatch(r"(?:(\d+(?:-\d+)*\.) )?(\w+)", text)
    v = m and (GROUP_HEADS.get(m.group(2)) or N4.PAIR_TITLES.get(m.group(2)))
    if not v:
        return None
    return f"{m.group(1)} {v}" if m.group(1) else v


# =================================================================================================================
# Chapter 5-16-paccaniyanuloma-duka
# =================================================================================================================
NAME = "5-16-paccaniyanuloma-duka.md"
TEXT = PN.pali_text(NAME)
MEMBERS = PN.occurring([mb for ms in NEG.values() for mb in ms] + [NEG_WRITTEN], TEXT)
POSITIVES = PN.occurring([mb for ms in POSM.values() for mb in ms], TEXT)
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]),
    "INLINE_NOTES": {},
    "NOTES": {},
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-16.md"
EXTRA = [
    ("Termbase notes (reported)", [
        ("Cūḷantaradukādi (heading)", "«Bộ đôi xen giữa nhỏ và các mục khác» (no termbase entry; as mahantaradukādi)"),
        ("Saññojanādichagocchakāni (heading)", "«Sáu nhóm: nhóm về xiềng xích và các mục khác» (termbase)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Nadassanena pahātabbaṃ dhammaṃ paṭicca nadassanena pahātabbo dhammo (^7-70-38 …)", "the same word as the "
         "negated basis («không phải loại cần dứt bỏ …») and as the pair's second member («không cần dứt bỏ …»): by slot"),
        ("Naāsavañceva anāsavañca dhammaṃ (^7-70-17)", "the second word without «na» (5-04 naanāsavañca): «vừa không phải "
         "loại ô nhiễm vừa không phải là đối tượng của ô nhiễm» as written"),
        ("(1). Hetuyā pañca. (^7-70-12)", "a full stop after the case count: kept"),
        ("Naniyyānikaṃ dhammaṃ paṭicca aniyyāniko … (^7-70-52)", "as written"),
    ]),
]


def make_engine():
    E = PN.Paccaniyanuloma("5-16", MEMBERS, VOCAB, name=NAME, titles=PN.pn_titles(NAME, pair_heading),
                           positives=POSITIVES)
    PN.check_titles(E, NAME)
    return E


def notes_md(E):
    return PN.pn_notes(E, NAME, "5-16-paccaniyanuloma-duka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-16", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
