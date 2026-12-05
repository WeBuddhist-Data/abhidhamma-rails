"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-05-paccaniya-dukatika (the paccanīya pair x triplet categories:
«Nahetuṃ nakusalaṃ dhammaṃ paṭicca nahetu nakusalo dhammo …»).

Built on build_rails_5-03_vi (the negated-category setter: Paccaniya, neg_both, NEG_TRIPLETS) and build_rails_5-04_vi
(the negated pair members NEG_PAIRS, the pair and group titles), both importlib and read-only; 4-02's TRIPLETS and
combined headings. Every negated member is byte-identical with 5-03 / 5-04; the combination is 5-03's neg_both (4-02's
join «, »). Exposed for the later combined paccanīya chapters: combos(pair_titles, triplet_keys), DUKATIKA_TITLE_RE,
dukatika_title, PAIR_FRAG, TRIP_FRAG.

usage: python -I -X utf8 -B build_rails_5-05_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-05_vi.py --brief a b w (debug: Vietnamese lines a … b, cut to w characters)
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


N4 = _load("build_rails_5-04_vi.py", "build_rails_5_04_vi__n5")       # negated pairs (read-only)
N3 = N4.N3                                                          # negated-category setter (read-only)
P, D, D5, T5 = N3.P, N3.D, N3.D5, N3.T5
NAME = "5-05-paccaniya-dukatika.md"

# =================================================================================================================
# Combined negated categories (pair x triplet)
# =================================================================================================================
EXTRA_PAIR = {   # pair members written otherwise in this chapter (as written)
    # «naahetuko ceva nana ca hetu» (^7-59-36): the «no ca» frame with «nana ca» (5-04 writes «na nahetu ca»)
    "Hetusahetukadukaṃ": [N3.neg_ceva_noca("hetusahetuka_n", N4.neg_of("Sahetukadukaṃ", "b"), P.HETU, P.NAHETU.vi,
                                           noca="nana ca")],
}


def pair_members(title):
    return list(N4.NEG_PAIRS[title]) + EXTRA_PAIR.get(title, [])


def combos(pair_titles, trip_keys, first="pair"):
    """Every negated pair member of pair_titles x every negated triplet member of trip_keys (5-03's neg_both, the Pāli
    order: the pair word first in a dukatika chapter, the triplet word first in a tikaduka one)."""
    out = []
    for t in pair_titles:
        for pm in pair_members(t):
            for tk in trip_keys:
                for tm in N3.NEG_TRIPLETS[tk]:
                    out.append(N3.neg_both(pm, tm) if first == "pair" else N3.neg_both(tm, pm))
    return out


ALL_T = [t.key for t in N3.TRIPLETS]
OTHER_PAIRS = [t for t in N4.NEG_PAIRS if t not in ("Hetudukaṃ", "Saraṇadukaṃ")]
MEMBERS = (combos(["Hetudukaṃ"], ALL_T) + combos(OTHER_PAIRS, ["kusala"]) + combos(["Saraṇadukaṃ"], ALL_T))
# «naanāsavaṃ kusalaṃ dhammaṃ» (^7-59-49): the triplet word positive, as written
_KUS = next(tm for tm in N3.BY_KEY["kusala"].members if tm.key == "kusala")
MEMBERS.append(N3.neg_both(N4.neg_of("Sāsavadukaṃ", "b"), N3.as_pm(_KUS, "pos_kusala_kusala")))
# «Nahetuṃ nanevaācayagāmiṃ nāpacayagāmiṃ dhammaṃ» (^7-59-17): the neva member written apart, as meant
_NNEVA = next(mb for mb in N3.NEG_TRIPLETS["acaya"] if mb.tm.key == "neva")
_NNEVA2 = N3.P.PM("naacaya_neva_apart", "xnaacaya_neva_apart", _NNEVA.vi,
                  {"aṃ": ["nanevaācayagāmiṃ nāpacayagāmiṃ"]}, slot_only=True)
_NNEVA2.pos_vi = _NNEVA.pos_vi
MEMBERS.append(N3.neg_both(N4.neg_of("Hetudukaṃ", "a"), _NNEVA2))
_seen = {}
for _mb in MEMBERS:                                  # no surface may name two categories
    for _f in _mb.surfaces():
        assert _seen.setdefault(_f, _mb.vi) == _mb.vi, f"surface {_f!r} names two categories"

