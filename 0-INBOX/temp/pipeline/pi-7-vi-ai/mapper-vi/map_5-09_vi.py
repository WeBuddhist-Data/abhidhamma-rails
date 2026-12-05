"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-09-anulomapaccaniya-tika (Dhammānulomapaccanīye
tikapaṭṭhānaṃ: positive triplet basis, negated triplet outcome; first anulomapaccanīya chapter).

usage: python -I -X utf8 -B map_5-09_vi.py                   (writes 5-09-anulomapaccaniya-tika.mapped.md, verifies)
       python -I -X utf8 -B map_5-09_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-09_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-09_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value509(kw, kws, text, pali)
= your table → T509 → map_5-08_vi.value508 (whole chain 5-08 … 1-01).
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


M508 = _load("map_508", "map_5-08_vi.py")
M507 = M508.M507
M506 = M508.M506
M505 = M508.M505
M504 = M508.M504
M503 = M508.M503
M502 = M508.M502
M501 = M508.M501
M415 = M508.M415
M402 = M508.M402
M301 = M508.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-09-anulomapaccaniya-tika"
PREV = M508.value508

T509 = {
    # numerals the chain lacks (zeroshot 5-09 numbers)
    "chabbīsa": "hai mươi sáu",
    "ekūnavīsa": "mười chín",
    # «(Cittasamuṭṭhānarūpameva ettha vattati, …)» «(Ở đây chỉ có vật chất do tâm sinh ra được áp dụng, …)»: the fused
    # keyword holds -eva «chỉ có» (as 5-05 Ekapañhameva «chỉ có một câu hỏi»)
    "cittasamuṭṭhānarūpameva": "chỉ có vật chất do tâm sinh ra",
}


def value509(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → T509 → map_5-08_vi.value508."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T509)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value509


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
