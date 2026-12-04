"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 3-01-hetugocchaka, the PAIR-FAMILY SETTER (duka / gocchaka).

Every later pair chapter (3-02 … 4-01) and the combined chapters import this file (importlib: the name contains "-")
and build their own engine:

    P = importlib … build_rails_3-01_vi.py
    E = P.Pair("3-02", [P.PairDef("Sappaccayadukaṃ", "những gì có điều kiện", a, b), …], vocab)
    E.run("3-02-culantaraduka.md", "adh-3-02", notes_path, notes_fn, reused)

The engine is 1-02's Triplet (build_rails_1-02_vi, read-only, importlib), which runs every body frame of 1-01 in a
private instance; this file plugs the PAIR MEMBERS into the same slots:

  * a_member(key, stem, vi)         a regular a-stem member (sahetuk-, hetusampayutt- …): the Pāli forms are used as
                                    they stand (1-02's Member)
  * aa_member(key, stem, vi)        an a-stem member rewritten to its token (sappaccay-, sanidassan- …), so that the
                                    two members of a pair joined before a noun become one pseudo member «A và B»
                                    (Pair.joins: «sanidassanañca anidassanañca cittasamuṭṭhānañca rūpaṃ»)
  * MATTER                          a member on a matter phrase: «vật chất do tâm sinh ra <member>» (1-02 / 2-17 order)
  * u_member(key, stem, vi, slot_only)
                                    a u-stem member (hetu / nahetu): every form is rewritten to a private token
                                    «x<key>» + an a-stem ending before parsing (hetuṃ → xhetuaṃ, hetū → xhetuā …), so
                                    1-02's slot machinery takes it unchanged; slot_only: the member is rewritten only
                                    in a category slot (before dhammaṃ / dhammo / dhammā / dhammassa), elsewhere the
                                    word is the plain noun («hetuṃ paṭicca» = «tùy thuộc vào gốc rễ»)
  * i_member(key, stem, vi)         an i-stem member (rūpī / arūpī)
  * fused(key, vi, slot, mods)      a fused member of two words («hetu ceva sahetuko ca», «sahetuko ceva na ca hetu»,
                                    «nahetu sahetuko» …): its surface forms listed per ending
  * PairDef(title, topic, a, b)     one pair: heading «Bộ đôi về <topic>» (pair_title), closing «… đã hoàn tất.»
  * pair_title(topic) / gocchaka_title(topic)
                                    «Bộ đôi về X» / «Nhóm về X» (termbase Hetudukaṃ «bộ đôi về gốc rễ», Hetugocchakaṃ
                                    «nhóm về gốc rễ»); a pair title is a heading WITHOUT italics; the italic «*Hetudukaṃ*»
                                    of a count group stays 1-01's «Bộ đôi khởi đầu bằng điều kiện gốc rễ»
  * the fused Vietnamese members    «vừa là X vừa có X» (hetu ceva sahetuko ca), «có X nhưng không phải là X»
                                    (sahetuko ceva na ca hetu), «không phải là X nhưng có X» (nahetu sahetuko),
                                    «không phải là X và không có X» (nahetu ahetuko) = pi-1 rails / termbase
  * PAIR_VOCAB / pair_install(E)    the strings and frames every pair chapter shares (alobha / lobha … nouns, the
                                    coordinated «A, B và C» of what arises, the pair notes); 2-07's install (shared-
                                    number locative runs, condition chains inside an explanation, vāra-likeness notes)
                                    is applied too
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_3-01_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_3-01_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

PE = S.PE
cap, low = S.cap, S.low


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


TR = _load("build_rails_1-02_vi.py", "build_rails_1_02_vi__p")       # triplet-slot setter (read-only)
G7 = _load("build_rails_2-07_vi.py", "build_rails_2_07_vi__p")       # shared-number runs, chains, notes (read-only)


def _is_unplaced(e):
    return type(e).__name__ in ("Unplaced", "KeyError")


# =================================================================================================================
# Pair members
# =================================================================================================================
SLOT_END = {"aṃ": "aṃ", "añca": "añca", "o": "o", "ā": "o", "assa": "assa"}     # a form's ending in a slot
A_ENDS = ("aṃ", "añca", "o", "ā", "e", "ānaṃ", "ānañca", "assa", "ena", "āya")        # a-stem endings (members)


class PM(TR.Member):
    """A pair member. pali = the a-stem the engine parses (the Pāli stem itself for a regular member, a private
    token «x<key>» for a rewritten one); forms: {a-stem ending: [Pāli surface forms]} (rewritten members only);
    slot_only: rewritten only in a category slot; extra: {ending: [surfaces]} rewritten everywhere (slot_only)."""

    def __init__(self, key, pali, vi, forms=None, slot_only=False, extra=None):
        super().__init__(key, pali, vi)
        self.pforms = forms or {}
        self.slot_only = slot_only
        self.extra = extra or {}
        self.rewritten = bool(forms)

    def surfaces(self):
        """Every Pāli surface → its ending (a-stem shape)."""
        out = {}
        for e, fs in self.pforms.items():
            for f in fs:
                out[low(f)] = e
        return out


def a_member(key, stem, vi):
    """Regular a-stem member: the Pāli forms are parsed as they stand (1-02's Member)."""
    return PM(key, stem, vi)


def aa_member(key, stem, vi):
    """a-stem member rewritten to its token (so that two members can be joined before a noun: «sanidassanañca
    anidassanañca cittasamuṭṭhānañca rūpaṃ», «kenaci viññeyyā ca kenaci naviññeyyā ca tayo khandhā»)."""
    return compound(key, vi, [""], stem)


def u_member(key, stem, vi, slot_only=False):
    """u-stem member (hetu / nahetu): stem = the nominative singular («hetu», «nahetu»)."""
    long = stem[:-1] + "ū"
    forms = {"aṃ": [stem + "ṃ"], "añca": [stem + "ñca"], "o": [stem], "ā": [long], "assa": [stem + "ssa"],
             "ānaṃ": [long + "naṃ"], "ānañca": [long + "nañca"], "ādhipati": [stem + " adhipati"],
             "acittasamaṅgissa": [stem + "cittasamaṅgissa"]}
    extra = {"ādhipati": [stem + " adhipati"]} if slot_only else None
    return PM(key, "x" + key, vi, forms, slot_only, extra)


def i_member(key, stem, vi):
    """i-stem member (rūpī / arūpī): stem without the final vowel («rūp», «arūp»)."""
    forms = {"aṃ": [stem + "iṃ"], "añca": [stem + "iñca"], "o": [stem + "ī"], "ā": [stem + "ino"],
             "assa": [stem + "issa"], "ānaṃ": [stem + "īnaṃ"], "ānañca": [stem + "īnañca"],
             "ādhipati": [stem + "ādhipati", stem + "ī adhipati"], "acittasamaṅgissa": [stem + "icittasamaṅgissa"]}
    return PM(key, "x" + key, vi, forms)


def compound(key, vi, firsts, second):
    """«nahetu sahetuko», «nahetū sahetukā», «nahetusahetukassa» …: any first word (firsts, written with its
    trailing space, or none when joined) + the a-stem second word with any ending; the ending is the second word's."""
    forms = {}
    for e in A_ENDS + ("ādhipati", "acittasamaṅgissa"):
        forms[e] = [f"{f}{second}{e}" for f in firsts]
    return PM(key, "x" + key, vi, forms)


CEVA = {"aṃ": "añceva", "ānaṃ": "ānañceva", "o": "o ceva", "ā": "ā ceva", "e": "e ceva", "assa": "assa ceva"}


def ceva_na_ca(key, vi, first, second_forms):
    """«sahetuko ceva na ca hetu», «sahetukañceva na ca hetuṃ» …: the a-stem first word with any ending + «ceva na ca»
    + any form of the second word (second_forms); the ending is the first word's; «… na ca hetucittasamaṅgissa» and
    «… na ca hetu adhipati» take the -cittasamaṅgissa / -ādhipati token."""
    stem2 = second_forms[0]
    forms = {}
    for e, cv in CEVA.items():
        forms.setdefault(e, []).extend(f"{first}{cv} na ca {h}" for h in second_forms)
    forms["añca"] = [f"{first}añceva na ca {stem2}ñca"]
    forms["acittasamaṅgissa"] = [f"{first}ā ceva na ca {stem2}cittasamaṅgissa"]
    forms["ādhipati"] = [f"{first}o ceva na ca {stem2} adhipati"]
    return PM(key, "x" + key, vi, forms)


def ceva_ca(key, vi, slot_forms, extra=None):
    """«hetu ceva sahetuko ca» …: the fused positive member, its forms listed per ending."""
    return PM(key, "x" + key, vi, {**slot_forms, **(extra or {})})


HETU_FORMS = ["hetu", "hetuṃ", "hetū", "hetussa", "hetūnaṃ"]


class PairDef:
    """One pair of the matrix: its heading word (Hetudukaṃ), the topic in «Bộ đôi về <topic>», its two members."""

    def __init__(self, title, topic, a, b):
        self.title, self.topic, self.a, self.b = title, topic, a, b


def pair_title(topic):
    return f"Bộ đôi về {topic}"


def gocchaka_title(topic):
    return f"Nhóm về {topic}"


# =================================================================================================================
# Shared strings of the pair chapters
# =================================================================================================================
DEFILE = {   # the root nouns (termbase: standalone lobha / dosa nouns «sự tham lam / sự sân hận», moha «sự si mê»)
    "alobh": "sự không tham lam", "ados": "sự không sân hận", "amoh": "sự không si mê",
    "lobh": "sự tham lam", "dos": "sự sân hận", "moh": "sự si mê",
}
HETU_N = "gốc rễ"                    # hetu as a plain noun (termbase Hetuṃ «gốc rễ»)


