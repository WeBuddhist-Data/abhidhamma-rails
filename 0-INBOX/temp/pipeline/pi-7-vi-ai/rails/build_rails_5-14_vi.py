"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-14-anulomapaccaniya-dukaduka (the anulomapaccanīya pair x pair
categories: «Hetuṃ sahetukaṃ dhammaṃ paṭicca nahetu nasahetuko dhammo …»).

Built on build_rails_5-09_vi (the anulomapaccanīya setter; importlib, read-only): the positive combined categories are
5-02's join of two finished pair members («Nahetuṃ sahetukaṃ dhammaṃ» «không phải là gốc rễ, có gốc rễ», user decision
D8), the negated ones 5-03's neg_both, byte-identical with 5-08's (asserted);
headings 5-08's dukaduka_title.

usage: python -I -X utf8 -B build_rails_5-14_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-14_vi.py --brief a b w (debug)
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


A9 = _load("build_rails_5-09_vi.py", "build_rails_5_09_vi__a14")      # anulomapaccanīya setter (read-only)
N8 = _load("build_rails_5-08_vi.py", "build_rails_5_08_vi__a14")      # paccanīya dukaduka (read-only): titles, members
N4, N3, P, D, D5 = A9.N4, A9.N3, A9.P, A9.D, A9.D5
NAME = "5-14-anulomapaccaniya-dukaduka.md"
H, SA, SR = "Hetudukaṃ", "Sahetukadukaṃ", "Saraṇadukaṃ"

# =================================================================================================================
# Combined categories (pair x pair)
# =================================================================================================================
OTHERS = [t for t in N4.POS if t not in (H, SR)]
BLOCKS = ([(H, t) for t in OTHERS + [SR]] + [(t, H) for t in OTHERS + [SR]] + [(SR, t) for t in OTHERS])
# «nahetuvippayutto ceva nana ca hetu» (5-08's member)
NANACA2 = N3.neg_ceva_noca("hetuhetusampayutta_n", N4.neg_of("Hetusampayuttadukaṃ", "b"), P.HETU, P.NAHETU.vi,
                           noca="nana ca")


def pos_pairs(title):
    return [A9.pair_pos(title, "a"), A9.pair_pos(title, "b")]


def neg_pairs(title):
    return A9.pair_negs(title) + ([NANACA2] if title == "Hetuhetusampayuttadukaṃ" else [])


POSITIVES, NEGATIVES = [], []
for _a, _b in BLOCKS:
    for _x in pos_pairs(_a):
        for _y in pos_pairs(_b):
            POSITIVES.append(A9.pos_both(_x, _y))     # «nahetuṃ sahetukaṃ»: 5-02's comma join (user decision D8)
    NEGATIVES += A9.combos(neg_pairs(_a), neg_pairs(_b), neg=True)
A9.check_surfaces(POSITIVES)
A9.check_surfaces(NEGATIVES)
_N8 = {f: mb.vi for mb in N8.MEMBERS for fs in mb.pforms.values() for f in map(low, fs)}     # = 5-08, byte for byte
for _mb in NEGATIVES:
    for _fs in _mb.pforms.values():
        for _f in _fs:
            assert _N8.get(low(_f), _mb.vi) == _mb.vi, (_f, _mb.vi, _N8[low(_f)])

