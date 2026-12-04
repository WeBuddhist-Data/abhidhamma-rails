"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-04-paccaniya-duka (Dhammapaccanīye dukapaṭṭhānaṃ: the
negated pairs).

usage: python -I -X utf8 -B map_5-04_vi.py                   (writes 5-04-paccaniya-duka.mapped.md, verifies)
       python -I -X utf8 -B map_5-04_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-04_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-04_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value504(kw, kws, text, pali)
= your table → T504 → map_5-03_vi.value503 (whole chain 5-03 … 1-01).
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


M503 = _load("map_503", "map_5-03_vi.py")
M502 = M503.M502
M501 = M503.M501
M415 = M503.M415
M402 = M503.M402
M301 = M503.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-04-paccaniya-duka"
PREV = M503.value503

T504 = {
    # «cittaṃ paṭicca cittasampayuttakā khandhā» «các khối gắn liền với tâm tùy thuộc vào tâm» (^7-58-56)
    "cittasampayuttakā": "gắn liền với tâm",
    # «(Paccanīyadukamattāni na vattabbaṃ dhammaṃ pūretuṃ nava nava pañhāni karotu.)» «(Chỉ các bộ đôi theo chiều nghịch:
    # để làm đầy đủ hiện tượng không nên nói đến, hãy lập mỗi phần chín câu hỏi.)» (-mattāni «chỉ»; the inner «các»
    # kept, inside the value)
    "paccanīyadukamattāni": "chỉ các bộ đôi theo chiều nghịch",
    "pañhāni": "câu hỏi",
}


def value504(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → T504 → map_5-03_vi.value503."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T504)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value504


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
