"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-01-anuloma-tikatika (Dhammānulome tikatikapaṭṭhānaṃ:
every triplet with every triplet, anuloma; the first tikatika chapter).

usage: python -I -X utf8 -B map_5-01_vi.py                   (writes 5-01-anuloma-tikatika.mapped.md, verifies)
       python -I -X utf8 -B map_5-01_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-01_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-01_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value501(kw, kws, text, pali)
= your table → tikatika_rules → T501 → map_4-21_vi.value421 (whole chain 4-21 … 1-01).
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


M421 = _load("map_421", "map_4-21_vi.py")
M415 = M421.M415
M402 = M421.M402
M301 = M421.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-01-anuloma-tikatika"
PREV = M421.value421

T501 = {}


# ============================================================================ reusable tikatika heading tools
# (5-07, 5-13, 5-19 … call them with their own value function)
def tikatika_head(tika1, tika2):
    """«<bộ ba về …> với <bộ ba về …>» (Kusalattika-vedanāttikaṃ «Bộ ba về thiện với bộ ba về cảm giác»; zeroshot 5-07
    TIKATIKA_HEAD): the two triplet headings in Pāli order; «với» is frame when the two names are separate keywords
    (the usual split at the heading hyphen); a fused keyword takes the whole phrase."""
    return tika1 + " với " + tika2


def tikatika_fused_value(kw, text, pali, value):
    """<triplet>ttika<triplet>ttikaṃ as ONE keyword («Kusalattikasanidassanattikaṃ niṭṭhitaṃ» «Bộ ba về thiện với bộ
    ba về những gì thấy được và có tính va chạm đã hoàn tất», ^7-55-85) = tikatika_head(heading 1, heading 2), each
    through map_4-15_vi.tika_head_value (short names take the full heading), where the segment has it."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+?ttika)(.+ttik(?:aṃ|e|assa|a))$", k)
    if not m:
        return None
    a = M415.tika_head_value(m.group(1), text, pali, value)
    b = M415.tika_head_value(m.group(2), text, pali, value)
    if a and b:
        v = tikatika_head(a, b)
        return v if present(v, text) else None
    return None


def tikatika_rules(kw, text, pali, value):
    """Tikatika headings (set here). None = no rule."""
    return tikatika_fused_value(kw, text, pali, value)


def value501(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → tikatika_rules → T501 → map_4-21_vi.value421."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T501)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = tikatika_rules(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value501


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
