"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 3-09-mahantaraduka (the mahantara pairs 55 … 68).

usage: python -I -X utf8 -B map_3-09_vi.py                   (writes 3-09-mahantaraduka.mapped.md, verifies)
       python -I -X utf8 -B map_3-09_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_3-09_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_3-09_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value309(kw, kws, text, pali)
= your table → context309 → pair rules with the 3-09 tables → T309 → map_3-08_vi.value308 (→ 3-07 … 1-01).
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


M308 = _load("map_308", "map_3-08_vi.py")
M303 = M308.M303
M301 = M303.M301
M101 = M303.M101
pick, lc, present = M.pick, M.lc, M.present

PART = "3-09-mahantaraduka"

# ============================================================================ the mahantara pairs (pi-1 ^1-M2-55 … 68;
# zeroshot notes-3-09 = 4-10 PAIR), every case form. Category nouns drop the predicate «là» (as 3-01 hetu «gốc rễ»:
# cetasika «yếu tố đồng hành với tâm»), the negations keep it («không phải là …», pi-2); the no- forms follow the text
# («không do tâm sinh ra», «không cùng tồn tại với tâm», «không phải vừa … vừa …»).
TAM = "tâm"
SAMS = "hòa lẫn với tâm"
SAMU = "do tâm sinh ra"
SAHA = "cùng tồn tại với tâm"
ANUP = "vận hành theo tâm"
SS = "vừa " + SAMS + " vừa " + SAMU                       # cittasaṃsaṭṭhasamuṭṭhāna
STEMS309 = {                                              # a-stems (map_3-01_vi.a_forms)
    "sārammaṇ": "có đối tượng", "anārammaṇ": "không có đối tượng",
    "nocitt": "không phải là " + TAM,
    "cetasik": "yếu tố đồng hành với tâm", "acetasik": "không phải là yếu tố đồng hành với tâm",
    "cittasampayutt": "gắn liền với tâm", "cittavippayutt": "không gắn liền với tâm",
    "cittasaṃsaṭṭh": SAMS, "cittavisaṃsaṭṭh": "không " + SAMS,
    "cittasamuṭṭhān": SAMU, "nocittasamuṭṭhān": "không " + SAMU,
    "cittasaṃsaṭṭhasamuṭṭhān": SS, "nocittasaṃsaṭṭhasamuṭṭhān": "không phải " + SS,
    "ajjhattik": "thuộc phần bên trong", "bāhir": "thuộc phần bên ngoài",
    "upādinn": "do nghiệp tạo ra", "anupādinn": "không do nghiệp tạo ra",
}
PAIR309 = {}
for _s, _v in STEMS309.items():
    PAIR309.update(M301.a_forms(_s, _v))
# ū-stems (cittasahabhū): every form, the bare compound stem «cittasahabhu» (Pāli «cittasahabhu cittasamuṭṭhānaṃ») too
UU_ENDS = ("ū", "u", "uṃ", "ussa", "uno", "ūnaṃ", "uñca", "ūnañca", "ū ca", "ussa ca", "uñceva", "ū ceva", "ūhi",
           "ūsu")
I_ENDS = ("i", "ī", "iṃ", "ino", "issa", "īnaṃ", "iñca", "īnañca", "ī ca", "i ca", "issa ca", "iñceva", "ī ceva",
          "īhi", "īsu")
U_STEMS309 = {"cittasahabh": SAHA, "nocittasahabh": "không " + SAHA,
              "cittasaṃsaṭṭhasamuṭṭhānasahabh": SS + " vừa " + SAHA,
              "nocittasaṃsaṭṭhasamuṭṭhānasahabh": "không phải " + SS + " vừa " + SAHA}
I_STEMS309 = {"cittānuparivatt": ANUP, "nocittānuparivatt": "không " + ANUP,
              "cittasaṃsaṭṭhasamuṭṭhānānuparivatt": SS + " vừa " + ANUP,
              "nocittasaṃsaṭṭhasamuṭṭhānānuparivatt": "không phải " + SS + " vừa " + ANUP}
