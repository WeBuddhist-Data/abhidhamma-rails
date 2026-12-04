"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 3-03-asavagocchaka, the GOCCHAKA-PATTERN SETTER.

Built on build_rails_3-01_vi (the pair-family setter: Pair, members, pair notes; importlib, read-only), which runs
1-02's triplet slots, 1-01's body frames and 2-07's install. This file sets the cluster (gocchaka) pattern that the
later cluster chapters (3-04 saṃyojana, 3-05 gantha, 3-06 ogha / yoga, 3-07 nīvaraṇa, 3-08 parāmāsa, 3-10 upādāna,
4-01 kilesa) import:

    G = importlib … build_rails_3-03_vi.py
    CL = G.Cluster("asava", "āsav", "ô nhiễm", obj=("sāsav", "anāsav"),
                   obj_vi=("là đối tượng của ô nhiễm", "không phải là đối tượng của ô nhiễm"))
    PAIRS = G.gocchaka_pairs(CL, titles=[...six Pāli pair titles...])
    E = G.Gocchaka("3-04", CL, PAIRS, vocab, titles={...})
    E.run(name, "adh-<N>", notes_path, lambda e: G.gocchaka_notes(e, name, title, vocab, extra, reused), reused)

  * Cluster(key, stem, noun, obj, obj_vi, plural)
                                the cluster word (āsava «ô nhiễm»), its objective pair (sāsava / anāsava «là đối
                                tượng của ô nhiễm» / «không phải là đối tượng của ô nhiễm», as the termbase / pi-1)
  * x_member(cl)                the cluster's own member «là X»: rewritten only in a category slot (dhammaṃ / dhammo /
                                dhammā / dhammassa) and before «hetū» («āsavā hetū» = «các gốc rễ là ô nhiễm»);
                                elsewhere the word is the plain noun «X» / «các X» (cluster_vocab), as 3-01's hetu
  * no_member(cl)               «noX» = «không phải là X» (pi-1 «không phải là ô nhiễm»)
  * ceva_no_ca(key, vi, first, second)
                                «sāsavo ceva no ca āsavo» = «là đối tượng của X nhưng không phải là X» (3-01's
                                ceva_na_ca with «no ca»; pi-1)
  * ceva_ca2(key, vi, a, b)     «āsavo ceva sāsavo ca» = «vừa là X vừa là đối tượng của X» (3-01's ceva_ca, forms
                                built per ending)
  * vipp_compound(key, vi, first, second)
                                «āsavavippayutto sāsavo» = «không gắn liền với X nhưng là đối tượng của X»
                                (3-01's compound, the first word declined with the second)
  * gocchaka_pairs(cl, titles)  the six pairs of a cluster (fewer for parāmāsa: pass n=5 and the titles)
  * cluster_vocab(cl) / kinds_vocab({stem: vi})
                                the plain nouns of the cluster word and of its kinds (kāmāsavo «ô nhiễm dục lạc» …),
                                as 3-01's pair_vocab does for hetu and lobha / dosa / moha
  * GOCCHAKA_NOTES              the notes every cluster chapter meets (cakkaṃ, vāra-likeness, gaṇanā …)
  * Gocchaka(P.Pair)            the engine: 3-01's Pair plus the cluster's nouns
  * gocchaka_notes(...)         notes-rails-<N>.md (3-01's pair_notes plus the cluster rows)
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_3-03_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_3-03_vi.py --show a b (debug: non-empty source lines a … b)
       python -I -X utf8 -B build_rails_3-03_vi.py --find <regex> (the same Pāli line in the finished pi-7 rails)
"""
import importlib.util
import pathlib
import re
import sys
import unicodedata

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

cap, low = S.cap, S.low
PE = S.PE


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P = _load("build_rails_3-01_vi.py", "build_rails_3_01_vi__g")          # pair-family setter (read-only)
G7 = P.G7
_c = S.cname
_n = P._n
PAT = P.PAT


# =================================================================================================================
# The cluster pattern
# =================================================================================================================
class Cluster:
    """A gocchaka cluster: key (ASCII), the Pāli stem of the cluster word («āsav»), its Vietnamese noun («ô nhiễm»),
    the objective pair's Pāli stems («sāsav», «anāsav») and Vietnamese predicates."""

    def __init__(self, key, stem, noun, obj=None, obj_vi=None, plural=None, neuter=False):
        self.key, self.stem, self.noun = key, stem, noun
        self.neuter = neuter                                       # saññojanaṃ / nīvaraṇaṃ (nominative «-aṃ»)
        self.obj, self.obj_vi = obj, obj_vi
        self.plural = plural or f"các {noun}"
        self.pred = f"là {noun}"                                   # pi-1 «Các hiện tượng là ô nhiễm»
        self.npred = f"không phải là {noun}"                       # pi-1 «… không phải là ô nhiễm»
        self.samp = f"gắn liền với {noun}"
        self.vipp = f"không gắn liền với {noun}"


ENDS = ("aṃ", "añca", "o", "ā", "assa", "ānaṃ", "ānañca", "e")


def x_member(cl):
    """The cluster's own member: «là X» in a category slot and before «hetū», the plain noun elsewhere."""
    s = cl.stem
    forms = {"aṃ": [s + "aṃ"], "añca": [s + "añca"], "o": [s + "o"], "ā": [s + "ā"], "assa": [s + "assa"]}
    extra = {"ā hetū": [s + "ā hetū"], "ādhipati": [s + "ādhipati"],
             "acittasamaṅgissa": [s + "acittasamaṅgissa"]}
    return P.PM(cl.key, "x" + cl.key, cl.pred, forms, slot_only=True, extra=extra)


def no_member(cl):
    return P.aa_member("no" + cl.key, "no" + cl.stem, cl.npred)


CEVA = dict(P.CEVA)


def ceva_ca2(key, vi, a, b):
    """«Aṃ ceva Bṃ ca» per ending: «āsavañceva sāsavañca», «āsavo ceva sāsavo ca», «āsavassa ceva sāsavassa ca» …"""
    forms = {"aṃ": [f"{a}añceva {b}añca"], "o": [f"{a}o ceva {b}o ca"], "ā": [f"{a}ā ceva {b}ā ca"],
             "assa": [f"{a}assa ceva {b}assa ca"], "e": [f"{a}e ceva {b}e ca"],
             "ānaṃ": [f"{a}ānañceva {b}ānañca"], "ādhipati": [f"{a}o ceva {b}ādhipati"],
             "acittasamaṅgissa": [f"{a}ā ceva {b}acittasamaṅgissa"]}
    return P.ceva_ca(key, vi, forms)


def ceva_no_ca(key, vi, first, second):
    """«sāsavo ceva no ca āsavo», «sāsavañceva no ca āsavaṃ», «… no ca āsavañca» (3-01's ceva_na_ca with «no ca»;
    the second word in any case)."""
    seconds = [second + e for e in ("o", "aṃ", "ā", "assa", "ānaṃ", "e")]
    forms = {}
    for e, cv in CEVA.items():
        forms.setdefault(e, []).extend(f"{first}{cv} no ca {h}" for h in seconds)
    forms["ānaṃ"].append(f"{first}akānañceva no ca {second}ānaṃ")       # «… sampayuttakānañceva no ca …ānaṃ»
    forms["añca"] = [f"{first}añceva no ca {second}añca"]
    forms["acittasamaṅgissa"] = [f"{first}ā ceva no ca {second}acittasamaṅgissa"]
    forms["ādhipati"] = [f"{first}o ceva no ca {second}ādhipati", f"{first}ā ceva no ca {second}ādhipati"]
    return P.PM(key, "x" + key, vi, forms)


def vipp_compound(key, vi, first, second):
    """«āsavavippayutto sāsavo», «āsavavippayuttaṃ sāsavaṃ», «āsavavippayuttassa sāsavassa» …: the first word in
    any case before the second (3-01's compound); the ending is the second word's."""
    firsts = [first + e + " " for e in ("o", "aṃ", "ā", "assa", "ānaṃ", "e", "ena", "añca", "ānañca")] + [first + "a"]
    pm = P.compound(key, vi, firsts, second)
    for e in pm.pforms:                                  # the first word agrees with the second where it can (notes)
        pm.pforms[e].sort(key=lambda f, e=e: 0 if f.startswith(first + e.split(" ")[0] + " ") else 1)
    return pm


def gocchaka_pairs(cl, titles, which=(0, 1, 2, 3, 4, 5)):
    """The pairs of a cluster, in the matrix order: X / noX, sāX / anāX, Xsampayutta / Xvippayutta, X ceva sāX ca /
    sāX ceva no ca X, X ceva Xsampayutta ca / Xsampayutta ceva no ca X, Xvippayutta sāX / Xvippayutta anāX.
    which: the pairs the cluster has (parāmāsa: (0, 1, 2, 3, 5)); titles: their Pāli pair titles in that order."""
    k, s, o_pos, o_neg = cl.key, cl.stem, cl.obj_vi[0], cl.obj_vi[1]
    os_, on = cl.obj
    X = x_member(cl)
    NX = no_member(cl)
    OB = P.aa_member("s" + k, os_, o_pos)
    NOB = P.aa_member("an" + k, on, o_neg)
    SAMP = P.a_member(k + "samp", s + "asampayutt", cl.samp)
    VIPP = P.a_member(k + "vipp", s + "avippayutt", cl.vipp)
    XO = ceva_ca2(k + "xo", f"vừa {cl.pred} vừa {o_pos}", s, os_)
    ON = ceva_no_ca(k + "on", f"{o_pos} nhưng {cl.npred}", os_, s)
    XS = ceva_ca2(k + "xs", f"vừa {cl.pred} vừa {cl.samp}", s, s + "asampayutt")
    SN = ceva_no_ca(k + "sn", f"{cl.samp} nhưng {cl.npred}", s + "asampayutt", s)
    VO = vipp_compound(k + "vo", f"{cl.vipp} nhưng {o_pos}", s + "avippayutt", os_)
    VN = vipp_compound(k + "vn", f"{cl.vipp} và {o_neg}", s + "avippayutt", on)
    topics = [cl.noun, f"những gì {o_pos}", f"những gì {cl.samp}", f"những gì vừa {cl.pred} vừa {o_pos}",
              f"những gì vừa {cl.pred} vừa {cl.samp}", f"những gì {cl.vipp} nhưng {o_pos}"]
    members = [(X, NX), (OB, NOB), (SAMP, VIPP), (XO, ON), (XS, SN), (VO, VN)]
    sel = [(topics[i], members[i]) for i in which]
    assert len(sel) == len(titles), "one Pāli title per pair"
    return [P.PairDef(t, tp, a, b) for t, (tp, (a, b)) in zip(titles, sel)]


def gocchaka_pairs8(cl, titles, obj2, obj2_vi):
    """The eight pairs of the kilesa cluster (pi-1 order): X / noX, sāX / asāX, the second objective pair (saṃkiliṭṭha
    / asaṃkiliṭṭha, obj2 / obj2_vi), Xsampayutta / Xvippayutta, X ceva sāX ca / sāX ceva no ca X, X ceva obj2 ca /
    obj2 ceva no ca X, X ceva Xsampayutta ca / Xsampayutta ceva no ca X, Xvippayutta sāX / Xvippayutta asāX.
    The six shared pairs are gocchaka_pairs' members, unchanged; titles: the eight Pāli pair titles in that order."""
    six = gocchaka_pairs(cl, [titles[0], titles[1], titles[3], titles[4], titles[6], titles[7]])
    k, s = cl.key, cl.stem
    p2, n2 = obj2_vi
    OB2 = P.aa_member("o2" + k, obj2[0], p2)
    NOB2 = P.aa_member("no2" + k, obj2[1], n2)
    XO2 = ceva_ca2(k + "xo2", f"vừa {cl.pred} vừa {p2}", s, obj2[0])
    ON2 = ceva_no_ca(k + "on2", f"{p2} nhưng {cl.npred}", obj2[0], s)
    third = P.PairDef(titles[2], f"những gì {p2}", OB2, NOB2)
    sixth = P.PairDef(titles[5], f"những gì vừa {cl.pred} vừa {p2}", XO2, ON2)
    return [six[0], six[1], third, six[2], six[3], sixth, six[4], six[5]]


def kinds_vocab(table, neuter=False):
    """Plain nouns of the kinds of a cluster word («kāmāsav»: «ô nhiễm dục lạc» …), as 3-01's DEFILE nouns;
    neuter: the nominative is «-aṃ» (kāmarāgasaññojanaṃ, kāmacchandanīvaraṇaṃ)."""
    nouns, ncase, plex, ca_prod, acc = {}, {}, {}, {}, {}
    for st, vi in table.items():
        for e in ("aṃ", "o", "assa", "añca"):
            nouns[st + e] = (vi + "{M}", False)
        ncase[st + "o"], ncase[st + "assa"] = "N", "D"
        plex[st + "o"] = ("N", vi)
        plex[st + "assa"] = ("D", vi)
        plex[st + "assa ca"] = ("D+", vi)
        plex[st + "o ca"] = ("N+", vi)
        ca_prod[st + "o ca"] = vi
        acc[st + "aṃ"] = vi
        acc[st + "añca"] = vi
        if neuter:
            ncase[st + "aṃ"] = "N"
            plex[st + "aṃ"] = ("N", vi)
            plex[st + "añca"] = ("N+", vi)
            ca_prod[st + "añca"] = vi
    return {"NOUNS": nouns, "NOUN_CASE": ncase, "PLEX": plex, "CA_PRODUCTS": ca_prod, "ACC_OBJ": acc}


def cluster_vocab(cl):
    """The cluster word outside a slot: the plain noun «X» / «các X» (3-01's hetu nouns)."""
    s, n, pl = cl.stem, cl.noun, cl.plural
    pf = pl.startswith("các ")                     # parāmāsa: «sự hiểu sai lệch» takes no «các» (Cluster plural)
    nouns = {s + "aṃ": (n + "{M}", False), s + "o": (n + "{M}", False), s + "assa": (n + "{M}", False),
             s + "añca": (n + "{M}", False), s + "ā": (n + "{M}", pf), s + "e": (n + "{M}", pf),
             s + "ānaṃ": (n + "{M}", pf), s + "ānañca": (n + "{M}", pf)}
    ncase = {s + "o": "N", s + "ā": "N", s + "assa": "D", s + "ānaṃ": "D", s + "ānañca": "D"}
    plex = {s + "ā": ("N", pl), s + "ā ca": ("N+", pl), s + "ānaṃ": ("D", pl), s + "ānañca": ("D+", pl),
            s + "o ca": ("N+", n), s + "assa": ("D", n), s + "o": ("N", n)}
    ca_prod = {s + "ā ca": pl, s + "o ca": n}
    acc = {s + "aṃ": n, s + "e": pl, s + "e ca sampayuttake ca khandhe": f"{pl} và các khối gắn liền",
           s + "añca sampayuttake ca khandhe": f"{n} và các khối gắn liền"}
    noms = {s + "ā": pl, s + "ā ca sampayuttakā ca khandhā": f"{pl} và các khối gắn liền"}
    fixed = {s + "e ca sampayuttake ca khandhe": f"{pl} và các khối gắn liền"}
    if cl.neuter:
        ncase[s + "aṃ"] = "N"
        plex.update({s + "aṃ": ("N", n), s + "añca": ("N+", n), s + "āni": ("N", pl)})
        ca_prod[s + "añca"] = n
        nouns[s + "āni"] = (n + "{M}", True)
        acc[s + "āni"] = pl
        noms[s + "āni"] = pl
    return {"NOUNS": nouns, "NOUN_CASE": ncase, "PLEX": plex, "CA_PRODUCTS": ca_prod, "ACC_OBJ": acc, "NOMS": noms,
            "FIXED_NP": fixed}


GOCCHAKA_NOTES = {   # notes every cluster chapter meets (explicit; the pair words inside a note are not rewritten)
    "(cakkaṃ. Saṃkhittaṃ)": "(vòng xoay. Đã được tóm lược)",
    "(cakkaṃ bandhitabbaṃ)": "(nên kết thành vòng xoay)",                         # (1-01 «Cakkaṃ bandhitabbaṃ.»)
    "(ekekampi cakkaṃ kātabbaṃ)": "(từng cái một cũng nên được làm thành vòng xoay)",  # termbase ekekampi
}


DGV = "không gắn liền với sự mắc kẹt trong các quan điểm"                          # termbase diṭṭhigatavippayutto
LOBHA_SG = "có sự tham lam đi kèm"                                                   # (pi-1 lobhasahagata)
PATIGHA = "sự ác cảm"                                                                 # user decision (paṭigha)
_E6 = ("aṃ", "e", "ā", "o", "ānaṃ", "assa")


def gocchaka_vocab():
    """Strings the cluster chapters share outside the cluster word: the citta kinds (termbase
    diṭṭhigatavippayuttalobhasahagata- «có sự tham lam đi kèm không gắn liền với sự mắc kẹt trong các quan điểm»,
    diṭṭhigatavippayutta- read before another modifier, joined with «, » as 1-02's premodifiers), paṭigha «sự ác
    cảm» (neuter: nominative «paṭighaṃ»), purimaṃ purimaṃ."""
    dgl = f"{LOBHA_SG} {DGV}"
    mods = {f"diṭṭhigatavippayuttalobhasahagat{e}": dgl for e in _E6}
    mods.update({f"lobhasahagat{e}": LOBHA_SG for e in _E6})
    pre = {f"diṭṭhigatavippayutt{e}": DGV for e in _E6}
    v = kinds_vocab({"paṭigh": PATIGHA}, neuter=True)
    v = P.TR.merge_vocab(v, kinds_vocab({"diṭṭhigatavippayuttalobh": f"sự tham lam {DGV}"}))   # «… lobhassa ca»
    v["MODS"], v["PREMODS"] = mods, pre
    v["PLEX"]["diṭṭhigatavippayuttalobhasahagatādhipati"] = ("N", f"yếu tố chủ đạo {dgl}")   # termbase
    for st, vi in P.DEFILE.items():                                                    # «lobhassa ca» (3-01 has
        v["PLEX"].setdefault(f"{st}assa ca", ("D+", vi))                                # «mohassa ca»)
    v["PURIMA"] = {"purimaṃ purimaṃ": "trước, trước nữa", "pacchimāya pacchimāya": "sau, sau nữa"}
    v["CLAUSES"] = {   # narrative clauses outside 1-01's tables (its own words: 1-02 phalā vuṭṭhahitvā, 1-01 aniccato)
        "phalā vuṭṭhahitvā phalaṃ garuṃ katvā paccavekkhanti":
            "sau khi xuất khỏi thành quả thì lấy thành quả làm điều trân trọng mà quán xét",
        "vatthuṃ aniccato vipassati": "nhìn thấy rõ chỗ dựa là vô thường",
        "phalā vuṭṭhahitvā phalaṃ paccavekkhanti": "sau khi xuất khỏi thành quả thì quán xét thành quả"}
    v["PLEX"].update({"anulomañca": ("N+", "sự thuận theo"), "kiriyañca": ("N+", "tâm mang tính chức năng"),
                      "phalañca": ("N+", "thành quả")})                                    # (1-01 / 1-02)
    return v


class Gocchaka(P.Pair):
    """3-01's Pair with the cluster's nouns (cluster_vocab) merged under the chapter's vocab."""

    def __init__(self, tag, cl, pairs, vocab, titles=None, kinds=None, extra_members=(), neuter=False):
        self.cl = cl
        self.kinds = dict(kinds or {})
        base = P.TR.merge_vocab(cluster_vocab(cl), kinds_vocab(kinds or {}, neuter))
        base = P.TR.merge_vocab(gocchaka_vocab(), base)
        base = P.TR.merge_vocab(base, {"INLINE_NOTES": {**P.PAIR_NOTES, **GOCCHAKA_NOTES}})
        super().__init__(tag, pairs, P.TR.merge_vocab(base, vocab), extra_members=extra_members, titles=titles)
        self._gocchaka_install()

    def _gocchaka_install(self):
        E, T, cl = self, self.T, self.cl
        s, pl = cl.stem, cl.plural
        by = {m.key: m for m in self.members}
        nx = by.get("no" + cl.key)
        for mb in self.members:
            # «niyyānikādhipati» in what arises (an explanation): «yếu tố chủ đạo dẫn đến giải thoát» (1-02 sets the
            # pañhā noun phrase only)
            T.FIXED_NP.setdefault(f"{mb.tok}ādhipati", f"yếu tố chủ đạo {mb.vi}")
            # «noāsavā adhipati» (the noun written apart): «yếu tố chủ đạo không phải là ô nhiễm»
            T.PLEX.setdefault(f"{mb.tok}ā adhipati", ("N", f"yếu tố chủ đạo {mb.vi}"))
            # «ariyā noāsave pahīne kilese…pe…»: the verb cut by …pe… stays before its object (3-01 / 1-02)
            self.frag.setdefault(f"ariyā {mb.tok}e pahīne kilese",
                                 f"các bậc thánh quán xét các phiền não {mb.vi} đã được dứt bỏ")
            # «purimā purimā Xā khandhā pacchimānaṃ…pe…»: the cut dative keeps a pronoun (3-01's «cho những gì …»)
            self.frag.setdefault(f"purimā purimā {mb.tok}ā khandhā pacchimānaṃ",
                                 f"các khối {mb.vi} trước, trước nữa cho những gì sau")
            # «purimā purimā Xā…pe…» (the noun cut after the member): the cut word keeps its noun (1-02)
            self.frag.setdefault(f"purimā purimā {mb.tok}ā", f"các khối {mb.vi} trước, trước nữa")
            # «(ariyā) Xā jhānā vuṭṭhahitvā…pe…», «Xā jhānā…pe…»: 1-02's «sau khi xuất khỏi tầng thiền X»
            jv = f"sau khi xuất khỏi tầng thiền {mb.vi}"
            self.frag.setdefault(f"ariyā {mb.tok}ā jhānā vuṭṭhahitvā", f"các bậc thánh {jv}")
            self.frag.setdefault(f"{mb.tok}ā jhānā vuṭṭhahitvā", jv)
            self.frag.setdefault(f"{mb.tok}ā jhānā", jv)
            # «uposathakammaṃ katvā Xena cittena paccavekkhati» after a cut (1-02's «… thì với tâm X quán xét»)
            T.CLAUSES.setdefault(f"uposathakammaṃ katvā {mb.tok}ena cittena paccavekkhati",
                                 f"thực hành ngày trai giới thì {E.with_mind(mb.key)} quán xét")
            # «Xaṃ cuticittañca …», «Xaṃ bhavaṅgañca …» (1-02's member + noun with «ca»)
            T.PLEX.setdefault(f"{mb.tok}aṃ cuticittañca", ("N+", f"tâm lúc chết {mb.vi}"))
            T.PLEX.setdefault(f"{mb.tok}aṃ bhavaṅgañca", ("N+", f"dòng sống tiềm tàng {mb.vi}"))
            T.PLEX.setdefault(f"{mb.tok}aṃ kusalākusalañca", ("N+", f"tâm thiện và bất thiện {mb.vi}"))   # (1-02)
            # «ariyā Xā jhānā vuṭṭhahitvā Xaṃ jhānaṃ paccavekkhanti» (1-02's «… thì quán xét …»)
            T.CLAUSES.setdefault(f"ariyā {mb.tok}ā jhānā vuṭṭhahitvā {mb.tok}aṃ jhānaṃ paccavekkhanti",
                                 f"các bậc thánh {jv} thì quán xét tầng thiền {mb.vi}")
            # «phalā vuṭṭhahitvā Xena cittena phalaṃ (garuṃ katvā) paccavekkhati» (1-02's frame)
            wm = E.with_mind(mb.key)
            for mb2 in self.members:                     # «ariyā Xena cittena Ye pahīne kilese…pe…» (1-02)
                self.frag.setdefault(f"ariyā {mb.tok}ena cittena {mb2.tok}e pahīne kilese",
                                     f"các bậc thánh {wm} quán xét các phiền não {mb2.vi} đã được dứt bỏ")
            T.CLAUSES.setdefault(f"phalā vuṭṭhahitvā {mb.tok}ena cittena phalaṃ paccavekkhati",
                                 f"sau khi xuất khỏi thành quả thì {wm} quán xét thành quả")
            T.CLAUSES.setdefault(f"phalā vuṭṭhahitvā {mb.tok}ena cittena phalaṃ garuṃ katvā paccavekkhati",
                                 f"sau khi xuất khỏi thành quả thì {wm} lấy thành quả làm điều trân trọng mà quán xét")
        if nx is not None:                                       # «āsavā ca noāsavā ca hetū»
            T.PLEX.setdefault(f"{s}ā ca {nx.tok}ā ca hetū", ("N", f"các gốc rễ {cl.pred} và các gốc rễ {nx.vi}"))
        for pd in self.pairs:                                    # the two members of a pair before «hetū»
            a, b = pd.a, pd.b
            T.PLEX.setdefault(f"{a.tok}ā {b.tok}ā ca hetū", ("N", f"các gốc rễ {a.vi} và các gốc rễ {b.vi}"))   # A ceva B ca
            T.PLEX.setdefault(f"{a.tok}ā ca {b.tok}ā ca hetū", ("N", f"các gốc rễ {a.vi} và các gốc rễ {b.vi}"))
        # a noun phrase of three or more «ca» items («khandhe ca lobhañca paṭighañca»): «A, B và C»
        prev_np = T.np_vi

        def np_vi(p):
            try:
                return prev_np(p)
            except Exception as ex:                      # noqa: BLE001
                if not P._is_unplaced(ex):
                    raise
                items = re.findall(r"(\S.*?)(?: ca|ñca)(?= |$)", p.strip())
                if len(items) < 2 or re.sub(r"(\S.*?)(?: ca|ñca)(?= |$)", "", p.strip()).strip():
                    raise
                E.fired["noun phrase of «ca» items: «A, B và C»"] += 1
                return T.join_items([prev_np(x if p.find(x + " ca") >= 0 else x + "ṃ") for x in items])   # D1

        T.np_vi = np_vi
        sp = f"{s}asampayutt"                                    # «āsavasampayuttakā khandhā» (a_member forms)
        T.PLEX.setdefault(f"{sp}akānañca khandhānaṃ", ("D+", f"các khối {cl.samp}"))
        T.NOMS.setdefault(f"{s}ā ca {sp}akā ca khandhā", f"{pl} và các khối {cl.samp}")
        self.frag.setdefault(f"{s}ā uppajjanti", f"{pl} sinh khởi")
        # explanation clauses separated only by a note («A (cakkaṃ bandhitabbaṃ) B (cakkaṃ bandhitabbaṃ) C»)
        prev_clause = T.vara_clause

        def vara_clause(c):
            try:
                return prev_clause(c)
            except Exception as ex:                      # noqa: BLE001
                if not P._is_unplaced(ex):
                    raise
                m = re.fullmatch(r"(.+?)\s*(\([^()]*\))\s+([^\s(].*)", c.strip())
                if not m:
                    raise
                E.fired["clauses separated by a note"] += 1
                note = T.INLINE_NOTES.get(m.group(2)) or T.note_vi(m.group(2))
                return vara_clause(m.group(1)) + " " + note + " " + vara_clause(m.group(3))

        T.vara_clause = vara_clause
        # what arises «A khandhā ca moho ca» (two «ca» items, the first a noun phrase): «A và B»
        prev_products = T.products_vi

        def products_vi(p):
            try:
                return prev_products(p)
            except Exception as ex:                      # noqa: BLE001
                if not P._is_unplaced(ex):
                    raise
                m = re.fullmatch(r"(.+?) ca (.+?) ca", p.strip())
                if m:
                    E.fired["«A ca B ca» products: «A và B»"] += 1
                    return T.join_and(prev_products(m.group(1)), prev_products(m.group(2)))
                m = re.fullmatch(r"(.+?) ca (\S+?)ñca", p.strip())                 # «khandhā ca paṭighañca»
                if not m:
                    raise
                E.fired["«A ca Bñca» products: «A và B»"] += 1
                return T.join_and(prev_products(m.group(1)), prev_products(m.group(2) + "ṃ"))

        T.products_vi = products_vi
        # a note with a comma inside an explanation («… kāyagantho (arūpe … natthi, evaṃ nava pañhā kātabbā),
        # napacchājāte nava, …»): the explanation, the note, then the rest (1-01's splitter would cut the note)
        prev_expl = T.tr_expl
        var_re = re.compile(r"(\S+) \{(\S+) \(((?:\w+\. ?)+)\)\}")

        def tr_expl(e):
            if mv := var_re.search(e):
                # a spelling variant after a word of the explanation («thinamiddhanīvaraṇaṃ {thīnamiddhanīvaraṇaṃ
                # (syā.)} …»): the explanation without it, the bracket after that word's Vietnamese
                out = tr_expl(e[:mv.end(1)] + e[mv.end():])
                vi = (T.PLEX.get(low(mv.group(1)), (None, None))[1] or T.ACC_OBJ.get(low(mv.group(1))))
                T.need(vi and out.count(vi) >= 1, f"variant place {e[:60]!r}")
                k = out.index(vi) + len(vi)
                E.fired["variant inside an explanation"] += 1
                sig = ", ".join(S.SIGLA.get(x + ".", cap(x) + ".")
                                for x in re.findall(r"(\w+)\.", mv.group(3)))       # «(sī. syā.)» = «Sī., Syā.»
                lab = "khác chính tả" if E.spelling_only(mv.group(1), mv.group(2)) else "dị bản"
                return out[:k] + f" [{lab} ({sig}): {mv.group(2)}]" + out[k:]
            try:
                return prev_expl(e)
            except Exception as ex:                      # noqa: BLE001
                if not P._is_unplaced(ex):
                    raise
                m = re.search(r"\s*(\([^()]*, [^()]*\))", e)
                if not m or not e[:m.start()].strip():
                    raise
                E.fired["note with a comma inside an explanation"] += 1
                note = T.INLINE_NOTES.get(m.group(1)) or T.note_vi(m.group(1))
                out, right = prev_expl(e[:m.start()]) + " " + note, e[m.end():]
                if right.startswith(", "):
                    return out + ", " + tr_expl(right[2:])
                if right.strip() and E.is_chain(right) and re.search(E.ABL_W, right):
                    # «… (note) napacchājātapaccayā… nava.» (a chain with its count after the note)
                    c = E.chain_vi(right)
                    return out + ("" if c.startswith(PE) else " ") + c
                if right.strip():
                    return out + " " + tr_expl(right.strip())
                return out

        T.tr_expl = tr_expl
        # a loose pañhā piece «Vipākapaccayā… ekaṃ» (a cut condition head with its count, after a frame):
        # «Do điều kiện quả của nghiệp… có một» (3-01's piece_vi is an instance attribute: wrapped here)
        prev_piece = E.piece_vi

        pieces = dict(E.vocab.get("PIECES", {}))

        def piece_vi(p):
            if p.strip() in pieces:                      # an explicit piece table (vocab «PIECES»)
                E.fired["explicit pañhā piece"] += 1
                return pieces[p.strip()]
            if (m := re.fullmatch(r"\s*(\w+) pañhā\s*", p)) and low(m.group(1)) in S.PALI_NUM:
                E.fired["«N pañhā» in a pañhā line"] += 1           # «… nava pañhā (…)…» = «… chín câu hỏi»
                return f"{T.num_vi(m.group(1))} câu hỏi"
            if (m := re.fullmatch(r"\s*([A-Z]\w+) (\([^()]*\)) (.+?)\s*", p)) and low(m.group(1)) in T.SUBKIND:
                # «Sahajātaṃ (saṃkhittaṃ) paṭisandhikkhaṇe vatthu … paccayo» (a label, its note, the frame; no dash)
                r = E._try(T.tr_panha, m.group(3))
                if r is not None:
                    E.fired["label and note before a frame (no dash)"] += 1
                    return (cap(T.SUBKIND[low(m.group(1))]) + " "
                            + (T.INLINE_NOTES.get(m.group(2)) or T.note_vi(m.group(2))) + " " + r)
            if (m := re.fullmatch(rf"\s*({E.ABL_W})… (\w+)\s*", p)) and low(m.group(2)) in S.PALI_NUM:
                E.fired["cut head with its count in a pañhā line"] += 1
                v = T.abl_vi(*T.abl_word(m.group(1))) + f"{PE} có {T.num_vi(m.group(2))}"
                return cap(v) if m.group(1)[:1].isupper() else v
            if m := re.fullmatch(rf"\s*([A-Z]\w*paccayā)\s*", p):              # «Vipākapaccayā…» (a new sentence)
                E.fired["cut head in a pañhā line"] += 1
                return cap(T.abl_vi(*T.abl_word(m.group(1))))
            return prev_piece(p)

        E.piece_vi = piece_vi

    @staticmethod
    def spelling_only(a, b):
        """Two readings that differ only in vowel length (thinamiddha / thīnamiddha): a spelling variant."""
        t = str.maketrans("āīū", "aiu")
        return a != b and low(a).translate(t) == low(b).translate(t)

    SUBJ_RE = re.compile(r"((?:^|– |; |\. |\) ))([^–;.()…:]*?)( làm điều kiện bằng )")

    def tr_line(self, p, ctx):
        """3-01's line; a pañhā subject of three or more «ca» items, which 1-01's frame joins «A và B và C», is «A, B
        và C» (as 3-01's datives «cho A, cho B và cho C» and its three products); members with their own «và» are
        kept whole."""
        out = super().tr_line(p, ctx)
        prot = {f"\x05{i}\x05": w for i, w in enumerate(P.VA_WORDS) if w in out}
        for k, w in prot.items():
            out = out.replace(w, k)
        for i, mb in enumerate(sorted(self.members, key=lambda m: -len(m.vi))):
            if " và " in mb.vi and mb.vi in out:
                k = f"\x02{i}\x02"
                out = out.replace(mb.vi, k)
                prot[k] = mb.vi

        def fix(m):
            subj = m.group(2)
            if subj.count(" và ") < 2:
                return m.group(0)
            self.fired["pañhā subject «A, B và C»"] += 1
            parts = subj.split(" và ")
            return m.group(1) + ", ".join(parts[:-1]) + " và " + parts[-1] + m.group(3)

        out = self.SUBJ_RE.sub(fix, out)
        for k, v in reversed(list(prot.items())):
            out = out.replace(k, v)
        return out

    def nom_vi(self, x):
        """3-01's narrative subject; three or more «ca» items («A khandhā ca lobho ca B khandhā ca paṭighañca»):
        «A, B, C và D»."""
        try:
            return super().nom_vi(x)
        except Exception as ex:                          # noqa: BLE001
            if not P._is_unplaced(ex):
                raise
            items = re.findall(r"(\S.*?)(?: ca|ñca)(?= |$)", x.strip())
            if len(items) < 2 or re.sub(r"(\S.*?)(?: ca|ñca)(?= |$)", "", x.strip()).strip():
                raise
            self.fired["subject of «ca» items: «A, B và C»"] += 1
            vs = [super(Gocchaka, self).nom_vi(i if x.find(i + " ca") >= 0 else i + "ṃ") for i in items]
            return self.T.join_items(vs)

    def narr1(self, lc):
        """3-01's narrative clause; «X garuṃ katvā taṃ assādeti abhinandati» (a «taṃ» after «garuṃ katvā», as
        written) = «lấy X làm điều trân trọng mà thỏa thích, vui thích việc ấy»."""
        if m := re.fullmatch(r"(.+) garuṃ katvā taṃ assāde(?:ti|nti) abhinanda(?:ti|nti)", lc):
            o = self._try(self.obj_list, m.group(1))
            if o is not None:
                self.fired["«garuṃ katvā taṃ assādeti» as written"] += 1
                return f"lấy {o} làm điều trân trọng mà thỏa thích, vui thích việc ấy"
        try:
            return super().narr1(lc)
        except Exception as ex:                          # noqa: BLE001
            if not P._is_unplaced(ex):
                raise
            # «parāmāsañca sampayuttake ca khandhe garuṃ katvā parāmāso…» (the verb cut after the subject):
            # «lấy X làm điều trân trọng mà Y…»
            if m := re.fullmatch(r"(.+?) garuṃ katvā (\S+)", lc):
                o, s = self._try(self.obj_list, m.group(1)), self._try(self.nom_vi, m.group(2))
                if o is not None and s is not None:
                    self.fired["«garuṃ katvā» with the verb cut"] += 1
                    return f"lấy {o} làm điều trân trọng mà {s}"
            # «…, domanassasahagatā khandhā ca paṭighañca uppajjanti» (a subject with its verb, the «ārabbha» of
            # the clause before not repeated): «X sinh khởi»
            m = re.fullmatch(r"(.+?) uppajja(?:ti|nti)", lc)
            if not m or " ārabbha" in lc or " katvā" in lc:
                raise
            s = self._try(self.nom_vi, m.group(1))
            if s is None:
                raise
            self.fired["subject and «uppajjati» alone"] += 1
            return f"{s} sinh khởi"

    ABL_W = r"[A-Za-zāīūṃṅñṭḍṇḷĀĪŪṬḌṆḶ]+paccayā"

    def chain_vi(self, t):
        """A bare chain of condition ablatives with notes and commas («napurejātapaccayā, napacchājātapaccayā
        (saṃkhittaṃ)»), as 3-01's chain after an explanation."""
        T, out = self.T, ""
        nums = "|".join(sorted(S.PALI_NUM, key=len, reverse=True))
        tok_re = rf"\([^()]*\)|{self.ABL_W}|(?<![\w])(?:{nums})(?![\w])|…|, | +|\."
        for tok in re.findall(tok_re, t):
            if tok.startswith("("):
                out = out.rstrip() + " " + (T.INLINE_NOTES.get(tok) or T.note_vi(tok))
            elif tok == "…":
                out = out.rstrip() + PE
            elif tok in (", ", "."):
                out = out.rstrip() + tok
            elif tok.isspace():
                out = out if out.endswith(" ") else out + " "
            elif low(tok) in S.PALI_NUM:                 # a count after a cut head («naupanissayapaccayā… tīṇi»)
                out = (out if out.endswith(" ") else out + " ") + f"có {T.num_vi(tok)}"
            else:
                st, neg = T.abl_word(tok)
                out += T.abl_vi(st, neg)
        T.need(re.sub(tok_re, "", t) == "", f"chain {t!r}")
        return out.strip()

    def is_chain(self, t):
        nums = "|".join(sorted(S.PALI_NUM, key=len, reverse=True))
        return bool(t.strip()) and re.sub(rf"\([^()]*\)|{self.ABL_W}|(?<![\w])(?:{nums})(?![\w])|…|, | +|\.", "",
                                          t) == ""

    def flow(self, p):
        """3-01's flow; a head condition with its note, then a bare chain after a comma («… naadhipatipaccayā
        (nahetumūlakaṃ natthi), napurejātapaccayā, napacchājātapaccayā (saṃkhittaṃ).»)."""
        try:
            return super().flow(p)
        except Exception as ex:                          # noqa: BLE001
            if not P._is_unplaced(ex):
                raise
            T = self.T
            cnt = rf"({self.ABL_W})… (\w+)"
            if re.fullmatch(rf"{cnt}(?:, {cnt})*\.?", p) and all(
                    low(n) in S.PALI_NUM for n in re.findall(rf"{self.ABL_W}… (\w+)", p)):
                # a line of cut condition heads with their counts («Naadhipatipaccayā… nava, naanantarapaccayā…
                # tīṇi, …»): «Không do điều kiện chủ đạo… có chín, …»
                self.fired["cut heads with counts"] += 1
                out = ", ".join(T.abl_vi(*T.abl_word(a)) + f"{PE} có {T.num_vi(n)}"
                                for a, n in re.findall(cnt, p))
                return cap(out) + ("." if p.endswith(".") else "")
            if re.match(self.ABL_W, p) and self.is_chain(p):
                # a line of cut heads with counts and notes («Naupanissayapaccayā… tīṇi… naāsevanapaccayā (…).»)
                self.fired["a chain of cut heads with counts"] += 1
                return cap(self.chain_vi(p))
            m = re.fullmatch(rf"(.*? uppajja\w* {self.ABL_W})((?:\s*\([^()]*\)|…)(?:.*))", p)
            if m and self.is_chain(m.group(2)) and re.search(rf"{self.ABL_W}", m.group(2)):
                # the head, then a bare chain of notes, cuts, conditions and counts («… uppajjati naāsevanapaccayā
                # (…)… nakammapaccayā… dve…pe… nasampayuttapaccayā.»)
                self.fired["head, then a bare chain with counts"] += 1
                c = self.chain_vi(m.group(2))
                return super().flow(m.group(1)) + ("" if c.startswith(PE) else " ") + c
            m = re.fullmatch(rf"(.*?{self.ABL_W} \([^()]*\)), ((?:{self.ABL_W}|\([^()]*\)|, | )+\.?)", p)
            if m:
                self.fired["head note, then a bare chain after a comma"] += 1
                return super().flow(m.group(1)) + ", " + self.chain_vi(m.group(2))
            m = re.fullmatch(rf"(.*?{self.ABL_W} \([^()]*\)), ((?!{self.ABL_W})\S.*)", p)
            if not m:
                raise
            # «… hetupaccayā (yāva paṭisandhi), ekaṃ mahābhūtaṃ…pe… vatthuṃ paccayā …» (the explanation after the
            # head note and a comma, no dash; 2-07's comma for a missing dash)
            self.fired["head note, then the explanation after a comma"] += 1
            return super().flow(m.group(1)) + ", " + self.T.tr_expl(m.group(2))


def gocchaka_rows(E):
    """The cluster rows of a chapter: its six members in their Vietnamese templates, its kinds, its frames."""
    cl, T = E.cl, E.T
    rows = [(f"{cl.stem}a (cluster word, plain noun outside a slot)", f"{cl.noun} / {cl.plural}"),
            (f"{cl.stem}aṃ dhammaṃ / {cl.stem}o dhammo (member in a slot)", f"hiện tượng {cl.pred}"),
            (f"{cl.stem}ā hetū (member before «hetū»)", f"các gốc rễ {cl.pred}")]
    for (k, v) in sorted(E.kinds.items()):
        rows.append((f"{k}o / {k}aṃ / {k}assa (kind)", v))
    for p in (f"{cl.stem}aṃ paṭicca {cl.stem}asampayuttakā khandhā cittasamuṭṭhānañca rūpaṃ",
              f"{cl.stem}e ca sampayuttake ca khandhe paṭicca cittasamuṭṭhānaṃ rūpaṃ"):
        try:
            rows.append((p, T.vara_clause(E.norm_pali(p))))
        except Exception as ex:                          # noqa: BLE001
            if not P._is_unplaced(ex):
                raise
    return rows


def gocchaka_notes(E, name, title, vocab, extra=(), reused=(), setter=False):
    """notes-rails-<N>.md for a cluster chapter: 3-01's pair notes plus the cluster rows (and, for the setter, the
    gocchaka pattern)."""
    out = P.pair_notes(E, name, title, vocab, extra, reused).split("\n")
    add = ["", "## The cluster (gocchaka) rows", ""] + [f"{p} = {v}" for p, v in gocchaka_rows(E)]
    if setter:
        out[0] = f"# pi-7 rails {title}: the gocchaka pattern (setter for 3-04 … 3-08, 3-10, 4-01)"
        add = ["", "Later cluster chapters: `G = importlib (spec_from_file_location) of rails\\build_rails_3-03_vi.py`; "
               "`CL = G.Cluster(key, stem, noun, obj=(sāX, anāX), obj_vi=(pos, neg))`; `PAIRS = G.gocchaka_pairs(CL, "
               "[six Pāli pair titles], n)`; `E = G.Gocchaka(tag, CL, PAIRS, vocab, titles={…}, kinds={stem: vi})`; "
               "`E.run(name, 'adh-<N>', notes_path, lambda e: G.gocchaka_notes(e, name, title, vocab, extra, reused), "
               "reused)`. Shared: Cluster (neuter, plural), x_member, no_member, ceva_ca2, ceva_no_ca, vipp_compound, "
               "gocchaka_pairs (which=…), gocchaka_pairs8 (kilesa: the second objective pair saṃkiliṭṭha), "
               "cluster_vocab, kinds_vocab (neuter), gocchaka_vocab (DGV, LOBHA_SG, "
               "PATIGHA, paṭigha nouns, purimaṃ purimaṃ), GOCCHAKA_NOTES, Gocchaka (vara_clause with clauses split by "
               "a note, products «A ca B ca» / «A ca Bñca», np_vi / nom_vi of «ca» lists «A, B và C», a pañhā subject "
               "of three or more «ca» items «A, B và C», a variant inside an explanation, a note with a comma inside "
               "an explanation, flow: cut heads with counts / head note then a chain or an explanation, narr1: «garuṃ "
               "katvā taṃ assādeti», «garuṃ katvā» with the verb cut, «X uppajjati» alone, piece_vi: «Xpaccayā… N»), "
               "gocchaka_rows, gocchaka_notes, same (--same), find (--find), DOMA, VOCAB (this chapter's notes merged "
               "with 3-02's; 3-04 … 3-08 chain their VOCABs: 3-04 ← 3-03, 3-05 ← 3-04, 3-06 / 3-07 ← 3-05, 3-08 ← "
               "3-07).",
               "", "## The gocchaka pattern (X = the cluster noun, O / NO = the objective predicates)", ""] + [
            f"{p} = {v}" for p, v in (
                ("Xgocchakaṃ", "Nhóm về X (3-01 gocchaka_title)"),
                ("X / noX (pair 1)", "«là X» / «không phải là X» (pi-1)"),
                ("sāX / anāX (pair 2)", "«O» / «NO»: āsava «là đối tượng của ô nhiễm» / «không phải là đối tượng của "
                                       "ô nhiễm» (pi-1 / termbase)"),
                ("Xsampayutta / Xvippayutta (pair 3)", "«gắn liền với X» / «không gắn liền với X»"),
                ("X ceva sāX ca / sāX ceva no ca X (pair 4)", "«vừa là X vừa O» / «O nhưng không phải là X» (pi-1)"),
                ("X ceva Xsampayutta ca / Xsampayutta ceva no ca X (pair 5)",
                 "«vừa là X vừa gắn liền với X» / «gắn liền với X nhưng không phải là X» (pi-1)"),
                ("Xvippayutta sāX / Xvippayutta anāX (pair 6)", "«không gắn liền với X nhưng O» / «không gắn liền với X "
                                                              "và NO» (pi-1 / termbase)"),
                ("pair titles", "«Bộ đôi về X», «Bộ đôi về những gì O», «… gắn liền với X», «… vừa là X vừa O», «… vừa "
                                "là X vừa gắn liền với X», «… không gắn liền với X nhưng O» (termbase)"),
                ("X outside a slot", "the plain noun «X» / «các X» (3-01's hetu): «tùy thuộc vào các ô nhiễm mà có …»"),
                ("Xā hetū", "«các gốc rễ là X» (the member before «hetū»)"),
                ("Xā ca noXā ca hetū", "«các gốc rễ là X và không phải là X»"),
                ("noXā adhipati / Xsampayuttādhipati", "«yếu tố chủ đạo không phải là X» / «yếu tố chủ đạo gắn liền "
                                                       "với X»"),
                ("Xsampayuttakā khandhā", "«các khối gắn liền với X»"),
                ("ariyā noXe pahīne kilese…pe…", "«các bậc thánh quán xét các phiền não không phải là X đã được dứt "
                                                 "bỏ…»"),
                ("A (note) B (note) C (explanation clauses with only a note between)", "«A (…) B (…) C» (no comma "
                                                                                       "added)"),
                ("… Xpaccayā (note), Ypaccayā, Zpaccayā (note).", "«… không do điều kiện X (…), không do điều kiện Y, "
                                                                  "không do điều kiện Z (…).»"),
                ("domanassasahagata- (modifier)", f"«{DOMA}» (termbase); joined with «hay» as 1-01's "
                                                  "vicikicchā- / uddhaccasahagata-"),
                ("vippayuttakā cetanā", "«chủ ý không gắn liền» (as 1-01's sampayuttakā «gắn liền»)"),
            )] + add
    return unicodedata.normalize("NFC", "\n".join(out[:3] + add + out[3:]))


# =================================================================================================================
# --find: the same Pāli line in the finished pi-7 rails chapters (named files only)
# =================================================================================================================
FINISHED = ["1-01-kusalattika", "1-02-vedanattika", "1-03-vipakattika", "1-04-upadinnattika", "1-05-sankilitthattika",
            "2-01-vitakkattika", "2-02-pitittika", "2-03-dassanenapahatabbattika",
            "2-04-dassanenapahatabbahetukattika", "2-05-acayagamittika", "2-06-sekkhattika", "2-07-parittattika",
            "2-08-parittarammanattika", "2-09-hinattika", "2-10-micchattaniyatattika", "2-11-maggarammanattika",
            "2-12-uppannattika", "2-13-atitattika", "2-14-atitarammanattika", "2-15-ajjhattattika",
            "2-16-ajjhattarammanattika", "2-17-sanidassanasappatighattika", "3-01-hetugocchaka", "3-02-culantaraduka"]
VI_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters")


def same(E, name):
    """--same: build in memory and list the lines that differ from the chapter file as written (writes nothing)."""
    segs, errors = E.build(name)
    if errors:
        print(len(errors), "unplaced lines; first:", errors[0])
        return
    new = [x for s in segs for x in s]
    old = [x for x in (VI_DIR / name).read_text(encoding="utf-8").splitlines() if x.strip()]
    diff = [(k, a, b) for k, (a, b) in enumerate(zip(old, new), 1) if a != b]
    print(f"{name}: {len(diff)} changed lines of {len(new)} (old {len(old)})")
    for k, a, b in diff[:12]:
        print(f"[{k}] OLD: {a[:400]}\n[{k}] NEW: {b[:400]}")


def find(pat, maxhits=8):
    rx = re.compile(pat)
    hits = 0
    for nm in FINISHED:
        pf, vf = S.PALI_DIR / f"{nm}.md", VI_DIR / f"{nm}.md"
        if not vf.exists():
            continue
        pl = [x for x in pf.read_text(encoding="utf-8").splitlines() if x.strip()]
        vl = [x for x in vf.read_text(encoding="utf-8").splitlines() if x.strip()]
        for i, ln in enumerate(pl):
            m = rx.search(ln)
            if m:
                s = max(0, m.start() - 80)
                print(f"[{nm} {i + 1}] PI: {ln[s:s + 300]}")
                print(f"    VI: {vl[i][:600] if i < len(vl) else '<missing>'}")
                hits += 1
                if hits >= maxhits:
                    return


# =================================================================================================================
# Chapter 3-03-asavagocchaka
# =================================================================================================================
NAME = "3-03-asavagocchaka.md"
ASAVA = Cluster("asava", "āsav", "ô nhiễm", obj=("sāsav", "anāsav"),                  # termbase / pi-1
                obj_vi=("là đối tượng của ô nhiễm", "không phải là đối tượng của ô nhiễm"))
PAIRS = gocchaka_pairs(ASAVA, ["Āsavadukaṃ", "Sāsavadukaṃ", "Āsavasampayuttadukaṃ", "Āsavasāsavadukaṃ",
                               "Āsavaāsavasampayuttadukaṃ", "Āsavavippayuttasāsavadukaṃ"])
TITLES = {"Āsavagocchakaṃ": P.gocchaka_title("ô nhiễm")}                               # termbase / pi-1
KINDS = {"kāmāsav": "ô nhiễm dục lạc", "diṭṭhāsav": "ô nhiễm quan điểm",            # pi-1 / termbase
         "avijjāsav": "ô nhiễm vô minh", "bhavāsav": "ô nhiễm hiện hữu"}
NOTES_3_03 = {
    "(Yathā cūḷantaraduke lokiyadukaṃ evaṃ kātabbaṃ ninnānākaraṇaṃ.)":
        "(Cũng như bộ đôi về thế gian trong bộ đôi xen giữa nhỏ, nên được làm như vậy, không có sự khác biệt.)",
    "(Evaṃ sabbe paccayā vitthāretabbā. Saṃkhittaṃ.)":
        "(Tất cả các điều kiện nên được trình bày chi tiết như vậy. Đã được tóm lược.)",
    "(Napacchājātapaccayā nava, naāsevanapaccayā nava.)":
        f"({cap(S.nabl('pacchājāta'))} có chín, {S.nabl('āsevana')} có chín.)",
    "(Gaṇanāpi sampayuttavāropi saṃsaṭṭhavārasadiso.)":
        "(Cách đếm và mục về sự gắn liền cũng giống như mục về sự hòa lẫn.)",
    "(Cakkaṃ.)": "(Vòng xoay.)",
    "(Cakkaṃ. Evaṃ sabbe paccayā kātabbā.)": "(Vòng xoay. Tất cả các điều kiện nên được làm như vậy.)",
    "(Evaṃ paṭiccavāropi sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi yathā "
    "āsavadukaṃ evaṃ kātabbaṃ, ninnānaṃ.)":
        "(Mục về sự tùy thuộc, mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn "
        "và mục về sự gắn liền: cũng như bộ đôi về ô nhiễm, nên được làm như vậy, không khác.)",
    "(Pañhāvāre hetupaccayepi ārammaṇapaccayepi lokuttaraṃ na kātabbaṃ, sekhā gotrabhuṃ paccavekkhanti, vodānaṃ "
    "paccavekkhantīti kātabbā. Adhipatipaccayampi sabbaṃ jānitvā kātabbaṃ.)":
        f"(Trong mục hỏi đáp, ở {_c('hetu')} và ở {_c('ārammaṇa')}, điều vượt thế gian không nên được làm; “những "
        "người còn đang tu học quán xét sự chuyển đổi dòng dõi, quán xét sự trong sạch” nên được làm. Toàn bộ "
        f"{_c('adhipati')} cũng nên được làm sau khi đã biết rõ.)",                             # termbase jānitvā
    "(Āsavadukepi anantaraṃ iminā sadisaṃ kātabbaṃ. Āvajjanāpi vuṭṭhānampi evaṃ samuddiṭṭhaṃ saṃkhittaṃ. Sabbaṃ "
    "paripuṇṇaṃ. Āsavadukasadisaṃ kātabbaṃ, ninnānaṃ.)":
        f"(Trong bộ đôi về ô nhiễm, {_c('anantara')} cũng nên được làm giống như điều này. Sự hướng đến và sự xuất "
        "khỏi cũng đã được nêu như vậy, đã được tóm lược. Tất cả đều đầy đủ. Nên được làm giống như bộ đôi về ô "
        "nhiễm, không khác.)",
    "(Evaṃ itare dve gaṇanāpi sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi "
    "paripuṇṇaṃ paṭiccasadisā.)":
        "(Như vậy, hai cách đếm còn lại, mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về "
        f"sự hòa lẫn và mục về sự gắn liền cũng đầy đủ, giống như {PAT}.)",                       # termbase itare
    "(Yathā cūḷantaraduke lokiyadukaṃ evaṃ vitthāretabbaṃ ninnānākaraṇaṃ, saṃkhittaṃ.)":
        "(Cũng như bộ đôi về thế gian trong bộ đôi xen giữa nhỏ, nên được trình bày chi tiết như vậy, không có sự "
        "khác biệt, đã được tóm lược.)",
}
INLINE_3_03 = {
    "(evaṃ itarepi dve gaṇanā kātabbā)": "(hai cách đếm còn lại cũng nên được làm như vậy)",
    "(sabbaṃ cakkaṃ)": "(tất cả đều là vòng xoay)",
    "(evaṃ sabbe gaṇanā gaṇetabbā)": "(tất cả các cách đếm nên đếm như vậy)",
    "(dutiyagamanaṃ)": "(hướng đi thứ hai)",                                   # termbase dutiyagamana
    "(tīṇi ārammaṇasadisā, garukārammaṇā kātabbā)":
        f"(có ba, giống như {_c('ārammaṇa')}, nên được làm với các đối tượng được trân trọng)",   # termbase
    "(tīṇi, garukārammaṇā)": "(có ba, với các đối tượng được trân trọng)",
    "(vatthu ca dassetabbaṃ)": "(chỗ dựa cũng nên được chỉ ra)",                    # termbase dassetabbaṃ
    "(tīṇi)": "(có ba)",                                                            # (= 2-05, 2-06)
    "(evaṃ vitthāretabbaṃ)": "(nên được trình bày chi tiết như vậy)",
    "(anulomapadā paripuṇṇā)": "(các thuật ngữ của chiều thuận đều đầy đủ)",       # (2-15 anulomapadāni)
    "(āvajjanāpi vuṭṭhānampi natthi )": "(sự hướng đến và sự xuất khỏi cũng không có)",
    "(Vitthāretabbaṃ)": "(Nên được trình bày chi tiết)",
    "(saṃkhittaṃ, vitthāretabbaṃ)": "(đã được tóm lược, nên được trình bày chi tiết)",
    "(evaṃ cakkaṃ bandhitabbaṃ)": "(nên kết thành vòng xoay như vậy)",
    "(evaṃ sabbaṃ vitthāretabbaṃ)": "(tất cả nên được trình bày chi tiết như vậy)",
    "(Idha assādanā natthi)": "(Ở đây không có sự thỏa thích)",                    # termbase assādanā
    "(āsavamūlakaṃ tīṇi, paṭiccasadisā)":
        f"(chuỗi khởi đầu bằng hiện tượng là ô nhiễm có ba, giống như {PAT})",          # (3-01 hetumūlake tīṇi)
    "(Pucchitabbaṃ mūlaṃ)": "(Phần khởi đầu nên được hỏi)",                          # (= 3-01 Mūlaṃ pucchitabbaṃ)
    "(ārammaṇasadisā, garukārammaṇā)": f"(giống như {_c('ārammaṇa')}, với các đối tượng được trân trọng)",
    "(anulomapadāni gaṇitabbāni)": "(các thuật ngữ của chiều thuận nên đếm)",       # (= 2-15 … gaṇetabbāni)
    "(sabbattha nava, saṃkhittaṃ)": "(ở mọi chỗ đều có chín, đã được tóm lược)",
    "(nahetumūlakaṃ natthi)": f"(không có chuỗi khởi đầu bằng {_n('hetu')})",
    "(ārammaṇasadisāyeva, purimā purimāti kātabbā.)":
        f"(giống hệt như {_c('ārammaṇa')}, “trước, trước nữa” nên được làm.)",
    "(vipākaṃ natthi)": f"(không có {_c('vipāka')})",                                # termbase vipākaṃ (note)
    "(Upanissayaṃ sabbaṃ kātabbaṃ)": f"(Toàn bộ {_c('upanissaya')} nên được làm)",   # termbase Upanissayaṃ
    "(ārammaṇasadisaṃyeva, vibhajanā natthi… tīṇi.)":
        f"(giống hệt như {_c('ārammaṇa')}, không có sự phân tích… có ba.)",
}
DOMA = "có nỗi buồn đi kèm"                                                         # termbase domanassasahagata-
Q = _load("build_rails_3-02_vi.py", "build_rails_3_02_vi__g")                     # 3-02's strings (read-only)
VOCAB = G7.merge(G7.member_vocab([]), {
    "SLIPS": list(G7.GROUP_SLIPS) + [
        (r"paccayo\.\((\d)\)", r"paccayo. (\1)", "missing space before the case count (as 3-01, ^7-24-144)"),
        (r"aniccato… vipassa(?:ti|nti)…", "aniccato…",
         "a cut insight clause «X aniccato…pe… vipassati…pe…»: the verb already stands before the object (3-01's "
         "rule, here before a second cut)"),
        (r"\(yāva āsaññasattā\)", "(yāva asaññasattā)", "slip āsaññasattā = asaññasattā (^7-26-56)"),
        (r"\( sabbattha", "(sabbattha", "stray space after «(» dropped (^7-26-118)"),
        (r"Āsavañceva āsavasampayuttaṃ dhammaṃ", "Āsavañceva āsavasampayuttañca dhammaṃ",
         "slip āsavasampayuttaṃ = āsavasampayuttañca in the fused member (^7-26-119), rendered as meant"),
        (r"sāsavañceva no ca āsavānaṃ khandhānaṃ", "sāsavānañceva no ca āsavānaṃ khandhānaṃ",
         "slip sāsavañceva = sāsavānañceva before a dative (^7-26-112), rendered as meant"),
        (r"āsavasampayuttañceva no ca āsave khandhe", "āsavasampayutte ceva no ca āsave khandhe",
         "slip āsavasampayuttañceva = āsavasampayutte ceva before «āsave khandhe» (^7-26-116), rendered as meant"),
    ],
    "INLINE_NOTES": {**Q.INLINE_3_02, **INLINE_3_03},
    "NOTES": {**Q.NOTES_3_02, **NOTES_3_03},
    "FRAG": {**Q.VOCAB["FRAG"], "senāsanaṃ upanissāya": "nương tựa vào chỗ ở",
             "ariyā maggā": "các bậc thánh sau khi xuất khỏi con đường",                # (2-17 «jhānā…» = «sau khi
             "vikkhambhite": "quán xét các phiền não đã bị đè nén",                      # xuất khỏi tầng thiền…»)
             "nibbānaṃ garuṃ": "lấy Niết-bàn làm điều trân trọng"},
    "CLAUSES": {"uposathakammaṃ katvā taṃ assādeti abhinandati": "thực hành ngày trai giới thì thỏa thích, vui thích "
                                                                 "việc ấy",                       # (1-01's narrative)
                "uposathakammaṃ katvā taṃ garuṃ katvā assādeti abhinandati":
                    "thực hành ngày trai giới thì lấy việc ấy làm điều trân trọng mà thỏa thích, vui thích"},
    "MODS": {**{f"domanassasahagat{e}": DOMA for e in ("aṃ", "e", "ā", "o", "ānaṃ", "assa")},
             **{f"vippayuttak{e}": "không gắn liền" for e in ("aṃ", "e", "ā", "o", "ānaṃ", "assa")}},  # (1-01 sampayuttak-)
    "PLEX": {"domanassasahagatādhipati": ("N", f"yếu tố chủ đạo {DOMA}")},
    "HEADINGS": dict(Q.VOCAB["HEADINGS"]),
})
REUSED = [
    ("āsavā dhammā", "Các hiện tượng là ô nhiễm", "1"),
    ("no āsavā dhammā", "Các hiện tượng không phải là ô nhiễm", "1"),
    ("sāsavā dhammā", "Các hiện tượng là đối tượng của ô nhiễm", "1"),
    ("anāsavā dhammā", "Các hiện tượng không phải là đối tượng của ô nhiễm", "1"),
    ("āsavasampayuttā dhammā", "Các hiện tượng gắn liền với ô nhiễm", "1"),
    ("āsavavippayuttā dhammā", "Các hiện tượng không gắn liền với ô nhiễm", "1"),
    ("āsavā ceva dhammā sāsavā ca", "Các hiện tượng vừa là ô nhiễm vừa là đối tượng của ô nhiễm", "1"),
    ("sāsavā ceva dhammā no ca āsavā", "Các hiện tượng là đối tượng của ô nhiễm nhưng không phải là ô nhiễm", "1"),
    ("āsavā ceva dhammā āsavasampayuttā ca", "Các hiện tượng vừa là ô nhiễm vừa gắn liền với ô nhiễm", "1"),
    ("āsavasampayuttā ceva dhammā no ca āsavā", "Các hiện tượng gắn liền với ô nhiễm nhưng không phải là ô nhiễm",
     "1"),
    ("āsavavippayuttā anāsavā", "không gắn liền với ô nhiễm và không phải là đối tượng của ô nhiễm", "1"),
    ("Āsavagocchakaṃ", "Nhóm về ô nhiễm", "1"),
    ("Kāmāsavo", "Ô nhiễm dục lạc", "1"),
]
EXTRA = [
    ("Termbase notes (reported)", [
        ("kāmāsava- (kind)", "«ô nhiễm dục lạc»: no termbase entry (the other three kinds are there); pi-1 rails "
                             "«Ô nhiễm dục lạc» (asserted)"),
        ("sāsava / anāsava (members)", "«là đối tượng của ô nhiễm» / «không phải là đối tượng của ô nhiễm» (termbase "
                                       "sāsavo «đối tượng của ô nhiễm», «là» for the predicate as pi-1, as 3-01's hetu)"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
        ("Naadhipatipaccayādi (heading)", "1-01's «… và các mục khác» (termbase)"),
        ("itare / itarepi (new notes)", "«còn lại» (termbase itare), as 3-02's «(itarepi dve pañhā kātabbā)» "
                                        "(consistency step)"),
        ("vippayuttakā cetanā", "«chủ ý không gắn liền» (no entry; 1-01 sampayuttak- «gắn liền»)"),
        ("lokuttaraṃ (note)", "«điều vượt thế gian» (termbase «vượt thế gian»; «điều» as 1-01's kusalaṃ «điều thiện»)"),
        ("samuddiṭṭhaṃ / vibhajanā (notes)", "«đã được nêu» / «sự phân tích» (no entries)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("… cittasamuṭṭhānañca rūpaṃ, bhavāsavaṃ (cakkaṃ bandhitabbaṃ). (^7-26-109)", "an accusative left alone at the "
         "end of the list (a cut clause): «…, ô nhiễm hiện hữu (nên kết thành vòng xoay)», no verb added"),
        ("kāmāsavaṃ paṭicca … (cakkaṃ bandhitabbaṃ) bhavāsavaṃ paṭicca … (^7-26-109)", "clauses with only a note "
         "between: no comma added"),
        ("vikkhambhite…pe… (^7-26-78)", "the cut participle keeps its noun and its verb (1-02's cut rules, = 3-01's "
         "«vikkhambhite kilese»): «quán xét các phiền não đã bị đè nén…»"),
        ("ariyā maggā…pe… (^7-26-21)", "«các bậc thánh sau khi xuất khỏi con đường…» (as 2-17's «jhānā…» = «sau khi xuất "
         "khỏi tầng thiền…»)"),
        ("nibbānaṃ garuṃ…pe… (^7-26-21)", "«lấy Niết-bàn làm điều trân trọng…»"),
        ("(anulomapadāni gaṇitabbāni) (^7-26-130)", "gaṇitabbāni read as gaṇetabbāni (= 2-15's note)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-3-03.md"


def make_engine():
    return Gocchaka("3-03", ASAVA, PAIRS, VOCAB, titles=TITLES, kinds=KINDS)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--find":
        find(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 8)
        return
    E = make_engine()
    if len(sys.argv) > 1 and sys.argv[1] == "--same":
        same(E, NAME)
        return
    E.run(NAME, "adh-3-03", NOTES_MD, lambda e: gocchaka_notes(e, NAME, "3-03-asavagocchaka", VOCAB, EXTRA, REUSED,
                                                                 setter=True), REUSED)


if __name__ == "__main__":
    main()