def pair_vocab():
    nouns, ncase, plex, ca_prod, acc = {}, {}, {}, {}, {}
    for st, vi in DEFILE.items():
        for e in ("aṃ", "o", "assa"):
            nouns[st + e] = (vi + "{M}", False)
        ncase[st + "o"], ncase[st + "assa"] = "N", "D"
        plex[st + "o"] = ("N", vi)
        plex[st + "assa"] = ("D", vi)
        plex[st + "o ca"] = ("N+", vi)
        ca_prod[st + "o ca"] = vi
        acc[st + "aṃ"] = vi
    for st in ("alobh", "lobh", "dos", "ados", "amoh", "moh"):
        nouns[st + "añca"] = (DEFILE[st] + "{M}", False)
    nouns.update({"hetuṃ": (HETU_N + "{M}", False), "hetu": (HETU_N + "{M}", False),
                  "hetūnaṃ": (HETU_N + "{M}", True), "hetussa": (HETU_N + "{M}", False),
                  "dhammaṃ": ("hiện tượng{M}", False), "dhammo": ("hiện tượng{M}", False),
                  "dhammā": ("hiện tượng{M}", True)})
    fixed = {"sabbe mahābhūtā": "tất cả các yếu tố cơ bản"}                    # (2-07 «sabbe mahābhūtā kātabbā»)
    ncase.update({"hetūnaṃ": "D", "hetussa": "D", "hetu": "N"})
    plex.update({"hetū ca": ("N+", "các gốc rễ"), "hetūnaṃ": ("D", "các gốc rễ"),
                 "hetūnañca": ("D+", "các gốc rễ"), "hetu ca": ("N+", HETU_N),
                 "sampayuttakā ca khandhā": ("N+", "các khối gắn liền"),
                 "sampayuttakānañca khandhānaṃ": ("D+", "các khối gắn liền"),
                 "khandhā ca": ("N+", "các khối"), "vatthu ca": ("N+", "chỗ dựa"),
                 "mahābhūtā ca": ("N+", "các yếu tố cơ bản"),
                 "purejātaṃ vatthu": ("N", "chỗ dựa sinh trước"),
                 "purejātassa": ("D", "thân này đã sinh ra trước"),     # cut before «imassa kāyassa» (1-02: a cut
                 "mohassa ca": ("D+", "sự si mê"),                        # modifier keeps its noun)
                 "ariyānaṃ maggo": ("N", "con đường của các bậc thánh")})
    for _vin, _ay, _ind, _vi, _objp, _objvi in S.SENSE:                        # «āpodhātu cakkhāyatanassa…»
        plex[f"{_ay}āyatanassa"] = ("D", f"lĩnh vực {_vi}")
        plex[f"{_objp}āyatanassa"] = ("D", f"lĩnh vực {_objvi}")
    ca_prod.update({"hetu ca": HETU_N, "hetū ca": "các gốc rễ", "sampayuttakā ca khandhā": "các khối gắn liền"})
    acc.update({"hetuṃ": HETU_N, "hetū": "các gốc rễ", "hetuñca sampayuttake ca khandhe": "gốc rễ và các khối gắn liền",
                "hetū ca sampayuttake ca khandhe": "các gốc rễ và các khối gắn liền"})
    nouns["moho"] = ("sự si mê{M}", False)
    ncase.update({"moho": "N", "mohassa": "D"})
    fixed.update({"pañcaviññāṇaṃ": "năm loại thức"})                          # (1-02 PLEX pañcaviññāṇaṃ)
    return {"NOUNS": nouns, "NOUN_CASE": ncase, "PLEX": plex, "CA_PRODUCTS": ca_prod, "ACC_OBJ": acc, "FIXED_NP": fixed,
            "NOMS": {"hetū": "các gốc rễ", "hetū ca sampayuttakā ca khandhā": "các gốc rễ và các khối gắn liền"},
            "PURIMA": {"purimo purimo": "trước, trước nữa", "pacchimassa pacchimassa": "sau, sau nữa"},   # (= 2-01)
            "FRAG": {"dānaṃ datvā sīlaṃ": "sau khi bố thí, giới hạnh",                    # the cut objects bare (2-05)
                     "pahīne kilese": "quán xét các phiền não đã được dứt bỏ",     # the verb cut by …pe… stays
                     "vikkhambhite kilese": "quán xét các phiền não đã bị đè nén",  # before its object (1-02)
                     "dve khandhe ca": "hai khối và",
                     "asaññasattānaṃ ekaṃ": "một yếu tố cơ bản ở chúng sinh Vô Tưởng",   # (cut: noun kept, 1-02)
                     "jhānaṃ": "tầng thiền", "pubbe": "trước đây",
                     "jhānā vuṭṭhahitvā": "sau khi xuất khỏi tầng thiền"},
            "CLAUSES": {"uposathakammaṃ katvā taṃ paccavekkhati": "thực hành ngày trai giới thì quán xét việc ấy",
                        "uposathakammaṃ katvā taṃ garuṃ katvā paccavekkhati":
                            "thực hành ngày trai giới thì lấy việc ấy làm điều trân trọng mà quán xét"},
            "EXACT": {"Natthipaccayena paccayo… vigatapaccayena paccayo… avigatapaccayena paccayo.":
                      f"Làm điều kiện {S.instr('natthi')}… làm điều kiện {S.instr('vigata')}… làm điều kiện "
                      f"{S.instr('avigata')}."}}


MATTER = {   # (Pāli matter phrase after a member, case, with ca) → Vietnamese with the member slot {M}: the member
    # after the whole phrase, as 1-02's combos and the finished 2-17 («vật chất do tâm sinh ra không thấy được …»)
    ("cittasamuṭṭhānaṃ rūpaṃ", "N", False): "vật chất do tâm sinh ra{M}",
    ("cittasamuṭṭhānañca rūpaṃ", "N", True): "vật chất do tâm sinh ra{M}",
    ("kaṭattārūpaṃ", "N", False): "vật chất do nghiệp đã tạo sinh ra{M}",
    ("kaṭattā ca rūpaṃ", "N", True): "vật chất do nghiệp đã tạo sinh ra{M}",
    ("upādārūpaṃ", "N", False): "vật chất phái sinh{M}",
    ("cittasamuṭṭhānānaṃ rūpānaṃ", "D", False): "vật chất do tâm sinh ra{M}",
    ("cittasamuṭṭhānānañca rūpānaṃ", "D", True): "vật chất do tâm sinh ra{M}",
    ("kaṭattārūpānaṃ", "D", False): "vật chất do nghiệp đã tạo sinh ra{M}",
    ("kaṭattā ca rūpānaṃ", "D", True): "vật chất do nghiệp đã tạo sinh ra{M}",
    ("upādārūpānaṃ", "D", False): "vật chất phái sinh{M}",
}
PAIR_HEADINGS = {
    "(Tatiyo bhāgo)": "(Phần thứ ba)",
    "Dhammānulome dukapaṭṭhānaṃ": f"{S.PATTHANA_TITLES['Dukapaṭṭhānaṃ']} trong {low(S.MODES['Dhammānulome'])}",
    "Paccayānulomādi": f"{S.MODES['Paccayānulomaṃ']} và các mục khác",               # (= 2-02 … 2-06)
    "1-4. Paccayānulomādi": f"1-4. {S.MODES['Paccayānulomaṃ']} và các mục khác",
    "Anulomapaccanīyaṃ": "Chiều thuận rồi nghịch",                                    # termbase
    "4-6. Nissaya-saṃsaṭṭha-sampayuttavāro":
        "4-6. Mục về sự nương tựa, mục về sự hòa lẫn và mục về sự gắn liền",            # (= 2-15)
    **G7.GROUP_HEADINGS,
}


# =================================================================================================================
# The engine
# =================================================================================================================
VA_WORDS = ("uể oải và đờ đẫn", "giới hạnh và nghi thức")      # nouns with their own «và» (thinamiddha, sīlabbata)


