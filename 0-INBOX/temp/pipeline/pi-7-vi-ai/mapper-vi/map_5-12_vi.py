"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-12-anulomapaccaniya-tikaduka (Dhammānulomapaccanīye
tikadukapaṭṭhānaṃ: positive triplet-with-pair basis, negated outcome).

usage: python -I -X utf8 -B map_5-12_vi.py                   (writes 5-12-anulomapaccaniya-tikaduka.mapped.md, verifies)
       python -I -X utf8 -B map_5-12_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-12_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-12_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value512(kw, kws, text, pali)
= your table → T512 → map_5-11_vi.value511 (whole chain 5-11 … 1-01).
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


M511 = _load("map_511", "map_5-11_vi.py")
M510 = M511.M510
M509 = M511.M509
M508 = M511.M508
M505 = M511.M505
M504 = M511.M504
M503 = M511.M503
M502 = M511.M502
M501 = M511.M501
M415 = M511.M415
M402 = M511.M402
M301 = M511.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-12-anulomapaccaniya-tikaduka"
PREV = M511.value511

T512 = {
    # «(Ete saṃkhittā, dukattayaṃ cittadukasadisaṃ.)» «(Những phần này đã được tóm lược, …)» (frame «những» kept: the
    # pronoun is the whole phrase, as pi-1 ete «những … này»)
    "ete": "những phần này",
}


# ============================================================================ reusable term tool (5-12 … 5-20)
def term_value(kw, kws, text, pali, value):
    """A category keyword whose first Pāli occurrence stands in a note or count sentence with no dhamma word
    («(Akusalaṃ tīṇi kātabbaṃ, abyākataṃ tīṇi kātabbaṃ.)» «(Với thuật ngữ bất thiện, …; với thuật ngữ không xác định
    về mặt đạo đức, …)»; «Cittavippayutte tīṇi.» «Trong thuật ngữ không gắn liền với tâm có ba trường hợp.») =
    **«thuật ngữ <member>»** where the segment writes it (4-13 term_ref_value: the supplied «thuật ngữ» kept; «với» /
    «trong» / «ở» frame). The instrumental -ena («Với hiện tượng bất thiện, …»: «hiện tượng» supplied = frame, 1-01)
    and -āni plurals keep the chain's adjective. None = no rule."""
    k = kw[:1].lower() + kw[1:]
    if not pali or k.endswith(("ena", "āni")) or M510.pali_slot(kw, pali) is not None:
        return None
    if not re.search(r"(?<![\w-])" + re.escape(kw) + r"(?!\w)", pali):
        return None
    for mem in M510._member(kw, text, pali, value):
        if present("thuật ngữ " + mem, text):
            return "thuật ngữ " + mem
    return None


def value512(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → term_value → T512 → map_5-11_vi.value511."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T512)
    if table:
        t.update(table)

    def pos(k, ks, tx, pi):
        return M502.value502(k, ks, tx, pi, t)
    v = term_value(kw, kws, text, pali, pos)
    if v is not None:
        return v
    return PREV(kw, kws, text, pali, t)


OVERRIDES = {}

ALLOWED = {}

VALUE = value512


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
