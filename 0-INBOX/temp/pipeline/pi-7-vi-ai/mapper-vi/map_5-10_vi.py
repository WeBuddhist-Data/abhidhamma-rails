"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-10-anulomapaccaniya-duka (Dhammānulomapaccanīye
dukapaṭṭhānaṃ: positive pair basis, negated pair outcome).

usage: python -I -X utf8 -B map_5-10_vi.py                   (writes 5-10-anulomapaccaniya-duka.mapped.md, verifies)
       python -I -X utf8 -B map_5-10_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-10_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-10_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value510(kw, kws, text, pali)
= your table → T510 → map_5-09_vi.value509 (whole chain 5-09 … 1-01).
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


M509 = _load("map_509", "map_5-09_vi.py")
M508 = M509.M508
M505 = M509.M505
M504 = M509.M504
M503 = M509.M503
M502 = M509.M502
M501 = M509.M501
M415 = M509.M415
M402 = M509.M402
M301 = M509.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-10-anulomapaccaniya-duka"
PREV = M509.value509

T510 = {
    # ^7-64-53 «nanaaraṇo» (na + naaraṇa, as written; zeroshot: perhaps a dittography for naaraṇo)
    "nanaaraṇo": "không phải loại không phải loại không có xung đột",
}


# ============================================================================ reusable slot tools (mixed divisions)
# In the anulomapaccanīya (5-09 … 5-14) the basis (accusative before «dhammaṃ paṭicca / paccayā») and the pañhā subject
# are POSITIVE categories, the arising word and the pañhā dative NEGATED; in the paccanīyānuloma (5-15 … 5-20) the
# other way round. A na- / no- keyword in a positive slot is the pair's own member b (nahetuñca «không phải là gốc
# rễ», Noāsavaṃ «không phải là ô nhiễm»), not «không phải loại …» (map_5-03_vi.neg_value fires on -ñca / presence).
ANULOMAPACCANIYA_POS = ("basis", "subject")
PACCANIYANULOMA_POS = ("arising", "dative")
# the positive slots value510 uses; a paccanīyānuloma chapter (5-15 … 5-20) sets it on ITS loaded copy of this module:
# M510.SLOT_MODE = M510.PACCANIYANULOMA_POS (each chapter loads its own module instances through importlib)
SLOT_MODE = ANULOMAPACCANIYA_POS
_VERBS = ("paṭicca", "paccayā", "sahajāto", "sahajātā", "nissāya", "saṃsaṭṭho", "saṃsaṭṭhā", "sampayutto",
          "sampayuttā")
_STOPS = (". ", "– ", "…", "(", ")", "\n", "; ")


def pali_slot(kw, pali):
    """The slot of the keyword's FIRST Pāli occurrence: «basis» (the next dhamma word is dhammaṃ: «Hetuñca nahetuñca
    dhammaṃ paṭicca»), «arising» (dhammo / dhammā after paṭicca / paccayā / a vāra verb in the same sentence), «subject»
    (dhammo / dhammā with no such verb before it: the pañhā subject), «dative» (dhammassa / dhammānaṃ). A keyword with
    dhamma fused in («navipākadhammadhammo») uses its own ending. None = no dhamma word in the sentence."""
    if not pali:
        return None
    m = re.search(r"(?<![\w-])" + re.escape(kw) + r"(?![\w])", pali)
    if not m:
        return None
    start = max([pali.rfind(s, 0, m.start()) + len(s) for s in _STOPS if pali.rfind(s, 0, m.start()) >= 0] + [0])
    ends = [pali.find(s, m.end()) for s in _STOPS if pali.find(s, m.end()) >= 0]
    end = min(ends) if ends else len(pali)
    k = lc(kw).lower()
    fused = None
    if not k.startswith("dhamm"):
        fused = re.search(r"dhamm(aṃ|añca|o|ā|assa|ānaṃ)$", k)
    if fused:
        form = "dhamm" + fused.group(1)
    else:
        d = re.search(r"(?<!\w)(dhamm\w*)", pali[m.end():end])
        if not d:
            return None
        form = d.group(1).lower()
    if form.startswith(("dhammaṃ", "dhammañca")):
        return "basis"
    if form.startswith(("dhammassa", "dhammānaṃ")):
        return "dative"
    if form.startswith(("dhammo", "dhammā")):
        before = pali[start:m.start()].split()
        return "arising" if any(w.strip(",").lower() in _VERBS for w in before) else "subject"
    return None