class Pair(TR.Triplet):
    """Pair members in 1-02's triplet slots (see the module docstring). pairs: [PairDef]; extra_members: members that
    belong to no pair of the chapter (rare)."""

    def __init__(self, tag, pairs, vocab, extra_members=(), titles=None, closings=None):
        self.pairs = pairs
        members = []
        for pd in pairs:
            for mb in (pd.a, pd.b):
                if mb not in members:
                    members.append(mb)
        members += [m for m in extra_members if m not in members]
        self.pm = list(members)
        # the two members of a pair joined before a noun («Añca Bñca …», «A ca B ca …»): one pseudo member «A và B»
        self.joins = {}
        for pd in pairs:
            if pd.a.rewritten and pd.b.rewritten and not (pd.a.slot_only or pd.b.slot_only):
                j = PM(f"{pd.a.key}+{pd.b.key}", f"{pd.a.tok}j{pd.b.tok[1:]}", f"{pd.a.vi} và {pd.b.vi}")
                self.joins[(pd.a.tok, pd.b.tok)] = j.tok
                members.append(j)
        self.titles = dict(titles or {})
        for pd in pairs:
            self.titles.setdefault(pd.title, pair_title(pd.topic))
        self.closings = dict(closings or {})
        for k, v in self.titles.items():
            self.closings.setdefault(f"{k} niṭṭhitaṃ.", f"{v} đã hoàn tất.")
        base = pair_vocab()
        vocab = TR.merge_vocab(TR.merge_vocab(base, {"HEADINGS": PAIR_HEADINGS}), vocab)
        vocab["CLOSING"] = {**vocab.get("CLOSING", {}), **self.closings}
        self._build_rewrites()
        super().__init__(tag, members, vocab)
        self._pair_install()

    # --- rewriting the pair members into tokens before parsing ----------------------------------------------------
    def _build_rewrites(self):
        slot_surf = {}                # low surface → (tok, slot ending) in a category slot
        mod_surf = {}                 # low surface → token form elsewhere
        for mb in self.pm:
            if mb.rewritten:
                for f, e in mb.surfaces().items():
                    if e in SLOT_END:
                        slot_surf[f] = (mb.tok, SLOT_END[e])
                    if not mb.slot_only:
                        mod_surf[f] = mb.tok + e
                for e, fs in mb.extra.items():
                    for f in fs:
                        mod_surf[low(f)] = mb.tok + e
            else:
                for e, se in SLOT_END.items():
                    slot_surf[mb.tok + e] = (mb.tok, se)
        self.slot_surf, self.mod_surf = slot_surf, mod_surf
        alt_s = "|".join(TR.ci(f) for f in sorted(slot_surf, key=len, reverse=True))
        self.slot_re = re.compile(rf"(?<!\w)((?:(?:{alt_s})(?: ca)? )+)(dhamm(?:aṃ|o|ā|assa))(?!\w)")
        self.slot_item = re.compile(rf"(?<!\w)(?:{alt_s})(?!\w)")
        alt_m = "|".join(TR.ci(f) for f in sorted(mod_surf, key=len, reverse=True))
        self.mod_re = re.compile(rf"(?<!\w)(?:{alt_m})(?!\w)") if mod_surf else None

    @staticmethod
    def _keepcase(src, tok):
        return cap(tok) if src[:1].isupper() else tok

    def _slot_sub(self, m):
        """A category slot rewritten to 1-02's canonical shape: «A dhammaṃ», «Añca Bñca dhammaṃ», «A dhammo»,
        «A ca B ca dhammā», «Aassa ca Bassa ca dhammassa» (the Pāli's own «ceva … ca» joins are part of the member)."""
        items = []
        for mm in self.slot_item.finditer(m.group(1)):
            tok, e = self.slot_surf[low(mm.group(0))]
            items.append((self._keepcase(mm.group(0), tok), e))
        dh = m.group(2)
        acc = dh == "dhammaṃ"
        self.T.need(all((e in ("aṃ", "añca")) == acc for _, e in items), f"slot cases {m.group(0)!r}")
        self.fired["pair member in a slot"] += 1
        if len(items) == 1:
            tok, e = items[0]
            return f"{tok}{e} {dh}"
        if acc:
            return " ".join(f"{tok}añca" for tok, _ in items) + f" {dh}"
        return " ".join(f"{tok}{e} ca" for tok, e in items) + f" {dh}"

    def _mod_sub(self, m):
        self.fired["pair member as a modifier"] += 1
        return self._keepcase(m.group(0), self.mod_surf[low(m.group(0))])

    JOIN_CA = re.compile(r"(?<!\w)(x\w+?)(añca|ānañca) (x\w+?)(añca|ānañca)(?!\w)(?! dhamm)")
    JOIN_CA2 = re.compile(r"(?<!\w)(x\w+?)(aṃ|o|ā|e|ānaṃ|assa) ca (x\w+?)(aṃ|o|ā|e|ānaṃ|assa) ca(?!\w)(?! dhamm)")

    def _join_sub(self, m):
        a, b = m.group(1), m.group(3)
        tok = self.joins.get((low(a), low(b)))
        if tok is None:
            return m.group(0)
        self.fired["two members joined before a noun"] += 1
        e = {"añca": "aṃ", "ānañca": "ānaṃ"}.get(m.group(2), m.group(2))
        return self._keepcase(a, tok + e)

    def _rewrite(self, t):
        t = self.slot_re.sub(self._slot_sub, t)
        if self.mod_re is not None:
            t = self.mod_re.sub(self._mod_sub, t)
        if self.joins:
            t = self.JOIN_CA.sub(self._join_sub, t)
            t = self.JOIN_CA2.sub(self._join_sub, t)
        return t

    def norm_pali(self, t):
        """1-02's normalisation, then the pair members rewritten to their tokens outside notes «(…)» and variants
        «{…}» (a note or a variant keeps the Pāli words; its translation is an explicit table)."""
        t = super().norm_pali(t)
        out, depth, buf = [], 0, ""
        for ch in t:
            if ch in "({":
                if depth == 0:
                    out.append(self._rewrite(buf))
                    buf = ""
                depth += 1
                buf += ch
            elif ch in ")}" and depth:
                depth -= 1
                buf += ch
                if depth == 0:
                    out.append(buf)
                    buf = ""
            else:
                buf += ch
        out.append(self._rewrite(buf) if depth == 0 else buf)
        return "".join(out)

    # --- the chapter's frames on top of 1-02 and 2-07 -------------------------------------------------------------
    def _pair_install(self):
        E, T = self, self.T
        G7.install(E)
        V = self.vocab
        T.CA_PRODUCTS.update(V.get("CA_PRODUCTS", {}))
        T.PURIMA.update(V.get("PURIMA", {}))
        # a joined pair cut before its noun in a dative list («… sappaṭighānañca appaṭighānañca…pe…»): «những gì A và B»
        for (ta, tb), tj in self.joins.items():
            jv = next(m.vi for m in self.members if m.tok == tj)
            T.PLEX.setdefault(f"{tj}ānaṃ", ("D", f"những gì {jv}"))
        # the plural «-ā» of an i-stem member is also its accusative («arūpino khandhe»)
        for mb in self.members:
            T.ACC_OBJ.setdefault(f"{mb.tok}ā khandhe", f"các khối {mb.vi}")
        # a member on a matter phrase: «vật chất <member> do tâm sinh ra», «vật chất phái sinh <member>»
        for mb in self.members:
            for (pal, case, ca), vi in MATTER.items():
                v = vi.replace("{M}", " " + mb.vi)
                for e in (("aṃ",) if case == "N" else ("ānaṃ",)):
                    key = f"{mb.tok}{e} {pal}"                       # (over 1-02's «vật chất … <member>» combos)
                    if case == "N":
                        T.FIXED_NP[key] = v
                        if ca:
                            T.CA_PRODUCTS[key] = v
                        T.PLEX[key] = ("N+" if ca else "N", v)
                    else:
                        T.PLEX[key] = ("D+" if ca else "D", v)
                if case == "D":                                       # «sanidassanānañca kaṭattārūpānaṃ»
                    T.PLEX[f"{mb.tok}ānañca {pal}"] = ("D+", v)
                else:
                    T.CA_PRODUCTS[f"{mb.tok}añca {pal}"] = v
                    T.PLEX[f"{mb.tok}añca {pal}"] = ("N+", v)
        T.HEADINGS_PAIR = self.titles
        orig_hv = T.heading_vi

        def heading_vi(text):
            star = text.startswith("*") and text.endswith("*")
            if not star and text in self.titles:
                return self.titles[text]
            return orig_hv(text)

        T.heading_vi = heading_vi
        # what arises: two or more «… ca» items after the first are «A, B và C» (1-01 joins each with «và»)
        orig_products = T.products_vi
        pair_ca = set(V.get("CA_PRODUCTS", {}).values())

        def products_vi(p):
            out = orig_products(p)
            for w in VA_WORDS:                           # a noun with its own «và» stays whole
                out = out.replace(w, w.replace(" và ", "\x05"))
            parts = out.split(" và ")
            if len(parts) > 2 and any(x.replace("\x05", " và ") in pair_ca for x in parts[1:]):
                E.fired["three products: «A, B và C»"] += 1
                out = ", ".join(parts[:-1]) + " và " + parts[-1]
            return out.replace("\x05", " và ")

        T.products_vi = products_vi
        # noun phrases «Xñca Y ca Z» / «Xñca Yñca Z» / «Xñca Y ca» (a noun and a group: «gốc rễ và các khối gắn liền»)
        orig_np = T.np_vi

        def np_vi(p):
            p = p.strip()
            try:
                return orig_np(p)
            except Exception as ex:                      # noqa: BLE001
                if not _is_unplaced(ex):
                    raise
            if m := re.fullmatch(r"(\S+?)ñca (\S+) ca (\S+)", p):          # alobhañca sampayuttake ca khandhe
                return T.join_and(np_vi(m.group(1) + 'ṃ'), np_vi(m.group(2) + ' ' + m.group(3)))
            if m := re.fullmatch(r"(\S+?)ñca (\S+ñca) (\S+)", p):          # hetuñca nahetuñca khandhe
                return T.join_and(np_vi(m.group(1) + 'ṃ'), np_vi(m.group(2) + ' ' + m.group(3)))
            if m := re.fullmatch(r"(.+?)ñca (.+?) ca", p):                 # hetuñca mahābhūte ca, noganthaṃ ekaṃ
                return T.join_and(np_vi(m.group(1) + 'ṃ'), np_vi(m.group(2)))   # khandhañca ganthe ca (D1)
            raise T.Unplaced(f"pair np {p!r}")

        T.np_vi = np_vi
        # notes of the pair chapters
        base_note = self.note_vi

        def note_vi(n):
            if n in T.NOTES or n in T.INLINE_NOTES:
                return base_note(n)
            if m := re.fullmatch(r"\(([Ss])abbattha (\w+)(\.?)\)", n):    # (sabbattha nava)
                if low(m.group(2)) in S.PALI_NUM:
                    o = "Ở" if m.group(1) == "S" else "ở"
                    return f"({o} mọi chỗ đều có {T.num_vi(m.group(2))}{m.group(3)})"
            return base_note(n)

        self.note_vi = note_vi
        T.note_vi = note_vi
        # an explanation clause with its note («… sampayuttakā ca khandhā (cakkaṃ); …»)
        orig_clause = T.vara_clause

        def vara_clause(c):
            try:
                return orig_clause(c)
            except Exception as ex:                      # noqa: BLE001
                if not _is_unplaced(ex):
                    raise
                if m := re.fullmatch(r"(.+?)\s*(\([^()]*\))", c.strip()):
                    E.fired["note after a clause"] += 1
                    return vara_clause(m.group(1)) + " " + (T.INLINE_NOTES.get(m.group(2)) or T.note_vi(m.group(2)))
                ws = c.strip().split()
                if len(ws) == 2 and T.is_loc(ws[0]) and ws[1] in S.PALI_NUM:  # «… (paripuṇṇaṃ nava), napurejāte nava»
                    E.fired["count item after an explanation"] += 1
                    st, neg = T.loc_word(ws[0])
                    return T.count_item(st, neg, ws[1])
                if re.fullmatch(r"\([^()]*\)", c.strip()):                 # a lone note between two clauses
                    return T.INLINE_NOTES.get(c.strip()) or T.note_vi(c.strip())
                if m := re.fullmatch(r"(\([^()]*\))\s*(.+)", c.strip()):
                    E.fired["note before a clause"] += 1
                    return (T.INLINE_NOTES.get(m.group(1)) or T.note_vi(m.group(1))) + " " + vara_clause(m.group(2))
                raise

        T.vara_clause = vara_clause
        # a vāra line whose explanation ends on a bare condition chain with notes after the cuts
        # («… – A…pe… naadhipatipaccayā… (paripuṇṇaṃ) naanantarapaccayā… naupanissayapaccayā.»)
        abl_w = r"[A-Za-zāīūṃṅñṭḍṇḷĀĪŪṬḌṆḶ]+paccayā"
        tail_re = re.compile(rf"(?:(?<=… )|(?<=, )|(?<=…))({abl_w}(?:{abl_w}|\([^()]*\)|…|, | )*?)(\.?)$")
        prev_sentence = T.tr_sentence

        def chain_vi(t):
            out = ""
            for tok in re.findall(rf"\([^()]*\)|{abl_w}|…|, | +", t):
                if tok.startswith("("):
                    out = out.rstrip() + " " + (T.INLINE_NOTES.get(tok) or T.note_vi(tok))
                elif tok == "…":
                    out = out.rstrip() + PE
                elif tok == ", ":
                    out = out.rstrip() + ", "
                elif tok.isspace():
                    out = out if out.endswith(" ") else out + " "
                else:
                    st, neg = T.abl_word(tok)
                    out += T.abl_vi(st, neg)
            return out.strip()

        def tr_sentence(s, ctx):
            try:
                return prev_sentence(s, ctx)
            except Exception as ex:                      # noqa: BLE001
                if not _is_unplaced(ex) or ctx.get("panha") or " – " not in s:
                    raise
                m = tail_re.search(s)
                if not m or not re.match(abl_w, m.group(1)) or m.start(1) <= s.index(" – "):
                    raise
                head = s[:m.start(1)].rstrip()
                E.fired["bare chain after an explanation (notes after the cuts)"] += 1
                hv = prev_sentence(head.rstrip("…").rstrip(","), ctx)
                sep = PE + " " if head.endswith("…") else ", "
                return hv.rstrip(PE).rstrip(",") + sep + chain_vi(m.group(1)) + m.group(2)

        T.tr_sentence = tr_sentence
        # «… bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… asaññasattānaṃ…pe… vicikicchāsahagate … khandhe paṭicca …»:
        # the cut matter modifiers end there; 1-01 joins a modifier-only piece to the next clause, which here is a
        # different clause (^7-25-22)
        base_expl = T.tr_expl
        cut_mods = re.compile(r"(?<=asaññasattānaṃ)…\s*(?!(?:ekaṃ |dve |tayo )?mahābhūt|…|[.\s]*$|\.?\s*\()")

        def tr_expl(e):
            m = cut_mods.search(e)
            if m and not re.search(r"[,;] [^,;]*$", e[:m.start()].rsplit("asaññasattānaṃ", 1)[0][-1:] or ""):
                E.fired["cut matter modifiers kept apart from the next clause"] += 1
                return base_expl(e[:m.start()]).rstrip() + PE + " " + tr_expl(e[m.end():])
            return base_expl(e)

        T.tr_expl = tr_expl
        # a loose pañhā piece that is only «Xpaccayena paccayo» with a capital (^7-24-27)
        base_piece = E.piece_vi

        def piece_vi(p):
            p = p.replace("\x00", ", ")                  # (2-07's loose renderer protects «, » inside a note)
            ws = p.split()
            if len(ws) > 1 and all(low(w) in T.PREMODS or low(w) in T.MODS for w in ws) \
                    and any(E.member_of(w) is not None for w in ws):
                # modifiers left before a cut with a member among them: joined with «, » (1-02's member rule;
                # 1-02's loose renderer joins them with a space): «là quả của nghiệp, không có tính va chạm…»
                E.fired["cut modifiers with a member"] += 1
                v = ", ".join(T.PREMODS.get(low(w)) or T.MODS[low(w)] for w in ws)
                return cap(v) if p[:1].isupper() else v
            if len(ws) == 2 and ws[0].endswith("e") and E.member_of(ws[0]) is not None and ws[1] in S.PALI_NUM:
                # a member locative with its count («…, lokiye ekaṃ, lokuttare tīṇi»; termbase lokuttare «phần về
                # những gì vượt thế gian»)
                E.fired["member locative with a count"] += 1
                v = f"ở phần về những gì {E.by_key[E.member_of(ws[0])].vi} có {T.num_vi(ws[1])}"
                return cap(v) if p[:1].isupper() else v
            if (m := re.fullmatch(r"\s*(\w+)paccayena paccayo\s*", p)) and low(m.group(1)) in T.COND:
                v = f"làm điều kiện {S.instr(low(m.group(1)))}"
                return cap(v) if m.group(1)[0].isupper() else v
            if m := re.fullmatch(r"\s*(.+?paccayena paccayo) (\([^()]*\)) (\w+paccayena paccayo.*)", p):
                # «… sahajātapaccayena paccayo (pañca pañhā, ghaṭanā natthi) aññamaññapaccayena paccayo» (no cut)
                E.fired["note between two frames"] += 1
                return (piece_vi(m.group(1)) + " " + (T.INLINE_NOTES.get(m.group(2)) or E.note_vi(m.group(2))) + " "
                        + piece_vi(m.group(3)))
            return base_piece(p)

        E.piece_vi = piece_vi
        # pañhā frames: no comma before a cut after a time word (1-01's «khoảnh khắc kết nối tái sinh,» + «…»: the
        # Pāli has none there); a dative list with more than one «ca» = «cho A, cho B và cho C»
        base_tp = T.tr_panha

        def tr_panha(s):
            out = base_tp(s)
            if ",…" not in s and ",…" in out:
                E.fired["no comma before a cut"] += 1
                out = out.replace(",…", "…")
            while m := re.search(r" và (cho [^,.;…]*?) và cho ", out):
                E.fired["dative list «cho A, cho B và cho C»"] += 1
                out = out[:m.start()] + ", " + m.group(1) + " và cho " + out[m.end():]
            return out

        T.tr_panha = tr_panha

    # --- a variant with a remark («{ākāsānañcāyatanakiriyaṃ (syā.) evamuparipi tīsu ṭhānesu}», ^7-24-19) -----------
    REMARK_RE = re.compile(r"(\S+) \{(\S+) \((\w+)\.\) evamuparipi tīsu ṭhānesu\}")

    def tr_panha_line_sentence(self, s):
        m = self.REMARK_RE.search(s)
        if not m:
            return super().tr_panha_line_sentence(s)
        T = self.T
        out = super().tr_panha_line_sentence(s[:m.end(1)] + s[m.end():])
        vi = T.PLEX.get(low(m.group(1)), (None, None))[1]
        T.need(vi and low(out).count(low(vi)) == 1, f"variant place {s[:60]!r}")
        k = low(out).index(low(vi)) + len(vi)
        self.fired["variant with a remark"] += 1
        sig = S.SIGLA.get(m.group(3) + ".", cap(m.group(3)) + ".")
        return out[:k] + f" [dị bản ({sig}): {m.group(2)}; cũng vậy ở ba chỗ tiếp theo]" + out[k:]

    NARR_VERB = re.compile(r"\b(?:patthayamāno|karoti|deti|samādiyati)\b")

    def tr_panha_body(self, s):
        """1-02's pañhā body; a narrative whose verbs 1-01's narrative_like does not list («vaṇṇasampadaṃ
        patthayamāno dānaṃ…pe… uposathakammaṃ karoti, vaṇṇasampadā saddhāya… upanissayapaccayena paccayo») goes
        through the narrative renderer (clauses, then the frame at the end) instead of the loose one."""
        T = self.T
        core = s[:-1] if s.endswith(".") else s
        if " – " not in s and "paccayena paccayo" in s and not T.narrative_like(core):
            if self.NARR_VERB.search(s):
                r = self._try(T.tr_narrative, s)
                if r is not None:
                    self.fired["narrative before a frame (verbs outside 1-01's list)"] += 1
                    return r
            elif re.search(r"\w+paccayena paccayo$", core) and ("…" in core or ", " in core) \
                    and self._try(T.tr_panha, s) is None:
                # cut pieces before the frame («dānaṃ…pe… (saṃkhittaṃ) nibbānaṃ maggassa, phalassa
                # adhipatipaccayena paccayo»): the pieces, then the whole frame (1-02's narr_sub), before the loose
                # renderer that would split the frame at its commas
                r = self._try(self.narr_sub, core)
                if r is not None:
                    self.fired["cut pieces before a whole frame"] += 1
                    return r + ("." if s.endswith(".") else "")
        return super().tr_panha_body(s)

    # --- narrative pieces with the pair members -----------------------------------------------------------------
    def nom_vi(self, x):
        """1-02's narrative subject; «X ca Y ca» = «X và Y» (vicikicchāsahagatā … khandhā ca moho ca)."""
        try:
            return super().nom_vi(x)
        except Exception as ex:                          # noqa: BLE001
            if not _is_unplaced(ex):
                raise
            if m := re.fullmatch(r"(.+?) ca (.+?) ca", x):
                return self.T.join_and(self.nom_vi(m.group(1)), self.nom_vi(m.group(2)))
            return self.T.np_vi(x)

    def obj_list(self, t):
        """1-02's narrative objects; an object noun phrase outside the table goes through 1-01's np_vi
        («vicikicchāsahagate uddhaccasahagate khandhe ca mohañca» = «các khối … và sự si mê»)."""
        try:
            return super().obj_list(t)
        except Exception as ex:                          # noqa: BLE001
            if not _is_unplaced(ex):
                raise
            if "§" in t:
                raise
            if "…" in t:                                 # piece by piece («cakkhuṃ… vatthuṃ anidassane khandhe»)
                parts = [x.strip() for x in t.split("…")]
                outs = []
                for x in parts:
                    if not x:
                        outs.append("")
                        continue
                    r = self._try(self.obj_list, x)
                    if r is None:
                        raise
                    outs.append(r)
                return (PE + " ").join(outs).replace(f"{PE} {PE}", PE).strip()
            try:
                r = self.T.np_vi(t)
                self.fired["narrative object as a noun phrase"] += 1
                return r
            except Exception as ex2:                     # noqa: BLE001
                if not _is_unplaced(ex2):
                    raise
            ws = t.split(" ")
            for k in range(1, len(ws)):                  # two objects with no «…» / comma between (rendered as meant)
                left, right = " ".join(ws[:k]), " ".join(ws[k:])
                if low(left) in self.T.ACC_OBJ:
                    r = self._try(self.obj_list, right)
                    if r is not None:
                        self.fired["two objects with no separator: comma supplied"] += 1
                        return f"{self.T.ACC_OBJ[low(left)]}, {r}"
            raise

    def panha_chunks(self, words):
        """1-02's chunker; a time word standing alone between two cuts («…pe… paṭisandhikkhaṇe…pe… mahābhūtā …») is a
        time chunk there too (1-01 takes it only at the head of the sentence)."""
        T = self.T
        idx = [i for i, w in enumerate(words) if low(w) in T.TIME and i > 0 and words[i - 1] == "…"
               and (i + 1 == len(words) or words[i + 1] == "…")]
        if not idx:
            return super().panha_chunks(words)
        out, prev = [], 0
        for i in idx:
            if words[prev:i]:
                out += super().panha_chunks(words[prev:i])
            out.append(("T", T.TIME[low(words[i])], False, "time"))
            self.fired["time word between two cuts"] += 1
            prev = i + 1
        if words[prev:]:
            out += super().panha_chunks(words[prev:])
        return out

    def narr1(self, lc):
        if m := re.fullmatch(r"(.+) garuṃ katvā assāde(?:ti|nti)", lc):       # cut before «abhinandati»
            o = self._try(self.obj_list, m.group(1))
            if o is not None:
                return f"lấy {o} làm điều trân trọng mà thỏa thích"
        if m := re.fullmatch(r"kusalākusale niruddhe (\S+o) vipāko tadārammaṇatā uppajjati", lc):
            k = self.member_of(m.group(1))
            self.T.need(k is not None, f"member {m.group(1)!r}")
            return (f"khi điều thiện và bất thiện đã chấm dứt, quả của nghiệp {self.by_key[k].vi} sinh khởi theo cách "
                    f"lấy cùng đối tượng ấy")
        if (m := re.fullmatch(r"(?:(ariyā) )?(\S+) (pahīne|vikkhambhite) kilese (paccavekkha(?:ti|nti))", lc)) \
                and self.member_of(m.group(2)) is not None:          # «ariyā nahetū pahīne kilese paccavekkhanti»
            how = "đã được dứt bỏ" if m.group(3) == "pahīne" else "đã bị đè nén"
            sj = "các bậc thánh " if m.group(1) else ""
            return f"{sj}quán xét các phiền não {self.by_key[self.member_of(m.group(2))].vi} {how}"
        return super().narr1(lc)

    # --- 1-02's flow; a head condition with its note, then the explanation with no dash («… adhipatipaccayā
    #     (paṭisandhi natthi, paripuṇṇaṃ) ekaṃ mahābhūtaṃ paṭicca… … (imaṃ nānaṃ) anantarapaccayā… …»)
    def flow(self, p):
        T = self.T
        try:
            return super().flow(p)
        except Exception as ex:                          # noqa: BLE001
            if not _is_unplaced(ex):
                raise
            m = re.fullmatch(r"(.*?\w+paccayā \([^()]*\)) ((?!\w+paccayā)[^\s(…].*)", p)
            if not m:
                # the head cut after its condition, the explanation with no dash opening on a number word
                # («… uppajjati hetupaccayā…pe… ekaṃ mahābhūtaṃ paṭicca…»: 1-01 reads «ekaṃ» as a count)
                m2 = re.fullmatch(r"(.*?\w+paccayā…)\s*((?!\w+paccayā)[^\s(…].*)", p)
                if not m2 or re.fullmatch(r"\S+\.?", m2.group(2)):
                    raise
                self.fired["explanation with no dash after a cut head"] += 1
                rest = m2.group(2)
                return super().flow(m2.group(1)) + " " + (cap(T.tr_expl(rest)) if rest[:1].isupper()
                                                           else T.tr_expl(rest))
            head, rest = m.group(1), m.group(2)
            self.fired["explanation after a head note (no dash)"] += 1
            hv = super().flow(head)
            if mm := re.fullmatch(r"(.+?) (\([^()]*\)) (\w+paccayā(?:…|\s|\.|$).*)", rest):
                a = T.tr_expl(mm.group(1))
                return (hv + ", " + a + " " + (T.INLINE_NOTES.get(mm.group(2)) or T.note_vi(mm.group(2))) + " "
                        + low(self.flow(mm.group(3))))
            return hv + ", " + T.tr_expl(rest)

    # --- build: the Pañhāvāra state per pair (a pair chapter has one Pañhāvāra in every pair) -----------------------
    PANHA_ON = ("Pañhāvāro",)
    PANHA_OFF = ("Paṭiccavāro", "Sahajātavāro", "Paccayavāro", "Nissayavāro", "Saṃsaṭṭhavāro", "Sampayuttavāro")

    def panha_state(self, ln, panha):
        if not ln.startswith("#"):
            return panha
        t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
        if t in self.PANHA_ON:
            return True
        if t in self.PANHA_OFF or t in self.titles or re.match(r"\d-\d\.? .*vāro$", t):
            return False
        return panha

    def tr_line(self, p, ctx):
        """1-02's line; a comma that 1-01's pañhā frames put after a time word before a cut («khoảnh khắc kết nối tái
        sinh,…») is dropped when the Pāli has no comma before that cut."""
        out = super().tr_line(p, ctx)
        if ",…" in out and ",…" not in self.norm_pali(p):
            self.fired["no comma before a cut"] += out.count(",…")
            out = out.replace(",…", "…")
        for bid, old, new, *n in self.vocab.get("LINE_FIX", []):     # irregular Pāli (cut, misplaced point): one place
            if ctx.get("bid") == bid and old in out:                  # each (n: the number of places in the line)
                self.T.need(out.count(old) == (n[0] if n else 1), f"LINE_FIX {bid} {old!r}")
                self.fired[f"LINE_FIX {bid} {old}"] += 1
                out = out.replace(old, new)
        return out

    def build(self, name):
        segs = S.segments_of(name)
        res, lineno, panha, errors = [], 0, False, []
        for seg in segs:
            bid = re.search(r"\^\S+$", seg[-1]).group(0)
            outseg = []
            for ln in seg:
                lineno += 1
                panha = self.panha_state(ln, panha)
                try:
                    outseg.append(self.tr_line(ln, {"bid": bid, "panha": panha}))
                except Exception as e:                   # noqa: BLE001
                    if not _is_unplaced(e):
                        raise
                    errors.append((lineno, bid, f"{type(e).__name__}: {e}"))
                    outseg.append("<<ERR>>")
            res.append(outseg)
        return res, errors

    def show(self, name, a, b):
        pl = [x for x in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines() if x.strip()]
        panha = False
        for k in range(1, int(b) + 1):
            panha = self.panha_state(pl[k - 1], panha)
            if k < int(a):
                continue
            print(f"[{k}] PI: {pl[k - 1]}")
            try:
                print(f"[{k}] VI: {self.tr_line(pl[k - 1], {'panha': panha})}")
            except Exception as e:                       # noqa: BLE001
                if not _is_unplaced(e):
                    raise
                print(f"[{k}] ERR: {type(e).__name__}: {e}")

    # --- build: extra checks -----------------------------------------------------------------------------------------
    def check_extra(self, segs):
        super().check_extra(segs)
        probs = []
        toks = "|".join(sorted((m.tok for m in self.pm if m.rewritten), key=len, reverse=True))
        left = re.compile(rf"\b(?:{toks})\w*|\b(?:hetu|nahetu|sahetuk|ahetuk|ceva|dhamm|paccay|paṭicca)\w*", re.I)
        for k, ln in enumerate((x for s in segs for x in s), 1):
            body = re.sub(r" ?\[[^\]]*\]", "", re.sub(r"\^\S+$", "", ln))
            if left.search(body):
                probs.append(f"line {k}: Pāli word left: {body[:90]!r}")
        assert not probs, "\n".join(probs[:40])


