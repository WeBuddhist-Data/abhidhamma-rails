"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-08-paccaniya-dukaduka (the paccanīya pair x pair categories:
«Nahetuṃ nasahetukaṃ dhammaṃ paṭicca nahetu nasahetuko dhammo …»).

Built on build_rails_5-03_vi (Paccaniya, neg_both), build_rails_5-04_vi (NEG_PAIRS, neg_of, titles) and
build_rails_5-05_vi (pair_members with its extra «nana ca hetu» member), importlib and read-only. The combination is
5-03's neg_both in the Pāli order (5-02's «<first>, <second>» with each member negated). Exposed: dukaduka_title,
FRAG2, PAIR_BLOCKS.

usage: python -I -X utf8 -B build_rails_5-08_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-08_vi.py --brief a b w (debug: Vietnamese lines a … b, cut to w characters)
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


N5 = _load("build_rails_5-05_vi.py", "build_rails_5_05_vi__n8")       # pair members (read-only)
N4, N3 = N5.N4, N5.N3
P, D, D5, K = N3.P, N3.D, N3.D5, N3.K
NAME = "5-08-paccaniya-dukaduka.md"

# =================================================================================================================
# Combined negated categories (pair x pair)
# =================================================================================================================
ALL_P = list(N4.NEG_PAIRS)
OTHERS = [t for t in ALL_P if t not in ("Hetudukaṃ", "Saraṇadukaṃ")]
PAIR_BLOCKS = ([("Hetudukaṃ", t) for t in OTHERS + ["Saraṇadukaṃ"]] + [(t, "Hetudukaṃ") for t in OTHERS]
               + [("Saraṇadukaṃ", t) for t in OTHERS] + [("Saraṇadukaṃ", "Hetudukaṃ")])
EXTRA_PAIR = {   # pair members written otherwise in this chapter (as written)
    # «nahetuvippayuttañceva nana ca hetuṃ» (^7-62-7 …): 5-05's «nana ca» frame for the hetuhetusampayutta pair
    "Hetuhetusampayuttadukaṃ": [N3.neg_ceva_noca("hetuhetusampayutta_n", N4.neg_of("Hetusampayuttadukaṃ", "b"),
                                                 P.HETU, P.NAHETU.vi, noca="nana ca")],
}


def pair_members(title):
    return N5.pair_members(title) + EXTRA_PAIR.get(title, [])


MEMBERS = []
for _a, _b in PAIR_BLOCKS:
    for _x in pair_members(_a):
        for _y in pair_members(_b):
            MEMBERS.append(N3.neg_both(_x, _y))
# a fused hetu-cluster member standing alone in a slot («… naahetukañceva nana ca hetuṃ dhammaṃ paṭicca…», ^7-62-21,
# its «nahetuṃ» not written): the member itself, as written
for _t in ("Hetusahetukadukaṃ", "Hetuhetusampayuttadukaṃ"):
    MEMBERS += pair_members(_t)
# «Nasaraṇaṃ naāsavavippayuttaṃ nasāsavaṃ / naanāsavaṃ dhammaṃ» (^7-62-47): the first word of the pair negated too,
# as written (5-04 writes «āsavavippayuttaṃ nasāsavaṃ»)
_NVP = N4.neg_of("Āsavasampayuttadukaṃ", "b")
for _s in ("a", "b"):
    _inner = N3.neg_both(_NVP, N4.neg_of("Sāsavadukaṃ", _s), key=f"naasavavipp_written_{_s}")
    for _x in N5.pair_members("Saraṇadukaṃ"):
        MEMBERS.append(N3.neg_both(_x, _inner))
_seen = {}
for _mb in MEMBERS:
    for _f in _mb.surfaces():
        assert _seen.setdefault(_f, _mb.vi) == _mb.vi, f"surface {_f!r} names two categories"

# =================================================================================================================
# Headings
# =================================================================================================================
_PT = N4.PAIR_TITLES
FRAG2 = {k: v for k, v in D5.FRAG.items()}
FRAG2.update({
    "sahetukādidukāni": f"{low(_PT['Sahetukadukaṃ'])} và các mục khác",           # (termbase Hetusahetukadukādi)
    "cūḷantaradukāni": "các " + D5.FRAG["cūḷantaradukaṃ"],                  # termbase Cūḷantaradukāni, plural (r11)
    "āsavādigocchakāni": f"{D5.FRAG['āsavagocchakaṃ']} và các mục khác",
    "mahantaradukāni": "các " + D5.FRAG["mahantaradukaṃ"],
    "upādānādidukāni": f"{low(_PT['Upādānadukaṃ'])} và các mục khác",
    "dassanādidukāni": f"{low(_PT['Dassanenapahātabbadukaṃ'])} và các mục khác",
})
TITLE_RE = re.compile(r"(?:(\d+(?:-\d+)*\.?) )?(\w+)-(\w+)")


def dukaduka_title(text):
    """«1-1-5. Hetuduka-sahetukādidukāni» → «1-1-5. Bộ đôi về gốc rễ với bộ đôi về những gì có gốc rễ và các mục
    khác» (5-02's heading, «… và các mục khác» for «…ādi»)."""
    m = TITLE_RE.fullmatch(text)
    if not m or low(m.group(2)) not in FRAG2 or low(m.group(3)) not in FRAG2:
        return None
    v = D.title_join(cap(FRAG2[low(m.group(2))]), FRAG2[low(m.group(3))])
    return f"{m.group(1)} {v}" if m.group(1) else v