for _s, _v in U_STEMS309.items():
    PAIR309.update({_s + e: _v for e in UU_ENDS})
    PAIR309[_s + "ūcittasamaṅgissa"] = "người có được tâm " + _v
    PAIR309[_s + "uādhipati"] = PAIR309[_s + "vādhipati"] = "yếu tố chủ đạo " + _v
for _s, _v in I_STEMS309.items():
    PAIR309.update({_s + e: _v for e in I_ENDS})
    PAIR309[_s + "icittasamaṅgissa"] = "người có được tâm " + _v
# upādā / noupādā (indeclinable; «phái sinh» / «không phải là phái sinh»; the chain had pi-1 «phụ thuộc», other text)
for _s, _v in (("upādā", "phái sinh"), ("noupādā", "không phải là phái sinh")):
    PAIR309.update({_s: _v, _s + " ca": _v, _s + "ñca": _v, _s + "cittasamaṅgissa": "người có được tâm " + _v,
                    _s + "dhipati": "yếu tố chủ đạo " + _v})
ALL_STEMS309 = dict(STEMS309)
ALL_STEMS309.update({s + "ū": v for s, v in U_STEMS309.items()})
ALL_STEMS309.update({s + "i": v for s, v in I_STEMS309.items()})

DUKA309 = {"mahantara": "bộ đôi xen giữa lớn",
           "sārammaṇa": "bộ đôi về những gì có đối tượng",
           "citta": "bộ đôi về tâm",                        # coordinator pair-heading rule (category noun «là N»)
           "cetasika": "bộ đôi về yếu tố đồng hành với tâm",
           "cittasampayutta": "bộ đôi về những gì gắn liền với tâm",
           "cittasaṃsaṭṭha": "bộ đôi về những gì " + SAMS,
           "cittasamuṭṭhāna": "bộ đôi về những gì " + SAMU,
           "cittasahabhū": "bộ đôi về những gì " + SAHA,
           "cittānuparivatti": "bộ đôi về những gì " + ANUP,
           "cittasaṃsaṭṭhasamuṭṭhāna": "bộ đôi về những gì " + SS,
           "cittasaṃsaṭṭhasamuṭṭhānasahabhū": "bộ đôi về những gì " + SS + " vừa " + SAHA,
           "cittasaṃsaṭṭhasamuṭṭhānānuparivatti": "bộ đôi về những gì " + SS + " vừa " + ANUP,
           "ajjhattika": "bộ đôi về những gì thuộc phần bên trong",
           "upādā": "bộ đôi về những gì phái sinh",
           "upādinna": "bộ đôi về những gì do nghiệp tạo ra"}
GOCCHAKA309 = {}
MULAKA309 = {"upādinna": "do nghiệp tạo ra", "anupādinna": "không do nghiệp tạo ra"}
SADISA309 = {k + "duka": v for k, v in DUKA309.items()}
SADISA309.update({"paṭhamagamana": "hướng đi thứ nhất", "purimagamana": "hướng đi trước",
                  "pacchājāta": "điều kiện sinh sau", "purejāta": "điều kiện sinh trước"})

# X-viññāṇasahagata «có thức qua X đi kèm» (the chain had -aṃ / -ānaṃ only), every case form
T309 = {}
for _s, _v in (("cakkhuviññāṇasahagat", "có thức qua mắt đi kèm"), ("sotaviññāṇasahagat", "có thức qua tai đi kèm"),
               ("ghānaviññāṇasahagat", "có thức qua mũi đi kèm"), ("jivhāviññāṇasahagat", "có thức qua lưỡi đi kèm"),
               ("kāyaviññāṇasahagat", "có thức qua thân đi kèm")):
    T309.update(M301.a_forms(_s, _v, compounds=False))
