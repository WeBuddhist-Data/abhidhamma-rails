"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-03-dukatika-sahetukaduka, and the SHARED MODULE of the dukatika
group 4-03 … 4-14 (several pairs in one chapter).

4-02 (build_rails_4-02_vi, read-only, importlib) sets the dukatika pattern for ONE pair; the chapters 4-03 … 4-14 run
several pairs each (4-03: sahetuka, hetusampayutta, hetusahetuka, hetuhetusampayutta, nahetusahetuka), so this file
adds only:

  * DPair(pali, topic, sides, triplets)  one pair of a chapter: its heading word («Sahetuka» for
                                         «Sahetukaduka-kusalattikaṃ»), its «bộ đôi về <topic>» (the finished pair
                                         chapter's PairDef topic = termbase heading fragment), its two sides
                                         (4-02's PairSide) and its triplets (4-02's TripletDef, default: kusalattika)
  * MultiDukatika(tag, dpairs, vocab, name, titles)
                                         4-02's Dukatika with several pairs: every combined member, heading, «…padaṃ»
                                         and closing of every pair (4-02's combined_member / combined_heading / pada_vi
                                         / THE JOIN combined_vi, unchanged)
  * side_from(pm, forms)                 a side whose Vietnamese is the finished pair chapter's member (pm.vi)
  * triplet(key, pali)                   a 4-02 TripletDef, under another Pāli heading word where the chapter abbreviates
                                         it («micchattattikaṃ», «sanidassanattikaṃ»)
  * multi_notes(E, …)                    notes-rails-<N>.md for such a chapter
  * GROUP_NOTES                          the notes the group shares (beyond 4-02's DUKATIKA_NOTES)
Later chapters of the group: `M = importlib … build_rails_4-03_vi.py`; `E = M.MultiDukatika(tag, [M.DPair(…)], vocab,
NAME)`; `E.run(NAME, 'adh-<N>', notes_path, lambda e: M.multi_notes(e, …), reused)`.
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_4-03_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-03_vi.py --show a b (debug: non-empty source lines a … b)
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


D = _load("build_rails_4-02_vi.py", "build_rails_4_02_vi__m")      # dukatika setter (read-only)
P = D.P                                                            # 3-01, pair-family setter (read-only)
TR = D.TR                                                          # 1-02, triplet-slot setter (read-only)
G7 = D.G7                                                          # 2-07 (read-only)
_TBY = {t.key: t for t in D.TRIPLETS}


def load_builder(chapter):
    """A finished pair builder (importlib, read-only) for its members."""
    return _load(f"build_rails_{chapter}_vi.py", f"build_rails_{chapter.replace('-', '_')}_vi__m")


def triplet(key, pali=None):
    """4-02's TripletDef; under another Pāli heading word when the chapter abbreviates it (one Vietnamese title)."""
    t = _TBY[key]
    if pali is None or pali == t.pali:
        return t
    return D.TripletDef(t.key, pali, t.chapter, t.vi_title,
                        [D.TMember(m.key, m.kind, m.stem, m.src, m.pada) for m in t.members])


KUSALA = [triplet("kusala")]


def side_from(pm, forms):
    """A pair side: the Pāli surfaces before the triplet word ({aṃ, añca, o, assa}; «añca» = the accusative, the
    «ca» follows the triplet word) and the Vietnamese of the finished pair chapter's member."""
    f = dict(forms)
    f.setdefault("añca", f["aṃ"])
    return D.PairSide(pm.key, pm.vi, f)


def side_a(pm, stem):
    """An a-stem side (sahetuk-, āsav- …) with the finished member's Vietnamese."""
    return side_from(pm, {"aṃ": stem + "aṃ", "o": stem + "o", "assa": stem + "assa"})


class DPair:
    """One pair of a dukatika chapter."""

    def __init__(self, pali, topic, sides, triplets=None):
        self.pali, self.topic, self.sides = pali, topic, sides
        self.triplets = triplets or KUSALA
        self.frag = D.pair_fragment(topic)


class MultiDukatika(D.Dukatika):
    """4-02's Dukatika with several pairs in one chapter (every frame and slot unchanged)."""

    def __init__(self, tag, dpairs, vocab, name, titles=None, closings=None, pure=()):
        """pure: finished pair members (3-01's PM) the chapter also names with no triplet word («Upekkhāsahagatañca
        naupekkhāsahagatañca dhammaṃ», 4-13): rendered as their pair chapter has them."""
        self.dpairs = dpairs
        self.sides = [sd for dp in dpairs for sd in dp.sides]
        trs = []
        for dp in dpairs:
            for td in dp.triplets:
                if td not in trs:
                    trs.append(td)
        self.triplets = trs
        self.pair_pali, self.topic = dpairs[0].pali, dpairs[0].topic
        self.pair_frag = dpairs[0].frag
        cms = [D.combined_member(sd, td, tm) for dp in dpairs for td in dp.triplets for tm in td.members
               for sd in dp.sides]
        tt = {"Paṭiccavārādi": cap(D.TB_PATICCADI), "1-6. Paṭiccavārādi": f"1-6. {cap(D.TB_PATICCADI)}"}
        cl = {}
        for dp in dpairs:
            for td in dp.triplets:
                hv = D.combined_heading(dp.frag, td)
                tt[f"{dp.pali}duka-{td.pali}"] = hv
                cl[f"{dp.pali}duka{td.pali} niṭṭhitaṃ."] = f"{hv} đã hoàn tất."
                for tm in td.members:
                    tt[tm.pada] = D.pada_vi(tm)
        tt.update(titles or {})
        cl.update(closings or {})
        for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
            if ln.startswith("#"):
                t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1]
                m = re.fullmatch(r"((?:\d+-)+\d+\.? )(\S+)", t)
                if m and m.group(2) in tt and t not in tt:
                    tt[t] = m.group(1) + tt[m.group(2)]
        base = G7.merge(D.dukatika_vocab(), vocab)
        P.Pair.__init__(self, tag, [], base, extra_members=cms + list(pure), titles=tt, closings=cl)
        self.combined = cms
        self._dukatika_install()
        self._group_install()

    def _group_install(self):
        """The notes of a cut vāra list («(Sahajātavārepi…pe… pañhāvārepi sabbattha ekaṃ.)»: vara_note) after the
        explicit tables."""
        E, T = self, self.T
        base = T.note_vi

        def note_vi(n):
            if n in T.NOTES or n in T.INLINE_NOTES:
                return base(n)
            v = vara_note(n, T.num_vi)
            if v is not None:
                E.fired["vāra-list note"] += 1
                return v
            v = sadisa_note(n, T.num_vi)
            if v is not None:
                E.fired["«…sadisaṃ» note with a vāra list"] += 1
                return v
            return base(n)

        self.note_vi = note_vi
        T.note_vi = note_vi
        # a count locative cut before the next one with no number of its own («nakamme…pe… namagge ekaṃ»): 2-07's
        # shared-number group with its cut («trường hợp không do điều kiện nghiệp… trường hợp không do điều kiện con
        # đường có một», 2-07's group_text); 2-07 refuses only the cut right after the FIRST locative, read here the
        # same way as a cut after a later one
        msg = "cut after the first locative"

        def relaxed(fn):
            def run(s):
                try:
                    return fn(s)
                except Exception as ex:                  # noqa: BLE001
                    if not P._is_unplaced(ex) or msg not in str(ex):
                        raise
                need = T.need
                T.need = lambda c, m, need=need: None if str(m).startswith(msg) else need(c, m)
                try:
                    r = fn(s)
                finally:
                    T.need = need
                E.fired["count locative cut before the next (shared number)"] += 1
                return r
            return run

        T.tr_count = relaxed(T.tr_count)
        T.is_count_sentence = relaxed(T.is_count_sentence)

    PANHA_LINE = re.compile(r"paccayena paccayo")
    VARA_LINE = re.compile(r"\buppajj(?:ati|anti|eyya|eyyuṃ)\b")

    def panha_state(self, ln, panha):
        """3-01's state; a block whose Pañhāvāra has no «Pañhāvāro» heading (only a second «Paccayacatukkaṃ», as
        4-04 has it): a «… paccayena paccayo» line with no «uppajjati» opens the Pañhāvāra, a vāra line closes it."""
        st = super().panha_state(ln, panha)
        if ln.startswith("#"):
            return st
        if self.PANHA_LINE.search(ln) and not self.VARA_LINE.search(ln):
            return True
        if self.VARA_LINE.search(ln) and not self.PANHA_LINE.search(ln):
            return False
        return st


def check_titles(E, fragment_misfits=()):
    """The pair fragments, triplet titles and «…padaṃ» headings against the locked termbase; fragment_misfits: pair
    words whose finished pair chapter (byte-identical members) differs from the termbase fragment (reported)."""
    tb = TERMBASE.read_text(encoding="utf-8")
    missing = [dp.pali for dp in E.dpairs if dp.pali not in fragment_misfits and f": {dp.frag}}}" not in tb]
    assert not missing, f"pair fragments not in the termbase (list them as misfits and report): {missing}"
    for dp in E.dpairs:
        if dp.pali in fragment_misfits:
            assert f": {dp.frag}}}" not in tb, f"{dp.pali}: listed as a misfit but the termbase has it"
            continue
        for td in dp.triplets:
            assert f": {td.vi_title}}}" in tb, f"triplet title {td.vi_title!r} not in the termbase"
            for tm in td.members:
                m = re.search(rf"^{re.escape(tm.pada)}: \{{[^}}]*\(heading\): ([^}}]*)\}}", tb, re.M)
                if m:
                    assert low(m.group(1)) == low(D.pada_vi(tm)), f"pada {tm.pada}: termbase {m.group(1)!r}"


# =================================================================================================================
# Notes the group shares
# =================================================================================================================
_c = S.cname
_V = S.VARA
_PV = low(_V["Pañhāvāro"])                                       # «mục hỏi đáp» (termbase pañhāvārepi)
_SV = low(_V["Sahajātavāro"])                                    # «mục về sự cùng sinh» (termbase Sahajātavārepi)
GROUP_NOTES = {
    # one «pi» missing in the list (saṃsaṭṭhavāro): one «cũng» covers the list in Vietnamese
    "(Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāro sampayuttavāropi paṭiccavārasadisā vitthāretabbā.)":
        D.DUKATIKA_NOTES["(Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi "
                         "paṭiccavārasadisā vitthāretabbā.)"],
    f"({D._KT_P[:-1]})": f"({D._KT[:-1]})",                       # 4-02's note with the full stop outside: «…)».
    "(sabbattha ekaṃ)": "(ở mọi chỗ đều có một)",                   # (= 3-01's note_vi; termbase sabbattha)
    "(pañhāvārepi sabbattha ekaṃ)": f"(trong {_PV} cũng ở mọi chỗ đều có một)",
    "(pañhāvārepi sabbattha ekaṃ.)": f"(trong {_PV} cũng ở mọi chỗ đều có một.)",
    "(sabbattha ekaṃ, saṃkhittaṃ)": "(ở mọi chỗ đều có một, đã được tóm lược)",
    "(sabbattha nava, saṃkhittaṃ)": "(ở mọi chỗ đều có chín, đã được tóm lược)",
    # (keys as 1-01's norm_pali leaves them: «…pe…» = «…»)
    "(Sahajātavārepi… pañhāvārepi sabbattha ekaṃ)": f"(Trong {_SV} cũng… trong {_PV} cũng ở mọi chỗ đều có một)",
    "(Sahajātavārepi… pañhāvārepi sabbattha ekaṃ.)": f"(Trong {_SV} cũng… trong {_PV} cũng ở mọi chỗ đều có một.)",
    "(saṃkhittaṃ. Sahajātavārepi… pañhāvārepi sabbattha ekaṃ)":
        f"(đã được tóm lược. Trong {_SV} cũng… trong {_PV} cũng ở mọi chỗ đều có một)",
    "(saṃkhittaṃ, sahajātavāropi… pañhāvāropi sabbattha sadisā)":           # (3-01 ekasadisaṃ «đều giống nhau»)
        f"(đã được tóm lược, {_SV}… {_PV} cũng ở mọi chỗ đều giống nhau)",
    # sahajātavārādi «mục về sự cùng sinh và các mục khác» (as termbase Paṭiccavārādi; set in 4-10)
    "(saṃkhittaṃ, sahajātavārādi vitthāretabbo)": f"(đã được tóm lược, {_SV} và các mục khác nên được trình bày chi tiết)",
    "(Saṃkhittaṃ, sahajātavārādi vitthāretabbo)": f"(Đã được tóm lược, {_SV} và các mục khác nên được trình bày chi tiết)",
    "(saṃkhittaṃ. Sahajātavārādi vitthāretabbo)":
        f"(đã được tóm lược. {cap(_SV)} và các mục khác nên được trình bày chi tiết)",
    "(Saṃkhittaṃ. Sahajātavārādi vitthāretabbo.)":
        f"(Đã được tóm lược. {cap(_SV)} và các mục khác nên được trình bày chi tiết.)",
    "(Sahajātavārādi vitthāretabbo.)": f"({cap(_SV)} và các mục khác nên được trình bày chi tiết.)",
}
TERM = "thuật ngữ"                                               # (4-02: a member named alone in a note)


def pada_of(k, pair_frag):
    """«thuật ngữ <kusala-triplet member k> của <bộ đôi về …>» for «<X>duka<kusala / akusala / abyākata>sadisaṃ»
    references in the notes (the padaṃ headings «Thuật ngữ …»; set in 4-10)."""
    return f"{TERM} {D.TRIPLETS[0].members[k].vi} của {pair_frag}"


# «<X>dukasadisaṃ» / «<X>duka<kusala|akusala|abyākata>sadisaṃ» references (termbase lokiyadukasadisaṃ «giống như bộ
# đôi về thế gian»); a chapter adds its own pairs with like_pair(pāli, fragment)
LIKE = {}
_KUS_SUFFIX = {"kusala": 0, "akusala": 1, "abyākata": 2}


def like_pair(pali, frag):
    """Register «<pali>dukasadisaṃ» = «giống như <frag>» and its triplet parts «<pali>duka<kusala …>sadisaṃ»."""
    LIKE[f"{pali}duka"] = frag
    for suf, k in _KUS_SUFFIX.items():
        LIKE[f"{pali}duka{suf}"] = pada_of(k, frag)


like_pair("Lokiya", "bộ đôi về thế gian")                                   # termbase Lokiyaduka
like_pair("Lokiyalokuttara", "bộ đôi về những gì thuộc thế gian và vượt thế gian")   # (4-09, as lokiyalokuttaragamana-)


def sadisa_note(n, num_vi):
    """«(saṃkhittaṃ. <X>sadisaṃ. <vāra list>)» / «(saṃkhittaṃ, <x>sadisaṃ. <vāra list>)» = «(đã được tóm lược. Giống
    như <X>. <vara_note>)» (4-09 … 4-11 wrote these one by one; the same strings). None when not of this shape."""
    m = re.fullmatch(r"\(((?:[Ss]aṃkhittaṃ)([.,]) )?(\w[\w ]*?)sadisaṃ\. (.+?)(\.?)\)", n)
    if not m:
        return None
    key = m.group(3)
    like = LIKE.get(key[:1].upper() + key[1:])
    vn = vara_note(f"({m.group(4)}{m.group(5)})", num_vi)
    if like is None or vn is None:
        return None
    pre = ""
    if m.group(1):
        pre = ("Đ" if m.group(1)[0] == "S" else "đ") + "ã được tóm lược" + m.group(2) + " "
    g = "giống" if (m.group(2) == "," or (not m.group(1) and key[:1].islower())) else "Giống"
    return f"({pre}{g} như {like}. {vn[1:]}"


_VN_PRE = {"saṃkhittaṃ. ": "đã được tóm lược. ", "Saṃkhittaṃ. ": "Đã được tóm lược. ",
           "saṃkhittaṃ, ": "đã được tóm lược, ", "Paccanīyaṃ. ": "Chiều nghịch. "}
_VN_TAIL = {   # after the last vāra of the list («cũng» = the «pi» of the list)
    "paṭiccavārasadisā vitthāretabbā": "cũng nên được trình bày chi tiết giống như mục về sự tùy thuộc",   # (4-02)
    "paṭiccavārasadisā": "cũng giống như mục về sự tùy thuộc",                                         # (3-01)
    "paṭiccavārasadisaṃ vitthāretabbaṃ": "cũng nên được trình bày chi tiết giống như mục về sự tùy thuộc",
    "paṭiccavārasadisaṃ": "cũng giống như mục về sự tùy thuộc",
    "sabbattha vitthāretabbo": "cũng nên được trình bày chi tiết ở mọi chỗ",                  # termbase vitthāretabbo
    "sabbattha vitthāretabbā": "cũng nên được trình bày chi tiết ở mọi chỗ",
    "sabbattha vitthāretabbaṃ": "cũng nên được trình bày chi tiết ở mọi chỗ",
    "vitthāretabbo": "cũng nên được trình bày chi tiết",
    "vitthāretabbā": "cũng nên được trình bày chi tiết",
    "sabbattha sadisā": "cũng ở mọi chỗ đều giống nhau",                       # (3-01 ekasadisaṃ «đều giống nhau»)
    "vitthāretabbaṃ": "cũng nên được trình bày chi tiết",                      # (after the longer tails above)
    "kātabbaṃ": "cũng nên được làm",                                            # termbase kātabbaṃ
}
_VN_ITEM = re.compile(r"(\w+?)vār(e|o|am)pi")                    # «-vārampi» (neuter accusative) = «-vāropi»


def vara_note(n, num_vi):
    """A note on a list of vāras, cut or whole, and what holds for them: «(Sahajātavārepi…pe… pañhāvārepi sabbattha
    ekaṃ.)» = «(Trong mục về sự cùng sinh cũng… trong mục hỏi đáp cũng ở mọi chỗ đều có một.)»; «-vāropi» = «mục …»,
    «-vārepi» = «trong mục …» (termbase Sahajātavārepi, pañhāvārepi); the «pi» = «cũng» before each cut (a «-vārampi»
    / «-vāropi» list: only before what holds, as 4-15) and before what holds; prefixes «saṃkhittaṃ.» / «Paccanīyaṃ.» as 4-02's notes. None when the note is not of this shape."""
    m = re.fullmatch(r"\((.*?)(\.?)\)", n)
    if not m:
        return None
    body, dot = m.group(1), m.group(2)
    pre = ""
    while True:
        for k, v in _VN_PRE.items():
            if body.startswith(k):
                pre, body = pre + v, body[len(k):]
                break
        else:
            break
    tail = None
    for k, v in _VN_TAIL.items():
        if body.endswith(" " + k):
            tail, body = v, body[:-len(k) - 1]
            break
    if tail is None:
        mm = re.search(r" sabbattha (\w+)$", body)
        if not mm or low(mm.group(1)) not in S.PALI_NUM:
            return None
        tail, body = f"cũng ở mọi chỗ đều có {num_vi(mm.group(1))}", body[:mm.start()]
    toks = re.findall(r"…|[^\s…]+", body)
    if not toks or toks[0] == "…" or toks[-1] == "…":
        return None
    out, prev_item, ampi = "", False, False
    for t in toks:
        if t == "…":                  # a cut «-vārampi / -vāropi» list: no «cũng» before the cut (4-15; review r9)
            out += "…" if ampi else " cũng…"
            prev_item = False
            continue
        ampi = not t.endswith("vārepi")
        mi = _VN_ITEM.fullmatch(t)
        if not mi or f"{cap(mi.group(1))}vāro" not in S.VARA:
            return None
        name = low(S.VARA[f"{cap(mi.group(1))}vāro"])
        v = ("trong " if mi.group(2) == "e" else "") + name
        v = cap(v) if t[:1].isupper() else v
        out += (", " if prev_item else (" " if out else "")) + v
        prev_item = True
    if "…" not in body:
        if len(toks) < 2:
            return None
        k = out.rindex(", ")                          # a whole list: «A, B, … và Z» (as 4-02's DUKATIKA_NOTES)
        out = out[:k] + " và " + out[k + 2:]
    return f"({pre}{out} {tail}{dot})"


def vara_rows(notes):
    """(Pāli, Vietnamese) rows of vara_note for a chapter's notes file (the Pāli as written, «…pe…» kept)."""
    out = []
    for n in notes:
        v = vara_note(n.replace("…pe… ", "… ").replace("…pe…", "… ").replace(" … ", "… "), TR.T1.num_vi)
        assert v is not None, n
        out.append((n, v))
    return out


def gocchaka_dpairs(pairdefs, s, os_, on, palis, which=(0, 1, 2, 3, 4, 5)):
    """The dukatika pairs of a gocchaka cluster (3-03's matrix order; pairdefs = the finished gocchaka chapter's
    PAIRS, so the members are byte-identical): s = the cluster stem («āsav»), os_ / on = the objective stems
    («sāsav» / «anāsav»), palis = the pair words of the combined headings («Āsava», «Sāsava» …), one per pair;
    which = the matrix pairs the cluster has (parāmāsa: (0, 1, 2, 3, 5), as 3-08)."""
    va, vb = s + "asampayutt", s + "avippayutt"

    def ce(a, b):          # «Añceva Bñca» / «Ao ceva Bo ca» / «Aassa ceva Bassa ca»
        return {"aṃ": f"{a}añceva {b}añca", "o": f"{a}o ceva {b}o ca", "assa": f"{a}assa ceva {b}assa ca"}

    def cn(a, b):          # «Añceva no ca Bṃ» / «Ao ceva no ca Bo» / «Aassa ceva no ca Bassa»
        return {"aṃ": f"{a}añceva no ca {b}aṃ", "o": f"{a}o ceva no ca {b}o", "assa": f"{a}assa ceva no ca {b}assa"}

    def vc(a, b):          # «Aṃ Bṃ» / «Ao Bo» / «Aassa Bassa»
        return {"aṃ": f"{a}aṃ {b}aṃ", "o": f"{a}o {b}o", "assa": f"{a}assa {b}assa"}

    forms = [(None, s, "no" + s), (None, os_, on), (None, va, vb), (ce(s, os_), cn(os_, s)), (ce(s, va), cn(va, s)),
             (vc(vb, os_), vc(vb, on))]
    out = []
    forms = [forms[k] for k in which]
    assert len(pairdefs) == len(palis) == len(which), "one pair definition and one pair word per matrix pair"
    for pd, pali, f in zip(pairdefs, palis, forms):
        if f[0] is None:
            sides = [side_a(pd.a, f[1]), side_a(pd.b, f[2])]
        else:
            sides = [side_from(pd.a, f[0]), side_from(pd.b, f[1])]
        out.append(DPair(pali, pd.topic, sides))
    return out


def _two_names_adi(a, b, neg):
    """«Hetu-ārammaṇapaccayādi» = «Điều kiện gốc rễ, điều kiện đối tượng và các điều kiện khác» (two names, then
    «ādi»; as 4-02's «Nahetu-naārammaṇapaccayādi» «Phần không do …, phần không do … và các mục khác»)."""
    n = TR.T1.cond_heading_name
    return f"{cap(n(a))}, {n(b)} và {'các mục khác' if neg else 'các điều kiện khác'}"


GROUP_HEADINGS = {
    "Hetu-ārammaṇapaccayādi": _two_names_adi("Hetu", "ārammaṇa", False),
    # three names joined by hyphens: «A, B và C» (1-02 «Aññamañña-nissayapaccayā» «Điều kiện A và điều kiện B»)
    "Hetu-ārammaṇa-adhipatipaccayā": f"{cap(TR.T1.cond_heading_name('Hetu'))}, "
                                     f"{TR.T1.cond_heading_name('ārammaṇa')} và {TR.T1.cond_heading_name('adhipati')}",
}


def group_vocab(extra=None):
    """4-02's slips, the pair notes of 3-01 and the group notes, then the chapter's own strings."""
    v = {"SLIPS": list(D.VOCAB["SLIPS"]), "INLINE_NOTES": {**P.PAIR_NOTES, **GROUP_NOTES},
         "HEADINGS": dict(GROUP_HEADINGS)}
    return TR.merge_vocab(v, extra or {})


# =================================================================================================================
# notes-rails-<N>.md for a chapter of the group
# =================================================================================================================
def multi_notes(E, name, title, vocab, extra=(), reused=()):
    T = E.T
    out = [f"# pi-7 rails {title}: dukatika members and new strings", "",
           f"Generated by build_rails_{name[:4]}_vi.py (do not edit by hand). Format: Pāli = tiếng Việt. Every frame is "
           "1-01's, every slot 1-02's (Triplet), the pair machinery 3-01's (Pair), the combined categories 4-02's "
           "(Dukatika, THE JOIN combined_vi); several pairs in one chapter: build_rails_4-03_vi.MultiDukatika. This "
           "file lists the chapter's pairs, combined categories and own strings."]

    def row(p, v):
        out.append(f"{p} = {v}")

    def h(t):
        out.extend(["", f"## {t}", ""])

    h("Combined categories (every member of the chapter)")
    for dp in E.dpairs:
        for td in dp.triplets:
            row(f"{dp.pali}duka-{td.pali} (heading)", D.combined_heading(dp.frag, td))
            for tm in td.members:
                row(f"{tm.pada} (heading)", D.pada_vi(tm))
                for sd in dp.sides:
                    row(f"{sd.forms['o']} {tm.citation()} dhammo", cap(E.cats([f"{sd.key}_{td.key}_{tm.key}"])))
    h("The vāra frames with a combined category (one example per pair)")
    for dp in E.dpairs:
        sa, sb = dp.sides
        td0 = dp.triplets[0]
        tm0 = td0.members[0]
        ta, tb = f"x{sa.key}_{td0.key}_{tm0.key}", f"x{sb.key}_{td0.key}_{tm0.key}"
        row(f"{cap(sa.forms['aṃ'])} {tm0.forms('aṃ')[0]} dhammaṃ paṭicca {sb.forms['o']} {tm0.forms('o')[0]} dhammo "
            "uppajjati hetupaccayā", E.flow(f"{cap(ta)}aṃ dhammaṃ paṭicca {tb}o dhammo uppajjati hetupaccayā"))
        row(f"{cap(sa.forms['o'])} {tm0.forms('o')[0]} dhammo {sb.forms['assa']} {tm0.forms('assa')[0]} dhammassa "
            "hetupaccayena paccayo.",
            T.tr_panha_line_sentence(f"{cap(ta)}o dhammo {tb}assa dhammassa hetupaccayena paccayo."))
    labels = {"NOTES": "note", "INLINE_NOTES": "note", "ACC_OBJ": "narrative object", "HEADINGS": "heading",
              "EXACT": "sentence", "CLAUSES": "clause", "PLEX": "noun phrase", "CLOSING": "closing"}
    h("New strings of the chapter")
    for key in ("NOTES", "INLINE_NOTES", "CLAUSES", "PLEX", "ACC_OBJ", "EXACT", "HEADINGS", "CLOSING"):
        for k, v in vocab.get(key, {}).items():
            if key == "INLINE_NOTES" and (k in D.DUKATIKA_NOTES or k in P.PAIR_NOTES):
                continue
            row(f"{k} ({labels[key]})", v[1] if key == "PLEX" else v)
    for sec, rows in extra:
        h(sec)
        for p_, v in rows:
            row(p_, v)
    h("Headings (every heading of the chapter)")
    seen = set()
    for ln in (x for x in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines() if x.startswith("#")):
        t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1]
        if t not in seen:
            seen.add(t)
            row(t.strip("*") + (" (italic)" if t.startswith("*") else ""), T.heading_vi(t).strip("*"))
    h("Pāli slips and spacing read as meant (the Pāli file is unchanged)")
    for a_, b_, note in vocab.get("SLIPS", []):
        row(f"/{a_}/ → {b_}", note)
    row("1-01 SLIPS, 1-02's negated-run expansion, 2-07's GROUP_SLIPS, 3-01's / 4-02's SLIPS",
        "applied unchanged where they occur")
    if reused:
        h("Reuse from pi-1 … pi-6 (asserted)")
        for p_, v, bk in reused:
            row(f"{p_} (pi-{bk})", v)
    out.append("")
    return "\n".join(out)


