"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-02-anuloma-dukaduka, the DUKADUKA SETTER (a pair member x another
pair's member; 5-08 / 5-14 / 5-20 import it).

Later dukaduka chapters import this file (importlib: the name contains "-") and supply only their own strings:

    D5 = importlib … build_rails_5-02_vi.py
    E = D5.Dukaduka("5-08", D5.BLOCKS, vocab, name=NAME, titles=D5.dukaduka_titles(NAME))
    D5.check_titles(E)
    E.run(NAME, "adh-5-08", notes_path, lambda e: D5.dukaduka_notes(e, NAME, title, vocab, extra, reused), reused)

The engine is 5-01's Tikatika (build_rails_5-01_vi: 4-15's Tikaduka on 4-02's Dukatika on 3-01's Pair on 1-02's Triplet,
every body frame 1-01's). This file plugs the COMBINED categories of two pairs into the same slots:

  * pm_forms(pm, e)                  a finished pair member's Pāli surfaces for a slot ending (aṃ / añca / o / assa)
  * PairFirst / pair_first(pd)       a pair as the FIRST word of a combined category (4-02 / 4-15's TripletDef shape:
                                     its two members, its heading fragment «bộ đôi về …»)
  * pside(pd, pm)                    a pair member as the SECOND word (4-15's TSide)
  * dukaduka_vi(first, second)       THE JOIN = 4-15's tikaduka_vi = 4-02's combined_vi in the chapter's Pāli order:
                                     «<first member>, <second member>» («là gốc rễ, có gốc rễ»; «nahetuṃ sahetukaṃ»
                                     «không phải là gốc rễ, có gốc rễ»: user decision D8, 2026-12-02; the pair
                                     nahetu-sahetuka itself keeps 3-01's «không phải là gốc rễ nhưng có gốc rễ»: 1-5,
                                     ^7-56-19, PAIR_FIX)
  * DukadukaBlock(first, second)     one combined pair («Hetuduka-sahetukadukaṃ»)
  * PAIR_SETS / ALL_PAIRS            the pairs of the matrix from the finished pair builders (3-01, 3-02, 3-03, 3-04,
                                     3-05, 3-06, 3-07, 3-08, 3-09; their members byte-identical) and the provisional
                                     ones (PROVISIONAL: 3-10 upādāna, 4-01 kilesa and the piṭṭhi pairs, from the pi-1
                                     rails / termbase, reported)
  * FRAG / combined_pair_title / dukaduka_titles(name)
                                     the heading fragments («Hetuduka» «bộ đôi về gốc rễ», «Cūḷantaraduka» «bộ đôi xen
                                     giữa nhỏ», «Āsavagocchaka» «nhóm về ô nhiễm» …) → every numbered combined heading
                                     and closing of a chapter file
  * DUKADUKA_NOTES / DUKADUKA_HEADINGS / SLIPS / dukaduka_vocab
  * Dukaduka(tag, blocks, vocab, name, titles)
                                     the engine (a Tikatika subclass); check_titles(E); dukaduka_notes(E, …)
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_5-02_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-02_vi.py --show a b (debug: non-empty source lines a … b)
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


T5 = _load("build_rails_5-01_vi.py", "build_rails_5_01_vi__d5")      # tikatika setter (read-only)
K, D, P, TR, G7 = T5.K, T5.D, T5.P, T5.TR, T5.G7
ENDS = K.ENDS                                                       # aṃ, añca, o, assa
P02 = _load("build_rails_3-02_vi.py", "build_rails_3_02_vi__d5")    # cūḷantara pairs (read-only)
G = _load("build_rails_3-03_vi.py", "build_rails_3_03_vi__d5")      # gocchaka setter, āsava pairs (read-only)
P04 = _load("build_rails_3-04_vi.py", "build_rails_3_04_vi__d5")    # saññojana (read-only)
P05 = _load("build_rails_3-05_vi.py", "build_rails_3_05_vi__d5")    # gantha (read-only)
P06 = _load("build_rails_3-06_vi.py", "build_rails_3_06_vi__d5")    # ogha, yoga (read-only)
P07 = _load("build_rails_3-07_vi.py", "build_rails_3_07_vi__d5")    # nīvaraṇa (read-only)
P08 = _load("build_rails_3-08_vi.py", "build_rails_3_08_vi__d5")    # parāmāsa (read-only)
P09 = _load("build_rails_3-09_vi.py", "build_rails_3_09_vi__d5")    # mahantara pairs (read-only)


# =================================================================================================================
# Pair members as the first and the second word of a combined category
# =================================================================================================================
def pm_forms(pm, e):
    """A pair member's Pāli surfaces for a slot ending: a rewritten member's own forms (an indeclinable «upādā»
    stands for every case), a regular a-stem member's stem + the ending."""
    if not pm.rewritten:
        return [pm.pali + e]
    f = pm.pforms
    if e in f:
        return list(f[e])
    if set(f) <= {"o", "ādhipati", "acittasamaṅgissa"}:             # indeclinable (3-09 upādā / noupādā)
        return [x + " ca" for x in f["o"]] if e == "añca" else list(f["o"])
    return []


def _pada(pm):
    w = pm_forms(pm, "o")[0].replace(" ", "")
    return cap(w[:-1] + "a" if w.endswith("o") else w) + "padaṃ"


class PMember:
    """A pair member in 4-02's TMember shape (forms(e), vi, key, stem, kind, pada)."""

    def __init__(self, pm):
        self.pm, self.key, self.vi = pm, pm.key, pm.vi
        self.kind = "pair"
        self.stem = pm_forms(pm, "o")[0]
        self.pada = _pada(pm)

    def forms(self, e):
        return pm_forms(self.pm, e)


class PairFirst:
    """A pair as the first word of a combined category, in 4-02's TripletDef shape: key, pali («hetudukaṃ»), vi_title
    (its heading fragment «bộ đôi về gốc rễ»), members."""

    def __init__(self, key, pd, vi_title=None):
        self.key, self.pd = key, pd
        self.pali = low(pd.title)
        self.vi_title = vi_title or low(P.pair_title(pd.topic))
        self.members = [PMember(pd.a), PMember(pd.b)]


def pside(first, pm):
    """A pair member as the SECOND word (4-15's TSide)."""
    forms = {e: pm_forms(pm, e) for e in ENDS}
    forms = {e: v for e, v in forms.items() if v}
    return K.TSide(f"{first.key}{pm.key}", pm.vi, forms, _pada(pm))


def dukaduka_vi(tm, side_vi):
    """THE DUKADUKA JOIN: 4-15's tikaduka_vi (= 4-02's combined_vi), the first word's member first: «là gốc rễ, có gốc
    rễ», «có gốc rễ, là gốc rễ», «không phải là gốc rễ, có gốc rễ» (user decision D8)."""
    return K.tikaduka_vi(tm.vi, side_vi)


def dukaduka_member(tdef, tm, side):
    """One combined category (3-01's rewritten PM): every surface «<first word> <second word>»; in a slot list the
    first word stays accusative and the second takes the «ca» («hetuṃ sahetukañca»), as 4-15's tikaduka_member."""
    key = f"{tdef.key}_{tm.key}_{side.key}"
    forms = {}
    for e in ENDS:
        te = "aṃ" if e == "añca" else e
        if e not in side.forms:
            continue
        fs = [f"{t} {p}" for t in tm.forms(te) for p in side.forms[e]]
        if fs:
            forms[e] = list(dict.fromkeys(fs))
    mb = P.PM(key, "x" + key, dukaduka_vi(tm, side.vi), forms)
    mb.side, mb.tdef, mb.tm = side, tdef, tm
    return mb


class DukadukaBlock(K.TikadukaBlock):
    """One combined pair: the first pair's members x the second pair's members (4-15's «triplets» x «sides»)."""

    def __init__(self, first, second):
        sides = []
        for pm in (second.pd.a, second.pd.b):
            sd = pside(first, pm)
            sd.pm_key = pm.key
            sides.append(sd)
        super().__init__(second.pali, second.pd.topic, sides, [first])
        self.pair_frag = second.vi_title
        self.first, self.second = first, second


# =================================================================================================================
# The pairs of the matrix (finished builders) and the provisional ones
# =================================================================================================================
def _pick(pairs, *titles):
    by = {pd.title: pd for pd in pairs}
    return [by[t] for t in titles]


HETUDUKA = P.PAIRS[0]                                                # 3-01 Hetudukaṃ (hetu / nahetu)
PAIRS_301 = list(P.PAIRS[1:])                                         # sahetuka … nahetusahetuka
PAIRS_302 = list(P02.PAIRS)                                           # sappaccaya … kenaci viññeyya
PAIRS_303 = list(G.PAIRS)                                             # āsava (six pairs)
PAIRS_GOCCH = (_pick(P04.PAIRS, "Saññojanadukaṃ") + _pick(P05.PAIRS, "Ganthadukaṃ")
               + _pick(P06.PAIRS, "Oghadukaṃ", "Yogadukaṃ") + _pick(P07.PAIRS, "Nīvaraṇadukaṃ")
               + _pick(P08.PAIRS, "Parāmāsadukaṃ"))
PARAMASA = P08.PARA                                                   # 3-08 «sự hiểu sai lệch»
PAIRS_309 = list(P09.PAIRS)                                           # mahantara (fourteen pairs)

# PROVISIONAL (their pair chapters 3-10, 4-01 are not declared finished): the members from the pi-1 rails (asserted
# in REUSED) with 3-03's cluster functions (x_member «là X», no_member «không phải là X»), the piṭṭhi pairs as 3-02's
# aa_member; the same Vietnamese as the current 3-10 / 4-01 builders; reported to the coordinator for alignment
UPADANA = G.Cluster("upadana", "upādān", "sự bám víu")                 # pi-1 / termbase Upādānañca
KILESA = G.Cluster("kilesa", "kiles", "phiền não")                     # pi-1 / termbase Kilesaṃ
PAIRS_PROV_CL = [P.PairDef(t, cl.noun, G.x_member(cl), G.no_member(cl))
                 for t, cl in (("Upādānadukaṃ", UPADANA), ("Kilesadukaṃ", KILESA))]
PITTHI = [   # (key, Pāli stem, Vietnamese, negated key, stem, Vietnamese), the pi-1 rails «Các hiện tượng …»
    ("dpah", "dassanena pahātabb", "cần dứt bỏ bằng sự thấy chân lý",
     "ndpah", "nadassanena pahātabb", "không cần dứt bỏ bằng sự thấy chân lý"),
    ("bpah", "bhāvanāya pahātabb", "cần dứt bỏ bằng sự tu tập",
     "nbpah", "nabhāvanāya pahātabb", "không cần dứt bỏ bằng sự tu tập"),
    ("dpahh", "dassanena pahātabbahetuk", "có gốc rễ cần dứt bỏ bằng sự thấy chân lý",
     "ndpahh", "nadassanena pahātabbahetuk", "không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý"),
    ("bpahh", "bhāvanāya pahātabbahetuk", "có gốc rễ cần dứt bỏ bằng sự tu tập",
     "nbpahh", "nabhāvanāya pahātabbahetuk", "không có gốc rễ nào cần dứt bỏ bằng sự tu tập"),
    ("savit", "savitakk", "có sự hướng tâm", "avit", "avitakk", "không có sự hướng tâm"),
    ("savic", "savicār", "có sự duy trì tâm", "avic", "avicār", "không có sự duy trì tâm"),
    ("sapit", "sappītik", "có sự hân hoan", "apit", "appītik", "không có sự hân hoan"),
    ("pitis", "pītisahagat", "có sự hân hoan đi kèm", "npitis", "napītisahagat", "không có sự hân hoan đi kèm"),
    ("sukhs", "sukhasahagat", "có hạnh phúc đi kèm", "nsukhs", "nasukhasahagat", "không có hạnh phúc đi kèm"),
    ("upeks", "upekkhāsahagat", "có sự bình thản đi kèm", "nupeks", "naupekkhāsahagat",
     "không có sự bình thản đi kèm"),
    ("kama", "kāmāvacar", "thuộc cõi dục lạc", "nkama", "nakāmāvacar", "không thuộc cõi dục lạc"),
    ("rupav", "rūpāvacar", "thuộc cõi hình sắc", "nrupav", "narūpāvacar", "không thuộc cõi hình sắc"),
    ("arupav", "arūpāvacar", "thuộc cõi không hình sắc", "narupav", "naarūpāvacar", "không thuộc cõi không hình sắc"),
    ("pariy", "pariyāpann", "nằm trong các cõi tồn tại", "apariy", "apariyāpann", "không nằm trong các cõi tồn tại"),
    ("niyy", "niyyānik", "dẫn đến giải thoát", "aniyy", "aniyyānik", "không dẫn đến giải thoát"),
    ("niyat", "niyat", "cố định", "aniyat", "aniyat", "không cố định"),
    ("sautt", "sauttar", "còn có điều cao hơn", "anutt", "anuttar", "không có điều gì cao hơn"),
    ("sarana", "saraṇ", "có xung đột", "arana", "araṇ", "không có xung đột"),
]
PAIRS_PITTHI = [P.PairDef(cap(st.replace(" ", "")) + "adukaṃ", f"những gì {vi}", P.aa_member(k, st, vi),
                          P.aa_member(nk, nst, nvi)) for k, st, vi, nk, nst, nvi in PITTHI]
PAIR_SETS = [PAIRS_301, PAIRS_302, PAIRS_303, PAIRS_GOCCH, PAIRS_309, PAIRS_PROV_CL, PAIRS_PITTHI]
ALL_PAIRS = [pd for ps in PAIR_SETS for pd in ps]
_NS = next(pd for pd in PAIRS_301 if pd.title == "Nahetusahetukadukaṃ")
_SA = next(pd for pd in PAIRS_301 if pd.title == "Sahetukadukaṃ")
# ^7-56-19 (1-5): the hetu pair with the sixth pair, written «nahetuṃ sahetukaṃ»: 3-01's pair members (user decision D8)
PAIR_FIX = [("^7-56-19", K.tikaduka_vi(HETUDUKA.b.vi, _p.vi), _m.vi, 2) for _p, _m in ((_SA.a, _NS.a), (_SA.b, _NS.b))]

HETU_FIRST = PairFirst("d0", HETUDUKA)
FIRSTS = {pd.title: PairFirst(f"d{i}", pd) for i, pd in enumerate(ALL_PAIRS, 1)}
BLOCKS = ([DukadukaBlock(HETU_FIRST, FIRSTS[pd.title]) for pd in ALL_PAIRS]
          + [DukadukaBlock(FIRSTS[pd.title], HETU_FIRST) for pd in ALL_PAIRS])

# heading fragments (termbase «…duka» / «…gocchaka», heading fragment) and the group names of the matrix
FRAG = {}
for _pd in [HETUDUKA] + ALL_PAIRS:
    _b = low(_pd.title)[:-len("dukaṃ")]
    FRAG[_b + "duka"] = FRAG[_b + "dukaṃ"] = low(P.pair_title(_pd.topic))
FRAG.update({
    "cūḷantaraduka": "bộ đôi xen giữa nhỏ", "cūḷantaradukaṃ": "bộ đôi xen giữa nhỏ",                # termbase
    "mahantaraduka": "bộ đôi xen giữa lớn", "mahantaradukaṃ": "bộ đôi xen giữa lớn",
    "saññojanādiduka": "bộ đôi về xiềng xích và các mục khác",
    "saññojanādidukāni": "bộ đôi về xiềng xích và các mục khác",
    "piṭṭhiduka": "bộ đôi cuối", "piṭṭhidukaṃ": "bộ đôi cuối",
    "hetugocchaka": low(P.gocchaka_title("gốc rễ")), "hetugocchakaṃ": low(P.gocchaka_title("gốc rễ")),
    "āsavagocchaka": "nhóm về ô nhiễm", "āsavagocchakaṃ": "nhóm về ô nhiễm",
    "upādānagocchaka": "nhóm về sự bám víu", "upādānagocchakaṃ": "nhóm về sự bám víu",
    "kilesagocchaka": "nhóm về phiền não", "kilesagocchakaṃ": "nhóm về phiền não",
    # no termbase entry: 3-01's gocchaka_title with the pi-1 / termbase noun (Parāmāsaṃ «sự hiểu sai lệch»)
    "parāmāsagocchaka": low(P.gocchaka_title("sự hiểu sai lệch")),
    "parāmāsagocchakaṃ": low(P.gocchaka_title("sự hiểu sai lệch")),
})
DUKADUKA_HEADINGS = {
    "Dhammānulome dukadukapaṭṭhānaṃ":
        f"{S.PATTHANA_TITLES['Dukadukapaṭṭhānaṃ']} trong {low(S.MODES['Dhammānulome'])}",        # termbase
    # «Anulomapaṭṭhānaṃ niṭṭhitaṃ.»: the paṭṭhāna in the positive order (termbase Anulomadukatikapaṭṭhānato «các
    # quan hệ điều kiện theo bộ đôi với bộ ba trong chiều thuận»)
    "Anulomapaṭṭhānaṃ": f"{S.BOOK_TITLE} trong {low(S.MODES['Anulomaṃ'])}",
    "Hetugocchakaṃ": P.gocchaka_title("gốc rễ"),                                                # 3-01
    "Cūḷantaradukaṃ": cap(FRAG["cūḷantaradukaṃ"]),                                             # 3-02
}
HEAD_RE = re.compile(r"(?:(\d+(?:-\d+)+\.?) )?(\w+?)-(\w+)")


def combined_pair_title(text):
    """«1-1. Hetuduka-sahetukadukaṃ» → «1-1. Bộ đôi về gốc rễ với bộ đôi về những gì có gốc rễ»; «Hetudukaāsava-
    gocchakaṃ» (a closing, no hyphen) → «Bộ đôi về gốc rễ với nhóm về ô nhiễm» (None when not a combined title)."""
    m = HEAD_RE.fullmatch(text)
    if m and low(m.group(2)) in FRAG and low(m.group(3)) in FRAG:
        v = D.title_join(cap(FRAG[low(m.group(2))]), FRAG[low(m.group(3))])
        return f"{m.group(1)} {v}" if m.group(1) else v
    lt = low(text)
    for k in sorted(FRAG, key=len, reverse=True):
        if (k.endswith("duka") or k.endswith("gocchaka")) and lt.startswith(k) and lt[len(k):] in FRAG:
            return D.title_join(cap(FRAG[k]), FRAG[lt[len(k):]])
    return None


def dukaduka_titles(name):
    """Every combined heading and closing of a chapter file, plus the shared dukaduka headings (each title's closing
    «… niṭṭhitaṃ.» = «… đã hoàn tất.», 3-01's Pair)."""
    tt = dict(DUKADUKA_HEADINGS)
    for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
        texts = []
        if ln.startswith("#"):
            texts.append(re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*"))
        texts += re.findall(r"(\w+) niṭṭhitaṃ\.", ln)
        for t in texts:
            v = combined_pair_title(t)
            if v:
                tt[t] = v
    return tt


# =================================================================================================================
# Notes and slips the dukaduka chapters share
# =================================================================================================================
_V = S.VARA
_SAN = "Đã được tóm lược"
_CUT_PV = f"{_V['Sahajātavāro']}{PE} {low(_V['Pañhāvāro'])}"
_CUT_SPV = f"{_V['Sahajātavāro']}{PE} {low(_V['Sampayuttavāro'])}, {low(_V['Pañhāvāro'])}"
_FIVE = D._FIVE
_PAT = D._PAT
DUKADUKA_NOTES = {
    "(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisaṃ.)":
        f"({_FIVE} cũng giống như {_PAT}.)",
    "(Sahajātavārampi… pañhāvārampi evaṃ vitthāretabbaṃ.)":
        f"({_CUT_PV} cũng nên được trình bày chi tiết như vậy.)",
    "(Sahajātavārampi… sampayuttavārampi pañhāvārampi paṭiccavārasadisaṃ vitthāretabbaṃ.)":
        f"({_CUT_SPV} cũng nên được trình bày chi tiết giống như {_PAT}.)",
    "(Saṃkhittaṃ. Pañhāvārampi evaṃ vitthāretabbaṃ.)":
        f"({_SAN}. {_V['Pañhāvāro']} cũng nên được trình bày chi tiết như vậy.)",
    "(Sappaccayadukasadisaṃ.)": f"(Giống như {low(P.pair_title('những gì có điều kiện'))}.)",   # (termbase …dukasadisaṃ)
    "(sabbattha gocchakaṃ vitthāretabbaṃ.)": "(ở mọi chỗ, các nhóm nên được trình bày chi tiết.)",   # termbase gocchaka
    "(Sabbattha nava, vipākaṃ natthi.)": f"(Ở mọi chỗ đều có chín, không có {S.cname('vipāka')}.)",   # (1-01 vipākaṃ natthi)
    "(Sabbattha nava, sabbattha vitthāro.)": "(Ở mọi chỗ đều có chín, ở mọi chỗ đều được trình bày chi tiết.)",
    "(Sabbattha nava, sabbattha vitthāro)": "(Ở mọi chỗ đều có chín, ở mọi chỗ đều được trình bày chi tiết)",
}
SLIPS = [
    (r"\bhetu hetu ceva sahetuko dhammo", "hetu hetu ceva sahetuko ca dhammo",
     "«ca» missing in «hetu hetu ceva sahetuko dhammo» (^7-56-17), rendered as meant"),
    (r"\bno parāmāso\b", "noparāmāso", "noparāmāso written apart (^7-56-43), as noparāmāsaṃ before it"),
    (r"\bnakenaci viññeyy", "kenaci naviññeyy",
     "nakenaci viññeyyaṃ = the pair member kenaci naviññeyyaṃ (^7-56-78), rendered as meant"),
]


def dukaduka_vocab():
    return {"SLIPS": list(SLIPS), "INLINE_NOTES": dict(DUKADUKA_NOTES), "NOTES": {}, "HEADINGS": {}}


# =================================================================================================================
# The engine
# =================================================================================================================
class Dukaduka(T5.Tikatika):
    """Combined categories (a pair member x another pair's member) in 5-01's / 4-15's / 4-02's / 3-01's / 1-02's
    slots. blocks: [DukadukaBlock]; titles: dukaduka_titles(name) and any extra heading. 4-15's Tikaduka __init__ is
    followed step by step, the combined members made by dukaduka_member."""

    def __init__(self, tag, blocks, vocab, name=None, titles=None):
        self.blocks = blocks
        self.triplets = []
        for b in blocks:
            self.triplets += [t for t in b.triplets if t not in self.triplets]
        self.sides = [sd for b in blocks for sd in b.sides]
        cms = [dukaduka_member(td, tm, sd) for b in blocks for td in b.triplets for sd in b.sides
               for tm in td.members]
        seen = {}
        for mb in cms:                               # no surface may name two combined categories
            for f in mb.surfaces():
                assert seen.setdefault(f, mb.vi) == mb.vi, f"surface {f!r} names two categories"
        tt = {"Paṭiccavārādi": cap(K.TB_PATICCADI)}
        for n in ("1-6.", "1-7."):
            tt[f"{n} Paṭiccavārādi"] = f"{n} {cap(K.TB_PATICCADI)}"
        for b in blocks:
            for sd in b.sides:
                tt.setdefault(sd.pada, K.pada_vi(sd))
        tt.update(titles or {})
        self.titles_k = tt
        base = G7.merge(K.tikaduka_vocab(), G7.merge(T5.tikatika_vocab(), G7.merge(dukaduka_vocab(), vocab)))
        P.Pair.__init__(self, tag, [], base, extra_members=cms, titles=tt, closings={})
        self.combined = cms
        self._dukatika_install()
        self._tikaduka_install()


# APPROVED §6: «the Kenaci viññeyya heading» aligned to the chosen viññeyya- «có thể được … nhận biết» (3-02's title
# «Bộ đôi về những gì có thể được một loại thức nào đó nhận biết»); the termbase heading entry stays
TB_ALIGNED = {"kenaciviññeyyaduka", "kenaciviññeyyadukaṃ"}


def check_titles(E, name):
    """The pair fragments of every heading of the chapter and its «…padaṃ» headings against the locked termbase
    (where it has them)."""
    tb = TERMBASE.read_text(encoding="utf-8")
    probs = []
    for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
        if not ln.startswith("#"):
            continue
        t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
        m = HEAD_RE.fullmatch(t)
        if m and low(m.group(2)) in FRAG:
            for w in (m.group(2), m.group(3)):
                if low(w) in TB_ALIGNED:
                    continue
                tm = re.search(rf"^{re.escape(cap(w))}: \{{[^}}]*?\(heading[^)]*\): ([^}};]*)[}};]", tb, re.M)
                if tm and low(tm.group(1)) != FRAG[low(w)]:
                    probs.append(f"{w}: termbase {tm.group(1)!r}, here {FRAG[low(w)]!r}")
        elif t.endswith("padaṃ") and t in E.titles_k:
            tm = re.search(rf"^{re.escape(t)}: \{{[^}}]*\(heading\): ([^}}]*)\}}", tb, re.M)
            if tm and low(tm.group(1)) != low(E.titles_k[t]):
                probs.append(f"{t}: termbase {tm.group(1)!r}")
    assert not probs, "\n".join(probs)


# =================================================================================================================
# notes-rails-<N>.md for a dukaduka chapter
# =================================================================================================================
def dukaduka_notes(E, name, title, vocab, extra=(), reused=(), setter=False):
    body = T5.tikatika_notes(E, name, title, vocab, extra, reused, setter=False, label="combined pair of pairs")
    body = body.replace("(Triplet), the pair machinery 3-01's (Pair), the triplet members and the join 4-02's "
                        "(Dukatika), the engine 4-15's (Tikaduka)",
                        "(Triplet), the pair machinery and the members 3-01's (Pair) and the finished pair chapters', "
                        "the join 4-02's (Dukatika), the engine 4-15's (Tikaduka) and 5-01's (Tikatika)")
    lines = body.split("\n")
    head = [f"# pi-7 rails {title}: " + ("the dukaduka slots (setter for 5-02 and the dukaduka chapters 5-08, 5-14, "
                                          "5-20)" if setter else "dukaduka members and new strings")]
    out = head + lines[1:3]
    if setter:
        out += ["", "Later dukaduka chapters: `D5 = importlib (spec_from_file_location) of rails\\build_rails_5-02_vi.py`; "
                "`E = D5.Dukaduka(tag, D5.BLOCKS, vocab, name=NAME, titles=D5.dukaduka_titles(NAME))` (or their own "
                "`[D5.DukadukaBlock(D5.HETU_FIRST, D5.FIRSTS['Sahetukadukaṃ']), …]`); `D5.check_titles(E, NAME)` "
                "before `E.run(NAME, 'adh-<N>', notes_path, lambda e: D5.dukaduka_notes(e, NAME, title, vocab, extra, "
                "reused), reused)`. Exposed: pm_forms, PMember, PairFirst, pside, PAIR_FIX, dukaduka_vi (THE JOIN = "
                "4-15's tikaduka_vi = 4-02's combined_vi), dukaduka_member, DukadukaBlock, HETUDUKA, PAIR_SETS, "
                "ALL_PAIRS, PARAMASA, UPADANA, KILESA, PITTHI, PAIRS_PITTHI, HETU_FIRST, FIRSTS, BLOCKS, FRAG, "
                "combined_pair_title, dukaduka_titles, DUKADUKA_HEADINGS, DUKADUKA_NOTES, SLIPS, dukaduka_vocab, "
                "Dukaduka, check_titles, dukaduka_notes.",
                "", "## The dukaduka pattern (THE JOIN, dukaduka_vi = 4-15's tikaduka_vi = 4-02's combined_vi)", "",
                "combined category «<first pair word> <second pair word> dhammaṃ / dhammo / dhammassa» = «hiện tượng "
                "<first member>, <second member>» (the Pāli order, «, » between the two predicates: «hetuṃ sahetukaṃ "
                "dhammaṃ» = «hiện tượng là gốc rễ, có gốc rễ»; «sahetukaṃ hetuṃ dhammaṃ» = «hiện tượng có gốc rễ, là "
                "gốc rễ»)",
                "the members = byte-identical to the finished pair chapters (3-01, 3-02, 3-03, 3-04, 3-05, 3-06, 3-07, "
                "3-08, 3-09 builders); PROVISIONAL (pair chapters not declared finished): upādāna, kilesa (3-03's x_member "
                "/ no_member with the pi-1 nouns) and the eighteen piṭṭhi pairs (pi-1 rails «Các hiện tượng …»)",
                "«nahetuṃ sahetukaṃ dhammaṃ» as a combination (1-1) = «hiện tượng không phải là gốc rễ, có gốc rễ»; as the "
                "sixth pair's member (1-5, ^7-56-19, PAIR_FIX) = «hiện tượng không phải là gốc rễ nhưng có gốc rễ», "
                "«nahetuṃ ahetukaṃ dhammaṃ» = «… và không có gốc rễ» (3-01 NS / NA; user decision D8)",
                "Xduka-Ydukaṃ / Xgocchaka-Ydukaṃ (combined heading) = «<first fragment> với <second fragment>» "
                "(termbase heading fragments: «Bộ đôi về gốc rễ với bộ đôi về những gì có gốc rễ», «Nhóm về ô nhiễm "
                "với bộ đôi về gốc rễ», «Bộ đôi xen giữa nhỏ với bộ đôi về gốc rễ» …; «với» as dukadukapaṭṭhānaṃ "
                "«theo bộ đôi với bộ đôi»; «cùng với» when the first title already has «với», 4-02's title_join)",
                "XdukaYgocchakaṃ niṭṭhitaṃ. = «<first fragment> với <second fragment> đã hoàn tất.»",
                "", "## Heading fragments (FRAG)", ""]
        out += [f"{k} = {v}" for k, v in FRAG.items()]
        out += ["", "## Shared notes (DUKADUKA_NOTES, on top of 4-02's, 4-15's and 5-01's)", ""]
        out += [f"{k} = {v}" for k, v in DUKADUKA_NOTES.items()]
        out += ["", "## Shared headings (DUKADUKA_HEADINGS)", ""]
        out += [f"{k} = {v}" for k, v in DUKADUKA_HEADINGS.items()]
        out += ["", "## Pāli slips (SLIPS)", ""]
        out += [f"/{a_}/ → {b_} = {n_}" for a_, b_, n_ in SLIPS]
    return "\n".join(out + lines[3:])


# =================================================================================================================
# Chapter 5-02-anuloma-dukaduka
# =================================================================================================================
NAME = "5-02-anuloma-dukaduka.md"
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]),
    "INLINE_NOTES": {},
    "NOTES": {},
    "LINE_FIX": PAIR_FIX,
}
REUSED = list(P.REUSED) + [
    (f"{cl.stem}ā dhammā", f"Các hiện tượng là {cl.noun}", "1") for cl in (UPADANA, KILESA)] + [
    (f"no {cl.stem}ā dhammā", f"Các hiện tượng không phải là {cl.noun}", "1") for cl in (UPADANA, KILESA)] + [
    (f"{st}ā dhammā", f"Các hiện tượng {vi}", "1") for _k, st, vi, _nk, _ns, _nv in PITTHI] + [
    (("na " + nst[2:] if nst[2:] == st else nst) + "ā dhammā", f"Các hiện tượng {nvi}", "1")
    for _k, st, _v, _nk, nst, nvi in PITTHI] + [
    ("Cūḷantaradukaṃ", "Bộ đôi xen giữa nhỏ", "1"), ("Mahantaradukaṃ", "Bộ đôi xen giữa lớn", "1")]
