"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 3-08-paramasagocchaka (the parāmāsa gocchaka).

usage: python -I -X utf8 -B map_3-08_vi.py                   (writes 3-08-paramasagocchaka.mapped.md, verifies)
       python -I -X utf8 -B map_3-08_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_3-08_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_3-08_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value308(kw, kws, text, pali)
= your table → gocchaka rules with the 3-08 tables → context308 → T308 → map_3-07_vi.value307 (→ 3-06 … 1-01).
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


M307 = _load("map_307", "map_3-07_vi.py")
M303 = M307.M303
M301 = M303.M301
M101 = M303.M101
pick, lc = M.pick, M.lc

PART = "3-08-paramasagocchaka"

# ============================================================================ the parāmāsa gocchaka (pi-1 ^1-M2-50 … 54)
# the object pair has no «là»: parāmaṭṭha «bị sự hiểu sai lệch nắm giữ» (pi-1; zeroshot notes-3-08)
PAR = "sự hiểu sai lệch"
PAIR308, STEMS308, DUKA308, GOCCHAKA308, MULAKA308 = M303.gocchaka_tables(
    "parāmās", PAR, "parāmaṭṭh", "bị sự hiểu sai lệch nắm giữ", "aparāmaṭṭh", "không bị sự hiểu sai lệch nắm giữ")
SADISA308 = {"parāmāsagocchaka": "nhóm về " + PAR, "parāmāsa": "bộ đôi về " + PAR, "parāmāsaduka": "bộ đôi về " + PAR}

T308 = {
    "itare": "còn lại", "itarepi": "còn lại",   # «cả hai cách đếm còn lại» (as avasesā «còn lại»; «cả» / «cũng» frame)
}

OVERRIDES = {}

ALLOWED = {}


def context308(kw, text, pali=None):
    return None


def value308(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → gocchaka rules (3-08 tables) → context308 → T308 → map_3-07_vi.value307."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = M303.gocchaka_rules(kw, text, pali, PAIR308, STEMS308, DUKA308, GOCCHAKA308, MULAKA308, SADISA308)
    if v is not None:
        return v
    v = context308(kw, text, pali)
    if v is not None:
        return v
    t = dict(T308)
    if table:
        t.update(table)
    return M307.value307(kw, kws, text, pali, t)


VALUE = value308


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


if __name__ == "__main__":
    if M301.main(sys.argv[1:], PART, resolver()):
        build()
