"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-04-paccaniya-duka (the paccanīya pairs: «Nahetuṃ dhammaṃ paṭicca
nahetu dhammo …», «Na nahetuṃ …», «Noāsavaṃ … nanoāsavo …»).

Built on build_rails_5-03_vi (the negated-category setter: Paccaniya, neg_vi, neg_pair_member, neg_ceva_ca,
neg_ceva_noca, neg_combo; importlib, read-only). Every positive member is the finished pair chapter's (3-01 … 3-10,
4-01, read through their PAIRS), so the X in «không phải loại X» is byte-identical. Exposed for the combined paccanīya
chapters (5-05, 5-06, 5-08 …): POS (title → PairDef), NEG_PAIRS (title → [negated members]), neg_of(title, a_or_b),
PAIR_TITLES, GROUP_TITLES, make_engine.

usage: python -I -X utf8 -B build_rails_5-04_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-04_vi.py --show a b (debug: non-empty source lines a … b)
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


N3 = _load("build_rails_5-03_vi.py", "build_rails_5_03_vi__n4")       # negated-category setter (read-only)
P, D, D5 = N3.P, N3.D, N3.D5
U = _load("build_rails_3-10_vi.py", "build_rails_3_10_vi__n4")        # upādāna pairs (read-only)
F = _load("build_rails_4-01_vi.py", "build_rails_4_01_vi__n4")        # kilesa and piṭṭhi pairs (read-only)
PAIR_MODS = [P, D5.P02, D5.G, D5.P04, D5.P05, D5.P06, D5.P07, D5.P08, D5.P09, U, F]

# =================================================================================================================
# The positive pairs (finished builders) and their titles
# =================================================================================================================
POS = {}
GROUP_TITLES = {}
for _m in PAIR_MODS:
    for _pd in _m.PAIRS:
        assert _pd.title not in POS, _pd.title
        POS[_pd.title] = _pd
    GROUP_TITLES.update(getattr(_m, "TITLES", {}))
PAIR_TITLES = {t: P.pair_title(pd.topic) for t, pd in POS.items()}
GROUP_TITLES.update({
    "Cūḷantaradukaṃ": cap(D5.FRAG["cūḷantaradukaṃ"]), "Mahantaradukaṃ": cap(D5.FRAG["mahantaradukaṃ"]),
    "Piṭṭhidukaṃ": cap(D5.FRAG["piṭṭhidukaṃ"]),
    # «…ādidukāni»: 5-02's «saññojanādidukāni» «bộ đôi về xiềng xích và các mục khác» (termbase)
    # Oghādidukāni (plural): 3-06's «Các bộ đôi về dòng lũ và các mục khác»
    "32-49. Oghādidukāni": f"32-49. Các {low(PAIR_TITLES['Oghadukaṃ'])} và các mục khác",
    "50-54. Parāmāsādidukāni": f"50-54. Các {low(PAIR_TITLES['Parāmāsadukaṃ'])} và các mục khác",
    "69-74. Upādānagocchakaṃ": "69-74. " + P.gocchaka_title("sự bám víu"),                   # (3-10 TITLES)
})
assert GROUP_TITLES["Upādānagocchakaṃ"] == P.gocchaka_title("sự bám víu")

CLUSTER_NO = ("Āsavadukaṃ", "Saññojanadukaṃ", "Ganthadukaṃ", "Oghadukaṃ", "Yogadukaṃ", "Nīvaraṇadukaṃ",
              "Parāmāsadukaṃ", "Upādānadukaṃ", "Kilesadukaṃ",      # the cluster noun negated as «no-» or «na-»
              # the citta pairs negated as «no-» in 5-05 (termbase Nocittasamuṭṭhānaṃ, nocittasahabhū … «không phải
              # loại …»); 5-04 writes «na-»
              "Cittasamuṭṭhānadukaṃ", "Cittasahabhūdukaṃ", "Cittānuparivattidukaṃ", "Cittasaṃsaṭṭhasamuṭṭhānadukaṃ",
              "Cittasaṃsaṭṭhasamuṭṭhānasahabhūdukaṃ", "Cittasaṃsaṭṭhasamuṭṭhānānuparivattidukaṃ",
              # 5-08 «Nahetuṃ nocittasampayuttaṃ», «Noupādā nahetuṃ» (as written)
              "Cittasampayuttadukaṃ", "Upādādukaṃ")


