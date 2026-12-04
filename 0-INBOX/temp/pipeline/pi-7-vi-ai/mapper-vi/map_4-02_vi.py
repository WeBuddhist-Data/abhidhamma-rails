"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-02-dukatika-hetuduka (the hetu pair with every triplet; the
first combined chapter: sets the combined-category frames for 4-03 … 4-21 and 5-01 … 5-20).

usage: python -I -X utf8 -B map_4-02_vi.py                   (writes 4-02-dukatika-hetuduka.mapped.md, verifies)
       python -I -X utf8 -B map_4-02_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-02_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-02_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)
       python -I -X utf8 -B map_4-02_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value402(kw, kws, text, pali)
= your table → combined_rules (headings, Xpadaṃ, slips) → T402 → map_4-01_vi.value401 (whole chain 4-01 … 1-01).

Combined categories («hiện tượng vừa <pair member> vừa <triplet member>», Pāli order): every member keyword keeps its
own member value from the chain (Hetuṃ «gốc rễ», Nahetuṃ «không phải là gốc rễ», kusalaṃ «thiện», vipāko «quả của
nghiệp», sukhāya «dễ chịu» …); «vừa … vừa», «và» and the «là» the translation keeps before some triplet members
(«vừa là quả của nghiệp») are frame (3-01 ceva / na ca rule; 1-03 vipāka «là» dropped).
"""
import importlib.util
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map_common_vi as M  # noqa: E402,F401
from map_common_vi import build_part, verify  # noqa: E402


def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, HERE / fn)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M401 = _load("map_401", "map_4-01_vi.py")
M310 = M401.M310
M309 = M401.M309
M303 = M401.M303
M301 = M401.M301
M101 = M401.M101
S = M101.S
pick, lc, present, GAP, NDE = M.pick, M.lc, M.present, M.GAP, M.NDE

PART = "4-02-dukatika-hetuduka"
_NUMS = ("ekaṃ", "dve", "tīṇi", "cattāri", "pañca", "cha", "satta", "aṭṭha", "nava", "dasa")


# ============================================================================ reusable combined-category tools
# (4-03 … 4-21, 5-01 … 5-20 call them with their own value function, normally the previous chapter's valueNNN)
def combined(*members):
    """«vừa A vừa B (vừa C)»: the combined-category chain as the translation writes it (proposal / 4-10 / 4-16 rule),
    members in the order the segment's Vietnamese has them (= Pāli order)."""
    return " ".join("vừa " + m for m in members)


def dukatika_head(pair_head, tika_head):
    """«<bộ đôi về …> với <bộ ba về …>» (Hetuduka-kusalattikaṃ «Bộ đôi về gốc rễ với bộ ba về thiện»); the «với» is
    frame when the two names are separate keywords; a fused keyword takes the whole phrase."""
    return pair_head + " với " + tika_head


def duka_frag_value(kw, text, pali, value):
    """<Name>duka (a pair name cut at the hyphen of a dukatika heading «Hetuduka-kusalattikaṃ», or fused before a
    triplet «Hetudukauppannattikaṃ») = the pair heading the chain gives <name>dukaṃ in this segment («bộ đôi về gốc rễ»,
    «bộ đôi về những gì có gốc rễ» …). value: the chapter's value function (valueNNN)."""
    k = kw[:1].lower() + kw[1:]
    if not k.endswith("duka") or len(k) <= 4:
        return None
    v = value(k + "ṃ", [k + "ṃ"], text, pali)
    if v and v.startswith("bộ đôi") and present(v, text):
        return v
    return None


def tika_frag_value(kw, text, pali, value):
    """<Name>ttika (a triplet name cut at a hyphen: «Kusalattika-…») = the triplet heading of <name>ttikaṃ."""
    k = kw[:1].lower() + kw[1:]
    if not k.endswith("ttika"):
        return None
    v = value(k + "ṃ", [k + "ṃ"], text, pali)
    if v and v.startswith("bộ ba") and present(v, text):
        return v
    return None