def slot_value(kw, kws, text, pali, pos_value, pos_slots):
    """A na- / no- keyword whose first Pāli occurrence stands in a positive slot (pos_slots) = the positive member value
    (pos_value: the chain WITHOUT the 5-03 negation, i.e. map_5-02_vi.value502), where the segment has it. None = no
    rule (negated slots keep the chain's «không phải loại …»)."""
    k = lc(kw).lower()
    if not k.startswith(("na", "no")) or len(k) < 4:
        return None
    if pali_slot(kw, pali) not in pos_slots:
        return None
    v = pos_value(kw, kws, text, pali)
    if v and v != NDE and "???" not in v and not v.startswith("không phải loại") and present(v, text):
        return v
    return None


# ============================================================================ reusable note tools (5-10 … 5-20)
# «(Saṅkhataṃ sappaccayasadisaṃ.)» «(Phần về những gì do điều kiện tạo thành giống như phần về những gì có điều kiện.)»,
# «(Akusalaṃ kusalasadisaṃ.)» «(Thuật ngữ bất thiện giống như thuật ngữ thiện.)», «(Sahetukasadisaṃ.)» «(Giống như phần
# về những gì có gốc rễ.)»: the supplied nominaliser is kept as the text writes it (3-02 member_ref_value «phần về những
# gì <member>», 4-13 term_ref_value «thuật ngữ <member>»).
REF_PREFIXES = ("phần về những gì ", "thuật ngữ ")
_HEAD_STEMS = ("duk", "ttik", "tik", "gocchak", "vār", "paccay", "pad", "mūl")
_NOT_MEMBER = ("trường hợp", "điều kiện", "phần", "chiều", "mục", "bộ ", "thuật ngữ", "bằng ", "nhóm", "chuỗi",
               "giống")   # as map_4-13_vi._NOT_MEMBER; the condition ablatives by _COND_ABL, so that the members «do tâm
#                          sinh ra», «(không) do điều kiện tạo thành» pass
_COND_ABL = re.compile(r"(không )?do điều kiện (?!tạo thành)")


def _member(stem_or_kw, text, pali, value):
    """The chain's member value for a stem in its case forms (-aṃ / -o / -a / the word itself)."""
    forms = [stem_or_kw]
    s = stem_or_kw
    if s.endswith("a"):
        forms += [s + "ṃ", s[:-1] + "o"]
    elif s.endswith(("ī", "i")):
        forms += [s[:-1] + "iṃ", s[:-1] + "ī"]
    for f in forms:
        v = value(f, [f], text, pali)
        if v and v != NDE and "???" not in v and not v.startswith(_NOT_MEMBER) and not _COND_ABL.match(v):
            yield v


def ref_note_value(kw, kws, text, pali, value):
    """In a «(X Ysadisaṃ)» note: <Y>sadisaṃ / -sadiso = «giống như <prefix><Y member>», the subject X = «<prefix><X
    member>» (prefix «phần về những gì » or «thuật ngữ », as the segment writes it). Headings (-duka-, -ttika-, -vāra-,
    -paccaya- …) stay with the chain's sadisa rules. None = no such note."""
    if not pali:
        return None
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+?)sadis(?:aṃ|o|ā)$", k)
    if m:
        stem = m.group(1)
        if stem.endswith(_HEAD_STEMS) or any(h in stem for h in ("duka", "ttika", "gocchaka", "vāra")):
            return None
        for mem in _member(stem, text, pali, value):
            for p in REF_PREFIXES:
                if present("giống như " + p + mem, text):
                    return "giống như " + p + mem
        return None
    n = re.search(r"(?<![\w-])" + re.escape(kw) + r"\s+(\w+sadis(?:aṃ|o|ā))(?!\w)", pali)
    if not n or n.group(1)[:-len("sadisaṃ")].endswith(_HEAD_STEMS):
        return None
    for mem in _member(kw, text, pali, value):
        for p in REF_PREFIXES:
            if present(p + mem + " giống như", text):
                return p + mem
    return None


def value510(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → slot_value (SLOT_MODE: anulomapaccanīya slots) → ref_note_value → T510 →
    map_5-09_vi.value509."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(M509.T509)
    t.update(T510)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)

    def pos(k, ks, tx, pi):
        return M502.value502(k, ks, tx, pi, t)
    for v in (slot_value(kw, kws, text, pali, pos, SLOT_MODE),
              ref_note_value(kw, kws, text, pali, pos)):
        if v is not None:
            return v
    return chain(kw, kws, text, pali)


OVERRIDES = {}

ALLOWED = {}

VALUE = value510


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
