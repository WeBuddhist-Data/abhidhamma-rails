"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 3-09-mahantaraduka (the major intermediate pairs).

Built on build_rails_3-01_vi (the pair-family setter: Pair, members, pair notes; importlib, read-only), which runs
1-02's triplet slots, 1-01's body frames and 2-07's install; the cūḷantara chapter 3-02 (build_rails_3-02_vi,
importlib, read-only) gives its shared notes. This file gives the fourteen pairs (sārammaṇa, citta, cetasika,
cittasampayutta, cittasaṃsaṭṭha, cittasamuṭṭhāna, cittasahabhū, cittānuparivatti, cittasaṃsaṭṭhasamuṭṭhāna, … sahabhū,
… ānuparivatti, ajjhattika, upādā, upādinna), their members (pi-1 rails / termbase) and the chapter's own strings.

Two member kinds are new here (Pair9, a subclass of 3-01's Pair):
  * a member whose Pāli surface serves several cases (upādā / noupādā, indeclinable; cittasahabhū, the u-stem
    nominative singular and plural): in a slot its case is the case of «dhamma-» after it; elsewhere the case is the
    case of the next word that is not «ca» or a member
  * citta / cittasamuṭṭhāna as slot-only members (as 3-01's hetu): outside a category slot «cittaṃ» is the plain noun
    «tâm» and «cittasamuṭṭhānaṃ rūpaṃ» stays 1-01's matter phrase

usage: python -I -X utf8 -B build_rails_3-09_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_3-09_vi.py --show a b (debug)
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


P = _load("build_rails_3-01_vi.py", "build_rails_3_01_vi__p9")          # pair-family setter (read-only)
C2 = _load("build_rails_3-02_vi.py", "build_rails_3_02_vi__p9")         # cūḷantara pairs (read-only)
NAME = "3-09-mahantaraduka.md"
_c = S.cname
_n = P._n
PAT = P.PAT
A_ENDS = P.A_ENDS + ("akā", "akānaṃ")


def a_forms(stem, extra_ends=()):
    """{ending: [surface]} of an a-stem member (every ending of 3-01's compound, plus -akā / -akānaṃ)."""
    out = {e: [f"{stem}{e}"] for e in A_ENDS + tuple(extra_ends)}
    out["ādhipati"] = [f"{stem}ādhipati"]
    out["acittasamaṅgissa"] = [f"{stem}acittasamaṅgissa"]
    return out


def member(key, stem, vi, slot_only=False, extra=None):
    """An a-stem member rewritten to its token (3-01's aa_member); slot_only: rewritten only in a category slot."""
    return P.PM(key, "x" + key, vi, a_forms(stem), slot_only, extra)


def forms_member(key, vi, forms):
    return P.PM(key, "x" + key, vi, forms)


# =================================================================================================================
# Members (pi-1 rails «Bộ đôi xen giữa lớn» / termbase)
# =================================================================================================================
SAR = member("sar", "sārammaṇ", "có đối tượng")                                          # pi-1
ANAR = member("anar", "anārammaṇ", "không có đối tượng")
CIT = member("cit", "citt", "là tâm", slot_only=True,                                     # pi-1 «là tâm»
             extra={"ādhipati": ["cittādhipati"], "acittasamaṅgissa": ["cittacittasamaṅgissa"]})
NOCIT = member("nocit", "nocitt", "không phải là tâm")
CET = member("cet", "cetasik", "là yếu tố đồng hành với tâm")                            # pi-1 / termbase
ACET = member("acet", "acetasik", "không phải là yếu tố đồng hành với tâm")
CSP = member("csp", "cittasampayutt", "gắn liền với tâm")
CVP = member("cvp", "cittavippayutt", "không gắn liền với tâm")
CSS = member("css", "cittasaṃsaṭṭh", "hòa lẫn với tâm")
CVS = member("cvs", "cittavisaṃsaṭṭh", "không hòa lẫn với tâm")
CSM = member("csm", "cittasamuṭṭhān", "do tâm sinh ra")                                  # (CSM_PROTECT)
NCSM = member("ncsm", "nocittasamuṭṭhān", "không do tâm sinh ra")                        # pi-1 (positive basis)


def u_forms(stem):
    """«cittasahabhū»: the u-stem forms; the nominative «-ū» (sg. / pl.) is decided by its context (AMBIG)."""
    return {"aṃ": [f"{stem}uṃ", f"{stem}u"], "añca": [f"{stem}uñca"], "o": [f"{stem}ū"], "assa": [f"{stem}ussa"],
            "ānaṃ": [f"{stem}ūnaṃ"], "ānañca": [f"{stem}ūnañca"], "ādhipati": [f"{stem}ūdhipati"],
            "acittasamaṅgissa": [f"{stem}ucittasamaṅgissa"]}


def i_forms(stem):
    """«cittānuparivatti»: the i-stem forms (the nominative written -i or -ī)."""
    return {"aṃ": [f"{stem}iṃ"], "añca": [f"{stem}iñca"], "o": [f"{stem}ī", f"{stem}i"], "ā": [f"{stem}ino"],
            "assa": [f"{stem}issa"], "ānaṃ": [f"{stem}īnaṃ"], "ānañca": [f"{stem}īnañca"],
            "ādhipati": [f"{stem}ādhipati"], "acittasamaṅgissa": [f"{stem}icittasamaṅgissa"]}


CSHB = forms_member("cshb", "cùng tồn tại với tâm", u_forms("cittasahabh"))              # pi-1
NCSHB = forms_member("ncshb", "không cùng tồn tại với tâm", u_forms("nocittasahabh"))
CANU = forms_member("canu", "vận hành theo tâm", i_forms("cittānuparivatt"))
NCANU = forms_member("ncanu", "không vận hành theo tâm", i_forms("nocittānuparivatt"))
_SS = "vừa hòa lẫn với tâm vừa do tâm sinh ra"
CSSS = member("csss", "cittasaṃsaṭṭhasamuṭṭhān", _SS)                                    # pi-1 / termbase
NCSSS = member("ncsss", "nocittasaṃsaṭṭhasamuṭṭhān", f"không phải {_SS}")
CSSSH = forms_member("csssh", f"{_SS} vừa cùng tồn tại với tâm", u_forms("cittasaṃsaṭṭhasamuṭṭhānasahabh"))
NCSSSH = forms_member("ncsssh", f"không phải {_SS} vừa cùng tồn tại với tâm",
                      u_forms("nocittasaṃsaṭṭhasamuṭṭhānasahabh"))
CSSSA = forms_member("csssa", f"{_SS} vừa vận hành theo tâm", i_forms("cittasaṃsaṭṭhasamuṭṭhānānuparivatt"))
NCSSSA = forms_member("ncsssa", f"không phải {_SS} vừa vận hành theo tâm",
                      i_forms("nocittasaṃsaṭṭhasamuṭṭhānānuparivatt"))
AJJ = member("ajj", "ajjhattik", "thuộc phần bên trong")                                # pi-1 / termbase
BAH = member("bah", "bāhir", "thuộc phần bên ngoài")


def indecl_forms(word):
    """upādā / noupādā: one surface for every case (AMBIG); the compounds with -cittasamaṅgissa / -adhipati."""
    return {"o": [word], "ādhipati": [f"{word}dhipati"], "acittasamaṅgissa": [f"{word}cittasamaṅgissa"]}


UPA = forms_member("upa", "phái sinh", indecl_forms("upādā"))                            # pi-1 «phái sinh»
NOUPA = forms_member("noupa", "không phải là phái sinh", {**indecl_forms("noupādā"), "o": ["noupādā", "no upādā"]})
UPD = member("upd", "upādinn", "do nghiệp tạo ra")                                       # pi-1 / termbase
ANUPD = member("anupd", "anupādinn", "không do nghiệp tạo ra")
AMBIG = {"upādā", "noupādā", "no upādā", "cittasahabhū", "nocittasahabhū", "cittasaṃsaṭṭhasamuṭṭhānasahabhū",
         "nocittasaṃsaṭṭhasamuṭṭhānasahabhū"}

PAIRS = [
    P.PairDef("Sārammaṇadukaṃ", "những gì có đối tượng", SAR, ANAR),                        # termbase
    P.PairDef("Cittadukaṃ", "tâm", CIT, NOCIT),                                              # (as Hetudukaṃ)
    P.PairDef("Cetasikadukaṃ", "yếu tố đồng hành với tâm", CET, ACET),                       # termbase
    P.PairDef("Cittasampayuttadukaṃ", "những gì gắn liền với tâm", CSP, CVP),
    P.PairDef("Cittasaṃsaṭṭhadukaṃ", "những gì hòa lẫn với tâm", CSS, CVS),
    P.PairDef("Cittasamuṭṭhānadukaṃ", "những gì do tâm sinh ra", CSM, NCSM),
    P.PairDef("Cittasahabhūdukaṃ", "những gì cùng tồn tại với tâm", CSHB, NCSHB),
    P.PairDef("Cittānuparivattidukaṃ", "những gì vận hành theo tâm", CANU, NCANU),
    P.PairDef("Cittasaṃsaṭṭhasamuṭṭhānadukaṃ", f"những gì {_SS}", CSSS, NCSSS),
    P.PairDef("Cittasaṃsaṭṭhasamuṭṭhānasahabhūdukaṃ", f"những gì {_SS} vừa cùng tồn tại với tâm", CSSSH, NCSSSH),
    P.PairDef("Cittasaṃsaṭṭhasamuṭṭhānānuparivattidukaṃ", f"những gì {_SS} vừa vận hành theo tâm", CSSSA, NCSSSA),
    P.PairDef("Ajjhattikadukaṃ", "những gì thuộc phần bên trong", AJJ, BAH),
    P.PairDef("Upādādukaṃ", "những gì phái sinh", UPA, NOUPA),
    P.PairDef("Upādinnadukaṃ", "những gì do nghiệp tạo ra", UPD, ANUPD),
]
TITLES = {"Mahantaradukaṃ": "Bộ đôi xen giữa lớn"}                                          # pi-1 / termbase
CITTA_N = "tâm"                                                                            # termbase cittaṃ


# =================================================================================================================
# The engine: 3-01's Pair with context-decided member cases
# =================================================================================================================
SLOT_CASE = {"dhammaṃ": "aṃ", "dhammo": "o", "dhammā": "o", "dhammassa": "assa"}


MATTER_N = ("cittasamuṭṭhānaṃ", "cittasamuṭṭhānañca", "kaṭattārūpaṃ", "upādārūpaṃ", "rūpaṃ", "kaṭattā")
MATTER_D = ("cittasamuṭṭhānānaṃ", "cittasamuṭṭhānānañca", "kaṭattārūpānaṃ", "upādārūpānaṃ", "rūpānaṃ")


def _case_of(word):
    """The a-stem ending that agrees with the word after an ambiguous member."""
    w = low(word).rstrip(".,;…)")
    if w in MATTER_N:
        return "aṃ"
    if w in MATTER_D:
        return "ānaṃ"
    for end, e in (("ānañca", "ānaṃ"), ("ānaṃ", "ānaṃ"), ("annaṃ", "ānaṃ"), ("assa", "assa"), ("añca", "aṃ"),
                   ("aṃ", "aṃ"), ("uṃ", "aṃ"), ("o", "o"), ("ū", "ā"), ("ā", "ā"), ("e", "e")):
        if w.endswith(end):
            return e
    return "ā"


# «cittasamuṭṭhānaṃ rūpaṃ» / «cittasamuṭṭhānānañca rūpānaṃ» stay 1-01's matter phrases (not the pair member)
CSM_PROTECT = re.compile(r"\s+(?:ca\s+)?rūp(?:aṃ|ānaṃ)(?!\w)")
# «bāhiraṃ… āhārasamuṭṭhānaṃ…», «bāhiraṃ āhārasamuṭṭhānaṃ utusamuṭṭhānaṃ …» stay 1-01's matter chain («… hay …»)
BAH_PROTECT = re.compile(r"…|\s+(?:āhāra|utu)samuṭṭhān")
# an ambiguous member with «ca» before matter: «tayo mahābhūtā upādā ca rūpaṃ», «… noupādā ca cittasamuṭṭhānaṃ
# rūpaṃ» = «upādāñca rūpaṃ» (the member joined to the matter phrase; not after another «X ca»)
AMBIG_CA = re.compile(r"(?<!\bca )(?<![Cc]a )\b(" + "|".join(sorted(map(re.escape, AMBIG), key=len, reverse=True))
                      + r") ca (?=(" + "|".join(MATTER_N + MATTER_D) + r")(?!\w))")


def _is_unplaced(e):
    return type(e).__name__ in ("Unplaced", "KeyError")


class Pair9(P.Pair):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self._install9()

    # --- member rewriting -------------------------------------------------------------------------------------------
    def _rewrite(self, t):
        def ca_sub(m):
            surf = low(m.group(1))
            base = next(mb.tok for mb in self.pm if mb.rewritten and surf in mb.surfaces())
            e = "añca" if low(m.group(2)) in MATTER_N else "ānañca"
            self.fired["ambiguous member with «ca» before matter"] += 1
            return self._keepcase(m.group(1), base + e) + " "
        t = AMBIG_CA.sub(ca_sub, t)
        return super()._rewrite(t)
    def _slot_sub(self, m):
        items = []
        for mm in self.slot_item.finditer(m.group(1)):
            surf = low(mm.group(0))
            tok, e = self.slot_surf[surf]
            if surf in AMBIG:
                e = SLOT_CASE[m.group(2)]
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
        surf = low(m.group(0))
        if surf.startswith("cittasamuṭṭhān") and CSM_PROTECT.match(m.string, m.end()):
            self.fired["«cittasamuṭṭhāna- rūpa-» kept as 1-01's matter phrase"] += 1
            return m.group(0)
        if surf.startswith("bāhir") and BAH_PROTECT.match(m.string, m.end()):
            self.fired["«bāhiraṃ… / bāhiraṃ āhārasamuṭṭhānaṃ …» kept as 1-01's matter chain"] += 1
            return m.group(0)
        if surf not in AMBIG:
            return super()._mod_sub(m)
        self.fired["ambiguous member: case from the next word"] += 1
        nxt = "ā"
        for w in m.string[m.end():].split():
            wl = low(w.rstrip(".,;…"))
            if wl == "ca" or wl in self.mod_surf or wl.startswith("x"):
                continue
            nxt = _case_of(w)
            break
        base = next(mb.tok for mb in self.pm if mb.rewritten and surf in mb.surfaces())
        return self._keepcase(m.group(0), base + nxt)

    # --- a head whose condition chain carries counts after cuts («… naadhipatipaccayā… pañca… naanantarapaccayā…») --
    NUMW = r"(?:ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava)"
    CHAIN_TAIL = re.compile(rf"(.*?\w+paccayā)((?:…|\s|\([^()]*\)|\w+paccayā(?=[\s…(.]|$)|{NUMW}(?=[\s…(.]|$))+?)(\.?)$")

    def flow(self, p):
        T = self.T
        try:
            return super().flow(p)
        except Exception as ex:                          # noqa: BLE001
            if not _is_unplaced(ex) or " – " in p:
                raise
            m = self.CHAIN_TAIL.fullmatch(p)
            if not m or not re.search(rf"{self.NUMW}…", p):
                raise
            self.fired["counts inside a cut condition chain"] += 1
            out, last = super().flow(m.group(1)), "ABL"
            for tok in re.findall(rf"\([^()]*\)|…|\s+|\w+paccayā|{self.NUMW}", m.group(2)):
                if tok == "…":
                    out, last = out.rstrip() + S.PE, "ELL"
                elif tok.isspace():
                    out = out if out.endswith(" ") else out + " "
                elif tok.startswith("("):
                    out, last = out.rstrip() + " " + (T.INLINE_NOTES.get(tok) or T.note_vi(tok)), "NOTE"
                elif tok.endswith("paccayā"):
                    st, neg = T.abl_word(tok)
                    if last == "ABL" and out.endswith(" "):
                        out = out[:-1] + ", "
                    out, last = out + T.abl_vi(st, neg), "ABL"
                else:
                    out, last = out + f"có {T.num_vi(tok)}", "CNT"
            out = out.rstrip()
            return out + ("." if m.group(3) and not out.endswith(S.PE) else "")

    # --- a line of «Xpaccayā N» counts («Anantarapaccayā tīṇi, samanantarapaccayā tīṇi, …») -------------------------
    ABL_COUNTS = re.compile(rf"((?:\w+paccayā {NUMW}(?:, |…\s*))*\w+paccayā {NUMW})\.( \^\S+)?")

    def tr_line(self, p, ctx):
        if not p.startswith("#") and (m := self.ABL_COUNTS.fullmatch(p.replace("…pe…", "…"))):
            T = self.T
            self.fired["a line of «Xpaccayā N» counts"] += 1
            out = ""
            for item, sep in re.findall(rf"(\w+paccayā {self.NUMW})(, |…\s*|$)", m.group(1)):
                abl, n = item.split(" ")
                st, neg = T.abl_word(abl)
                out += f"{T.abl_vi(st, neg)} có {T.num_vi(n)}" + (S.PE + " " if sep.startswith("…") else sep)
            return cap(out.strip()) + "." + (m.group(2) or "")
        return super().tr_line(p, ctx)

    # --- narrative clauses: plural «uppajjanti», a subject of several words after «ārabbha» / «garuṃ katvā» -----------
    def narr1(self, lc):
        if m := re.fullmatch(r"(.+?) (ārabbha|garuṃ katvā) (.+?) uppajja(?:ti|nti)", lc):
            o = self._try(self.obj_list, m.group(1))
            s = self._try(self.nom_vi, m.group(3))
            if o is not None and s is not None:
                self.fired["«X ārabbha Y uppajjanti» with a phrase subject"] += 1
                how = "làm đối tượng" if m.group(2) == "ārabbha" else "làm điều trân trọng"
                return f"lấy {o} {how} mà {s} sinh khởi"
        if lc.endswith(" uppajjanti"):
            r = self._try(super().narr1, lc[:-len("uppajjanti")] + "uppajjati")
            if r is not None:
                return r
            s = self._try(self.nom_vi, lc[:-len(" uppajjanti")])
            if s is not None:
                self.fired["«Y uppajjanti» with a phrase subject"] += 1
                return f"{s} sinh khởi"
        return super().narr1(lc)

    # --- frames of this chapter on top of 3-01 ---------------------------------------------------------------------
    def _install9(self):
        E, T = self, self.T
        for mb in self.members:                       # «nocittasaṃsaṭṭhasamuṭṭhānaṃ rūpaṃ», «upādā ca rūpaṃ»
            v = f"vật chất {mb.vi}"
            T.FIXED_NP.setdefault(f"{mb.tok}aṃ rūpaṃ", v)
            T.PLEX.setdefault(f"{mb.tok}aṃ rūpaṃ", ("N", v))
            T.CA_PRODUCTS.setdefault(f"{mb.tok}añca rūpaṃ", v)
            T.PLEX.setdefault(f"{mb.tok}añca rūpaṃ", ("N+", v))
            T.PLEX.setdefault(f"{mb.tok}ānaṃ rūpānaṃ", ("D", v))
            T.PLEX.setdefault(f"{mb.tok}ānañca rūpānaṃ", ("D+", v))
        # a bare count or a «Xpaccayā N» count as an explanation clause; a cut «X ca…» / «Xñca…»
        orig_clause = T.vara_clause

        def note_of(n):
            return T.INLINE_NOTES.get(n) or T.note_vi(n)

        def vara_clause(c):
            try:
                return orig_clause(c)
            except Exception as ex:                      # noqa: BLE001
                if not _is_unplaced(ex):
                    raise
                cs = c.strip()
                if low(cs) in S.PALI_NUM:                 # «paṭisandhikkhaṇe ekaṃ» (2-01 «… có bốn»)
                    E.fired["bare count in an explanation"] += 1
                    return f"có {T.num_vi(low(cs))}"
                if (m := re.fullmatch(r"(.+?) (\([^()]*\)) (\w+)", cs)) and low(m.group(3)) in S.PALI_NUM:
                    E.fired["note and count after a clause"] += 1       # «… khandhā (…) tīṇi»
                    return f"{vara_clause(m.group(1))} {note_of(m.group(2))} có {T.num_vi(low(m.group(3)))}"
                if m := re.fullmatch(r"(.+?)\s*(\([^()]*\))", cs):     # «ekaṃ (saṃkhittaṃ)», «dve (…)»
                    E.fired["note after a clause"] += 1
                    return vara_clause(m.group(1)) + " " + note_of(m.group(2))
                first, _, rest = cs.partition(" ")
                if rest and low(first) in T.TIME:               # 1-01's «time, …» before a count / a cut phrase
                    v = T.TIME[low(first)] + ", " + vara_clause(rest)
                    return cap(v) if cs[:1].isupper() else v
                if (m := re.fullmatch(r"(\w+paccayā) (\w+)", cs)) and low(m.group(2)) in S.PALI_NUM:
                    E.fired["«Xpaccayā N» count"] += 1
                    st, neg = T.abl_word(m.group(1))
                    v = f"{T.abl_vi(st, neg)} có {T.num_vi(low(m.group(2)))}"
                    return cap(v) if cs[:1].isupper() else v
                if m := re.fullmatch(r"(.+?)(?: ca|(?<=ñ)ca)", cs):      # «kāyāyatanaṃ ca…», «kāyāyatanañca…»
                    x = m.group(1)
                    x = x[:-1] + "ṃ" if x.endswith("ñ") else x
                    try:
                        v = T.np_vi(x)
                    except Exception as ex2:             # noqa: BLE001
                        if not _is_unplaced(ex2):
                            raise
                        raise ex
                    E.fired["cut «X ca…» piece"] += 1
                    return f"{v} và"
                try:                                      # a cut object before «…» («… ekaṃ khandhañca cittañca…»)
                    v = T.np_vi(cs)
                except Exception as ex2:                 # noqa: BLE001
                    if not _is_unplaced(ex2):
                        raise
                    raise ex
                E.fired["cut noun phrase as a clause"] += 1
                return v

        T.vara_clause = vara_clause
        # «A B-ñca», «A-ñca B-ñca C-ñca»: conjuncts joined «A và B» / «A, B và C»
        orig_np = T.np_vi

        def np_vi(p):
            try:
                return orig_np(p)
            except Exception as ex:                      # noqa: BLE001
                if not _is_unplaced(ex):
                    raise
                ws = p.split()
                parts, cur, nca = [], [], set()
                for i, w in enumerate(ws):
                    if w == "ca":
                        continue
                    if w.endswith("ñca") and len(w) > 3:
                        cur.append(w[:-3] + "ṃ")
                        nca.add(len(parts))
                        parts.append(cur)
                        cur = []
                    else:
                        cur.append(w)
                        if i + 1 < len(ws) and ws[i + 1] == "ca":
                            parts.append(cur)
                            cur = []
                if cur:
                    parts.append(cur)

                def try_np(words):
                    try:
                        return orig_np(" ".join(words))
                    except Exception as ex2:             # noqa: BLE001
                        if not _is_unplaced(ex2):
                            raise
                        return None

                outs, i = [], 0
                while i < len(parts):
                    v = try_np(parts[i])
                    if v is not None:
                        outs.append(v)
                        i += 1
                        continue
                    if i + 1 < len(parts) and (v := try_np(parts[i] + parts[i + 1])) is not None:
                        outs.append(v)                   # «sampayuttake ca khandhe»: «ca» inside one phrase
                        i += 2
                        continue
                    pt = parts[i]                        # «bāhiraṃ ekaṃ khandhaṃ cittañca» = «A B-ñca»
                    a, b = (try_np(pt[:-1]), try_np(pt[-1:])) if len(pt) > 1 and i in nca else (None, None)
                    if a is None or b is None:
                        raise ex
                    outs += [a, b]
                    i += 1
                if len(outs) < 2:
                    raise ex
                E.fired["conjuncts «A, B và C»"] += 1
                return T.join_items(outs)                # D1

        T.np_vi = np_vi
        # a product «A B ca» («cittaṃ sampayuttakā khandhā ca» = «tâm và các khối gắn liền»)
        orig_products = T.products_vi

        def products_vi(p):
            try:
                return orig_products(p)
            except Exception as ex:                      # noqa: BLE001
                if not _is_unplaced(ex):
                    raise
                ws = p.split()
                if len(ws) > 2 and ws[-1] == "ca":
                    for k in range(1, len(ws) - 1):
                        try:
                            a, b = np_vi(" ".join(ws[:k])), np_vi(" ".join(ws[k:-1]))
                        except Exception as ex2:         # noqa: BLE001
                            if not _is_unplaced(ex2):
                                raise
                            continue
                        E.fired["product «A B ca»"] += 1
                        return T.join_and(a, b)
                raise

        T.products_vi = products_vi
        # a comma inside a note of an explanation («… (paṭisandhikkhaṇe dvepi kātabbā, yāva ajjhattikā mahābhūtā) …»)
        orig_expl = T.tr_expl

        def tr_expl(e):
            try:
                return orig_expl(e)
            except Exception as ex:                      # noqa: BLE001
                if not _is_unplaced(ex) or not re.search(r"\([^()]*, [^()]*\)", e):
                    raise
                E.fired["comma inside a note of an explanation"] += 1
                return orig_expl(re.sub(r"\([^()]*\)", lambda m: m.group(0).replace(", ", "\x00"), e))

        T.tr_expl = tr_expl
        orig_note = T.note_vi

        def note_vi(n):
            return orig_note(n.replace("\x00", ", "))

        T.note_vi = note_vi
        self.note_vi = note_vi
        # a count line whose locative lost its number to a cut («…, naadhipatiyā…pe… nasamanantare tīṇi, …»)
        orig_count = T.tr_count

        def tr_count(s):
            try:
                return orig_count(s)
            except Exception as ex:                      # noqa: BLE001
                if not _is_unplaced(ex):
                    raise
                m = re.search(r", (\w+)…\s*(?=(\w+) (\w+))", s)
                if not (m and T.is_loc(m.group(1)) and T.is_loc(m.group(2)) and m.group(3).rstrip(".,") in S.PALI_NUM):
                    raise
                E.fired["a locative cut before its number"] += 1
                st, neg = T.loc_word(m.group(1))
                head = orig_count(s[:m.start()] + ".").rstrip(".")
                tail = tr_count(s[m.end():])
                return f"{head}, {T.count_place(st, neg)}{S.PE} {tail}"

        T.tr_count = tr_count
        orig_is_count = T.is_count_sentence

        def is_count_sentence(s):
            try:
                return orig_is_count(s)
            except Exception as ex:                      # noqa: BLE001
                if not _is_unplaced(ex) or "cut after the first locative" not in str(ex):
                    raise
                return True

        T.is_count_sentence = is_count_sentence
        # a pañhā frame, a note, then its count («nissayapaccayena paccayo (paccayavāre nissayasadisā) pañca»)
        base_piece = E.piece_vi

        def piece_vi(p):
            if (m := re.fullmatch(r"\s*(.+?paccayena paccayo) (\([^()]*\)) (\w+)\s*", p)) \
                    and low(m.group(3)) in S.PALI_NUM:
                E.fired["frame, note, count"] += 1
                return f"{base_piece(m.group(1))} {note_of(m.group(2))} có {T.num_vi(low(m.group(3)))}"
            if (m := re.fullmatch(r"\s*purimā purimā (x\w+?)ā\s*", p)) and E.member_of(m.group(1) + "ā") is not None:
                # «purimā purimā sārammaṇā…pe…» (the noun cut): «những gì có đối tượng trước, trước nữa…»
                E.fired["«purimā purimā X…» with its noun cut"] += 1
                return f"những gì {E.by_key[E.member_of(m.group(1) + 'ā')].vi} trước, trước nữa"
            return base_piece(p)

        E.piece_vi = piece_vi
        for d in (T.INLINE_NOTES,):
            for k in [k for k in d if ", " in k]:
                d[k.replace(", ", "\x00")] = d[k]


def citta_vocab():
    nouns = {"cittaṃ": (CITTA_N + "{M}", False), "cittañca": (CITTA_N + "{M}", False),
             "cittassa": (CITTA_N + "{M}", False)}
    plex = {"cittaṃ": ("N", CITTA_N), "cittassa": ("D", CITTA_N), "cittañca": ("N+", CITTA_N)}
    ca_prod = {"cittañca": CITTA_N}
    for _vin, _ay, _ind, _vi, _objp, _objvi in S.SENSE:
        ca_prod[f"{_vin}viññāṇañca"] = f"thức qua {_vi}"
        plex[f"{_vin}viññāṇasahagatānañca khandhānaṃ"] = ("D+", f"các khối có thức qua {_vi} đi kèm")
    for st, vi in (("upekkh", "bình thản"), ("sukh", "dễ chịu"), ("dukkh", "khó chịu")):   # pi-1 / pi-3 rails
        plex[f"{st}indriyañca"] = ("N+", f"năng lực {vi}")
        plex[f"{st}indriyaṃ"] = ("N", f"năng lực {vi}")
    return {"NOUNS": nouns, "NOUN_CASE": {"cittaṃ": "N", "cittassa": "D"}, "PLEX": plex,
            "ACC_OBJ": {"cittaṃ": CITTA_N}, "CA_PRODUCTS": ca_prod}


PAC = "mục về sự làm điều kiện"                     # paccayavāra (S.VARA)
G1 = "hướng đi thứ nhất"                            # termbase paṭhamagamanasadisaṃ
NNK = "không có sự khác biệt"                       # ninnānākaraṇaṃ (3-01)
PS = "khoảnh khắc kết nối tái sinh"                 # paṭisandhikkhaṇe (1-01 TIME)
APS = "khoảnh khắc kết nối tái sinh không có gốc rễ"  # ahetukapaṭisandhikkhaṇe (1-01 TIME)
D_CSM = P.pair_title("những gì do tâm sinh ra")     # termbase cittasamuṭṭhānaduke
D_CSHB = P.pair_title("những gì cùng tồn tại với tâm")
D_CSSS = P.pair_title(f"những gì {_SS}")
ARA_ADH, SAH_ADH = "chủ đạo theo đối tượng", "chủ đạo theo sự cùng sinh"   # (1-01 sub-kinds)
NIKKH = "các thuật ngữ đã được nêu ra"              # nikkhittapadāni (no termbase entry)
NOTES_3_09 = {
    "(Evaṃ itare dve gaṇanāpi sampayuttavārāpi kātabbā.)":
        "(Hai cách đếm còn lại và các mục về sự gắn liền cũng nên được làm như vậy.)",
    "(Evaṃ itare dve gaṇanāpi sampayuttavāropi sabbe kātabbā.)":
        "(Hai cách đếm còn lại và mục về sự gắn liền, tất cả cũng nên được làm như vậy.)",
    "(Evaṃ itare dve gaṇanāpi sampayuttavāropi kātabbo.)":
        "(Hai cách đếm còn lại và mục về sự gắn liền cũng nên được làm như vậy.)",
    "(Evaṃ itare dve gaṇanāpi sampayuttavāropi kātabbā.)":
        "(Hai cách đếm còn lại và mục về sự gắn liền cũng nên được làm như vậy.)",
    "(Evaṃ itare dve gaṇanāpi nissayavāropi kātabbo.)":
        "(Hai cách đếm còn lại và mục về sự nương tựa cũng nên được làm như vậy.)",
    "(Itare dve gaṇanāpi sampayuttavāropi sabbaṃ kātabbaṃ.)":
        "(Hai cách đếm còn lại và mục về sự gắn liền, tất cả cũng nên được làm.)",
    "(Itare dve gaṇanāpi sampayuttavāropi kātabbo.)":
        "(Hai cách đếm còn lại và mục về sự gắn liền cũng nên được làm.)",
    "(Cittasaṃsaṭṭhadukaṃ yathā cittasampayuttadukaṃ evaṃ kātabbaṃ, ninnānākaraṇaṃ.)":
        f"({P.pair_title('những gì hòa lẫn với tâm')}, cũng như {low(P.pair_title('những gì gắn liền với tâm'))}, "
        f"nên được làm như vậy, {NNK}.)",
    "(Imaṃ cittasamuṭṭhānadukaṃ paccayavāre ārammaṇasadisaṃ.)":
        f"({D_CSM} này, trong {PAC}, giống như {_c('ārammaṇa')}.)",
    "(Sabbaṃ kātabbaṃ.)": "(Tất cả nên được làm.)",
    '(Evaṃ navapi pañhā kātabbā. "Ahetuka"nti niyāmetabbaṃ. Yathā anulome labbhati evaṃ kātabbaṃ. Tīṇi moho yathā '
    'cittasamuṭṭhānaduke evameva kātabbā.)':
        "(Cả chín câu hỏi cũng nên được làm như vậy. Nên được xác định là “không có gốc rễ”. Trong chiều thuận có thể có "
        f"như thế nào thì nên được làm như vậy. Ba câu có sự si mê nên được làm đúng như trong {low(D_CSM)}.)",
    "(Evaṃ navapi pañhā kātabbā.)": "(Cả chín câu hỏi cũng nên được làm như vậy.)",
    "(Evaṃ dve pañhā pavattipaṭisandhi kātabbā.)":
        "(Như vậy, hai câu hỏi về đời sống và sự kết nối tái sinh nên được làm.)",          # (2-17 «Evaṃ satta pañhā …»)
    "(Sabbe navapi pañhā kātabbā, paṭiccavārasadisā.)": f"(Tất cả chín câu hỏi cũng nên được làm, giống như {PAT}.)",
    "(Yathā cittasahabhūduke ārammaṇaṃ evaṃ kātabbaṃ, ninnānākaraṇaṃ.)":
        f"(Cũng như {_c('ārammaṇa')} trong {low(D_CSHB)}, nên được làm như vậy, {NNK}.)",
    "(Ekāyeva adhipati kātabbā, navapi pañhā.)": "(Chỉ một yếu tố chủ đạo nên được làm, cả chín câu hỏi.)",
    "(Idha atthi sabbaṭṭhāne sahajātaṃ paccayavārasadisaṃ.)":
        f"(Ở đây, ở {_c('atthi')}, ở mọi chỗ, phần cùng sinh giống như {PAC}.)",
    "(Sabbe padā vibhajitabbā paṭhamaghaṭanānayena)":
        "(Tất cả các thuật ngữ nên được phân tích theo phương pháp của kết hợp thứ nhất)",
    "(Upādinnamūlake tīṇi. )": "(Trong chuỗi khởi đầu bằng hiện tượng do nghiệp tạo ra có ba.)",   # termbase
    "(Yathā nikkhittapadāni vibhajitabbāni paripuṇṇāni)": f"(Theo {NIKKH}, nên được phân tích đầy đủ)",
    "(Mūlaṃ)": "(Phần khởi đầu)",
    "(Purejātasadisaṃ ninnānākaraṇaṃ)": f"(Giống như {_c('purejāta')}, {NNK})",
    "(Ārammaṇādhipati sahajātādhipati kātabbā)": f"({cap(ARA_ADH)}, {SAH_ADH} nên được làm)",
    "(Sabbe pañhā pavattipaṭisandhiyā kātabbā asammohantena.)":
        "(Tất cả các câu hỏi về đời sống và sự kết nối tái sinh nên được làm một cách không nhầm lẫn.)",
    "(Pūritvā kātabbaṃ, ninnānākaraṇaṃ)": f"(Nên được làm cho đầy đủ, {NNK})",
    "(Ahetukanti sabbattha niyāmetabbaṃ, ekaṃyeva mohaṃ mūlapade.)":
        "(Ở mọi chỗ nên được xác định là “không có gốc rễ”, chỉ một sự si mê ở thuật ngữ khởi đầu.)",
    "(Pañcaviññāṇampi kātabbaṃ.)": "(Năm loại thức cũng nên được làm.)",
    "(Cittasamuṭṭhānadukasadisaṃ.)": f"(Giống như {low(D_CSM)}.)",
    "(Channampi imesaṃ pañcaviññāṇamūlā kātabbā.)":
        "(Các phần khởi đầu bằng năm loại thức của cả sáu điều này cũng nên được làm.)",
    "(Paccayavārassa pañcaviññāṇaṃ channampi mūlā kātabbā.)":
        f"(Năm loại thức của {PAC}: các phần khởi đầu của cả sáu cũng nên được làm.)",
    "(Navapi pañhā cittasamuṭṭhānadukasadisā.)": f"(Cả chín câu hỏi cũng giống như {low(D_CSM)}.)",
    "(Imampi ekaṃ kabaḷīkāraāhārasadisaṃ)": f"(Một câu này cũng giống như {C2.FOOD})",
    "(Navapi pañhā.)": "(Cả chín câu hỏi.)",
    "(Yathā cittasahabhūdukaṃ, evaṃ kātabbaṃ, ninnānākaraṇaṃ)":
        f"(Cũng như {low(D_CSHB)}, nên được làm như vậy, {NNK})",
    "(Tīṇipi pacchājātā.)": "(Cả ba đều sinh ra sau.)",                                  # termbase pacchājātā
    "(Tīṇipi sahajātā, nānākkhaṇikā)": "(Cả ba đều là cùng sinh, khác thời điểm)",
    "(Sabbaṃ saṃkhittaṃ.)": "(Tất cả đã được tóm lược.)",
    "(Pañcaviññāṇampi pavesetvā tīṇiyeva moho.)": "(Sau khi đưa cả năm loại thức vào, chỉ ba câu có sự si mê.)",
    "(Purejātaṃ purejātasadisaṃ.)": f"(Phần sinh trước giống như {_c('purejāta')}.)",
    "(Sabbe padā paṭhamaghaṭanānayena vibhajitabbā)":
        "(Tất cả các thuật ngữ nên được phân tích theo phương pháp của kết hợp thứ nhất)",
    "(Tīṇiyeva moho.)": "(Chỉ ba câu có sự si mê.)",
    "(Sabbe mahābhūte tīṇiyeva moho.)": "(Tất cả các yếu tố cơ bản, chỉ ba câu có sự si mê.)",
    "(Ante tīṇi ārammaṇādhipatiyeva)": f"(Ở cuối, ba câu chỉ có {ARA_ADH})",
    "(Dve.)": "(Hai.)",
    "(Ekamūlānaṃ ekā ghaṭanā)": "(Những câu có một phần khởi đầu có một kết hợp)",
    "(Vitthāretabbaṃ)": "(Nên được trình bày chi tiết)",
}
INLINE_3_09 = {
    "(paccayavāre nissayasadiso)": f"(giống như {_c('nissaya')} trong {PAC})",        # (3-01 «paṭiccavāre …»)
    "(paccayavāre nissayasadisaṃ)": f"(giống như {_c('nissaya')} trong {PAC})",
    "(yāva mahābhūtā)": "(cho đến các yếu tố cơ bản)",
    "(paṭhamagamanasadisaṃ ninnānākaraṇaṃ, imaṃ nānaṃ)": f"(giống như {G1}, {NNK}, đây là điểm khác)",
    "(dvepi gamanā paṭhamagamanasadisaṃ ninnānākaraṇaṃ.)": f"(cả hai hướng đi cũng giống như {G1}, {NNK}.)",
    "(tīṇipi garukārammaṇā kātabbā, ārammaṇādhipatiyeva)":
        f"(cả ba câu đều nên được làm với đối tượng được trân trọng, chỉ có {ARA_ADH})",          # termbase garukārammaṇā
    "(ārammaṇādhipatiyeva)": f"(chỉ có {ARA_ADH})",
    "(ime dve pūretukāmena kātabbā, purimagamanasadisaṃ)":
        "(hai câu này nên được làm bởi người muốn làm cho đầy đủ, giống như hướng đi trước)",  # termbase pūretukāmena
    "(ime dvepi pūretukāmena sabbattha kātabbā, paṭhamagamanasadisaṃ ninnānākaraṇaṃ)":
        f"(cả hai câu này nên được làm ở mọi chỗ bởi người muốn làm cho đầy đủ, giống như {G1}, {NNK})",
    "(purejātasadisaṃ, saṃkhittaṃ)": f"(giống như {_c('purejāta')}, đã được tóm lược)",
    "(purejātasadisaṃ ninnānākaraṇaṃ)": f"(giống như {_c('purejāta')}, {NNK})",
    "(purejātasadisaṃ, ninnānākaraṇaṃ)": f"(giống như {_c('purejāta')}, {NNK})",
    "(purejātasadisaṃ ninnānaṃ)": f"(giống như {_c('purejāta')}, không khác)",
    "(purejātasadisaṃ purejātaṃ kātabbaṃ.)": f"(phần sinh trước nên được làm giống như {_c('purejāta')}.)",
    "(paṭisandhikkhaṇepi dve)": f"({PS} cũng có hai)",
    "(paṭisandhikkhaṇe dvepi kātabbā, saṃkhittaṃ)": f"({PS}, cả hai cũng nên được làm, đã được tóm lược)",
    "(paṭisandhikkhaṇe dvepi kātabbā)": f"({PS}, cả hai cũng nên được làm)",            # (2-07 «… tīṇipi kātabbā»)
    "(paṭisandhikkhaṇe dvepi kātabbā, yāva ajjhattikā mahābhūtā)":
        f"({PS}, cả hai cũng nên được làm, cho đến các yếu tố cơ bản thuộc phần bên trong)",
    "(ahetukapaṭisandhikkhaṇe dvepi kātabbā)": f"({APS}, cả hai cũng nên được làm)",
    "(paṭisandhikkhaṇe ekaṃ)": f"({PS} có một)",                                           # (2-01 «… có bốn»)
    "(paṭisandhikkhaṇe ekaṃ, saṃkhittaṃ)": f"({PS} có một, đã được tóm lược)",
    "(paṭisandhikkhaṇe dve)": f"({PS} có hai)",
    "(paṭisandhikkhaṇe dve, saṃkhittaṃ)": f"({PS} có hai, đã được tóm lược)",
    "(paṭisandhikkhaṇe dvepi)": f"({PS}, cả hai)",
    "(paṭisandhikkhaṇe)": f"({PS})",
    "(paṭisandhikkhaṇe ekaṃ kātabbaṃ)": f"({PS}, một câu nên được làm)",
    "(paṭisandhikkhaṇe ekaṃ kātabbaṃ, saṃkhittaṃ)": f"({PS}, một câu nên được làm, đã được tóm lược)",
    "(paṭisandhikkhaṇe dve kātabbā)": f"({PS}, hai câu nên được làm)",
    "(paṭisandhikkhaṇe tīṇi kātabbā)": f"({PS}, ba câu nên được làm)",
    "(paṭisandhikkhaṇe tīṇipi kātabbā)": f"({PS}, cả ba cũng nên được làm)",            # (= 2-07)
    "(paṭisandhikkhaṇe dvepi paṭiccavārasadisā)": f"({PS}, cả hai cũng giống như {PAT})",
    "(paṭisandhikkhaṇe tīṇipi kātabbā paṭiccavārasadisā)": f"({PS}, cả ba cũng nên được làm giống như {PAT})",
    "(paṭisandhikkhaṇe dvepi kātabbā paṭiccavārasadisā)": f"({PS}, cả hai cũng nên được làm giống như {PAT})",
    "(paṭisandhiyā dve kātabbā)": "(ở sự kết nối tái sinh, hai câu nên được làm)",
    "(Nava pañhā pañcaviññāṇampi yathā ārammaṇapaccayā evaṃ kātabbaṃ, tīsuyeva moho.)":
        f"(Chín câu hỏi và cả năm loại thức nên được làm như ở {_c('ārammaṇa')}, chỉ trong ba câu có sự si mê.)",
    "(evaṃ pañcapi pañhā kātabbā, tīṇiyeva moho. Saṃkhittaṃ)":
        "(cả năm câu hỏi cũng nên được làm như vậy, chỉ ba câu có sự si mê. Đã được tóm lược)",
    "(Mūlaṃ pucchitabbaṃ )": "(Phần khởi đầu nên được hỏi)",                                # stray space dropped
    "(evaṃ tīṇi kātabbāni, paṭhamagamanasadisaṃ.)": f"(ba câu nên được làm như vậy, giống như {G1}.)",
    "(āvajjanāpi vuṭṭhānampi natthi)": "(sự hướng đến và sự xuất khỏi cũng không có)",   # (3-01 «Āvajjanampi …»)
    "(paccayavārasadisaṃ)": f"(giống như {PAC})",
    "(paccayavārasadisā, pañhāghaṭanā natthi)": f"(giống như {PAC}, không có kết hợp các câu hỏi)",
    "(Mūlaṃ pucchitabbaṃ, tīṇi upanissayā)": "(Phần khởi đầu nên được hỏi, ba loại nương tựa mạnh mẽ)",
    "(yāva asaññasattā kātabbā)": f"(nên được làm {P.YAVA_A})",                            # (= 2-17)
    "(ārabbha kātabbā)": "(nên được làm theo cách “lấy làm đối tượng”)",
    "(tīṇipi ārammaṇādhipati, sahajātādhipatipi kātabbā)":
        f"(cả ba, {ARA_ADH} và cả {SAH_ADH} cũng nên được làm)",
    "(vuṭṭhānaṃ natthi)": "(không có sự xuất khỏi)",                                        # termbase vuṭṭhānassa
    "(itare dve gaṇanā, imassa sadisāyeva kātabbā)": "(hai cách đếm còn lại nên được làm giống hệt như cách này)",
    "(tīṇi kātabbā, vuṭṭhānaṃ natthi)": "(ba câu nên được làm, không có sự xuất khỏi)",
    "(tīṇi pañhā kātabbā)": "(ba câu hỏi nên được làm)",                                     # (2-07 «tisso pañhā …»)
    "(paccayavārasadisaṃ paṭisandhipi pavattipi kātabbā sabbesampi pañhānaṃ.)":
        f"(giống như {PAC}, cả sự kết nối tái sinh và đời sống đều nên được làm cho tất cả các câu hỏi.)",
    "(anulomagaṇanā kātabbā)": "(cách đếm theo chiều thuận nên được làm)",                 # termbase anulomagaṇanā
    "(arūpaṃ sabbaṃ uddharitabbaṃ.)": "(toàn bộ phần phi vật chất nên được trích xuất.)",   # termbase uddharitabbaṃ
    "(evaṃ itare dvepi gaṇanā kātabbā)": "(cả hai cách đếm còn lại cũng nên được làm như vậy)",
    "(paṭiccavārasadisaṃ, sabbe mahābhūtā)": f"(giống như {PAT}, tất cả các yếu tố cơ bản)",
    "(sabbe mahābhūtā paṭiccasadisaṃ)": f"(tất cả các yếu tố cơ bản giống như {PAT})",
    "(paṭiccasadisaṃ, sabbe mahābhūtā)": f"(giống như {PAT}, tất cả các yếu tố cơ bản)",
    "(paṭiccasadisā)": f"(giống như {PAT})",
    "(tīṇi, moho)": "(ba, sự si mê)",
    "(cittasamuṭṭhānadukasadisaṃ, ninnānākaraṇaṃ)": f"(giống như {low(D_CSM)}, {NNK})",
    "(cittasamuṭṭhānadukasadisā)": f"(giống như {low(D_CSM)})",
    "(cittasamuṭṭhānadukasadisā.)": f"(giống như {low(D_CSM)}.)",
    "(ārammaṇādhipatipi sahajātādhipatipi kātabbā)": f"(cả {ARA_ADH} và {SAH_ADH} cũng nên được làm)",
    "(ārammaṇādhipatipi sahajātādhipatipi imesampi tiṇṇaṃ kātabbā.)":
        f"(cả {ARA_ADH} và {SAH_ADH} cũng nên được làm cho cả ba điều này.)",
    "(nocittasahabhū mūlaṃyeva labbhati, cittasamuṭṭhānadukasadisā. Tīṇipi ninnānākaraṇaṃ)":
        f"(chỉ có thể có phần khởi đầu bằng hiện tượng không cùng tồn tại với tâm, giống như {low(D_CSM)}. Cả ba "
        f"cũng {NNK})",
    "(sabbaṃ paṭisandhiyaṃ kātabbaṃ, sahajātaṃ purejātampi)":
        "(tất cả nên được làm ở sự kết nối tái sinh, cùng sinh và cả sinh trước)",
    "(yathā cittasahabhūdukaṃ evaṃ imaṃ dukaṃ kātabbaṃ, ninnānākaraṇaṃ)":
        f"(cũng như {low(D_CSHB)}, bộ đôi này nên được làm như vậy, {NNK})",
    "(dvepi adhipatī kātabbā)": "(cả hai yếu tố chủ đạo cũng nên được làm)",                # termbase adhipatī
    "(dvepi adhipati kātabbā)": "(cả hai yếu tố chủ đạo cũng nên được làm)",
    "(dve adhipatī tiṇṇampi kātabbā)": "(hai yếu tố chủ đạo nên được làm cho cả ba)",
    "(tiṇṇampi ekāyeva adhipati)": "(cả ba đều chỉ một yếu tố chủ đạo)",                 # termbase ekāyeva
    "(navapi pañhā cittasahabhūdukasadisā, ninnānākaraṇaṃ)":
        f"(cả chín câu hỏi cũng giống như {low(D_CSHB)}, {NNK})",
    "(cittasahabhūdukasadisā, ninnānākaraṇaṃ)": f"(giống như {low(D_CSHB)}, {NNK})",
    "(cittasahabhūdukasadisā, ninnānākaraṇaṃ.)": f"(giống như {low(D_CSHB)}, {NNK}.)",
    "(cittasahabhūdukasadisā ninnānākaraṇā.)": f"(giống như {low(D_CSHB)}, {NNK}.)",
    "(sabbattha nava, anulomamātikā)": f"(ở mọi chỗ đều có chín, {C2.MAT_A})",
    "(yathā cittasaṃsaṭṭhasamuṭṭhānadukaṃ, evaṃ imampi dukaṃ, ninnānākaraṇaṃ)":
        f"(cũng như {low(D_CSSS)}, bộ đôi này cũng vậy, {NNK})",
    "(yathā cittasaṃsaṭṭhasamuṭṭhānadukasadisaṃ, ninnānākaraṇaṃ)":
        f"(theo cách giống như {low(D_CSSS)}, {NNK})",                                         # (3-01 «yathā … sadisaṃ»)
    "(anulomaṃ)": "(chiều thuận)", "(paccanīyaṃ)": "(chiều nghịch)",
    "(saṃkhittaṃ, sabbaṃ kātabbaṃ)": "(đã được tóm lược, tất cả nên được làm)",
    "(tiṇṇampi ekasadisā)": "(cả ba đều giống nhau)",                                        # termbase ekasadisā
    "(tīṇipi pūretvā kātabbā, cittassāti kātabbā, sampayuttakānañcāti kātabbā)":
        "(cả ba nên được làm cho đầy đủ, “cho tâm” nên được làm, “và cho các khối gắn liền” nên được làm)",
    "(nava pañhā kātabbā)": "(chín câu hỏi nên được làm)",
    "(sabbaṃ vitthāretabbaṃ)": "(tất cả nên được trình bày chi tiết)",
    "(sahajātapaccayavārasadisaṃ ninnānākaraṇaṃ, paṭhamagamanasadisaṃyeva.)":
        f"(giống như {_c('sahajāta')} trong {PAC}, {NNK}, giống hệt như {G1}.)",
    "(noupādāmūlake tīṇi, paṭisandhikkhaṇe tīṇipi kātabbā)":
        f"(trong chuỗi khởi đầu bằng hiện tượng không phải là phái sinh có ba, {PS}, cả ba cũng nên được làm)",
    "(yāva asaññasattā, evaṃ tīṇi noupādāmūlake)":
        f"({P.YAVA_A}, cũng vậy, trong chuỗi khởi đầu bằng hiện tượng không phải là phái sinh có ba)",
    "(noupādāmūlake tīṇipi paṭiccasadisā, ninnānākaraṇā)":
        f"(trong chuỗi khởi đầu bằng hiện tượng không phải là phái sinh, cả ba cũng giống như {PAT}, {NNK})",
    "(tīṇipi paṭiccasadisā, ninnānākaraṇā)": f"(cả ba cũng giống như {PAT}, {NNK})",
    "(anulomamātikā vitthāretabbā)": f"({C2.MAT_A} nên được trình bày chi tiết)",
    "(yāva utusamuṭṭhānaṃ)": "(cho đến những gì do thời tiết sinh ra)",                     # termbase utusamuṭṭhānaṃ
    "(upādinnamūlake tīṇi, paṭhamasseva rūpajīvitindriyaṃ, itaresu natthi)":
        "(trong chuỗi khởi đầu bằng hiện tượng do nghiệp tạo ra có ba, chỉ ở trường hợp thứ nhất có năng lực sống "
        "thuộc vật chất, ở các trường hợp còn lại không có)",                                  # termbase paṭhamasseva
    "(saṃkhittaṃ, yathā nikkhittapadāni vitthāretabbāni)":
        f"(đã được tóm lược, nên được trình bày chi tiết theo {NIKKH})",
    "(saṃkhittaṃ, yathā nikkhittapadāni vibhajitabbāni)": f"(đã được tóm lược, nên được phân tích theo {NIKKH})",
    "(paṭhamagamanasadisaṃ)": f"(giống như {G1})",                                       # (= 2-17)
    "(paṭhamagamanaṃ)": f"({G1})",
    "(tīṇi, paṭhamagamanasadisaṃ ninnānākaraṇaṃ)": f"(ba, giống như {G1}, {NNK})",
    "(paṭiccasadisā, pañhāghaṭanā natthi)": f"(giống như {PAT}, không có kết hợp các câu hỏi)",
    "(iminākāreneva pacchājāto vitthāretabbo)":
        f"({_c('pacchājāta')} nên được trình bày chi tiết theo đúng cách này)",          # termbase iminākāreneva
    "(navapi pañhā cittasahabhūdukasadisā)": f"(cả chín câu hỏi cũng giống như {low(D_CSHB)})",
    "(evaṃ navapi pañhā kātabbā)": "(cả chín câu hỏi cũng nên được làm như vậy)",
    "(pacchājātasadisaṃ kātabbaṃ)": f"(nên được làm giống như {_c('pacchājāta')})",
    "(pañca pañhā kātabbā. Tīṇi. Moho)": "(năm câu hỏi nên được làm. Ba. Sự si mê)",
    "(nahetusadisaṃ, moho natthi)": f"(giống như {_n('hetu')}, không có sự si mê)",
    "(paccayavāre nissayasadisā)": f"(giống như {_c('nissaya')} trong {PAC})",
    "(paṭiccavāre sahajātasadisā)": f"(giống như {_c('sahajāta')} trong {PAT})",       # (3-01 «… sahajātasadisaṃ»)
    "(paṭiccavāre aññamaññasadisaṃ)": f"(giống như {_c('aññamañña')} trong {PAT})",
    "(paccayasadisā)": f"(giống như {PAC})",                                              # read as paccayavāra
    "(evaṃ nava pañhā kātabbā. Paccayavāre pañcaviññāṇampi kātabbaṃ, tīṇiyeva moho)":
        f"(chín câu hỏi nên được làm như vậy. Trong {PAC}, năm loại thức cũng nên được làm, chỉ ba câu có sự si mê)",
    "(saṃkhittaṃ. Tīṇiyeva moho)": "(đã được tóm lược. Chỉ ba câu có sự si mê)",
    "(evaṃ pañca kātabbā, tīṇiyeva moho)": "(năm câu nên được làm như vậy, chỉ ba câu có sự si mê)",
    "(mahābhūtā chasupi pañhesu kātabbā, adhipatiyā tīsu natthi.)":
        f"(các yếu tố cơ bản nên được làm ở cả sáu câu hỏi, {P.TR.T1.count_place('adhipati', False)} không có ở ba "
        f"câu.)",
    "(cittasamuṭṭhānadukasadisaṃ)": f"(giống như {low(D_CSM)})",
    "(cittasahabhūgamanasadisā, ekaṃyeva kabaḷīkāraṃ āhāraṃ)":
        f"(giống như hướng đi của những gì cùng tồn tại với tâm, chỉ một {C2.FOOD})",  # termbase …gamanasadisaṃ
    "(Pacchājātaṃ pacchājātasadisaṃ kātabbaṃ, ninnānākaraṇaṃ)":
        f"(Phần sinh sau nên được làm giống như {_c('pacchājāta')}, {NNK})",
}
SLIPS_3_09 = [
    (r"\beka khandh", "ekaṃ khandh", "slip eka khandhañca = ekaṃ khandhañca (^7-32-241)"),
    (r"\bcitañca\b", "cittañca", "slip citañca = cittañca (^7-32-284)"),
    (r"\buppajanti\b", "uppajjanti", "slip uppajanti = uppajjanti (termbase uppajanti)"),
    (r"\(saṃkhittaṃ\. \((\d)\)", r"(saṃkhittaṃ). (\1)", "the «)» of a note missing before the case count"),
    (r"(vitthāretabbāni)\. \((\d)\)", r"\1). (\2)", "the «)» of a note missing before the case count"),
    (r"anantarūpanissayo pakatūpanissayo", "anantarūpanissayo, pakatūpanissayo", "missing comma between two labels"),
    (r"\bkaṭattā rūpānaṃ", "kaṭattārūpānaṃ", "spacing kaṭattā rūpānaṃ = kaṭattārūpānaṃ"),
    (r"\b(\w+) dhammassa ca (\w+) dhammassa ca\b", r"\1 ca \2 ca dhammassa",
     "«A dhammassa ca B dhammassa ca» read as the usual «A ca B ca dhammassa» (same sense)"),
    (r"\b(\w+) dhammañca (\w+) dhammañca dhammaṃ\b", r"\1 ca \2 ca dhammaṃ",
     "«A dhammañca B dhammañca dhammaṃ» (dhamma written twice more) read as «A ca B ca dhammaṃ»"),
    (r"\bimassa (\w+) kāyassa ca (\w+) kāyassa ca\b", r"imassa \1 ca \2 ca kāyassa",
     "«imassa A kāyassa ca B kāyassa ca» read as «imassa A ca B ca kāyassa» (same sense)"),
    (r"aniccato… vipassa(?:ti|nti)…", "aniccato…",
     "a cut insight clause «X aniccato…pe… vipassati…pe…»: the verb stands before the object (3-01's rule), the two "
     "cuts meet in one «…»"),
    (r"(nava), (\(paccayavārasadisā\))", r"\1 \2", "stray comma before a note dropped (^7-32-343)"),
    (r"– cittasaṃsaṭṭhā sampayuttakā khandhā", "– cittaṃ saṃsaṭṭhā sampayuttakā khandhā",
     "slip cittasaṃsaṭṭhā = cittaṃ saṃsaṭṭhā (^7-32-209; so ^7-32-115, -256, -296, -339)"),
    (r"ahetukā nocitte khandhā vicikicchāsahagate", "ahetukā nocittā khandhā, vicikicchāsahagate",
     "slip nocitte khandhā = nocittā khandhā, and the missing comma before the next clause (^7-32-65)"),
]
SAMPADA = {"cakkhu": "mắt", "sota": "tai", "ghāna": "mũi", "jivhā": "lưỡi", "kāya": "thân", "vaṇṇa": "vẻ đẹp",
           "sadda": "âm thanh", "gandha": "mùi", "rasa": "vị"}                                # termbase …sampadaṃ
VOCAB = P.G7.merge(P.G7.member_vocab([]), P.G7.merge(citta_vocab(), {
    "SLIPS": list(C2.VOCAB["SLIPS"]) + SLIPS_3_09,
    "LINE_FIX": [
        ("^7-32-124", "cho sự trong sạch. làm điều kiện bằng điều kiện chủ đạo cho con đường",
         "cho sự trong sạch, cho con đường"),                # «vodānassa. maggassa phalassa»: a stray Pāli stop
        ("^7-32-124", "Niết-bàn cho sự chuyển đổi dòng dõi",
         "Niết-bàn làm điều kiện bằng điều kiện chủ đạo cho sự chuyển đổi dòng dõi"),
        ("^7-32-404", "năng lực thân làm điều kiện bằng điều kiện năng lực cho thức qua thân năng lực sống thuộc vật "
         "chất cho vật chất", "năng lực thân cho thức qua thân, năng lực sống thuộc vật chất làm điều kiện bằng điều kiện "
         "năng lực cho vật chất"),                           # kāyaviññāṇassa rūpajīvitindriyaṃ: no comma in the Pāli
        ("^7-32-360", "Cùng sinh – cùng sinh: các khối thuộc phần bên trong làm",
         "Cùng sinh – các khối thuộc phần bên trong cùng sinh làm"),             # Sahajātaṃ – sahajātā ajjhattikā khandhā
        ("^7-32-220", "các khối do tâm sinh ra sinh ra sau làm", "các khối sinh ra sau, do tâm sinh ra, làm"),
        ("^7-32-391", "… có hai… (3)", "… hai… (3)"),                                                  # dve [mahābhūte]
    ],
    "INLINE_NOTES": {**P.PAIR_NOTES, **C2.INLINE_3_02, **INLINE_3_09},
    "NOTES": {**C2.NOTES_3_02, **NOTES_3_09},
    "PURIMA": {"purimaṃ purimaṃ": "trước, trước nữa"},                                   # (= purimā purimā)
    "CLAUSES": {
        "uposathakammaṃ katvā taṃ paccavekkhati assādeti abhinandati":
            "thực hành ngày trai giới thì quán xét việc ấy, thỏa thích, vui thích",
        "uposathakammaṃ katvā taṃ garuṃ katvā paccavekkhati assādeti abhinandati":
            "thực hành ngày trai giới thì lấy việc ấy làm điều trân trọng mà quán xét, thỏa thích, vui thích",
        # as written: «nocittasamaṅgissa» / «cittasampayuttasamaṅgissa» (no «-citta-» before «-samaṅgissa»)
        "cetopariyañāṇena nocittasamaṅgissa cittaṃ jānāti":
            "bằng hiểu biết bao quát tâm mà biết tâm của người có được những gì không phải là tâm",
        "cetopariyañāṇena cittasampayuttasamaṅgissa cittaṃ jānanti":
            "bằng hiểu biết bao quát tâm mà biết tâm của người có được những gì gắn liền với tâm",
        "cetopariyañāṇena cittasampayuttasamaṅgissa cittaṃ jānāti":
            "bằng hiểu biết bao quát tâm mà biết tâm của người có được những gì gắn liền với tâm"},
    "NOMS": {"cittaṃ": CITTA_N},
    "MODS": {"vicikicchāsahagataṃ": "có sự hoài nghi đi kèm", "uddhaccasahagataṃ": "có sự xao động đi kèm"},
    "HEADINGS": {**C2.VOCAB["HEADINGS"],
                 "Pacchājātāsevanapaccayā": f"{cap(_c('pacchājāta'))} và {_c('āsevana')}"},
    "FRAG": {**C2.VOCAB["FRAG"], "ariyā maggā vuṭṭhahitvā": "các bậc thánh sau khi xuất khỏi con đường",
             "ariyā maggā": "các bậc thánh từ con đường", "jhānā": "từ tầng thiền",
             "ariyā maggā vuṭṭhahitvā maggaṃ garuṃ":
                 "các bậc thánh sau khi xuất khỏi con đường thì lấy con đường làm điều trân trọng",
             "dvepi kātabbā": "cả hai cũng nên được làm",
             "phalaṃ garuṃ": "lấy thành quả làm điều trân trọng",
             "purimaṃ purimaṃ cittaṃ pacchimassa pacchimassa": "tâm trước, trước nữa cho tâm sau, sau nữa",
             "pubbe samudāciṇṇe": "biết các phiền não đã từng quen khởi lên trước đây",       # (1-01 clause)
             **{f"{k}sampadaṃ": f"sự thành tựu về {v}" for k, v in SAMPADA.items()}},
    "ACC_OBJ": {**C2.VOCAB["ACC_OBJ"], **{f"{k}sampadaṃ": f"sự thành tựu về {v}" for k, v in SAMPADA.items()}},
    "NOUNS": dict(C2.VOCAB["NOUNS"]),
    "FIXED_NP": dict(C2.VOCAB["FIXED_NP"]),
    "CA_PRODUCTS": dict(C2.VOCAB["CA_PRODUCTS"]),
    "PLEX": {**C2.VOCAB["PLEX"], **{f"{k}sampadā": ("N", f"sự thành tựu về {v}") for k, v in SAMPADA.items()},
             "sampayuttakānañca rūpānaṃ": ("D+", "vật chất gắn liền"),                   # as written (^7-32-266)
             "vatthuñca": ("N+", "chỗ dựa"),
             "purimaṃ purimaṃ cittañca sampayuttakā ca khandhā": ("N", "tâm và các khối gắn liền trước, trước nữa")},
}))
REUSED = [
    ("sārammaṇā dhammā", "Các hiện tượng có đối tượng", "1"),
    ("anārammaṇā dhammā", "Các hiện tượng không có đối tượng", "1"),
    ("cittā dhammā", "Các hiện tượng là tâm", "1"),
    ("no cittā dhammā", "Các hiện tượng không phải là tâm", "1"),
    ("cetasikā dhammā", "Các hiện tượng là yếu tố đồng hành với tâm", "1"),
    ("acetasikā dhammā", "Các hiện tượng không phải là yếu tố đồng hành với tâm", "1"),
    ("cittasampayuttā dhammā", "Các hiện tượng gắn liền với tâm", "1"),
    ("cittavippayuttā dhammā", "Các hiện tượng không gắn liền với tâm", "1"),
    ("cittasaṃsaṭṭhā dhammā", "Các hiện tượng hòa lẫn với tâm", "1"),
    ("cittavisaṃsaṭṭhā dhammā", "Các hiện tượng không hòa lẫn với tâm", "1"),
    ("cittasamuṭṭhānā dhammā", "Các hiện tượng do tâm sinh ra", "1"),
    ("no cittasamuṭṭhānā dhammā", "Các hiện tượng không do tâm sinh ra", "1"),
    ("cittasahabhuno dhammā", "Các hiện tượng cùng tồn tại với tâm", "1"),
    ("no cittasahabhuno dhammā", "Các hiện tượng không cùng tồn tại với tâm", "1"),
    ("cittānuparivattino dhammā", "Các hiện tượng vận hành theo tâm", "1"),
    ("no cittānuparivattino dhammā", "Các hiện tượng không vận hành theo tâm", "1"),
    ("cittasaṃsaṭṭhasamuṭṭhānā dhammā", "Các hiện tượng vừa hòa lẫn với tâm vừa do tâm sinh ra", "1"),
    ("no cittasaṃsaṭṭhasamuṭṭhānā dhammā", "Các hiện tượng không phải vừa hòa lẫn với tâm vừa do tâm sinh ra", "1"),
    ("cittasaṃsaṭṭhasamuṭṭhānasahabhuno dhammā",
     "Các hiện tượng vừa hòa lẫn với tâm vừa do tâm sinh ra vừa cùng tồn tại với tâm", "1"),
    ("no cittasaṃsaṭṭhasamuṭṭhānasahabhuno dhammā",
     "Các hiện tượng không phải vừa hòa lẫn với tâm vừa do tâm sinh ra vừa cùng tồn tại với tâm", "1"),
    ("cittasaṃsaṭṭhasamuṭṭhānānuparivattino dhammā",
     "Các hiện tượng vừa hòa lẫn với tâm vừa do tâm sinh ra vừa vận hành theo tâm", "1"),
    ("no cittasaṃsaṭṭhasamuṭṭhānānuparivattino dhammā",
     "Các hiện tượng không phải vừa hòa lẫn với tâm vừa do tâm sinh ra vừa vận hành theo tâm", "1"),
    ("ajjhattikā dhammā", "Các hiện tượng thuộc phần bên trong", "1"),
    ("bāhirā dhammā", "Các hiện tượng thuộc phần bên ngoài", "1"),
    ("upādā dhammā", "Các hiện tượng phái sinh", "1"),
    ("no upādā dhammā", "Các hiện tượng không phải là phái sinh", "1"),
    ("upādiṇṇā dhammā", "Các hiện tượng do nghiệp tạo ra", "1"),
    ("anupādiṇṇā dhammā", "Các hiện tượng không do nghiệp tạo ra", "1"),
    ("Mahantaradukaṃ", "Bộ đôi xen giữa lớn", "1"),
]
EXTRA = [
    ("Frames set here (Pair9, exposed for later chapters)", [
        ("citta (slot-only member, as 3-01's hetu)", "«hiện tượng là tâm» in a slot; outside a slot «cittaṃ» = «tâm» "
         "(«tùy thuộc vào tâm mà có các khối gắn liền»)"),
        ("cittasamuṭṭhāna (member) / «cittasamuṭṭhānaṃ rūpaṃ», «cittasamuṭṭhānānañca rūpānaṃ» (CSM_PROTECT)",
         "the member «do tâm sinh ra»; before rūpaṃ / rūpānaṃ the word stays 1-01's matter phrase «vật chất do tâm sinh "
         "ra»"),
        ("bāhiraṃ… / bāhiraṃ āhārasamuṭṭhānaṃ utusamuṭṭhānaṃ … (BAH_PROTECT)",
         "1-01's matter chain «thuộc phần bên ngoài hay do dưỡng chất sinh ra hay …» (bāhira is a member only in its pair)"),
        ("upādā / noupādā, cittasahabhū (AMBIG: one surface, several cases)", "case from «dhamma-» in a slot, from the "
         "next word that is not «ca» or a member elsewhere"),
        ("tayo mahābhūtā upādā ca rūpaṃ / … noupādā ca cittasamuṭṭhānaṃ rūpaṃ (AMBIG_CA)",
         "«ba yếu tố cơ bản và vật chất phái sinh», «… và vật chất do tâm sinh ra không phải là phái sinh»"),
        ("<member>aṃ rūpaṃ / <member>añca rūpaṃ", "«vật chất <member>» («vật chất không phải vừa hòa lẫn với tâm vừa do "
         "tâm sinh ra»)"),
        ("cittasahabhu cittasamuṭṭhānañca rūpaṃ / cittasahabhu ca nocittasahabhu ca cittasamuṭṭhānaṃ rūpaṃ",
         "«vật chất do tâm sinh ra cùng tồn tại với tâm», «… cùng tồn tại với tâm và không cùng tồn tại với tâm»"),
        ("purimaṃ purimaṃ cittaṃ pacchimassa pacchimassa cittassa …", "«tâm trước, trước nữa … cho tâm sau, sau nữa»"),
        ("purimā purimā sārammaṇā…pe… (the noun cut)", "«những gì có đối tượng trước, trước nữa…»"),
        ("X ārabbha / garuṃ katvā <phrase> uppajjati / uppajjanti", "«lấy X làm đối tượng / làm điều trân trọng mà "
         "<phrase> sinh khởi» («… mà các khối là yếu tố đồng hành với tâm và tâm sinh khởi»)"),
        ("A B-ñca / A-ñca B-ñca C-ñca / A-ñca B ca C (noun phrases)", "«A và B», «A, B và C» (when 1-01's np fails)"),
        ("cittaṃ sampayuttakā khandhā ca (product)", "«tâm và các khối gắn liền»"),
        ("paṭisandhikkhaṇe ekaṃ / dve (explanation clause)", "«khoảnh khắc kết nối tái sinh, có một / có hai» (1-01's "
         "«time, …» and «có N»)"),
        ("… khandhā (note) tīṇi (clause)", "«… các khối (…) có ba»"),
        ("kāyāyatanaṃ ca…pe… / kāyāyatanañca…pe… (cut clause)", "«lĩnh vực thân và…» (= 3-01 «hai khối và…»)"),
        ("Anantarapaccayā tīṇi, samanantarapaccayā tīṇi, … (a line of «Xpaccayā N»)",
         "«Do điều kiện kế cận có ba, do điều kiện kế cận liền ngay có ba, …»"),
        ("… naadhipatipaccayā… pañca… naanantarapaccayā… tīṇi (counts inside a cut chain)",
         "«… không do điều kiện chủ đạo… có năm… không do điều kiện kế cận… có ba»"),
        ("…, naadhipatiyā…pe… nasamanantare tīṇi, … (a locative cut before its number)",
         "«…, trường hợp không do điều kiện chủ đạo… trường hợp không do điều kiện kế cận liền ngay có ba, …»"),
        ("Xpaccayena paccayo (note) N", "«làm điều kiện bằng điều kiện X (…) có N»"),
    ]),
    ("New recurring strings (for the coordinator: same Pāli in other running groups)", [
        ("uposathakammaṃ katvā taṃ paccavekkhati assādeti abhinandati",
         "thực hành ngày trai giới thì quán xét việc ấy, thỏa thích, vui thích"),
        ("uposathakammaṃ katvā taṃ garuṃ katvā paccavekkhati assādeti abhinandati",
         "thực hành ngày trai giới thì lấy việc ấy làm điều trân trọng mà quán xét, thỏa thích, vui thích"),
        ("ariyā maggā vuṭṭhahitvā…pe… (cut piece)", "các bậc thánh sau khi xuất khỏi con đường…"),
        ("ariyā maggā…pe… (cut piece)", "các bậc thánh từ con đường…"),
        ("jhānā…pe… (cut piece)", "từ tầng thiền…"),
        ("jhānā vuṭṭhahitvā jhānaṃ…pe… (shared FRAGs, as built)", "sau khi xuất khỏi tầng thiền thì tầng thiền…"),
        ("pubbe samudāciṇṇe…pe… (cut piece)", "biết các phiền não đã từng quen khởi lên trước đây… (1-01 clause, the "
         "cut verb kept before its object as 1-02 / 3-01)"),
        ("cakkhusampadaṃ… kāyasampadaṃ… vaṇṇasampadaṃ… (objects) / …sampadā", "sự thành tựu về mắt / thân / vẻ đẹp …"),
        ("sukhindriyaṃ / dukkhindriyaṃ / upekkhindriyañca", "năng lực dễ chịu / năng lực khó chịu / năng lực bình thản "
         "(pi-1 / pi-3 rails)"),
        ("cittasamuṭṭhāne rūpe…pe… phoṭṭhabbe aniccato…", "các hình sắc do tâm sinh ra… nhìn thấy rõ các vật xúc chạm "
         "là vô thường… (rūpe = «hình sắc», the eye's object)"),
        ("Pacchājātāsevanapaccayā (heading)", "Điều kiện sinh sau và điều kiện thực hành"),
    ]),
    ("Termbase notes (reported)", [
        ("nocittasamuṭṭhāno, nocittasahabhū, nocittasaṃsaṭṭhasamuṭṭhāno, noupādā (positive pair members)",
         "«không do tâm sinh ra», «không cùng tồn tại với tâm», «không phải vừa hòa lẫn …», «không phải là phái sinh» "
         "(pi-1 rails; termbase oblique forms nocittasamuṭṭhānassa, nocittasahabhussa, nocittasaṃsaṭṭhasamuṭṭhānassa, "
         "noupādācittasamaṅgissa); the termbase «không phải loại X» entries are marked for the negative chapters, as "
         "APPROVED §6 nahetu: adherence misses, decision-level"),
        ("Cittadukaṃ (heading)", "«Bộ đôi về tâm»: no termbase or pi-1 entry; formed as Hetudukaṃ «Bộ đôi về gốc rễ»"),
        ("citto / nocitto (members)", "«là tâm» / «không phải là tâm» (pi-1 «Các hiện tượng là tâm»; termbase cittaṃ "
         "«tâm», «là» added for the predicate as 3-01's hetu)"),
        ("kāyasampadaṃ", "«sự thành tựu về thân» (no entry; formed as the termbase cakkhusampadaṃ … rasasampadaṃ)"),
        ("nikkhittapadāni", "«các thuật ngữ đã được nêu ra» (no entry; padāni «thuật ngữ»)"),
        ("mūlapade, purimagamana-", "«thuật ngữ khởi đầu», «hướng đi trước» (no entries)"),
        ("Nahetuyā / Naadhipatipaccayādi … (count lines, headings)", "frame-level as 3-01 / 3-02"),
    ]),
    ("Unsure Pāli (translated as written or as meant)", [
        ("cetopariyañāṇena nocittasamaṅgissa / cittasampayuttasamaṅgissa cittaṃ jānāti",
         "as written (no «-citta-» before «-samaṅgissa»): «… tâm của người có được những gì không phải là tâm / gắn "
         "liền với tâm»"),
        ("cakkhāyatanaṃ cakkhuviññāṇassa sampayuttakānañca rūpānaṃ (^7-32-266)", "as written «… và cho vật chất gắn "
         "liền» (the parallel has khandhānaṃ)"),
        ("(paccayasadisā) (^7-32-303)", "read as the paccayavāra: «(giống như mục về sự làm điều kiện)»"),
        ("Upādā dhammañca noupādā dhammañca dhammaṃ paccayā (^7-32-387)", "dhamma written twice more: the usual «Lấy "
         "hiện tượng phái sinh và hiện tượng không phải là phái sinh làm điều kiện»"),
        ("upādā dhammassa ca noupādā dhammassa ca / imassa upādā kāyassa ca noupādā kāyassa ca",
         "the usual «cho hiện tượng phái sinh và hiện tượng không phải là phái sinh», «cho thân này phái sinh và không "
         "phải là phái sinh …»"),
        ("sārammaṇo ca anārammaṇo ca dhammo uppajjanti (^7-32-2)", "dhammo for dhammā: the plural as meant"),
        ("… vatthuṃ paccayā ahetukā nocitte khandhā vicikicchāsahagate … (^7-32-65)", "nocitte = nocittā, a comma "
         "supplied before the next clause"),
        ("(paṭisandhikkhaṇe) dvepi kātabbā. (^7-32-136)", "the words after the note kept: «(khoảnh khắc kết nối tái "
         "sinh) cả hai cũng nên được làm»"),
        ("kāyaviññāṇasahagato…pe… cetasiko eko khandho ca vatthu ca … (^7-32-136)", "1-01's rule joins the cut "
         "modifier to the next noun phrase (as 3-02)"),
        ("(paṭhamagamanasadisaṃ ninnānākaraṇaṃ, imaṃ nānaṃ)", "both «không có sự khác biệt» and «đây là điểm khác», as "
         "written"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-3-09.md"


def make_engine():
    return Pair9("3-09", PAIRS, VOCAB, titles=TITLES)


def show_lines(E, nums):
    """Debug (console only): the given non-empty source lines, with the Pañhāvāra state of the build."""
    pl = [x for x in (S.PALI_DIR / NAME).read_text(encoding="utf-8").splitlines() if x.strip()]
    panha = False
    for k in range(1, max(nums) + 1):
        panha = E.panha_state(pl[k - 1], panha)
        if k in nums:
            print(f"[{k}] PI: {pl[k - 1]}")
            try:
                print(f"[{k}] VI: {E.tr_line(pl[k - 1], {'panha': panha})}")
            except Exception as e:                       # noqa: BLE001
                print(f"[{k}] ERR: {type(e).__name__}: {e}")


def show_errors(E):
    """Debug (console only): every unplaced line, notes first."""
    _, errs = E.build(NAME)
    seen = set()
    for ln, _bid, e in errs:
        if e.startswith("Unplaced: note ") and e not in seen:
            seen.add(e)
            print("NOTE", ln, e[15:])
    for ln, _bid, e in errs:
        if not e.startswith("Unplaced: note "):
            print("OTHER", ln, e[:200])
    print(len(errs), "unplaced lines")


def main():
    E = make_engine()
    if len(sys.argv) > 1 and sys.argv[1] == "--lines":
        show_lines(E, [int(x) for x in sys.argv[2:]])
        return
    if len(sys.argv) > 1 and sys.argv[1] == "--errors":
        show_errors(E)
        return
    E.run(NAME, "adh-3-09", NOTES_MD, lambda e: P.pair_notes(e, NAME, "3-09-mahantaraduka", VOCAB, EXTRA, REUSED),
          REUSED)


if __name__ == "__main__":
    main()