def _slug(title):
    return re.sub(r"\W", "", low(title))[:-len("dukaṃ")]


NEG_PAIRS = {}


def neg_of(title, side, extra=None):
    """The negated simple member of a pair (side «a» / «b»), registered once; the cluster nouns also with «no-»
    (Noāsavaṃ, Nosaññojanaṃ … = «không phải loại ô nhiễm …», termbase)."""
    key = f"{_slug(title)}_{side}"
    for mb in NEG_PAIRS.get(title, []):
        if mb.key == f"na{key}":
            return mb
    pm = getattr(POS[title], side)
    pre = ("na", "no") if (title in CLUSTER_NO and side == "a") else ("na",)
    mb = N3.neg_pair_member(key, pm, prefixes=pre, extra=extra)
    NEG_PAIRS.setdefault(title, []).append(mb)
    return mb


def _add(title, mb):
    NEG_PAIRS.setdefault(title, []).append(mb)
    return mb


def simple(title, extra_a=None, extra_b=None):
    neg_of(title, "a", extra_a)
    neg_of(title, "b", extra_b)


def no_vi(title):
    """The positive no-member («không phải là ô nhiễm») of a cluster pair."""
    return POS[title].b.vi


# --- the hetu cluster (3-01) ----------------------------------------------------------------------------------
simple("Hetudukaṃ", extra_b={"aṃ": ["na nahetuṃ"], "añca": ["na nahetuñca"], "o": ["na nahetu"],
                              "assa": ["na nahetussa"]})                       # «na nahetu» written apart (^7-58-1)
simple("Sahetukadukaṃ")
simple("Hetusampayuttadukaṃ")
_NH, _NNH = neg_of("Hetudukaṃ", "a"), neg_of("Hetudukaṃ", "b")
_NAH = neg_of("Sahetukadukaṃ", "b")
_NHV = neg_of("Hetusampayuttadukaṃ", "b")
_add("Hetusahetukadukaṃ", N3.neg_ceva_ca("hetusahetuka_a", _NH, _NAH))       # nahetu ceva naahetuko ca
_add("Hetusahetukadukaṃ", N3.neg_ceva_ca("hetusahetuka_b", _NAH, _NNH))      # naahetuko ceva na nahetu ca
_add("Hetuhetusampayuttadukaṃ", N3.neg_ceva_ca("hetuhetusampayutta_a", _NH, _NHV))
_add("Hetuhetusampayuttadukaṃ", N3.neg_ceva_ca("hetuhetusampayutta_b", _NHV, _NNH))
_SA = neg_of("Sahetukadukaṃ", "a")
# «nahetu nasahetuko» / «nahetu naahetuko» (the sixth pair): «nahetu» is the pair's fixed part, the second word alone
# negated, as āsavavippayutta (user decision D7, 2026-12-02): «không phải là gốc rễ, không phải loại có gốc rễ». The same
# Pāli as a combination of two pairs (5-08 / 5-14 / 5-20 Hetuduka-sahetukaduka) stays «không phải loại gốc rễ, …»
_add("Nahetusahetukadukaṃ", N3.neg_both(P.NAHETU, _SA, key="nanahetusahetuka_a"))   # nahetu nasahetuko
_add("Nahetusahetukadukaṃ", N3.neg_both(P.NAHETU, _NAH, key="nanahetusahetuka_b"))  # nahetu naahetuko
# --- cūḷantara (3-02) -----------------------------------------------------------------------------------------
for _t in ("Sappaccayadukaṃ", "Saṅkhatadukaṃ", "Sanidassanadukaṃ", "Sappaṭighadukaṃ", "Rūpīdukaṃ", "Lokiyadukaṃ"):
    simple(_t)
_KN = POS["Kenaciviññeyyadukaṃ"].b
simple("Kenaciviññeyyadukaṃ", extra_b={e: ["nanakenaci viññeyy" + e] for e in N3.SLOT_ENDS})   # as written


