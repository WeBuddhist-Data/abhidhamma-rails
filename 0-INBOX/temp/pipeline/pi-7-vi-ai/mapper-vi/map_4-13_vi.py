"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 4-13-dukatika-dassanenapahatabbaduka (the Piṭṭhiduka pairs
83 … 98 with the Kusalattika).

usage: python -I -X utf8 -B map_4-13_vi.py                   (writes 4-13-dukatika-dassanenapahatabbaduka.mapped.md, verifies)
       python -I -X utf8 -B map_4-13_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_4-13_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_4-13_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value413(kw, kws, text, pali)
= your table → map_4-02_vi.combined_rules (PADA413) → map_4-10_vi.note_ref_rules → T413 → map_4-12_vi.value412
(whole chain 4-12 … 1-01).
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


M412 = _load("map_412", "map_4-12_vi.py")
M410 = M412.M410
M402 = M412.M402
M301 = M402.M301
M101 = M402.M101
pick, lc, present, NDE = M.pick, M.lc, M.present, M.NDE

PART = "4-13-dukatika-dassanenapahatabbaduka"
PREV = M412.value412

PADA413 = {}

T413 = {
    # «(sappītikadukasadisaṃ, upekkhāti nānāupekkhā abyākate …)» «(…, sự bình thản tức là các loại sự bình thản khác
    # nhau …)»: the quoting -ti is frame («tức là»), as 3-01 kāyaviññāṇassāti «thức qua thân»
    "upekkhāti": "sự bình thản",
}

# abbreviated members in the locative of a note (dassane = dassanena pahātabbe; zeroshot notes-4-13 «rendered with
# the full member»): «ở thuật ngữ cần dứt bỏ bằng sự thấy chân lý»
SHORT413 = {"dassane": "cần dứt bỏ bằng sự thấy chân lý",
            "nadassane": "không cần dứt bỏ bằng sự thấy chân lý"}

_NOT_MEMBER = ("trường hợp", "điều kiện", "phần", "chiều", "mục", "bộ ", "thuật ngữ", "do ", "không do ", "bằng ",
               "nhóm", "chuỗi", "giống")


def term_ref_value(kw, text, pali, value):
    """A category in the locative used as a reference inside a note («(… avitakke ekaṃ …)» «(… ở thuật ngữ không có sự
    hướng tâm có một …)»; zeroshot notes-4-13 «X-e N = ở thuật ngữ <member> có N») = **thuật ngữ <member>** where the
    text writes it (the supplied «thuật ngữ» kept, as 3-02 member_ref_value «phần về những gì <member>»; «ở» frame).
    The member from the chain (or SHORT413 for an abbreviated member); None where the text has no «thuật ngữ <member>»."""
    k = kw[:1].lower() + kw[1:]
    if not k.endswith("e") or M101._in_run(kw, pali):
        return None
    mems = [SHORT413[k]] if k in SHORT413 else []
    v = value(kw, [kw], text, pali)
    if v and v != NDE and "???" not in v and not v.startswith(_NOT_MEMBER):
        mems.append(v)
    for mem in mems:
        if present("ở thuật ngữ " + mem, text):
            return "thuật ngữ " + mem
    return None


def context413(kw, text, pali):
    """Segment rules of 4-13 (see notes-map-4-13.md)."""
    k = kw[:1].lower() + kw[1:]
    if k.startswith("anuttar"):                  # pi-1 ^1-M2-99 as the text writes it here: «không có điều gì cao hơn»
        return pick(text, "không có điều gì cao hơn", "không còn có điều cao hơn")
    return None


OVERRIDES = {
    # «kusalaṃ dhamma paṭicca» (slip for dhammaṃ) «Tùy thuộc vào hiện tượng …»: mapped as meant
    "7-47-11": {"dhamma": "hiện tượng"},
    # «(Yathā kāmāvacaradukaabyākatasadisaṃ, ettakāyeva pañhā …)» «(Như thuật ngữ không xác định về mặt đạo đức của bộ
    # đôi về những gì thuộc cõi dục lạc, giống như vậy, chỉ có chừng ấy câu hỏi …)»: the text splits the fused keyword
    # around «Như» (yathā); the reference and «giống như vậy» joined with the gap
    "7-47-76": {"kāmāvacaradukaabyākatasadisaṃ": ("thuật ngữ không xác định về mặt đạo đức của bộ đôi về những gì "
                                                  "thuộc cõi dục lạc … giống như vậy")},
}

ALLOWED = {}


def value413(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → context413 → combined_rules (PADA413) → note_ref_rules → term_ref_value → T413 →
    map_4-12_vi.value412."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = context413(kw, text, pali)
    if v is not None:
        return v
    t = dict(T413)
    if table:
        t.update(table)

    def chain(k, ks, tx, pi):
        return PREV(k, ks, tx, pi, t)
    v = M402.combined_rules(kw, text, pali, chain, PADA413)
    if v is not None:
        return v
    v = M410.note_ref_rules(kw, text, pali, chain)
    if v is not None:
        return v
    v = term_ref_value(kw, text, pali, chain)
    if v is not None:
        return v
    return chain(kw, kws, text, pali)


VALUE = value413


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
