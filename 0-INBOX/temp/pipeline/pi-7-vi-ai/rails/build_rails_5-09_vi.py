"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-09-anulomapaccaniya-tika, the SETTER of the anulomapaccanīya
family (dhammānulomapaccanīya: a positive category with a negated category, «Kusalaṃ dhammaṃ paṭicca nakusalo dhammo
…»; 5-10 … 5-14 import it).

Later anulomapaccanīya chapters import this file (importlib: the name contains "-") and supply only their members:

    A9 = importlib … build_rails_5-09_vi.py
    E = A9.AnulomaPaccaniya("5-10", positives, negatives, vocab, name=NAME, titles={…})
    E.run(NAME, "adh-5-10", notes_path, lambda e: A9.ap_notes(e, NAME, title, vocab, extra, reused), reused)

The engine is 5-03's Paccaniya (build_rails_5-03_vi, read-only: the negated categories «không phải loại X», neg_vi,
NEG_TRIPLETS …), itself 4-15's Tikaduka on 4-02's Dukatika on 3-01's Pair on 1-02's Triplet running every body frame of
1-01. This file sets only what the anulomapaccanīya family adds:

  * pos_tmember(td, tm) / POS_TRIPLETS / POS_BY_KEY
                                     the 66 POSITIVE triplet members as slot members (5-03's as_pm: 4-02's TRIPLETS,
                                     each read from its finished triplet builder, byte-identical: «hiện tượng thiện»,
                                     «hiện tượng là quả của nghiệp»)
  * pos_pm(key, pm)                  a positive pair member as a slot member (the finished pair chapter's PM, its
                                     surfaces as 5-03's pos_forms)
  * AP_MODE / ANULOMAPACCANIYA_TITLES
                                     «Dhammānulomapaccanīye tikapaṭṭhānaṃ» (and duka-, dukatika-, tikaduka-, tikatika-,
                                     dukaduka-) = «Các quan hệ điều kiện theo … trong chiều thuận rồi nghịch theo hiện
                                     tượng» (termbase Dhammānulomapaccanīye «chiều thuận rồi nghịch theo hiện tượng»,
                                     joined with «trong» as 5-03)
  * AnulomaPaccaniya(tag, positives, negatives, vocab, name, titles)
                                     the engine (a 5-03 Paccaniya: the positive members in the first slot, the negated
                                     members in the second); check_titles(E, name); ap_notes(E, …) writes the notes
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_5-09_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-09_vi.py --brief a b w (debug: Vietnamese lines a … b)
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

cap, low = S.cap, S.low
PE = S.PE


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


N4 = _load("build_rails_5-04_vi.py", "build_rails_5_04_vi__a9")       # the negated pairs (read-only)
N3 = N4.N3                                                          # 5-03, negated-category setter (read-only)
P, D, D5, T5, K, TR = N3.P, N3.D, N3.D5, N3.T5, N3.K, N3.TR
TRIPLETS = N3.TRIPLETS
ENDS = N3.ENDS


# =================================================================================================================
# The positive members (as slot members)
# =================================================================================================================
def pos_tmember(td, tm):
    """One positive triplet member as a slot member (5-03's as_pm on 4-02's TRIPLETS): «kusalaṃ / kusalañca / kusalo
    / kusalassa» = «thiện» (the finished triplet chapter's member, byte-identical). A member whose surface already
    holds its noun («vipākadhammadhammaṃ», «nevavipākanavipākadhammadhammo»: no separate «dhammaṃ») is rewritten
    everywhere, as 5-03's negated members (its surfaces occur nowhere else)."""
    mb = N3.as_pm(tm, f"p{td.key}_{tm.key}")
    if any(f.endswith("dhammaṃ") for f in mb.pforms.get("aṃ", [])):
        mb.slot_only = False
    # a member of several words («sukhāya vedanāya sampayutta-») is one token outside a slot too (an explanation:
    # «sukhāya vedanāya sampayutte khandhe paṭicca …»), as 1-02
    acc = (mb.pforms.get("aṃ") or [""])[0]
    if " " in acc and acc.endswith("aṃ"):
        mb.extra = {e: [acc[:-2] + e] for e in ("aṃ", "e", "ā", "ānaṃ", "assa", "ena")}
    mb.td, mb.tm = td, tm
    return mb


POS_TRIPLETS = {td.key: [pos_tmember(td, tm) for tm in td.members] for td in TRIPLETS}
POS_BY_KEY = {mb.key: mb for ms in POS_TRIPLETS.values() for mb in ms}


def pos_pm(key, pm, extra=None):
    """A positive pair member as a slot member: the finished pair chapter's member (its Vietnamese pm.vi), its
    surfaces per slot ending as 5-03's pos_forms (5-02's pm_forms)."""
    forms = N3.pos_forms(pm)
    for e, fs in (extra or {}).items():
        forms[e] = forms.get(e, []) + list(fs)
    mb = P.PM(f"p{key}", f"xp{key}", pm.vi, forms, slot_only=True)
    mb.pos_vi = pm.vi
    mb.pos = pm
    return mb


# «Nakenaci viññeyyaṃ»: the pair's second member as the paccanīya families write it (3-02 «kenaci naviññeyya»)
_KEN = {e: ["nakenaci viññeyy" + e] for e in N3.SLOT_ENDS}
PAIR_POS = {}


def pair_pos(title, side, extra=None):
    """The positive member of a pair (5-04's POS: the finished pair chapter's PairDef) as a slot member (cached)."""
    k = f"{N4._slug(title)}_{side}"
    if k not in PAIR_POS:
        if title == "Kenaciviññeyyadukaṃ" and side == "b":
            extra = {**_KEN, **(extra or {})}
        PAIR_POS[k] = pos_pm(k, getattr(N4.POS[title], side), extra)
    return PAIR_POS[k]


def pos_both(a, b, key=None):
    """A combined POSITIVE category (two positive members after one noun, the Pāli order): 5-03's neg_both on two
    positive members (4-02's join «<a>, <b>»: «hiện tượng là gốc rễ, thiện»; 4-15 / 5-01 / 5-02 the same join)."""
    return N3.neg_both(a, b, key=key or f"{a.key}__{b.key}")


def combos(firsts, seconds, neg=False):
    """Every member of firsts x every member of seconds (positive: pos_both; negated: 5-03's neg_both)."""
    f = N3.neg_both if neg else pos_both
    return [f(a, b) for a in firsts for b in seconds]


# «nocitto» (second slot): the negated citta written with «no-» (5-04 writes «na-»): «không phải loại tâm»
NOCITTA = N3.neg_pair_member(N4._slug("Cittadukaṃ") + "_a", N4.POS["Cittadukaṃ"].a, prefixes=("na", "no"))
# «naahetuko ceva nana ca hetu» (5-05's member)
NANACA = N3.neg_ceva_noca("hetusahetuka_n", N4.neg_of("Sahetukadukaṃ", "b"), P.HETU, P.NAHETU.vi, noca="nana ca")


def pair_negs(title):
    """The negated members of a pair (5-04's NEG_PAIRS, with nocitto and 5-05's «nana ca»); a pair 5-04 does not write
    has none."""
    ms = [NOCITTA if mb.key == NOCITTA.key else mb for mb in N4.NEG_PAIRS.get(title, [])]
    return ms + ([NANACA] if title == "Hetusahetukadukaṃ" else [])


def used(members, name, slips=()):
    """The members of which a surface occurs in the chapter, its slips read as meant (the slot patterns stay small)."""
    text = (S.PALI_DIR / name).read_text(encoding="utf-8")
    for pat, rep, _ in slips:
        text = re.sub(pat, rep, text)
    text = text.lower()
    return [mb for mb in members if any(low(f) in text for fs in mb.pforms.values() for f in fs)]


def check_surfaces(members):
    """No surface may name two categories of one side."""
    seen = {}
    for mb in members:
        for e, fs in mb.pforms.items():
            for f in fs:
                assert seen.setdefault((low(f)), mb.vi) == mb.vi, f"surface {f!r} names two categories: {mb.vi!r}"


# =================================================================================================================
# Titles
# =================================================================================================================
AP_MODE = "chiều thuận rồi nghịch theo hiện tượng"              # termbase Dhammānulomapaccanīye
ANULOMAPACCANIYA_TITLES = {f"Dhammānulomapaccanīye {low(k)}": f"{v} trong {AP_MODE}"
                           for k, v in S.PATTHANA_TITLES.items()}


def check_titles(E, name):
    """The triplet titles and the mode against the locked termbase; the chapter's paṭṭhāna title placed."""
    tb = TERMBASE.read_text(encoding="utf-8")
    for td in E.triplets:
        assert f": {td.vi_title}}}" in tb, f"triplet title {td.vi_title!r} not in the termbase"
    assert f"Dhammānulomapaccanīye: {{" in tb and f": {AP_MODE}}}" in tb, "Dhammānulomapaccanīye"
    pt = re.search(r"Dhammānulomapaccanīye (\w+paṭṭhānaṃ)", (S.PALI_DIR / name).read_text(encoding="utf-8")).group(1)
    assert f"Dhammānulomapaccanīye {pt}" in ANULOMAPACCANIYA_TITLES, pt


# =================================================================================================================
# Count words and notes the anulomapaccanīya chapters share
# =================================================================================================================
AP_NUMBERS = {"ekūnavīsa": (19, "mười chín")}                    # termbase ekūnavīsa «mười chín» (S.VI_NUM 19)


def install_numbers():
    """The count words into the sample's tables (in memory only; the sample file is not touched), as 5-03."""
    for w, (n, vi) in AP_NUMBERS.items():
        assert S.VI_NUM.get(n, vi) == vi, (w, n)
        S.VI_NUM[n] = vi
        S.PALI_NUM.setdefault(w, n)


install_numbers()

_V = S.VARA
_FIVE = D._FIVE                                    # «Mục về sự cùng sinh, …, mục về sự hòa lẫn và mục về sự gắn liền»
_PAT = D._PAT                                      # «mục về sự tùy thuộc»
_CUT_SPV = T5._CUT_SPV                             # «Mục về sự cùng sinh… mục về sự gắn liền, mục hỏi đáp» (5-01)
_PV = _V["Pañhāvāro"]                              # «Mục hỏi đáp»
_VT = "nên được trình bày chi tiết"                # termbase vitthāretabbaṃ
_SAN = T5._SAN                                     # «Đã được tóm lược» (1-01 Saṃkhittaṃ)
_n = T5._n
AP_NOTES = {
    # «(Pañhāvāraṃ vitthāretabbaṃ.)»: termbase pañhāvāraṃ «mục hỏi đáp», vitthāretabbaṃ «nên được trình bày chi tiết»
    "(Pañhāvāraṃ vitthāretabbaṃ.)": f"({_PV} {_VT}.)",
    "(Pañhāvārampi vitthāretabbaṃ.)": f"({_PV} cũng {_VT}.)",                    # «-pi» «cũng» (5-01)
    "(Vitthāretabbaṃ.)": f"({cap(_VT)}.)",
    "(Paccanīyaṃ vitthāretabbaṃ.)": f"({S.MODES['Paccanīyaṃ']} {_VT}.)",          # termbase Paccanīyaṃ «chiều nghịch»
    # the five vāras (5-03's / 4-02's _FIVE) «cũng nên được trình bày chi tiết» (4-15's «… cũng nên …»)
    "(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi vitthāretabbaṃ.)":
        f"({_FIVE} cũng {_VT}.)",
    # «(Sahajātavārampi…pe… sampayuttavārampi pañhāvārampi sabbattha vitthāretabbaṃ)»: 5-01's _CUT_SPV with
    # sabbattha «ở mọi chỗ» (4-03's vara_note «cũng nên được trình bày chi tiết ở mọi chỗ»)
    "(Sahajātavārampi… sampayuttavārampi pañhāvārampi sabbattha vitthāretabbaṃ)":
        f"({_CUT_SPV} {T5._EVERY_VT})",
    "(Cha pañhā, saṃkhittaṃ.)": f"({cap(_n('cha'))} câu hỏi, {low(_SAN)}.)",       # 1-01 «(Sáu câu hỏi.)», «đã được tóm lược»
    # «(Xttikasadisaṃ.)»: 1-01's «(Giống như …)» with the triplet title (1-05 Saṃkiliṭṭhattikaṃ)
    "(Saṃkiliṭṭhasaṃkilesikattikasadisaṃ.)":
        f"(Giống như {low(N3.BY_KEY['sankilittha'].vi_title)}.)",
    # termbase Cittasamuṭṭhānarūpameva «chỉ có vật chất do tâm sinh ra», ekūnavīsati «mười chín», pañhā «câu hỏi»,
    # kātabbā «nên được làm»; vattati «vận hành» (the sample's vattanti); ettha «ở đây» (no termbase entry: reported)
    "(Cittasamuṭṭhānarūpameva ettha vattati, ekūnavīsati pañhā kātabbā.)":
        "(Ở đây chỉ có vật chất do tâm sinh ra vận hành, mười chín câu hỏi nên được làm.)",
    # «(Paccanīyaṃ vitthāretabbaṃ. Sahajātavārampi paccayavārampi vitthāretabbaṃ. …)»
    "(Sahajātavārampi paccayavārampi vitthāretabbaṃ.)":
        f"({_V['Sahajātavāro']} và {low(_V['Paccayavāro'])} cũng {_VT}.)",
    "(Nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisaṃ.)":
        f"({_V['Nissayavāro']}, {low(_V['Saṃsaṭṭhavāro'])} và {low(_V['Sampayuttavāro'])} cũng giống như {_PAT}.)",
    "(Pañhāvāre na sadisaṃ.)": f"(Trong {low(_PV)} thì không giống.)",
    "(mahābhūtā natthi)": "(không có các yếu tố cơ bản)",                        # termbase Natthi «không có»
}


def ap_vocab():
    return {"SLIPS": [], "INLINE_NOTES": dict(AP_NOTES), "NOTES": {}}


# =================================================================================================================
# The engine
# =================================================================================================================
class AnulomaPaccaniya(N3.Paccaniya):
    """A positive category (first slot) with a negated category (second slot): 5-03's Paccaniya with the positive
    members as slot members too; a surface that is a member of both sides is told by its slot (_slot_side)."""

    def __init__(self, tag, positives, negatives, vocab, name=None, titles=None, triplets=TRIPLETS, bare=None,
                 explain=(), lines=None):
        self.lines = dict(lines or {})
        tt = dict(ANULOMAPACCANIYA_TITLES)
        tt.update(titles or {})
        self.pos_members = list(positives)
        vocab = N3.G7.merge(ap_vocab(), vocab)
        super().__init__(tag, list(negatives), vocab, name=name, titles=tt, triplets=triplets,
                         positives=list(explain) + list(positives), bare=bare)
        self._ap_install()

    # «(Paccayavārepi hetuyā chabbīsa, ārammaṇe aṭṭhārasa…pe… avigate chabbīsa.)»: «Cả trong <mục>, …» with
    # 1-01's count line («Cả trong mục về sự làm điều kiện, trường hợp điều kiện gốc rễ có …»; the -pi is the vāra's, r12)
    VARA_COUNT_NOTE = re.compile(r"\((\w+vār)e(pi)? ([a-z]\w* \w+(?:[,…] ?.+)?\.?)\)")

    def _ap_install(self):
        T = self.T
        base_note = T.note_vi
        vara = {low(k)[:-1]: v for k, v in S.VARA.items()}              # «paccayavār» → «Mục về sự làm điều kiện»

        def note_vi(n):
            if n in T.NOTES or n in T.INLINE_NOTES:
                return base_note(n)
            m = self.VARA_COUNT_NOTE.fullmatch(n)
            if m and low(m.group(1)) in vara and T.is_count_sentence(m.group(3)):
                self.fired["vāra locative with a count in a note"] += 1
                cv = low(T.tr_count(m.group(3)))
                return f"({'Cả trong' if m.group(2) else 'Trong'} {low(vara[low(m.group(1))])}, {cv})"   # -pi: the vāra
            return base_note(n)

        self.note_vi = note_vi
        T.note_vi = note_vi
        # two modifiers cut before their noun («– vipākābyākataṃ kiriyābyākataṃ…pe…», ^7-63-3): 1-01's either-or «hay»
        base_clause = T.vara_clause

        def vara_clause(c):
            ws = c.strip().rstrip(PE).split()
            if len(ws) > 1 and all(w in T.MODS for w in ws):
                self.fired["two modifiers cut before their noun: «hay»"] += 1
                return " hay ".join(T.MODS[w] for w in ws) + (PE if c.strip().endswith(PE) else "")
            return base_clause(c)

        T.vara_clause = vara_clause

    # a Pañhāvāra sentence cut before its count line («… ārammaṇapaccayena paccayo… ārammaṇe nava, adhipatiyā upanissaye
    # nava.»): the sentence up to the cut, then 1-01's count line in lower case (as the vāras: «… sinh khởi do điều kiện
    # gốc rễ… trường hợp điều kiện gốc rễ có ba.»)
    PANHA_COUNT = re.compile(r"(.*\bpaccayo…) ?([a-zāīū]\w+ [^()…]*[^()]*?\.)((?: \([^()]*\))*)((?: \^\S+)?)")

    # «… hetupaccayā… satta pañhā.» / «…pe… satta pañhā.»: the case count named («bảy câu hỏi», 1-01's «(Sáu câu hỏi.)»)
    PANHA_N = re.compile(r"(.*…) ?(\w+) pañhā\.(.*)")

    def tr_line(self, p, ctx):
        bare = re.sub(r" \^\S+$", "", p)
        if bare in self.lines:                          # a hand-set line (the chapter's table: Pāli line → function)
            self.fired["line of the chapter's own table"] += 1
            return self.lines[bare](self, ctx) + p[len(bare):]
        m = self.PANHA_N.fullmatch(p.replace("…pe…", "…")) if not p.startswith("#") else None
        if m and low(m.group(2)) in S.PALI_NUM:
            self.fired["«… N pañhā.»: «N câu hỏi»"] += 1
            out = super().tr_line(m.group(1), ctx).rstrip() + f" {self.T.num_vi(low(m.group(2)))} câu hỏi."
            tail = m.group(3).strip()
            mm = re.fullmatch(r"(.*?)((?:\^\S+)?)", tail)
            if mm.group(1).strip():
                out += " " + super().tr_line(mm.group(1).strip(), ctx)
            return out + (" " + mm.group(2) if mm.group(2) else "")
        m = self.PANHA_COUNT.fullmatch(p.replace("…pe…", "…")) if not p.startswith("#") else None
        if m and self.T.is_count_sentence(m.group(2)) and self.T.is_loc(m.group(2).split()[0]):
            self.fired["count line after a cut Pañhāvāra sentence"] += 1
            out = super().tr_line(m.group(1), ctx).rstrip() + " " + low(self.T.tr_count(m.group(2)))
            if m.group(3).strip():
                out += " " + super().tr_line(m.group(3).strip(), ctx)
            return out + (" " + m.group(4).strip() if m.group(4).strip() else "")
        return super().tr_line(p, ctx)

    # --- the two slots: the POSITIVE category is the accusative (vāras) or the nominative of a Pañhāvāra sentence, the
    # NEGATED one the nominative of a vāra («… dhammo uppajjati») or the dative; the same surface («nahetu»: the pair's
    # second member «không phải là gốc rễ» / the negation of «hetu» «không phải loại gốc rễ») is told by its slot
    # (APPROVED §6 «by slot») --------------------------------------------------------------------------------------
    VARA_BEFORE = re.compile(r"dhammaṃ (?:paṭicca|sahajāto|paccayā|nissāya|saṃsaṭṭho|sampayutto)\b")

    def _side_maps(self):
        if getattr(self, "_maps", None):
            return self._maps
        se = P.SLOT_END
        out = {}
        for side, ms in (("pos", self.pos_members), ("neg", self.neg)):
            surf, amb = {}, set()
            for mb in ms:
                seen = {}
                for e, fs in mb.pforms.items():
                    for f in fs:
                        if e in se:
                            surf[low(f)] = (mb.tok, se[e])
                            seen.setdefault(low(f), set()).add(e)
                amb |= {f for f, es in seen.items() if len(es & {"aṃ", "o"}) == 2}
            alt = "|".join(TR.ci(f) for f in sorted(surf, key=len, reverse=True)) or r"(?!)"
            out[side] = (surf, amb, re.compile(rf"(?:{alt})(?!\w)"))
        self._maps = out
        return out

    def _slot_parse(self, text, side):
        """[(surface, token, ending)] when the whole slot text is members of one side (and «ca»), else None."""
        surf, amb, item = self._side_maps()[side]
        out, k = [], 0
        while k < len(text):
            if text[k] == " ":
                k += 1
                continue
            mm = item.match(text, k)
            if mm:
                f = low(mm.group(0))
                out.append((mm.group(0), *surf[f], f in amb or (f.endswith(" ca") and f[:-3] in amb)))
                k = mm.end()
                continue
            if out and re.match(r"ca(?!\w)", text[k:]):
                k += 2
                continue
            return None
        return out or None

    def _slot_side(self, m):
        dh = m.group(2)
        if dh in ("dhammaṃ", "dhammassa"):
            return "pos" if dh == "dhammaṃ" else "neg"
        after = m.string[m.end():]
        if re.match(r"(?: ca)? uppajj", after):
            return "neg"
        if re.match(r"[^.…]*?ssa(?: ca)?\b", after):                 # a dative follows: the Pañhāvāra's subject
            return "pos"
        before = m.string[:m.start()].rsplit(". ", 1)[-1]            # (a nominative cut by «…pe…» in a vāra sentence)
        return "neg" if self.VARA_BEFORE.search(before) else "pos"

    def _slot_sub(self, m):
        dh = m.group(2)
        acc = dh == "dhammaṃ"
        side = self._slot_side(m)
        other = "neg" if side == "pos" else "pos"
        # a fused nominative («Vipākadhammadhammo», its noun inside) directly before a dative list with its own
        # «dhammassa» («Vipākadhammadhammo navipākassa ca … dhammassa»): a category of its own, left to the member
        # rewrite; the list is the slot
        if dh == "dhammassa":
            surf, _, item = self._side_maps()["pos"]
            mm = item.match(m.group(1))
            if mm and low(mm.group(0)).endswith("dhammo"):
                rest = m.group(1)[mm.end():]
                if rest.strip() and not rest.startswith(" ca "):
                    self.fired["fused nominative before a dative list"] += 1
                    tok, _e = surf[low(mm.group(0))]
                    return (f"{self._keepcase(mm.group(0), tok)}o "
                            + self.slot_re.sub(self._slot_sub, f"{rest.lstrip()}{dh}"))
        found = self._slot_parse(m.group(1), side)
        if found is None:
            found = self._slot_parse(m.group(1), other)
            self.T.need(found, f"slot {m.group(0)!r}")
            self.fired[f"a member of the other side in the {side} slot (as written)"] += 1
        items = []
        for src, tok, e, amb in found:
            if amb:
                e = ("añca" if len(found) > 1 else "aṃ") if acc else ("assa" if dh == "dhammassa" else "o")
                self.fired["indeclinable member: case told by its noun"] += 1
            items.append((self._keepcase(src, tok), e))
        self.T.need(all((e in ("aṃ", "añca")) == acc for _, e in items), f"slot cases {m.group(0)!r}")
        self.fired["pair member in a slot"] += 1
        if len(items) == 1:
            tok, e = items[0]
            return f"{tok}{e} {dh}"
        if acc:
            return " ".join(f"{tok}añca" for tok, _ in items) + f" {dh}"
        return " ".join(f"{tok}{e} ca" for tok, e in items) + f" {dh}"


# =================================================================================================================
# notes-rails-<N>.md for an anulomapaccanīya chapter
# =================================================================================================================
def ap_notes(E, name, title, vocab, extra=(), reused=(), setter=False, examples=()):
    T = E.T
    out = [f"# pi-7 rails {title}: " + ("a positive category with a negated category (setter for the "
                                         "anulomapaccanīya chapters 5-09 … 5-14)" if setter else
                                         "positive and negated members and new strings"), "",
           f"Generated by build_rails_{name[:4]}_vi.py (do not edit by hand). Format: Pāli = tiếng Việt. Every frame is "
           "1-01's, every slot 1-02's (Triplet), the pair machinery 3-01's (Pair), the triplet members and the join "
           "4-02's (Dukatika), the engine 4-15's (Tikaduka) as 5-03's Paccaniya (the negated categories «không phải "
           "loại X»); " + ("this file sets the anulomapaccanīya family: the positive members in the first slot, the "
                           "negated members in the second, and the titles." if setter else
                           "this file lists the chapter's members and own strings.")]
    if setter:
        out += ["", "Later anulomapaccanīya chapters: `A9 = importlib (spec_from_file_location) of "
                "rails\\build_rails_5-09_vi.py`; `E = A9.AnulomaPaccaniya(tag, positives, negatives, vocab, name=NAME, "
                "titles={…})` with positives `A9.pos_tmember(td, tm)` / `A9.POS_TRIPLETS[td.key]` (the 66 positive "
                "triplet members) or `A9.pos_pm(key, pm)` (a finished pair member), negatives 5-03's "
                "`N3.NEG_TRIPLETS` / 5-04's `neg_of` / 5-05 … 5-08's negated combined members; `A9.check_titles(E, "
                "NAME)` before the run; `E.run(NAME, 'adh-<N>', notes_path, lambda e: A9.ap_notes(e, NAME, title, "
                "vocab, extra, reused), reused)`. Exposed: N3 (5-03), pos_tmember, POS_TRIPLETS, POS_BY_KEY, pos_pm, "
                "AP_MODE, ANULOMAPACCANIYA_TITLES, check_titles, AnulomaPaccaniya, ap_notes."]

    def row(p, v):
        out.append(f"{p} = {v}")

    def h(t):
        out.extend(["", f"## {t}", ""])

    if setter:
        h("The anulomapaccanīya pattern (THE FAMILY)")
        row("Xaṃ dhammaṃ paṭicca naYo dhammo uppajjati hetupaccayā", "«Tùy thuộc vào hiện tượng X mà hiện tượng không "
            "phải loại Y sinh khởi do điều kiện gốc rễ» (1-01's frame; X the finished positive member, «không phải "
            "loại Y» 5-03's neg_vi)")
        row("Xo dhammo naYassa dhammassa hetupaccayena paccayo.", "«Hiện tượng X làm điều kiện bằng điều kiện gốc rễ "
            "cho hiện tượng không phải loại Y.» (1-01's Pañhāvāra frame)")
        row("Dhammānulomapaccanīye tikapaṭṭhānaṃ (termbase Dhammānulomapaccanīye)",
            f"{ANULOMAPACCANIYA_TITLES['Dhammānulomapaccanīye tikapaṭṭhānaṃ']} (5-03's «… trong chiều nghịch theo "
            "hiện tượng» with the termbase mode)")
        for k, v in ANULOMAPACCANIYA_TITLES.items():
            row(k, v)
        for p_, v in examples:
            row(p_, v)
    h("Positive categories (first slot; every positive member of the chapter)")
    for mb in E.pos_members:
        fs = mb.pforms.get("o") or next(iter(mb.pforms.values()))
        p_ = fs[0] if fs[0].endswith("dhammo") else f"{fs[0]} dhammo"
        row(p_, cap(E.cat(mb.key)))
    h("Negated categories (second slot; every negated member of the chapter)")
    for mb in E.neg:
        fs = mb.pforms.get("o") or next(iter(mb.pforms.values()))
        p_ = fs[0] if fs[0].endswith("dhammo") else f"{fs[0]} dhammo"
        row(f"{p_} (positive «{mb.pos_vi}»)", cap(E.cat(mb.key)))
    h("The vāra frames (examples)")
    m0, m1 = E.pos_members[0], E.neg[0]
    pa, pb = m0.pforms["aṃ"][0], m1.pforms["o"][0]
    for verb in T.VARA_LEAD:
        p = f"{cap(m0.tok)}aṃ dhammaṃ {verb} {m1.tok}o dhammo uppajjati hetupaccayā"
        row(f"{cap(pa)} dhammaṃ {verb} {pb} dhammo uppajjati hetupaccayā", E.flow(p))
    row(f"{cap(m0.pforms['o'][0])} dhammo {m1.pforms['assa'][0]} dhammassa hetupaccayena paccayo.",
        T.tr_panha_line_sentence(f"{cap(m0.tok)}o dhammo {m1.tok}assa dhammassa hetupaccayena paccayo."))
    labels = {"NOTES": "note", "INLINE_NOTES": "note", "ACC_OBJ": "narrative object", "HEADINGS": "heading",
              "EXACT": "sentence", "CLAUSES": "clause", "PLEX": "noun phrase"}
    h("New strings of the chapter")
    for key in ("NOTES", "INLINE_NOTES", "CLAUSES", "PLEX", "ACC_OBJ", "EXACT", "HEADINGS"):
        for k, v in vocab.get(key, {}).items():
            if key == "INLINE_NOTES" and (k in N3.PACCANIYA_NOTES or k in N3.SHARED_NOTES):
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
    row("1-01 SLIPS, 1-02's negated-run expansion, 2-07's GROUP_SLIPS, 3-01's, 4-02's, 4-15's and 5-03's SLIPS",
        "applied unchanged where they occur")
    if reused:
        h("Reuse from pi-1 … pi-6 and the finished chapters (asserted)")
        for p_, v, bk in reused:
            row(f"{p_} ({bk if not bk.isdigit() else 'pi-' + bk})", v)
    out.append("")
    return "\n".join(out)


# =================================================================================================================
# Chapter 5-09-anulomapaccaniya-tika
# =================================================================================================================
NAME = "5-09-anulomapaccaniya-tika.md"
POSITIVES = [mb for td in TRIPLETS for mb in POS_TRIPLETS[td.key]]
NEGATIVES = [mb for td in TRIPLETS for mb in N3.NEG_TRIPLETS[td.key]]

VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]),
    "INLINE_NOTES": {},
    "NOTES": {},
    # «– sukhāya vedanāya sampayutte khandhe paṭicca sukhavedanā cittasamuṭṭhānañca rūpaṃ» (^7-63-12): 1-01's
    # khandhe «các khối» with 1-02's member; sukhavedanā «cảm giác dễ chịu» (1-02's sukhāya vedanāya; no termbase
    # entry: reported)
    "FIXED_NP": {"sukhavedanā": "cảm giác dễ chịu"},
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-09.md"
EXTRA = [
    ("Notes the family shares (AP_NOTES) and frames of the engine", [(k, v) for k, v in AP_NOTES.items()] + [
        ("(Xvārepi hetuyā N, … avigate N.) (a count in a note after a vāra locative)", "4-15's «Trong <mục>, … cũng có …» "
         "with 1-01's count line (AnulomaPaccaniya.VARA_COUNT_NOTE)"),
        ("– vipākābyākataṃ kiriyābyākataṃ…pe… (^7-63-3; two modifiers cut before their noun)", "1-01's either-or «hay»: "
         "«không xác định về mặt đạo đức thuộc quả của nghiệp hay không xác định về mặt đạo đức mang tính chức năng…»"),
        ("ekūnavīsa (19; AP_NUMBERS)", "mười chín (termbase)"),
        ("sukhavedanā cittasamuṭṭhānañca rūpaṃ (^7-63-12)", "cảm giác dễ chịu và vật chất do tâm sinh ra"),
    ]),
    ("Termbase gaps (reported)", [
        ("sukhavedanā (^7-63-12)", "no entry; «cảm giác dễ chịu» (1-02's sukhāya vedanāya)"),
        ("ettha vattati (^7-63-4)", "no entry; «ở đây … vận hành» (the sample's vattanti «vận hành»)"),
        ("Pañhāvāre na sadisaṃ. (^7-63-31)", "no entry for sadisaṃ; «Trong mục hỏi đáp thì không giống.»"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Naanidassanaappaṭigho dhammo naanidassanasappaṭighassa ca naanidassanaappaṭighassa ca … (^7-63-51, fifth sentence)",
         "a negated first member where the other five sentences have «Anidassanaappaṭigho»: translated as written"),
        ("(… sabbattha vitthāretabbaṃ). (^7-63-35)", "the full stop after the bracket: kept"),
        ("paccayo …. (^7-63-10)", "stray space before the cut dropped"),
        ("namaggādhipati ca (^7-63-44)", "short i; 2-11's member maggādhipatī, the same Vietnamese"),
    ]),
]


def make_engine():
    E = AnulomaPaccaniya("5-09", POSITIVES, NEGATIVES, VOCAB, name=NAME, titles=N3.chapter_titles(NAME))
    check_titles(E, NAME)
    return E


def examples():
    out = []
    for key in ("kusala_kusala", "vipaka_vipaka", "vedana_sukha", "ajjhatta_bahiddha"):
        mb = POS_BY_KEY["p" + key]
        out.append((f"{mb.pforms['aṃ'][0]} dhammaṃ (positive, first slot)", cap(f"hiện tượng {mb.vi}")))
    return out


def notes_md(E):
    return ap_notes(E, NAME, "5-09-anulomapaccaniya-tika", VOCAB, EXTRA, REUSED, setter=True, examples=examples())


def main():
    E = make_engine()
    E.run(NAME, "adh-5-09", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