# =================================================================================================================
# notes-rails-<N>.md for a pair chapter
# =================================================================================================================
def pali_forms(mb, e="o"):
    """A member's Pāli citation for the notes: its surface with ending e (or the a-stem + e)."""
    if mb.rewritten:
        o = mb.pforms.get(e) or mb.pforms.get("o")
        return o[0]
    return mb.pali + e


def _ca(form):
    return form if form.endswith(" ca") else form + " ca"


def pair_notes(E, name, title, vocab, extra=(), reused=(), setter=False):
    T = E.T
    out = [f"# pi-7 rails {title}: " + ("the pair-family slots (setter for 3-01 … 4-01 and the combined chapters)"
                                         if setter else "pair members and new strings"), "",
           f"Generated by build_rails_{name[:4]}_vi.py (do not edit by hand). Format: Pāli = tiếng Việt. Every frame is "
           "1-01's, every slot 1-02's (Triplet), the shared-number locatives / condition chains / vāra-likeness notes "
           "2-07's install; " + ("this file sets the pair members and the pair-family frames." if setter else
                                  "this file lists the chapter's members and own strings.")]
    if setter:
        out += ["", "Later pair chapters: `P = importlib (spec_from_file_location) of rails\\build_rails_3-01_vi.py`; "
                "`E = P.Pair(tag, [P.PairDef(title, topic, a, b), …], vocab, titles={…})`; `E.run(name, 'adh-<N>', "
                "notes_path, notes_fn, reused)`; `notes_fn = lambda e: P.pair_notes(e, name, title, vocab, extra, "
                "reused)`. Members: `P.a_member(key, stem, vi)` (a regular a-stem, parsed as it stands), "
                "`P.aa_member(key, stem, vi)` (an a-stem rewritten to its token, so that the two members of a pair can "
                "be joined before a noun: «A và B»), "
                "`P.u_member(key, stem, vi, slot_only)` (hetu / nahetu), `P.i_member(key, stem, vi)` (rūpī / arūpī), "
                "`P.ceva_ca(key, vi, forms)` («hetu ceva sahetuko ca»), `P.ceva_na_ca(key, vi, first, second_forms)` "
                "(«sahetuko ceva na ca hetu»), `P.compound(key, vi, firsts, second)` («nahetu sahetuko»). Shared: "
                "pair_title, gocchaka_title, pair_vocab, PAIR_HEADINGS, PAIR_NOTES, DEFILE, HETU_FORMS, NAHETU_FIRST. "
                "Pair overrides of 1-02: norm_pali (member rewrite outside notes / variants), panha_state / build / "
                "show (one Pañhāvāra per pair), flow, nom_vi, obj_list, narr1, tr_panha_line_sentence, tr_line, "
                "check_extra."]

    def row(p, v):
        out.append(f"{p} = {v}")

    def h(t):
        out.extend(["", f"## {t}", ""])

    h("The pair-member slot pattern" if setter else "Members")
    for pd in E.pairs:
        row(f"{pd.title} (pair title, a heading without italics)", E.titles[pd.title])
        for mb in (pd.a, pd.b):
            row(f"{pali_forms(mb)} (member)", mb.vi)
    for k, v in E.titles.items():
        if k not in {pd.title for pd in E.pairs}:
            row(f"{k} (title)", v)
    if setter:
        row("member in a slot (Xaṃ dhammaṃ / Xo dhammo / Xassa dhammassa)", "«hiện tượng X» (1-02's cat): «hiện tượng "
            "là gốc rễ», «hiện tượng không phải là gốc rễ»")
        row("member after a noun (modifier)", "«noun + member»: «một khối không phải là gốc rễ», «chủ ý không phải là "
            "gốc rễ», «các khối có gốc rễ nhưng không phải là gốc rễ»")
        row("hetu outside a slot (the plain noun, slot_only)", "«gốc rễ» / «các gốc rễ»: «tùy thuộc vào gốc rễ mà có "
            "các khối gắn liền»")
        row("«X ceva Y ca» (fused, positive)", "«vừa là X vừa có Y» (pi-1 rails)")
        row("«Y ceva na ca X» (fused)", "«có Y nhưng không phải là X» (pi-1 rails)")
        row("«naX Y» (nahetu sahetuko)", "«không phải là X nhưng có Y» (termbase Nahetusahetukadukaṃ)")
        row("«naX aY» (nahetu ahetuko)", "«không phải là X và không có Y» (termbase Nahetuahetukapadaṃ)")
        row("Xdukaṃ (pair title)", "«Bộ đôi về <topic>» (pair_title)")
        row("Xgocchakaṃ", "«Nhóm về <topic>» (gocchaka_title)")
        row("*Xdukaṃ* (italic count group)", "1-01's «Bộ đôi khởi đầu bằng điều kiện X»")
        row("Xdukaṃ niṭṭhitaṃ.", "«Bộ đôi về <topic> đã hoàn tất.»")
    a, b = E.pairs[0].a, E.pairs[0].b
    ca, cb = cap(a.tok), b.tok
    for verb in T.VARA_LEAD:
        p = f"{ca}aṃ dhammaṃ {verb} {cb}o dhammo uppajjati hetupaccayā"
        row(f"{cap(pali_forms(a, 'aṃ'))} dhammaṃ {verb} {pali_forms(b)} dhammo uppajjati hetupaccayā", E.flow(p))
    row(f"{cap(pali_forms(a))} dhammo {pali_forms(b, 'assa')} dhammassa hetupaccayena paccayo.",
        T.tr_panha_line_sentence(f"{ca}o dhammo {cb}assa dhammassa hetupaccayena paccayo."))
    for pd in E.pairs[1:]:
        p = f"{cap(pd.a.tok)}aṃ dhammaṃ paṭicca {pd.b.tok}o dhammo uppajjati hetupaccayā"
        row(f"{cap(pali_forms(pd.a, 'aṃ'))} dhammaṃ paṭicca {pali_forms(pd.b)} dhammo uppajjati hetupaccayā",
            E.flow(p))
        row(f"{cap(_ca(pali_forms(pd.a)))} {_ca(pali_forms(pd.b))} dhammā (slot)", cap(E.cats([pd.a.key, pd.b.key])))
    for mb in E.pm:
        row(f"{pali_forms(mb)} + adhipati", T.PLEX[f"{mb.tok}ādhipati"][1])
        row(f"cetopariyañāṇena {pali_forms(mb)}-cittasamaṅgissa cittaṃ jānāti",
            E.narr1(f"cetopariyañāṇena {mb.tok}acittasamaṅgissa cittaṃ jānāti"))
    if setter:
        h("Frames set here (Pair, exposed for the later pair chapters)")
        for p, v in (
                ("alobhaṃ paṭicca adoso amoho", T.vara_clause("alobhaṃ paṭicca adoso amoho")),
                ("… adoso amoho sampayuttakā ca khandhā cittasamuṭṭhānañca rūpaṃ (three products)",
                 "«sự không sân hận, sự không si mê, các khối gắn liền và vật chất do tâm sinh ra» («A, B và C»)"),
                ("alobhañca sampayuttake ca khandhe paṭicca …", T.vara_clause("alobhañca sampayuttake ca khandhe paṭicca "
                                                                             "moho")),
                ("hetuñca mahābhūte ca paṭicca cittasamuṭṭhānaṃ rūpaṃ",
                 T.vara_clause("hetuñca mahābhūte ca paṭicca cittasamuṭṭhānaṃ rūpaṃ")),
                ("… sampayuttakānaṃ khandhānaṃ hetūnañca cittasamuṭṭhānānañca rūpānaṃ (datives with more than one ca)",
                 "«cho các khối gắn liền, cho các gốc rễ và cho vật chất do tâm sinh ra» (1-01: «và cho … và cho»)"),
                ("paṭisandhikkhaṇe…pe… inside a pañhā sentence", "«khoảnh khắc kết nối tái sinh…» (1-01's frames add "
                 "«,» before the cut: dropped where the Pāli has none)"),
                ("kusalākusale niruddhe <member> vipāko tadārammaṇatā uppajjati",
                 "«khi điều thiện và bất thiện đã chấm dứt, quả của nghiệp <member> sinh khởi theo cách lấy cùng đối "
                 "tượng ấy»"),
                ("ariyā <member> pahīne kilese paccavekkhanti", "«các bậc thánh quán xét các phiền não <member> đã được "
                                                                 "dứt bỏ»"),
                ("… Xpaccayā (note) <explanation with no dash> … (note) Ypaccayā… (^7-24-4)",
                 "«… do điều kiện X (…), <explanation> (…) do điều kiện Y…» (2-07's comma for a missing dash)"),
                ("… uppajjati hetupaccayā…pe… ekaṃ mahābhūtaṃ paṭicca…", "the explanation after the cut, 1-01's «ekaṃ» "
                 "count reading avoided"),
                ("… – A…pe… naadhipatipaccayā… (paripuṇṇaṃ) naanantarapaccayā…", "a bare chain closing the explanation, "
                 "notes after the cuts kept in place"),
                ("… (paripuṇṇaṃ nava), napurejāte nava (count items after an explanation)",
                 "«…, trường hợp không do điều kiện sinh trước có chín»"),
                ("purimo purimo / pacchimassa pacchimassa", "trước, trước nữa / sau, sau nữa (= 2-01)"),
                ("<member> cittasamuṭṭhānaṃ rūpaṃ / kaṭattārūpaṃ / upādārūpaṃ (MATTER)",
                 "«vật chất do tâm sinh ra <member>», «vật chất do nghiệp đã tạo sinh ra <member>», «vật chất phái sinh "
                 "<member>» (member after the phrase, = 1-02 combos and 2-17)"),
                ("Añca Bñca … / A ca B ca … (the two members of a pair before a noun; aa_member, u-, i-, compound "
                 "members)", "one pseudo member «A và B» (Pair.joins)"),
                ("… Añca Bñca…pe… (a joined pair cut in a dative list)", "«cho những gì A và B…»"),
                ("…, <member>e N (a member locative with a count)", "«…, ở phần về những gì <member> có N»"),
                ("pahīne kilese…pe… vikkhambhite kilese…pe…", "«quán xét các phiền não đã được dứt bỏ… quán xét các "
                 "phiền não đã bị đè nén…» (1-02: the verb cut by …pe… stays before its object)"),
                ("… cut pieces…pe… <frame with commas> (pañhā)", "the pieces, then the whole frame (1-02's narr_sub) "
                 "instead of the loose renderer"),
                ("… …pe… paṭisandhikkhaṇe…pe… <frame> (a time word between two cuts)", "a time chunk, not a failed NP"),
                ("modifiers with a member left before a cut", "joined with «, »: «là quả của nghiệp, không có tính va "
                 "chạm…»"),
                ("Natthipaccayena paccayo… (a line with no subject)", T.EXACT[
                    "Natthipaccayena paccayo… vigatapaccayena paccayo… avigatapaccayena paccayo."]),
                ("{X (syā.) evamuparipi tīsu ṭhānesu}", "[dị bản (Syā.): X; cũng vậy ở ba chỗ tiếp theo]"),
                ("Dhammānulome dukapaṭṭhānaṃ", PAIR_HEADINGS["Dhammānulome dukapaṭṭhānaṃ"]),
                ("(Tatiyo bhāgo)", PAIR_HEADINGS["(Tatiyo bhāgo)"]),
        ):
            row(p, v)
        h("Shared strings (pair_vocab, PAIR_NOTES)")
        for st, vi in DEFILE.items():
            row(f"{st}aṃ / {st}o / {st}assa", vi)
        row("hetuṃ / hetu (noun)", HETU_N)
        row("hetū / hetūnaṃ (noun)", "các gốc rễ")
        row("sampayuttakā ca khandhā", "các khối gắn liền")
        row("purejātaṃ vatthu (pañhā)", "chỗ dựa sinh trước")
        for k, v in pair_vocab()["FRAG"].items():
            row(f"{k} (cut piece)", v)
        for k, v in PAIR_NOTES.items():
            row(k, v)
    labels = {"NOTES": "note", "INLINE_NOTES": "note", "FRAG": "cut piece", "CLAUSES": "clause", "HEADINGS": "heading",
              "PLEX": "noun phrase", "MODS": "modifier", "ACC_OBJ": "narrative object", "EXACT": "sentence"}
    h("New strings of the chapter")
    for key in ("NOTES", "INLINE_NOTES", "FRAG", "CLAUSES", "PLEX", "MODS", "ACC_OBJ", "EXACT", "HEADINGS"):
        for k, v in vocab.get(key, {}).items():
            if setter and key == "INLINE_NOTES" and k in PAIR_NOTES:
                continue
            row(f"{k} ({labels[key]})", v[1] if key == "PLEX" else v)
    for sec, rows in extra:
        h(sec)
        for p, v in rows:
            row(p, v)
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
    row("1-01 SLIPS, 1-02's negated-run expansion, 2-07's GROUP_SLIPS", "applied unchanged where they occur")
    if reused:
        h("Reuse from pi-1 … pi-6 (asserted)")
        for p, v, bk in reused:
            row(f"{p} (pi-{bk})", v)
    out.append("")
    return "\n".join(out)


