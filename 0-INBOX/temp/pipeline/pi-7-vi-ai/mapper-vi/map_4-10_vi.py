"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-10-dukatika-sarammanaduka (the mahantara pairs with the
Kusalattika; the zero-shot setter of the Dukatika combined categories).

usage: python -I -X utf8 -B map_4-10_vi.py                   (writes 4-10-dukatika-sarammanaduka.mapped.md, verifies)
       python -I -X utf8 -B map_4-10_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-10_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-10_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value410(kw, kws, text, pali)
= your table → map_4-02_vi.combined_rules (PADA410) → T410 → map_4-09_vi.value409 (whole chain 4-09 … 1-01).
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


M409 = _load("map_409", "map_4-09_vi.py")
M402 = M409.M402
M301 = M402.M301
M101 = M402.M101
pick, lc, present, NDE = M.pick, M.lc, M.present, M.NDE

PART = "4-10-dukatika-sarammanaduka"
PREV = M409.value409

PADA410 = {}

T410 = {
    # «(ādimhi tīṇi, sahajātādhipati, majjhimesu tīsu …)» «(ở đầu có ba, chủ đạo theo sự cùng sinh, ở ba trường hợp
    # giữa …)»: the locative keeps «ở», as majjhe «ở giữa»
    "ādimhi": "ở đầu",
}


# ============================================================================ reusable (4-11 …, 5-xx): references to a
# pair by its name inside a note
def duka_pada_sadisa_value(kw, text, pali, value):
    """<pair>duka<triplet member>sadisaṃ / -ā (one keyword: «Cittadukakusalasadisaṃ» «Giống như thuật ngữ thiện của bộ
    đôi về tâm») = «giống như thuật ngữ <member> của <pair heading>» (zeroshot 4-10 XdukaTsadisaṃ); the pair heading
    from duka_frag_value, the member from the chain's case forms. value: the chapter's value function."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+?duka)(.+?)sadis(?:aṃ|ā|o)$", k)
    if not m or not m.group(2):
        return None
    head = M402.duka_frag_value(m.group(1), text, pali, value)
    if not head:
        return None
    for f in M402._member_forms(m.group(2)):
        mem = value(f, [f], text, pali)
        if mem and mem != NDE and "???" not in mem:
            v = "giống như thuật ngữ " + mem + " của " + head
            if present(v, text):
                return v
    return None


def duka_mula_value(kw, text, pali, value):
    """<pair>dukamūlā / -mūlakā / -mūlaṃ (gamanā named by the pair they start from: «Yathā cetasikadukamūlā tīṇi gamanā»
    «Như ba hướng đi khởi đầu từ bộ đôi về yếu tố đồng hành với tâm») = «khởi đầu từ <pair heading>» («khởi đầu bằng»
    where the text has it, as the -mūlakā series)."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+?duka)mūl(?:akā|akaṃ|aṃ|ā)$", k)
    if not m:
        return None
    head = M402.duka_frag_value(m.group(1), text, pali, value)
    if not head:
        return None
    return pick(text, "khởi đầu từ " + head, "khởi đầu bằng " + head)


def note_ref_rules(kw, text, pali, value):
    """The 4-10 note references, for later chapters to call with their value function."""
    for v in (duka_pada_sadisa_value(kw, text, pali, value), duka_mula_value(kw, text, pali, value)):
        if v is not None:
            return v
    return None


OVERRIDES = {}

ALLOWED = {}


def value410(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → combined_rules (PADA410) → note_ref_rules → T410 → map_4-09_vi.value409."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T410)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = M402.combined_rules(kw, text, pali, chain, PADA410)
    if v is not None:
        return v
    v = note_ref_rules(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


VALUE = value410


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


def newpairs(lo=0, hi=10 ** 6):
    """keyword=value pairs of this chapter not found in any earlier pi-7 mapped file (read-only audit)."""
    seen = set()
    for f in HERE.glob("*.mapped.md"):
        if f.name.startswith(PART):
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            if "] " in line:
                seen.update(line.split("] ", 1)[1].split(", "))
    res = resolver()
    out = {}
    for i, (bid, kws) in enumerate(M.read_keywords(PART)):
        if not lo <= i < hi:
            continue
        for kw in kws:
            p = f"{kw}={res(bid, kw, kws)}"
            if p not in seen:
                out.setdefault(p, []).append(bid)
    for p, b in sorted(out.items()):
        print(p, len(b), b[:3])
    print("new pairs", len(out))


if __name__ == "__main__":
    if sys.argv[1:2] == ["newpairs"]:
        newpairs(*(int(x) for x in sys.argv[2:4]))
    elif M301.main(sys.argv[1:], PART, resolver()):
        build()