# --- the gocchaka clusters (3-03 … 3-08, 3-10, 4-01) -----------------------------------------------------------
def cluster(x_t, s_t, sp_t, xs_t, xsp_t, vs_t):
    """One cluster of six pairs (āsava …): X / noX; sX / asX; Xsampayutta / Xvippayutta; the two fused pairs as the
    Pāli writes them (naX ceva naasX ca / naasX ceva nano ca X / naasX ceva nanoX ca …); Xvippayutta naS / naasS."""
    simple(x_t)
    simple(s_t)
    simple(sp_t)
    nx, nnx = neg_of(x_t, "a"), neg_of(x_t, "b")
    nas = neg_of(s_t, "b")
    nvp = neg_of(sp_t, "b")
    x_pos = POS[x_t].a
    _add(xs_t, N3.neg_ceva_ca(_slug(xs_t) + "_a", nx, nas))           # naX ceva naasX ca
    _add(xs_t, N3.neg_ceva_noca(_slug(xs_t) + "_b", nas, x_pos, no_vi(x_t)))   # naasX ceva nano ca X
    _add(xs_t, N3.neg_ceva_ca(_slug(xs_t) + "_c", nas, nnx))          # naasX ceva nanoX ca (as written)
    _add(xsp_t, N3.neg_ceva_ca(_slug(xsp_t) + "_a", nx, nvp))
    _add(xsp_t, N3.neg_ceva_noca(_slug(xsp_t) + "_b", nvp, x_pos, no_vi(x_t)))
    _add(xsp_t, N3.neg_ceva_ca(_slug(xsp_t) + "_c", nvp, nnx))
    vp = POS[sp_t].b
    ns, nas2 = neg_of(s_t, "a"), nas
    vpf = N3.pos_forms(vp)
    slip = {"añca": [f"{vpf['o'][0]} {y}" for y in ns.pforms["añca"]]}       # «Saññojanavippayutto nasaññojaniyañca»
    _add(vs_t, N3.neg_combo(_slug(vs_t) + "_a", vp, ns, extra=slip))
    _add(vs_t, N3.neg_combo(_slug(vs_t) + "_b", vp, nas2))


cluster("Āsavadukaṃ", "Sāsavadukaṃ", "Āsavasampayuttadukaṃ", "Āsavasāsavadukaṃ", "Āsavaāsavasampayuttadukaṃ",
        "Āsavavippayuttasāsavadukaṃ")
cluster("Saññojanadukaṃ", "Saññojaniyadukaṃ", "Saññojanasampayuttadukaṃ", "Saññojanasaññojaniyadukaṃ",
        "Saññojanasaññojanasampayuttadukaṃ", "Saññojanavippayuttasaññojaniyadukaṃ")
cluster("Ganthadukaṃ", "Ganthaniyadukaṃ", "Ganthasampayuttadukaṃ", "Ganthaganthaniyadukaṃ",
        "Ganthaganthasampayuttadukaṃ", "Ganthavippayuttaganthaniyadukaṃ")
simple("Oghadukaṃ")
simple("Yogadukaṃ")
simple("Nīvaraṇadukaṃ")
simple("Parāmāsadukaṃ")
simple("Parāmaṭṭhadukaṃ")
simple("Parāmāsasampayuttadukaṃ")
_NP, _NNP = neg_of("Parāmāsadukaṃ", "a"), neg_of("Parāmāsadukaṃ", "b")
_NAPM = neg_of("Parāmaṭṭhadukaṃ", "b")
_add("Parāmāsaparāmaṭṭhadukaṃ", N3.neg_ceva_ca("paramasaparamattha_a", _NP, _NAPM))
_add("Parāmāsaparāmaṭṭhadukaṃ", N3.neg_ceva_noca("paramasaparamattha_b", _NAPM, POS["Parāmāsadukaṃ"].a,
                                                 no_vi("Parāmāsadukaṃ")))
_add("Parāmāsaparāmaṭṭhadukaṃ", N3.neg_ceva_ca("paramasaparamattha_c", _NAPM, _NNP))
_PVP = POS["Parāmāsasampayuttadukaṃ"].b
_add("Parāmāsavippayuttaparāmaṭṭhadukaṃ", N3.neg_combo("paramasavipp_a", _PVP, neg_of("Parāmaṭṭhadukaṃ", "a")))
_add("Parāmāsavippayuttaparāmaṭṭhadukaṃ", N3.neg_combo("paramasavipp_b", _PVP, _NAPM))
# --- mahantara (3-09) -----------------------------------------------------------------------------------------
for _t in ("Sārammaṇadukaṃ", "Cittadukaṃ", "Cetasikadukaṃ", "Cittasampayuttadukaṃ", "Cittasaṃsaṭṭhadukaṃ",
           "Cittasamuṭṭhānadukaṃ", "Cittasahabhūdukaṃ", "Cittānuparivattidukaṃ", "Cittasaṃsaṭṭhasamuṭṭhānadukaṃ",
           "Cittasaṃsaṭṭhasamuṭṭhānasahabhūdukaṃ", "Cittasaṃsaṭṭhasamuṭṭhānānuparivattidukaṃ", "Ajjhattikadukaṃ",
           "Upādādukaṃ", "Upādinnadukaṃ"):
    simple(_t)
