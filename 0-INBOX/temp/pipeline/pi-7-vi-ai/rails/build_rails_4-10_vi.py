"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-10-dukatika-sarammanaduka (the mahantara pairs with the kusala
triplet). The engine is build_rails_4-03_vi.MultiDukatika (4-02's Dukatika with several pairs; read-only, importlib);
the members are 3-09's (build_rails_3-09_vi, read-only).

usage: python -I -X utf8 -B build_rails_4-10_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-10_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__4_10")    # the group module (read-only)
S, D, P = M.S, M.D, M.P
cap, low = S.cap, S.low
C9 = M.load_builder("3-09")                                         # mahantara members (read-only)
C2 = M.load_builder("3-02")                                         # cūḷantara members (read-only)
_PD = {pd.title: pd for pd in C9.PAIRS}

NAME = "4-10-dukatika-sarammanaduka.md"


def _u(s):
    return {"aṃ": s + "uṃ", "o": s + "ū", "assa": s + "ussa"}            # u-stem (cittasahabhū)


def _i(s):
    return {"aṃ": s + "iṃ", "o": s + "ī", "assa": s + "issa"}            # i-stem (cittānuparivattī)


def _ind(s):
    return {"aṃ": s, "o": s, "assa": s}                                  # indeclinable (upādā)


def _a(s):
    return {"aṃ": s + "aṃ", "o": s + "o", "assa": s + "assa"}


ROWS = [   # (3-09 pair title, the pair word of the combined heading, side a forms, side b forms)
    ("Sārammaṇadukaṃ", "Sārammaṇa", _a("sārammaṇ"), _a("anārammaṇ")),
    ("Cittadukaṃ", "Citta", _a("citt"), _a("nocitt")),
    ("Cetasikadukaṃ", "Cetasika", _a("cetasik"), _a("acetasik")),
    ("Cittasampayuttadukaṃ", "Cittasampayutta", _a("cittasampayutt"), _a("cittavippayutt")),
    ("Cittasaṃsaṭṭhadukaṃ", "Cittasaṃsaṭṭha", _a("cittasaṃsaṭṭh"), _a("nocittasaṃsaṭṭh")),   # (Pāli here: no-)
    ("Cittasamuṭṭhānadukaṃ", "Cittasamuṭṭhāna", _a("cittasamuṭṭhān"), _a("nocittasamuṭṭhān")),
    ("Cittasahabhūdukaṃ", "Cittasahabhū", _u("cittasahabh"), _u("nocittasahabh")),
    ("Cittānuparivattidukaṃ", "Cittānuparivatti", _i("cittānuparivatt"), _i("nocittānuparivatt")),
    ("Cittasaṃsaṭṭhasamuṭṭhānadukaṃ", "Cittasaṃsaṭṭhasamuṭṭhāna", _a("cittasaṃsaṭṭhasamuṭṭhān"),
     _a("nocittasaṃsaṭṭhasamuṭṭhān")),
    ("Cittasaṃsaṭṭhasamuṭṭhānasahabhūdukaṃ", "Cittasaṃsaṭṭhasamuṭṭhānasahabhū", _u("cittasaṃsaṭṭhasamuṭṭhānasahabh"),
     _u("nocittasaṃsaṭṭhasamuṭṭhānasahabh")),
    ("Cittasaṃsaṭṭhasamuṭṭhānānuparivattidukaṃ", "Cittasaṃsaṭṭhasamuṭṭhānānuparivatti",
     _i("cittasaṃsaṭṭhasamuṭṭhānānuparivatt"), _i("nocittasaṃsaṭṭhasamuṭṭhānānuparivatt")),
    ("Ajjhattikadukaṃ", "Ajjhattika", _a("ajjhattik"), _a("bāhir")),
    ("Upādādukaṃ", "Upādā", _ind("upādā"), _ind("noupādā")),
    ("Upādinnadukaṃ", "Upādinna", _a("upādinn"), _a("anupādinn")),
]


def make_pairs():
    return [M.DPair(pali, _PD[t].topic, [M.side_from(_PD[t].a, fa), M.side_from(_PD[t].b, fb)])
            for t, pali, fa, fb in ROWS]


_T1 = M.TR.T1
_SK = _T1.SUBKIND
_KUS = D.TRIPLETS[0].members                                      # kusala / akusala / abyākata (1-01)
_TERM = "thuật ngữ"                                               # (4-02 / 4-04: a member named alone in a note)
_PV, _SV = M._PV, M._SV


def _pf(title):
    return D.pair_fragment(_PD[title].topic)                     # «bộ đôi về …» (3-09's topic)


def _of(k, title):
    """«thuật ngữ <triplet member> của <pair>» (termbase cittadukakusalasadisaṃ-type references: the triplet part of a
    pair)."""
    return f"{_TERM} {_KUS[k].vi} của {_pf(title)}"


_SAPP = C2.PAIRS[0].a.vi                                          # «có điều kiện» (3-02)
_SADI = f"{_SV}"                                                  # «mục về sự cùng sinh»
_SADI_ADI = f"{_SV} và các mục khác"                              # sahajātavārādi (as termbase Paṭiccavārādi)
_KV = "thức ăn trong vai trò dưỡng chất"                          # kabaḷīkāro āhāro (pi-1)
_RJ = "năng lực sống thuộc vật chất"                              # rūpajīvitindriyaṃ (pi-2)
_CSM, _NCSM = _PD["Cittasamuṭṭhānadukaṃ"].a.vi, _PD["Cittasamuṭṭhānadukaṃ"].b.vi
_AJJ, _BAH = _PD["Ajjhattikadukaṃ"].a.vi, _PD["Ajjhattikadukaṃ"].b.vi
_UPD, _ANUPD = _PD["Upādinnadukaṃ"].a.vi, _PD["Upādinnadukaṃ"].b.vi
_num = _T1.num_vi


def _v(n):
    return M.vara_note(n, _num)[1:-1]                             # a vāra list inside a longer note


VOCAB = {
    "INLINE_NOTES": {
        "(yathā sappaccayaṃ kusalaṃ, evaṃ vitthāretabbaṃ.)":
            f"(cũng như {_TERM} {D.combined_vi(_SAPP, _KUS[0].vi)}, nên được trình bày chi tiết như vậy.)",
        "(yathā sappaccayaṃ akusalaṃ, evaṃ kātabbaṃ.)":
            f"(cũng như {_TERM} {D.combined_vi(_SAPP, _KUS[1].vi)}, nên được làm như vậy.)",
        "(cittadukakusalasadisaṃ vitthāretabbaṃ)": f"(nên được trình bày chi tiết giống như {_of(0, 'Cittadukaṃ')})",
        "(saṃkhittaṃ, sahajātavārādi vitthāretabbo)": f"(đã được tóm lược, {_SADI_ADI} nên được trình bày chi tiết)",
        "(Saṃkhittaṃ, sahajātavārādi vitthāretabbo)": f"(Đã được tóm lược, {_SADI_ADI} nên được trình bày chi tiết)",
        "(saṃkhittaṃ. Sahajātavārādi vitthāretabbo)": f"(đã được tóm lược. {cap(_SADI_ADI)} nên được trình bày chi tiết)",
        "(ādimhi tīṇi, sahajātādhipati, majjhimesu tīsu majjhimānulomikāyeva pañhā, sahajātādhipati,)":
            f"(ở đầu có ba, {_SK['sahajātādhipati']}, ở ba câu hỏi ở giữa chỉ có những câu hỏi thuận theo phần giữa, "
            f"{_SK['sahajātādhipati']}),",      # termbase ādimhi «ở đầu», majjhe; the comma after the bracket (review)
        "(saṃkhittaṃ, yathā kusalanayaṃ evaṃ nahetupaccayampi kātabbaṃ)":
            f"(đã được tóm lược, cũng như phương pháp của {_TERM} {_KUS[0].vi}, "
            f"{_T1.name_of('hetu', True)} cũng nên được làm như vậy)",
        "(sabbe kātabbā)": "(tất cả nên được làm)",                               # (= 3-02)
        "(ettha chasu sahajātādhipati)": f"(ở đây, trong sáu câu hỏi có {_SK['sahajātādhipati']})",
        "(cittasamuṭṭhānamūlaṃ nocittasamuṭṭhānassa kabaḷīkāro āhāro kātabbo. Nocittasamuṭṭhāno cittasamuṭṭhānassa "
        "kabaḷīkāro āhāro ghaṭane majjhe kabaḷīkāro āhāro)":
            f"(trong chuỗi khởi đầu bằng hiện tượng {_CSM}, {_KV} cho hiện tượng {_NCSM} nên được làm. Hiện tượng "
            f"{_NCSM} cho hiện tượng {_CSM}: {_KV}, trong kết hợp, ở giữa: {_KV})",   # (3-02 upanissayamūlaṃ «chuỗi …»)
        "(rūpajīvitindriyaṃ ekaṃ)": f"({_RJ}, một)",                              # (3-01 «asaññasattānaṃ ekaṃ» «…, một»)
        "(ajjhattiko bāhirassa gamanakāle sahajātādhipati, majjhe tīsupi sahajātādhipati)":
            f"(khi đi từ hiện tượng {_AJJ} sang hiện tượng {_BAH}, có {_SK['sahajātādhipati']}, ở cả ba câu hỏi ở giữa cũng "
            f"có {_SK['sahajātādhipati']})",
        "(ārammaṇapurejātampi vatthupurejātampi)": f"(cả {_SK['ārammaṇapurejātaṃ']} và {_SK['vatthupurejātaṃ']})",
        "(tiṇṇannaṃ kabaḷīkāro āhāro)": f"(trong ba câu hỏi, {_KV})",           # (3-02 «tīsupi …» «trong cả ba, …»)
        "(tiṇṇannaṃ rūpajīvitindriyaṃ)": f"(trong ba câu hỏi, {_RJ})",
        "(paṭhame dvepi adhipatī, dvīsu sahajātādhipati)":
            f"(ở câu hỏi thứ nhất có cả hai yếu tố chủ đạo, ở hai câu hỏi có {_SK['sahajātādhipati']})",   # (3-09)
        "(dve pañhā)": "(hai câu hỏi)",
        "(ārammaṇapurejātaṃyeva, ghaṭanā dve, ārammaṇapurejātampi vatthupurejātampi)":
            f"(chỉ có {_SK['ārammaṇapurejātaṃ']}, kết hợp có hai, cả {_SK['ārammaṇapurejātaṃ']} và "
            f"{_SK['vatthupurejātaṃ']})",
        "(upādinnamūlake dve, anupādinnamūlake dve)":                              # (3-01 «(hetumūlake tīṇi)»)
            f"(trong chuỗi khởi đầu bằng hiện tượng {_UPD} có hai, trong chuỗi khởi đầu bằng hiện tượng {_ANUPD} "
            f"có hai)",
    },
    "NOTES": {
        "(Saṃkhittaṃ. Cittadukakusalasadisaṃ, nahetuyāpi kattabbaṃ. Sahajātavārampi… pañhāvārampi kātabbaṃ)":
            f"(Đã được tóm lược. Giống như {_of(0, 'Cittadukaṃ')}, {_T1.count_place('hetu', True)} cũng nên được làm. "
            + _v("(Sahajātavārampi… pañhāvārampi kātabbaṃ)") + ")",
        "(Yathā cittasampayuttadukaṃ abyākatasadisaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)":
            f"(Theo cách giống như {_of(2, 'Cittasampayuttadukaṃ')}. "
            + _v("(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)") + ")",
        "(Kusalattikasadisaṃ sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)":
            f"(Giống như {D.TRIPLETS[0].vi_title}, " + _v("(sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)") + ")",
        "(Saṃkhittaṃ. Yathā cetasikadukamūlā tīṇi gamanā, evaṃ imepi tīṇi gamanā kātabbā. Sahajātavārampi… "
        "pañhāvārampi vitthāretabbaṃ.)":
            "(Đã được tóm lược. Cũng như ba hướng đi khởi đầu từ bộ đôi về yếu tố đồng hành với tâm, ba hướng đi này "
            "cũng nên được làm như vậy. " + _v("(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)") + ")",
        "(saṃkhittaṃ. Cetasikadukasadisaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)":
            f"(đã được tóm lược. Giống như {_pf('Cetasikadukaṃ')}. "
            + _v("(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)") + ")",
        "(Saṃkhittaṃ. Yathā mahantaraduke cetasikadukakusalasadisaṃ, tattakā eva pañhā. Sahajātavārampi… "
        "pañhāvārampi vitthāretabbaṃ.)":
            f"(Đã được tóm lược. Theo cách giống như {_of(0, 'Cetasikadukaṃ')} trong "
            f"{low(C9.TITLES['Mahantaradukaṃ'])}, chỉ có chừng ấy câu hỏi. "
            + _v("(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)") + ")",
        "(saṃkhittaṃ. Cetasikadukaakusalasadisaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)":
            f"(đã được tóm lược. Giống như {_of(1, 'Cetasikadukaṃ')}. "
            + _v("(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)") + ")",
        "(Saṃkhittaṃ. Cittasaṃsaṭṭhasamuṭṭhānadukaabyākatasadisaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)":
            f"(Đã được tóm lược. Giống như {_of(2, 'Cittasaṃsaṭṭhasamuṭṭhānadukaṃ')}. "
            + _v("(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)") + ")",
        "(Saṃkhittaṃ. Cittadukasadisaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ)":
            f"(Đã được tóm lược. Giống như {_pf('Cittadukaṃ')}. "
            + _v("(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ)") + ")",
        "(Saṃkhittaṃ. Cittadukasadisaṃ. Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)":
            f"(Đã được tóm lược. Giống như {_pf('Cittadukaṃ')}. "
            + _v("(Sahajātavārampi… pañhāvārampi vitthāretabbaṃ.)") + ")",
        "(sabbattha ekaṃ. Saṃkhittaṃ. Sahajātavārepi… pañhāvārepi ekaṃ sappaccayakusalasadisaṃ)":
            f"(ở mọi chỗ đều có một. Đã được tóm lược. Trong {_SV} cũng… trong {_PV} cũng có một, giống như {_TERM} "
            f"{D.combined_vi(_SAPP, _KUS[0].vi)})",
    },
    "FIXED_NP": {"upādinne khandhe ca mahābhūte ca": f"các khối {_UPD} và các yếu tố cơ bản"},     # (= 3-09)
    "HEADINGS": {
        "Hetuārammaṇapaccayādi": M.GROUP_HEADINGS["Hetu-ārammaṇapaccayādi"],      # the hyphen missing (slip)
        "Abyākatapadaṃ – hetupaccayo": f"{D.pada_vi(_KUS[2])} – {S.cname('hetu')}",   # (formulas «Anulomaṃ – …»)
    },
}
CLOSINGS = {"Mahantaradukakusalattikaṃ niṭṭhitaṃ.":
            f"{C9.TITLES['Mahantaradukaṃ']} với {D.TRIPLETS[0].vi_title} đã hoàn tất."}
TITLES = {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}"}
REUSED = [
    ("Mahantaradukaṃ", "Bộ đôi xen giữa lớn", "1"),
]
NOTES_MD = RAILS_DIR / "notes-rails-4-10.md"
EXTRA = [
    ("Group frames used here (build_rails_4-03_vi.vara_note)", M.vara_rows([
        "(Sahajātavārampi…pe… sampayuttavārampi vitthāretabbaṃ.)",
        "(Sahajātavārampi…pe… pañhāvārampi vitthāretabbaṃ)",
        "(saṃkhittaṃ. Sahajātavārampi…pe… sampayuttavārampi vitthāretabbaṃ)",
    ])),
    ("Termbase notes (reported)", [
        ("Cittadukakusalasadisaṃ / Cetasikadukaakusalasadisaṃ … (notes)", "«giống như thuật ngữ thiện / bất thiện / "
         "không xác định về mặt đạo đức của bộ đôi về …» (no entries; termbase lokiyadukasadisaṃ «giống như bộ đôi "
         "về thế gian», the padaṃ headings «Thuật ngữ …»)"),
        ("sahajātavārādi (note)", "«mục về sự cùng sinh và các mục khác» (no entry; termbase Paṭiccavārādi)"),
        ("kusalanayaṃ (note)", "«phương pháp của thuật ngữ thiện» (no entry; naya «phương pháp» as the verse «Cha "
         "anulomamhi nayā»)"),
        ("majjhimesu tīsu majjhimānulomikāyeva pañhā (note)", "«ở ba câu hỏi ở giữa chỉ có những câu hỏi thuận theo "
         "phần giữa» (no entries; termbase majjhe «ở giữa»)"),
        ("tattakā eva pañhā (note)", "«chỉ có chừng ấy câu hỏi» (no entry)"),
        ("gamanakāle (note)", "«khi … đi đến …» (no entry)"),
        ("tiṇṇannaṃ / chasu / dvīsu (notes)", "«trong ba câu hỏi» / «trong sáu câu hỏi» / «ở hai câu hỏi» (as 3-02 "
         "«tīsupi» «trong cả ba»)"),
        ("Cittaduka-kusalattikaṃ (heading)", "«Bộ đôi về tâm với bộ ba về thiện» (3-09's topic «tâm»)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Nocittasaṃsaṭṭhaṃ … (^7-44-41)", "the pair word «nocittasaṃsaṭṭha» where 3-09 has «cittavisaṃsaṭṭha»: 3-09's "
         "member «không hòa lẫn với tâm»"),
        ("kattabbaṃ (^7-44-14)", "= kātabbaṃ «nên được làm» (spelling)"),
        ("*Hetuārammaṇapaccayādi* (^7-4-2-9-25-3-0)", "the hyphen missing: read as «Hetu-ārammaṇapaccayādi»"),
        ("Sārammaṇo … ārammaṇapaccayena paccayo. ^7-44-6 (no case count)", "kept"),
    ]),
]
FRAGMENT_MISFITS = ("Citta",)                 # termbase gap: no Cittaduka / Cittadukaṃ entry (3-09's topic «tâm»)


def make_engine():
    E = M.MultiDukatika("4-10", make_pairs(), M.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS)
    M.check_titles(E, fragment_misfits=FRAGMENT_MISFITS)
    return E


def notes_md(E):
    return M.multi_notes(E, NAME, "4-10-dukatika-sarammanaduka", M.group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-10", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
