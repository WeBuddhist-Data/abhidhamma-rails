"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-12-anulomapaccaniya-tikaduka (the anulomapaccanīya triplet x pair
categories: «Kusalaṃ hetuṃ dhammaṃ paṭicca nakusalo nahetu dhammo …»).

Built on build_rails_5-09_vi (the anulomapaccanīya setter; importlib, read-only): the positive combined categories are
4-15's join of the finished triplet member and the finished pair member («hiện tượng thiện, là gốc rễ»), the negated ones
5-03's neg_both in the same order, byte-identical with 5-06's (asserted); headings 5-06's tikaduka_title.

usage: python -I -X utf8 -B build_rails_5-12_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-12_vi.py --brief a b w (debug)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

cap, low = S.cap, S.low


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


A9 = _load("build_rails_5-09_vi.py", "build_rails_5_09_vi__a12")      # anulomapaccanīya setter (read-only)
N6 = _load("build_rails_5-06_vi.py", "build_rails_5_06_vi__a12")      # paccanīya tikaduka (read-only): titles, members
N4, N3, P, D, D5 = A9.N4, A9.N3, A9.P, A9.D, A9.D5
NAME = "5-12-anulomapaccaniya-tikaduka.md"

# =================================================================================================================
# Combined categories (triplet x pair)
# =================================================================================================================
ALL_T = [t.key for t in N3.TRIPLETS]
FULL = ("kusala", "sanidassana")                                      # these two triplets with every pair


def build_members():
    pos, neg = [], []
    for tk in ALL_T:
        for t in (N4.POS if tk in FULL else ("Hetudukaṃ",)):
            pos += A9.combos(A9.POS_TRIPLETS[tk], [A9.pair_pos(t, "a"), A9.pair_pos(t, "b")])
            neg += A9.combos(N3.NEG_TRIPLETS[tk], A9.pair_negs(t), neg=True)
    return pos, neg


POSITIVES, NEGATIVES = build_members()
# «Sanidassanasappaṭigho nasanidassano dhammo» (^7-66-96, first slot): the pair word negated, as written
POSITIVES.append(A9.pos_both(A9.POS_BY_KEY["psanidassana_" + N3.BY_KEY["sanidassana"].members[0].key],
                             N4.neg_of("Sanidassanadukaṃ", "a")))
A9.check_surfaces(POSITIVES)
A9.check_surfaces(NEGATIVES)
_N6 = {f: mb.vi for mb in N6.MEMBERS for fs in mb.pforms.values() for f in map(low, fs)}     # = 5-06, byte for byte
for _mb in NEGATIVES:
    for _fs in _mb.pforms.values():
        for _f in _fs:
            assert _N6.get(low(_f), _mb.vi) == _mb.vi, (_f, _mb.vi, _N6[low(_f)])

# =================================================================================================================
# Headings
# =================================================================================================================
_PT = N4.PAIR_TITLES
FRAG2 = dict(N6.PAIR2_FRAG)
_ADI = " và các mục khác"
for _t, _b in (("sappaccayādidukāni", "Sappaccayadukaṃ"), ("cittānuparivattādidukāni", "Cittānuparivattidukaṃ"),
               ("ajjhattikādidukāni", "Ajjhattikadukaṃ"), ("saññojanādidukāni", "Saññojanadukaṃ"),
               ("cittasaṃsaṭṭhasamuṭṭhānādidukāni", "Cittasaṃsaṭṭhasamuṭṭhānadukaṃ")):
    FRAG2[_t] = low(_PT[_b]) + _ADI                                  # termbase sahetukādidukāni «… và các mục khác»
FRAG2["chagocchakadukāni"] = "các bộ đôi của sáu nhóm"                 # 5-05 chagocchakāni «sáu nhóm», duka «bộ đôi»
FRAG2["ajjhattadukaṃ"] = low(_PT["Ajjhattikadukaṃ"])                  # slip ajjhattaduka = ajjhattikaduka (22-66)


def title_of(text):
    m = N6.TITLE_RE.fullmatch(text)
    if not m:
        return None
    a, b = low(m.group(2)), low(m.group(3))
    if a not in N6.N5.TRIP_FRAG or b not in FRAG2:
        return None
    v = N6.N5.D.title_join(cap(N6.N5.TRIP_FRAG[a]), FRAG2[b])
    return f"{m.group(1)} {v}" if m.group(1) else v