# --- upādāna (3-10), kilesa (4-01) ----------------------------------------------------------------------------
simple("Upādānadukaṃ")
simple("Kilesadukaṃ")
simple("Saṃkilesikadukaṃ")
simple("Saṃkiliṭṭhadukaṃ")
simple("Kilesasampayuttadukaṃ")
_NK = neg_of("Kilesadukaṃ", "a")
_KP = POS["Kilesadukaṃ"].a
for _t, _s in (("Kilesasaṃkilesikadukaṃ", "Saṃkilesikadukaṃ"), ("Kilesasaṃkiliṭṭhadukaṃ", "Saṃkiliṭṭhadukaṃ"),
               ("Kilesakilesasampayuttadukaṃ", "Kilesasampayuttadukaṃ")):
    _y = neg_of(_s, "b")
    _add(_t, N3.neg_ceva_ca(_slug(_t) + "_a", _NK, _y))
    _add(_t, N3.neg_ceva_noca(_slug(_t) + "_b", _y, _KP, no_vi("Kilesadukaṃ")))
_KVP = POS["Kilesasampayuttadukaṃ"].b
_add("Kilesavippayuttasaṃkilesikadukaṃ", N3.neg_combo("kilesavipp_a", _KVP, neg_of("Saṃkilesikadukaṃ", "a")))
_add("Kilesavippayuttasaṃkilesikadukaṃ", N3.neg_combo("kilesavipp_b", _KVP, neg_of("Saṃkilesikadukaṃ", "b")))
for _t in F.PITTHI:
    simple(_t)

# =================================================================================================================
# Chapter 5-04-paccaniya-duka
# =================================================================================================================
NAME = "5-04-paccaniya-duka.md"
MEMBERS = [mb for ms in NEG_PAIRS.values() for mb in ms]
# positive members for the explanation clauses (outside a slot): the 3-01 members (nahetuṃ ekaṃ khandhaṃ …,
# nahetusahetukā khandhā), 3-09's ajjhattika
POSITIVES = [m for pd in P.PAIRS for m in (pd.a, pd.b)] + [POS["Ajjhattikadukaṃ"].a, POS["Ajjhattikadukaṃ"].b]
_V = S.VARA
NOTES_5_04 = {
    # «(Sahajātavārampi…pe… sampayuttavārampi paṭiccavārasadisaṃ evaṃ vitthāretabbaṃ.)»: 5-01's note with «evaṃ»
    "(Sahajātavārampi… sampayuttavārampi paṭiccavārasadisaṃ evaṃ vitthāretabbaṃ.)":
        N3.T5.TIKATIKA_NOTES["(Sahajātavārampi… sampayuttavārampi paṭiccavārasadisaṃ, evaṃ vitthāretabbaṃ.)"],
    # termbase āmasanaṃ «sự đề cập», āsavagocchake «nhóm về ô nhiễm»; «…sadisaṃ» «giống như» (1-01)
    "(oghagocchakayogagocchakesu āmasanaṃ āsavagocchake āmasanasadisaṃ)":
        f"(trong {low(P.gocchaka_title('dòng lũ'))} và {low(P.gocchaka_title('ách'))}, sự đề cập giống như sự đề "
        f"cập trong {low(GROUP_TITLES['Āsavagocchakaṃ'])})",
    "(Nīvaraṇagocchake āmasanaṃ saññojanagocchake āmasanasadisaṃ.)":
        f"(Trong {low(GROUP_TITLES['Nīvaraṇagocchakaṃ'])}, sự đề cập giống như sự đề cập trong "
        f"{low(GROUP_TITLES['Saññojanagocchakaṃ'])}.)",
    "(Paccanīyadukamattāni na vattabbaṃ dhammaṃ pūretuṃ nava nava pañhāni karotu.)":
        "(Không nên nói chỉ các bộ đôi theo chiều nghịch; để làm đầy đủ các hiện tượng, hãy làm mỗi bộ chín câu hỏi.)",
    "(yāva mahābhūtā)": "(cho đến các yếu tố cơ bản)",                                    # = 4-01
}
VOCAB = N3.G7.merge(D5.P09.citta_vocab(), {                         # 3-09's citta noun («tâm»)
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"\bnanoasaññojano\b", "nanosaññojano", "slip nanoasaññojano = nanosaññojano (^7-58-37), rendered as meant"),
    ],
    "INLINE_NOTES": dict(NOTES_5_04),
    "NOTES": {},
    # «cittaṃ paṭicca cittasampayuttakā khandhā» (^7-58-56): the sample's cittasampayuttakānaṃ dhammānaṃ «các hiện
    # tượng gắn liền với tâm», with 1-01's khandhā «các khối»
    "FIXED_NP": {"cittasampayuttakā khandhā": "các khối gắn liền với tâm"},
    "PLEX": {"cittasampayuttakā khandhā": ("N", "các khối gắn liền với tâm")},
})
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-04.md"