# =================================================================================================================
# Chapter 3-01-hetugocchaka
# =================================================================================================================
NAME = "3-01-hetugocchaka.md"
HETU = u_member("hetu", "hetu", "là gốc rễ", slot_only=True)                       # pi-1 «là gốc rễ»
NAHETU = u_member("nahetu", "nahetu", "không phải là gốc rễ")                       # pi-1, APPROVED §6 (positive)
SAHETUKA = a_member("sahetuka", "sahetuk", "có gốc rễ")                             # pi-1 / termbase
AHETUKA = a_member("ahetuka", "ahetuk", "không có gốc rễ")
HSAMP = a_member("hetusampayutta", "hetusampayutt", "gắn liền với gốc rễ")
HVIPP = a_member("hetuvippayutta", "hetuvippayutt", "không gắn liền với gốc rễ")
HS = ceva_ca("hs", "vừa là gốc rễ vừa có gốc rễ", {
    "aṃ": ["hetuñceva sahetukañca"], "o": ["hetu ceva sahetuko ca"], "assa": ["hetussa ceva sahetukassa ca"]},
    {"ādhipati": ["hetu ceva sahetukādhipati"]})
SN = ceva_na_ca("sn", "có gốc rễ nhưng không phải là gốc rễ", "sahetuk", HETU_FORMS)
HH = ceva_ca("hh", "vừa là gốc rễ vừa gắn liền với gốc rễ", {
    "aṃ": ["hetuñceva hetusampayuttañca"], "o": ["hetu ceva hetusampayutto ca"],
    "assa": ["hetussa ceva hetusampayuttassa ca"]},
    {"ādhipati": ["hetu ceva hetusampayuttādhipati"]})
