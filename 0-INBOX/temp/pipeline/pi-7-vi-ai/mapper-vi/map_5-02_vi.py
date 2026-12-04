"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-02-anuloma-dukaduka (Dhammānulome dukadukapaṭṭhānaṃ:
pair with pair, anuloma; the first dukaduka chapter).

usage: python -I -X utf8 -B map_5-02_vi.py                   (writes 5-02-anuloma-dukaduka.mapped.md, verifies)
       python -I -X utf8 -B map_5-02_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-02_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-02_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value502(kw, kws, text, pali)
= your table → dukaduka_rules → T502 → map_5-01_vi.value501 (whole chain 5-01 … 1-01).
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


M501 = _load("map_501", "map_5-01_vi.py")
M421 = M501.M421
M415 = M501.M415
M402 = M501.M402
M301 = M501.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-02-anuloma-dukaduka"
PREV = M501.value501

T502 = {}


# ============================================================================ reusable dukaduka heading tools
# (5-08, 5-14, 5-20 … call them with their own value function)
def dukaduka_head(duka1, duka2):
    """«<bộ đôi / nhóm về …> với <bộ đôi / nhóm về …>» (Hetuduka-sahetukadukaṃ «Bộ đôi về gốc rễ với bộ đôi về những gì
    có gốc rễ»; zeroshot 5-08 DUKADUKA_HEAD): Pāli order; «với» frame when the two names are separate keywords."""
    return duka1 + " với " + duka2


def dukaduka_fused_value(kw, text, pali, value):
    """<pair>duka<pair>dukaṃ / <pair>duka<name>gocchakaṃ as ONE keyword («Hetudukaāsavagocchakaṃ niṭṭhitaṃ») = the whole
    phrase, each half the chain's heading (map_4-02_vi.duka_frag_value; gocchaka through the chain), where present."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+?duka)(.+(?:duk|gocchak)(?:aṃ|e|assa|a|āni))$", k)
    if not m:
        return None
    a = M402.duka_frag_value(m.group(1), text, pali, value)
    t = m.group(2)
    t = t if t.endswith(("aṃ", "āni")) else re.sub(r"(e|assa|a)$", "aṃ", t)
    b = value(t, [t], text, pali)
    if a and b and b.startswith(("bộ đôi", "nhóm", "các bộ đôi", "các nhóm")) and present(b, text):
        v = dukaduka_head(a, b)
        return v if present(v, text) else None
    return None


def gocchaka_frag_value(kw, text, pali, value):
    """<Name>gocchaka cut at the hyphen of a heading («Āsavagocchaka-hetudukaṃ» «Nhóm về ô nhiễm với bộ đôi về gốc rễ»)
    = the chain's <name>gocchakaṃ heading («nhóm về ô nhiễm», «nhóm về sự bám víu», «nhóm về phiền não»)."""
    k = kw[:1].lower() + kw[1:]
    if not k.endswith("gocchaka") or len(k) <= 8:
        return None
    v = value(k + "ṃ", [k + "ṃ"], text, pali)
    if v and v.startswith("nhóm") and present(v, text):
        return v
    return None


def adi_frag_value(kw, text, pali, value):
    """<Name>ādiduka / <Name>ādittika cut at a heading hyphen («Saññojanādiduka-hetudukaṃ» «Các bộ đôi về xiềng xích và
    các mục khác với …») = the chain's <name>ādidukāni / -ādittikāni value (frame «Các» dropped, as 4-17
    saññojanādidukāni «bộ đôi về xiềng xích và các mục khác»)."""
    k = kw[:1].lower() + kw[1:]
    if not k.endswith(("ādiduka", "ādittika", "ādigocchaka")):
        return None
    f = k[:-1] + "āni"
    v = value(f, [f], text, pali)
    if v and v.startswith(("bộ đôi", "bộ ba", "nhóm")) and present(v, text):
        return v
    return None


def kenaci_first_value(kw, text, pali):
    """viññeyy- where the keyword line has it once but the Pāli has both «Kenaci viññeyyaṃ» and «nakenaci viññeyyaṃ»
    (^7-56-78): the first Pāli occurrence decides (first-rendering rule); after a bare Kenaci = «có thể được … nhận
    biết», after nakenaci = map_4-16_vi.nakenaci_value. None where the first occurrence has no kenaci before it."""
    k = lc(kw).lower()
    if not k.startswith("viññeyy") or not pali:
        return None
    m = re.search(r"(?<!\w)(\w*)\s+" + re.escape(kw) + r"(?!\w)", pali)
    if not m or m.group(1).lower() != "kenaci":
        return None
    return pick(text, "có thể được … nhận biết")


def dukaduka_rules(kw, text, pali, value):
    """Dukaduka headings (set here) and the first-occurrence kenaci rule. None = no rule."""
    for v in (dukaduka_fused_value(kw, text, pali, value),
              gocchaka_frag_value(kw, text, pali, value),
              adi_frag_value(kw, text, pali, value),
              kenaci_first_value(kw, text, pali)):
        if v is not None:
            return v
    return None


def value502(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → dukaduka_rules → T502 → map_5-01_vi.value501."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T502)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = dukaduka_rules(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value502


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
