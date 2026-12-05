"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-03-paccaniya-tika, the NEGATED-CATEGORY SETTER of the paccanīya
chapters (dhammapaccanīya: «Nakusalaṃ dhammaṃ paṭicca nakusalo dhammo …»; 5-04 … 5-08 and 5-09 … 5-20 import it).

Later paccanīya chapters import this file (importlib: the name contains "-") and supply only their own members:

    N3 = importlib … build_rails_5-03_vi.py
    E = N3.Paccaniya("5-04", members, vocab, name=NAME, titles={…})
    E.run(NAME, "adh-5-04", notes_path, lambda e: N3.paccaniya_notes(e, NAME, title, vocab, extra, reused), reused)

The engine is 4-15's Tikaduka (build_rails_4-15_vi, read-only), itself 4-02's Dukatika on 3-01's Pair on 1-02's Triplet
running every body frame of 1-01. This file sets the NEGATED categories (user decision, rails-coordinator-rules.md
«Termbase»: «không phải loại X», the X the positive member exactly as the finished chapters render it):

  * NEG / neg_vi(pos_vi)             THE NEGATION, set once: «không phải loại» + the positive member; a leading copula
                                     «là» of the member is dropped («là quả của nghiệp» → «không phải loại quả của
                                     nghiệp», «là gốc rễ» → «không phải loại gốc rễ», as the termbase navipākañca,
                                     Nahetuṃ, naāsavo, noparāmāso, Nasāsavañca); every other head stays as it is
                                     («có …», «gắn liền với …», «không …», «không phải là …», «do …», «thuộc …», «vừa
                                     … vừa …», «cần dứt bỏ …», «ở …», «thấy được …», «lấy … làm …»)
  * neg_join(*vis)                   a negated combined category (two negated members after one noun): 4-02's join
                                     «, » between the two negations («không phải loại gốc rễ, không phải loại thiện»)
  * neg_forms(forms) / neg_pm(key, forms, pos_vi)
                                     the Pāli negation «na» + the positive surface per slot ending (nakusalaṃ,
                                     nanahetuṃ, nanoāsavo, nabahiddhā …) and the rewritten member (3-01's PM)
  * neg_tmember(td, tm) / NEG_TRIPLETS / NEG_BY_KEY
                                     the 66 negated triplet members (4-02's TRIPLETS: each positive member read from
                                     its finished triplet builder, byte-identical)
  * triplet_title(text)              «Kusalattikaṃ», «Dassanattikaṃ», «Dassanahetuttikaṃ», «Micchattattikaṃ»,
                                     «Sanidassanattikaṃ» … = «Bộ ba về …» (4-02's titles; 5-01's HEAD_SHORT)
  * PACCANIYA_TITLES                 «Dhammapaccanīye tikapaṭṭhānaṃ» (and duka-, dukatika-, tikaduka-, tikatika-,
                                     dukaduka-) = «Các quan hệ điều kiện theo … trong chiều nghịch theo hiện tượng»
  * PACCANIYA_NOTES / NUMBERS / paccaniya_vocab
                                     the notes and the count words (ekūnatiṃsa … chattiṃsa) the paccanīya chapters share
  * Paccaniya(tag, members, vocab, name, titles)
                                     the engine (a Tikaduka subclass); paccaniya_notes(E, …) writes notes-rails-<N>.md
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_5-03_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-03_vi.py --show a b (debug: non-empty source lines a … b)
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


K = _load("build_rails_4-15_vi.py", "build_rails_4_15_vi__n3")       # tikaduka setter (read-only)
D = K.D                                                            # 4-02, dukatika setter (read-only)
P = K.P                                                            # 3-01, pair-family setter (read-only)
TR = K.TR                                                          # 1-02, triplet-slot setter (read-only)
G7 = K.G7                                                          # 2-07 (read-only)
T5 = _load("build_rails_5-01_vi.py", "build_rails_5_01_vi__n3")      # tikatika setter (read-only): HEAD_SHORT
D5 = _load("build_rails_5-02_vi.py", "build_rails_5_02_vi__n3")      # dukaduka setter (read-only): DUKADUKA_NOTES
ENDS = K.ENDS                                                      # aṃ, añca, o, assa
TRIPLETS = D.TRIPLETS
BY_KEY = {t.key: t for t in TRIPLETS}


# =================================================================================================================
# THE NEGATION
# =================================================================================================================
NEG = "không phải loại"                     # termbase: the negated categories of the paccanīya chapters


def neg_vi(pos_vi):
    """THE NEGATION: «không phải loại» + the positive member as the finished chapter renders it; a leading copula «là»
    is dropped (no «không phải loại là …»): «là quả của nghiệp» → «không phải loại quả của nghiệp» (termbase
    navipākañca), «là gốc rễ» → «không phải loại gốc rễ» (Nahetuṃ), «là ô nhiễm» → «không phải loại ô nhiễm»
    (naāsavo), «là đối tượng của ô nhiễm» → «không phải loại đối tượng của ô nhiễm» (Nasāsavañca); every other head is
    kept: «thiện» → «không phải loại thiện», «gắn liền với cảm giác dễ chịu» → «không phải loại gắn liền với cảm giác
    dễ chịu», «có hạnh phúc đi kèm» → «không phải loại có hạnh phúc đi kèm», «không phải là ô nhiễm» → «không phải
    loại không phải là ô nhiễm» (nanoāsavo), «không có xung đột» → «không phải loại không có xung đột» (naaraṇo)."""
    v = pos_vi[3:] if pos_vi.startswith("là ") else pos_vi
    assert not v.startswith(NEG + " " + "là"), v
    return f"{NEG} {v}"


def neg_join(*vis):
    """Two (or more) negated members after one noun: 4-02's join «, » in the Pāli order, each member negated:
    neg_join(«là gốc rễ», «thiện») = «không phải loại gốc rễ, không phải loại thiện»."""
    out = neg_vi(vis[0])
    for v in vis[1:]:
        out = D.combined_vi(out, neg_vi(v))
    return out


def neg_word(w):
    """The Pāli negation of a positive surface: «na» + the word (its first letter in lower case)."""
    return "na" + low(w)


def neg_forms(forms):
    """{slot ending: [positive surfaces]} → {slot ending: [negated surfaces]} (a multi-word member is negated on its
    first word: «nasukhāya vedanāya sampayuttaṃ», «nadassanena pahātabbaṃ», «nanevadassanena nabhāvanāya …»)."""
    return {e: [neg_word(f) for f in fs] for e, fs in forms.items()}


def neg_pm(key, forms, pos_vi, slot_only=False, prefixes=("na",), extra=None):
    """A negated member as 3-01's rewritten member (PM): its token «xna<key>», its negated surfaces (each prefix +
    the positive surface; extra = {ending: [surfaces]} written otherwise in the Pāli), «không phải loại …» (neg_vi).
    slot_only: rewritten only in a category slot (a pair chapter: outside a slot the same Pāli word is the positive
    member, APPROVED §6 «by slot»)."""
    k = f"na{key}"
    nf = {e: [p + low(f) for p in prefixes for f in fs] + list((extra or {}).get(e, [])) for e, fs in forms.items()}
    for e, fs in (extra or {}).items():
        nf.setdefault(e, list(fs))
    mb = P.PM(k, "x" + k, neg_vi(pos_vi), nf, slot_only=slot_only)
    mb.pos_vi = pos_vi
    return mb


SLOT_ENDS = ("aṃ", "añca", "o", "assa")


def pos_forms(pm):
    """A positive pair member's Pāli surfaces per slot ending (3-01's PM: a rewritten member's own forms, an
    indeclinable «upādā» for every case, a regular a-stem member's stem + the ending; 5-02's pm_forms)."""
    out = {}
    for e in SLOT_ENDS:
        fs = D5.pm_forms(pm, e)
        if fs:
            out[e] = list(dict.fromkeys(fs))
    return out


def neg_pair_member(key, pm, prefixes=("na",), extra=None):
    """A negated pair member of the paccanīya duka chapters: «na» (and any other prefix the Pāli writes, «no» for
    the cluster nouns: Noāsavaṃ) + every positive surface of the finished pair chapter's member; the Vietnamese
    neg_vi(pm.vi): «nasahetukaṃ» = «không phải loại có gốc rễ», «nanoāsavo» = «không phải loại không phải là ô
    nhiễm»; rewritten only in a slot."""
    mb = neg_pm(key, pos_forms(pm), pm.vi, slot_only=True, prefixes=prefixes, extra=extra)
    mb.pos = pm
    return mb


def _ceva(acc):
    assert acc.endswith("ṃ"), acc
    return acc[:-1] + "ñceva"


def neg_ceva_ca(key, a, b):
    """«naX ceva naY ca» (two negated members fused, as written: «nahetu ceva naahetuko ca», «naāsavo ceva naanāsavo
    ca»): «vừa <a> vừa <b>» (3-01's positive frame «vừa là X vừa có Y», each part negated): «vừa không phải loại gốc
    rễ vừa không phải loại không có gốc rễ»."""
    f = {"aṃ": [f"{_ceva(x)} {y}" for x in a.pforms["aṃ"] for y in b.pforms["añca"]],
         "o": [f"{x} ceva {y} ca" for x in a.pforms["o"] for y in b.pforms["o"]],
         "assa": [f"{x} ceva {y} ca" for x in a.pforms.get("assa", []) for y in b.pforms.get("assa", [])]}
    f["añca"] = list(f["aṃ"])
    mb = P.PM(f"na{key}", f"xna{key}", f"vừa {a.vi} vừa {b.vi}", {e: v for e, v in f.items() if v}, slot_only=True)
    mb.pos_vi = f"vừa … vừa …: {a.pos_vi} / {b.pos_vi}"
    return mb


def neg_ceva_noca(key, y, x_pos, x_no_vi, noca="nano ca"):
    """«naY ceva nano ca X» (the positive «Y ceva no ca X» with each part negated, as written: «naanāsavo ceva nano ca
    āsavo»): «vừa <y> vừa <neg_vi of 'không phải là X'>» (user decision D9, 2026-12-02: the frame of neg_ceva_ca for
    every negated member; the positive pair keeps 3-03's «là đối tượng của ô nhiễm nhưng không phải là ô nhiễm»): «vừa
    không phải loại không phải là đối tượng của ô nhiễm vừa không phải loại không phải là ô nhiễm»."""
    xf = pos_forms(x_pos)                     # noca: «nano ca» (āsava …), «nana ca» (hetu, 5-05 «nana ca hetu»)
    f = {"aṃ": [f"{_ceva(v)} {noca} {x}" for v in y.pforms["aṃ"] for x in xf["aṃ"] + xf["o"]],
         "añca": [f"{_ceva(v)} {noca} {x}" for v in y.pforms["aṃ"] for x in xf["añca"]],
         "o": [f"{v} ceva {noca} {x}" for v in y.pforms["o"] for x in xf["o"]],
         "assa": [f"{v} ceva {noca} {x}" for v in y.pforms.get("assa", []) for x in xf.get("assa", [])]}
    mb = P.PM(f"na{key}", f"xna{key}", f"vừa {y.vi} vừa {neg_vi(x_no_vi)}", {e: v for e, v in f.items() if v},
              slot_only=True)
    mb.pos_vi = f"vừa … vừa …: {y.pos_vi} / {x_no_vi}"
    return mb


def neg_combo(key, first, b, extra=None):
    """«<positive first word> naY» (the paccanīya negates the second word only: «āsavavippayutto nasāsavo», «nahetu
    nasahetuko»): 4-02's join «<first>, <negated second>»: «không gắn liền với ô nhiễm, không phải loại đối tượng của
    ô nhiễm»; first = the finished pair chapter's member (its first word: pos_forms of an a-stem / u-stem member)."""
    ff = pos_forms(first)
    f = {"aṃ": [f"{x} {y}" for x in ff["aṃ"] for y in b.pforms["aṃ"]],
         "añca": [f"{x} {y}" for x in ff["aṃ"] for y in b.pforms["añca"]],
         "o": [f"{x} {y}" for x in ff["o"] for y in b.pforms["o"]],
         "assa": [f"{x} {y}" for x in ff.get("assa", []) for y in b.pforms.get("assa", [])]}
    for e, fs in (extra or {}).items():
        f[e] = f.get(e, []) + list(fs)
    mb = P.PM(f"na{key}", f"xna{key}", D.combined_vi(first.vi, b.vi), {e: v for e, v in f.items() if v},
              slot_only=True)
    mb.pos_vi = f"{first.vi} + {b.pos_vi}"
    return mb


def neg_tmember(td, tm):
    """One negated triplet member: the positive TMember of 4-02's TRIPLETS (its Vietnamese read from the finished
    triplet builder) negated: «nakusalaṃ / nakusalañca / nakusalo / nakusalassa» = «không phải loại thiện»."""
    mb = neg_pm(f"{td.key}_{tm.key}", {e: list(tm.forms(e)) for e in ENDS}, tm.vi)
    mb.td, mb.tm = td, tm
    return mb


def neg_both(a, b, key=None):
    """A combined negated category of the combined paccanīya chapters (5-05 dukatika, 5-06 tikaduka, 5-07 tikatika,
    5-08 dukaduka): two members (each negated, or a positive member written so in the Pāli) after one noun, in the
    Pāli order; a slot list puts its «ca» on the second word («Nahetuṃ nakusalañca nanahetuṃ nakusalañca»). The
    Vietnamese: 4-02's join «<a>, <b>» (= neg_join of the positive members): «không phải loại gốc rễ, không phải loại
    thiện»."""
    f = {e: [f"{x} {y}" for x in a.pforms.get("aṃ" if e == "añca" else e, []) for y in b.pforms.get(e, [])]
         for e in SLOT_ENDS}
    k = key or f"{a.key}__{b.key}"
    # rewritten everywhere (no positive member has a two-word surface of this shape), so that a member ending on
    # «dhamma» («nahetuṃ navipākadhammadhammaṃ paṭicca …», no separate «dhammaṃ») is still placed (as 5-03)
    mb = P.PM(k, "x" + k, D.combined_vi(a.vi, b.vi), {e: list(dict.fromkeys(v)) for e, v in f.items() if v},
              slot_only=False)
    mb.pos_vi = f"{getattr(a, 'pos_vi', a.vi)} + {getattr(b, 'pos_vi', b.vi)}"
    mb.parts = (a, b)
    return mb


def as_pm(tm, key):
    """A positive triplet member (4-02's TMember) as a PM with its surfaces (for a positive word inside a negated
    combination, as written: «naanāsavaṃ kusalaṃ»)."""
    mb = P.PM(key, "x" + key, tm.vi, {e: list(tm.forms(e)) for e in ENDS}, slot_only=True)
    mb.pos_vi = tm.vi
    return mb


NEG_TRIPLETS = {td.key: [neg_tmember(td, tm) for tm in td.members] for td in TRIPLETS}
NEG_BY_KEY = {mb.key: mb for ms in NEG_TRIPLETS.values() for mb in ms}


def triplet_title(text):
    """«Kusalattikaṃ», «Vedanāttikaṃ», «Dassanattikaṃ», «Dassanahetuttikaṃ», «Micchattattikaṃ», «Sanidassanattikaṃ»
    … (a triplet heading as the paccanīya chapters write it) → «Bộ ba về …» (4-02's TRIPLETS titles = the finished
    triplet chapters' headings); None when the text is not one."""
    m = re.fullmatch(r"(\w+?)ttikaṃ", text)
    if not m or low(m.group(1)) not in T5.HEAD_SHORT:
        return None
    return cap(BY_KEY[T5.HEAD_SHORT[low(m.group(1))]].vi_title)


_MODE = "chiều nghịch theo hiện tượng"            # termbase Dhammapaccanīye
PACCANIYA_TITLES = {f"Dhammapaccanīye {low(k)}": f"{v} trong {_MODE}" for k, v in S.PATTHANA_TITLES.items()}


# =================================================================================================================
# Count words and notes the paccanīya chapters share
# =================================================================================================================
NUMBERS = {   # count words above 24 (S.PALI_NUM stops at catuvīsati): pi-2 rails «ba mươi», «ba mươi sáu»
    "catuvīsa": (24, "hai mươi bốn"), "ekūnatiṃsa": (29, "hai mươi chín"), "tiṃsa": (30, "ba mươi"),
    "catuttiṃsa": (34, "ba mươi bốn"), "pañcatiṃsa": (35, "ba mươi lăm"), "chattiṃsa": (36, "ba mươi sáu"),
    "ekavīsa": (21, "hai mươi mốt"), "pañcavīsa": (25, "hai mươi lăm"),        # (5-06; S.VI_NUM 21, 25)
    "ekūnapaññāsa": (49, "bốn mươi chín"), "aṭṭhacattālīsa": (48, "bốn mươi tám"),   # (5-07; termbase)
}


def install_numbers():
    """The count words into the sample's tables (in memory only; the sample file is not touched)."""
    for w, (n, vi) in NUMBERS.items():
        assert S.VI_NUM.get(n, vi) == vi, (w, n)
        S.VI_NUM[n] = vi
        S.PALI_NUM.setdefault(w, n)


install_numbers()

_V = S.VARA
_SIXV = (f"{_V['Sahajātavāro']}, {low(_V['Paccayavāro'])}, {low(_V['Nissayavāro'])}, {low(_V['Saṃsaṭṭhavāro'])}, "
         f"{low(_V['Sampayuttavāro'])} và {low(_V['Pañhāvāro'])}")
PACCANIYA_NOTES = {
    # 5-02's note (the five vāras like the Paṭiccavāra)
    "(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisaṃ.)":
        D5.DUKADUKA_NOTES["(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi "
                          "paṭiccavārasadisaṃ.)"],
    # «(Yathā kusalattike … gaṇitaṃ evaṃ gaṇetabbaṃ.)» with the six vāras: 4-02's _KT frame («Cũng như … của mục hỏi
    # đáp đã được đếm trong bộ ba về thiện, nên đếm như vậy.»), the vāras named as 1-01 / 4-02 name them
    "(Yathā kusalattike sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi "
    "pañhāvārampi gaṇitaṃ evaṃ gaṇetabbaṃ.)":
        f"(Cũng như {low(_SIXV)} đã được đếm trong bộ ba về thiện, nên đếm như vậy.)",
    "(sabbattha vitthāro)": "(ở mọi chỗ đều được trình bày chi tiết)",           # (5-01 «(Sabbattha vitthāro)»)
}


SHARED_NOTES = {**T5.TIKATIKA_NOTES, **D5.DUKADUKA_NOTES}     # 5-01's and 5-02's notes (their slips are not taken)


def paccaniya_vocab():
    return {"SLIPS": [], "INLINE_NOTES": {**SHARED_NOTES, **PACCANIYA_NOTES}, "NOTES": {}}


# =================================================================================================================
# The engine
# =================================================================================================================
class Paccaniya(K.Tikaduka):
    """Negated categories (neg_pm members) in 4-15's / 4-02's / 3-01's / 1-02's slots. members: [PM] (neg_tmember,
    neg_pm …); titles: extra headings («Kusalattikaṃ» …; PACCANIYA_TITLES and «1-6. / 1-7. Paṭiccavārādi» are added)."""

    def __init__(self, tag, members, vocab, name=None, titles=None, triplets=TRIPLETS, positives=(), bare=None):
        self.bare = dict(bare or {})
        self.blocks = []
        self.triplets = list(triplets)
        self.sides = []
        tt = {"Paṭiccavārādi": cap(K.TB_PATICCADI)}
        for n in ("1-6.", "1-7."):
            tt[f"{n} Paṭiccavārādi"] = f"{n} {cap(K.TB_PATICCADI)}"
        tt.update(PACCANIYA_TITLES)
        tt.update(titles or {})
        self.titles_k = tt
        self.neg = list(members)
        # a surface that is the same in two slot cases (the indeclinable «nabahiddhā» = aṃ / o): told by its noun
        self.ambig = {}
        for mb in self.neg:
            seen = {}
            for e, fs in mb.pforms.items():
                for f in fs:
                    seen.setdefault(low(f), set()).add(e)
            for f, es in seen.items():
                if len(es & {"aṃ", "o"}) == 2:
                    self.ambig[f] = mb
        base = G7.merge(G7.merge(K.tikaduka_vocab(), paccaniya_vocab()), vocab)
        # positives: the finished chapters' positive members, for the explanation clauses (outside a slot); listed
        # first, so that a negated member with the same surface («nahetu») wins in a slot
        self.positives = list(positives)
        P.Pair.__init__(self, tag, [], base, extra_members=self.positives + self.neg, titles=tt, closings={})
        self.combined = self.neg
        self._dukatika_install()
        self._tikaduka_install()
        self._paccaniya_install()

    HEAD_AFTER_CUT = re.compile(r"(?<=…)\s*(?=(?:x\w+ )+dhammaṃ (?:paṭicca|sahajāto|paccayā|nissāya|saṃsaṭṭho|"
                                r"sampayutto) .*?\buppajj)")

    def _paccaniya_install(self):
        """An explanation cut by «…pe…» before the next vāra head in lower case («– nahetū khandhe paṭicca hetū;
        paṭisandhikkhaṇe…pe… nahetuṃ dhammaṃ paṭicca nahetu ca na nahetu ca dhammā uppajjanti hetupaccayā»): the
        explanation up to the cut, then the head in 1-01's / 1-02's frame («… tùy thuộc vào hiện tượng … mà …»)."""
        T, E = self.T, self
        base_expl = T.tr_expl

        def tr_expl(e):
            m = self.HEAD_AFTER_CUT.search(e)
            if not m:
                return base_expl(e)
            E.fired["vāra head after a cut inside an explanation"] += 1
            left, right = e[:m.start()].rstrip(), e[m.end():]
            lv = base_expl(left).rstrip()
            lv = lv if lv.endswith(PE) else lv.rstrip(".") + PE
            if " – " in right:                      # the head has its own explanation after its dash
                hd, ex = right.split(" – ", 1)
                return lv + " " + low(E.flow(hd)) + " – " + tr_expl(ex)
            return lv + " " + low(E.flow(right))

        T.tr_expl = tr_expl

    def _slot_sub(self, m):
        """3-01's slot rewrite; an ambiguous surface (aṃ = o) takes the case of its noun (dhammaṃ / dhammo …)."""
        dh = m.group(2)
        acc = dh == "dhammaṃ"
        found = list(self.slot_item.finditer(m.group(1)))
        items = []
        for mm in found:
            f = low(mm.group(0))
            tok, e = self.slot_surf[f]
            if f in self.ambig or (f.endswith(" ca") and f[:-3] in self.ambig):
                e = ("añca" if len(found) > 1 else "aṃ") if acc else ("assa" if dh == "dhammassa" else "o")
                self.fired["indeclinable member: case told by its noun"] += 1
            items.append((self._keepcase(mm.group(0), tok), e))
        self.T.need(all((e in ("aṃ", "añca")) == acc for _, e in items), f"slot cases {m.group(0)!r}")
        self.fired["pair member in a slot"] += 1
        if len(items) == 1:
            tok, e = items[0]
            return f"{tok}{e} {dh}"
        if acc:
            return " ".join(f"{tok}añca" for tok, _ in items) + f" {dh}"
        return " ".join(f"{tok}{e} ca" for tok, e in items) + f" {dh}"

    # a count closing the line as its own sentence («… hetupaccayā. Pañca.», «… paccayo…. Cha. (Saṃkhittaṃ.)»): «Có
    # N.» after the translated body, in the vāras and in the Pañhāvāra alike (1-01's «có N» frame, a new sentence)
    COUNT_END = re.compile(r"(.*?[.…]) ([A-ZĀĪŪ]\w*)\.((?: \([^()]*\))*)((?: \^\S+)?)")

    # bare negated words after a cut, with no «dhammaṃ» («… paṭicca…pe… nooghaṃ…pe… noyogaṃ…pe… nonīvaraṇaṃ.»): the
    # head, then each word's negation as it stands («… không phải loại dòng lũ… không phải loại ách…»); self.bare =
    # {low surface: Vietnamese} given by the chapter
    BARE_TAIL = re.compile(r"(.*?…)\s*((?:[^\s…]+…\s*)*[^\s…]+)\.((?: \^\S+)?)")

    def tr_line(self, p, ctx):
        if ms := re.fullmatch(r"(.*…);((?: \^\S+)?)", p):    # «… dhammaṃ paṭicca…;» (5-07): the «;» kept after the cut
            self.fired["«;» after a final cut"] += 1
            out = super().tr_line(ms.group(1), ctx).rstrip()
            return out + ";" + (" " + ms.group(2).strip() if ms.group(2).strip() else "")
        mb = self.BARE_TAIL.fullmatch(p.replace("…pe…", "…")) if getattr(self, "bare", None) else None
        if mb and not p.startswith("#"):
            pieces = [x.strip() for x in mb.group(2).split("…")]
            if all(low(x) in self.bare for x in pieces):
                self.fired["bare negated words after a cut"] += 1
                head = super().tr_line(mb.group(1), ctx).rstrip()
                out = head + " " + (PE + " ").join(self.bare[low(x)] for x in pieces) + "."
                return out + (" " + mb.group(3).strip() if mb.group(3).strip() else "")
        m = self.COUNT_END.fullmatch(p)
        if m and low(m.group(2)) in S.PALI_NUM and not p.startswith("#"):
            self.fired["count as its own sentence: «Có N.»"] += 1
            out = super().tr_line(m.group(1), ctx) + f" Có {self.T.num_vi(low(m.group(2)))}."
            if m.group(3).strip():
                out += " " + super().tr_line(m.group(3).strip(), ctx)
            if m.group(4).strip():
                out += " " + m.group(4).strip()
            return out
        return super().tr_line(p, ctx)

    def run(self, name, adh_dir, notes_path, notes_fn, reused=()):
        """1-02's run; «--brief a b w»: the Vietnamese of lines a … b only, each cut to w characters (debug)."""
        if len(sys.argv) > 1 and sys.argv[1] == "--brief":
            a, b, w = (int(x) for x in sys.argv[2:5])
            segs, errors = self.build(name)
            for k, ln in enumerate((x for s in segs for x in s), 1):
                if a <= k <= b:
                    print(f"[{k}] {ln if len(ln) <= w else ln[:w // 2] + ' ### ' + ln[-w // 2:]}")
            for e in errors:
                print("ERR", e)
            return
        return super().run(name, adh_dir, notes_path, notes_fn, reused)

    def check_extra(self, segs):
        D.Dukatika.check_extra(self, segs)
        probs = []
        words = sorted({w for mb in self.neg for fs in mb.pforms.values() for f in fs for w in f.split()},
                       key=len, reverse=True)
        left = re.compile(r"(?<!\w)(?:" + "|".join(re.escape(w) for w in words) + r")(?!\w)", re.I)
        for k, ln in enumerate((x for s in segs for x in s), 1):
            body = re.sub(r" ?\[[^\]]*\]", "", re.sub(r"\^\S+$", "", ln))
            if left.search(body) or re.search(r"(?:ttika|dukaṃ|padaṃ|paṭṭhānaṃ)\b", body) \
                    or "không phải loại là" in body:
                probs.append(f"line {k}: Pāli word left / bad negation: {body[:90]!r}")
        assert not probs, "\n".join(probs[:40])


def check_titles(E, name):
    """The triplet titles and the paṭṭhāna titles against the locked termbase; every heading of the chapter placed."""
    tb = TERMBASE.read_text(encoding="utf-8")
    for td in E.triplets:
        assert f": {td.vi_title}}}" in tb, f"triplet title {td.vi_title!r} not in the termbase"
    assert f": {_MODE}}}" in tb, "Dhammapaccanīye"
    for k, v in S.PATTHANA_TITLES.items():                      # (those the termbase lists)
        m = re.search(rf"^{re.escape(k)}: \{{[^}}]*\(heading\): ([^}}]*)\}}", tb, re.M)
        assert m is None or m.group(1) == v, k
    pt = re.search(r"Dhammapaccanīye (\w+paṭṭhānaṃ)", (S.PALI_DIR / name).read_text(encoding="utf-8")).group(1)
    assert f"Dhammapaccanīye {pt}" in PACCANIYA_TITLES, pt


# =================================================================================================================
# notes-rails-<N>.md for a paccanīya chapter
# =================================================================================================================
def paccaniya_notes(E, name, title, vocab, extra=(), reused=(), setter=False, examples=()):
    T = E.T
    out = [f"# pi-7 rails {title}: " + ("the negated categories (setter for the paccanīya chapters 5-03 … 5-08 and "
                                         "5-09 … 5-20)" if setter else "negated members and new strings"), "",
           f"Generated by build_rails_{name[:4]}_vi.py (do not edit by hand). Format: Pāli = tiếng Việt. Every frame is "
           "1-01's, every slot 1-02's (Triplet), the pair machinery 3-01's (Pair), the triplet members and the join "
           "4-02's (Dukatika), the engine 4-15's (Tikaduka); " +
           ("this file sets the negated categories «không phải loại X»." if setter else
            "this file lists the chapter's members and own strings.")]
    if setter:
        out += ["", "Later paccanīya chapters: `N3 = importlib (spec_from_file_location) of rails\\build_rails_5-03_vi.py`; "
                "`E = N3.Paccaniya(tag, members, vocab, name=NAME, titles={…})` with members `N3.neg_pm(key, "
                "{ending: [positive Pāli surfaces]}, positive_vi)` (the positive member and its Vietnamese from the "
                "finished chapter's builder), `N3.neg_tmember(td, tm)` / `N3.NEG_TRIPLETS[td.key]` (the 66 negated "
                "triplet members); combined categories with `N3.neg_join(vi_a, vi_b)`; `E.run(NAME, 'adh-<N>', "
                "notes_path, lambda e: N3.paccaniya_notes(e, NAME, title, vocab, extra, reused), reused)`; "
                "`N3.check_titles(E, NAME)` before the run. Exposed: NEG, neg_vi, neg_join, neg_word, neg_forms, neg_pm, "
                "neg_tmember, NEG_TRIPLETS, NEG_BY_KEY, SLOT_ENDS, pos_forms, neg_pair_member, neg_ceva_ca, "
                "neg_ceva_noca, neg_combo, triplet_title, PACCANIYA_TITLES, NUMBERS, install_numbers, PACCANIYA_NOTES, "
                "SHARED_NOTES, paccaniya_vocab, Paccaniya (members, positives = the positive members for the "
                "explanations outside a slot), check_titles, paccaniya_notes. The pair negations of the duka chapters: "
                "build_rails_5-04_vi (POS, NEG_PAIRS, neg_of)."]

    def row(p, v):
        out.append(f"{p} = {v}")

    def h(t):
        out.extend(["", f"## {t}", ""])

    if setter:
        h("The negation (THE PATTERN, neg_vi)")
        row("na + positive member (a paccanīya category)", f"«{NEG} <positive member>», the positive member byte-"
            "identical to the finished chapter (4-02's TRIPLETS read each triplet member from its builder; a pair "
            "member from its pair builder)")
        row("positive member with a leading «là»", "«là» dropped: «là quả của nghiệp» → «không phải loại quả của nghiệp» "
            "(termbase navipākañca), «là gốc rễ» → «không phải loại gốc rễ» (Nahetuṃ), «là ô nhiễm» → «không phải "
            "loại ô nhiễm» (naāsavo), «là sự hiểu sai lệch» → «không phải loại sự hiểu sai lệch» (noparāmāso), «là "
            "đối tượng của ô nhiễm» → «không phải loại đối tượng của ô nhiễm» (Nasāsavañca)")
        row("positive member with any other head", "kept whole: «có …» («không phải loại có hạnh phúc đi kèm»), «gắn "
            "liền với …» («không phải loại gắn liền với cảm giác dễ chịu»), «không …» («không phải loại không có xung "
            "đột»), «không phải là …» («không phải loại không phải là ô nhiễm», nanoāsavo), «do …» («không phải loại "
            "do nghiệp tạo ra và là đối tượng của sự bám víu»), «vừa … vừa …» («không phải loại vừa hòa lẫn với tâm "
            "vừa do tâm sinh ra»), «thuộc …», «cần dứt bỏ …», «ở …», «thấy được …», «lấy … làm …»")
        row("two negated members after one noun (neg_join)", "4-02's join «, »: «không phải loại gốc rễ, không phải loại "
            "thiện»")
        row("Xaṃ dhammaṃ / Xo dhammo / Xassa dhammassa (negated, in a slot)", "«hiện tượng không phải loại X» (1-02's "
            "cat); «Añca Bñca dhammaṃ» / «Ao ca Bo ca dhammā» = «hiện tượng không phải loại A và hiện tượng không "
            "phải loại B» (1-02's cats)")
        row("nabahiddhā (indeclinable, the same in two cases)", "its case told by its noun (dhammaṃ / dhammo)")
        for p_, v in examples:
            row(p_, v)
    h("Negated categories (every member of the chapter)")
    for mb in E.neg:
        fs = mb.pforms.get("o") or next(iter(mb.pforms.values()))
        p_ = fs[0] if fs[0].endswith("dhammo") else f"{fs[0]} dhammo"
        row(f"{p_} (positive «{mb.pos_vi}»)", cap(E.cat(mb.key)))
    h("The vāra frames with a negated category (examples)")
    m0, m1 = E.neg[0], E.neg[1]
    pa, pb = m0.pforms["aṃ"][0], m1.pforms["o"][0]
    for verb in T.VARA_LEAD:
        p = f"{cap(m0.tok)}aṃ dhammaṃ {verb} {m1.tok}o dhammo uppajjati hetupaccayā"
        row(f"{cap(pa)} dhammaṃ {verb} {pb} dhammo uppajjati hetupaccayā", E.flow(p))
    row(f"{cap(m0.pforms['o'][0])} dhammo {m1.pforms['assa'][0]} dhammassa hetupaccayena paccayo.",
        T.tr_panha_line_sentence(f"{cap(m0.tok)}o dhammo {m1.tok}assa dhammassa hetupaccayena paccayo."))
    if setter:
        h("Shared notes and headings (PACCANIYA_NOTES, PACCANIYA_TITLES, NUMBERS)")
        for k, v in PACCANIYA_NOTES.items():
            row(k, v)
        for k, v in PACCANIYA_TITLES.items():
            row(k, v)
        for k, (n, v) in NUMBERS.items():
            row(f"{k} ({n})", v)
    labels = {"NOTES": "note", "INLINE_NOTES": "note", "ACC_OBJ": "narrative object", "HEADINGS": "heading",
              "EXACT": "sentence", "CLAUSES": "clause", "PLEX": "noun phrase"}
    h("New strings of the chapter")
    for key in ("NOTES", "INLINE_NOTES", "CLAUSES", "PLEX", "ACC_OBJ", "EXACT", "HEADINGS"):
        for k, v in vocab.get(key, {}).items():
            if key == "INLINE_NOTES" and (k in PACCANIYA_NOTES or k in SHARED_NOTES):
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
    row("1-01 SLIPS, 1-02's negated-run expansion, 2-07's GROUP_SLIPS, 3-01's, 4-02's and 4-15's SLIPS",
        "applied unchanged where they occur")
    if reused:
        h("Reuse from pi-1 … pi-6 and the finished chapters (asserted)")
        for p_, v, bk in reused:
            row(f"{p_} ({bk if not bk.isdigit() else 'pi-' + bk})", v)
    out.append("")
    return "\n".join(out)


# =================================================================================================================
# Chapter 5-03-paccaniya-tika
# =================================================================================================================
NAME = "5-03-paccaniya-tika.md"
MEMBERS = [mb for td in TRIPLETS for mb in NEG_TRIPLETS[td.key]]


def chapter_titles(name):
    """Every triplet heading of a chapter file («Kusalattikaṃ», «Vipākattikaṃ» …)."""
    tt = {}
    for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
        if ln.startswith("#"):
            t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
            v = triplet_title(t)
            if v:
                tt[t] = v
    return tt


VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]),
    "INLINE_NOTES": {},
    "NOTES": {},
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-03.md"
EXTRA = [
    ("New frames of the chapter (exposed in the engine)", [
        ("… hetupaccayā. Pañca. / … paccayo…. Cha. (a count as its own sentence, capitalised)",
         "«… Có năm.» / «… Có sáu.» (1-01's «có N», a new sentence; Paccaniya.tr_line); a count after a cut in lower "
         "case («… satta.») stays 1-01's «… có bảy.»"),
        ("Hetuyā ekūnatiṃsa, ārammaṇe catuvīsa / chattiṃsa … tiṃsa (count words above 24)",
         "«hai mươi chín», «hai mươi bốn», «ba mươi sáu», «ba mươi lăm», «ba mươi bốn», «ba mươi» (NUMBERS; pi-2 rails "
         "«ba mươi», «ba mươi sáu»)"),
        ("akusalaṃ abyākataṃ ekaṃ khandhaṃ paṭicca akusalā abyākatā tayo khandhā (explanation of «nakusalaṃ»)",
         "«tùy thuộc vào một khối bất thiện hay không xác định về mặt đạo đức mà có ba khối bất thiện hay không xác "
         "định về mặt đạo đức» (1-01's either-or «hay» between two modifiers of one noun, as vipākābyākataṃ "
         "kiriyābyākataṃ)"),
    ]),
    ("Readability (frames and members kept byte-identical; reported)", [
        ("Naanuppannaṃ dhammaṃ paṭicca nauppādī dhammo uppajjati hetupaccayā (^7-57-26)",
         "«… mà hiện tượng không phải loại sẽ sinh khởi sinh khởi do điều kiện gốc rễ»: 2-12's member «sẽ sinh khởi» / "
         "«chưa sinh khởi» next to 1-01's verb «sinh khởi»; kept (identical Pāli = identical Vietnamese)"),
        ("nasanidassanasappaṭigho ca naanidassanasappaṭigho ca dhammā (^7-57-31 …)",
         "«hiện tượng không phải loại thấy được và có tính va chạm và hiện tượng không phải loại không thấy được nhưng "
         "có tính va chạm» (2-17's member «… và có tính va chạm» inside 1-02's cats «A và B», as 2-17)"),
    ]),
    ("Termbase notes (reported)", [
        ("Nakusalaṃ … napaccuppannārammaṇaṃ (the termbase's negated members)", "all equal to neg_vi of the finished "
         "positive member (checked in the adherence run: 0 misses); Nasukhāya / nadukkhāya «không phải loại … dễ chịu "
         "/ khó chịu» = «không phải loại gắn liền với cảm giác dễ chịu / khó chịu»; Nadassanena / nabhāvanāya «không "
         "phải loại … sự thấy chân lý / sự tu tập» = «không phải loại cần dứt bỏ bằng sự thấy chân lý / sự tu tập»"),
        ("Dhammapaccanīye tikapaṭṭhānaṃ", "termbase Dhammapaccanīye «chiều nghịch theo hiện tượng» with Tikapaṭṭhānaṃ "
         "«Các quan hệ điều kiện theo bộ ba», joined with «trong» as 3-01 / 4-02 «… trong chiều thuận theo hiện tượng»"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("(Yathā kusalattike pañhāvārassa … paccanīyānulomampi gaṇitaṃ evaṃ gaṇetabbaṃ.) (^7-57-10)",
         "no comma before «evaṃ»: 4-02's slip (comma supplied) fired; 4-02's note"),
        ("(Yathā kusalattike sahajātavārampi … pañhāvārampi gaṇitaṃ evaṃ gaṇetabbaṃ.) (^7-57-34)",
         "no comma before «evaṃ»: 4-02's frame «…, nên đếm như vậy» (1-02's kusalattika_note puts the comma always)"),
        ("Nakusalo dhammo nakusalassa dhammassa hetupaccayena paccayo…pe…. (^7-57-8)", "«…pe….» = «…» (1-01)"),
    ]),
]


def make_engine():
    E = Paccaniya("5-03", MEMBERS, VOCAB, name=NAME, titles=chapter_titles(NAME))
    check_titles(E, NAME)
    return E


def examples():
    out = []
    for key in ("kusala_kusala", "vipaka_vipaka", "vedana_sukha", "piti_sukha", "dassana_dassana", "dassana_neva",
                "upadinna_upadinna", "uppanna_uppadi", "ajjhatta_bahiddha", "sanidassana_ans"):
        mb = NEG_BY_KEY["na" + key]
        out.append((f"{mb.pforms['o'][0]} (positive «{mb.pos_vi}»)", mb.vi))
    return out


def notes_md(E):
    return paccaniya_notes(E, NAME, "5-03-paccaniya-tika", VOCAB, EXTRA, REUSED, setter=True, examples=examples())


def main():
    E = make_engine()
    E.run(NAME, "adh-5-03", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
