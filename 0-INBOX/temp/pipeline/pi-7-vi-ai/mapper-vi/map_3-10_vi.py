"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 3-10-upadanagocchaka (the upādāna gocchaka).

usage: python -I -X utf8 -B map_3-10_vi.py                   (writes 3-10-upadanagocchaka.mapped.md, verifies)
       python -I -X utf8 -B map_3-10_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_3-10_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_3-10_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)
       python -I -X utf8 -B map_3-10_vi.py newpairs           (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value310(kw, kws, text, pali)
= your table → context310 → gocchaka rules with the 3-10 tables → T310 → map_3-09_vi.value309 (→ 3-08 … 1-01).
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


M309 = _load("map_309", "map_3-09_vi.py")
M303 = M309.M303
M301 = M303.M301
M101 = M303.M101
pick, lc, present = M.pick, M.lc, M.present

PART = "3-10-upadanagocchaka"

# ============================================================================ the upādāna gocchaka (pi-1 ^1-M2-69 … 74;
# zeroshot notes-3-10 = 4-11 PAIR), every case form. The defilement noun drops the predicate «là» (as 3-03 āsava «ô
# nhiễm»), the no- forms keep «không phải là …», the object pair drops «là» (upādāniya «đối tượng của sự bám víu»).
UPA = "sự bám víu"
PAIR310, STEMS310, DUKA310, GOCCHAKA310, MULAKA310 = M303.gocchaka_tables(
    "upādān", UPA, "upādāniy", "là đối tượng của sự bám víu", "anupādāniy", "không phải là đối tượng của sự bám víu")
# the four upādāna by name (pi-1 ^1-1219)
NAMES310 = {"kāmupādān": "sự bám víu vào dục lạc", "diṭṭhupādān": "sự bám víu vào quan điểm",
            "sīlabbatupādān": "sự bám víu vào giới hạnh và nghi thức",
            "attavādupādān": "sự bám víu vào học thuyết về tự ngã"}
PAIR310.update(M303.names_forms(NAMES310))
SADISA310 = {"upādānagocchaka": "nhóm về " + UPA, "upādāna": "bộ đôi về " + UPA, "upādānaduka": "bộ đôi về " + UPA}

T310 = {
    "cakkā": "vòng xoay",                        # «(tất cả các vòng xoay đều nên được làm)» («các» frame)
    "āmasanaṃ": "sự đề cập",                     # «sự đề cập là sự khác biệt» (zeroshot 5-04 āmasanaṃ)
    "ninnānā": "không có sự khác biệt",          # «(upādānadukasadisā ninnānā …)» (as ninnānākaraṇā)
    "arūpaṃyeva": "chỉ phần phi vật chất",       # «chỉ phần phi vật chất nên được làm» (note_rules arūpaṃ + eva «chỉ»)
    "ghaṭanādhipatipi": "điều kiện chủ đạo trong các kết hợp",   # «… trong các kết hợp cũng có ba» (-pi «cũng» frame)
}

OVERRIDES = {
    # «(Ghaṭanā adhipati tīṇi …)» «(Các kết hợp của điều kiện chủ đạo có ba …)»: the free adhipati of the note (the
    # chain's «yếu tố chủ đạo» was the hit of upādānādhipati, not a keyword here)
    "7-33-100": {"adhipati": "điều kiện chủ đạo"},
}

ALLOWED = {}

# cut pañhā objects left without their verb by the translation («adinnaṃ…pe… musā…pe… sandhiṃ…pe…» «của không được
# cho… dối… chỗ đột nhập… sự cướp bóc… một ngôi nhà… sự cướp phá làng…»): the noun phrase the segment has, the first
# rendering in the segment (the full verb phrase of 1-01 «cướp một ngôi nhà» … where the segment has it)
CUT310 = {
    "sandhiṃ": ("chỗ đột nhập",),                # else the chain («đột nhập nhà»: sandhiṃ «nhà»)
    "nillopaṃ": ("sự cướp bóc", "cướp bóc"),
    "ekāgārikaṃ": ("cướp một ngôi nhà", "một ngôi nhà"),
    "gāmaghātaṃ": ("sự cướp phá làng", "cướp phá làng"),
    "nigamaghātaṃ": ("sự cướp phá thị trấn", "cướp phá thị trấn"),
}


def cut_value(kw, text, pali=None):
    """A cut pañhā object (CUT310): the first of its renderings that stands in the segment (first-rendering rule)."""
    forms = CUT310.get(lc(kw))
    if not forms:
        return None
    return M101.first_of(text, [(f, f) for f in forms])


def context310(kw, text, pali=None):
    """Segment rules of 3-10 (see notes-map-3-10.md)."""
    k = kw[:1].lower() + kw[1:]
    v = cut_value(kw, text, pali)
    if v is not None:
        return v
    if k == "karoti" and pali:                   # by its first Pāli occurrence: «gāmaghātaṃ / nigamaghātaṃ karoti»
        m = re.search(r"(\S+)\s+karoti(?!\w)", pali)   # «cướp phá làng» (fused idiom, as nillopaṃ harati) = «cướp
        if m and m.group(1).endswith("ghātaṃ"):        # phá»; «uposathakammaṃ karoti» stays the chain's «thực hành»
            return pick(text, "cướp phá")
    if k == "dassetabbo":                        # «nên được chỉ ra» (3-03 dassetabbaṃ) / «nên chỉ ra» (2-01)
        return pick(text, "nên được chỉ ra", "nên chỉ ra")
    if k in ("ekoyeva", "ekaṃyeva"):             # «chỉ có một thức ăn …» (3-09 ekāyeva: existential «có» frame)
        return pick(text, "chỉ một", "chỉ … một")
    return None


def value310(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → context310 → gocchaka rules (3-10 tables) → T310 → map_3-09_vi.value309."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = context310(kw, text, pali)
    if v is not None:
        return v
    v = M303.gocchaka_rules(kw, text, pali, PAIR310, STEMS310, DUKA310, GOCCHAKA310, MULAKA310, SADISA310)
    if v is not None:
        return v
    t = dict(T310)
    if table:
        t.update(table)
    return M309.value309(kw, kws, text, pali, t)


VALUE = value310


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


def newpairs():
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
    for bid, kws in M.read_keywords(PART):
        for kw in kws:
            p = f"{kw}={res(bid, kw, kws)}"
            if p not in seen:
                out.setdefault(p, []).append(bid)
    for p, b in sorted(out.items()):
        print(p, len(b), b[:3])
    print("new pairs", len(out))


if __name__ == "__main__":
    if sys.argv[1:2] == ["newpairs"]:
        newpairs()
    elif M301.main(sys.argv[1:], PART, resolver()):
        build()