HN = ceva_na_ca("hn", "gắn liền với gốc rễ nhưng không phải là gốc rễ", "hetusampayutt", HETU_FORMS)
NAHETU_FIRST = ["nahetu ", "nahetū ", "nahetuṃ ", "nahetussa ", "nahetūnaṃ ", "nahetu"]
NS = compound("ns", "không phải là gốc rễ nhưng có gốc rễ", NAHETU_FIRST, "sahetuk")
NA = compound("na", "không phải là gốc rễ và không có gốc rễ", NAHETU_FIRST, "ahetuk")
PAIRS = [
    PairDef("Hetudukaṃ", "gốc rễ", HETU, NAHETU),                                    # termbase
    PairDef("Sahetukadukaṃ", "những gì có gốc rễ", SAHETUKA, AHETUKA),
    PairDef("Hetusampayuttadukaṃ", "những gì gắn liền với gốc rễ", HSAMP, HVIPP),
    PairDef("Hetusahetukadukaṃ", "những gì vừa là gốc rễ vừa có gốc rễ", HS, SN),
    PairDef("Hetuhetusampayuttadukaṃ", "những gì vừa là gốc rễ vừa gắn liền với gốc rễ", HH, HN),
    PairDef("Nahetusahetukadukaṃ", "những gì không phải là gốc rễ nhưng có gốc rễ", NS, NA),
]
TITLES = {"Hetugocchakaṃ": gocchaka_title("gốc rễ")}                                # termbase
_c, _n = S.cname, (lambda st: TR.T1.name_of(st, True))
PAT = "mục về sự tùy thuộc"                    # paṭiccavāra (S.VARA)
YAVA_A = "cho đến chúng sinh Vô Tưởng"          # yāva asaññasattā (2-17)
PAIR_NOTES = {   # notes every pair chapter meets (explicit; the pair words inside a note are not rewritten)
    "(cakkaṃ)": "(vòng xoay)",                                                     # termbase Cakkaṃ
    "(yāva asaññasattā)": f"({YAVA_A})",
    "(saṃkhittaṃ, yāva asaññasattā)": f"(đã được tóm lược, {YAVA_A})",
    "(yāva asaññasattā kātabbaṃ)": f"(nên được làm {YAVA_A})",
    "(Sabbaṃ yāva asaññasattā tāva kātabbaṃ.)": f"(Tất cả nên được làm {YAVA_A}.)",
    "(yāva asaññasattā tāva vitthāro)": f"({YAVA_A} thì được trình bày chi tiết)",   # termbase vitthāro
    "(yāva asaññasattā moho natthi)": f"({YAVA_A}, không có sự si mê)",
    "(sabbe mahābhūtā yāva asaññasattā)": f"(tất cả các yếu tố cơ bản {YAVA_A})",
    "(paṭiccavārasadisaṃ)": f"(giống như {PAT})", "(paṭiccavārasadisaṃ.)": f"(giống như {PAT}.)",
    "(paṭiccavārasadisā)": f"(giống như {PAT})",
    "(paṭiccavārasadisaṃyeva)": f"(giống hệt như {PAT})",
    "(yathā paṭiccavārasadisaṃ)": f"(theo cách giống như {PAT})",
    "(anulomasahajātasadisā)": f"(giống như {_c('sahajāta')} trong chiều thuận)",       # (2-15 anulomasahajātasadisaṃ)
    "(evaṃ anumajjantena gaṇetabbaṃ)": "(nên đếm bằng cách rà soát lần lượt như vậy)",   # (2-02 … 2-05)
    "(Evaṃ vitthāretabbaṃ.)": "(Nên được trình bày chi tiết như vậy.)",
    "(Saṃkhittaṃ. Evaṃ vitthāretabbaṃ.)": "(Đã được tóm lược. Nên được trình bày chi tiết như vậy.)",
    "(saṃkhittaṃ. Evaṃ vibhajitabbaṃ)": "(đã được tóm lược. Nên được phân tích như vậy)",
    "(saṃkhittaṃ. Sabbattha nava, evaṃ gaṇetabbaṃ)": "(đã được tóm lược. Ở mọi chỗ đều có chín, nên đếm như vậy)",
    "(Sabbattha nava, evaṃ gaṇetabbaṃ)": "(Ở mọi chỗ đều có chín, nên đếm như vậy)",
    "(Sahajātavārepi evaṃ gaṇetabbaṃ.)": "(Trong mục về sự cùng sinh cũng nên đếm như vậy.)",
    "(Evaṃ avasesāpi dve gaṇanā gaṇetabbā.)": "(Hai cách đếm còn lại cũng nên đếm như vậy.)",
    "(paṭisandhi natthi, paripuṇṇaṃ)": "(không có sự kết nối tái sinh, đầy đủ)",
    "(dvīsupi paṭisandhi natthi)": "(ở cả hai cũng không có sự kết nối tái sinh)",
    "(paripuṇṇaṃ nava)": "(đầy đủ chín)",
    "(cattāripi kātabbāni)": "(cả bốn nên được làm)",                                  # termbase cattāripi, kātabbāni
    "(imaṃ nānaṃ)": "(đây là điểm khác)",
    "(ime pañca pañhā hetusadisā, ninnānaṃ)": f"(năm câu hỏi này giống như {_c('hetu')}, không khác)",
    "(yathā paṭhamagamanaṃ evaṃ ninnānaṃ)": "(cũng như hướng đi thứ nhất, không khác)",   # termbase paṭhamagamana
    "(paṭhamagamanaṃyeva)": "(chính là hướng đi thứ nhất)",
    "(paṭhamagamanaṃyeva, āvajjanā natthi. Rūpāyatanaṃ cakkhuviññāṇassa… phoṭṭhabbāyatanaṃ kāyaviññāṇassāti idaṃ "
    "natthi)": "(chính là hướng đi thứ nhất, không có sự hướng đến. Lĩnh vực hình sắc cho thức qua mắt… lĩnh vực vật "
               "xúc chạm cho thức qua thân: điều này không có)",
    "(tattha tattha ṭhitena imaṃ kātabbaṃ dutiyagamanasadisaṃ)":
        "(khi xuất phát từ mỗi chỗ, điều này nên được làm giống như hướng đi thứ hai)",
    "(rūpaṃ chaḍḍetvā arūpeyeva nava pañhā)": "(bỏ vật chất ra, chỉ trong phần phi vật chất có chín câu hỏi)",
    "(adhipatiyā nava pañhā pavatteyeva)":
        f"({TR.T1.count_place('adhipati', False)} có chín câu hỏi, chỉ trong đời sống)",   # termbase pavatteyeva
    "(jhānampi maggampi sahajātapaccayasadisā, bāhirā mahābhūtā natthi )":
        f"({_c('jhāna')} và {_c('magga')} cũng giống như {_c('sahajāta')}, không có các yếu tố cơ bản thuộc phần "
        f"bên ngoài)",
    "(napurejātasadisaṃ, arūpapañhāyeva)": f"(giống như {_n('purejāta')}, chỉ có câu hỏi về cõi không hình sắc)",
    "(ime dvepi paṭiccasadisā. Nissayapaccayo paccayavāre nissayapaccayasadiso.)":
        f"(cả hai điều kiện này cũng giống như {PAT}. {cap(_c('nissaya'))} giống như {_c('nissaya')} trong mục về sự "
        f"làm điều kiện.)",
    "(paṭiccavārasadisaṃ. Vipākavibhaṅge nava pañhā)":
        f"(giống như {PAT}. Trong phần phân tích {_c('vipāka')} có chín câu hỏi)",
    "(evaṃ indriyapaccayā vitthāretabbā. Nava)": f"({_c('indriya')} nên được trình bày chi tiết như vậy. Có chín)",
    "(Imesu dvīsu nava.)": "(Trong hai điều kiện này có chín.)",
    "(dutiyaupanissayasadisaṃ)": f"(giống như {_c('upanissaya')} thứ hai)",
    "(paṭiccavāre nissayapaccayasadisaṃ, iha ghaṭanā natthi)":
        f"(giống như {_c('nissaya')} trong {PAT}, ở đây không có kết hợp)",
    "(paṭiccavāre sahajātasadisaṃ, iha ghaṭanā natthi)":
        f"(giống như {_c('sahajāta')} trong {PAT}, ở đây không có kết hợp)",
    "(paṭiccavāre sampayuttasadisā cha pañhā)": f"(sáu câu hỏi giống như {_c('sampayutta')} trong {PAT})",
    "(iha ghaṭanā natthi, satta pañhā)": "(ở đây không có kết hợp, bảy câu hỏi)",
    "(pavattipaṭisandhi satta pañhā, iha ghaṭanā natthi)":
        "(đời sống và sự kết nối tái sinh, bảy câu hỏi, ở đây không có kết hợp)",
    "(ghaṭanā tīṇi, pavattipaṭisandhi paripuṇṇaṃ. Saṃkhittaṃ)":
        "(kết hợp có ba, đời sống và sự kết nối tái sinh đầy đủ. Đã được tóm lược)",
    "(tīṇipi paccayā paṭiccavāre hetusadisā)": f"(cả ba điều kiện đều giống như {_c('hetu')} trong {PAT})",
    "(yathā hetupaccayā evaṃ vitthāretabbaṃ, navapi vipākanti niyāmetabbaṃ)":
        f"(cũng như {_c('hetu')}, nên được trình bày chi tiết như vậy, cả chín đều nên được xác định là “quả của "
        f"nghiệp”)",
    "(indriyanti niyāmetabbaṃ, navapi paripuṇṇaṃ)": "(nên được xác định là “năng lực”, cả chín đều đầy đủ)",
    "(anantarasadisaṃ.)": f"(giống như {_c('anantara')}.)",
    "(anantarasadisaṃ. Āvajjanampi bhavaṅgampi natthi, āsevanapaccaye vajjetabbā navapi )":
        f"(giống như {_c('anantara')}. Sự hướng đến và dòng sống tiềm tàng cũng không có, trong {_c('āsevana')} "
        f"nên được loại trừ ở cả chín)",                                             # termbase vajjetabbā
    "(Mūlaṃ kātabbaṃ)": "(Phần khởi đầu nên được làm)",
    "(Mūlaṃ pucchitabbaṃ)": "(Phần khởi đầu nên được hỏi)",
    "(Dve mūlāni pucchitabbāni)": "(Hai phần khởi đầu nên được hỏi)",
    "(imesaṃ dvinnampi pañhānaṃ mūlāni pucchitabbāni)": "(các phần khởi đầu của cả hai câu hỏi này nên được hỏi)",
    "(Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadisā.)":
        "(Mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và mục về sự gắn liền "
        f"cũng giống như {PAT}.)",
    '(Sahajātavāropi paccayavāropi nissayavāropi paṭiccavārasadisāyeva pañhā. Mahābhūtesu niṭṭhitesu "vatthuṃ '
    'paccayā"ti kātabbā. Pañcāyatanāni anulomepi paccanīyepi yathā labbhanti tathā kātabbā. Saṃsaṭṭhavāropi '
    'sampayuttavāropi paripuṇṇo. Rūpaṃ natthi, arūpameva.)':
        f"(Mục về sự cùng sinh, mục về sự làm điều kiện và mục về sự nương tựa cũng có các câu hỏi giống hệt như {PAT}. "
        "Khi các yếu tố cơ bản đã xong, “lấy chỗ dựa làm điều kiện” nên được làm. Năm lĩnh vực nhận biết, trong chiều "
        "thuận cũng như trong chiều nghịch, có thể có như thế nào thì nên được làm như thế ấy. Mục về sự hòa lẫn và "
        "mục về sự gắn liền cũng đầy đủ. Không có vật chất, chỉ có phi vật chất.)",
}
VOCAB = G7.merge(G7.member_vocab([]), {
    "SLIPS": list(G7.GROUP_SLIPS) + [
        (r"\bādhipatiyā", "adhipatiyā", "slip ādhipatiyā = adhipatiyā (^7-24-201)"),
        (r"paccayo\.\((\d)\)", r"paccayo. (\1)", "missing space before the case count (^7-24-144)"),        (r"(?<=nahetū khandhā), ca tāva kātabbaṃ", " ca tāva kātabbaṃ",
         "misplaced comma in «yāva vatthu nahetū khandhā, ca tāva kātabbaṃ» (^7-24-22), rendered as meant"),
    ],
    "INLINE_NOTES": dict(PAIR_NOTES),
    "NOTES": {
        "(Iminā kāraṇena vitthāretabbaṃ yathā sahetukadukaṃ ninnānākaraṇaṃ.)":
            "(Nên được trình bày chi tiết theo cách này, như bộ đôi về những gì có gốc rễ, không có sự khác biệt.)",
        "(yathā hetusahetukadukaṃ evaṃ vitthāretabbaṃ, ninnānākaraṇaṃ)":
            "(cũng như bộ đôi về những gì vừa là gốc rễ vừa có gốc rễ, nên được trình bày chi tiết như vậy, không có sự "
            "khác biệt)",
        "(sahetukamūlakaṃ paṭiccavārasadisaṃ)": f"(chuỗi khởi đầu bằng hiện tượng có gốc rễ giống như {PAT})",
        "(nahetumūlakaṃ tīṇipi ekasadisaṃ)": "(chuỗi khởi đầu bằng hiện tượng không phải là gốc rễ: cả ba đều giống nhau)",
        "(Sahetuko ceva na ca hetumūlakaṃ tīṇipi ekasadisā.)":
            "(Chuỗi khởi đầu bằng hiện tượng có gốc rễ nhưng không phải là gốc rễ: cả ba đều giống nhau.)",
        "(Sahetuko ceva na ca hetumūlake iminākārena vitthāretabbā avasesā dve pañhā.)":
            "(Trong chuỗi khởi đầu bằng hiện tượng có gốc rễ nhưng không phải là gốc rễ, hai câu hỏi còn lại nên được "
            "trình bày chi tiết theo cách này.)",
        "(hetumūlake tīṇi)": "(trong chuỗi khởi đầu bằng hiện tượng là gốc rễ có ba)",
        "(vitthāretabbaṃ yāva. Nahetū khandhā)":
            "(nên được trình bày chi tiết cho đến. Các khối không phải là gốc rễ)",
        "(saṃkhittaṃ. Yāva vatthu nahetū ca khandhā tāva kātabbaṃ)":
            "(đã được tóm lược. Nên được làm cho đến chỗ dựa và các khối không phải là gốc rễ)",
        "(yāva vatthu nahetū khandhā ca tāva kātabbaṃ)":
            "(nên được làm cho đến chỗ dựa và các khối không phải là gốc rễ)",
    },
    "FRAG": {"paṭisandhikkhaṇe sahetuko": "khoảnh khắc kết nối tái sinh, một khối có gốc rễ"},
})
REUSED = [
    ("na hetū dhammā", "Các hiện tượng không phải là gốc rễ", "1"),
    ("hetū ceva dhammā sahetukā ca", "Các hiện tượng vừa là gốc rễ vừa có gốc rễ", "1"),
    ("sahetukā ceva dhammā na ca hetū", "Các hiện tượng có gốc rễ nhưng không phải là gốc rễ", "1"),
    ("hetū ceva dhammā hetusampayuttā ca", "Các hiện tượng vừa là gốc rễ vừa gắn liền với gốc rễ", "1"),
    ("hetusampayuttā ceva dhammā na ca hetū", "Các hiện tượng gắn liền với gốc rễ nhưng không phải là gốc rễ", "1"),
    ("hetū dhammā", "Các hiện tượng là gốc rễ", "1"),
    ("sahetukā dhammā / ahetukā dhammā", "Các hiện tượng không có gốc rễ", "1"),
    ("hetuvippayuttā dhammā", "Các hiện tượng không gắn liền với gốc rễ", "1"),
    ("Hetugocchakaṃ", "Nhóm về gốc rễ", "1"),
]
NOTES_MD = RAILS_DIR / "notes-rails-3-01.md"


