"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-17-paccaniyanuloma-dukatika (the paccanīyānuloma pair x triplet
categories: «Nahetuṃ nakusalaṃ dhammaṃ paccayā hetu kusalo dhammo …»).

Built on build_rails_5-16_vi (members of both roles) and build_rails_5-15_vi (the paccanīyānuloma setter), importlib,
read-only; 5-03's neg_both and 5-15's pos_both (4-02's join «, »). Exposed for 5-18 … 5-20: Sentences (the engine with a
table of note sentences written without brackets), SENT, combos, mixed, NOTE (note strings of the family), FRAG17,
dukatika_heading, neg_start / thing (a category named in a note).

usage: python -I -X utf8 -B build_rails_5-17_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-17_vi.py --brief a b w (debug: Vietnamese lines a … b, cut to w characters)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

cap, low = S.cap, S.low
PE = S.PE


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


B16 = _load("build_rails_5-16_vi.py", "build_rails_5_16_vi__17")     # members of both roles (read-only)
PN = B16.PN
N5, N4, N3, D, D5, P = PN.N5, PN.N4, PN.N3, PN.D, PN.D5, PN.P
NEG, POSM = B16.NEG, B16.POSM
_V = S.VARA


# =================================================================================================================
# The engine: note sentences written without brackets
# =================================================================================================================
SENT = {   # shared note sentences (5-17 … 5-20); gaṇitakena «khi tính gộp» (user decision D10); -yeva «chỉ» (termbase)
    "Gaṇitakena tīṇi pañhā.": "Khi tính gộp có ba câu hỏi.",
    "Gaṇitakena tīṇi.": "Khi tính gộp có ba.",
    "gaṇitakena tīṇi.": "khi tính gộp có ba.",
    "tīṇiyeva.": "chỉ có ba.",
}


class Sentences(PN.Paccaniyanuloma):
    """5-15's engine; sentences = {a Pāli note sentence as written: Vietnamese}: the rest of the line before and after it
    is translated by the frames."""

    def __init__(self, *a, sentences=None, **k):
        self.sentences = {**SENT, **(sentences or {})}
        super().__init__(*a, **k)

    def norm_pali(self, t):
        """The note sentences keep their Pāli words (no member rewriting), as the notes in brackets do."""
        hits = [s for s in sorted(self.sentences, key=len, reverse=True) if s in t]
        if not hits:
            return super().norm_pali(t)
        a, b = t.split(hits[0], 1)
        return (self.norm_pali(a) if a.strip() else a) + hits[0] + (self.norm_pali(b) if b.strip() else b)

    # «… dhammassa ārammaṇapaccayena paccayo… ārammaṇe nava.»: a count after a cut Pañhāvāra sentence
    PANHA_COUNT = re.compile(r"(.*paccayena paccayo…) ((?:ārammaṇe|hetuyā|adhipatiyā) (\w+)\b.*)")

    def tr_line(self, p, ctx):
        if p.startswith("#"):
            return super().tr_line(p, ctx)
        for s in sorted(self.sentences, key=len, reverse=True):
            if s in p:
                self.fired["note sentence (explicit table)"] += 1
                a, b = p.split(s, 1)
                out = self.tr_line(a.strip(), ctx) + " " if a.strip() else ""
                out += self.sentences[s]
                pm = re.match(r"(?:…pe…|[.…])+", b)                  # the Pāli's own stop or cut after the note
                if pm:
                    out += pm.group(0).replace("…pe…", PE)
                    b = b[pm.end():]
                if b.strip():
                    rest = b.strip() if re.fullmatch(r"\^\S+", b.strip()) else self.tr_line(b.strip(), ctx)
                    # after a cut the count goes on in lower case, as the shared engine's «(Đã được tóm lược.)… trường
                    # hợp …»
                    out += " " + (low(rest) if out.endswith(PE) else rest)
                return out
        m = self.PANHA_COUNT.fullmatch(p.replace("…pe…", PE))
        if m and m.group(3) in S.PALI_NUM:
            self.fired["count after a cut Pañhāvāra sentence"] += 1
            return self.tr_line(m.group(1), ctx).rstrip() + " " + low(self.tr_line(cap(m.group(2)), ctx))
        return super().tr_line(p, ctx)