def chapter_titles(name):
    tt = {}
    for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
        if ln.startswith("#"):
            t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
            v = dukaduka_title(t)
            if v:
                tt[t] = v
    return tt


TITLES = {
    # «Paccanīyapaṭṭhānaṃ niṭṭhitaṃ.»: 5-02's «Anulomapaṭṭhānaṃ» «Các quan hệ điều kiện trong chiều thuận» with
    # Paccanīyaṃ «Chiều nghịch» (S.MODES)
    "Paccanīyapaṭṭhānaṃ": f"{S.BOOK_TITLE} trong {low(S.MODES['Paccanīyaṃ'])}",
}

# =================================================================================================================
# Chapter 5-08-paccaniya-dukaduka
# =================================================================================================================
_V = S.VARA
_SIXA = (f"{_V['Sahajātavāro']}, {low(_V['Paccayavāro'])}, {low(_V['Nissayavāro'])}, {low(_V['Saṃsaṭṭhavāro'])}, "
         f"{low(_V['Sampayuttavāro'])} và {low(_V['Pañhāvāro'])}")
NOTES_5_08 = {
    "(Yāva pañhāvārepi ekaṃ.)": f"(Cho đến {low(_V['Pañhāvāro'])} cũng có một.)",    # (1-01 «(sabbattha ekaṃ)»)
    "(Nava.)": "(Có chín.)",                                                        # (4-15 «(satta)» «(có bảy)»)
    # 5-01's «(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)» with the six vāras named
    "(Sabbattha vitthāro. Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi "
    "pañhāvārampi vitthāretabbaṃ.)":
        f"(Ở mọi chỗ đều được trình bày chi tiết. {_SIXA} cũng nên được trình bày chi tiết.)",
}
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"\bnaupādādhammaṃ\b", "naupādā dhammaṃ", "naupādādhammaṃ written together = naupādā dhammaṃ (^7-62-11)"),
        (r"\bNaāsavañceva naanāsavaṃ\b", "Naāsavañceva naanāsavañca", "slip naanāsavaṃ = naanāsavañca in «Naāsavañceva "
         "naanāsavaṃ nahetuṃ dhammaṃ» (^7-62-24), rendered as meant"),
    ],
    "INLINE_NOTES": dict(NOTES_5_08),
    "NOTES": {},
    # ^7-62-7: the hetu pair with the sixth pair (as 5-02's 1-5, ^7-56-19): the pair's fixed part (user decision D7)
    "LINE_FIX": [("^7-62-7", f"{N4.neg_of('Hetudukaṃ', 'a').vi}, {_v}", f"{P.NAHETU.vi}, {_v}", 2)
                 for _v in (N4.neg_of("Sahetukadukaṃ", "a").vi, N4.neg_of("Sahetukadukaṃ", "b").vi)],
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-08.md"
EXTRA = [
    ("The combined negated categories (5-03's neg_both, the Pāli order)", [
        ("Nahetuṃ nasahetukaṃ dhammaṃ (hetu x sahetuka)", "«hiện tượng không phải loại gốc rễ, không phải loại có gốc rễ» "
         "(5-04's Nahetusahetuka member of the same Pāli: «không phải là gốc rễ, …», user decision D7)"),
        ("Nanahetuṃ naahetukañceva nana ca hetuṃ dhammaṃ (^7-62-7)", "«hiện tượng không phải loại không phải là gốc rễ, "
         "vừa không phải loại không có gốc rễ vừa không phải loại không phải là gốc rễ» (5-05's «nana ca hetu» member)"),
        ("Nasaraṇaṃ naāsavavippayuttaṃ nasāsavaṃ dhammaṃ (^7-62-47)", "«hiện tượng không phải loại có xung đột, không "
         "phải loại không gắn liền với ô nhiễm, không phải loại đối tượng của ô nhiễm» (as written)"),
    ]),
    ("Headings (dukaduka_title)", [
        ("Xduka-Ydukaṃ / Xādidukāni / Xādigocchakāni", "5-02's «… với …», «… và các mục khác»"),
        ("Paccanīyapaṭṭhānaṃ niṭṭhitaṃ.", "«Các quan hệ điều kiện trong chiều nghịch đã hoàn tất.» (5-02's "
         "«Anulomapaṭṭhānaṃ» frame; no termbase entry)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Nahetuṃ nasahetukaṃ dhammaṃ … (^7-62-7, in the hetuduka block after the hetuhetusampayutta lines)", "read as "
         "the sixth pair's member (as 5-02's 1-5): «không phải là gốc rễ, …» (D7)"),
        ("Nahetuṃ nocittasampayuttaṃ / Noupādā nahetuṃ (^7-62-11, ^7-62-33)", "«no-» for the negation, as written "
         "(5-04: «na-»): «không phải loại gắn liền với tâm», «không phải loại phái sinh»"),
        ("Nasaraṇaṃ naāsavavippayuttaṃ nasāsavaṃ (^7-62-47)", "the first word negated (5-04 «āsavavippayuttaṃ "
         "nasāsavaṃ»): kept"),
        ("Hetuyā nava. (^7-62-8) after «(3).»", "kept"),
    ]),
]


def make_engine():
    E = N3.Paccaniya("5-08", MEMBERS, VOCAB, name=NAME, titles={**N4.titles(), **TITLES, **chapter_titles(NAME)})
    N3.check_titles(E, NAME)
    return E


def notes_md(E):
    return N3.paccaniya_notes(E, NAME, "5-08-paccaniya-dukaduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-08", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