# =================================================================================================================
# Headings
# =================================================================================================================
PAIR_FRAG = {k: v for k, v in D5.FRAG.items() if k.endswith(("duka", "gocchaka"))}
PAIR_FRAG.update({
    "sahetukadukādi": f"{D5.FRAG['sahetukaduka']} và các mục khác",           # (termbase Hetusahetukadukādi)
    "hetusahetukadukādi": f"{D5.FRAG['hetusahetukaduka']} và các mục khác",   # termbase
    "cūḷantaradukāni": "các " + D5.FRAG["cūḷantaraduka"],                      # termbase Cūḷantaradukāni, plural (r11)
    "chagocchakāni": "sáu nhóm",                                                # cha «sáu», termbase gocchaka «nhóm»
    "saraṇaduka": D5.FRAG["saraṇaduka"],
})
TRIP_FRAG = {k: N3.BY_KEY[v].vi_title for k, v in T5.HEAD_SHORT.items()}
for _st, _k in (("vipāk", "vipaka"), ("ācayagām", "acaya"), ("vedan", "vedana")):   # «Xādittikāni»
    TRIP_FRAG[_st + "ādi"] = f"{N3.BY_KEY[_k].vi_title} và các mục khác"
DUKATIKA_TITLE_RE = re.compile(r"(\d+(?:-\d+)*\.?) (\w+?)-(\w+?)(ttikaṃ|ttikāni)")


def dukatika_title(text):
    """«1-1. Hetuduka-kusalattikaṃ» → «1-1. Bộ đôi về gốc rễ với bộ ba về thiện» (4-02's combined heading);
    «1-3-9. Hetuduka-vipākādittikāni» → «… với bộ ba về quả của nghiệp và các mục khác» (None if not one)."""
    m = DUKATIKA_TITLE_RE.fullmatch(text)
    if not m or low(m.group(2)) not in PAIR_FRAG or low(m.group(3)) not in TRIP_FRAG:
        return None
    return f"{m.group(1)} " + D.title_join(cap(PAIR_FRAG[low(m.group(2))]), TRIP_FRAG[low(m.group(3))])


def chapter_titles(name):
    tt = {}
    for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
        if ln.startswith("#"):
            t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
            v = dukatika_title(t)
            if v:
                tt[t] = v
    return tt


# =================================================================================================================
# Chapter 5-05-paccaniya-dukatika
# =================================================================================================================
POSITIVES = [m for pd in P.PAIRS for m in (pd.a, pd.b)]
BARE = {}
for _t, _ms in N4.NEG_PAIRS.items():
    for _mb in _ms:
        for _f in _mb.pforms.get("aṃ", []):
            BARE.setdefault(low(_f), _mb.vi)