# =================================================================================================================
# Combined categories of both roles
# =================================================================================================================
def combos(pairs, trips, first="pair"):
    """(negated, positive) combined members: every pair member x every triplet member."""
    neg, pos = [], []
    for t in pairs:
        for pm in NEG[t]:
            for tk in trips:
                for tm in N3.NEG_TRIPLETS[tk]:
                    neg.append(N3.neg_both(pm, tm) if first == "pair" else N3.neg_both(tm, pm))
        for pm in POSM[t]:
            for tk in trips:
                for tm in PN.POS_TRIPLETS[tk]:
                    pos.append(PN.pos_both(pm, tm) if first == "pair" else PN.pos_both(tm, pm))
    return neg, pos


def variant_pm(key, like, forms):
    """A member written otherwise in the Pāli: the same Vietnamese as `like`, other surfaces."""
    mb = P.PM(key, "x" + key, like.vi, forms, slot_only=True)
    mb.pos_vi = getattr(like, "pos_vi", like.vi)
    return mb


def mixed(key, a, b):
    """A category of the positive slot with a negated word, as the Pāli writes it («naaniyyāniko kusalo»)."""
    return PN.pos_both(a, b, key=f"mix_{key}")


def tneg(key):
    return next(mb for ms in N3.NEG_TRIPLETS.values() for mb in ms if mb.key == "na" + key)


def npair(title, side):
    return N4.neg_of(title, side)


_HSA = next(mb for mb in NEG["Hetusahetukadukaṃ"] if mb.key == "nahetusahetuka_a")
_HSB = next(mb for mb in NEG["Hetusahetukadukaṃ"] if mb.key == "nahetusahetuka_b")
# «nahetu ceva naahetuko nakusalo ca naahetuko ceva nanahetu nakusalo ca dhammā» (^7-71-6): the members' own «ca» not
# written before the «ca» of the list
HS_A2 = variant_pm("nahs_a2", _HSA, {"o": ["nahetu ceva naahetuko"]})
HS_B2 = variant_pm("nahs_b2", _HSB, {"o": ["naahetuko ceva nanahetu"]})
# «hetussa ceva sahetukassa kusalassa ca» (^7-71-6): the same in the positive list
HS_P2 = PN.pos_slot("hs_a2", N4.POS["Hetusahetukadukaṃ"].a.vi, {"assa": ["hetussa ceva sahetukassa"]})
# «Nocittaṃ» (^7-71-29 …) = the negated citta (5-04 «Nacittaṃ»; «no-» as Noāsavaṃ, termbase)
NOCITTA = N3.neg_pair_member("citta_no", N4.POS["Cittadukaṃ"].a, prefixes=("no",))
# «sāsavo ceva noāsavo ca kusalo» (^7-71-20): the positive pair member, 3-03's «A nhưng không phải là B» (decision D9)
SA_NO = PN.pos_slot("sasava_noasava", f"{N4.POS['Sāsavadukaṃ'].a.vi} nhưng {N4.POS['Āsavadukaṃ'].b.vi}",
                    {"o": ["sāsavo ceva noāsavo ca"]})

# =================================================================================================================
# Headings
# =================================================================================================================
_PT = N4.PAIR_TITLES
_MORE = " và các mục khác"
FRAG17 = {k: v for k, v in D5.FRAG.items() if k.endswith(("duka", "gocchaka"))}
FRAG17.update({
    "sahetukādidukāni": low(_PT["Sahetukadukaṃ"]) + _MORE,                      # termbase
    "cūḷantaradukāni": "các " + D5.FRAG["cūḷantaraduka"],                        # termbase, plural (review r11)
    "mahantaradukāni": "các " + D5.FRAG["mahantaraduka"],
    "mahantaradukādi": D5.FRAG["mahantaraduka"] + _MORE,                        # termbase
    "saññojanādichagocchakāni": low(B16.GROUP_HEADS["Saññojanādichagocchakāni"]),
    "upādānadukādi": low(_PT["Upādānadukaṃ"]) + _MORE, "kilesadukādi": low(_PT["Kilesadukaṃ"]) + _MORE,
    "piṭṭhidukāni": "các " + D5.FRAG["piṭṭhiduka"], "piṭṭhidukādi": D5.FRAG["piṭṭhiduka"] + _MORE,   # termbase Piṭṭhidukāni
    "sappaccayadukādi": low(_PT["Sappaccayadukaṃ"]) + _MORE,
    "āsavasāsavadukādi": low(_PT["Āsavasāsavadukaṃ"]) + _MORE,
})
HEAD_RE = re.compile(r"(\d+(?:-\d+)*\.) (\w+)-(\w+?)ttikaṃ")


