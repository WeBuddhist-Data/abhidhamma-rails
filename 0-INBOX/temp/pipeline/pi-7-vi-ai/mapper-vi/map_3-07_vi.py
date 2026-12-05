"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 3-07-nivaranagocchaka (the nīvaraṇa gocchaka).

usage: python -I -X utf8 -B map_3-07_vi.py                   (writes 3-07-nivaranagocchaka.mapped.md, verifies)
       python -I -X utf8 -B map_3-07_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_3-07_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_3-07_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value307(kw, kws, text, pali)
= your table → gocchaka rules with the 3-07 tables → context307 → T307 → map_3-06_vi.value306 (→ 3-05 … 1-01).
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


M306 = _load("map_306", "map_3-06_vi.py")
M303 = M306.M303
M301 = M303.M301
M101 = M303.M101
pick, lc = M.pick, M.lc

PART = "3-07-nivaranagocchaka"

# ============================================================================ the nīvaraṇa gocchaka (pi-1 ^1-M2-44 … 49)
NIV = "chướng ngại"
PAIR307, STEMS307, DUKA307, GOCCHAKA307, MULAKA307 = M303.gocchaka_tables(
    "nīvaraṇ", NIV, "nīvaraṇiy", "là đối tượng của chướng ngại", "anīvaraṇiy", "không phải là đối tượng của chướng ngại")
# the hindrances by name (pi-1 ^1-1158 / ^1-1503)
NAMES307 = {"kāmacchandanīvaraṇ": "chướng ngại ý muốn dục lạc", "byāpādanīvaraṇ": "chướng ngại ác ý",
            "thinamiddhanīvaraṇ": "chướng ngại uể oải và đờ đẫn", "thīnamiddhanīvaraṇ": "chướng ngại uể oải và đờ đẫn",
            "uddhaccanīvaraṇ": "chướng ngại xao động", "kukkuccanīvaraṇ": "chướng ngại hối tiếc",
            "vicikicchānīvaraṇ": "chướng ngại hoài nghi", "avijjānīvaraṇ": "chướng ngại vô minh"}
PAIR307.update(M303.names_forms(NAMES307))
SADISA307 = {"nīvaraṇagocchaka": "nhóm về " + NIV, "nīvaraṇa": "bộ đôi về " + NIV, "nīvaraṇaduka": "bộ đôi về " + NIV}

T307 = {
    # the verse ^7-30-51 «Hai lần với ý muốn dục lạc, bốn lần với ác cảm; / Xao động và hoài nghi, cả hai thứ này mỗi
    # thứ một lần»: the instrumental keeps «với» (as 2-17 tividharūpasaṅgahena «với …»)
    "dvikkhattuṃ": "hai lần", "catukkhattuṃ": "bốn lần",
    "kāmacchandena": "với ý muốn dục lạc",
    "ubhopete": "cả hai thứ này",
    "paccavekkhitvā": "sau khi đã quán xét",     # gerund keeps «sau khi»
    "parivattetabbā": "nên được hoán đổi", "parivattetabbaṃ": "nên được hoán đổi",
    # fused heading without hyphen (zeroshot notes-3-07; as 3-02 vipākāhārapaccayā)
    "pacchājātāsevanapaccayā": "điều kiện sinh sau và điều kiện thực hành",
}

OVERRIDES = {}

ALLOWED = {}


def context307(kw, text, pali=None):
    k = kw[:1].lower() + kw[1:]
    if k == "paṭighena":                          # verse «bốn lần với ác cảm» (else T305 «ác cảm»)
        return pick(text, "với ác cảm", "ác cảm")
    if k in ("uddhaccaṃ", "uddhacco"):           # verse «Xao động và hoài nghi» (bare) / elsewhere «sự xao động»
        return pick(text, "sự xao động", "xao động")
    if k == "vicikicchā":
        return pick(text, "sự hoài nghi", "hoài nghi")
    return None


def value307(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → gocchaka rules (3-07 tables) → context307 → T307 → map_3-06_vi.value306."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = M303.gocchaka_rules(kw, text, pali, PAIR307, STEMS307, DUKA307, GOCCHAKA307, MULAKA307, SADISA307)
    if v is not None:
        return v
    v = context307(kw, text, pali)
    if v is not None:
        return v
    t = dict(T307)
    if table:
        t.update(table)
    return M306.value306(kw, kws, text, pali, t)


VALUE = value307


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


if __name__ == "__main__":
    if M301.main(sys.argv[1:], PART, resolver()):
        build()