# =================================================================================================================
# Headings
# =================================================================================================================
_PT = N4.PAIR_TITLES
_ADI = " và các mục khác"
FRAG2 = dict(N8.FRAG2)
FRAG2.update({
    "hetusahetukādidukāni": low(_PT["Hetusahetukadukaṃ"]) + _ADI,                # termbase Hetusahetukadukādi
    "cūḷantaradukādi": D5.FRAG["cūḷantaradukaṃ"] + _ADI,
    "mahantaradukādi": D5.FRAG["mahantaradukaṃ"] + _ADI,                         # termbase mahantaradukādi
    "saññojanādigocchakaṃ": low(N4.GROUP_TITLES["Saññojanagocchakaṃ"]) + _ADI,   # termbase saññojanādigocchakāni
    "saññojanagocchakādi": low(N4.GROUP_TITLES["Saññojanagocchakaṃ"]) + _ADI,
    "upādānagocchakādi": low(N4.GROUP_TITLES["Upādānagocchakaṃ"]) + _ADI,
    "dassanenapahātabbadukādi": low(_PT["Dassanenapahātabbadukaṃ"]) + _ADI,
    "hetudukādi": low(_PT["Hetudukaṃ"]) + _ADI,
    "piṭṭhiduka": D5.FRAG["piṭṭhidukaṃ"], "piṭṭhidukaṃ": D5.FRAG["piṭṭhidukaṃ"],
})
for _t, _v in _PT.items():
    FRAG2.setdefault(low(_t), low(_v))
    FRAG2.setdefault(low(_t)[:-1], low(_v))                            # «Hetusahetukaduka-…»


def title_of(text):
    m = N8.TITLE_RE.fullmatch(text)
    if not m or low(m.group(2)) not in FRAG2 or low(m.group(3)) not in FRAG2:
        return None
    v = D.title_join(cap(FRAG2[low(m.group(2))]), FRAG2[low(m.group(3))])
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


TITLES = {
    # «Anulomapaccanīyapaṭṭhānaṃ niṭṭhitaṃ.»: 5-08's «Paccanīyapaṭṭhānaṃ» with termbase Anulomapaccanīyaṃ
    "Anulomapaccanīyapaṭṭhānaṃ": f"{S.BOOK_TITLE} trong chiều thuận rồi nghịch",
}

# =================================================================================================================
# Notes
# =================================================================================================================
_V = {t: (N4.POS[t].a.vi, N4.POS[t].b.vi) for t in N4.POS}
_VT = "nên được trình bày chi tiết"


def part(vi):
    return f"phần về những gì {vi}"                                   # termbase sappaccayasadisaṃ


NOTES_5_14 = {
    "(Sahetukasadisaṃ.)": f"(Giống như {part(_V[SA][0])}.)",             # termbase sappaccayasadisaṃ
    "(Lokiyasadisaṃ.)": f"(Giống như {part(_V['Lokiyadukaṃ'][0])}.)",
    "(Asaṅkhataṃ appaccayasadisaṃ.)":                               # = 5-12
        f"({cap(part(_V['Saṅkhatadukaṃ'][1]))} giống như {part(_V['Sappaccayadukaṃ'][1])}.)",
    "(Saṅkhataṃ sappaccayasadisaṃ)":                                # = 5-10
        f"({cap(part(_V['Saṅkhatadukaṃ'][0]))} giống như {part(_V['Sappaccayadukaṃ'][0])})",
    "(Lokiyadukasadisaṃ.)": f"(Giống như {low(_PT['Lokiyadukaṃ'])}.)",
    "(Sahetukadukasadisaṃ.)": f"(Giống như {low(_PT[SA])}.)",            # = 5-12
    "(Hetusahetukadukasadisaṃ.)": f"(Giống như {low(_PT['Hetusahetukadukaṃ'])}.)",
    "(saṃkhittaṃ. Nayavasena vitthāretabbaṃ)": f"(đã được tóm lược. {cap(_VT)} theo phương pháp)",   # nayā «phương pháp»
    "(Sabbattha pañhe saṃkhittaṃ.)": "(Ở mọi chỗ, các câu hỏi đã được tóm lược.)",
    "(Etena upāyena sabbattha vitthāretabbaṃ.)": f"(Theo phương pháp này, ở mọi chỗ {_VT}.)",
    "(sabbattha pañca.)": "(ở mọi chỗ đều có năm.)",
}
VOCAB = N3.G7.merge(D5.P09.citta_vocab(), {
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"\bHetuñceva sahetukaṃ hetuṃ\b", "Hetuñceva sahetukañca hetuṃ", "missing «ca» in «Hetuñceva sahetukaṃ hetuṃ» "
         "(^7-68-43), read as meant"),
        (r"\bĀsavañceva sāsavaṃ hetuñca\b", "Āsavañceva sāsavañca hetuñca", "missing «ca» in «Āsavañceva sāsavaṃ hetuñca» "
         "(^7-68-54), read as meant"),
    ],
    "INLINE_NOTES": dict(NOTES_5_14),
    "NOTES": {},
})
L_EVA = ("Nahetuṃ nadassanena pahātabbaṃ dhammaṃ paccayā nanahetu nanadassanena pahātabbo dhammo uppajjati hetupaccayā… "
         "tīṇimeva.")