def dukatika_heading(text):
    """«20-54-1. Saññojanādichagocchakāni-kusalattikaṃ» → «20-54-1. Sáu nhóm: nhóm về xiềng xích và các mục khác, cùng
    với bộ ba về thiện» (5-05's dukatika heading; title_join)."""
    m = HEAD_RE.fullmatch(text)
    if not m or low(m.group(2)) not in FRAG17 or low(m.group(3)) not in N5.TRIP_FRAG:
        return None
    return f"{m.group(1)} " + D.title_join(cap(FRAG17[low(m.group(2))]), N5.TRIP_FRAG[low(m.group(3))])


# =================================================================================================================
# Chapter 5-17-paccaniyanuloma-dukatika
# =================================================================================================================
NAME = "5-17-paccaniyanuloma-dukatika.md"
TEXT = PN.pali_text(NAME)
ALL_P = list(N4.NEG_PAIRS)
ALL_T = [t.key for t in N3.TRIPLETS]
_n1, _p1 = combos(["Hetudukaṃ"], ALL_T)
_n2, _p2 = combos([t for t in ALL_P if t != "Hetudukaṃ"], ["kusala", "sanidassana"])
_KUS = N3.NEG_TRIPLETS["kusala"]
MEMBERS = _n1 + _n2 + [N3.neg_both(x, tm) for x in (HS_A2, HS_B2) for tm in _KUS]
MEMBERS += [N3.neg_both(NOCITTA, tm) for tk in ("kusala", "sanidassana") for tm in N3.NEG_TRIPLETS[tk]]
POSITIVES = _p1 + _p2 + [PN.pos_both(x, tm) for x in (HS_P2, SA_NO) for tm in PN.POS_TRIPLETS["kusala"]]
_PK = {mb.tm.key: mb for mb in PN.POS_TRIPLETS["kusala"]}
_PS = {mb.tm.key: mb for mb in PN.POS_TRIPLETS["sanidassana"]}
POSITIVES += [
    mixed("naaniyyanika_kusala", npair("Niyyānikadukaṃ", "b"), _PK["kusala"]),             # ^7-71-58
    # «na-» for «a-» in the positive slot: the pair's second member (^7-70-24 acetasiko; review r11)
    PN.pos_both(PN.pos_slot("nacetasika", N4.POS["Cetasikadukaṃ"].b.vi, {"o": ["nacetasiko"]}), _PS["san"]),    # ^7-71-107
    PN.pos_both(PN.pos_slot("nasappitika", N4.POS["Sappītikadukaṃ"].b.vi, {"o": ["nasappītiko"]}), _PS["san"]),  # ^7-71-127
]
MEMBERS, POSITIVES = PN.occurring(MEMBERS, TEXT), PN.occurring(POSITIVES, TEXT)


def nv(pair, side, tkey):
    """The negated combined category named in a note: «không phải loại gốc rễ, không phải loại …»."""
    return f"{npair(pair, side).vi}, {tneg(tkey).vi}"


ANS, ANA, SAN = "sanidassana_ans", "sanidassana_ana", "sanidassana_san"
MULA = MULAM = "chuỗi khởi đầu bằng hiện tượng"    # termbase Upādinnamūlake; Abyākatamūlaṃ «chuỗi khởi đầu bằng …» (r11)
DUKAMULA = "chuỗi khởi đầu bằng hai thành phần gộp lại"    # user decision D13 (duka: two parts, not a matrix pair)
_SAN = "đã được tóm lược"
_ANS_P = PN.POS_BY_KEY["pos_" + ANS].vi
_AAS = low(_PT["Āsavaāsavasampayuttadukaṃ"])
_ASA = next(mb for mb in NEG["Āsavasāsavadukaṃ"] if mb.key.endswith("_a")).vi
_AVS = next(mb for mb in NEG["Āsavavippayuttasāsavadukaṃ"] if mb.key.endswith("_a")).vi


def mule(x, tail="cũng chỉ có ba"):
    return f"(Trong {MULA} {x} {tail}.)"


