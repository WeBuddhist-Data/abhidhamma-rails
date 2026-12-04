"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-07-paccaniya-tikatika (the paccanīya triplet x triplet categories:
«Nakusalaṃ nasukhāya vedanāya sampayuttaṃ dhammaṃ paṭicca …»).

Built on build_rails_5-03_vi (Paccaniya, neg_both, as_pm, NEG_TRIPLETS) and build_rails_5-05_vi (the triplet heading
fragments TRIP_FRAG), importlib and read-only. The combination is 5-03's neg_both in the Pāli order (5-01's «<first>,
<second>» with each member negated). Exposed: tikatika_title, TRIPLET_PAIRS.

usage: python -I -X utf8 -B build_rails_5-07_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-07_vi.py --brief a b w (debug: Vietnamese lines a … b, cut to w characters)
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


N5 = _load("build_rails_5-05_vi.py", "build_rails_5_05_vi__n7")       # heading fragments (read-only)
N3 = N5.N3
P, D, K, T5 = N3.P, N3.D, N3.K, N3.T5
NAME = "5-07-paccaniya-tikatika.md"

# =================================================================================================================
# Combined negated categories (triplet x triplet)
# =================================================================================================================
ALL_T = N5.ALL_T
TRIPLET_PAIRS = ([("kusala", k) for k in ALL_T if k != "kusala"] + [(k, "kusala") for k in ALL_T if k != "kusala"]
                 + [("vedana", "vipaka")] + [("sanidassana", k) for k in ALL_T if k not in ("sanidassana", "kusala")])
MEMBERS = []
for _a, _b in TRIPLET_PAIRS:
    for _x in N3.NEG_TRIPLETS[_a]:
        for _y in N3.NEG_TRIPLETS[_b]:
            MEMBERS.append(N3.neg_both(_x, _y))
_NSAN = next(mb for mb in N3.NEG_TRIPLETS["sanidassana"] if mb.tm.key == "san")
_POS_ANA = next(tm for tm in N3.BY_KEY["upadinna"].members if tm.key == "anupadinnaanupadaniya")
_POS_SAN = next(tm for tm in N3.BY_KEY["sanidassana"].members if tm.key == "san")
_NMAHA = next(mb for mb in N3.NEG_TRIPLETS["parittarammana"] if mb.tm.key == "mahaggata")
MEMBERS += [
    # «Nasanidassanasappaṭighaṃ anupādinnaanupādāniyaṃ dhammaṃ» (^7-61-68): the second word positive, as written
    N3.neg_both(_NSAN, N3.as_pm(_POS_ANA, "pos_upadinna_anupadinnaanupadaniya")),
    # «… sanidassanasappaṭighaṃ namahaggatārammaṇaṃ dhammaṃ» (^7-61-77): the first word positive, as written
    N3.neg_both(N3.as_pm(_POS_SAN, "pos_sanidassana_san"), _NMAHA),
]
_seen = {}
for _mb in MEMBERS:
    for _f in _mb.surfaces():
        assert _seen.setdefault(_f, _mb.vi) == _mb.vi, f"surface {_f!r} names two categories"

# =================================================================================================================
# Headings
# =================================================================================================================
TRIP_FRAG = dict(N5.TRIP_FRAG)
for _st, _k in (("dassan", "dassana"), ("hīn", "hina"), ("vitakk", "vitakka")):    # «Xādittikāni»
    TRIP_FRAG[_st + "ādi"] = f"{N3.BY_KEY[_k].vi_title} và các mục khác"
TITLE_RE = re.compile(r"(?:(\d+(?:-\d+)*\.?) )?(\w+?)(ādittikāni|ttikāni|ttika)-?(\w+?)(ādittikāni|ttikaṃ)")


def _frag(stem, suffix):
    return TRIP_FRAG.get(low(stem) + ("ādi" if suffix == "ādittikāni" else ""))


def tikatika_title(text):
    """«1-1. Kusalattika-vedanāttikaṃ» → «1-1. Bộ ba về thiện với bộ ba về cảm giác» (5-01's heading); «1-7-12.
    Kusalattika-dassanādittikāni» → «… với bộ ba về những gì cần dứt bỏ bằng sự thấy chân lý và các mục khác»."""
    m = TITLE_RE.fullmatch(text)
    if not m:
        return None
    a, b = _frag(m.group(2), m.group(3)), _frag(m.group(4), m.group(5))
    if not a or not b:
        return None
    v = D.title_join(cap(a), b)
    return f"{m.group(1)} {v}" if m.group(1) else v


def chapter_titles(name):
    tt = {}
    for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
        if ln.startswith("#"):
            t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
            v = tikatika_title(t)
            if v:
                tt[t] = v
    return tt


_DUKKHA = next(tm for tm in N3.BY_KEY["vedana"].members if tm.key == "dukkha")
TITLES = {
    "Dukkhāyavedanāyasampayuttapadaṃ": D.pada_vi(_DUKKHA),                     # = 4-02 / 5-01 (identical Pāli)
    "Tatiyapadaṃ": "Thuật ngữ thứ ba",                                        # padaṃ «thuật ngữ», tatiya «thứ ba» (1-01)
}

# =================================================================================================================
# Chapter 5-07-paccaniya-tikatika
# =================================================================================================================
_V = S.VARA
_SIX_LOC = (f"Trong {low(_V['Sahajātavāro'])}, {low(_V['Paccayavāro'])}, {low(_V['Nissayavāro'])}, "
            f"{low(_V['Saṃsaṭṭhavāro'])}, {low(_V['Sampayuttavāro'])} và {low(_V['Pañhāvāro'])}")
