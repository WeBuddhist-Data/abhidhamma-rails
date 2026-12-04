"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-15-paccaniyanuloma-tika (Dhammapaccanīyānulome
tikapaṭṭhānaṃ: negated triplet basis, positive triplet outcome; first chapter of the Paccanīyānuloma).

usage: python -I -X utf8 -B map_5-15_vi.py                   (writes 5-15-paccaniyanuloma-tika.mapped.md, verifies)
       python -I -X utf8 -B map_5-15_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-15_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-15_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value515(kw, kws, text, pali)
= your table → T515 → map_5-14_vi.value514 (whole chain 5-14 … 1-01), with the paccanīyānuloma slot mode
(M514.M510.SLOT_MODE = PACCANIYANULOMA_POS: a na- / no- word in the positive arising / dative slot takes the
pair's own member «không phải là …», in the negated basis / subject slot «không phải loại …»).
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


M514 = _load("map_514", "map_5-14_vi.py")
# the paccanīyānuloma slots (binding, coordinator rules): negated basis / subject, positive arising / dative
M514.M510.SLOT_MODE = M514.M510.PACCANIYANULOMA_POS
M513 = M514.M513
M510 = M514.M510
M503 = M514.M503
M502 = M514.M502
M415 = M514.M415
M301 = M514.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-15-paccaniyanuloma-tika"
PREV = M514.value514

T515 = {
    # count numerals not yet in the chain (^7-69-6 «Hetuyā chabbīsati», ^7-69-9 «avigate dvāvīsa»)
    "chabbīsati": "hai mươi sáu",
    "dvāvīsa": "hai mươi hai",
}


def value515(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → T515 → map_5-14_vi.value514."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T515)
    if table:
        t.update(table)
    return PREV(kw, kws, text, pali, t)


OVERRIDES = {}

ALLOWED = {}

VALUE = value515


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