# =================================================================================================================
# Chapter 4-03-dukatika-sahetukaduka (the hetu cluster's pairs 2 … 6 with the kusala triplet)
# =================================================================================================================
NAME = "4-03-dukatika-sahetukaduka.md"
_PD = {pd.title: pd for pd in P.PAIRS}                         # 3-01's pairs (members and topics)


def _pd(title):
    return _PD[title]


def make_pairs():
    sah, hsa, hsh, hhs, nhs = (_pd(t) for t in ("Sahetukadukaṃ", "Hetusampayuttadukaṃ", "Hetusahetukadukaṃ",
                                                 "Hetuhetusampayuttadukaṃ", "Nahetusahetukadukaṃ"))
    return [
        DPair("Sahetuka", sah.topic, [side_a(sah.a, "sahetuk"), side_a(sah.b, "ahetuk")]),
        DPair("Hetusampayutta", hsa.topic, [side_a(hsa.a, "hetusampayutt"), side_a(hsa.b, "hetuvippayutt")]),
        DPair("Hetusahetuka", hsh.topic, [
            side_from(hsh.a, {"aṃ": "hetuñceva sahetukañca", "o": "hetu ceva sahetuko ca",
                              "assa": "hetussa ceva sahetukassa ca"}),
            side_from(hsh.b, {"aṃ": "sahetukañceva na ca hetuṃ", "o": "sahetuko ceva na ca hetu",
                              "assa": "sahetukassa ceva na ca hetussa"})]),
        DPair("Hetuhetusampayutta", hhs.topic, [
            side_from(hhs.a, {"aṃ": "hetuñceva hetusampayuttañca", "o": "hetu ceva hetusampayutto ca",
                              "assa": "hetussa ceva hetusampayuttassa ca"}),
            side_from(hhs.b, {"aṃ": "hetusampayuttañceva na ca hetuṃ", "o": "hetusampayutto ceva na ca hetu",
                              "assa": "hetusampayuttassa ceva na ca hetussa"})]),
        DPair("Nahetusahetuka", nhs.topic, [
            side_from(nhs.a, {"aṃ": "nahetuṃ sahetukaṃ", "o": "nahetu sahetuko", "assa": "nahetussa sahetukassa"}),
            side_from(nhs.b, {"aṃ": "nahetuṃ ahetukaṃ", "o": "nahetu ahetuko", "assa": "nahetussa ahetukassa"})]),
    ]


