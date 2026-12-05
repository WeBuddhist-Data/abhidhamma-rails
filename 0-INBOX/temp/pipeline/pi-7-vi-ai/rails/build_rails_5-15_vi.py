"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-15-paccaniyanuloma-tika, the PACCANĪYĀNULOMA SETTER (a negated
category with a positive category: «Nakusalaṃ dhammaṃ paṭicca akusalo dhammo uppajjati hetupaccayā»; 5-16 … 5-20
import it).

Built on build_rails_5-05_vi → 5-04 → 5-03 (the negated-category setter: Paccaniya, neg_vi, NEG_TRIPLETS, NEG_PAIRS,
neg_both; importlib, read-only), itself 4-15's / 4-02's / 3-01's / 1-02's engine running every body frame of 1-01.
This file adds what the paccanīyānuloma family needs:

  * ROLE (Paccaniyanuloma._role)     the two categories told by their slot: the basis (accusative «… dhammaṃ paṭicca»;
                                     nominative subject of a Pañhāvāra sentence) is the NEGATED category (5-03 … 5-08's
                                     «không phải loại X»), what arises (nominative before «uppajjati») or is conditioned
                                     («… dhammassa») the POSITIVE category (the finished positive chapters' member). So
                                     «Nadassanena pahātabbaṃ dhammaṃ paṭicca nadassanena pahātabbo dhammo» = «Tùy thuộc
                                     vào hiện tượng không phải loại cần dứt bỏ … mà hiện tượng không cần dứt bỏ …»
                                     (APPROVED §6 «by slot»). A surface known only in the other role fails the build
                                     unless the chapter lists it (as_written)
  * pos_tmember / POS_TRIPLETS       the positive triplet members (4-02's TRIPLETS, byte-identical)
  * pos_pair_member(title, side)     the positive pair members (5-04's POS: the finished pair chapters' members)
  * pos_both(a, b)                   a positive combined category: 4-02's join «<a>, <b>»
  * occurring(members, text)         the members whose Pāli occurs in the chapter
  * PACCANIYANULOMA_TITLES           «Dhammapaccanīyānulome tikapaṭṭhānaṃ» (duka-, dukatika-, tikaduka-, tikatika-,
                                     dukaduka-) = «Các quan hệ điều kiện theo … trong chiều nghịch rồi thuận theo hiện
                                     tượng» (termbase Dhammapaccanīyānulome); «… niṭṭhitaṃ.» = «… đã hoàn tất.»
  * heading_numbered / pn_titles     the numbered group headings
  * PN_NOTES / PN_NUMBERS / pn_vocab the notes and count words this family adds
  * Paccaniyanuloma(tag, members, vocab, name, titles, positives, bare, as_written)
                                     the engine; check_titles(E, name); pn_notes(E, …) writes notes-rails-<N>.md
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_5-15_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-15_vi.py --brief a b w (debug: Vietnamese lines a … b, cut to w characters)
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


N5 = _load("build_rails_5-05_vi.py", "build_rails_5_05_vi__pn")      # 5-05 → 5-04 → 5-03 (read-only)
N4 = N5.N4
N3 = N4.N3
P, D, K, T5, D5 = N3.P, N3.D, N3.K, N3.T5, N3.D5
TRIPLETS = N3.TRIPLETS
BY_KEY = N3.BY_KEY


def pali_text(name):
    return (S.PALI_DIR / name).read_text(encoding="utf-8")


# =================================================================================================================
# The positive members (a positive category in a slot)
# =================================================================================================================
def pos_slot(key, vi, forms, dhamma_end=False):
    """A positive member rewritten only in a slot (an explanation clause stays 1-01's / 1-02's); dhamma_end: a member
    ending on «dhamma» («vipākadhammadhammo uppajjati», no separate «dhammo») is rewritten everywhere, as 5-03 rewrites
    «navipākadhammadhammo»."""
    forms = {e: list(dict.fromkeys(fs)) for e, fs in forms.items() if fs}
    mb = P.PM(f"pos_{key}", f"xpos_{key}", vi, forms, slot_only=True, extra=forms if dhamma_end else None)
    mb.pos_vi = vi
    mb.dhamma_end = dhamma_end
    return mb


def pos_tmember(td, tm):
    """A positive triplet member (4-02's TMember, its Vietnamese from the finished triplet builder, byte-identical):
    «akusalo dhammo» = «hiện tượng bất thiện», «sukhāya vedanāya sampayutto» = «gắn liền với cảm giác dễ chịu»."""
    mb = pos_slot(f"{td.key}_{tm.key}", tm.vi, {e: list(tm.forms(e)) for e in N3.ENDS}, tm.stem.endswith("dhamm"))
    mb.td, mb.tm = td, tm
    return mb


POS_TRIPLETS = {td.key: [pos_tmember(td, tm) for tm in td.members] for td in TRIPLETS}
POS_BY_KEY = {mb.key: mb for ms in POS_TRIPLETS.values() for mb in ms}


def pos_pair_member(title, side, extra=None):
    """A positive pair member (5-04's POS: the finished pair chapter's member, byte-identical): «hetu» «là gốc rễ»,
    «nahetu» «không phải là gốc rễ», «nadassanena pahātabbo» «không cần dứt bỏ bằng sự thấy chân lý»; extra = surfaces
    written otherwise in the Pāli."""
    pm = getattr(N4.POS[title], side)
    f = N3.pos_forms(pm)
    for e, fs in (extra or {}).items():
        f[e] = f.get(e, []) + list(fs)
    mb = pos_slot(f"{N4._slug(title)}_{side}", pm.vi, f)
    mb.title, mb.side = title, side
    return mb


def pos_both(a, b, key=None):
    """A positive combined category: two positive members after one noun in the Pāli order, 4-02's join «<a>, <b>»
    («hetu kusalo» «là gốc rễ, thiện»; a combination of two pairs «nahetu sahetuko» «không phải là gốc rễ, có gốc rễ»,
    user decision D8); a slot list puts its «ca» on the second word."""
    f = {e: [f"{x} {y}" for x in a.pforms.get("aṃ" if e == "añca" else e, []) for y in b.pforms.get(e, [])]
         for e in N3.SLOT_ENDS}
    mb = pos_slot(key or f"{a.key[4:]}__{b.key[4:]}", D.combined_vi(a.vi, b.vi), f, getattr(b, "dhamma_end", False))
    mb.parts = (a, b)
    return mb


def occurring(members, text):
    """The members with at least one Pāli surface in the text (a whole word run; case as the text's)."""
    t = " " + re.sub(r"[^\w]+", " ", text.lower()) + " "
    return [mb for mb in members if any(f" {f} " in t for f in mb.surfaces())]


# =================================================================================================================
# Titles, numbers and notes of the family
# =================================================================================================================
_MODE = "chiều nghịch rồi thuận theo hiện tượng"            # termbase Dhammapaccanīyānulome
PACCANIYANULOMA_TITLES = {f"Dhammapaccanīyānulome {low(k)}": f"{v} trong {_MODE}"
                          for k, v in S.PATTHANA_TITLES.items()}
PN_CLOSINGS = {f"{k} niṭṭhitaṃ.": f"{v} đã hoàn tất." for k, v in PACCANIYANULOMA_TITLES.items()}
PN_NUMBERS = {"dvāvīsa": (22, "hai mươi hai")}               # (S.VI_NUM 22; S.PALI_NUM has dvāvīsati, bāvīsa)


def install_numbers():
    for w, (n, vi) in PN_NUMBERS.items():
        assert S.VI_NUM.get(n, vi) == vi, (w, n)
        S.VI_NUM[n] = vi
        S.PALI_NUM.setdefault(w, n)


install_numbers()
_V = S.VARA
_PV = _V["Pañhāvāro"]
PN_NOTES = {
    # 4-15's «(Sahajātavārampi… sampayuttavārampi vitthāretabbaṃ.)» «… cũng nên được trình bày chi tiết.» with one vāra
    "(Pañhāvārampi vitthāretabbaṃ.)": f"({_PV} cũng nên được trình bày chi tiết.)",
    "(Pañhāvāraṃ vitthāretabbaṃ.)": f"({_PV} nên được trình bày chi tiết.)",      # (5-05 «… evaṃ …» without evaṃ)
}


def heading_numbered(text):
    """The numbered group headings of the family: «1-2. Paṭiccavārādi» (termbase Paṭiccavārādi), «3-6.
    Paccayavārādi» («Mục về sự làm điều kiện và các mục khác», termbase Paccayavāro with «… và các mục khác» as
    Paṭiccavārādi), «12-16. Parittattikādi» («Bộ ba về những gì hạn hẹp và các mục khác», 5-05's «Xādittikāni»),
    «18-19. Atītattikadvayaṃ» («Cặp bộ ba về những gì thuộc quá khứ», termbase atītattikadvayaṃ); None if not one."""
    m = re.fullmatch(r"(\d+(?:-\d+)*\.) (\w+)", text)
    if not m:
        return None
    n, w = m.groups()
    if w == "Paṭiccavārādi":
        return f"{n} {cap(K.TB_PATICCADI)}"
    if w == "Paccayavārādi":
        return f"{n} {_V['Paccayavāro']} và các mục khác"
    if mm := re.fullmatch(r"(\w+?)ttik(ādi|advayaṃ)", w):
        st = low(mm.group(1))
        if st in T5.HEAD_SHORT:
            vt = BY_KEY[T5.HEAD_SHORT[st]].vi_title
            return f"{n} {cap(vt)} và các mục khác" if mm.group(2) == "ādi" else f"{n} Cặp {vt}"
    return None


def pn_titles(name, *title_fns):
    """Every triplet heading (5-03's chapter_titles), numbered group heading and combined heading (title_fns) of a
    chapter file."""
    tt = N3.chapter_titles(name)
    for ln in pali_text(name).splitlines():
        if ln.startswith("#"):
            t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
            for fn in (heading_numbered,) + title_fns:
                v = fn(t)
                if v:
                    tt[t] = v
                    break
    return tt


def pn_vocab():
    return {"SLIPS": [], "INLINE_NOTES": dict(PN_NOTES), "NOTES": {}}


# =================================================================================================================
# The engine
# =================================================================================================================
class Paccaniyanuloma(N3.Paccaniya):
    """5-03's Paccaniya with the paccanīyānuloma titles and closings, the ROLE of a slot (_role) and two line frames: a
    vāra's count line «Saṃsaṭṭhavāre hetuyā nava…» («Trong mục về sự hòa lẫn, trường hợp …», 3-01's Sahajātavārepi
    «Trong …») and an editor's query «{hetuyā aṭṭha?}» («[phải chăng trường hợp điều kiện gốc rễ có tám?]», the bracket
    translated as the style's editorial notes)."""

    def __init__(self, tag, members, vocab, name=None, titles=None, positives=(), bare=None, as_written=()):
        self.as_written = {low(x) for x in as_written}
        self.written = []
        tt = dict(PACCANIYANULOMA_TITLES)
        tt.update(titles or {})
        super().__init__(tag, members, N3.G7.merge(pn_vocab(), vocab), name=name, titles=tt,
                         positives=positives, bare=bare)
        for k, v in PN_CLOSINGS.items():                   # (3-01's Pair builds the closings from the titles)
            assert self.closings.get(k) == v, k
        # a positive surface that is the same in two slot cases (the indeclinable «bahiddhā»): told by its noun, as
        # 5-03 does for «nabahiddhā»
        for mb in self.positives:
            seen = {}
            for e, fs in mb.pforms.items():
                for f in fs:
                    seen.setdefault(low(f), set()).add(e)
            for f, es in seen.items():
                if len(es & {"aṃ", "o"}) == 2:
                    self.ambig[f] = mb

    def _build_rewrites(self):
        super()._build_rewrites()
        self.role_surf = {}
        for role, ms in (("neg", self.neg), ("pos", self.positives)):
            d, vis = {}, {}
            for mb in ms:
                for f, e in mb.surfaces().items():
                    assert vis.setdefault(f, mb.vi) == mb.vi, f"{role} surface {f!r} names two categories"
                    d[f] = (mb.tok, P.SLOT_END[e])
            self.role_surf[role] = d

    VERB_BEFORE = re.compile(r"(?<!\w)(?:paṭicca|sahajāto|paccayā|nissāya|saṃsaṭṭho|sampayutto)\s*$", re.I)

    def _role(self, m):
        dh = m.group(2)
        if dh in ("dhammaṃ", "dhammassa"):
            return "neg" if dh == "dhammaṃ" else "pos"
        if self.VERB_BEFORE.search(m.string[:m.start()]) or m.string[m.end():].lstrip().startswith("uppajj"):
            return "pos"
        return "neg"

    def _slot_sub(self, m):
        """5-03's slot rewrite with the member of the slot's role (a surface listed in as_written: the other role's)."""
        dh = m.group(2)
        acc = dh == "dhammaṃ"
        role = self._role(m)
        found = list(self.slot_item.finditer(m.group(1)))
        items = []
        for mm in found:
            f = low(mm.group(0))
            hit = self.role_surf[role].get(f)
            if hit is None:
                other = "pos" if role == "neg" else "neg"
                hit = self.role_surf[other].get(f)
                self.T.need(hit is not None and f in self.as_written, f"{role} slot holds {f!r}")
                self.fired[f"as written: a {other} member in a {role} slot"] += 1
                self.written.append((role, f))
            tok, e = hit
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

    VARE_COUNT = re.compile(r"(\w+)vāre (hetuyā .*)")
    QUERY = re.compile(r" \{([^{}()]+)\?\}")

    def tr_line(self, p, ctx):
        m = self.VARE_COUNT.fullmatch(p)
        if m and f"{m.group(1)}vāro" in _V:
            self.fired["count line of a vāra: «Trong mục …, trường hợp …»"] += 1
            rest = super().tr_line(cap(m.group(2)), ctx)
            return f"Trong {low(_V[m.group(1) + 'vāro'])}, {low(rest)}"
        q = self.QUERY.search(p)
        if q and not p.startswith("#"):
            self.fired["editor's query «{… ?}»"] += 1
            inner = self.T.tr_count(cap(q.group(1))).rstrip(".")
            out = super().tr_line(p[:q.start()] + p[q.end():], ctx)
            mm = re.fullmatch(r"(.*?)\.((?: \^\S+)?)", out)
            self.T.need(mm is not None, f"query line {p!r}")
            return f"{mm.group(1)} [phải chăng {low(inner)}?].{mm.group(2)}"
        out = super().tr_line(p, ctx)
        # «… paccayo. Ekaṃ. Hetuyā ekaṃ.»: a count as its own sentence inside a Pañhāvāra line («Có một.», 5-03's COUNT_END)
        if re.search(r"\. [Ee]kaṃ\. ", p) and ". có một. " in out:
            self.fired["count as its own sentence inside a Pañhāvāra line: «Có một.»"] += 1
            out = out.replace(". có một. ", ". Có một. ")
        return out

    def check_extra(self, segs):
        super().check_extra(segs)
        probs = []
        words = sorted({w for mb in self.positives for fs in mb.pforms.values() for f in fs for w in f.split()},
                       key=len, reverse=True)
        left = re.compile(r"(?<!\w)(?:" + "|".join(re.escape(w) for w in words) + r")(?!\w)", re.I)
        for k, ln in enumerate((x for s in segs for x in s), 1):
            body = re.sub(r" ?\[(?:dị bản|khác chính tả)[^\]]*\]", "", re.sub(r"\^\S+$", "", ln))
            if left.search(body) or re.search(r"xpos_|xna|(?:vārādi|ttikādi|dvayaṃ|niṭṭhitaṃ)\b", body):
                probs.append(f"line {k}: Pāli word left: {body[:90]!r}")
        assert not probs, "\n".join(probs[:40])


def check_titles(E, name):
    """The triplet titles and the paccanīyānuloma title against the locked termbase."""
    tb = TERMBASE.read_text(encoding="utf-8")
    for td in E.triplets:
        assert f": {td.vi_title}}}" in tb, f"triplet title {td.vi_title!r} not in the termbase"
    assert f": {_MODE}}}" in tb, "Dhammapaccanīyānulome"
    pt = re.search(r"Dhammapaccanīyānulome (\w+paṭṭhānaṃ)", pali_text(name)).group(1)
    assert f"Dhammapaccanīyānulome {pt}" in PACCANIYANULOMA_TITLES, pt


def pn_notes(E, name, title, vocab, extra=(), reused=(), setter=False):
    """notes-rails-<N>.md: 5-03's paccaniya_notes with the family's header, the positive members and the two roles."""
    T = E.T
    body = N3.paccaniya_notes(E, name, title, vocab, (), reused).split("\n")
    out = [f"# pi-7 rails {title}: " + ("the paccanīyānuloma pattern (setter for 5-16 … 5-20)" if setter else
                                         "paccanīyānuloma members and new strings"), "",
           f"Generated by build_rails_{name[:4]}_vi.py (do not edit by hand). Format: Pāli = tiếng Việt. Every frame is "
           "1-01's, every slot 1-02's, the negated members 5-03 / 5-04's («không phải loại X»), the positive members the "
           "finished positive chapters', the joins 4-02's «, »; the role of a slot (negated basis, positive category "
           "arising) is 5-15's."]
    if setter:
        out += ["", "Later chapters: `PN = importlib (spec_from_file_location) of rails\\build_rails_5-15_vi.py`; "
                "`E = PN.Paccaniyanuloma(tag, negated members, vocab, name=NAME, titles=PN.pn_titles(NAME, …), "
                "positives=[…], as_written={…})`; `PN.check_titles(E, NAME)`; `E.run(NAME, 'adh-<N>', notes_path, lambda e: "
                "PN.pn_notes(e, NAME, title, VOCAB, EXTRA, REUSED), REUSED)`. Exposed: pos_slot, pos_tmember, POS_TRIPLETS, "
                "POS_BY_KEY, pos_pair_member, pos_both, occurring, PACCANIYANULOMA_TITLES, PN_CLOSINGS, "
                "PN_NUMBERS, PN_NOTES, heading_numbered, pn_titles, pn_vocab, Paccaniyanuloma (_role, as_written), "
                "check_titles, pn_notes; N3 / N4 / N5 = the 5-03 / 5-04 / 5-05 builders it loads.",
                "", "## The roles of the slots (THE PATTERN)", "",
                "Xaṃ dhammaṃ paṭicca … (the basis; accusative) = the negated category «hiện tượng không phải loại X»",
                "… Xo dhammo uppajjati (what arises) = the positive category «hiện tượng X»",
                "Xo dhammo Yassa dhammassa … paccayo (Pañhāvāra) = X negated («không phải loại X»), Y positive",
                "Nadassanena pahātabbaṃ dhammaṃ paṭicca nadassanena pahātabbo dhammo (the same word in both roles) = «… hiện "
                "tượng không phải loại cần dứt bỏ bằng sự thấy chân lý mà hiện tượng không cần dứt bỏ bằng sự thấy chân "
                "lý …» (APPROVED §6, by slot)"]
    start = next(i for i, x in enumerate(body) if x.startswith("## Negated categories"))
    stop = next(i for i, x in enumerate(body) if x.startswith("## The vāra frames"))
    out += ["", *body[start:stop]]
    out += ["## Positive categories (every member of the chapter)", ""]
    for mb in E.positives:
        f = (mb.pforms.get("o") or next(iter(mb.pforms.values())))[0]
        out.append(f"{f if f.endswith('dhammo') else f + ' dhammo'} = {cap(E.cat(mb.key))}")
    out += ["", "## The vāra frames (examples)", ""]
    n, q = E.neg[0], E.positives[0]
    for verb in T.VARA_LEAD:
        out.append(f"{cap(n.pforms['aṃ'][0])} dhammaṃ {verb} {q.pforms['o'][0]} dhammo uppajjati hetupaccayā = "
                   + E.flow(f"{cap(n.tok)}aṃ dhammaṃ {verb} {q.tok}o dhammo uppajjati hetupaccayā"))
    if n.pforms.get("o") and q.pforms.get("assa"):
        out.append(f"{cap(n.pforms['o'][0])} dhammo {q.pforms['assa'][0]} dhammassa hetupaccayena paccayo. = "
                   + T.tr_panha_line_sentence(f"{cap(n.tok)}o dhammo {q.tok}assa dhammassa hetupaccayena paccayo."))
    if setter:
        out += ["", "## Notes, headings and numbers of the family", ""]
        out += [f"{k} = {v}" for k, v in {**PN_NOTES, **PACCANIYANULOMA_TITLES}.items()]
        out += [f"{k} ({n_}) = {v}" for k, (n_, v) in PN_NUMBERS.items()]
        out += ["Paccayavārādi = Mục về sự làm điều kiện và các mục khác (no termbase entry; Paccayavāro + Paṭiccavārādi)",
                "Saṃsaṭṭhavāre hetuyā nava…pe… = Trong mục về sự hòa lẫn, trường hợp điều kiện gốc rễ có chín…",
                "{hetuyā aṭṭha?} = [phải chăng trường hợp điều kiện gốc rễ có tám?]"]
    if E.written:
        out += ["", "## A member of the other role, as written in the Pāli", ""]
        out += sorted({f"{f} ({r} slot) = kept as written" for r, f in E.written})
    rest = next(i for i, x in enumerate(body) if x.startswith("## New strings of the chapter"))
    out += ["", *body[rest:]]
    for sec, rows in extra:
        out += [f"## {sec}", ""] + [f"{a} = {b}" for a, b in rows] + [""]
    return "\n".join(out)


# =================================================================================================================
# Chapter 5-15-paccaniyanuloma-tika
# =================================================================================================================
NAME = "5-15-paccaniyanuloma-tika.md"
MEMBERS = [mb for td in TRIPLETS for mb in N3.NEG_TRIPLETS[td.key]]
POSITIVES = [mb for td in TRIPLETS for mb in POS_TRIPLETS[td.key]]
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"(?<=dve khandhe paṭicca dve khandhā) nakusalaṃ dhammaṃ paṭicca", ". Nakusalaṃ dhammaṃ paṭicca",
         "missing full stop before the next head (^7-69-1), rendered as meant"),
    ],
    "INLINE_NOTES": {},
    "NOTES": {},
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-15.md"
EXTRA = [
    ("Unsure Pāli (translated as written)", [
        ("Nevadassanena nabhāvanāya pahātabbaṃ dhammaṃ paṭicca … (^7-69-16)", "a positive basis (expected "
         "Nanevadassanena): «Tùy thuộc vào hiện tượng không cần dứt bỏ …» as written"),
        ("dve khandhe paṭicca dve khandhā nakusalaṃ dhammaṃ paṭicca … (^7-69-1)", "full stop missing: supplied"),
        ("Akusalaṃ ekaṃ khandhaṃ paṭicca … (^7-69-1)", "an explanation after a full stop (no «–»): a sentence of its own"),
        ("hetuyā dasa {hetuyā aṭṭha?} (^7-69-24)", "an editor's query: «[phải chăng trường hợp điều kiện gốc rễ có tám?]»"),
        ("Pañhāvāra sentences under «1-7. Paṭiccavārādi» (^7-69-26)", "kept"),
    ]),
]


def make_engine():
    E = Paccaniyanuloma("5-15", MEMBERS, VOCAB, name=NAME, titles=pn_titles(NAME), positives=POSITIVES,
                        as_written={"nevadassanena nabhāvanāya pahātabbaṃ"})
    check_titles(E, NAME)
    return E


def notes_md(E):
    return pn_notes(E, NAME, "5-15-paccaniyanuloma-tika", VOCAB, EXTRA, REUSED, setter=True)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-15", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
