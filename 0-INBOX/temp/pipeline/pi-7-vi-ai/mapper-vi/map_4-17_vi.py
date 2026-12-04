"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-17-tikaduka-asavaduka (the Kusalattika with the āsava pairs
and the six gocchaka summaries).

usage: python -I -X utf8 -B map_4-17_vi.py                   (writes 4-17-tikaduka-asavaduka.mapped.md, verifies)
       python -I -X utf8 -B map_4-17_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-17_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-17_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value417(kw, kws, text, pali)
= your table → T417 → map_4-16_vi.value416 (whole chain 4-16 … 1-01).
"""
import importlib.util
import pathlib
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


M416 = _load("map_416", "map_4-16_vi.py")
M415 = M416.M415
M402 = M416.M402
M301 = M416.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "4-17-tikaduka-asavaduka"
PREV = M416.value416

T417 = {}


def adi_duka_value(kw, text, pali, value):
    """<pair>ādidukāni in a heading («1-20-54. Kusalattika-saññojanādidukāni» «… với các bộ đôi về xiềng xích và các
    mục khác»; zeroshot 4-17 «Xādidukāni») = **<pair heading> và các mục khác** (as Paṭiccavārādi «mục về sự tùy thuộc
    và các mục khác», Xpaccayādi «điều kiện X và các mục khác»); the plural «các» before «bộ đôi» is frame (as the
    ghaṭanā headings' «Các», 1-01)."""
    k = kw[:1].lower() + kw[1:]
    if not k.endswith("ādidukāni"):
        return None
    stem = k[: -len("ādidukāni")]
    h = M402.duka_frag_value(stem + "aduka", text, pali, value) or M402.duka_frag_value(stem + "duka", text, pali, value)
    if h:
        v = h + " và các mục khác"
        return v if present(v, text) else None
    return None


def value417(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → adi_duka_value → T417 → map_4-16_vi.value416."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T417)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = adi_duka_value(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value417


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