def _eva(E, ctx):                                                     # «… tīṇimeva» «… chỉ có ba» (5-11 tīṇiyeva)
    out = E.tr_line(L_EVA.replace("tīṇimeva.", "tīṇi."), ctx)
    assert out.endswith("… có ba."), out
    return out[:-len("có ba.")] + "chỉ có ba."


LINES = {L_EVA: _eva}
POSITIVES = A9.used(POSITIVES, NAME, VOCAB["SLIPS"])
NEGATIVES = A9.used(NEGATIVES, NAME, VOCAB["SLIPS"])
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-14.md"
EXTRA = [
    ("Frames (5-09's engine) and hand-set lines (LINES)", [
        ("Hetuṃ sahetukaṃ dhammaṃ paṭicca nahetu nasahetuko dhammo", "«Tùy thuộc vào hiện tượng là gốc rễ, có gốc rễ mà hiện "
         "tượng không phải loại gốc rễ, không phải loại có gốc rễ …» (5-02's join; 5-08's negated categories, asserted)"),
        ("Nahetuṃ sahetukaṃ / Nahetuṃ ahetukaṃ dhammaṃ (first slot)", "«hiện tượng không phải là gốc rễ, có gốc rễ» / «… , "
         "không có gốc rễ» (5-02's join, user decision D8); «nahetu nasahetuko» (second slot) 5-08's negation"),
        ("… hetupaccayā… tīṇimeva. (^7-68-38)", "«… chỉ có ba.» (5-11 tīṇiyeva)"),
        ("Anulomapaccanīyapaṭṭhānaṃ niṭṭhitaṃ.", "«Các quan hệ điều kiện trong chiều thuận rồi nghịch đã hoàn tất.» (5-08's "
         "Paccanīyapaṭṭhānaṃ with termbase Anulomapaccanīyaṃ; no entry of its own)"),
    ]),
    ("Termbase gaps (reported)", [
        ("Sahetukasadisaṃ, Lokiyasadisaṃ", "«giống như phần về những gì có gốc rễ / thuộc thế gian» (as termbase "
         "sappaccayasadisaṃ)"),
        ("Nayavasena, pañhe", "no entries; «theo phương pháp» (the sample's nayā «phương pháp»), «các câu hỏi»"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("(Sabbattha pañhe saṃkhittaṃ.) (^7-68-81)", "«pañhe» read as the questions: «Ở mọi chỗ, các câu hỏi đã được tóm lược.» "
         "(review r12)"),
        ("Nahetuṃ lokuttaraṃ dhammaṃ paṭicca nahetu nalokuttaro (^7-68-13) and the like", "as written"),
        ("nanahetu naāsavavippayutto ceva nanoāsavo ca (^7-68-19); naanāsavo ceva nanoāsavo ca (^7-68-54)", "5-04's «vừa … vừa "
         "…» frame, as «nano ca āsavo» (user decision D9)"),
        ("naahetuko ceva nana ca hetu / nanahetu ca (^7-68-6, 43, 85)", "one frame «vừa … vừa …» (user decision D9)"),
        ("hetupaccayā ekaṃ… hetuyā dve (^7-68-49)", "no full stop before the count: «…, có một… » (as 5-04)"),
    ]),
]


def make_engine():
    E = A9.AnulomaPaccaniya("5-14", POSITIVES, NEGATIVES, VOCAB, name=NAME,
                            titles={**N4.titles(), **TITLES, **chapter_titles(NAME, title_of)}, lines=LINES)
    A9.check_titles(E, NAME)
    return E


def notes_md(E):
    return A9.ap_notes(E, NAME, "5-14-anulomapaccaniya-dukaduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-14", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
