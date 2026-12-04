"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-18-paccaniyanuloma-tikaduka (the paccanīyānuloma triplet x pair
categories: «Nakusalaṃ nahetuṃ dhammaṃ paṭicca akusalo hetu dhammo …»).

Built on build_rails_5-17_vi (the engine with note sentences, combos), 5-16 (members of both roles) and 5-15 (the
paccanīyānuloma setter), importlib, read-only; 5-03's neg_both and 5-15's pos_both with the triplet word first (4-15's
order). Exposed: tikaduka_heading, FRAG18, HHN (the «nana ca hetuṃ» member of the hetuhetusampayutta pair).

usage: python -I -X utf8 -B build_rails_5-18_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-18_vi.py --brief a b w (debug: Vietnamese lines a … b, cut to w characters)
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


B17 = _load("build_rails_5-17_vi.py", "build_rails_5_17_vi__18")     # (read-only)
B16, PN = B17.B16, B17.PN
N5, N4, N3, D, D5, P = PN.N5, PN.N4, PN.N3, PN.D, PN.D5, PN.P
_V = S.VARA
_PT = N4.PAIR_TITLES
NAME = "5-18-paccaniyanuloma-tikaduka.md"
TEXT = PN.pali_text(NAME)

# =================================================================================================================
# Members
# =================================================================================================================
ALL_P, ALL_T = B17.ALL_P, B17.ALL_T
npair = B17.npair
# «nahetuvippayuttañceva nana ca hetuṃ» (^7-72-61): 5-08's «nana ca» frame for the hetuhetusampayutta pair
HHN = N3.neg_ceva_noca("hetuhetusampayutta_n", npair("Hetusampayuttadukaṃ", "b"), P.HETU, P.NAHETU.vi, noca="nana ca")
# «naahetukañceva na ca hetuṃ» (^7-72-6): the second part with one «na» only: «không phải là gốc rễ» as written, in the
# frame «vừa … vừa …» of the negated members (user decision D9)
HS_NA = N3.neg_ceva_noca("hetusahetuka_na", npair("Sahetukadukaṃ", "b"), P.HETU, P.NAHETU.vi, noca="na ca")
HS_NA.vi = f"vừa {npair('Sahetukadukaṃ', 'b').vi} vừa {P.NAHETU.vi}"
HS_NA.pos_vi = HS_NA.vi
# «nanasanidassano … nasanidassanassa» (^7-72-64) = naanidassano … anidassanassa (the pair's second member, «na-» for
# «a-»): read as 5-02 / 5-04 read nakenaci viññeyya
SAN_N = B17.variant_pm("nanasanidassana", npair("Sanidassanadukaṃ", "b"),
                       {e: ["nanasanidassan" + e] for e in N3.SLOT_ENDS})
SAN_P = PN.pos_slot("nasanidassana_w", N4.POS["Sanidassanadukaṃ"].b.vi, {e: ["nasanidassan" + e] for e in N3.SLOT_ENDS})

_n1, _p1 = B17.combos(ALL_P, ["kusala", "sanidassana"], first="trip")
_n2, _p2 = B17.combos(["Hetudukaṃ"], [t for t in ALL_T if t not in ("kusala", "sanidassana")], first="trip")
MEMBERS, POSITIVES = _n1 + _n2, _p1 + _p2
for _tk in ("kusala", "sanidassana"):
    for _tm in N3.NEG_TRIPLETS[_tk]:
        MEMBERS += [N3.neg_both(_tm, x) for x in (HHN, HS_NA, SAN_N, B17.NOCITTA)]
    for _tm in PN.POS_TRIPLETS[_tk]:
        POSITIVES.append(PN.pos_both(_tm, SAN_P))
MEMBERS, POSITIVES = PN.occurring(MEMBERS, TEXT), PN.occurring(POSITIVES, TEXT)