NOTES_MD = RAILS_DIR / "notes-rails-5-02.md"
EXTRA = [
    ("Strings first built before 3-10 / 4-01 (consistency step: the 20 pairs' members, forms and titles = 3-10's and "
     "4-01's)", [
        ("upādāna- (3-10)", f"«{G.x_member(UPADANA).vi}» (pi-1 upādānā dhammā; 3-03 x_member)"),
        ("kilesa- (4-01)", f"«{G.x_member(KILESA).vi}» (pi-1 kilesā dhammā; 3-03 x_member)"),
        ("piṭṭhi pairs (4-01)", "the pi-1 rails members: " + "; ".join(f"{st}- «{vi}» / {nst}- «{nvi}»"
                                                                       for _k, st, vi, _nk, nst, nvi in PITTHI)),
        ("Parāmāsagocchakaṃ (closing)", f"«{cap(FRAG['parāmāsagocchakaṃ'])}» (no termbase entry; 3-01 gocchaka_title "
         "with 3-08's noun «sự hiểu sai lệch»)"),
    ]),
    ("Termbase notes (reported)", [
        ("nahetu / nadassanena / nabhāvanāya / napītisahagata / nakāmāvacara … (positive pair members)", "«không phải "
         "là …» / «không …» as 3-01 and the pi-1 rails (APPROVED §6: «không phải loại …» is the paccanīya form): "
         "adherence misses, decision-level"),
        ("Anulomapaṭṭhānaṃ niṭṭhitaṃ.", "«Các quan hệ điều kiện trong chiều thuận đã hoàn tất.» (no termbase entry; "
         "Paṭṭhāna «Các quan hệ điều kiện», termbase Anulomadukatikapaṭṭhānato «… trong chiều thuận»)"),
        ("Hetuduka-saññojanādidukāni (heading)", "termbase Saññojanādiduka «bộ đôi về xiềng xích và các mục khác»"),
        ("(sabbattha gocchakaṃ vitthāretabbaṃ.)", "«(ở mọi chỗ, các nhóm nên được trình bày chi tiết.)» (termbase "
         "gocchaka «nhóm»)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Nahetuṃ sahetukaṃ / ahetukaṃ dhammaṃ (1-1, 1-5)", "the same Pāli: the comma join in 1-1, 3-01's members in 1-5 "
         "(user decision D8)"),
        ("hetu hetu ceva sahetuko dhammo (^7-56-17)", "«ca» missing: rendered as meant «vừa là gốc rễ vừa có gốc rễ»"),
        ("hetu no parāmāso dhammo (^7-56-43)", "noparāmāso written apart: as meant"),
        ("nakenaci viññeyyaṃ (^7-56-78)", "= kenaci naviññeyyaṃ (3-02's pair member), as meant"),
        ("Appaṭighaṃ hetuṃ dhammaṃ paṭicca sappaṭigho hetu dhammo (^7-56-75)", "appaṭigha → sappaṭigha as written"),
        ("Hetuṃ upādānaṃ dhammaṃ paṭicca nahetu upādāno dhammo (^7-56-58)", "hetu → nahetu as written"),
        ("… dhammaṃ paṭicca…. (^7-56-86 …)", "a cut after «paṭicca» closing the sentence: kept"),
    ]),
]


def make_engine():
    E = Dukaduka("5-02", BLOCKS, VOCAB, name=NAME, titles=dukaduka_titles(NAME))
    check_titles(E, NAME)
    return E


def notes_md(E):
    return dukaduka_notes(E, NAME, "5-02-anuloma-dukaduka", VOCAB, EXTRA, REUSED, setter=True)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-02", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
