"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 3-06-oghayogagocchaka (the ogha and yoga gocchakas, one line
each, referred to the āsava gocchaka).

usage: python -I -X utf8 -B map_3-06_vi.py                   (writes 3-06-oghayogagocchaka.mapped.md, verifies)
       python -I -X utf8 -B map_3-06_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_3-06_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value306(kw, kws, text, pali)
= your table → gocchaka rules with the ogha / yoga tables → T306 → map_3-05_vi.value305 (→ 3-04 … 1-01).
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


M305 = _load("map_305", "map_3-05_vi.py")
M303 = M305.M303
M301 = M303.M301
pick, lc = M.pick, M.lc

PART = "3-06-oghayogagocchaka"

# ============================================================================ ogha / yoga (pi-1 ^1-M2-32 … 43)
OGHA, YOGA = "dòng lũ", "ách"
_O = M303.gocchaka_tables("ogh", OGHA, "oghaniy", "là đối tượng của dòng lũ", "anoghaniy",
                          "không phải là đối tượng của dòng lũ")
_Y = M303.gocchaka_tables("yog", YOGA, "yoganiy", "là đối tượng của ách", "ayoganiy", "không phải là đối tượng của ách")
PAIR306, STEMS306, DUKA306, GOCCHAKA306, MULAKA306 = ({**a, **b} for a, b in zip(_O, _Y))
GOCCHAKA306["oghayoga"] = "nhóm về " + OGHA + " và " + YOGA     # «Nhóm về dòng lũ và ách» (zeroshot notes-3-06)
SADISA306 = {"oghagocchaka": "nhóm về " + OGHA, "yogagocchaka": "nhóm về " + YOGA}

T306 = {
    "ninnānākaraṇā": "không có sự khác biệt",    # as ninnānākaraṇaṃ (2-17 ninnānākaraṇā)
    "dvepi": "cả hai",                           # «cả hai nhóm» (3-04)
}

OVERRIDES = {}

ALLOWED = {}


def value306(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → gocchaka rules (ogha / yoga tables) → T306 → map_3-05_vi.value305."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = M303.gocchaka_rules(kw, text, pali, PAIR306, STEMS306, DUKA306, GOCCHAKA306, MULAKA306, SADISA306)
    if v is not None:
        return v
    t = dict(T306)
    if table:
        t.update(table)
    return M305.value305(kw, kws, text, pali, t)


VALUE = value306


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


if __name__ == "__main__":
    if M301.main(sys.argv[1:], PART, resolver()):
        build()
