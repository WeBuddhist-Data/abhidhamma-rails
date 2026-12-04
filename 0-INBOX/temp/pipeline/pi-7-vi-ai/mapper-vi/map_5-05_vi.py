"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-05-paccaniya-dukatika (Dhammapaccanīye dukatikapaṭṭhānaṃ:
negated pair with negated triplet).

usage: python -I -X utf8 -B map_5-05_vi.py                   (writes 5-05-paccaniya-dukatika.mapped.md, verifies)
       python -I -X utf8 -B map_5-05_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-05_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-05_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value505(kw, kws, text, pali)
= your table → T505 → map_5-04_vi.value504 (whole chain 5-04 … 1-01).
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


M504 = _load("map_504", "map_5-04_vi.py")
M503 = M504.M503
M502 = M504.M502
M501 = M504.M501
M415 = M504.M415
M402 = M504.M402
M301 = M504.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-05-paccaniya-dukatika"
PREV = M504.value504

T505 = {
    # «(Ekapañhameva. Etena upāyena …)» «(Chỉ có một câu hỏi. Theo cách này, …)» (^7-59-41): one fused keyword for the
    # whole sentence (eka + pañhaṃ + eva), the whole phrase
    "ekapañhameva": "chỉ có một câu hỏi",
}

NEG = M503.NEG


# ============================================================================ reusable tools (5-06 … 5-20)
def dukadi_frag_value(kw, text, pali, value):
    """<Name>dukādi cut at a heading hyphen («Hetusahetukadukādi-kusalattikaṃ» «Các bộ đôi về những gì vừa là gốc rễ
    vừa có gốc rễ và các mục khác với bộ ba về thiện») = <pair heading> + «và các mục khác» (map_4-17_vi.adi_duka_value
    form; frame «Các» dropped)."""
    k = kw[:1].lower() + kw[1:]
    if not k.endswith(("dukādi", "ttikādi", "gocchakādi")):
        return None
    base = k[:-3] + "a"
    h =(M402.duka_frag_value(base, text, pali, value) or M402.tika_frag_value(base, text, pali, value)
         or M502.gocchaka_frag_value(base, text, pali, value))
    if h:
        v = h + " và các mục khác"
        return v if present(v, text) else None
    return None


def plural_frag_value(kw, text, pali, value):
    """<Name>dukāni / -ttikāni / -gocchakāni cut at a heading hyphen («Cūḷantaradukāni-kusalattikaṃ» «Các bộ đôi xen
    giữa nhỏ với …») = the singular heading (frame «Các» dropped, as 4-17)."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+(?:duk|ttik|gocchak))āni$", k)
    if not m or "ādi" in k[-9:]:
        return None
    f = m.group(1) + "aṃ"
    v = value(f, [f], text, pali)
    if v and v.startswith(("bộ đôi", "bộ ba", "nhóm")) and present(v, text):
        return v
    return None


def neg_kenaci_value(kw, text, pali):
    """The paccanīya kenaci member (na + «kenaci viññeyya»): Nakenaci viññeyyaṃ «không phải loại có thể được một loại
    thức nào đó nhận biết», nanakenaci viññeyyaṃ «không phải loại không thể được …» (zeroshot 5-04 / 5-06; 4-16's own
    member nakenaci is another reading). viññeyy- by its first Pāli occurrence: after (N)nakenaci «có thể được …
    nhận biết», after (N)nanakenaci «không thể được … nhận biết»; nakenaci «không phải loại … một loại thức nào đó»,
    nanakenaci «không phải loại không … một loại thức nào đó» (split member: viññeyy- holds «thể được … nhận biết»)."""
    if not pali or not present(NEG.strip(), text):
        return None
    k = lc(kw).lower()
    if k == "nakenaci":
        return pick(text, NEG.strip() + GAP + "một loại thức nào đó")
    if k == "nanakenaci":
        return pick(text, NEG + "không" + GAP + "một loại thức nào đó")
    if not k.startswith("viññeyy"):
        return None
    m = re.search(r"(?<!\w)(\w*kenaci)\s+" + re.escape(kw) + r"(?!\w)", pali)
    if not m:
        return None
    pre = m.group(1).lower()
    if pre == "nakenaci":
        return pick(text, "có thể được … nhận biết")
    if pre == "nanakenaci":
        return pick(text, "không thể được … nhận biết")
    return None


def neg_combined_rules(kw, text, pali, value):
    """The 5-05 rules (headings and the negated kenaci member). None = no rule."""
    for v in (neg_kenaci_value(kw, text, pali),
              dukadi_frag_value(kw, text, pali, value),
              plural_frag_value(kw, text, pali, value)):
        if v is not None:
            return v
    return None


def value505(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → neg_combined_rules → T505 → map_5-04_vi.value504."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T505)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = neg_combined_rules(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value505


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


if __name__ == "__main__":
    if sys.argv[1:2] == ["newpairs"]:
        M415.newpairs(*(int(x) for x in sys.argv[2:4]), part=PART, res=resolver())
    elif M301.main(sys.argv[1:], PART, resolver()):
        build()