def dukatika_fused_value(kw, text, pali, value):
    """<pair>duka<triplet>ttikaṃ as ONE keyword (Hetudukauppannattikaṃ «Bộ đôi về gốc rễ với bộ ba về những gì đã sinh
    khởi») = dukatika_head(pair heading, triplet heading), where the segment has it."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+?duka)(.+ttik(?:aṃ|e|assa|a))$", k)
    if not m:
        return None
    a = duka_frag_value(m.group(1), text, pali, value)
    t = m.group(2)
    t = t if t.endswith("aṃ") else re.sub(r"(e|assa|a)$", "aṃ", t)
    b = value(t, [t], text, pali)
    if a and b and b.startswith("bộ ba"):
        v = dukatika_head(a, b)
        return v if present(v, text) else None
    return None


def _member_forms(stem):
    """Case forms to look a category stem up by (Kusala-padaṃ → kusalaṃ, kusalo …; ācayagāmi → ācayagāmiṃ, -ī …)."""
    if stem.endswith("a"):
        b = stem[:-1]
        return [b + "aṃ", b + "o", b + "ā", stem + "dhammaṃ", b + "assa"]
    if stem.endswith("i"):
        return [stem + "ṃ", stem[:-1] + "ī", stem + "ssa"]
    if stem.endswith("u"):
        return [stem + "ṃ", stem[:-1] + "ū", stem + "ssa"]
    return [stem]


def pada_value(kw, text, pali, value, table=None):
    """<member>padaṃ (heading of a combined chapter: Vipākadhammapadaṃ «Thuật ngữ có khả năng sinh ra quả») =
    «thuật ngữ <member>», the member as the chain gives it in its case forms (1-00 Kusalapadaṃ «thuật ngữ thiện»);
    a comma the heading writes inside the member is punctuation and stays outside the value, so the member keeps its
    one value (Avitakkavicāramattapadaṃ «Thuật ngữ không có sự hướng tâm, chỉ có sự duy trì tâm» = «thuật ngữ không
    có sự hướng tâm chỉ có sự duy trì tâm», as 2-01 avitakkavicāramatt-; 3-09 harmonise-comma rule). table: {stem:
    member} for members the chain does not hold as one word (dassanena / bhāvanāya + pahātabba …)."""
    k = kw[:1].lower() + kw[1:]
    if not k.endswith("padaṃ") or len(k) <= 5:
        return None
    stem = k[:-5]
    cands = []
    if table and stem in table:
        cands.append(table[stem])
    for f in _member_forms(stem):
        v = value(f, [f], text, pali)
        if v and v != NDE and "???" not in v:
            cands.append(v)
    for mem in cands:
        v = "thuật ngữ " + mem
        if present(v, text):
            return v
    return None


def heading_paccaya_value(kw, text):
    """Xpaccayā in a heading (nominative plural: «Nahetu-naārammaṇapaccayā» «Phần không do điều kiện gốc rễ và phần
    không do điều kiện đối tượng») = «điều kiện X» / «phần không do điều kiện X» (sample conventions table)."""
    if not text.lstrip().startswith("#") or not lc(kw).lower().endswith("paccayā"):
        return None
    c = S.condition_candidates(kw)
    if not c:
        return None
    c = [x for x in c if not x.startswith(("do ", "không do "))]
    return pick(text, *c) if c else None


def count_slip_value(kw, text, pali):
    """A bare condition stem standing as a count-line locative («kamma nava», «avigata nava»: slips for kamme / avigate)
    = the locative «trường hợp điều kiện X», mapped as meant (the hyphen runs and headings keep the chain's value)."""
    if not pali or M101._in_run(kw, pali):
        return None
    if not re.search(r"(?<![\w-])" + re.escape(kw) + r"\s+(" + "|".join(_NUMS) + r")(?!\w)", pali):
        return None
    k = lc(kw).lower()
    c = S.condition_candidates(k)
    if not c or not any(x.startswith("điều kiện ") or x.startswith("phần không") for x in c[:1]):
        return None
    neg = k.startswith(("na", "no")) and S.condition_candidates(k[2:]) is not None
    stem_val = c[0].replace("phần không do điều kiện ", "").replace("điều kiện ", "")
    return pick(text, ("trường hợp không do điều kiện " if neg else "trường hợp điều kiện ") + stem_val)


def labbhati_value(kw, text):
    """labbhati by the segment's words: «có được» (3-02, 3-09, 4-01), «có thể có» («chỉ có thể có chủ đạo theo sự cùng
    sinh», 4-02; no negation to carry the modal), «có» (3-04, 3-05; 3-08 «không thể có»: «không thể» with na)."""
    if lc(kw).lower() not in ("labbhati", "labbhanti"):
        return None
    if present("không thể có", text) and not re.search(r"(?<!không )thể có", text):
        return pick(text, "có")
    return pick(text, "có được", "có thể có", "có")


def combined_rules(kw, text, pali, value, pada_table=None):
    """The combined-chapter rule chain (headings, Xpadaṃ, count slips) later combined chapters call with their own
    value function. None = no rule."""
    for v in (heading_paccaya_value(kw, text),
              pada_value(kw, text, pali, value, pada_table),
              dukatika_fused_value(kw, text, pali, value),
              duka_frag_value(kw, text, pali, value),
              tika_frag_value(kw, text, pali, value),
              count_slip_value(kw, text, pali),
              labbhati_value(kw, text)):
        if v is not None:
            return v
    return None


# ============================================================================ this chapter's tables
# members the chain does not hold as one word (the 2-03 / 2-04 members are split keywords there)
PADA402 = {
    "dassanenapahātabba": "cần dứt bỏ bằng sự thấy chân lý",
    "bhāvanāyapahātabba": "cần dứt bỏ bằng sự tu tập",
    "nevadassanenanabhāvanāyapahātabba": "không cần dứt bỏ bằng sự thấy chân lý cũng không cần dứt bỏ bằng sự tu tập",
    "dassanenapahātabbahetuka": "có gốc rễ cần dứt bỏ bằng sự thấy chân lý",
    "bhāvanāyapahātabbahetuka": "có gốc rễ cần dứt bỏ bằng sự tu tập",
    # the heading writes a comma inside the member («…, cũng không …»): punctuation, outside the value
    "nevadassanenanabhāvanāyapahātabbahetuka": ("không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý "
                                                 "cũng không có gốc rễ nào cần dứt bỏ bằng sự tu tập"),
}

T402 = {
    "imamhi": "này",                       # «Trong bộ đôi với bộ ba này …» (dukatike no keyword; «Trong» frame)
    # «(Yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi gaṇitaṃ …)»
    # «(Như trong bộ ba về thiện, cả chiều thuận, chiều nghịch, chiều thuận rồi nghịch lẫn chiều nghịch rồi thuận …)»
    # (-pi «cả … lẫn» frame, as the -vārampi names)
    "anulomampi": "chiều thuận", "paccanīyampi": "chiều nghịch",
    "anulomapaccanīyampi": "chiều thuận rồi nghịch", "paccanīyānulomampi": "chiều nghịch rồi thuận",
    "sampayuttañca": "gắn liền",           # «sukhāya vedanāya sampayuttañca» (category participle, 1-02 sampayutta rule)
}

OVERRIDES = {}

ALLOWED = {}


def value402(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → combined_rules (4-02 PADA402) → T402 → map_4-01_vi.value401."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T402)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return M401.value401(k, ks, tx, pi, t)
    v = combined_rules(kw, text, pali, chain, PADA402)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


VALUE = value402


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


def newpairs(lo=0, hi=10 ** 6):
    """keyword=value pairs of this chapter not found in any earlier pi-7 mapped file (read-only audit)."""
    seen = set()
    for f in HERE.glob("*.mapped.md"):
        if f.name.startswith(PART):
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            if "] " in line:
                seen.update(line.split("] ", 1)[1].split(", "))
    res = resolver()
    out = {}
    for i, (bid, kws) in enumerate(M.read_keywords(PART)):
        if not lo <= i < hi:
            continue
        for kw in kws:
            p = f"{kw}={res(bid, kw, kws)}"
            if p not in seen:
                out.setdefault(p, []).append(bid)
    for p, b in sorted(out.items()):
        print(p, len(b), b[:3])
    print("new pairs", len(out))


if __name__ == "__main__":
    if sys.argv[1:2] == ["newpairs"]:
        newpairs(*(int(x) for x in sys.argv[2:4]))
    elif M301.main(sys.argv[1:], PART, resolver()):
        build()
