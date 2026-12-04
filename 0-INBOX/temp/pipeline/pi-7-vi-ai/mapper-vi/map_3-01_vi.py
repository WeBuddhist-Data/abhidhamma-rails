"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 3-01-hetugocchaka (sets the pair family: the hetu-gocchaka
pair members and the pair frames for 3-02 … 4-01 and the combined chapters).

usage: python -I -X utf8 -B map_3-01_vi.py                   (writes 3-01-hetugocchaka.mapped.md, verifies)
       python -I -X utf8 -B map_3-01_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_3-01_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_3-01_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value301(kw, kws, text, pali)
= pair rules → your table + T301 → map_2-17_vi.value217 (→ 2-16 … 2-01 → 1-05 … 1-01 chains).
"""
import importlib.util
import pathlib
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map_common_vi as M  # noqa: E402,F401
from map_common_vi import (NDE, build_part, en, present, read_keywords, read_pali,  # noqa: E402
                           read_vietnamese, verify)


def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, HERE / fn)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M217 = _load("map_217", "map_2-17_vi.py")
M201 = M217.M201
M101 = M217.M101

PART = "3-01-hetugocchaka"
S = M101.S
pick, lc, GAP = M.pick, M.lc, M.GAP

# ============================================================================ pair-family tools (reused by 3-02 … 4-01
# and the combined chapters): case forms, headings, gocchaka names, <member>mūlaka-, -vārepi
A_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "ena", "ānañca", "āyañca",
          "assa ca", "o ca", "ā ca", "añceva", "o ceva", "ā ceva", "assa ceva", "ānañceva", "eva", "āyeva", "aññeva",
          "ena ca", "ā ca", "e ca", "ānañca")
U_ENDS = ("uṃ", "ū", "ussa", "uno", "ūnaṃ", "uñca", "ūnañca", "uñceva", "ussa ca", "ū ca", "ussa ceva", "ūhi", "ūsu")


def a_forms(stem, value, compounds=True):
    """Every case form of an a-stem pair member (sahetuk- «có gốc rễ»): {form: value}; with compounds also
    <stem>ādhipati «yếu tố chủ đạo <member>» and <stem>acittasamaṅgissa «người có được tâm <member>» (1-05 rule)."""
    out = {stem + e: value for e in A_ENDS}
    if compounds:
        out[stem + "ādhipati"] = "yếu tố chủ đạo " + value
        out[stem + "acittasamaṅgissa"] = "người có được tâm " + value
    return out


def u_forms(stem, value):
    """Case forms of a u-stem category noun (hetu: hetuṃ, hetū, hetussa …), NOT the bare stem (a condition name in a
    run or heading: «Hetu-sahajāta-…» stays the chain's)."""
    return {stem[:-1] + e: value for e in U_ENDS}


def member_value(kw, text, pali, members):
    """A pair member in the members table, where the segment's Vietnamese has it; None (→ the chain) where it does not,
    or where the keyword stands in a hyphenated condition run of the Pāli."""
    k = lc(kw)
    k = k[:1].lower() + k[1:]
    v = members.get(k)
    if v is None or M101._in_run(kw, pali) or M101.condition_acc_value(kw, text, pali) is not None:
        return None                                   # a run member / a condition accusative in a note: the chain
    return v if present(v, text) else None


def duka_value(kw, text, names, ambiguous=()):
    """A pair heading or reference: <name>dukaṃ / -duke / -dukassa / -dukañca / -dukaṃyeva = names[name] («bộ đôi về
    những gì có gốc rễ»; coordinator pair-heading rule). For a name that is also a condition stem (ambiguous: hetu,
    nahetu) the count-section series «bộ đôi khởi đầu bằng điều kiện X» wins where the segment has it (→ chain)."""
    k = kw[:1].lower() + kw[1:]
    for name, v in names.items():
        for e in ("dukaṃ", "duke", "dukassa", "dukañca", "dukaṃyeva", "dukā", "duko", "dukaṃpi", "dukampi"):
            if k == name + e:
                if name in ambiguous and present("bộ đôi khởi đầu bằng", text):
                    return None
                return v if present(v, text) else None
    return None


def gocchaka_value(kw, text, names):
    """<name>gocchakaṃ / -gocchake / -gocchakassa = «nhóm về <N>» (zeroshot coordinator, 3-06)."""
    k = kw[:1].lower() + kw[1:]
    for name, v in names.items():
        if k in (name + "gocchakaṃ", name + "gocchake", name + "gocchakassa", name + "gocchakā"):
            return v if present(v, text) else None
    return None


def pair_mulaka_value(kw, text, stems):
    """<member>mūlake / -mūlakaṃ / -mūlakā (category series: «(Sahetuko ceva na ca hetumūlakaṃ …)» «(Trong chuỗi khởi
    đầu bằng hiện tượng có gốc rễ nhưng không phải là gốc rễ …)»): «chuỗi / phần khởi đầu bằng hiện tượng <member>»
    where the text has «chuỗi» / «phần», else «khởi đầu bằng hiện tượng <member>» (as 2-17 mulaka_value). stems: {pāli
    stem before «mūlak»: member}; condition stems (hetu, nahetu) are not passed (they are the condition series)."""
    k = kw[:1].lower() + kw[1:]
    for stem, v in sorted(stems.items(), key=lambda x: -len(x[0])):
        if k.startswith(stem + "mūlak"):
            return pick(text, "chuỗi khởi đầu bằng hiện tượng " + v, "phần khởi đầu bằng hiện tượng " + v,
                        "khởi đầu bằng hiện tượng " + v)
    return None


def vara_pi_forms():
    """-vārepi / -vāropi of the FORMULAS vāra names («(Sahajātavārepi evaṃ gaṇetabbaṃ.)» «(Trong mục về sự cùng sinh
    cũng nên đếm như vậy.)»: «Trong» / «cũng» are frame)."""
    out = {}
    for k, v in S.FORMULAS.items():
        if k.endswith("vāro") and len(k) > 4:
            out.setdefault(k + "pi", v)
            out.setdefault(k[:-1] + "epi", v)
            out.setdefault(k[:-1] + "aṃ", v)
            out.setdefault(k[:-1] + "ampi", v)
    return out


# ============================================================================ the hetu-gocchaka pairs (pi-1 ^1-M2-1 … 6)
# «hiện tượng là gốc rễ / không phải là gốc rễ»: the predicate «là» dropped after hetu (pi-1 hetū «gốc rễ»), kept inside
# the negation and inside the compound members as written (pi-2 «không phải là gốc rễ», «vừa là gốc rễ vừa gắn liền
# với gốc rễ»; 1-05 / 2-17 inner «và» / «nhưng»).
HETU = "gốc rễ"
NAHETU = "không phải là gốc rễ"
PAIR301 = {}
PAIR301.update(u_forms("hetu", HETU))
PAIR301.update(u_forms("nahetu", NAHETU))
PAIR301["nahetu"] = NAHETU                     # bare nahetu (category; a hyphen run is excluded by member_value)
PAIR301["nahetucittasamaṅgissa"] = "người có được tâm " + NAHETU
PAIR301["nahetvādhipati"] = "yếu tố chủ đạo " + NAHETU
PAIR_A301 = {"sahetuk": "có gốc rễ", "ahetuk": "không có gốc rễ",
             "hetusampayutt": "gắn liền với gốc rễ", "hetuvippayutt": "không gắn liền với gốc rễ",
             "hetusahetuk": "vừa là gốc rễ vừa có gốc rễ",
             "hetuhetusampayutt": "vừa là gốc rễ vừa gắn liền với gốc rễ",
             "nahetusahetuk": "không phải là gốc rễ nhưng có gốc rễ",
             "nahetuahetuk": "không phải là gốc rễ và không có gốc rễ"}
for _s, _v in PAIR_A301.items():
    PAIR301.update(a_forms(_s, _v))

DUKA301 = {"hetu": "bộ đôi về gốc rễ", "sahetuka": "bộ đôi về những gì có gốc rễ",
           "hetusampayutta": "bộ đôi về những gì gắn liền với gốc rễ",
           "hetusahetuka": "bộ đôi về những gì vừa là gốc rễ vừa có gốc rễ",
           "hetuhetusampayutta": "bộ đôi về những gì vừa là gốc rễ vừa gắn liền với gốc rễ",
           "nahetusahetuka": "bộ đôi về những gì không phải là gốc rễ nhưng có gốc rễ"}
GOCCHAKA301 = {"hetu": "nhóm về gốc rễ"}
MULAKA301 = {"sahetuka": "có gốc rễ", "ahetuka": "không có gốc rễ", "hetusampayutta": "gắn liền với gốc rễ",
             "hetuvippayutta": "không gắn liền với gốc rễ",
             "sahetuko ceva na ca hetu": "có gốc rễ nhưng không phải là gốc rễ",
             "hetusampayutto ceva na ca hetu": "gắn liền với gốc rễ nhưng không phải là gốc rễ",
             "nahetusahetuka": "không phải là gốc rễ nhưng có gốc rễ",
             "nahetuahetuka": "không phải là gốc rễ và không có gốc rễ"}

# the six roots as the text writes them (zeroshot notes-3-01: alobha / adosa / amoha «sự không …», lobha «tham lam»,
# dosa / moha bare «sân hận» / «si mê», qualified moha «sự si mê …»)
ROOTS301 = {}
for _s, _v in (("alobh", "sự không tham lam"), ("ados", "sự không sân hận"), ("amoh", "sự không si mê")):
    ROOTS301.update({_s + e: _v for e in ("o", "aṃ", "assa", "añca", "o ca", "assa ca", "ā", "ānaṃ")})
for _s, _v in (("lobh", "tham lam"), ("dos", "sân hận")):
    ROOTS301.update({_s + e: _v for e in ("o", "aṃ", "assa", "añca", "o ca", "assa ca")})

# ============================================================================ T301: this chapter's other words
T301 = dict(vara_pi_forms())
T301.update({
    "sampayuttake": "gắn liền",                  # «sampayuttake ca khandhe» «các khối gắn liền với nó» (as sampayuttakānaṃ)
    "niṭṭhitesu": "khi … đã xong",               # «Mahābhūtesu niṭṭhitesu» «Khi các yếu tố cơ bản đã xong» (loc. abs. «khi»)
    "paripuṇṇo": "đầy đủ",                       # as Paripuṇṇaṃ
    "pavatteyeva": "chỉ trong đời sống",         # «(… chín câu hỏi chỉ trong đời sống)» (eva «chỉ», as 2-17 nakammeneva)
    "pañhānaṃ": "câu hỏi",
    "ekasadisā": "đều giống nhau",               # as FRAMES101 ekasadisāni
    "paṭhamagamanaṃ": "hướng đi thứ nhất", "paṭhamagamanaṃyeva": "hướng đi thứ nhất",
    "dutiyagamanaṃ": "hướng đi thứ hai",
    "dutiyagamanasadisaṃ": "giống như hướng đi thứ hai",
    "kāyaviññāṇassāti": "thức qua thân",          # the quoting -ti is frame
})

OVERRIDES = {}

ALLOWED = {}


def context301(kw, text, pali):
    """Segment rules set by 3-01 for the pair family (see notes-map-3-01.md)."""
    k = kw[:1].lower() + kw[1:]
    if k == "vajjetabbā":                        # 3-01 «nên loại bỏ» / 3-02 «nên được loại trừ»: the segment's word
        return pick(text, "nên được loại trừ", "nên loại bỏ")
    if k == "anumajjantena":                     # «trong khi rà soát kỹ» (participle; 2-03 «rà soát», 2-02 «rà soát lần lượt»)
        return pick(text, "rà soát lần lượt", "rà soát kỹ", "rà soát", "theo sát")
    if k in ("kātabbā", "kātabbāni"):            # first rendering: «nên làm thành “…”» / «nên được làm»
        return M101.first_of(text, [("nên làm thành", "nên làm thành"), ("nên được làm", "nên được làm")])
    if k == "pañcāyatanāni":                     # «Năm lĩnh vực nhận biết» (3-01, 3-02) / «năm lĩnh vực» (2-15)
        return pick(text, "năm lĩnh vực nhận biết", "năm lĩnh vực")
    if k in ("lobho", "lobhaṃ", "lobhañca", "lobhassa"):
        return pick(text, "sự tham lam", "tham lam")
    if k in ROOTS301:
        return pick(text, ROOTS301[k])
    v = moha_value(kw, text, pali)
    if v is not None:
        return v
    return None


_MOHA = ("moho", "mohaṃ", "mohassa", "mohañca", "moho ca", "mohassa ca")


def moha_value(kw, text, pali):
    """moha forms by the first occurrence in the Pāli (first-rendering rule): qualified («vicikicchāsahagato
    uddhaccasahagato moho» «sự si mê có sự hoài nghi đi kèm …») = «sự si mê», bare («khandhe ca mohañca» «… và si mê»,
    «Lobho mohassa» «cho si mê») = «si mê» (zeroshot notes-3-01). Refines 1-01's pick for segments holding both."""
    k = kw[:1].lower() + kw[1:]
    if k not in _MOHA or not pali:
        return None
    m = re.search(r"(?<!\w)" + re.escape(kw) + r"(?!\w)", pali) or re.search(r"(?<!\w)" + re.escape(k) + r"(?!\w)",
                                                                           pali, re.I)
    if not m:
        return None
    qual = re.search(r"sahagat\w*\s+$", pali[: m.start()])
    return pick(text, *(("sự si mê", "si mê") if qual else ("si mê", "sự si mê")))


def pair_rules(kw, text, pali, members, dukas, gocchakas, mulakas, ambiguous=("hetu", "nahetu")):
    """The pair-family rule chain later pair chapters call with their own tables: member → heading → gocchaka →
    category mūlaka. None = no rule."""
    for v in (member_value(kw, text, pali, members), duka_value(kw, text, dukas, ambiguous),
              gocchaka_value(kw, text, gocchakas), pair_mulaka_value(kw, text, mulakas)):
        if v is not None:
            return v
    return None


def value301(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → pair rules (PAIR301 / DUKA301 / GOCCHAKA301 / MULAKA301) → context301 → T301 →
    map_2-17_vi.value217."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = pair_rules(kw, text, pali, PAIR301, DUKA301, GOCCHAKA301, MULAKA301)
    if v is not None:
        return v
    v = context301(kw, text, pali)
    if v is not None:
        return v
    t = dict(T301)
    if table:
        t.update(table)
    return M217.value217(kw, kws, text, pali, t)


VALUE = value301


def resolver(part=PART, value=None, overrides=None):
    vi, pi = read_vietnamese(part), read_pali(part)
    value = value or VALUE
    overrides = OVERRIDES if overrides is None else overrides

    def resolve(bid, kw, kws):
        ov = overrides.get(bid, {})
        if kw in ov:
            return ov[kw]
        return value(kw, kws, vi.get(bid, ""), pi.get(bid, ""))
    return resolve


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


def dump(lo=0, hi=10 ** 6, only_miss=False, part=PART, res=None):
    vi = read_vietnamese(part)
    res = res or resolver()
    c, miss, where = Counter(), Counter(), {}
    for i, (bid, kws) in enumerate(read_keywords(part)):
        if not lo <= i < hi:
            continue
        for kw in kws:
            v = res(bid, kw, kws)
            v = v if v is not None else "???"
            c[(kw, v)] += 1
            where.setdefault((kw, v), []).append(bid)
            if v == "???" or (v != NDE and not present(v, vi.get(bid, ""))):
                miss[(kw, v)] += 1
                where.setdefault(("MISS", kw, v), []).append(bid)
    for (kw, v), n in sorted(c.items()):
        m = miss.get((kw, v), 0)
        if only_miss and not m:
            continue
        e = en(where[(kw, v)][0]).get(kw)
        mw = where.get(("MISS", kw, v), [])[:3]
        print(f"{kw}={v}  [{n}] {where[(kw, v)][:3]}" + (f"  en:{e}" if e else "") + (f"  MISS {m} {mw}" if m else ""))
    print("distinct", len(c), "miss-pairs", len(miss), "miss-total", sum(miss.values()))


def show(bids, with_pali=False, only_miss=False, part=PART, res=None):
    vi, pi = read_vietnamese(part), read_pali(part)
    res = res or resolver()
    kd = dict(read_keywords(part))
    for bid in bids:
        kws = kd[bid]
        print(f"== [{bid}]")
        if with_pali:
            print(f"-- PI {pi.get(bid, '')}")
        print(f"-- VI {vi.get(bid, '')}")
        e = en(bid)
        out = []
        for kw in dict.fromkeys(kws):
            v = res(bid, kw, kws)
            v = v if v is not None else "???"
            flag = "" if v != "???" and (v == NDE or present(v, vi.get(bid, ""))) else " <<MISS"
            if only_miss and not flag:
                continue
            out.append(f"{kw}={v} [{e.get(kw, '')}]{flag}")
        print("   " + " | ".join(out))


def ctx(kws, n=1, w=250, part=PART):
    M201.ctx(kws, n, w, part)


def main(a, part=PART, res=None):
    if a[:1] == ["ctx"]:
        ctx(a[1].split("|"), *(int(x) for x in a[2:4]), part=part)
    elif a[:1] == ["dump"]:
        nums = [int(x) for x in a[1:] if x.isdigit()]
        dump(*(nums or [0, 10 ** 6]), only_miss="miss" in a, part=part, res=res)
    elif a[:1] == ["show"]:
        b = [x for x in a[1:] if x not in ("pi", "miss")]
        if b[:1] == ["range"]:
            b = [bid for bid, _ in read_keywords(part)][int(b[1]):int(b[2])]
        show(b, "pi" in a, "miss" in a, part=part, res=res)
    elif not a:
        return True
    return False


if __name__ == "__main__":
    if main(sys.argv[1:]):
        build()