NOTES_5_07 = {
    # 5-01's «(Sahajātavārepi… pañhāvārepi sabbattha vitthāro.)» without «sabbattha»
    "(Sahajātavārepi… pañhāvārepi vitthāro.)":
        f"(Trong {low(_V['Sahajātavāro'])} cũng{S.PE} trong {low(_V['Pañhāvāro'])} cũng được trình bày chi tiết.)",
    "(Sahajātavārepi paccayavārepi nissayavārepi saṃsaṭṭhavārepi sampayuttavārepi pañhāvārepi vitthāro.)":
        f"({_SIX_LOC} cũng được trình bày chi tiết.)",
}
# the editorial remark inside the category (^7-61-45), placed after the category's Vietnamese (an explicit table keyed
# by block ID): pi-2 rails «trong mọi bản» (sabbapotthakesu), termbase Akusalābyākatapadaṃ
REMARK = ("{ito paṭṭhāya yāva ajjhattārammaṇattikā sabbapotthakesu akusalābyākatapadāni na dissanti, vedanāttika "
          "sanidassanattikesu viya nanu tehipi bhavitabbaṃ}")
REMARK_VI = (f"[từ đây trở đi cho đến {N3.BY_KEY['ajjhattarammana'].vi_title}, trong mọi bản không có các thuật ngữ "
             f"bất thiện và không xác định về mặt đạo đức; lẽ ra chúng cũng phải có, như trong "
             f"{N3.BY_KEY['vedana'].vi_title} và {N3.BY_KEY['sanidassana'].vi_title}]")
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"\bnanevāsekkhanāsekkhaṃ\b", "nanevasekkhanāsekkhaṃ", "slip nanevāsekkhanāsekkhaṃ = nanevasekkhanāsekkhaṃ "
         "(^7-61-52), rendered as meant"),
        (r"\bHetuyā\. Nava \(sabbattha nava\.\)", "Hetuyā nava (sabbattha nava.)", "slip «Hetuyā. Nava (sabbattha "
         "nava.)» = «Hetuyā nava (sabbattha nava.)» (^7-61-65), rendered as meant"),
    ],
    "INLINE_NOTES": dict(NOTES_5_07),
    "NOTES": {},
}
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-07.md"
EXTRA = [
    ("The combined negated categories (5-03's neg_both, the Pāli order)", [
        ("Nakusalaṃ nasukhāya vedanāya sampayuttaṃ dhammaṃ", "«hiện tượng không phải loại thiện, không phải loại gắn "
         "liền với cảm giác dễ chịu»"),
        ("Nasukhāya vedanāya sampayuttaṃ nakusalaṃ dhammaṃ", "«hiện tượng không phải loại gắn liền với cảm giác dễ chịu, "
         "không phải loại thiện»"),
        (REMARK + " (^7-61-45)", REMARK_VI),
    ]),
    ("Headings", [
        ("Xttika-Yttikaṃ / Xttika-Yādittikāni / Xādittikāni-Yttikaṃ", "5-01's «Bộ ba về X với bộ ba về Y», «… và các mục "
         "khác»"),
        ("Dukkhāyavedanāyasampayuttapadaṃ", "4-02 / 5-01 «Thuật ngữ gắn liền với cảm giác khó chịu» (the positive "
         "member, as written)"),
        ("Tatiyapadaṃ", "«Thuật ngữ thứ ba» (no termbase entry; padaṃ «thuật ngữ», tatiya «thứ ba»)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Nasanidassanasappaṭighaṃ anupādinnaanupādāniyaṃ dhammaṃ (^7-61-68)", "the second word without «na»: «…, không "
         "do nghiệp tạo ra và không phải là đối tượng của sự bám víu»"),
        ("… sanidassanasappaṭighaṃ namahaggatārammaṇaṃ dhammaṃ (^7-61-77)", "the first word without «na»: «thấy được và "
         "có tính va chạm, không phải loại có đối tượng rộng lớn»"),
        ("Nakusalaṃ namajjhimaṃ dhammaṃ paṭicca…; (^7-61-28, ^7-61-29)", "«…;» kept"),
        ("Hetuyā. Nava (sabbattha nava.) (^7-61-65)", "rendered as meant: «Trường hợp điều kiện gốc rễ có chín (ở mọi "
         "chỗ đều có chín.)»"),
        (REMARK + " (^7-61-45)", "an editorial remark (no sigla) inside the category: «[…]» after it; «nanu … "
         "bhavitabbaṃ» as a statement («lẽ ra … cũng phải có»), no «?» (the Pāli has none)"),
    ]),
]


class Tikatika5(N3.Paccaniya):
    """5-03's engine; the editorial remark of ^7-61-45 (inside the category) placed after the category's Vietnamese."""

    def tr_line(self, p, ctx):
        if REMARK in p:
            self.fired["editorial remark inside a category"] += 1
            out = super().tr_line(p.replace(" " + REMARK, ""), ctx)
            k = out.index(PE)                                      # after the first category («…, không phải loại thiện»)
            return out[:k] + " " + REMARK_VI + out[k:]
        return super().tr_line(p, ctx)


PE = S.PE


def make_engine():
    E = Tikatika5("5-07", MEMBERS, VOCAB, name=NAME, titles={**TITLES, **chapter_titles(NAME)})
    N3.check_titles(E, NAME)
    return E


def notes_md(E):
    return N3.paccaniya_notes(E, NAME, "5-07-paccaniya-tikatika", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-07", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