def chapter_titles(name, fn):
    tt = {}
    for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
        if ln.startswith("#"):
            t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
            v = fn(t)
            if v:
                tt[t] = v
    return tt


# =================================================================================================================
# Notes and short lines
# =================================================================================================================
_KU, _AKU, _AB = (m.vi for m in N3.BY_KEY["kusala"].members)
_V = {t: (N4.POS[t].a.vi, N4.POS[t].b.vi) for t in N4.POS}


def part(vi):
    return f"phần về những gì {vi}"                                   # termbase sappaccayasadisaṃ «… phần về những gì …»


NOTES_5_12 = {
    "(Sahetukadukasadisaṃ.)": f"(Giống như {low(_PT['Sahetukadukaṃ'])}.)",       # termbase lokiyadukasadisaṃ
    "(lokiyadukasadisaṃ)": f"(giống như {low(_PT['Lokiyadukaṃ'])})",
    "(saṃkhittaṃ, cittadukasadisaṃ)": f"(đã được tóm lược, giống như {low(_PT['Cittadukaṃ'])})",
    "(Ete saṃkhittā, dukattayaṃ cittadukasadisaṃ.)":
        f"(Những phần này đã được tóm lược, ba bộ đôi giống như {low(_PT['Cittadukaṃ'])}.)",
    "(Asaṅkhataṃ appaccayasadisaṃ.)":                               # 5-10 «(Saṅkhataṃ sappaccayasadisaṃ.)»
        f"({cap(part(_V['Saṅkhatadukaṃ'][1]))} giống như {part(_V['Sappaccayadukaṃ'][1])}.)",
    "(cha pañhā kātabbā)": "(sáu câu hỏi nên được làm)",
    "(Akusalaṃ tīṇi kātabbaṃ, abyākataṃ tīṇi kātabbaṃ.)":           # termbase kātabbaṃ «nên được làm»
        f"(Thuật ngữ {_AKU} nên được làm thành ba, thuật ngữ {_AB} nên được làm thành ba.)",
    "(Etena upāyena kenaci naviññeyye ekūnavīsati pañhā kātabbā.)":
        f"(Theo phương pháp này, ở thuật ngữ {_V['Kenaciviññeyyadukaṃ'][1]}, mười chín câu hỏi nên được làm.)",  # 4-13
}
VOCAB = N3.G7.merge(D5.P09.citta_vocab(), {
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"\bnaanupannassa\b", "naanuppannassa", "slip naanupannassa = naanuppannassa (^7-66-83)"),
        (r"\bnano āsavo ca\b", "nano ca āsavo ca", "missing «ca» in «ceva nano āsavo ca» (^7-66-27, 104), read as meant"),
        (r"\bnano ca āsavo (?=naabyākato|naanidassanasappaṭigho)", "nano ca āsavo ca ", "missing «ca» after the first "
         "category «… nano ca āsavo naabyākato … ca dhammā» (^7-66-27, 104), read as meant"),
        (r"dhammadhammaṃ nahetuñca dhammaṃ paṭicca navipāko", "dhammadhammaṃ nahetuṃ dhammaṃ paṭicca navipāko",
         "«nahetuñca dhammaṃ» of one category = «nahetuṃ dhammaṃ» (^7-66-68), read as meant"),
    ],
    "INLINE_NOTES": dict(NOTES_5_12),
    "NOTES": {},
    "LINE_FIX": [
        # «Abyākataṃ… tīṇi.»: the cut basis with the vāra's verb (as 1-01's cut_heads; review r12)
        ("^7-66-14", f"có ba. {cap(_AB)}… có ba.", f"có ba. Tùy thuộc vào hiện tượng {_AB}… có ba."),
        # the cut verb: «… sanidassano dhammo nakusalassa nasanidassanassa…pe…» («thấy được cho …» reads "visible to")
        ("^7-66-18", "thấy được cho hiện tượng không phải loại thiện,", "thấy được, đối với hiện tượng không phải loại thiện,"),
    ],
    "EXACT": {   # short sentences on a term's count («… tīṇi», «… nava»)
        "Akusalena tīṇiyeva.": f"Với thuật ngữ {_AKU} chỉ có ba.",
        "Abyākatena tīṇiyeva.": f"Với thuật ngữ {_AB} chỉ có ba.",
        "Abyākatāni tīṇi.": f"Các thuật ngữ {_AB} có ba.",
        "Acetasikāni nava.": f"Các thuật ngữ {_V['Cetasikadukaṃ'][1]} có chín.",
        "Cittavippayutte tīṇi.": f"Ở thuật ngữ {_V['Cittasampayuttadukaṃ'][1]} có ba.",      # termbase
    },
})


