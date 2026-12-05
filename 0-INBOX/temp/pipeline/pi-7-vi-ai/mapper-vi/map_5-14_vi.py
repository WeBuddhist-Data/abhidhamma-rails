"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-14-anulomapaccaniya-dukaduka (Dhammānulomapaccanīye
dukadukapaṭṭhānaṃ: positive pair-with-pair basis, negated outcome; end of the Anulomapaccanīya).

usage: python -I -X utf8 -B map_5-14_vi.py                   (writes 5-14-anulomapaccaniya-dukaduka.mapped.md, verifies)
       python -I -X utf8 -B map_5-14_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-14_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-14_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value514(kw, kws, text, pali)
= your table → T514 → map_5-13_vi.value513 (whole chain 5-13 … 1-01).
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


M513 = _load("map_513", "map_5-13_vi.py")
M512 = M513.M512
M511 = M513.M511
M510 = M513.M510
M509 = M513.M509
M508 = M513.M508
M505 = M513.M505
M504 = M513.M504
M503 = M513.M503
M502 = M513.M502
M501 = M513.M501
M415 = M513.M415
M402 = M513.M402
M301 = M513.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-14-anulomapaccaniya-dukaduka"
PREV = M513.value513

T514 = {}


# ============================================================================ reusable heading tool (5-14 … 5-20)
def adi_gocchaka_value(kw, text, pali, value):
    """<name>ādigocchakaṃ / <Name>gocchakādi («Hetuduka-saññojanādigocchakaṃ» «Bộ đôi về gốc rễ với nhóm về xiềng xích
    và các mục khác»; zeroshot 5-14 «Saññojanagocchakādi / Upādānagocchakādi») = the chain's <name>gocchakaṃ heading
    + «và các mục khác» (as map_5-06_vi.adi_plural_value saññojanādigocchakāni; frame «Các» dropped). None = no rule."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+?)(ādigocchak(?:aṃ|a)|gocchakādi)$", k)
    if not m:
        return None
    stem = m.group(1) + ("a" if m.group(2).startswith("ā") else "")   # sandhi saññojana + ādi = saññojanādi
    head = value(stem + "gocchakaṃ", [stem + "gocchakaṃ"], text, pali)
    if head and head.startswith("nhóm"):
        v = head + " và các mục khác"
        if present(v, text):
            return v
    return None


def value514(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → adi_gocchaka_value → T514 → map_5-13_vi.value513."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T514)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = adi_gocchaka_value(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value514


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
