"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-16-tikaduka-sappaccayaduka (the Kusalattika with the
cūḷantara pairs).

usage: python -I -X utf8 -B map_4-16_vi.py                   (writes 4-16-tikaduka-sappaccayaduka.mapped.md, verifies)
       python -I -X utf8 -B map_4-16_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-16_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-16_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value416(kw, kws, text, pali)
= your table → T416 → map_4-15_vi.value415 (whole chain 4-15 … 1-01, tikaduka heading tools included).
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


M415 = _load("map_415", "map_4-15_vi.py")
M402 = M415.M402
M301 = M415.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "4-16-tikaduka-sappaccayaduka"
PREV = M415.value415

T416 = {}


def duka_sadisa_value(kw, text, pali, value):
    """<pair>dukasadisaṃ / -sadisā in a note («(sappaccayadukasadisaṃ)» «(giống như bộ đôi về những gì có điều kiện)»;
    zeroshot 4-16) = «giống như <pair heading>», the pair heading as the chain gives <pair>dukaṃ (as the 3-04 … 4-13
    SADISA values «giống như bộ đôi về thế gian», «… về những gì có sự hân hoan»); never «đều» (3-03 rule)."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+duka)sadis(?:aṃ|ā|o)$", k)
    if not m:
        return None
    h = M402.duka_frag_value(m.group(1), text, pali, value)
    if h:
        v = "giống như " + h
        return v if present(v, text) else None
    return None


def nakenaci_value(kw, text, pali):
    """viññeyy- after the fused «nakenaci» (not a keyword: «Kusalaṃ nakenaci viññeyyaṃ dhammaṃ» «… vừa không thể được
    một loại thức nào đó nhận biết», ^7-50-48) = **không thể được … nhận biết**, the 3-02 / 4-04 naviññeyy- value
    (the negation has no other keyword to carry it)."""
    k = lc(kw).lower()
    if not k.startswith("viññeyy") or not pali or not re.search(r"(?<!\w)nakenaci\s+" + re.escape(kw), pali):
        return None
    return pick(text, "không thể được … nhận biết")


def value416(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → nakenaci_value → duka_sadisa_value → T416 → map_4-15_vi.value415."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = nakenaci_value(kw, text, pali)
    if v is not None:
        return v
    t = dict(T416)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = duka_sadisa_value(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}


VALUE = value416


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