# =================================================================================================================
# Headings
# =================================================================================================================
_MORE = " và các mục khác"
FRAG18 = {low(t): low(v) for t, v in _PT.items()}
FRAG18.update({
    "hetusahetukādidukāni": low(_PT["Hetusahetukadukaṃ"]) + _MORE,
    "hetusampayuttādidukāni": low(_PT["Hetusampayuttadukaṃ"]) + _MORE,                  # (5-06)
    "cūḷantaradukāni": "các " + D5.FRAG["cūḷantaraduka"],                                # termbase, plural (review r11)
    "mahantaradukāni": "các " + D5.FRAG["mahantaraduka"],
    "āsavagocchakaṃ": D5.FRAG["āsavagocchakaṃ"], "āsavagocchakāni": D5.FRAG["āsavagocchakaṃ"],    # termbase
    "saññojanādigocchakāni": low(N4.GROUP_TITLES["Saññojanagocchakaṃ"]) + _MORE,         # termbase
    "upādānādidukāni": low(_PT["Upādānadukaṃ"]) + _MORE, "kilesādidukāni": low(_PT["Kilesadukaṃ"]) + _MORE,
    "piṭṭhidukāni": "các " + D5.FRAG["piṭṭhiduka"],                                          # termbase
})
HEAD_RE = re.compile(r"(\d+(?:-\d+)*\.) (\w+?)(?:ttika|ttikadvaya|dittikāni)-(\w+)")


def trip_frag(text, st):
    """The first fragment of a triplet heading: «Kusalattika», «Vitakkādittikāni», «Atītattikadvaya»."""
    st = low(st)
    if "ādittikāni" in text:
        st = st[:-1] if st.endswith("ā") else st
        k = PN.T5.HEAD_SHORT.get(st) or PN.T5.HEAD_SHORT.get(st + "a") or PN.T5.HEAD_SHORT.get(st + "ā")
        return k and N3.BY_KEY[k].vi_title + _MORE
    k = PN.T5.HEAD_SHORT.get(st)
    if not k:
        return None
    return ("cặp " if "ttikadvaya" in text else "") + N3.BY_KEY[k].vi_title


def tikaduka_heading(text):
    """«6-11-1. Vitakkādittikāni-hetudukaṃ» → «6-11-1. Bộ ba về sự hướng tâm và các mục khác với bộ đôi về gốc rễ»;
    «18-19-1. Atītattikadvaya-hetudukaṃ» → «Cặp bộ ba về những gì thuộc quá khứ với …» (4-15's / 5-06's heading)."""
    m = HEAD_RE.fullmatch(text)
    if not m or low(m.group(3)) not in FRAG18:
        return None
    f = trip_frag(text, m.group(2))
    return f and f"{m.group(1)} " + D.title_join(cap(f), FRAG18[low(m.group(3))])


