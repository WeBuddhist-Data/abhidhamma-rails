"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-01-anuloma-tikatika, the TIKATIKA SETTER (a triplet member x
another triplet's member; 5-07 / 5-13 / 5-19 import it).

Later tikatika chapters import this file (importlib: the name contains "-") and supply only their own strings:

    T5 = importlib … build_rails_5-01_vi.py
    E = T5.Tikatika("5-07", T5.BLOCKS, vocab, name=NAME, titles=T5.tikatika_titles(NAME))
    T5.check_titles(E)
    E.run(NAME, "adh-5-07", notes_path, lambda e: T5.tikatika_notes(e, NAME, title, vocab, extra, reused), reused)

The engine is 4-15's Tikaduka (build_rails_4-15_vi, read-only), itself 4-02's Dukatika on 3-01's Pair on 1-02's Triplet
running every body frame of 1-01. This file plugs the COMBINED categories of two triplets into the same slots:

  * TRIPLETS / BY_KEY                 4-02's 22 TripletDefs (each member's Vietnamese read from the finished triplet
                                      builder, byte-identical)
  * tside_of(tdef, tm)                a triplet member as it stands AFTER the first triplet word (a 4-15 TSide: forms
                                      for aṃ / añca / o / assa, a-stem, i-stem or the indeclinable «bahiddhā»)
  * tikatika_vi(first_vi, second_vi)  THE JOIN = 4-15's tikaduka_vi = 4-02's combined_vi, in the chapter's Pāli order:
                                      «<first member>, <second member>» («thiện, gắn liền với cảm giác dễ chịu»;
                                      «gắn liền với cảm giác dễ chịu, thiện»)
  * TikatikaBlock(first, second)      one combined triplet pair («Kusalattika-vedanāttikaṃ»): the first triplet's
                                      members x the second triplet's members (4-15's tikaduka_member builds each one)
  * tikatika_heading(first, second)   «Bộ ba về thiện với bộ ba về cảm giác» (termbase Kusalattika / Vedanāttika
                                      heading fragments joined with «với», as tikatikapaṭṭhānaṃ «theo bộ ba với bộ ba»)
  * HEAD_SHORT / tikatika_titles(name)
                                      the triplet words as the tikatika headings write them («dassanattikaṃ»,
                                      «Dassanahetuttika», «Micchattattika», «sanidassanattikaṃ» …) → every numbered
                                      combined heading and closing of a chapter file, with the Vietnamese title
  * BLOCKS                            the 42 combinations of the matrix (Kusalattika-X, X-kusalattikaṃ)
  * TIKATIKA_NOTES / TIKATIKA_HEADINGS / SLIPS / tikatika_vocab
                                      the notes, headings and slips the tikatika chapters share (on top of 4-15's)
  * Tikatika(tag, blocks, vocab, name, titles)
                                      the engine (a Tikaduka subclass); check_titles(E); tikatika_notes(E, …) writes
                                      notes-rails-<N>.md
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_5-01_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-01_vi.py --show a b (debug: non-empty source lines a … b)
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


K = _load("build_rails_4-15_vi.py", "build_rails_4_15_vi__t5")       # tikaduka setter (read-only)
D = K.D                                                            # 4-02, dukatika setter (read-only)
P = K.P                                                            # 3-01, pair-family setter (read-only)
TR = K.TR                                                          # 1-02, triplet-slot setter (read-only)
G7 = K.G7                                                          # 2-07 (read-only)
ENDS = K.ENDS                                                      # aṃ, añca, o, assa
TRIPLETS = D.TRIPLETS
BY_KEY = {t.key: t for t in TRIPLETS}


# =================================================================================================================
# THE JOIN and the combined triplet pair
# =================================================================================================================
def tikatika_vi(first_vi, second_vi):
    """THE TIKATIKA JOIN: 4-15's tikaduka_vi (= 4-02's combined_vi) in the chapter's Pāli order, the first word's
    member first: «thiện, gắn liền với cảm giác dễ chịu», «gắn liền với cảm giác dễ chịu, thiện»."""
    return K.tikaduka_vi(first_vi, second_vi)


def tside_of(tdef, tm, pada=None):
    """A triplet member as the SECOND word of a combined category (4-15's TSide): its surface forms per slot ending
    (a-stem «vedanāya sampayuttaṃ / … sampayuttañca / … sampayutto / … sampayuttassa», i-stem «ācayagāmiṃ / ācayagāmī»,
    indeclinable «bahiddhā / bahiddhā ca»), its Vietnamese (the finished triplet chapter's), its «…padaṃ» heading."""
    forms = {e: list(tm.forms(e)) for e in ENDS}
    return K.TSide(f"{tdef.key}{tm.key}", tm.vi, forms, pada or tm.pada)


def tikatika_heading(first, second):
    """«Bộ ba về X với bộ ba về Y» (termbase heading fragments; tikatikapaṭṭhānaṃ «theo bộ ba với bộ ba»)."""
    return D.title_join(cap(first.vi_title), second.vi_title)


class TikatikaBlock(K.TikadukaBlock):
    """One combined triplet pair: the first triplet's members (4-15's «triplets») x the second triplet's members
    (4-15's «sides»); the second triplet's fragment «bộ ba về …» stands where 4-15 has «bộ đôi về …»."""

    def __init__(self, first, second):
        sides = [tside_of(second, tm) for tm in second.members]
        super().__init__(second.pali, second.vi_title, sides, [first])
        self.pair_frag = second.vi_title
        self.first, self.second = first, second


KUSALA = BY_KEY["kusala"]
OTHERS = [t for t in TRIPLETS if t.key != "kusala"]
BLOCKS = [TikatikaBlock(KUSALA, t) for t in OTHERS] + [TikatikaBlock(t, KUSALA) for t in OTHERS]

HEAD_SHORT = {   # the triplet word as the tikatika headings write it (lower case, before «ttika») → TripletDef key
    "kusala": "kusala", "vedanā": "vedana", "vipāka": "vipaka", "upādinna": "upadinna", "saṃkiliṭṭha": "sankilittha",
    "vitakka": "vitakka", "pīti": "piti", "dassana": "dassana", "dassanenapahātabba": "dassana",
    "dassanahetuka": "dassanahetuka", "dassanahetu": "dassanahetuka", "dassanenapahātabbahetuka": "dassanahetuka",
    "ācayagāmi": "acaya", "sekkha": "sekkha", "paritta": "paritta", "parittārammaṇa": "parittarammana",
    "hīna": "hina", "micchattaniyata": "micchatta", "micchatta": "micchatta", "maggārammaṇa": "maggarammana",
    "uppanna": "uppanna", "atīta": "atita", "atītārammaṇa": "atitarammana", "ajjhatta": "ajjhatta",
    "ajjhattārammaṇa": "ajjhattarammana", "sanidassana": "sanidassana", "sanidassanasappaṭigha": "sanidassana",
}
HEAD_RE = re.compile(r"(?:(\d+(?:-\d+)+\.?) )?(\w+?)ttika-?(\w+?)ttikaṃ")


def combined_title(text):
    """«1-1. Kusalattika-vedanāttikaṃ» / «Kusalattikasanidassanattikaṃ» → «1-1. Bộ ba về thiện với bộ ba về cảm giác»
    (None when the text is not a combined triplet title)."""
    m = HEAD_RE.fullmatch(text)
    if not m or low(m.group(2)) not in HEAD_SHORT or m.group(3) not in HEAD_SHORT:
        return None
    v = tikatika_heading(BY_KEY[HEAD_SHORT[low(m.group(2))]], BY_KEY[HEAD_SHORT[m.group(3)]])
    return f"{m.group(1)} {v}" if m.group(1) else v


TIKATIKA_HEADINGS = {
    "(Pañcamo bhāgo)": "(Phần thứ năm)",                                     # as «(Tatiyo bhāgo)» «(Phần thứ ba)»
    "Dhammānulome tikatikapaṭṭhānaṃ":
        f"{S.PATTHANA_TITLES['Tikatikapaṭṭhānaṃ']} trong {low(S.MODES['Dhammānulome'])}",        # termbase
}


def tikatika_titles(name):
    """Every combined heading of a chapter file and its closings (with and without the hyphen), plus the shared
    tikatika headings; the closing «… niṭṭhitaṃ.» of each title is made by 3-01's Pair («… đã hoàn tất.»)."""
    tt = dict(TIKATIKA_HEADINGS)
    for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
        texts = []
        if ln.startswith("#"):
            texts.append(re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*"))
        texts += re.findall(r"(\w+ttika\w*ttikaṃ) niṭṭhitaṃ\.", ln)
        for t in texts:
            v = combined_title(t)
            if v:
                tt[t] = v
    return tt


# =================================================================================================================
# Notes, headings and slips the tikatika chapters share
# =================================================================================================================
_V = S.VARA
_CUT5 = K._CUT5                                                      # «Mục về sự cùng sinh… mục về sự gắn liền»
_PAT = D._PAT                                                        # «mục về sự tùy thuộc»
_KT_PV = K._KT_PV                                                    # «Cũng như mục hỏi đáp trong bộ ba về thiện, …»
_SAN = "Đã được tóm lược"                                            # 1-01 (Saṃkhittaṃ)
_CUT_PV = f"{_V['Sahajātavāro']}{PE} {low(_V['Pañhāvāro'])}"         # «Sahajātavārampi…pe… pañhāvārampi»
# «Sahajātavārepi…pe… (sampayuttavārepi) pañhāvārepi»: 4-03's vara_note
_IN_CUT_PV = f"Trong {low(_V['Sahajātavāro'])} cũng{PE} trong {low(_V['Pañhāvāro'])}"
_IN_CUT_SPV = (f"Trong {low(_V['Sahajātavāro'])} cũng{PE} trong {low(_V['Sampayuttavāro'])}, trong "
               f"{low(_V['Pañhāvāro'])}")
_CUT_SPV = f"{_V['Sahajātavāro']}{PE} {low(_V['Sampayuttavāro'])}, {low(_V['Pañhāvāro'])}"
_EVERY = "ở mọi chỗ đều được trình bày chi tiết"                       # sabbattha vitthāro (1-01 «ở mọi chỗ»)
_EVERY_PI = "cũng được trình bày chi tiết ở mọi chỗ"                   # after «Xvārepi / Xvārampi» (4-21)
_EVERY_VT = "cũng nên được trình bày chi tiết ở mọi chỗ"               # sabbattha vitthāretabbaṃ (4-03's vara_note)
_NUMW = ("ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "satta", "dasa")


def _n(w):
    return TR.T1.num_vi(w)


TIKATIKA_NOTES = {
    "(Yathā kusalattike pañhāvāraṃ evaṃ vitthāretabbaṃ.)": f"({_KT_PV})",
    "(Yathā kusalattike pañhāvāraṃ evaṃ vitthāretabbaṃ)": f"({_KT_PV[:-1]})",
    "(Saṃkhittaṃ. Yathā kusalattike pañhāvāraṃ evaṃ vitthāretabbaṃ.)": f"({_SAN}. {_KT_PV})",
    "(Saṃkhittaṃ. Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ.)": f"({_SAN}. {_KT_PV})",
    "(Saṃkhittaṃ… sahajātavārampi… sampayuttavārampi paṭiccavārasadisaṃ.)":
        f"({_SAN}… {low(_CUT5)} cũng giống như {_PAT}.)",
    "(Saṃkhittaṃ. Sahajātavārampi… sampayuttavārampi paṭiccavārasadisaṃ.)":
        f"({_SAN}. {_CUT5} cũng giống như {_PAT}.)",
    "(Saṃkhittaṃ. Sahajātavārampi… sampayuttavārampi paṭiccavārasadisaṃ)":
        f"({_SAN}. {_CUT5} cũng giống như {_PAT})",
    "(Sahajātavārampi… sampayuttavārampi paṭiccavārasadisaṃ, evaṃ vitthāretabbaṃ.)":
        f"({_CUT5} cũng giống như {_PAT}, nên được trình bày chi tiết như vậy.)",
    # «Xvārepi … sabbattha N / vitthāro»: 4-03's vara_note «(Trong … cũng… trong … cũng ở mọi chỗ đều có một.)»
    "(Sahajātavārepi… pañhāvārepi sabbattha ekaṃ.)": f"({_IN_CUT_PV} cũng ở mọi chỗ đều có một.)",
    "(Paṭiccavārepi… pañhāvārepi sabbattha ekaṃ.)":
        f"(Trong {low(_V['Paṭiccavāro'])} cũng{PE} trong {low(_V['Pañhāvāro'])} cũng ở mọi chỗ đều có một.)",
    "(Sahajātavārepi… pañhāvārepi sabbattha vitthāro.)": f"({_IN_CUT_PV} {_EVERY_PI}.)",
    "(Sahajātavārepi… pañhāvārepi sabbattha vitthāretabbaṃ.)":
        f"({_IN_CUT_PV} {_EVERY_VT}.)",
    "(Sahajātavārepi… sampayuttavārepi pañhāvārepi sabbattha vitthāro.)": f"({_IN_CUT_SPV} {_EVERY_PI}.)",
    "(Saṃkhittaṃ. Sahajātavārepi… pañhāvārepi sabbattha vitthāro.)": f"({_SAN}. {_IN_CUT_PV} {_EVERY_PI}.)",
    "(Saṃkhittaṃ. Sahajātavārepi… pañhāvārepi sabbattha vitthāretabbaṃ.)":
        f"({_SAN}. {_IN_CUT_PV} {_EVERY_VT}.)",
    "(Saṃkhittaṃ, sahajātavārampi… pañhāvārampi sabbattha vitthāro.)":
        f"({_SAN}, {low(_CUT_PV)} {_EVERY_PI}.)",
    "(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)": f"({_CUT_PV} cũng nên được trình bày chi tiết.)",
    "(Saṃkhittaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)":
        f"({_SAN}. {_CUT_PV} cũng nên được trình bày chi tiết.)",
    "(Sahajātavārampi… sampayuttavārampi pañhāvārampi vitthāretabbaṃ.)":
        f"({_CUT_SPV} cũng nên được trình bày chi tiết.)",
    "(Saṃkhittaṃ. Sahajātavārampi… sampayuttavārampi pañhāvārampi vitthāretabbaṃ.)":
        f"({_SAN}. {_CUT_SPV} cũng nên được trình bày chi tiết.)",
    "(Saṃkhittaṃ. Sabbattha vitthāro.)": f"({_SAN}. Ở mọi chỗ đều được trình bày chi tiết.)",
    "(Sabbattha vitthāro.)": "(Ở mọi chỗ đều được trình bày chi tiết.)",
    "(Sabbattha vitthāretabbaṃ.)": "(Ở mọi chỗ đều nên được trình bày chi tiết.)",
    "(satta, saṃkhittaṃ)": f"(có {_n('satta')}, đã được tóm lược)",
    "(Sabbattha ekaṃ. Saṃkhittaṃ.)": f"(Ở mọi chỗ đều có một. {_SAN}.)",
}
for _w in _NUMW:
    _o = f"Ở mọi chỗ đều có {_n(_w)}"
    TIKATIKA_NOTES[f"(Sabbattha {_w}. Sabbattha vitthāro.)"] = f"({_o}. Ở mọi chỗ đều được trình bày chi tiết.)"
    TIKATIKA_NOTES[f"(Sabbattha {_w}, sabbattha vitthāro.)"] = f"({_o}, ở mọi chỗ đều được trình bày chi tiết.)"
for _k, _v in list(TIKATIKA_NOTES.items()):         # the same note closed without its full stop («… vitthāro).»)
    if _k.endswith(".)") and _v.endswith(".)"):
        TIKATIKA_NOTES.setdefault(_k[:-2] + ")", _v[:-2] + ")")
SLIPS = [
    (r"(?<=anantare pañca) (?=avigate)", ", ", "missing comma in a count line «anantare pañca avigate tīṇi» (^7-55-35), "
     "rendered as meant"),
    (r"(?<=upanissaye nava) (?=avigate)", ", ", "missing comma in a count line «upanissaye nava avigate nava» "
     "(^7-56-8), rendered as meant"),
]


def tikatika_vocab():
    return {"SLIPS": list(SLIPS), "INLINE_NOTES": dict(TIKATIKA_NOTES), "NOTES": {}}


# =================================================================================================================
# The engine
# =================================================================================================================
class Tikatika(K.Tikaduka):
    """Combined categories (a triplet member x another triplet's member) in 4-15's / 4-02's / 3-01's / 1-02's slots.
    blocks: [TikatikaBlock]; titles: every combined heading (tikatika_titles) and any extra heading."""

    def __init__(self, tag, blocks, vocab, name=None, titles=None):
        super().__init__(tag, blocks, G7.merge(tikatika_vocab(), vocab), name=name, titles=titles)

    # a Pañhāvāra line without its heading is told by its frame (4-15's panha_state); a member that ends on «dhamma»
    # («kusalo vipākadhammadhammo kusalassa vipākadhammadhammassa …», 1-03's members) carries the noun itself
    PANHA_LINE = re.compile(r"dhamm(?:o|ā)\b.*?dhammassa\b.*?\w+paccayena paccayo")
    VARA_LINE = re.compile(r"dhammaṃ (?:paṭicca|sahajāto|paccayā|nissāya|saṃsaṭṭho|sampayutto)\b.*?\buppajja")


def check_titles(E):
    """The triplet fragments and the «…padaṃ» headings against the locked termbase (where it has them)."""
    tb = TERMBASE.read_text(encoding="utf-8")
    for b in E.blocks:
        for td in (b.first, b.second):
            assert f": {td.vi_title}}}" in tb, f"triplet title {td.vi_title!r} not in the termbase"
        for sd in b.sides:
            m = re.search(rf"^{re.escape(sd.pada)}: \{{[^}}]*\(heading\): ([^}}]*)\}}", tb, re.M)
            if m:
                assert low(m.group(1)) == low(K.pada_vi(sd)), f"pada {sd.pada}: termbase {m.group(1)!r}"
    for k, v in TIKATIKA_HEADINGS.items():
        if "paṭṭhānaṃ" in k:
            m = re.search(r"^tikatikapaṭṭhānaṃ: \{[^}]*\(heading\): ([^}]*)\}", tb, re.M)
            assert m and v.startswith(m.group(1)), f"heading {k}: termbase {m and m.group(1)!r}"


# =================================================================================================================
# notes-rails-<N>.md for a tikatika chapter
# =================================================================================================================
def tikatika_notes(E, name, title, vocab, extra=(), reused=(), setter=False, label="combined triplet pair"):
    T = E.T
    out = [f"# pi-7 rails {title}: " + ("the tikatika slots (setter for 5-01 and the tikatika chapters 5-07, 5-13, "
                                         "5-19)" if setter else "tikatika members and new strings"), "",
           f"Generated by build_rails_{name[:4]}_vi.py (do not edit by hand). Format: Pāli = tiếng Việt. Every frame is "
           "1-01's, every slot 1-02's (Triplet), the pair machinery 3-01's (Pair), the triplet members and the join "
           "4-02's (Dukatika), the engine 4-15's (Tikaduka); " +
           ("this file sets the combined categories of two triplets (a triplet member x another triplet's member)."
            if setter else "this file lists the chapter's own strings.")]
    if setter:
        out += ["", "Later tikatika chapters: `T5 = importlib (spec_from_file_location) of rails\\build_rails_5-01_vi.py`; "
                "`E = T5.Tikatika(tag, T5.BLOCKS, vocab, name=NAME, titles=T5.tikatika_titles(NAME))` (or their own "
                "`[T5.TikatikaBlock(T5.BY_KEY['kusala'], T5.BY_KEY['vedana']), …]`); `T5.check_titles(E)` before "
                "`E.run(NAME, 'adh-<N>', notes_path, lambda e: T5.tikatika_notes(e, NAME, title, vocab, extra, reused), "
                "reused)`. Exposed: TRIPLETS, BY_KEY, tside_of, tikatika_vi (THE JOIN = 4-15's tikaduka_vi = 4-02's "
                "combined_vi), tikatika_heading, TikatikaBlock, KUSALA, OTHERS, BLOCKS, HEAD_SHORT, combined_title, "
                "tikatika_titles, TIKATIKA_HEADINGS, TIKATIKA_NOTES, SLIPS, tikatika_vocab, Tikatika, check_titles, "
                "tikatika_notes."]

    def row(p, v):
        out.append(f"{p} = {v}")

    def h(t):
        out.extend(["", f"## {t}", ""])

    if setter:
        h("The tikatika pattern (THE JOIN, tikatika_vi = 4-15's tikaduka_vi = 4-02's combined_vi)")
        row("combined category «<first triplet word> <second triplet word> dhammaṃ / dhammo / dhammassa»",
            "«hiện tượng <first member>, <second member>» (the Pāli order, «, » between the two predicates: 4-02's / "
            "4-15's join with two triplet members)")
        row("the members", "byte-identical to the finished triplet chapters (4-02's TRIPLETS read each member from "
            "its builder: 1-01 CATW, 1-02 … 2-17 Member.vi)")
        row("Xttika-Yttikaṃ (combined heading)", "«Bộ ba về <first topic> với bộ ba về <second topic>» (termbase "
            "heading fragments; «với» as tikatikapaṭṭhānaṃ «theo bộ ba với bộ ba»)")
        row("XttikaYttikaṃ niṭṭhitaṃ.", "«Bộ ba về … với bộ ba về … đã hoàn tất.»")
        row("Ypadaṃ (a second member's part)", "«Thuật ngữ <member>» (4-02 / 4-15 pada_vi)")
    h("Combined categories (every member of the chapter)")
    for b in E.blocks:
        td = b.first
        row(f"{cap(td.pali[:-1])}-{b.second.pali} ({label})", tikatika_heading(td, b.second))
        for tm in td.members:
            for sd in b.sides:
                p = f"{tm.forms('o')[0]} {sd.forms['o'][0]}"
                p += "" if p.endswith("dhammo") else " dhammo"
                row(p, cap(E.cats([f"{td.key}_{tm.key}_{sd.key}"])))
    h("The vāra frames with a combined category (examples)")
    b0 = E.blocks[0]
    td0, (sa, sb) = b0.first, b0.sides[:2]
    tm0 = td0.members[0]
    ta, tb = f"x{td0.key}_{tm0.key}_{sa.key}", f"x{td0.key}_{tm0.key}_{sb.key}"
    pa = f"{tm0.forms('aṃ')[0]} {sa.forms['aṃ'][0]}"
    pb = f"{tm0.forms('o')[0]} {sb.forms['o'][0]}"
    for verb in T.VARA_LEAD:
        p = f"{cap(ta)}aṃ dhammaṃ {verb} {tb}o dhammo uppajjati hetupaccayā"
        row(f"{cap(pa)} dhammaṃ {verb} {pb} dhammo uppajjati hetupaccayā", E.flow(p))
    tl = td0.members[-1]
    tc = f"x{td0.key}_{tl.key}_{sa.key}"
    p = f"{cap(ta)}añca {tc}añca dhammaṃ paṭicca {tc}o dhammo uppajjati hetupaccayā"
    row(f"{cap(tm0.forms('aṃ')[0])} {sa.forms['añca'][0]} {tl.forms('aṃ')[0]} {sa.forms['añca'][0]} dhammaṃ paṭicca "
        f"{tl.forms('o')[0]} {sa.forms['o'][0]} dhammo uppajjati hetupaccayā", E.flow(p))
    row(f"{cap(tm0.forms('o')[0])} {sa.forms['o'][0]} dhammo {tm0.forms('assa')[0]} {sb.forms['assa'][0]} dhammassa "
        "hetupaccayena paccayo.",
        T.tr_panha_line_sentence(f"{cap(ta)}o dhammo {tb}assa dhammassa hetupaccayena paccayo."))
    if setter:
        h("Shared notes (TIKATIKA_NOTES, on top of 4-02's DUKATIKA_NOTES and 4-15's TIKADUKA_NOTES)")
        for k, v in TIKATIKA_NOTES.items():
            row(k, v)
        h("Shared headings (TIKATIKA_HEADINGS)")
        for k, v in TIKATIKA_HEADINGS.items():
            row(k, v)
    labels = {"NOTES": "note", "INLINE_NOTES": "note", "ACC_OBJ": "narrative object", "HEADINGS": "heading",
              "EXACT": "sentence", "CLAUSES": "clause", "PLEX": "noun phrase"}
    h("New strings of the chapter")
    for key in ("NOTES", "INLINE_NOTES", "CLAUSES", "PLEX", "ACC_OBJ", "EXACT", "HEADINGS"):
        for k, v in vocab.get(key, {}).items():
            if key == "INLINE_NOTES" and (k in D.DUKATIKA_NOTES or k in K.TIKADUKA_NOTES or k in TIKATIKA_NOTES):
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
    row("1-01 SLIPS, 1-02's negated-run expansion, 2-07's GROUP_SLIPS, 3-01's, 4-02's and 4-15's SLIPS",
        "applied unchanged where they occur")
    if reused:
        h("Reuse from pi-1 … pi-6 and the finished chapters (asserted)")
        for p_, v, bk in reused:
            row(f"{p_} ({bk if not bk.isdigit() else 'pi-' + bk})", v)
    out.append("")
    return "\n".join(out)


# =================================================================================================================
# Chapter 5-01-anuloma-tikatika
# =================================================================================================================
NAME = "5-01-anuloma-tikatika.md"
_ADUK = next(sd for b in BLOCKS for sd in b.sides if sd.key == "vedanaadukkhamasukha")
_MAHAGG = next(sd for b in BLOCKS for sd in b.sides if sd.key == "parittamahaggata")
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]),
    "INLINE_NOTES": {},
    "NOTES": {},
}
TITLES_EXTRA = {
    # the Pāli writes «Adukkhamasukha-» here (the member's own pada «Adukkhamasukhāyavedanāya…»): the same heading
    "Adukkhamasukhavedanāyasampayuttapadaṃ": K.pada_vi(_ADUK),
    # «Mahaggatādipadāni» (the mahaggata and appamāṇa parts): «Thuật ngữ rộng lớn và các thuật ngữ khác» (pada_vi,
    # termbase padāni «thuật ngữ», «… và các … khác» as the «…ādi» headings)
    "Mahaggatādipadāni": f"{K.pada_vi(_MAHAGG)} và các thuật ngữ khác",
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-01.md"
EXTRA = [
    ("Termbase notes (reported)", [
        ("Mahaggatādipadāni (heading)", "«Thuật ngữ rộng lớn và các thuật ngữ khác» (no termbase entry; pada_vi with "
         "2-07's member, termbase padāni «thuật ngữ», «… và các … khác» as the «…ādi» headings)"),
        ("Adukkhamasukhavedanāyasampayuttapadaṃ (heading)", "the vedanā member's own pada «Thuật ngữ gắn liền với cảm "
         "giác không khó chịu cũng không dễ chịu» (4-02 Adukkhamasukhāyavedanāyasampayuttapadaṃ)"),
        ("(Pañcamo bhāgo)", "«(Phần thứ năm)» as «(Tatiyo bhāgo)» «(Phần thứ ba)» (3-01); termbase bhāgo «phần»"),
        ("nabhāvanāya / pahātabbahetukaṃ (adherence misses)", "inside the 2-03 / 2-04 «neva …» triplet members, "
         "byte-identical with those chapters (as 4-15)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Kusalattika-dassanattikaṃ, -dassanahetukattikaṃ, -sanidassanattikaṃ; Dassanahetuttika-, Micchattattika-",
         "short triplet names in the combined headings: the full triplet titles (HEAD_SHORT)"),
        ("… hetupaccayā… tīṇi. (1) (^7-55-49)", "a case count after «… tīṇi.»: kept"),
        ("hetupaccayā (1) (saṃkhittaṃ). (^7-55-56)", "no full stop before the case count, the note in lower case: kept"),
        ("Hetuyā cattāri, ārammaṇe cattāri, avigate satta. (^7-55-61)", "no «(saṃkhittaṃ)» on that line: kept"),
        ("hetupaccayā (ekaṃ) … (satta) (^7-55-132, ^7-55-133)", "case counts written as words = «(có một)» … «(có "
         "bảy)» (4-15)"),
        ("Avitakkavicāramattaṃ kusalañca avitakkaavicāraṃ kusalañca dhammaṃ…pe… savitakkasavicāraṃ kusalañca … "
         "(^7-55-96)", "a cut head before the full one: kept"),
    ]),
]


def make_engine():
    titles = {**tikatika_titles(NAME), **TITLES_EXTRA}
    E = Tikatika("5-01", BLOCKS, VOCAB, name=NAME, titles=titles)
    check_titles(E)
    return E


def notes_md(E):
    return tikatika_notes(E, NAME, "5-01-anuloma-tikatika", VOCAB, EXTRA, REUSED, setter=True)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-01", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
