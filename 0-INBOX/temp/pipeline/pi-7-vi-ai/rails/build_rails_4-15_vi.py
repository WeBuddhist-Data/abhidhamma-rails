"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-15-tikaduka-hetuduka, the TIKADUKA SETTER (triplet member x pair
member, 4-15 … 4-21; the mirror of 4-02's dukatika).

Every later tikaduka chapter (4-16 … 4-21) imports this file (importlib: the name contains "-") and supplies only its
pairs:

    K = importlib … build_rails_4-15_vi.py
    E = K.Tikaduka("4-16", [K.TikadukaBlock("sappaccayadukaṃ", "những gì có điều kiện",
                                            [K.tside(a, "Sappaccayapadaṃ"), K.tside(b, "Appaccayapadaṃ")],
                                            K.triplets("kusala"))], vocab, name=NAME)
    K.check_titles(E)
    E.run(NAME, "adh-4-16", notes_path, lambda e: K.tikaduka_notes(e, NAME, title, vocab, extra, reused), reused)

The engine is 4-02's Dukatika (build_rails_4-02_vi, read-only), itself 3-01's Pair on 1-02's Triplet running every
body frame of 1-01. This file plugs the COMBINED categories in the tikaduka order into the same slots:

  * D.TRIPLETS (4-02)                 the 22 triplets, each member with its Vietnamese read from the finished triplet
                                      builder (byte-identical); triplets(*keys) picks some of them
  * TSide / tside(pm, pada)           a pair member as it stands AFTER the triplet word (hetuṃ / hetuñca / hetu /
                                      hetussa; sahetukaṃ …; the fused «hetuñceva sahetukañca», «sahetukañceva na ca
                                      hetuṃ», «nahetuṃ sahetukaṃ» …) built from the finished 3-01 member (its Vietnamese
                                      too); pada = its «…padaṃ» heading
  * tikaduka_vi(triplet_vi, pair_vi)  THE JOIN = 4-02's combined_vi in the tikaduka's Pāli order: «<triplet member>,
                                      <pair member>» («thiện, là gốc rễ»; «gắn liền với cảm giác dễ chịu, không phải là
                                      gốc rễ»)
  * tikaduka_member(tdef, tm, side)   one combined category (3-01's PM, a rewritten member): «kusalaṃ hetuṃ dhammaṃ»
                                      = «hiện tượng thiện, là gốc rễ»; «Kusalaṃ nahetuñca abyākataṃ nahetuñca dhammaṃ»
                                      = «hiện tượng thiện, không phải là gốc rễ và hiện tượng không xác định về mặt đạo
                                      đức, không phải là gốc rễ» (1-02's cats)
  * TikadukaBlock(pair_pali, topic, sides, triplets)
                                      one pair of the chapter with the triplets it is combined with
  * tikaduka_pali / tikaduka_heading / pada_vi
                                      «Kusalattika-hetudukaṃ» = «Bộ ba về thiện với bộ đôi về gốc rễ» (termbase
                                      Kusalattika, Hetuduka heading fragments joined with «với» as tikadukapaṭṭhānaṃ
                                      «theo bộ ba với bộ đôi»); «Hetupadaṃ» = «Thuật ngữ là gốc rễ» (termbase
                                      Nahetupadaṃ «thuật ngữ không phải là gốc rễ»); «Kusalattikahetudukaṃ niṭṭhitaṃ.» =
                                      «Bộ ba về thiện với bộ đôi về gốc rễ đã hoàn tất.»
  * TIKADUKA_NOTES / TIKADUKA_HEADINGS / tikaduka_vocab
                                      the notes and headings the tikaduka chapters share (on top of 4-02's
                                      DUKATIKA_NOTES)
  * Tikaduka(tag, blocks, vocab, name) the engine (a Dukatika subclass); tikaduka_notes(E, …) writes notes-rails-<N>.md
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_4-15_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-15_vi.py --show a b (debug: non-empty source lines a … b)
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


D = _load("build_rails_4-02_vi.py", "build_rails_4_02_vi__k")      # dukatika setter (read-only)
P = D.P                                                            # 3-01, pair-family setter (read-only)
TR = D.TR                                                          # 1-02, triplet-slot setter (read-only)
G7 = D.G7                                                          # 2-07, shared runs and notes (read-only)
ENDS = D.ENDS                                                      # aṃ, añca, o, assa


def triplets(*keys):
    """The 4-02 TripletDefs with these keys (all 22 when none is given), in the matrix order."""
    if not keys:
        return list(D.TRIPLETS)
    by = {t.key: t for t in D.TRIPLETS}
    return [by[k] for k in keys]


# =================================================================================================================
# The pair side (after the triplet word) and THE JOIN
# =================================================================================================================
class TSide:
    """A pair member as it stands after the triplet word: forms = {slot ending: [Pāli surfaces]} («añca» carries the
    «ca» of a slot list: «nahetuñca»); vi = the finished pair chapter's member; pada = its «…padaṃ» heading."""

    def __init__(self, key, vi, forms, pada):
        self.key, self.vi, self.forms, self.pada = key, vi, forms, pada


def tside(pm, pada):
    """A tikaduka side from a finished 3-01 member: a rewritten member (u-stem hetu / nahetu, the fused «ceva … ca»,
    «ceva na ca», «nahetu sahetuko» members) keeps its own surface forms; a regular a-stem member (sahetuk-, ahetuk-,
    hetusampayutt- …) takes the a-stem endings."""
    if pm.rewritten:
        forms = {e: list(pm.pforms[e]) for e in ENDS if e in pm.pforms}
    else:
        forms = {e: [pm.pali + e] for e in ENDS}
    return TSide(pm.key, pm.vi, forms, pada)


def tikaduka_vi(triplet_vi, pair_vi):
    """THE TIKADUKA JOIN: 4-02's combined_vi in the tikaduka's Pāli order, the triplet member first: «thiện, là gốc
    rễ», «gắn liền với cảm giác dễ chịu, không phải là gốc rễ»."""
    return D.combined_vi(triplet_vi, pair_vi)


def tikaduka_member(tdef, tm, side):
    """One combined category as 3-01's rewritten member (PM): every surface «<triplet word> <pair word>»; in a slot
    list the triplet word stays accusative and the pair word takes the «ca» («kusalaṃ nahetuñca»)."""
    key = f"{tdef.key}_{tm.key}_{side.key}"
    forms = {}
    for e in ENDS:
        te = "aṃ" if e == "añca" else e
        if e not in side.forms:
            continue
        forms[e] = [f"{t} {p}" for t in tm.forms(te) for p in side.forms[e]]
    mb = P.PM(key, "x" + key, tikaduka_vi(tm.vi, side.vi), forms)
    mb.side, mb.tdef, mb.tm = side, tdef, tm
    return mb


class TikadukaBlock:
    """One pair of a tikaduka chapter: pair_pali = its word in the combined heading («hetudukaṃ» in «Kusalattika-
    hetudukaṃ»); topic = its «bộ đôi về <topic>» (3-01's PairDef); sides = [TSide, TSide]; the triplets combined."""

    def __init__(self, pair_pali, topic, sides, trips):
        self.pair_pali, self.topic, self.sides, self.triplets = pair_pali, topic, sides, trips
        self.pair_frag = D.pair_fragment(topic)


def tikaduka_pali(tdef, pair_pali, hyphen=True):
    """«Kusalattika-hetudukaṃ» (heading) / «kusalattikahetudukaṃ» (inside a note or a closing)."""
    t = tdef.pali[:-1]                                          # kusalattikaṃ → kusalattika
    return cap(t + ("-" if hyphen else "") + pair_pali) if hyphen else t + pair_pali


def tikaduka_heading(tdef, pair_frag):
    """«Bộ ba về X với bộ đôi về Y» (termbase Kusalattika, Hetuduka fragments; tikadukapaṭṭhānaṃ «theo bộ ba với bộ
    đôi»)."""
    return D.title_join(cap(tdef.vi_title), pair_frag)


def pada_vi(side):
    """«Xpadaṃ» = «Thuật ngữ <pair member>» (termbase Nahetupadaṃ «thuật ngữ không phải là gốc rễ» …)."""
    return f"Thuật ngữ {side.vi}"


# =================================================================================================================
# Notes and headings every tikaduka chapter meets
# =================================================================================================================
_V = S.VARA
_CUT5 = f"{_V['Sahajātavāro']}{PE} {low(_V['Sampayuttavāro'])}"     # «Sahajātavārampi…pe… sampayuttavārampi»
_FIVE = D._FIVE
_PAT = D._PAT
_FIVE_LOC = (f"Trong {low(_V['Sahajātavāro'])}, {low(_V['Paccayavāro'])}, {low(_V['Nissayavāro'])}, "
             f"{low(_V['Saṃsaṭṭhavāro'])} và {low(_V['Sampayuttavāro'])}")
_KT_PV = "Cũng như mục hỏi đáp trong bộ ba về thiện, nên được trình bày chi tiết như vậy."   # termbase pañhāvāraṃ
_c = S.cname
TIKADUKA_NOTES = {
    "(Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ.)": f"({_KT_PV})",
    "(Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ)": f"({_KT_PV[:-1]})",
    "(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisaṃ "
    "vitthāretabbaṃ.)": f"({_FIVE} cũng nên được trình bày chi tiết giống như {_PAT}.)",
    "(Sahajātavārampi… sampayuttavārampi vitthāretabbaṃ.)":
        f"({_CUT5} cũng nên được trình bày chi tiết.)",
    "(Sahajātavārampi… sampayuttavārampi paṭiccavārasadisaṃ vitthāretabbaṃ.)":
        f"({_CUT5} cũng nên được trình bày chi tiết giống như {_PAT}.)",
    "(Sahajātavārampi… sampayuttavārampi paṭiccavārasadisaṃ.)": f"({_CUT5} cũng giống như {_PAT}.)",
    "(saṃkhittaṃ. Sahajātavārampi… sampayuttavārampi vitthāretabbaṃ)":
        f"(đã được tóm lược. {_CUT5} cũng nên được trình bày chi tiết)",
    "(saṃkhittaṃ. Sahajātavārampi… sampayuttavārampi vitthāretabbaṃ.)":
        f"(đã được tóm lược. {_CUT5} cũng nên được trình bày chi tiết.)",
    "(saṃkhittaṃ. Sahajātavārampi… sampayuttavārampi paṭiccavārasadisaṃ vitthāretabbaṃ)":
        f"(đã được tóm lược. {_CUT5} cũng nên được trình bày chi tiết giống như {_PAT})",
    "(Sahajātavārepi paccayavārepi nissayavārepi saṃsaṭṭhavārepi sampayuttavārepi sabbattha tīṇi.)":
        f"({_FIVE_LOC}, ở mọi chỗ cũng đều có ba.)",                     # (3-01 Sahajātavārepi «Trong … cũng»)
    "(Yathā sahajātavārampi… sampayuttavārampi evaṃ vitthāretabbaṃ.)":
        f"(Cũng như {low(_CUT5)}, nên được trình bày chi tiết như vậy.)",
    "(Aññamaññanissayapaccayā sahajātapaccayasadisā)":
        f"({cap(_c('aññamañña'))} và {_c('nissaya')} giống như {_c('sahajāta')})",   # (1-02 aññamaññampi nissayampi)
}
for _w in ("ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "satta"):     # a case count written as a word after
    TIKADUKA_NOTES[f"({_w})"] = f"(có {TR.T1.num_vi(_w)})"            # «hetupaccayā (ekaṃ)» (2-02 … 3-03 «(có ba)»)
SLIPS = [
    (r"\bvitthārebbaṃ\b", "vitthāretabbaṃ", "slip vitthārebbaṃ = vitthāretabbaṃ (^7-49-141)"),
    (r"…Pe…", PE, "…Pe… with a capital = …pe… (^7-49-144)"),
    (r"…pe\.…", PE, "«…pe. …» (a full stop inside the cut; 1-01 drops the space) = …pe… (^7-49-178)"),
    (r"\bnahetudhammo\b", "nahetu dhammo", "nahetudhammo written together = nahetu dhammo (^7-49-107)"),
]


def tikaduka_vocab():
    v = D.dukatika_vocab()
    v["SLIPS"] = list(v["SLIPS"]) + list(SLIPS)
    v["INLINE_NOTES"] = {**v["INLINE_NOTES"], **TIKADUKA_NOTES}
    return v


TB_PATICCADI = D.TB_PATICCADI                                     # termbase Paṭiccavārādi


# =================================================================================================================
# The engine
# =================================================================================================================
class Tikaduka(D.Dukatika):
    """Combined categories (triplet member x pair side) in 4-02's / 3-01's / 1-02's slots. blocks: [TikadukaBlock];
    titles: extra headings (a gocchaka title for its closing …)."""

    HEAD_RE = re.compile(r"(\d+-\d+\.? )(\w+ttika-\w+dukaṃ)")

    def __init__(self, tag, blocks, vocab, name=None, titles=None):
        self.blocks = blocks
        self.triplets = []
        for b in blocks:
            self.triplets += [t for t in b.triplets if t not in self.triplets]
        self.sides = [sd for b in blocks for sd in b.sides]
        cms = [tikaduka_member(td, tm, sd) for b in blocks for td in b.triplets for sd in b.sides
               for tm in td.members]
        tt = {"Paṭiccavārādi": cap(TB_PATICCADI)}
        for n in ("1-6.", "1-7."):
            tt[f"{n} Paṭiccavārādi"] = f"{n} {cap(TB_PATICCADI)}"
        tt.update(titles or {})
        closings = {}
        for b in blocks:
            for td in b.triplets:
                hv = tikaduka_heading(td, b.pair_frag)
                tt[tikaduka_pali(td, b.pair_pali)] = hv
                closings[f"{cap(tikaduka_pali(td, b.pair_pali, hyphen=False))} niṭṭhitaṃ."] = f"{hv} đã hoàn tất."
            for sd in b.sides:
                tt[sd.pada] = pada_vi(sd)
        if name:                                     # numbered combined headings («1-1. …», «11-1. …») as the file has
            for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
                if ln.startswith("#"):
                    t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1]
                    m = self.HEAD_RE.fullmatch(t)
                    if m and m.group(2) in tt:
                        tt[t] = m.group(1) + tt[m.group(2)]
        self.titles_k = tt
        base = G7.merge(tikaduka_vocab(), vocab)
        P.Pair.__init__(self, tag, [], base, extra_members=cms, titles=tt, closings=closings)
        self.combined = cms
        self._dukatika_install()
        self._tikaduka_install()

    def _tikaduka_install(self):
        T = self.T
        T.H_EXTRA.update({
            "Dhammānulome tikadukapaṭṭhānaṃ":
                f"{S.PATTHANA_TITLES['Tikadukapaṭṭhānaṃ']} trong {low(S.MODES['Dhammānulome'])}",  # termbase
        })
        T.H_EXTRA.update(TIKADUKA_HEADINGS(T))
        for k, v in self.vocab.get("HEADINGS", {}).items():
            T.H_EXTRA[k] = v
        # a count locative left without its number before a cut («…, vipāke ekaṃ, āhāre…pe… sampayutte tīṇi…»):
        # «…, trường hợp điều kiện dưỡng chất… trường hợp điều kiện gắn liền có ba…» (2-07's shared-number reading
        # needs the first locative before the cut to carry the number)
        bare = re.compile(r", (\w+)…\s*(?=\w)")
        orig_tc, orig_is = T.tr_count, T.is_count_sentence
        E = self

        def split(s):
            for m in bare.finditer(s):
                if T.is_loc(m.group(1)):
                    return s[:m.start()], m.group(1), s[m.end():]
            return None

        def tr_count(s):
            sp = split(s)
            if not sp:
                return orig_tc(s)
            a, x, b = sp
            E.fired["count locative without its number before a cut"] += 1
            return f"{orig_tc(a)}, {T.count_place(*T.loc_word(x))}{PE} {low(tr_count(b))}"

        def is_count_sentence(s):
            sp = split(s)
            if not sp:
                return orig_is(s)
            return orig_is(sp[0]) and is_count_sentence(sp[2])

        T.tr_count, T.is_count_sentence = tr_count, is_count_sentence

    PANHA_OFF = D.Dukatika.PANHA_OFF + ("1-7. Paṭiccavārādi",)
    # the tikaduka chapters often open a Pañhāvāra without its heading (a «*Hetu-ārammaṇapaccayā*» group right after
    # the vāra counts) and go back to the vāras without one (a «*Nahetupadapaccayacatukkaṃ*» group): the line itself
    # decides (a «… dhammassa Xpaccayena paccayo» sentence = Pañhāvāra; a «… paṭicca … uppajjati» sentence = vāra)
    PANHA_LINE = re.compile(r"\bdhamm(?:o|ā)\b.*?\bdhammassa\b.*?\w+paccayena paccayo")
    VARA_LINE = re.compile(r"\bdhammaṃ (?:paṭicca|sahajāto|paccayā|nissāya|saṃsaṭṭho|sampayutto)\b.*?\buppajja")

    def panha_state(self, ln, panha):
        st = super().panha_state(ln, panha)
        if ln.startswith("#"):
            return st
        if self.PANHA_LINE.search(ln):
            if not st:
                self.fired["Pañhāvāra line without its heading"] += 1
            return True
        if self.VARA_LINE.search(ln):
            if st:
                self.fired["vāra line after a Pañhāvāra without a heading"] += 1
            return False
        return st

    def check_extra(self, segs):
        super().check_extra(segs)
        probs = []
        words = sorted({w for sd in self.sides for fs in sd.forms.values() for f in fs for w in f.split()
                        if w not in ("ca", "ceva", "na")}, key=len, reverse=True)
        left = re.compile(r"(?<!\w)(?:" + "|".join(re.escape(w) for w in words) + r")(?!\w)", re.I)
        for k, ln in enumerate((x for s in segs for x in s), 1):
            body = re.sub(r" ?\[[^\]]*\]", "", re.sub(r"\^\S+$", "", ln))
            if left.search(body) or re.search(r"(?:ttika|dukaṃ|padaṃ)\b", body):
                probs.append(f"line {k}: Pāli word left: {body[:90]!r}")
        assert not probs, "\n".join(probs[:40])


def TIKADUKA_HEADINGS(T):
    """Headings the tikaduka chapters share (the frames are 1-01's heading names)."""
    h = T.cond_heading_name

    def run3(t):                                     # «Hetu-ārammaṇa-adhipatipaccayā»: 1-01's names_join of the names
        return cap(T.names_join([h(x) for x in t[:-len("paccayā")].split("-")]))

    return {
        **{t: run3(t) for t in ("Ārammaṇa-adhipati-anantarapaccayā", "Hetu-ārammaṇa-anantarapaccayā",
                                "Hetu-ārammaṇa-adhipatipaccayā")},
        # «Hetuārammaṇapaccayādi» (two names run together, then «ādi»): as 4-02's «Nahetu-naārammaṇapaccayādi»
        "Hetuārammaṇapaccayādi": f"{cap(h('Hetu'))}, {h('ārammaṇa')} và các điều kiện khác",
        "Hetu-ārammaṇapaccayādi": f"{cap(h('Hetu'))}, {h('ārammaṇa')} và các điều kiện khác",
        "Hetuārammaṇapaccayā": f"{cap(h('Hetu'))} và {h('ārammaṇa')}",       # (= 4-02 Hetu-ārammaṇapaccayā)
        "Nahetunaārammaṇapaccayādi": f"{cap(h('Nahetu'))}, {h('Naārammaṇa')} và các mục khác",   # (= 4-02)
        "Nahetu-naārammaṇapaccayādi": f"{cap(h('Nahetu'))}, {h('Naārammaṇa')} và các mục khác",
        # the dash written without its space after it: 1-01's «Paccanīyaṃ – nahetupaccayo» frame
        "Paccanīyaṃ –naadhipatipaccayo": T.heading_vi("Paccanīyaṃ – naadhipatipaccayo"),
        "Paccanīyaṃ –nahetupaccayo": T.heading_vi("Paccanīyaṃ – nahetupaccayo"),
        "Nahetupadapaccayacatukkaṃ": "Bộ bốn về điều kiện của thuật ngữ không phải là gốc rễ",   # Paccayacatukkaṃ
    }


def check_titles(E):
    """The triplet and pair fragments and the «…padaṃ» headings against the locked termbase (where it has them)."""
    tb = TERMBASE.read_text(encoding="utf-8")
    for b in E.blocks:
        for td in b.triplets:
            assert f": {td.vi_title}}}" in tb, f"triplet title {td.vi_title!r} not in the termbase"
        assert f": {b.pair_frag}}}" in tb, f"pair fragment {b.pair_frag!r} not in the termbase"
        for sd in b.sides:
            m = re.search(rf"^{re.escape(sd.pada)}: \{{[^}}]*\(heading\): ([^}}]*)\}}", tb, re.M)
            if m:
                assert low(m.group(1)) == low(pada_vi(sd)), f"pada {sd.pada}: termbase {m.group(1)!r}"


# =================================================================================================================
# notes-rails-<N>.md for a tikaduka chapter
# =================================================================================================================
def tikaduka_notes(E, name, title, vocab, extra=(), reused=(), setter=False):
    T = E.T
    out = [f"# pi-7 rails {title}: " + ("the tikaduka slots (setter for 4-15 … 4-21)" if setter else
                                         "tikaduka members and new strings"), "",
           f"Generated by build_rails_{name[:4]}_vi.py (do not edit by hand). Format: Pāli = tiếng Việt. Every frame is "
           "1-01's, every slot 1-02's (Triplet), the pair machinery 3-01's (Pair), the triplet members and the join "
           "4-02's (Dukatika); " +
           ("this file sets the combined categories in the tikaduka order (triplet member x pair member)." if setter
            else "this file lists the chapter's pairs and own strings.")]
    if setter:
        out += ["", "Later tikaduka chapters: `K = importlib (spec_from_file_location) of rails\\build_rails_4-15_vi.py`; "
                "`E = K.Tikaduka(tag, [K.TikadukaBlock(pair_pali, topic, [K.tside(pm_a, 'Apadaṃ'), K.tside(pm_b, "
                "'Bpadaṃ')], K.triplets('kusala', …))], vocab, name=NAME, titles={…})` (pair_pali «sappaccayadukaṃ» "
                "for «Kusalattika-sappaccayadukaṃ»; topic as the finished pair chapter's PairDef, «những gì có điều "
                "kiện»; pm = the finished pair chapter's member, so its Vietnamese is byte-identical); `K.check_titles(E)` "
                "before `E.run(NAME, 'adh-<N>', notes_path, lambda e: K.tikaduka_notes(e, NAME, title, vocab, extra, "
                "reused), reused)`. Exposed: triplets, TSide, tside, tikaduka_vi (THE JOIN = D.combined_vi), "
                "tikaduka_member, TikadukaBlock, tikaduka_pali, tikaduka_heading, pada_vi, TIKADUKA_NOTES, "
                "TIKADUKA_HEADINGS, SLIPS, tikaduka_vocab, Tikaduka, check_titles, tikaduka_notes."]

    def row(p, v):
        out.append(f"{p} = {v}")

    def h(t):
        out.extend(["", f"## {t}", ""])

    if setter:
        h("The tikaduka pattern (THE JOIN, tikaduka_vi = 4-02's combined_vi)")
        row("combined category «<triplet word> <pair word> dhammaṃ / dhammo / dhammassa»",
            "«hiện tượng <triplet member>, <pair member>» (the Pāli order, «, » between the two predicates: 4-02's "
            "join in the tikaduka order)")
        row("the members", "byte-identical to the finished chapters: the triplet member read from the triplet builder "
            "(4-02's TRIPLETS), the pair member from 3-01 (P.HETU, P.NAHETU, P.SAHETUKA … P.NA)")
        row("Xttika-Ydukaṃ (combined heading)", "«Bộ ba về <triplet topic> với bộ đôi về <pair topic>» (termbase "
            "heading fragments; «với» as tikadukapaṭṭhānaṃ «theo bộ ba với bộ đôi»)")
        row("XttikaYdukaṃ niṭṭhitaṃ.", "«Bộ ba về … với bộ đôi về … đã hoàn tất.»")
        row("Ypadaṃ (a pair member's part)", "«Thuật ngữ <pair member>» (termbase Nahetupadaṃ …)")
        row("1-6. / 1-7. Paṭiccavārādi", E.titles_k["1-7. Paṭiccavārādi"].replace("1-7.", "1-6. / 1-7."))
    h("Combined categories (every member of the chapter)")
    for b in E.blocks:
        for sd in b.sides:
            row(f"{sd.pada} (heading)", pada_vi(sd))
        for td in b.triplets:
            row(f"{tikaduka_pali(td, b.pair_pali)} (heading)", tikaduka_heading(td, b.pair_frag))
            for tm in td.members:
                for sd in b.sides:
                    p = f"{tm.forms('o')[0]} {sd.forms['o'][0]}"
                    p += "" if p.endswith("dhammo") else " dhammo"
                    row(p, cap(E.cats([f"{td.key}_{tm.key}_{sd.key}"])))
    h("The vāra frames with a combined category (examples)")
    b0 = E.blocks[0]
    td0, (sa, sb) = b0.triplets[0], b0.sides
    tm0 = td0.members[0]
    ta, tb = f"x{td0.key}_{tm0.key}_{sa.key}", f"x{td0.key}_{tm0.key}_{sb.key}"
    pa = f"{tm0.forms('aṃ')[0]} {sa.forms['aṃ'][0]}"
    pb = f"{tm0.forms('o')[0]} {sb.forms['o'][0]}"
    for verb in T.VARA_LEAD:
        p = f"{cap(ta)}aṃ dhammaṃ {verb} {tb}o dhammo uppajjati hetupaccayā"
        row(f"{cap(pa)} dhammaṃ {verb} {pb} dhammo uppajjati hetupaccayā", E.flow(p))
    if "añca" in sb.forms:
        tc = f"x{td0.key}_{td0.members[-1].key}_{sb.key}"
        p = f"{cap(tb)}añca {tc}añca dhammaṃ paṭicca {tc}o dhammo uppajjati hetupaccayā"
        row(f"{cap(tm0.forms('aṃ')[0])} {sb.forms['añca'][0]} {td0.members[-1].forms('aṃ')[0]} "
            f"{sb.forms['añca'][0]} dhammaṃ paṭicca {td0.members[-1].forms('o')[0]} {sb.forms['o'][0]} dhammo "
            "uppajjati hetupaccayā", E.flow(p))
    row(f"{cap(tm0.forms('o')[0])} {sa.forms['o'][0]} dhammo {tm0.forms('assa')[0]} {sb.forms['assa'][0]} dhammassa "
        "hetupaccayena paccayo.",
        T.tr_panha_line_sentence(f"{cap(ta)}o dhammo {tb}assa dhammassa hetupaccayena paccayo."))
    if setter:
        h("Shared notes (TIKADUKA_NOTES, on top of 4-02's DUKATIKA_NOTES)")
        for k, v in TIKADUKA_NOTES.items():
            row(k, v)
        h("Shared headings (TIKADUKA_HEADINGS)")
        for k, v in TIKADUKA_HEADINGS(T).items():
            row(k, v)
    labels = {"NOTES": "note", "INLINE_NOTES": "note", "ACC_OBJ": "narrative object", "HEADINGS": "heading",
              "EXACT": "sentence", "CLAUSES": "clause", "PLEX": "noun phrase"}
    h("New strings of the chapter")
    for key in ("NOTES", "INLINE_NOTES", "CLAUSES", "PLEX", "ACC_OBJ", "EXACT", "HEADINGS"):
        for k, v in vocab.get(key, {}).items():
            if key == "INLINE_NOTES" and (k in D.DUKATIKA_NOTES or k in TIKADUKA_NOTES):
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
    if setter:
        for a_, b_, note in SLIPS:
            row(f"/{a_}/ → {b_}", note)
    row("1-01 SLIPS, 1-02's negated-run expansion, 2-07's GROUP_SLIPS, 3-01's and 4-02's SLIPS",
        "applied unchanged where they occur")
    if reused:
        h("Reuse from pi-1 … pi-6 and the finished chapters (asserted)")
        for p_, v, bk in reused:
            row(f"{p_} ({bk if not bk.isdigit() else 'pi-' + bk})", v)
    out.append("")
    return "\n".join(out)


# =================================================================================================================
# Chapter 4-15-tikaduka-hetuduka
# =================================================================================================================
NAME = "4-15-tikaduka-hetuduka.md"
HETU_SIDE = tside(P.HETU, "Hetupadaṃ")                                  # «là gốc rễ» (3-01)
NAHETU_SIDE = tside(P.NAHETU, "Nahetupadaṃ")                            # «không phải là gốc rễ» (3-01)
BLOCKS = [
    TikadukaBlock("hetudukaṃ", "gốc rễ", [HETU_SIDE, NAHETU_SIDE], triplets()),
    TikadukaBlock("sahetukadukaṃ", "những gì có gốc rễ",
                  [tside(P.SAHETUKA, "Sahetukapadaṃ"), tside(P.AHETUKA, "Ahetukapadaṃ")], triplets("kusala")),
    TikadukaBlock("hetusampayuttadukaṃ", "những gì gắn liền với gốc rễ",
                  [tside(P.HSAMP, "Hetusampayuttapadaṃ"), tside(P.HVIPP, "Hetuvippayuttapadaṃ")], triplets("kusala")),
    TikadukaBlock("hetusahetukadukaṃ", "những gì vừa là gốc rễ vừa có gốc rễ",
                  [tside(P.HS, "Hetusahetukapadaṃ"), tside(P.SN, "Sahetukanahetupadaṃ")], triplets("kusala")),
    TikadukaBlock("hetuhetusampayuttadukaṃ", "những gì vừa là gốc rễ vừa gắn liền với gốc rễ",
                  [tside(P.HH, "Hetuhetusampayuttapadaṃ"), tside(P.HN, "Hetusampayuttanahetupadaṃ")],
                  triplets("kusala")),
    TikadukaBlock("nahetusahetukadukaṃ", "những gì không phải là gốc rễ nhưng có gốc rễ",
                  [tside(P.NS, "Nahetusahetukapadaṃ"), tside(P.NA, "Nahetuahetukapadaṃ")], triplets("kusala")),
]
_SANK = next(t for t in D.TRIPLETS if t.key == "sankilittha")
_UPP = {m.key: m.vi for m in next(t for t in D.TRIPLETS if t.key == "uppanna").members}
_HETU_PL = "các gốc rễ"                                                 # 3-01 hetū (noun)
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"\bMaggādhipati nahetuṃ dhammaṃ paṭicca", "Maggādhipatiṃ nahetuṃ dhammaṃ paṭicca",
         "slip Maggādhipati = Maggādhipatiṃ before an accusative category (^7-49-196)"),
        (r"paṭicca maggādhipatiṃ nahetu dhammo", "paṭicca maggādhipati nahetu dhammo",
         "slip maggādhipatiṃ = maggādhipati before a nominative category (^7-49-197)"),
    ],
    "PLEX": {   # the explanations of 17-1 (a triplet member on the plain noun hetū, 1-02's «noun + member» order)
        "uppannā hetū": ("N", f"{_HETU_PL} {_UPP['uppanna']}"),
        "anuppannā hetū": ("N", f"{_HETU_PL} {_UPP['anuppanna']}"),
        "uppādī hetū": ("N", f"{_HETU_PL} {_UPP['uppadi']}"),
        "sampayuttakānaṃ hetūnaṃ": ("D", f"{_HETU_PL} gắn liền"),          # (3-01 sampayuttakānaṃ khandhānaṃ)
    },
    "INLINE_NOTES": {
        "(Yathā saṃkiliṭṭhattikahetudukaṃ, evaṃ vitthāretabbaṃ.)":
            f"(Cũng như {low(tikaduka_heading(_SANK, BLOCKS[0].pair_frag))}, nên được trình bày chi tiết như vậy.)",
    },
    "NOTES": {},
    "EXACT": {"Nahetupadaṃ.": f"{pada_vi(NAHETU_SIDE)}."},             # a part title written as a body line (^7-49-84)
}
REUSED = list(P.REUSED)                       # the 3-01 pair members and Hetugocchakaṃ (pi-1), re-asserted
NOTES_MD = RAILS_DIR / "notes-rails-4-15.md"
EXTRA = [
    ("Termbase notes (reported)", [
        ("nahetu (pair member, positive basis)", "«không phải là gốc rễ» (3-01, APPROVED §6; termbase «không phải "
         "loại gốc rễ» is the paccanīya form): adherence misses, decision-level"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
        ("Hetupadaṃ / Ahetukapadaṃ", "«Thuật ngữ là gốc rễ» / «Thuật ngữ không có gốc rễ» (no termbase entry; pada_vi "
         "with the 3-01 member, as termbase Nahetupadaṃ «thuật ngữ không phải là gốc rễ»)"),
        ("Nahetupadapaccayacatukkaṃ (heading)", "«Bộ bốn về điều kiện của thuật ngữ không phải là gốc rễ» (no termbase "
         "entry; termbase Paccayacatukkaṃ «bộ bốn về điều kiện», Nahetupadaṃ «thuật ngữ không phải là gốc rễ»)"),
        ("nabhāvanāya / pahātabbahetukaṃ (adherence misses)", "inside the 2-03 / 2-04 «neva …» triplet members, "
         "byte-identical with those chapters (APPROVED §6 «không phải loại …» is the paccanīya form)"),
        ("(ekaṃ) … (satta) after «hetupaccayā» (^7-49-85 … ^7-49-91)", "case counts written as words = «(có một)» … "
         "«(có bảy)», as 2-02 … 3-03 «(tīṇi)» «(có ba)» (identical Pāli)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("11-1. Parittattika-hetudukaṃ (^7-4-3-1-54-0)", "numbered 11-1 like the Sekkhattika heading before it "
         "(12-1 expected): kept"),
        ("Nahetupadaṃ. (^7-49-84)", "a part title written as a body line at the end of a segment: «Thuật ngữ không phải "
         "là gốc rễ.»"),
        ("Pañhāvāra lines without a «Pañhāvāro» heading (^7-49-27, ^7-49-28 …)", "the line itself sets the Pañhāvāra "
         "frame (Tikaduka.panha_state)"),
        ("…, vipāke ekaṃ, āhāre…pe… sampayutte tīṇi… (^7-49-282)", "a count locative without its number before a cut: "
         "«trường hợp điều kiện dưỡng chất… trường hợp điều kiện gắn liền có ba»"),
        ("Abyākato hetu dhammo … anantarapaccayena paccayo (1) (^7-49-9)", "no full stop before the case count: kept"),
        ("Hetuyā tīṇi, ārammaṇe tīṇi…pe… avigate tīṇi. (^7-49-276)", "no «(saṃkhittaṃ)» there, unlike its neighbours: "
         "kept"),
    ]),
]


def make_engine():
    E = Tikaduka("4-15", BLOCKS, VOCAB, name=NAME, titles={"Hetugocchakaṃ": P.gocchaka_title("gốc rễ")})
    check_titles(E)
    return E


def notes_md(E):
    return tikaduka_notes(E, NAME, "4-15-tikaduka-hetuduka", VOCAB, EXTRA, REUSED, setter=True)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-15", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
