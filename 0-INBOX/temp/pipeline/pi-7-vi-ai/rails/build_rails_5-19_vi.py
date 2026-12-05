"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-19-paccaniyanuloma-tikatika (the paccanīyānuloma triplet x triplet
categories: «Nakusalaṃ nasukhāya vedanāya sampayuttaṃ dhammaṃ paṭicca akusalo sukhāya vedanāya sampayutto dhammo …»).

Built on build_rails_5-18_vi (trip_frag) → 5-17 (the engine with note sentences) → 5-16 → 5-15 (the paccanīyānuloma
setter), importlib, read-only; 5-03's neg_both and 5-15's pos_both (5-01's tikatika order).

usage: python -I -X utf8 -B build_rails_5-19_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-19_vi.py --brief a b w (debug: Vietnamese lines a … b, cut to w characters)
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


B18 = _load("build_rails_5-18_vi.py", "build_rails_5_18_vi__19")     # (read-only)
B17, PN = B18.B17, B18.PN
N3, P = PN.N3, PN.P
_V = S.VARA
NAME = "5-19-paccaniyanuloma-tikatika.md"
TEXT = PN.pali_text(NAME)

# =================================================================================================================
# Members
# =================================================================================================================
OTHERS = [t for t in B17.ALL_T if t != "kusala"]
BLOCKS = ([("kusala", t) for t in OTHERS] + [(t, "kusala") for t in OTHERS]
          + [("sanidassana", t) for t in OTHERS if t != "sanidassana"])
MEMBERS, POSITIVES = [], []
for _a, _b in BLOCKS:
    MEMBERS += [N3.neg_both(x, y) for x in N3.NEG_TRIPLETS[_a] for y in N3.NEG_TRIPLETS[_b]]
    POSITIVES += [PN.pos_both(x, y) for x in PN.POS_TRIPLETS[_a] for y in PN.POS_TRIPLETS[_b]]
MEMBERS, POSITIVES = PN.occurring(MEMBERS, TEXT), PN.occurring(POSITIVES, TEXT)
PART_RE = re.compile(r"(\w+?)(?:ttika|ttikaṃ|ttikadvaya|ttikadvayaṃ|dittikāni)")


def tikatika_heading(text):
    """«1-17-18. Kusalattika-atītattikadvayaṃ» → «1-17-18. Bộ ba về thiện với cặp bộ ba về những gì thuộc quá khứ»;
    «17-18-1. Uppannādittikāni-kusalattikaṃ» → «… và các mục khác với …» (5-01's tikatika heading)."""
    m = re.fullmatch(r"(\d+(?:-\d+)*\.) (\w+)-(\w+)", text)
    if not m:
        return None
    vs = []
    for w in m.groups()[1:]:
        pm = PART_RE.fullmatch(w)
        v = pm and B18.trip_frag(w, pm.group(1))
        if not v:
            return None
        vs.append(v)
    return f"{m.group(1)} " + B18.D.title_join(cap(vs[0]), vs[1])


# =================================================================================================================
# Chapter 5-19-paccaniyanuloma-tikatika
# =================================================================================================================
_T = N3.BY_KEY
_tn = B17.tneg
_SIX = (f"{_V['Sahajātavāro']}, {low(_V['Paccayavāro'])}, {low(_V['Nissayavāro'])}, {low(_V['Saṃsaṭṭhavāro'])}, "
        f"{low(_V['Sampayuttavāro'])} và {low(_V['Pañhāvāro'])}")                                    # (5-08 _SIXA)
SENTENCES = {
    **B17.NOTE,
    "Hetuyā cha pañhā.": f"{cap(S.loc('hetu'))} có sáu câu hỏi.",
    "cha pañhā.": "có sáu câu hỏi.",
    "(Akusalāneva tīṇi.)": f"(Chỉ các thuật ngữ {PN.POS_BY_KEY['pos_kusala_akusala'].vi}, có ba.)",
    "(Cattāri gaṇitakena dve dve pañhā kātabbā.)":
        "(Bốn phần tính gộp, mỗi phần hai câu hỏi nên được làm.)",                    # user decision D10
    "(Naakusalaṃ naabyākataṃ natthi.)":                                              # the terms are missing (review r11)
        f"(Không có thuật ngữ {_tn('kusala_akusala').vi}, thuật ngữ {_tn('kusala_abyakata').vi}.)",
    "(Atītattikaṃ uppannattikasadisaṃ.)":
        f"({cap(_T['atita'].vi_title)} giống như {_T['uppanna'].vi_title}.)",
    "(Naanidassanasappaṭighanaabyākatamūlāni sattameva, dukamūlāni sattameva, sabbaṃ ekavīsatimeva.)":
        # termbase Abyākatamūlaṃ «chuỗi khởi đầu bằng thuật ngữ …» (review r12)
        f"(Các {B18._MX} {_tn(B17.ANS).vi}, {_tn('kusala_abyakata').vi} chỉ có bảy, các {B17.DUKAMULA} chỉ có bảy, "
        "tất cả chỉ có hai mươi mốt.)",
    "(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi pañhāvārampi vitthāretabbaṃ.)":
        f"({_SIX} cũng nên được trình bày chi tiết.)",
}
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]),
    "INLINE_NOTES": {},
    "NOTES": {},
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-19.md"
EXTRA = [
    ("Note sentences of the chapter (SENTENCES)", list(SENTENCES.items())),
    ("Unsure Pāli (translated as written)", [
        ("… ajjhattassa kusalassa dhammassa / bahiddhā kusalassa dhammassa (^7-73-23)", "the triplet words in the other "
         "order than the basis: kept in the Pāli order"),
        ("Nakusalaṃ naasaṃkiliṭṭhasaṃkilesikaṃ … abyākato asaṃkiliṭṭhaasaṃkilesiko (^7-73-8)", "as written (expected "
         "asaṃkiliṭṭhasaṃkilesiko)"),
        ("Nakusalaṃ naanidassanaappaṭighaṃ … abyākato anidassanasappaṭigho (^7-73-26)", "as written"),
        ("(Akusalāneva tīṇi.) (^7-73-8)", "«(Chỉ các thuật ngữ bất thiện, có ba.)»: please review"),
        ("(Cattāri gaṇitakena dve dve pañhā kātabbā.) (^7-73-27)", "«dve dve» distributive, as 5-04's «nava nava» (user decision "
         "D10)"),
        ("(… sattameva … sattameva …) (^7-73-48)", "sattameva read as satta eva (a number, not «seventh»), as ekavīsatimeva"),
        ("(Naakusalaṃ naabyākataṃ natthi.) (^7-73-43)", "two categories with no «ca»: kept with the comma"),
    ]),
]


def make_engine():
    E = B17.Sentences("5-19", MEMBERS, VOCAB, name=NAME, titles=PN.pn_titles(NAME, tikatika_heading),
                      positives=POSITIVES, sentences=SENTENCES)
    PN.check_titles(E, NAME)
    return E


def notes_md(E):
    return PN.pn_notes(E, NAME, "5-19-paccaniyanuloma-tikatika", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-19", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
