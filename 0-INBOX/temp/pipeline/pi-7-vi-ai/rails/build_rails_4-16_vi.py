"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-16-tikaduka-sappaccayaduka (the kusala triplet with the cūḷantara
pairs), and the SHARED MODULE of the tikaduka group 4-16 … 4-21 (several pairs in one chapter).

4-15 (build_rails_4-15_vi, read-only, importlib) sets the tikaduka pattern (Tikaduka, TikadukaBlock, tside, THE JOIN
tikaduka_vi = 4-02's combined_vi in the tikaduka order); 4-03 (build_rails_4-03_vi, read-only) solved the same
multi-pair and cluster-pair problems on the dukatika side. This file adds only:

  * GroupTikaduka(tag, blocks, vocab, name, titles, closings)
                                 4-15's Tikaduka with 4-03's note handlers (vara_note / sadisa_note: the cut vāra lists
                                 «(saṃkhittaṃ. Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ)») and its
                                 relaxed shared-number count reading (MultiDukatika._group_install, unchanged)
  * group_vocab(extra)           4-02's slips, 3-01's PAIR_NOTES, 4-03's GROUP_NOTES / GROUP_HEADINGS, then the chapter's
  * side_forms(pm, pada, extra)  4-15's tside with extra Pāli surfaces of the same member (as written in the chapter)
  * pair_blocks(pairdefs, palis) one 4-15 TikadukaBlock per finished pair (a gocchaka cluster's PAIRS: members
                                 byte-identical, their own Pāli surfaces); pada_of(pm) its «…padaṃ» word
  * check_titles(E, misfits)     4-15's check_titles with 4-03's fragment_misfits
  * closing(tdef, word, frag)    «<Triplet>ttika<X>gocchakaṃ niṭṭhitaṃ.» = «Bộ ba về … với nhóm về … đã hoàn tất.»
  * adi_heading(num, tdef, word, frag)
                                 «1-20-54. Kusalattika-saññojanādidukāni» = «… với bộ đôi về xiềng xích và các mục khác»
  * TIKA_GROUP_NOTES             the notes the group shares (beyond 4-02's / 4-15's / 4-03's)
Later chapters of the group: `G = importlib … build_rails_4-16_vi.py`; `E = G.GroupTikaduka(tag, [K.TikadukaBlock(…)],
G.group_vocab(VOCAB), NAME, titles, closings)`; `E.run(NAME, 'adh-<N>', notes_path, notes_fn, reused)`.
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_4-16_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-16_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
TERMBASE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese"
                        r"\pi-7-pali-vietnamese-termbase-plain.md")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

PE = S.PE
cap, low = S.cap, S.low


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


K = _load("build_rails_4-15_vi.py", "build_rails_4_15_vi__g")      # tikaduka setter (read-only)
M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__g")      # dukatika group module (read-only)
D, P, TR = K.D, K.P, K.TR                                           # 4-02, 3-01, 1-02 (read-only)
G7 = K.G7


def load_builder(chapter):
    """A finished builder (importlib, read-only) for its members."""
    return _load(f"build_rails_{chapter}_vi.py", f"build_rails_{chapter.replace('-', '_')}_vi__g")


# =================================================================================================================
# The engine
# =================================================================================================================
class GroupTikaduka(K.Tikaduka):
    """4-15's Tikaduka (every frame, slot, join and Pañhāvāra state unchanged) with 4-03's group notes installed."""

    def __init__(self, tag, blocks, vocab, name, titles=None, closings=None):
        vocab = dict(vocab)
        vocab["CLOSING"] = {**vocab.get("CLOSING", {}), **(closings or {})}       # (3-01's Pair merges CLOSING)
        super().__init__(tag, blocks, vocab, name=name, titles=titles)
        check_keys(self)
        M.MultiDukatika._group_install(self)                       # 4-03's vara_note / sadisa_note, relaxed count
        self._tika_group_install()

    AMPI_LIST = re.compile(r"\w+vār(?:am|o)pi…")

    def _tika_group_install(self):
        """A cut «-vārampi» / «-vāropi» list as 4-15 (the family setter) writes it: «(Mục về sự cùng sinh… mục về sự
        gắn liền cũng …)», one «cũng» before what holds (4-15's TIKADUKA_NOTES); 4-03's vara_note also puts one before
        the cut («Mục về sự cùng sinh cũng…»). The «-vārepi» lists keep 4-03's «Trong … cũng…» (4-15 has none)."""
        E, T = self, self.T
        base = T.note_vi

        def note_vi(n):
            if n in T.NOTES or n in T.INLINE_NOTES or not self.AMPI_LIST.search(n) or "vārepi" in n:
                return base(n)
            v = base(n)
            if " cũng…" in v:
                E.fired["cut «-vārampi» list as 4-15"] += 1
                v = v.replace(" cũng…", "…")
            return v

        self.note_vi = note_vi
        T.note_vi = note_vi


def side_forms(pm, pada, extra=None):
    """4-15's tside, with extra Pāli surfaces {ending: [surface]} of the same member («nakenaci viññeyyaṃ»)."""
    sd = K.tside(pm, pada)
    for e, fs in (extra or {}).items():
        sd.forms.setdefault(e, [])
        sd.forms[e] = list(sd.forms[e]) + [f for f in fs if f not in sd.forms[e]]
    return sd


def pada_of(pm):
    """The «…padaṃ» heading word of a finished pair member («anāsavo» → «Anāsavapadaṃ»)."""
    o = pm.pforms["o"][0] if pm.rewritten else pm.pali + "o"
    return cap(o.replace(" ", "")[:-1]) + "apadaṃ"


def rekey(sd, prefix):
    """A side under a private key (two finished chapters may use the same member key: 3-09 upādā and 3-10 upādāna
    are both «upa»; the combined member's key and token come from it)."""
    return K.TSide(prefix + sd.key, sd.vi, sd.forms, sd.pada)


def pair_blocks(pairdefs, palis, trips=None, prefix=""):
    """One TikadukaBlock per finished pair (pairdefs = the finished pair / gocchaka chapter's PairDefs, so every member
    is byte-identical; 4-15's tside takes the member's own Pāli surfaces): palis = the pair words of the combined
    headings («āsavadukaṃ» for «Kusalattika-āsavadukaṃ»); trips: default the kusala triplet; prefix: a private key
    prefix (rekey) when another pair of the chapter has the same member keys."""
    trips = trips or K.triplets("kusala")
    assert len(pairdefs) == len(palis), "one pair word per pair"
    return [K.TikadukaBlock(pali, pd.topic, [rekey(K.tside(pd.a, pada_of(pd.a)), prefix),
                                             rekey(K.tside(pd.b, pada_of(pd.b)), prefix)], trips)
            for pd, pali in zip(pairdefs, palis)]


def check_keys(E):
    """Every combined member's key unique (a clash would give one member another's Vietnamese)."""
    seen = {}
    for mb in E.combined:
        assert mb.key not in seen or seen[mb.key] == mb.vi, f"member key clash {mb.key}: {seen[mb.key]!r} / {mb.vi!r}"
        assert mb.key not in seen, f"member key used twice: {mb.key}"
        seen[mb.key] = mb.vi


def group_vocab(extra=None):
    """4-02's slips, 3-01's pair notes, 4-03's group notes and headings, the group's notes, then the chapter's."""
    v = {"SLIPS": list(D.VOCAB["SLIPS"]), "INLINE_NOTES": {**P.PAIR_NOTES, **M.GROUP_NOTES, **TIKA_GROUP_NOTES},
         "HEADINGS": {**M.GROUP_HEADINGS, **TIKA_GROUP_HEADINGS}}
    return TR.merge_vocab(v, extra or {})


def check_titles(E, fragment_misfits=(), named_only=()):
    """4-15's check_titles: the triplet titles, the pair fragments and the «…padaṃ» headings against the locked
    termbase; fragment_misfits: pair topics whose finished pair chapter (byte-identical) differs from the termbase
    fragment (reported, as 4-03's); named_only: pair topics whose members the chapter names in a line but which have
    no heading of their own (not checked)."""
    tb = TERMBASE.read_text(encoding="utf-8")
    for b in E.blocks:
        if b.topic in named_only:
            continue
        for td in b.triplets:
            assert f": {td.vi_title}}}" in tb, f"triplet title {td.vi_title!r} not in the termbase"
        if b.topic in fragment_misfits:
            assert f": {b.pair_frag}}}" not in tb, f"{b.topic}: listed as a misfit but the termbase has it"
        else:
            assert f": {b.pair_frag}}}" in tb, f"pair fragment {b.pair_frag!r} not in the termbase"
        for sd in b.sides:
            m = re.search(rf"^{re.escape(sd.pada)}: \{{[^}}]*\(heading\): ([^}}]*)\}}", tb, re.M)
            if m:
                assert low(m.group(1)) == low(K.pada_vi(sd)), f"pada {sd.pada}: termbase {m.group(1)!r}"


def adi_heading(num, tdef, pali_word, frag):
    """«1-20-54. Kusalattika-saññojanādidukāni» = «1-20-54. Bộ ba về thiện với bộ đôi về xiềng xích và các mục khác»
    (termbase saññojanādidukāni / hetvādidukāni «bộ đôi về … và các mục khác»; 4-15's heading join)."""
    return {f"{num} {cap(tdef.pali[:-1])}-{pali_word}": f"{num} {K.tikaduka_heading(tdef, frag + ' và các mục khác')}"}


def closing(tdef, pali_word, frag):
    """«Kusalattika<word> niṭṭhitaṃ.» = «Bộ ba về thiện với <frag> đã hoàn tất.» (4-15's tikaduka_heading)."""
    return {f"{cap(tdef.pali[:-1])}{pali_word} niṭṭhitaṃ.": f"{K.tikaduka_heading(tdef, frag)} đã hoàn tất."}


# =================================================================================================================
# Notes the group shares
# =================================================================================================================
_KT_PV = K._KT_PV                                    # «Cũng như mục hỏi đáp trong bộ ba về thiện, nên … như vậy.»
_CUT5, _PAT = K._CUT5, K._PAT                         # 4-15: «Mục về sự cùng sinh… mục về sự gắn liền», «mục về sự …»
_SV_, _PV_ = S.VARA["Sahajātavāro"], low(S.VARA["Pañhāvāro"])        # «Mục về sự cùng sinh», «mục hỏi đáp»
_EVAM = "cũng nên được trình bày chi tiết như vậy"                    # termbase vitthāretabbaṃ; evaṃ «như vậy» (4-15)
TIKA_GROUP_NOTES = {
    # (the cut «-vārampi» lists: GroupTikaduka._tika_group_install, 4-15's form)
    # «-vārampi … evaṃ vitthāretabbaṃ»: 4-15's cut list, then «cũng nên được trình bày chi tiết như vậy» (as 4-15's
    # «(Yathā sahajātavārampi… evaṃ vitthāretabbaṃ.)» «… nên được trình bày chi tiết như vậy»)
    "(Sahajātavārampi… pañhāvārampi evaṃ vitthāretabbaṃ.)": f"({_SV_}… {_PV_} {_EVAM}.)",
    "(Sahajātavārampi… pañhāvārampi evaṃ vitthāretabbaṃ)": f"({_SV_}… {_PV_} {_EVAM})",
    "(saṃkhittaṃ. Sahajātavārampi… sampayuttavārampi pañhāvārampi evaṃ vitthāretabbaṃ)":
        f"(đã được tóm lược. {_CUT5}, {_PV_} {_EVAM})",
    "(saṃkhittaṃ. Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ)": f"(đã được tóm lược. {_KT_PV[:-1]})",
    "(saṃkhittaṃ. Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ.)": f"(đã được tóm lược. {_KT_PV})",
}
# the numbered «Paṭiccavārādi» written in italics («####### *1-7. Paṭiccavārādi*»): 3-01's titles serve the plain
# heading only, so the same Vietnamese is given to the italic one here (4-15's titles)
TIKA_GROUP_HEADINGS = {f"{n} Paṭiccavārādi": f"{n} {cap(K.TB_PATICCADI)}" for n in ("1-6.", "1-7.")}


def group_notes(E, name, title, vocab, extra=(), reused=()):
    """4-15's tikaduka_notes for a chapter of the group (the group notes listed once, in the 4-16 file)."""
    txt = K.tikaduka_notes(E, name, title, vocab, extra, reused)
    return txt.replace("this file lists the chapter's pairs and own strings.",
                       "several pairs in one chapter: build_rails_4-16_vi.GroupTikaduka (4-03's note handlers). This "
                       "file lists the chapter's pairs and own strings.")


# =================================================================================================================
# Chapter 4-16-tikaduka-sappaccayaduka (the cūḷantara pairs, 3-02, with the kusala triplet)
# =================================================================================================================
NAME = "4-16-tikaduka-sappaccayaduka.md"
C2 = load_builder("3-02")                                           # cūḷantara members (read-only)
_PD = {pd.title: pd for pd in C2.PAIRS}
_KUS = K.triplets("kusala")
_KV_MISFIT = _PD["Kenaciviññeyyadukaṃ"].topic                       # (4-04: kept byte-identical with 3-02)


def _block(title, pali, pada_a, pada_b, extra_b=None):
    pd = _PD[title]
    return K.TikadukaBlock(pali, pd.topic, [side_forms(pd.a, pada_a), side_forms(pd.b, pada_b, extra_b)], _KUS)


def make_blocks():
    return [
        _block("Sappaccayadukaṃ", "sappaccayadukaṃ", "Sappaccayapadaṃ", "Appaccayapadaṃ"),
        _block("Saṅkhatadukaṃ", "saṅkhatadukaṃ", "Saṅkhatapadaṃ", "Asaṅkhatapadaṃ"),
        _block("Sanidassanadukaṃ", "sanidassanadukaṃ", "Sanidassanapadaṃ", "Anidassanapadaṃ"),
        _block("Sappaṭighadukaṃ", "sappaṭighadukaṃ", "Sappaṭighapadaṃ", "Appaṭighapadaṃ"),
        _block("Rūpīdukaṃ", "rūpīdukaṃ", "Rūpīpadaṃ", "Arūpīpadaṃ"),
        _block("Lokiyadukaṃ", "lokiyadukaṃ", "Lokiyapadaṃ", "Lokuttarapadaṃ"),
        # «nakenaci viññeyyaṃ» as written (^7-50-48) = 3-02's second member «kenaci naviññeyyaṃ» (termbase viññeyyaṃ
        # «the negated form when nakenaci precedes»; 5-04 «nanakenaci viññeyya» likewise as the negated KN)
        _block("Kenaciviññeyyadukaṃ", "kenaciviññeyyadukaṃ", "Kenaciviññeyyapadaṃ", "Kenacinaviññeyyapadaṃ",
               extra_b={e: ["nakenaci viññeyy" + e] for e in ("aṃ", "o", "assa")} | {"añca": ["nakenaci viññeyyañca"]}),
    ]


_TERM = "thuật ngữ"                                                 # termbase atītasadisaṃ «giống như thuật ngữ …»
VOCAB = {
    "INLINE_NOTES": {
        "(sappaccayadukasadisaṃ)": f"(giống như {low(P.pair_title(_PD['Sappaccayadukaṃ'].topic))})",   # termbase
        "(kenaciviññeyyasadisaṃ)": f"(giống như {_TERM} {_PD['Kenaciviññeyyadukaṃ'].a.vi})",
    },
}
TITLES = {}
CLOSINGS = closing(_KUS[0], "cūḷantaradukaṃ", low(C2.TITLES["Cūḷantaradukaṃ"]))
REUSED = [
    ("Cūḷantaradukaṃ", "Bộ đôi xen giữa nhỏ", "1"),
]
NOTES_MD = RAILS_DIR / "notes-rails-4-16.md"
EXTRA = [
    ("Group notes (TIKA_GROUP_NOTES, build_rails_4-16_vi; with 4-03's GROUP_NOTES and note handlers)",
     list(TIKA_GROUP_NOTES.items())),
    ("Closing", list(CLOSINGS.items())),
    ("Clashes between finished chapters (resolved by the family setter)", [
        ("(Sahajātavārampi…pe… sampayuttavārampi vitthāretabbaṃ.) and every cut «-vārampi» list", "4-15 (family "
         "setter, TIKADUKA_NOTES) «(Mục về sự cùng sinh… mục về sự gắn liền cũng nên được trình bày chi tiết.)», "
         "followed for every cut «-vārampi» list; 4-03's vara_note (4-07, 4-09 … 4-14) aligned to it in the consistency "
         "step; the «-vārepi» lists keep 4-03's «Trong mục về sự cùng sinh cũng… …» (4-15 has none)"),
    ]),
    ("Termbase notes (reported)", [
        ("Kusalattika-kenaciviññeyyadukaṃ (heading)", "«Bộ ba về thiện với bộ đôi về những gì có thể được một loại "
         "thức nào đó nhận biết» (3-02's pair title, APPROVED §6; the termbase fragment differs): misfit, kept "
         "byte-identical with 3-02 / 4-04"),
        ("sappaccayadukasadisaṃ (note)", "«giống như bộ đôi về những gì có điều kiện» (termbase)"),
        ("kenaciviññeyyasadisaṃ (note)", "«giống như thuật ngữ có thể được một loại thức nào đó nhận biết» (no termbase "
         "entry; termbase atītasadisaṃ «giống như thuật ngữ thuộc quá khứ»; the member of 3-02)"),
        ("Kusalattikacūḷantaradukaṃ niṭṭhitaṃ.", "«Bộ ba về thiện với bộ đôi xen giữa nhỏ đã hoàn tất.» (termbase "
         "Cūḷantaradukaṃ «bộ đôi xen giữa nhỏ»; 4-15's tikaduka heading join)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("nakenaci viññeyyaṃ / nakenaci viññeyyo (^7-50-48)", "the pair's second member written «nakenaci viññeyya» "
         "(3-02 «kenaci naviññeyya»): the same member, «không thể được một loại thức nào đó nhận biết»"),
        ("Pañhāvāra blocks with no «Pañhāvāro» heading (^7-50-6, ^7-50-14 …)", "rendered as the Pañhāvāra frame they "
         "are (4-15's panha_state)"),
    ]),
]


def make_engine():
    E = GroupTikaduka("4-16", make_blocks(), group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    check_titles(E, fragment_misfits=(_KV_MISFIT,))
    return E


def notes_md(E):
    return group_notes(E, NAME, "4-16-tikaduka-sappaccayaduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-16", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
