"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-06-paccaniya-tikaduka (the paccanīya triplet x pair categories:
«Nakusalaṃ nahetuṃ dhammaṃ paṭicca nakusalo nahetu dhammo …»).

Built on build_rails_5-03_vi (Paccaniya, neg_both, NEG_TRIPLETS), build_rails_5-04_vi (NEG_PAIRS, titles) and
build_rails_5-05_vi (combos, the heading fragments), all importlib and read-only. The combination is 5-03's neg_both in
the tikaduka order (the triplet word first: 4-15's «<triplet member>, <pair member>»). Exposed: tikaduka_title,
PAIR2_FRAG.

usage: python -I -X utf8 -B build_rails_5-06_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-06_vi.py --brief a b w (debug: Vietnamese lines a … b, cut to w characters)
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


N5 = _load("build_rails_5-05_vi.py", "build_rails_5_05_vi__n6")       # dukatika paccanīya (read-only)
N4, N3 = N5.N4, N5.N3
P, D, D5, K = N3.P, N3.D, N3.D5, N3.K
NAME = "5-06-paccaniya-tikaduka.md"

# =================================================================================================================
# Combined negated categories (triplet x pair)
# =================================================================================================================
ALL_T = N5.ALL_T
ALL_P = list(N4.NEG_PAIRS)
MEMBERS = (N5.combos(ALL_P, ["kusala"], first="trip") + N5.combos(["Hetudukaṃ"], [k for k in ALL_T if k != "kusala"
                                                                                  and k != "sanidassana"],
                                                                   first="trip")
           + N5.combos(ALL_P, ["sanidassana"], first="trip"))
# «Nakusalaṃ naanāsavañceva naāsavavippayuttañca dhammaṃ» (^7-60-27): «naanāsavañceva» where the āsavāsavasampayutta
# pair has «naāsavañceva» (^7-60-26 … 5-04): as written, 5-03's neg_ceva_ca of the two negated members
_ODD = N3.neg_ceva_ca("asavaasavasampayutta_x", N4.neg_of("Sāsavadukaṃ", "b"), N4.neg_of("Āsavasampayuttadukaṃ", "b"))
for _tm in N3.NEG_TRIPLETS["kusala"]:
    MEMBERS.append(N3.neg_both(_tm, _ODD))
_seen = {}
for _mb in MEMBERS:
    for _f in _mb.surfaces():
        assert _seen.setdefault(_f, _mb.vi) == _mb.vi, f"surface {_f!r} names two categories"

# =================================================================================================================
# Headings
# =================================================================================================================
_PT = N4.PAIR_TITLES
PAIR2_FRAG = {low(t): low(v) for t, v in _PT.items()}
PAIR2_FRAG.update({
    "hetusampayuttādidukāni": f"{low(_PT['Hetusampayuttadukaṃ'])} và các mục khác",
    "hetvādidukāni": f"{low(_PT['Hetudukaṃ'])} và các mục khác",
    "upādānādidukāni": f"{low(_PT['Upādānadukaṃ'])} và các mục khác",
    "cūḷantaradukāni": N5.PAIR_FRAG["cūḷantaradukāni"], "mahantaradukāni": "các " + D5.FRAG["mahantaradukaṃ"],
    "piṭṭhidukaṃ": D5.FRAG["piṭṭhidukaṃ"], "āsavagocchakaṃ": D5.FRAG["āsavagocchakaṃ"],
    "saññojanādigocchakāni": f"{low(N4.GROUP_TITLES['Saññojanagocchakaṃ'])} và các mục khác",
    "āsavādigocchakāni": f"{D5.FRAG['āsavagocchakaṃ']} và các mục khác",
})
TITLE_RE = re.compile(r"(?:(\d+(?:-\d+)*\.?) )?(\w+?)(?:ttika|ttikāni|dittikāni)-?(\w+)")


def tikaduka_title(text):
    """«1-1. Kusalattika-hetudukaṃ» → «1-1. Bộ ba về thiện với bộ đôi về gốc rễ» (4-15's tikaduka heading);
    «3-21-1. Vipākādittikāni-hetudukaṃ» → «… Bộ ba về quả của nghiệp và các mục khác với …»; also the closing title
    without the hyphen («Kusalattikapiṭṭhidukaṃ»)."""
    m = TITLE_RE.fullmatch(text)
    if not m:
        return None
    a, b = low(m.group(2)), low(m.group(3))
    if "ādittikāni" in text and a.endswith("ā"):                    # «Vipākādittikāni» → «vipākādi»
        a = a[:-1] + "ādi"
    if a not in N5.TRIP_FRAG or b not in PAIR2_FRAG:
        return None
    v = N5.D.title_join(cap(N5.TRIP_FRAG[a]), PAIR2_FRAG[b])
    return f"{m.group(1)} {v}" if m.group(1) else v


def chapter_titles(name):
    tt = {}
    for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
        texts = []
        if ln.startswith("#"):
            texts.append(re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*"))
        texts += re.findall(r"(\w+) niṭṭhitaṃ\.", ln)
        for t in texts:
            v = tikaduka_title(t)
            if v:
                tt[t] = v
    return tt


# =================================================================================================================
# Chapter 5-06-paccaniya-tikaduka
# =================================================================================================================
_FIVE_LOC = K._FIVE_LOC
_NNC = next(mb for mb in N4.NEG_PAIRS["Cittadukaṃ"] if mb.key.endswith("_b"))
NOTES_5_06 = {
    # «nanocittapadaṃ na labbhati»: «thuật ngữ <member>» (4-02 pada_vi), termbase labbhati «có thể có» (5-02 «… na
    # labbhati.» «… không thể có.»; the verb first, the term ends on «không phải …», review r11)
    "(saṃkhittaṃ, nanocittapadaṃ na labbhati)": f"(đã được tóm lược, không thể có thuật ngữ {_NNC.vi})",
    "(Nanocittapadaṃ na labbhati.)": f"(Không thể có thuật ngữ {_NNC.vi}.)",
    "(Piṭṭhidukaṃ vitthāretabbaṃ.)": f"({cap(D5.FRAG['piṭṭhidukaṃ'])} nên được trình bày chi tiết.)",
    # 4-15's «(Sahajātavārepi … sampayuttavārepi sabbattha tīṇi.)» with «nava»
    "(Sahajātavārepi paccayavārepi nissayavārepi saṃsaṭṭhavārepi sampayuttavārepi sabbattha nava.)":
        f"({_FIVE_LOC}, ở mọi chỗ cũng đều có chín.)",
    "(nava)": "(có chín)",                                                              # (4-15 «(satta)» «(có bảy)»)
}
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]),
    "INLINE_NOTES": dict(NOTES_5_06),
    "NOTES": {},
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-06.md"
EXTRA = [
    ("The combined negated categories (5-03's neg_both, the triplet word first: 4-15's order)", [
        ("Nakusalaṃ nahetuṃ dhammaṃ", "«hiện tượng không phải loại thiện, không phải loại gốc rễ»"),
        ("Nakusalaṃ nahetuṃ nasahetukaṃ dhammaṃ (^7-60-13)", "«hiện tượng không phải loại thiện, không phải là gốc "
         "rễ, không phải loại có gốc rễ» (5-04's member, user decision D7)"),
        ("Nakusalaṃ āsavavippayuttaṃ nasāsavaṃ dhammaṃ (^7-60-28)", "«hiện tượng không phải loại thiện, không gắn liền "
         "với ô nhiễm, không phải loại đối tượng của ô nhiễm»"),
        ("Nakusalaṃ naanāsavañceva naāsavavippayuttañca dhammaṃ (^7-60-27)", "«hiện tượng không phải loại thiện, vừa "
         "không phải loại không phải là đối tượng của ô nhiễm vừa không phải loại không gắn liền với ô nhiễm» (as "
         "written)"),
    ]),
    ("Headings (tikaduka_title)", [
        ("Xttika-Ydukaṃ / XttikaYdukaṃ niṭṭhitaṃ.", "4-15's «Bộ ba về X với bộ đôi về Y» (… đã hoàn tất.)"),
        ("…ādidukāni / …ādigocchakāni / hetvādidukāni / Xādittikāni", "«… và các mục khác» (termbase Hetusahetukadukādi, "
         "mahantaradukādi «… và các mục khác»)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Nakusalaṃ naanāsavañceva naāsavavippayuttañca dhammaṃ (^7-60-27)", "«naanāsavañceva» where the pair has "
         "«naāsavañceva» (5-04 ^7-58-32): kept"),
        ("Naanidassanaappaṭighaṃ nahetuṃ dhammaṃ paṭicca nasanidassanasappaṭigho nahetu ca … (^7-60-69, the last "
         "sentence of the naanidassanasappaṭigha line)", "a different first category inside the line: kept"),
        ("… hetupaccayā… (nava). (^7-60-70)", "a case count as a word in a note: «(có chín)», as 4-15 «(satta)»"),
    ]),
]


def make_engine():
    E = N3.Paccaniya("5-06", MEMBERS, VOCAB, name=NAME, titles={**N4.titles(), **chapter_titles(NAME)})
    N3.check_titles(E, NAME)
    return E


def notes_md(E):
    return N3.paccaniya_notes(E, NAME, "5-06-paccaniya-tikaduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-06", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
