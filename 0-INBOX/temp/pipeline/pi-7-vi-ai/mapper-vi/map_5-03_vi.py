"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-03-paccaniya-tika (Dhammapaccanīye tikapaṭṭhānaṃ: the
negated triplets; SETTER of the negated categories «hiện tượng không phải loại <X>» for 5-04 … 5-08 and later).

usage: python -I -X utf8 -B map_5-03_vi.py                   (writes 5-03-paccaniya-tika.mapped.md, verifies)
       python -I -X utf8 -B map_5-03_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-03_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-03_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value503(kw, kws, text, pali)
= your table → neg_rules → T503 → map_5-02_vi.value502 (whole chain 5-02 … 1-01).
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


M502 = _load("map_502", "map_5-02_vi.py")
M501 = M502.M501
M421 = M501.M421
M415 = M501.M415
M402 = M501.M402
M301 = M501.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-03-paccaniya-tika"
PREV = M502.value502

T503 = {}

M101 = M402.M101
S = M101.S
NEG = "không phải loại "

# split members (the keyword carries one word of a longer member: «nasukhāya vedanāya sampayutto» «không phải loại gắn
# liền với cảm giác dễ chịu», «nadassanena pahātabbo» «không phải loại cần dứt bỏ bằng sự thấy chân lý»): the negation
# keyword = «không phải loại … <its own word>» (as the chain's nevadassanena «không … sự thấy chân lý»)
SPLIT_STEMS = ("sukhāya", "dukkhāya", "adukkhamasukhāya", "dassanena", "bhāvanāya", "nevadassanena")


# ============================================================================ reusable negated-category tools
# (5-04 … 5-08, 5-09 … 5-20 call them with their own value function)
def neg_noun(member):
    """«không phải loại <member>» (zeroshot 5-03 NEG; conventions «Negated categories (5-03)»): <member> = the positive
    member's chain value (pi-1 matrix wording, a leading «là» dropped, as the chain values already are); a member that
    is itself negative keeps its own negation (naabyākata «không phải loại không xác định về mặt đạo đức», nanahetu
    «không phải loại không phải là gốc rễ»)."""
    return NEG + member


def _first(text, cands):
    """The candidate (no « … » inside) that stands first in the segment (first-rendering rule)."""
    return M101.first_of(text, [(c, c) for c in cands])


def split_na(kw, pali):
    """True where the keyword's first Pāli occurrence stands right after a separate «na» («Naahetukañceva na nahetuñca
    dhammaṃ», ^7-58-11): that na (no keyword) carries «không phải loại», the keyword keeps its own member value (as the
    1-01 split count locative «na pacchājāte»: «không do» belongs to na)."""
    if not pali:
        return False
    m = re.search(r"(?<![\w-])(\S+)\s+" + re.escape(kw) + r"(?!\w)", pali)
    first = re.search(r"(?<![\w-])" + re.escape(kw) + r"(?!\w)", pali)
    return bool(m and first and m.end() - len(kw) == first.start() and m.group(1).lower() == "na")


def neg_value(kw, text, pali, value):
    """na<X> / no<X> (any case form, -ñca / -ñceva) = neg_noun(<X>'s chain value) where the segment has it («Naajjhattā-
    rammaṇaṃ dhammaṃ» «hiện tượng không phải loại có đối tượng ở nơi bản thân»); a split member (SPLIT_STEMS) =
    «không phải loại … <word>». A na-word that is also a condition (navipāka, nakamma …) takes this value only where the
    Pāli uses it as a category (followed by a dhamma word, or with -ñca / -ñceva). None = no negated category here."""
    k = lc(kw).lower()
    if not k.startswith(("na", "no")) or len(k) < 4 or not present(NEG.strip(), text):
        return None
    rest = k[2:]
    if split_na(kw, pali):
        return None
    if S.condition_candidates(k) is not None and pali:
        m = re.search(r"(?<!\w)" + re.escape(kw) + r"(?!\w)\s*(\S*)", pali)
        nxt = m.group(1).lower() if m else ""
        if not (nxt.startswith(("dhamm", "khandh")) or nxt in ("ceva", "ca", "ekaṃ")
                or k.endswith(("ñca", "ñceva"))):
            return None
    cands = []
    if rest in SPLIT_STEMS or rest.startswith("nevadassanena"):
        pos = value(rest, [rest], text, pali)
        if pos and "???" not in pos:
            pos = pos.split(GAP)[-1] if GAP in pos and rest != "nevadassanena" else pos
            cands.append(NEG.strip() + GAP + pos if GAP not in pos else NEG + pos)
    else:
        forms = [rest]                     # a bare stem resolves as a condition («hetu» «điều kiện gốc rễ»): try the
        if rest.endswith(("a", "i", "u")):  # accusative / nominative member forms too (nahetu ceva → hetuṃ «gốc rễ»)
            forms.append(rest + "ṃ")
        elif rest.endswith("o"):
            forms.append(rest[:-1] + "aṃ")
        elif rest.endswith(("ū", "ī")):
            forms.append(rest[:-1] + {"ū": "u", "ī": "i"}[rest[-1]] + "ṃ")
        for f in forms:
            pos = value(f, [f], text, pali)
            if pos and pos != NDE and "???" not in pos and not pos.startswith(("trường hợp", "phần không", "bằng ",
                                                                                "do điều kiện", "điều kiện")):
                cands.append(neg_noun(pos))
    for c in cands:
        if present(c, text):
            return c
    return None


def first_rendering_value(kw, text, pali):
    """pahātabbahetuk- by the first rendering in the segment («có gốc rễ cần dứt bỏ» / «có gốc rễ nào cần dứt bỏ»):
    in the paccanīya the Pāli «nadassanena pahātabbahetukaṃ» is the negated positive member, so the 2-04 / 4-01
    «nabhāvanāya / nadassanena → nào» rule does not apply (^7-57-18 «không phải loại có gốc rễ cần dứt bỏ …»)."""
    k = lc(kw).lower()
    if not k.startswith("pahātabbahetuk"):
        return None
    return _first(text, ["có gốc rễ cần dứt bỏ", "có gốc rễ nào cần dứt bỏ"])


def neg_rules(kw, text, pali, value):
    """The negated-category rules (set here for 5-04 … 5-20). None = no rule."""
    for v in (neg_value(kw, text, pali, value),
              first_rendering_value(kw, text, pali)):
        if v is not None:
            return v
    return None


def value503(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → neg_rules → T503 → map_5-02_vi.value502."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T503)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = neg_rules(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value503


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
