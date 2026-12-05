"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-15-tikaduka-hetuduka (every triplet with the hetu pair;
the first tikaduka chapter: sets the tikaduka heading form «<bộ ba về …> với <bộ đôi về …>» for 4-16 … 4-21).

usage: python -I -X utf8 -B map_4-15_vi.py                   (writes 4-15-tikaduka-hetuduka.mapped.md, verifies)
       python -I -X utf8 -B map_4-15_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-15_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-15_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value415(kw, kws, text, pali)
= your table → context415 → tikaduka_rules (tikaduka headings) → map_4-02_vi.combined_rules (PADA415) →
map_4-14_vi.short_tika_value → map_4-10_vi.note_ref_rules → map_4-13_vi.term_ref_value → T415 →
map_4-14_vi.value414 (whole chain 4-14 … 1-01).

Tikaduka categories («hiện tượng vừa <triplet member> vừa <pair member>», the order the segment's Vietnamese has
them = Pāli order): every member keyword keeps its own chain value (the 4-02 combined frame, members reversed).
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


M414 = _load("map_414", "map_4-14_vi.py")
M413 = M414.M413
M410 = M414.M410
M402 = M414.M402
M301 = M402.M301
M101 = M402.M101
M403 = _load("map_403", "map_4-03_vi.py")
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "4-15-tikaduka-hetuduka"
PREV = M414.value414

PADA415 = dict(M403.PADA403)

T415 = {}


# ============================================================================ reusable tikaduka heading tools
# (4-16 … 4-21 and the tikaduka parts of 5-xx call them with their own value function)
# short triplet names (zeroshot coordinator / 5-03: «short triplet names take the full sample headings»): the 4-14
# table plus the Piṭṭhi-style short names of the tikaduka closing lists (4-21 Dassanattika, Dassanahetuttika …)
SHORT_TIKA415 = dict(M414.SHORT_TIKA)
SHORT_TIKA415.update({"dassanattikaṃ": "dassanenapahātabbattikaṃ",
                      "dassanahetuttikaṃ": "dassanenapahātabbahetukattikaṃ",
                      "dassanahetukattikaṃ": "dassanenapahātabbahetukattikaṃ"})


def tikaduka_head(tika_head, duka_head):
    """«<bộ ba về …> với <bộ đôi về …>» (Kusalattika-hetudukaṃ «Bộ ba về thiện với bộ đôi về gốc rễ»; zeroshot 4-15
    X-ttika-hetudukaṃ «Bộ ba về X với bộ đôi về gốc rễ»): the triplet first, as the Pāli; «với» is frame when the
    two names are separate keywords (the usual split at the heading hyphen); a fused keyword takes the whole phrase."""
    return tika_head + " với " + duka_head


def tika_head_value(kw, text, pali, value):
    """A triplet name cut at the hyphen of a tikaduka heading («Kusalattika-», «Dassanattika-») or in any case form
    (-ttikaṃ / -ttike / -ttikassa) = the triplet heading (full name for a short one), where the segment has it."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+ttik)(a|aṃ|e|assa)$", k)
    if not m:
        return None
    base = m.group(1) + "aṃ"
    for cand in (base, SHORT_TIKA415.get(base)):
        if not cand:
            continue
        v = value(cand, [cand], text, pali)
        if v and v.startswith("bộ ba") and present(v, text):
            return v
    return None


def tikaduka_fused_value(kw, text, pali, value):
    """<triplet>ttika<pair>dukaṃ as ONE keyword («saṃkiliṭṭhattikahetudukaṃ», «Sanidassanasappaṭighattikahetudukaṃ»)
    = tikaduka_head(triplet heading, pair heading), where the segment has it."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+?ttika)(.+duk)(?:aṃ|e|assa|a)$", k)
    if not m:
        return None
    a = tika_head_value(m.group(1), text, pali, value)
    b = M402.duka_frag_value(m.group(2) + "a", text, pali, value)
    if a and b:
        v = tikaduka_head(a, b)
        return v if present(v, text) else None
    return None


def tikaduka_rules(kw, text, pali, value):
    """Tikaduka headings (set here for 4-16 … 4-21). None = no rule."""
    for v in (tikaduka_fused_value(kw, text, pali, value),
              tika_head_value(kw, text, pali, value)):
        if v is not None:
            return v
    return None


def context415(kw, text, pali):
    """Segment rules of 4-15 (see notes-map-4-15.md)."""
    return None


OVERRIDES = {}

ALLOWED = {}


def value415(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → context415 → tikaduka_rules → combined_rules (PADA415) → short_tika_value →
    note_ref_rules → term_ref_value → T415 → map_4-14_vi.value414."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = context415(kw, text, pali)
    if v is not None:
        return v
    t = dict(T415)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    for rule in (lambda: tikaduka_rules(kw, text, pali, chain),
                 lambda: M402.combined_rules(kw, text, pali, chain, PADA415),
                 lambda: M414.short_tika_value(kw, text, pali, chain),
                 lambda: M410.note_ref_rules(kw, text, pali, chain),
                 lambda: M413.term_ref_value(kw, text, pali, chain)):
        v = rule()
        if v is not None:
            return v
    return chain(kw, kws, text, pali)


VALUE = value415


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


def newpairs(lo=0, hi=10 ** 6, part=PART, res=None):
    """keyword=value pairs of this chapter not found in any earlier pi-7 mapped file (read-only audit)."""
    seen = set()
    for f in HERE.glob("*.mapped.md"):
        if f.name.startswith(part):
            continue
        for line in f.read_text(encoding="utf-8").splitlines():
            if "] " in line:
                seen.update(line.split("] ", 1)[1].split(", "))
    res = res or resolver()
    out = {}
    for i, (bid, kws) in enumerate(M.read_keywords(part)):
        if not lo <= i < hi:
            continue
        for kw in kws:
            p = f"{kw}={res(bid, kw, kws)}"
            if p not in seen:
                out.setdefault(p, []).append(bid)
    for p, b in sorted(out.items()):
        print(p, len(b), b[:3])
    print("new pairs", len(out))


def selftest():
    """Read-only check of the tikaduka heading tools on the 4-15 Vietnamese («Bộ ba về những gì thấy được và có tính va
    chạm với bộ đôi về gốc rễ đã hoàn tất», ^7-49-243; the fused keyword is not in the keyword file)."""
    vi = M.read_vietnamese(PART)
    for bid, kw in (("7-49-243", "Sanidassanasappaṭighattikahetudukaṃ"), ("7-49-243", "sanidassanattika"),
                    ("7-4-3-1-0", "Kusalattika"), ("7-49-14", "kusalattike")):
        print(bid, kw, "=", value415(kw, [kw], vi[bid], ""))


if __name__ == "__main__":
    if sys.argv[1:2] == ["selftest"]:
        selftest()
    elif sys.argv[1:2] == ["newpairs"]:
        newpairs(*(int(x) for x in sys.argv[2:4]))
    elif M301.main(sys.argv[1:], PART, resolver()):
        build()