NOTE = {   # note sentences the combined paccanīyānuloma chapters share (pañhā kātabbā «câu hỏi nên được làm», 4-01)
    "(Sabbattha nava pañhā.)": "(Ở mọi chỗ đều có chín câu hỏi.)",                              # (4-01)
    "(saṃkhittaṃ, nava pañhā)": f"({_SAN}, chín câu hỏi)",
    "(saṃkhittaṃ, nava pañhā kātabbā)": f"({_SAN}, chín câu hỏi nên được làm)",
    "(Nava pañhā kātabbā.)": "(Chín câu hỏi nên được làm.)",                                     # (4-01)
    "(Nava pañhā saṃkhittaṃ.)": f"(Chín câu hỏi {_SAN}.)",
    "(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi vitthāretabbaṃ.)":
        f"({D._FIVE} cũng nên được trình bày chi tiết.)",
}
SENTENCES = {
    **NOTE,
    "Naasaṅkhataṃ": f"Phần về những gì {npair('Saṅkhatadukaṃ', 'b').vi}",                       # ^7-71-11 (bare)
    "(sappaccayadukasadisaṃ)": f"(giống như {low(_PT['Sappaccayadukaṃ'])})",                     # termbase
    "(Dukamūlakaṃ ekaṃ.)": f"({cap(DUKAMULA)} có một.)",
    "(Dukamūlaṃ ekaṃ saṃkhittaṃ, sabbattha tīṇi.)":
        f"({cap(DUKAMULA)} có một {_SAN}, ở mọi chỗ đều có ba.)",
    "(Āsavaāsavasampayuttadukaṃ natthi.)": f"(Không có {_AAS}.)",
    "(Āsavaāsavasampayuttaduke pañhā na labbhati.)": f"(Trong {_AAS} không thể có câu hỏi.)",
    "(Naakusale tīṇi. Naabyākate tīṇi. Saṃkhittaṃ.)":
        f"(Ở thuật ngữ {tneg('kusala_akusala').vi} có ba. Ở thuật ngữ {tneg('kusala_abyakata').vi} có ba. {cap(_SAN)}.)",
    "Nahetu nadukkhāya vedanāya sampayuttamūlaṃ tīṇiyeva.":
        f"{cap(MULAM)} {nv('Hetudukaṃ', 'a', 'vedana_dukkha')} chỉ có ba.",
    "(Ajjhattattiko na labbhati paṭiccavārādīsu.)":
        f"(Không thể có {N3.BY_KEY['ajjhatta'].vi_title} trong {PN.K.TB_PATICCADI}.)",
    "(Ajjhattabahiddhārammaṇaṃ natthi.)":                                             # the term is missing (review r11)
        "(Không có thuật ngữ có đối tượng ở nơi bản thân và ở bên ngoài bản thân.)",            # pi-1
    "(Anidassanasappaṭighe tīṇiyeva.)": f"(Ở thuật ngữ {_ANS_P} chỉ có ba.)",
    "(Nahetunaanidassanasappaṭighamūlepi tīṇiyeva.)": mule(nv("Hetudukaṃ", "a", ANS)),
    "(Nasahetukanaanidassanasappaṭighamūlepi tīṇiyeva.)": mule(nv("Sahetukadukaṃ", "a", ANS)),
    "(Nahetusampayuttaṃ nasanidassanasappaṭighaṃ sahetukadukasadisaṃ. Tīṇi pañhā. Hetusahetukaduke ca "
    "hetuhetusampayuttaduke ca pañhā no labbhati.)":
        f"(Phần về những gì {nv('Hetusampayuttadukaṃ', 'a', SAN)} giống như {low(_PT['Sahetukadukaṃ'])}. Ba câu hỏi. "
        f"Trong {low(_PT['Hetusahetukadukaṃ'])} và trong {low(_PT['Hetuhetusampayuttadukaṃ'])} không thể có câu hỏi.)",
    "(Naappaccayanaanidassanaappaṭighamūlepi ekameva.)":
        mule(nv("Sappaccayadukaṃ", "b", ANA), "cũng chỉ có một"),
    "(Nasaṅkhataṃ nasappaccayasadisaṃ.)":                    # termbase sappaccayasadisaṃ «giống như phần về những gì …»
        f"(Phần về những gì {npair('Saṅkhatadukaṃ', 'a').vi} giống như phần về những gì "
        f"{npair('Sappaccayadukaṃ', 'a').vi}.)",
    "(Gaṇitakena gaṇetabbā tīṇi pañhā.)": "(Khi tính gộp, nên đếm ba câu hỏi.)",
    "(tīṇiyeva pañhā kātabbā)": "(chỉ ba câu hỏi nên được làm)",
    "(purimanayena tīṇi pañhā)": "(theo phương pháp trước có ba câu hỏi)",                       # termbase
    "Nakenaci viññeyyaṃ naanidassanasappaṭighassa purimasadisaṃ navapañhaṃ kātabbaṃ.":
        f"Đối với hiện tượng {nv('Kenaciviññeyyadukaṃ', 'a', ANS)}, chín câu hỏi nên được làm giống như phần trước.",
    "Nakenaci viññeyyaṃ naanidassanaappaṭighamūlassa navapañhameva.":
        f"Đối với {MULA} {nv('Kenaciviññeyyadukaṃ', 'a', ANA)}, chỉ có chín câu hỏi.",
    "(Nasāsavaṃ naanidassanasappaṭighamūlassa purimanayena tīṇi pañhā.)":
        f"(Đối với {MULA} {nv('Sāsavadukaṃ', 'a', ANS)}, theo phương pháp trước có ba câu hỏi.)",
    "(Naāsavasampayuttanaanidassanasappaṭighamūle tīṇiyeva.)":
        mule(nv("Āsavasampayuttadukaṃ", "a", ANS), "chỉ có ba"),
    "(Naāsavañceva naanāsavaṃ naanidassanasappaṭighamūlepi purimanayena tīṇiyeva.)":
        mule(f"{_ASA}, {tneg(ANS).vi}", "cũng theo phương pháp trước chỉ có ba"),
    "(Āsavavippayuttanasāsavanaanidassanasappaṭighamūlepi purimanayeneva tīṇi pañhā.)":
        mule(f"{_AVS}, {tneg(ANS).vi}", "cũng chính theo phương pháp trước có ba câu hỏi"),
    "(Cittasamuṭṭhānarūpeneva tīṇi, saṃkhittaṃ.)":
        f"(Chỉ bằng vật chất do tâm sinh ra có ba, {_SAN}.)",                        # termbase Cittasamuṭṭhānarūpameva
}
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"paṭicca lokiyo anidassanasappaṭigho…", "paṭicca lokiyo anidassanasappaṭigho dhammo…",
         "the noun dhammo cut off before «…» (^7-71-92), said in Vietnamese"),
    ],
    "INLINE_NOTES": {},
    "NOTES": {},
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-17.md"
EXTRA = [
    ("Note sentences of the chapter (SENT, NOTE, SENTENCES)", list({**SENT, **SENTENCES}.items())),
    ("Termbase notes (reported)", [
        ("gaṇitakena", "«khi tính gộp» (user decision D10; no entry, no commentary)"),
        ("dukamūlaṃ / dukamūlakaṃ", "«chuỗi khởi đầu bằng hai thành phần gộp lại» (user decision D13; no entry)"),
        ("Xmūle / Xmūlassa", "«chuỗi khởi đầu bằng hiện tượng X» (termbase Upādinnamūlake, Abyākatamūle; review r11)"),
        ("navapañhaṃ", "«chín câu hỏi» (termbase pañhā «câu hỏi»)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Nahetuṃ nakusalaṃ dhammaṃ paccayā nahetu kusalo … (^7-71-1)", "nahetu by slot: basis «không phải loại gốc rễ», "
         "positive «không phải là gốc rễ» (APPROVED §6)"),
        ("Nahetu ceva naahetuko nakusalo ca naahetuko ceva nanahetu nakusalo ca dhammā (^7-71-6)", "the members' own «ca» "
         "not written before the list's «ca»: the same members"),
        ("sāsavo ceva noāsavo ca kusalo (^7-71-20)", "the positive pair «… nhưng …» as «sāsavo ceva no ca āsavo» in the "
         "next lines (user decision D9)"),
        ("naaniyyāniko kusalo (^7-71-58) in the positive slot", "a negated word as written (expected aniyyāniko): «không "
         "phải loại …» (user decision D15)"),
        ("nacetasiko (^7-71-107), nasappītiko (^7-71-127) in the positive slot", "= acetasiko, appītiko: the pair's second "
         "member (review r11)"),
        ("Nocittaṃ (^7-71-29, ^7-71-106), Nocittasamuṭṭhānaṃ, Noāsavaṃ … as a basis", "the negated category («no-»)"),
        ("…upādā sanidassanasappaṭigho (^7-71-117), cittasamuṭṭhāno (^7-71-110), kāmāvacaro (^7-71-131)", "as written"),
        ("Naāsavañceva naanāsavaṃ naanidassana… (^7-71-97, note)", "naanāsavaṃ = naanāsavañca (as 5-08)"),
        ("(3) …Hetuyā tīṇi. (^7-71-12)", "a cut after the case count: kept"),
    ]),
]


def make_engine():
    E = Sentences("5-17", MEMBERS, VOCAB, name=NAME, titles=PN.pn_titles(NAME, dukatika_heading),
                  positives=POSITIVES, sentences=SENTENCES)
    PN.check_titles(E, NAME)
    return E


def notes_md(E):
    return PN.pn_notes(E, NAME, "5-17-paccaniyanuloma-dukatika", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-17", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