T309.update({
    "cakkhuviññāṇañca": "thức qua mắt", "kāyaviññāṇañca": "thức qua thân",
    "upekkhindriyañca": "năng lực bình thản", "sukhindriyañca": "năng lực dễ chịu",
    "dukkhindriyañca": "năng lực khó chịu",                # notes-3-09 [pi-1]
    "paccayavārassa": "mục về sự làm điều kiện",           # «Với năm loại thức của mục về sự làm điều kiện» (genitive frame)
    "adhipatī": "yếu tố chủ đạo",                          # «(cả hai yếu tố chủ đạo đều nên được làm)» (free adhipati)
    "gamanā": "hướng đi",                                  # «cả hai hướng đi» (dvepi «cả hai»)
    "iminākāreneva": "theo đúng cách này",                 # eva «đúng»
    "padā": "thuật ngữ",                                   # «Tất cả các thuật ngữ nên được phân tích …» («các» frame)
    "pavattipaṭisandhiyā": "đời sống và sự kết nối tái sinh",   # as pavattipaṭisandhi
    "pavesetvā": "khi đưa … vào",                          # «Kể cả khi đưa năm loại thức vào» (-pi «kể cả» = frame)
    "pañhesu": "câu hỏi",                                  # «trong cả sáu câu hỏi»
    "paṭhamasseva": "chỉ ở trường hợp thứ nhất",           # eva «chỉ» (as 3-01 pavatteyeva «chỉ trong đời sống»)
    "purimaṃ": "trước",                                    # «tâm trước, trước nữa» (as purimā)
    "pūretukāmena": "muốn làm cho đầy đủ",                 # «bởi người muốn làm cho đầy đủ» (as asammohantena «không
                                                           # nhầm lẫn» in «bởi người không nhầm lẫn»: «bởi người» frame)
    "sabbaṭṭhāne": "ở mọi chỗ",                            # as sabbattha
    "uppajanti": "sinh khởi",                              # ^7-32-120 Pāli slip for uppajjanti, mapped as meant
})

OVERRIDES = {
    # «(Idha atthi sabbaṭṭhāne …)» «(Ở đây, ở mọi chỗ của điều kiện hiện diện, …)»: the condition, named in the text
    # (bare atthi = the condition where the segment has the name; the chain's verb «có» was a hit elsewhere)
    "7-32-360": {"atthi": "điều kiện hiện diện"},
}

ALLOWED = {}


def context309(kw, text, pali=None):
    """Segment rules of 3-09 (see notes-map-3-09.md)."""
    k = kw[:1].lower() + kw[1:]
    if k == "cittādhipati":                     # sub-kind «yếu tố chủ đạo là tâm» (the «là» as written, inside the
        return pick(text, "yếu tố chủ đạo là tâm", "yếu tố chủ đạo tâm", "tâm chủ đạo")   # compound)
    if k == "ekāyeva":                          # «Chỉ một yếu tố chủ đạo …» / «chỉ có một …» (3-02: existential frame)
        return pick(text, "chỉ một", "chỉ … một")
    if k == "katvā":
        return katva_value(text, pali)
    return None


def katva_value(text, pali):
    """katvā by its FIRST occurrence in the Pāli (first-rendering rule, 1-01): «uposathakammaṃ katvā» «thực hành ngày
    trai giới» = «thực hành», «garuṃ katvā» «khi lấy … làm điều trân trọng» = «lấy … làm». 1-01's first_of looked for
    the first «lấy» in the Vietnamese, which in 3-09 can be ārabbha's «khi lấy … làm đối tượng» before the first katvā
    (^7-32-341: «tâm sinh khởi khi lấy tâm làm đối tượng … thực hành ngày trai giới»)."""
    if not pali:
        return None
    m = re.search(r"(\S+)\s+katvā(?!\w)", pali)
    if m is None:
        return None
    if m.group(1).lower().startswith("garu"):
        return pick(text, "lấy … làm")
    return pick(text, "thực hành")


def value309(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → context309 → gocchaka / pair rules (3-09 tables) → T309 → map_3-08_vi.value308."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = context309(kw, text, pali)
    if v is not None:
        return v
    v = M303.gocchaka_rules(kw, text, pali, PAIR309, STEMS309, DUKA309, GOCCHAKA309, MULAKA309, SADISA309)
    if v is not None:
        return v
    t = dict(T309)
    if table:
        t.update(table)
    return M308.value308(kw, kws, text, pali, t)


VALUE = value309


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