# =================================================================================================================
# Chapter 5-18-paccaniyanuloma-tikaduka
# =================================================================================================================
_SAN = B17._SAN
_MX = "chuỗi khởi đầu bằng thuật ngữ"                   # termbase Abyākatamūle
_P1 = "hứ nhất khi tính gộp có một, thứ hai khi tính gộp có một"        # gaṇitakena: user decision D10
_AP = N4.POS["Pariyāpannadukaṃ"].b.vi
SENTENCES = {
    **B17.NOTE,
    "(Sahetukasadisaṃ.)": f"(Giống như phần về những gì {N4.POS['Sahetukadukaṃ'].a.vi}.)",    # termbase sappaccayasadisaṃ
    "(Ahetukasadisaṃ, saṃkhittaṃ.)": f"(Giống như phần về những gì {N4.POS['Sahetukadukaṃ'].b.vi}, {_SAN}.)",
    "(Naakusale dve, naabyākate dve. Paṭhamaṃ gaṇitakena ekaṃ, dutiyaṃ gaṇitakena ekaṃ, tatiyaṃ gaṇitakena ekaṃ, "
    "sabbattha nava pañhā.)":
        f"(Ở thuật ngữ {B17.tneg('kusala_akusala').vi} có hai, ở thuật ngữ {B17.tneg('kusala_abyakata').vi} có hai. "
        f"T{_P1}, thứ ba khi tính gộp có một, ở mọi chỗ đều có chín câu hỏi.)",
    "(Gaṇitakena tīṇi pañhā.)": "(Khi tính gộp có ba câu hỏi.)",
    "(Saṅkhataṃ sappaccayasadisaṃ.)":
        f"(Phần về những gì {N4.POS['Saṅkhatadukaṃ'].a.vi} giống như phần về những gì "
        f"{N4.POS['Sappaccayadukaṃ'].a.vi}.)",
    "(Nava pañhā kātabbā).": "(Chín câu hỏi nên được làm).",
    "(Cha pañhā kātabbā.)": "(Sáu câu hỏi nên được làm.)",
    "(Akusalamūle dve, dukamūle dve.)":
        f"(Trong {_MX} {PN.POS_BY_KEY['pos_kusala_akusala'].vi} có hai, trong {B17.DUKAMULA} có hai.)",
    "(apariyāpannasadisaṃ cha pañhā)": f"(giống như phần về những gì {_AP}, sáu câu hỏi)",
    "(dutiyaṃ gaṇitakena tīṇi)": "(thứ hai khi tính gộp có ba)",
    "(dve pañhāyeva)": "(chỉ có hai câu hỏi)",
    "(dveyeva. Paṭhamaṃ gaṇitakena ekaṃ, dutiyaṃ gaṇitakena ekaṃ, tatiyaṃ gaṇitakena ekaṃ kātabbaṃ.)":
        f"(chỉ có hai. T{_P1}, thứ ba khi tính gộp, một nên được làm.)",
    "(Nahetu nanahetu ovattā, tīṇi mūlāni, ekavīsati pañhā kātabbā.)":            # termbase ovattā «được đảo lại»
        f"(Thuật ngữ {npair('Hetudukaṃ', 'a').vi} và thuật ngữ {npair('Hetudukaṃ', 'b').vi} được đảo lại, ba chuỗi "
        "khởi đầu, hai mươi mốt câu hỏi nên được làm.)",
    "(Sahajātavārampi paṭiccavārasadisaṃ vitthāretabbaṃ.)":
        f"({_V['Sahajātavāro']} cũng nên được trình bày chi tiết giống như {low(_V['Paṭiccavāro'])}.)",
}
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]),
    "INLINE_NOTES": {},
    "NOTES": {},
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-18.md"
EXTRA = [
    ("Note sentences of the chapter (SENTENCES)", list(SENTENCES.items())),
    ("Unsure Pāli (translated as written)", [
        ("Nakusalaṃ naahetukañceva na ca hetuṃ dhammaṃ (^7-72-6)", "one «na» in the second part (5-05 «nana ca hetu»): "
         "«vừa không phải loại không có gốc rễ vừa không phải là gốc rễ» (the frame of user decision D9)"),
        ("Nakusalaṃ nahetuvippayuttañceva nanahetuñca dhammaṃ (^7-72-7)", "the «ceva … ca» frame (5-04): «vừa … vừa …»"),
        ("Naanidassanaappaṭigho nanasanidassano dhammo anidassanaappaṭighassa nasanidassanassa dhammassa (^7-72-64)",
         "nasanidassana read as anidassana (the pair's second member): «không phải loại không thấy được», «không thấy "
         "được»; a reading «không phải loại thấy được» is possible: please review"),
        ("nakenaci viññeyyo (^7-72-68) = kenaci naviññeyyo (5-02, 5-04)", "«không thể được một loại thức nào đó nhận biết»"),
        ("Nakusalaṃ nakenaci naviññeyyaṃ … akusalo kenaci viññeyyo (^7-72-15)", "kenaci viññeyyo as written"),
        ("Nakusalaṃ naaraṇañca naabyākataṃ naaraṇañca dhammaṃ (^7-72-36)", "as written (the family's pattern elsewhere "
         "has naakusala with naabyākata)"),
        ("^7-72-67, lines 3 and 4", "the same sentence twice: kept"),
        ("(Akusalamūle dve, dukamūle dve.) (^7-72-32)", "akusala- without «na»: «thuật ngữ bất thiện» as written"),
        ("(Nahetu nanahetu ovattā, tīṇi mūlāni, ekavīsati pañhā kātabbā.) (^7-72-57)", "termbase ovattā «được đảo lại»; "
         "please review"),
        ("1-55-92. / 1-93. … (heading numbers)", "kept"),
    ]),
]


def make_engine():
    E = B17.Sentences("5-18", MEMBERS, VOCAB, name=NAME, titles=PN.pn_titles(NAME, tikaduka_heading),
                      positives=POSITIVES, sentences=SENTENCES)
    PN.check_titles(E, NAME)
    return E


def notes_md(E):
    return PN.pn_notes(E, NAME, "5-18-paccaniyanuloma-tikaduka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-18", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