_SAN = "Đã được tóm lược"
NOTES_5_05 = {
    "(Pañhāvāraṃ evaṃ vitthāretabbaṃ.)": f"({S.VARA['Pañhāvāro']} nên được trình bày chi tiết như vậy.)",   # (5-02)
    "(Pañhāvāraṃ evaṃ vitthāretabbaṃ)": f"({S.VARA['Pañhāvāro']} nên được trình bày chi tiết như vậy)",
    "(Hetusampayuttadukaṃ sahetukadukasadisaṃ.)":
        f"({N4.PAIR_TITLES['Hetusampayuttadukaṃ']} giống như {low(N4.PAIR_TITLES['Sahetukadukaṃ'])}.)",
    "(Hetuhetusampayuttadukaṃ hetusahetukadukasadisaṃ.)":
        f"({N4.PAIR_TITLES['Hetuhetusampayuttadukaṃ']} giống như {low(N4.PAIR_TITLES['Hetusahetukadukaṃ'])}.)",
    # termbase Ekapañhameva «chỉ có một câu hỏi»; etenupāyena «theo phương pháp này» (1-01)
    "(Ekapañhameva. Etena upāyena kusalākusaladukaṃ kusalattikameva ettha vaṭṭati.)":
        f"(Chỉ có một câu hỏi. Theo phương pháp này, với bộ đôi thiện và bất thiện, ở đây chỉ "
        f"{N3.BY_KEY['kusala'].vi_title} là phù hợp.)",
    "(sabbattha nava, vipākaṃ natthi)": f"(ở mọi chỗ đều có chín, không có {S.cname('vipāka')})",    # (5-02)
    # 5-01's «(Sahajātavārepi… pañhāvārepi sabbattha vitthāro.)» with the cut ending at sampayuttavārepi
    "(Sahajātavārepi… sampayuttavārepi sabbattha vitthāro.)":
        f"(Trong {low(S.VARA['Sahajātavāro'])} cũng{S.PE} trong {low(S.VARA['Sampayuttavāro'])} {T5._EVERY_PI}.)",
}
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"\bnanahetuṃ (?=nakusalo dhammo)", "nanahetu ", "slip nanahetuṃ = nanahetu before a nominative category "
         "(^7-59-1), rendered as meant"),
        (r"\bNaapaccayaṃ\b", "Naappaccayaṃ", "slip Naapaccayaṃ = Naappaccayaṃ (^7-59-42; 5-04 «Naappaccayaṃ»)"),
    ],
    "INLINE_NOTES": dict(NOTES_5_05),
    "NOTES": {},
    # «kusalākusalaṃ nahetuṃ ekaṃ khandhaṃ» (^7-59-6): one khandha, either of the two («hay», as ^7-59-1, ^7-59-5)
    "MODS": {"kusalākusalaṃ": "thiện hay bất thiện"},
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-05.md"
EXTRA = [
    ("The combined negated categories (5-03's neg_both: 4-02's join «, » of two negations)", [
        ("Nahetuṃ nakusalaṃ dhammaṃ", "«hiện tượng không phải loại gốc rễ, không phải loại thiện»"),
        ("nanahetu nakusalo dhammo", "«hiện tượng không phải loại không phải là gốc rễ, không phải loại thiện»"),
        ("nahetu ceva naahetuko ca nakusalo dhammo", "«hiện tượng vừa không phải loại gốc rễ vừa không phải loại không "
         "có gốc rễ, không phải loại thiện»"),
        ("naahetuko ceva nana ca hetu nakusalo dhammo (^7-59-36)", "«hiện tượng vừa không phải loại không có gốc rễ vừa "
         "không phải loại không phải là gốc rễ, không phải loại thiện» (5-03's neg_ceva_noca with «nana ca»)"),
        ("nahetu nasahetuko nakusalo dhammo (^7-59-39)", "«hiện tượng không phải là gốc rễ, không phải loại có gốc "
         "rễ, không phải loại thiện» (5-04's member, user decision D7)"),
        ("Āsavavippayuttaṃ nasāsavaṃ nakusalaṃ dhammaṃ (^7-59-53)", "«hiện tượng không gắn liền với ô nhiễm, không phải "
         "loại đối tượng của ô nhiễm, không phải loại thiện»"),
        ("… paṭicca…pe… nooghaṃ…pe… noyogaṃ…pe… nonīvaraṇaṃ. (^7-59-55)", "the bare words after the cuts: «… không phải "
         "loại dòng lũ… không phải loại ách… không phải loại chướng ngại.» (Paccaniya.bare)"),
    ]),
    ("Headings (dukatika_title)", [
        ("Xduka-Yttikaṃ", "4-02's «Bộ đôi về X với bộ ba về Y»"),
        ("Xdukādi / Yādittikāni", "«… và các mục khác» (termbase Hetusahetukadukādi «bộ đôi về những gì vừa là gốc rễ "
         "vừa có gốc rễ và các mục khác»)"),
        ("Cūḷantaradukāni", "«các bộ đôi xen giữa nhỏ» (termbase, with the plural)"),
        ("Chagocchakāni", "«sáu nhóm» (no termbase entry; cha «sáu», gocchaka «nhóm»)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Nasāsavaṃ nakusalaṃ dhammaṃ paṭicca…pe… naanāsavaṃ kusalaṃ dhammaṃ paṭicca…. (^7-59-49)", "«kusalaṃ» without "
         "«na»: «hiện tượng không phải loại không phải là đối tượng của ô nhiễm, thiện» as written (expected "
         "nakusalaṃ)"),
        ("Nahetuṃ nanevaācayagāmiṃ nāpacayagāmiṃ dhammaṃ (^7-59-17)", "the neva member written apart: rendered as meant "
         "(5-03's «không phải loại không dẫn đến sự tích lũy cũng không dẫn đến sự giảm trừ»)"),
        ("Nasaraṇaṃ nasanidassanasappaṭighaṃ dhammaṃ paṭicca nasaraṇo naanidassanasappaṭigho dhammo (^7-59-90, first "
         "line)", "the arising member differs from the segment's (naanidassanasappaṭigho): kept"),
        ("(Ekapañhameva. Etena upāyena kusalākusaladukaṃ kusalattikameva ettha vaṭṭati.) (^7-59-41)", "read «with the "
         "kusalākusala pair, only the kusala triplet fits here»; please review"),
        ("naahetuko ceva nana ca hetu (^7-59-36)", "«nana ca hetu» (5-04: «na nahetu ca»): one frame «vừa … vừa …» "
         "(user decision D9)"),
    ]),
]


def make_engine():
    E = N3.Paccaniya("5-05", MEMBERS, VOCAB, name=NAME, titles={**N4.titles(), **chapter_titles(NAME)},
                     positives=POSITIVES, bare=BARE)
    N3.check_titles(E, NAME)
    return E


def notes_md(E):
    return N3.paccaniya_notes(E, NAME, "5-05-paccaniya-dukatika", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-05", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