# =================================================================================================================
# Hand-set lines (Pāli line → function)
# =================================================================================================================
_AP = _V["Sappaṭighadukaṃ"][1]
_APT = ["Kusalaṃ", "Akusalaṃ", "Abyākataṃ"]
L_APP = ("Kusalaṃ appaṭighena tīṇi. Akusalaṃ appaṭighena tīṇi. Abyākataṃ appaṭighena tīṇi. Kusalaṃ appaṭighañca "
         "abyākataṃ appaṭighañca tīṇi. Akusalaṃ appaṭighañca abyākataṃ appaṭighañca tīṇi. Hetuyā pannarasa.")
L_CUT = ("Abyākataṃ nahetuṃ sahetukaṃ dhammaṃ paṭicca nakusalo…pe… naakusalo…pe… nakusalo nahetu nasahetuko ca "
         "naakusalo nahetu nasahetuko ca dhammā uppajjanti hetupaccayā… tīṇi.")
L_SIX = ("Akusalaṃ saññojanaṃ dhammaṃ paṭicca…pe… ganthaṃ…pe… oghaṃ…pe… yogaṃ…pe… nīvaraṇaṃ…pe… parāmāsaṃ. "
         "(Saṃkhittaṃ.)")
L_VAR = ["Pītisahagataṃ nahetuṃ dhammaṃ paṭicca naupekkhāsahagato nanahetu dhammo uppajjati hetupaccayā… hetuyā "
         "aṭṭhārasa {hetuyā aṭṭha?}.",
         "Maggārammaṇaṃ nahetuṃ dhammaṃ paṭicca namaggahetuko nanahetu dhammo uppajjati hetupaccayā… hetuyā terasa "
         "{hetuyā aṭṭha?}."]


def _app(E, ctx):
    t = [f"Thuật ngữ {v} với thuật ngữ {_AP} có ba." for v in (_KU, _AKU, _AB)]
    t += [f"Thuật ngữ {v}, {_AP} và thuật ngữ {_AB}, {_AP} có ba." for v in (_KU, _AKU)]
    return " ".join(t) + " " + E.tr_line("Hetuyā pannarasa.", ctx)


def _cut(E, ctx):
    a, b, c = L_CUT.split("…pe… ")
    n = "không phải loại"
    return (E.tr_line(a.rsplit(" ", 1)[0] + "….", ctx).rstrip("…") + f" mà hiện tượng {n} {_KU}… mà hiện tượng {n} {_AKU}"
            f"… mà " + low(E.tr_line("Abyākataṃ nahetuṃ sahetukaṃ dhammaṃ paṭicca " + c, ctx).split(" mà ", 1)[1]))


def _six(E, ctx):
    ks = ("Ganthadukaṃ", "Oghadukaṃ", "Yogadukaṃ", "Nīvaraṇadukaṃ", "Parāmāsadukaṃ")
    return (E.tr_line("Akusalaṃ saññojanaṃ dhammaṃ paṭicca….", ctx) + " " + "… ".join(_V[k][0] for k in ks)
            + ". (Đã được tóm lược.)")


def _var(line):
    def f(E, ctx):
        out = E.tr_line(line.replace(" {hetuyā aṭṭha?}", ""), ctx)
        assert out.endswith(".")
        v = low(E.tr_line("Hetuyā aṭṭha.", ctx)).rstrip(".")
        return out[:-1] + f" [phải chăng {v}?]."
    return f