_T1 = TR.T1
KUS_AKUS = "Thuật ngữ thiện và bất thiện"                         # termbase Kusalākusalapadaṃ (heading)
VOCAB = {
    "NOTES": {
        "(Hetupaccayo natthi. Pañhāvārepi sabbattha ekaṃ, pañhāvārepi imesaṃ tiṇṇannaṃ hetupaccayo natthi.)":
            f"(Không có {_c('hetu')}. Trong {_PV} cũng ở mọi chỗ đều có một, trong {_PV}, ở ba mục này cũng không có "
            f"{_c('hetu')}.)",
    },
}
TITLES = {"1-2. Kusalākusalapadaṃ": f"1-2. {KUS_AKUS}", "Kusalākusalapadaṃ": KUS_AKUS,
          "1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"}
CLOSINGS = {"Hetugocchakaṃ niṭṭhitaṃ.": f"{P.gocchaka_title('gốc rễ')} đã hoàn tất."}     # termbase Hetugocchakaṃ
REUSED = [
    ("Hetugocchakaṃ", "Nhóm về gốc rễ", "1"),
]
NOTES_MD = RAILS_DIR / "notes-rails-4-03.md"
EXTRA = [
    ("Termbase notes (reported)", [
        ("Kusalākusalapadaṃ (heading)", f"«{KUS_AKUS}» (termbase)"),
        ("imesaṃ tiṇṇannaṃ (note)", "«ở ba mục này» (no termbase entry; «mục» as 4-02 «hai mục còn lại»)"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("(Sahajātavāropi … saṃsaṭṭhavāro sampayuttavāropi …) (^7-37-66)", "«pi» missing after saṃsaṭṭhavāro: the "
         "Vietnamese «cũng» covers the whole list, so the note reads as the others"),
        ("Adhipatipaccayā hetuyā nava (^7-37-74)", "in a Naadhipati block, the parallel blocks have «Naadhipatipaccayā»: "
         "translated as written («Do điều kiện chủ đạo, …»)"),
        ("Hetuyā ekaṃ, ārammaṇe ekaṃ (sabbattha ekaṃ), avigate ekaṃ. (^7-37-94, ^7-37-96)", "the note inside the count "
         "line kept in place"),
    ]),
]


def make_engine():
    E = MultiDukatika("4-03", make_pairs(), group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    check_titles(E)
    return E


def notes_md(E):
    return multi_notes(E, NAME, "4-03-dukatika-sahetukaduka", group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-03", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
