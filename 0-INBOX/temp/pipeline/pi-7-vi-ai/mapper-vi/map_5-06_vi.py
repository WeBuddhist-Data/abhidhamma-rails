"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-06-paccaniya-tikaduka (Dhammapaccanīye tikadukapaṭṭhānaṃ:
negated triplet with negated pair).

usage: python -I -X utf8 -B map_5-06_vi.py                   (writes 5-06-paccaniya-tikaduka.mapped.md, verifies)
       python -I -X utf8 -B map_5-06_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-06_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-06_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value506(kw, kws, text, pali)
= your table → T506 → map_5-05_vi.value505 (whole chain 5-05 … 1-01).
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


M505 = _load("map_505", "map_5-05_vi.py")
M504 = M505.M504
M503 = M505.M503
M502 = M505.M502
M501 = M505.M501
M415 = M505.M415
M402 = M505.M402
M301 = M505.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-06-paccaniya-tikaduka"
PREV = M505.value505

T506 = {}


# ============================================================================ reusable heading tool (5-07 … 5-20)
def adi_plural_value(kw, text, pali, value):
    """<X>ādidukāni / <X>ādigocchakāni the 4-17 adi_duka_value did not reach: a sandhi stem «hetv-» (Sanidassanattika-
    hetvādidukāni «… với các bộ đôi về gốc rễ và các mục khác») = hetu + «và các mục khác»; a gocchaka plural
    (Kusalattika-saññojanādigocchakāni «… với các nhóm về xiềng xích và các mục khác») = <nhóm về X> + «và các mục
    khác» (frame «các» dropped, as 4-17)."""
    k = kw[:1].lower() + kw[1:]
    h = None
    if k.endswith("ādidukāni"):
        stem = k[:-len("ādidukāni")]
        if stem.endswith("v"):
            h = M402.duka_frag_value(stem[:-1] + "uduka", text, pali, value)
    elif k.endswith("ādigocchakāni"):
        stem = k[:-len("ādigocchakāni")]
        for f in (stem + "agocchakaṃ", stem + "gocchakaṃ"):
            g = value(f, [f], text, pali)
            if g and g.startswith("nhóm") and present(g, text):
                h = g
                break
    if h:
        v = h + " và các mục khác"
        return v if present(v, text) else None
    return None


def value506(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → adi_plural_value → T506 → map_5-05_vi.value505."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T506)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = adi_plural_value(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value506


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