LINES = {L_APP: _app, L_CUT: _cut, L_SIX: _six, **{x: _var(x) for x in L_VAR}}
POSITIVES = A9.used(POSITIVES, NAME, VOCAB["SLIPS"])
NEGATIVES = A9.used(NEGATIVES, NAME, VOCAB["SLIPS"])
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-12.md"
EXTRA = [
    ("Frames (5-09's engine) and hand-set lines (LINES)", [
        ("Kusalaṃ hetuṃ dhammaṃ paṭicca nakusalo nahetu dhammo", "«Tùy thuộc vào hiện tượng thiện, là gốc rễ mà hiện tượng "
         "không phải loại thiện, không phải loại gốc rễ …» (4-15's join; 5-06's negated categories, asserted)"),
        ("… hetupaccayā… satta pañhā. / …pe… satta pañhā.", "«… bảy câu hỏi.» (AnulomaPaccaniya.PANHA_N)"),
        ("… paṭicca nakusalo…pe… naakusalo…pe… nakusalo nahetu nasahetuko ca … (^7-66-15)", "«… mà hiện tượng không phải "
         "loại thiện… mà hiện tượng không phải loại bất thiện… mà hiện tượng …»"),
        ("Kusalaṃ appaṭighena tīṇi. … Kusalaṃ appaṭighañca abyākataṃ appaṭighañca tīṇi. (^7-66-19)", "«Thuật ngữ thiện với "
         "thuật ngữ không có tính va chạm có ba. … Thuật ngữ thiện, không có tính va chạm và thuật ngữ … có ba.»"),
        ("Akusalena tīṇiyeva. / Abyākatāni tīṇi. / Acetasikāni nava. / Cittavippayutte tīṇi.", "«Với thuật ngữ bất thiện chỉ "
         "có ba.» / «Các thuật ngữ không xác định về mặt đạo đức có ba.» / «Các thuật ngữ không phải là yếu tố đồng "
         "hành với tâm có chín.» / «Ở thuật ngữ không gắn liền với tâm có ba.» (termbase; 4-13 «ở thuật ngữ …»)"),
        ("Akusalaṃ saññojanaṃ dhammaṃ paṭicca…pe… ganthaṃ…pe… parāmāsaṃ. (^7-66-30)", "«… là xiềng xích… là nút thắt… là "
         "dòng lũ… là ách… là chướng ngại… là sự hiểu sai lệch.»"),
        ("{hetuyā aṭṭha?} (^7-66-73, 82: the editors' query)", "«[phải chăng trường hợp điều kiện gốc rễ có tám?]»"),
    ]),
    ("Termbase gaps (reported)", [
        ("chagocchakadukāni, dukattayaṃ", "no entries; «các bộ đôi của sáu nhóm», «ba bộ đôi»"),
        ("pañhā (as a count word)", "termbase pañhā «câu hỏi»: «bảy câu hỏi»"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("1-6. Kusalattika-hetusahetukadukaṃ", "the lines have nahetu-sahetuka (the pair of 22-6 «nahetusahetukadukaṃ»): the "
         "heading as written «bộ đôi về những gì vừa là gốc rễ vừa có gốc rễ»"),
        ("22-66. Sanidassanattika-ajjhattadukaṃ", "ajjhatta- = ajjhattika- (the lines have ajjhattika): as the pair's title"),
        ("Sanidassanasappaṭigho nasanidassano dhammo (^7-66-96, first slot)", "«nasanidassano» (expected sanidassano): «thấy "
         "được và có tính va chạm, không phải loại thấy được» as written"),
        ("Akusalaṃ sāsavañceva no ca āsavaṃ dhammaṃ paṭicca naakusalo … naabyākato … nakusalo … (^7-66-27)", "naakusalo first "
         "where a nakusalo is expected: as written"),
        ("… nakusalo naāsavavippayutto ceva nanoāsavo ca … (^7-66-28), nasanidassanasappaṭigho naanāsavo ceva nanoāsavo ca "
         "(^7-66-104)", "«nanoāsavo ca» beside «nano ca āsavo»: one frame «vừa … vừa …» (user decision D9)"),
        ("Anidassanasappaṭighaṃ sāsavañceva no ca āsavaṃ (^7-66-104, third sentence)", "the first member differs from the "
         "sentences before (Anidassanaappaṭighaṃ): as written"),
        ("Kusalaṃ cittasamuṭṭhānaṃ … Akusalaṃ … naakusalo / naabyākato … nakusalo (^7-66-38); Nevavipāka… …pe…. (^7-66-68)",
         "as written"),
    ]),
]


def make_engine():
    E = A9.AnulomaPaccaniya("5-12", POSITIVES, NEGATIVES, VOCAB, name=NAME,
                            titles={**N4.titles(), **chapter_titles(NAME, title_of)}, lines=LINES)
    A9.check_titles(E, NAME)
    return E


def notes_md(E):
    return A9.ap_notes(E, NAME, "5-12-anulomapaccaniya-tikaduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-12", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