def _ex(title, i):
    mb = NEG_PAIRS[title][i]
    return (f"{mb.pforms['o'][0]} (positive «{mb.pos_vi}»)", mb.vi)


EXTRA = [
    ("The negated pair members (5-03's functions, as the Pāli writes them; exposed: NEG_PAIRS, neg_of)", [
        ("naX (a simple member, N3.neg_pair_member)", "«không phải loại <the finished pair chapter's member>» (5-03's "
         "neg_vi): nahetu «không phải loại gốc rễ», na nahetu / nanahetu «không phải loại không phải là gốc rễ»"),
        ("noX / naX of a cluster noun (āsava, saññojana, gantha, ogha, yoga, nīvaraṇa, parāmāsa, upādāna, kilesa)",
         "both = «không phải loại X» (termbase Noāsavaṃ, Nosaññojanaṃ, Noganthaṃ, Nooghaṃ, noyogaṃ, Nonīvaraṇaṃ, "
         "Noparāmāsaṃ, noupādānaṃ, Nokilesaṃ); nanoX «không phải loại không phải là X» (termbase nanoāsavo)"),
        ("naX ceva naY ca (N3.neg_ceva_ca)", "«vừa <neg X> vừa <neg Y>» (3-01's «vừa … vừa …» with each part negated)"),
        ("naY ceva nano ca X (N3.neg_ceva_noca)", "«vừa <neg Y> vừa <neg of 'không phải là X'>» (user decision D9: the "
         "same frame as naX ceva naY ca)"),
        ("<positive first word> naY (N3.neg_combo)", "4-02's join «<first>, <neg Y>»: the paccanīya negates the second "
         "word only («āsavavippayutto nasāsavo»)"),
        ("nahetu nasahetuko / nahetu naahetuko (Nahetusahetukadukaṃ)", "«nahetu» = the pair's fixed part «không phải là "
         "gốc rễ» (user decision D7): «không phải là gốc rễ, không phải loại có gốc rễ»; 5-08's Hetuduka-sahetukaduka "
         "category of the same Pāli stays «không phải loại gốc rễ, không phải loại có gốc rễ»"),
        _ex("Hetusahetukadukaṃ", 0), _ex("Hetusahetukadukaṃ", 1), _ex("Āsavasāsavadukaṃ", 1),
        _ex("Āsavasāsavadukaṃ", 2), _ex("Āsavavippayuttasāsavadukaṃ", 0), _ex("Nahetusahetukadukaṃ", 0),
        _ex("Kenaciviññeyyadukaṃ", 1), _ex("Upādādukaṃ", 1),
    ]),
    ("Positive members outside a slot (APPROVED §6: nahetu «không phải là» / «không phải loại» by slot)", [
        ("nahetuṃ ekaṃ khandhaṃ paṭicca … / nahetū khandhe paṭicca hetū (^7-58-1, explanations)",
         "«một khối không phải là gốc rễ» / «các khối không phải là gốc rễ … các gốc rễ» (3-01's NAHETU, the positive "
         "basis); in a category slot «không phải loại gốc rễ»"),
        ("paṭisandhikkhaṇe vatthuṃ paṭicca nahetusahetukā khandhā (^7-58-13)", "«các khối không phải là gốc rễ nhưng "
         "có gốc rễ» (3-01's NS)"),
        ("paṭisandhikkhaṇe cittaṃ paṭicca ajjhattikaṃ kaṭattārūpaṃ (^7-58-64)", "«vật chất do nghiệp đã tạo sinh ra "
         "thuộc phần bên trong» (3-09's member, 3-01's MATTER order)"),
        ("cittaṃ paṭicca cittasampayuttakā khandhā (^7-58-56)", "«tùy thuộc vào tâm mà có các khối gắn liền với tâm» "
         "(3-09's citta noun; the sample's cittasampayuttakānaṃ dhammānaṃ «… gắn liền với tâm»)"),
    ]),
    ("Termbase notes (reported)", [
        ("Kenaciviññeyyadukaṃ (heading; adherence miss)", "«Bộ đôi về những gì có thể được một loại thức nào đó nhận "
         "biết» = 3-02's title, as 5-02 (APPROVED §6 «the Kenaci viññeyya heading», TB_ALIGNED); termbase «… một loại "
         "thức nào đó có thể nhận biết»"),
        ("5-04 Nadassanena / Nabhāvanāya pahātabbaṃ (APPROVED §6)", "«không phải loại cần dứt bỏ bằng sự thấy chân lý / "
         "sự tu tập»; Nanadassanena … «không phải loại không cần dứt bỏ bằng sự thấy chân lý» (4-01's member negated)"),
        ("(Paccanīyadukamattāni na vattabbaṃ dhammaṃ pūretuṃ nava nava pañhāni karotu.) (^7-58-56)", "termbase "
         "Paccanīyadukamattāni «chỉ các bộ đôi theo chiều nghịch», vattabbaṃ «nên nói», pañhāni «câu hỏi»; pūretuṃ "
         "«để làm đầy đủ» (termbase pūretukāmena «muốn làm cho đầy đủ»); karotu «hãy làm» (no entry)"),
        ("(oghagocchakayogagocchakesu āmasanaṃ …) / (Nīvaraṇagocchake āmasanaṃ …)", "termbase āmasanaṃ «sự đề cập» "
         "(as 4-01), the gocchaka titles of 3-03 … 3-07"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("(Paccanīyadukamattāni na vattabbaṃ dhammaṃ pūretuṃ nava nava pañhāni karotu.) (^7-58-56)", "«na "
         "vattabbaṃ» read with Paccanīyadukamattāni, «dhammaṃ pūretuṃ» apart (review r11), «nava nava» distributive "
         "(«mỗi bộ chín câu hỏi»)"),
        ("naanāsavo ceva nano ca āsavo / naanāsavañceva nanoāsavañca (^7-58-31) and the same in the saññojana, gantha, "
         "parāmāsa, āsavasampayutta pairs", "two spellings of the second member in one segment: «nano ca X» and "
         "«nanoX ca»: one frame «vừa … vừa …» (user decision D9)"),
        ("noāsavo ceva naanāsavo ca (^7-58-31, third sentence)", "«no-» for the negated āsava, as Noāsavaṃ: «vừa không "
         "phải loại ô nhiễm …»"),
        ("naahetuko ceva na nahetu ca (^7-58-11) / nahetuvippayutto ceva na nahetu ca (^7-58-12)", "«ca» after «na "
         "nahetu»: the «ceva … ca» frame «vừa … vừa …»"),
        ("Saññojanavippayutto nasaññojaniyañca saññojanavippayuttaṃ naasaññojaniyañca dhammaṃ (^7-58-39)", "a "
         "nominative in an accusative list (3-03 lists the same form): rendered as meant"),
        ("Āsavavippayuttaṃ nasāsavaṃ … (the first word positive)", "the positive first word kept («không gắn liền với ô "
         "nhiễm, …»), the second negated"),
        ("Nahetuṃ nasahetukaṃ … (^7-58-13)", "«nahetu» read as the pair's positive first word, as āsavavippayutta (user "
         "decision D7)"),
        ("Hetuyā pañca, ārammaṇe dve…pe…. Avigate pañca. (^7-58-52)", "a full stop after the cut: two sentences"),
        ("Nacittasampayuttaṃ … – cittaṃ paṭicca cittasampayuttakā khandhā. (^7-58-56)", "the explanation as written"),
    ]),
]


def titles():
    return {**PAIR_TITLES, **GROUP_TITLES}


def make_engine():
    E = N3.Paccaniya("5-04", MEMBERS, VOCAB, name=NAME, titles=titles(), positives=POSITIVES)
    N3.check_titles(E, NAME)
    return E


def notes_md(E):
    return N3.paccaniya_notes(E, NAME, "5-04-paccaniya-duka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-04", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