def make_engine():
    E = Pair("3-01", PAIRS, VOCAB, titles=TITLES)
    return E


EXTRA = [
    ("Termbase notes (reported)", [
        ("Nahetuṃ / nahetu (positive pair member)", "«không phải là gốc rễ» (APPROVED §6: «không phải là» in the "
         "positive basis; the termbase entry «không phải loại gốc rễ» is the paccanīya form): adherence misses, "
         "decision-level"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
        ("Naārammaṇapaccayādi … (heading)", "1-01's «Phần không do điều kiện X và các mục khác» (termbase)"),
        ("hetu (member, in a slot)", "«là gốc rễ» = pi-1 «Các hiện tượng là gốc rễ» (termbase Hetuṃ «gốc rễ», «là» "
         "added for the predicate as pi-1)"),
        ("mūlaṃ / mūlāni (pañhā notes)", "«phần khởi đầu» (no termbase entry for this sense; mūlakaṃ «chuỗi khởi đầu» "
         "is the count series)"),
        ("nānaṃ (imaṃ nānaṃ)", "«điểm khác» (no entry; ninnānaṃ «không khác» as 2-01)"),
        ("iminākārena", "«theo cách này» (termbase iminākāreneva «theo đúng cách này»)"),
        ("-yeva in paṭiccavārasadisaṃyeva / paṭhamagamanaṃyeva", "«giống hệt như» / «chính là»"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("(vitthāretabbaṃ yāva. Nahetū khandhā) (^7-24-22)", "a stray full stop inside «yāva … nahetū khandhā»: kept "
         "(«cho đến. Các khối …»)"),
        ("Pacchājātā – nahetū ahetukā khandhā purejātassa…pe… (^7-24-193)", "the cut «purejātassa» keeps its noun: "
         "«cho thân này đã sinh ra trước…» (1-02's cut-ordinal rule)"),
        ("Kāyāyatanaṃ kāyaviññāṇassa… purejātaṃ vatthu ahetukānaṃ khandhānaṃ (^7-24-109)", "«purejātaṃ vatthu» read "
         "as «chỗ dựa sinh trước» (not a label)"),
        ("dve khandhe ca…pe…. (^7-24-161)", "«hai khối và…» as written"),
        ("(nahetumūlakaṃ tīṇipi ekasadisaṃ) / (hetumūlake tīṇi)", "read as the member series «chuỗi khởi đầu bằng hiện "
         "tượng không phải là gốc rễ / là gốc rễ» (the pañhā questions of that member), not the nahetu condition"),
    ]),
]


def notes_md(E):
    return pair_notes(E, NAME, "3-01-hetugocchaka", VOCAB, EXTRA, REUSED, setter=True)


def main():
    E = make_engine()
    E.run(NAME, "adh-3-01", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
