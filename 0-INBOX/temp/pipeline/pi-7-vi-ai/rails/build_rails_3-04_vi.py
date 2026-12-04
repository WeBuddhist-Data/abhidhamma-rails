"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 3-04-sannojanagocchaka (the fetter cluster).

Built on build_rails_3-03_vi (the gocchaka-pattern setter: Cluster, gocchaka_pairs, Gocchaka; importlib, read-only),
which runs 3-01's Pair, 1-02's triplet slots, 1-01's body frames and 2-07's install. This file gives the cluster
(saññojana «xiềng xích», pi-1 / termbase), its kinds and the chapter's own strings.

usage: python -I -X utf8 -B build_rails_3-04_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_3-04_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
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


G = _load("build_rails_3-03_vi.py", "build_rails_3_03_vi__s")          # gocchaka-pattern setter (read-only)
P, G7 = G.P, G.G7
_c, _n, PAT = G._c, G._n, G.PAT
NAME = "3-04-sannojanagocchaka.md"
SANN = G.Cluster("sann", "saññojan", "xiềng xích", obj=("saññojaniy", "asaññojaniy"),     # pi-1 / termbase
                 obj_vi=("là đối tượng của xiềng xích", "không phải là đối tượng của xiềng xích"), neuter=True)
PAIRS = G.gocchaka_pairs(SANN, ["Saññojanadukaṃ", "Saññojaniyadukaṃ", "Saññojanasampayuttadukaṃ",
                                "Saññojanasaññojaniyadukaṃ", "Saññojanasaññojanasampayuttadukaṃ",
                                "Saññojanavippayuttasaññojaniyadukaṃ"])
TITLES = {"Saññojanagocchakaṃ": P.gocchaka_title("xiềng xích")}                           # termbase / pi-1
KINDS = {"kāmarāgasaññojan": "xiềng xích tham đắm dục lạc", "paṭighasaññojan": "xiềng xích ác cảm",   # pi-1
         "mānasaññojan": "xiềng xích kiêu mạn", "diṭṭhisaññojan": "xiềng xích quan điểm",
         "vicikicchāsaññojan": "xiềng xích hoài nghi",
         "sīlabbataparāmāsasaññojan": "xiềng xích hiểu sai lệch về giới hạnh và nghi thức",
         "bhavarāgasaññojan": "xiềng xích tham đắm hiện hữu", "issāsaññojan": "xiềng xích ganh tị",
         "macchariyasaññojan": "xiềng xích keo kiệt", "avijjāsaññojan": "xiềng xích vô minh"}
_vn = (lambda *ws: ", ".join(ws[:-1]) + " và " + ws[-1])
NOTES_3_04 = {
    "(Ārammaṇapaccaye rūpaṃ natthi. Adhipatipaccayo hetusadiso, vicikicchāsaññojanaṃ natthi.)":
        f"(Trong {_c('ārammaṇa')} không có vật chất. {cap(_c('adhipati'))} giống như {_c('hetu')}, không có xiềng "
        "xích hoài nghi.)",
    "(Saṃkhittaṃ. Āsavagocchakasadisaṃ. Naārammaṇāpi sabbe uddharitabbā.)":
        f"(Đã được tóm lược. Giống như nhóm về ô nhiễm. Tất cả các {_n('ārammaṇa')} cũng nên được trích xuất.)",
                                                                                     # termbase uddharitabbā
    "(Evaṃ itarepi dve gaṇanā ca nissayavāro ca kātabbo.)":
        "(Hai cách đếm còn lại và mục về sự nương tựa cũng nên được làm như vậy.)",   # termbase itare
    "(Saṃsaṭṭhavāropi sampayuttavāropi evaṃ kātabbā.)":
        "(Mục về sự hòa lẫn và mục về sự gắn liền cũng nên được làm như vậy.)",
    "(Cūḷantaraduke lokiyadukasadisaṃ, ninnānākaraṇaṃ.)":
        "(Giống như bộ đôi về thế gian trong bộ đôi xen giữa nhỏ, không có sự khác biệt.)",  # termbase
    "(Itare dve gaṇanāpi sampayuttavāropi kātabbo.)":
        "(Hai cách đếm còn lại và mục về sự gắn liền cũng nên được làm.)",
    "(Saññojanagocchake paṭhamadukasadisaṃ.)": "(Giống như bộ đôi thứ nhất trong nhóm về xiềng xích.)",   # termbase
    "(Evaṃ imampi dukaṃ vitthāretabbaṃ, ninnānākaraṇaṃ ṭhapetvā lokuttaraṃ)":
        "(Bộ đôi này cũng nên được trình bày chi tiết như vậy, không có sự khác biệt, trừ điều vượt thế gian ra)",
    "(Evaṃ itare dve gaṇanāpi sahajātavāropi kātabbo. Paccayavāropi nissayavāropi saṃsaṭṭhavāropi "
    "sampayuttavāropi paṭiccavārasadisā.)":
        "(Hai cách đếm còn lại và mục về sự cùng sinh cũng nên được làm như vậy. "
        f"{_vn('Mục về sự làm điều kiện', 'mục về sự nương tựa', 'mục về sự hòa lẫn', 'mục về sự gắn liền')} cũng "
        f"giống như {PAT}.)",
    "(Saṃkhittaṃ. Evaṃ nava pañhā kātabbā. Tīsuyeva padesu parivattetabbā, nānākkhaṇikā natthi.)":
        "(Đã được tóm lược. Chín câu hỏi nên được làm như vậy. Chỉ nên được hoán đổi trong ba thuật ngữ, không có "
        "khác thời điểm.)",                                                        # termbase Tīsuyeva, parivattetabbā
    "(Imaṃ dukaṃ cūḷantaraduke lokiyadukasadisaṃ ninnānākaraṇaṃ.)":
        "(Bộ đôi này giống như bộ đôi về thế gian trong bộ đôi xen giữa nhỏ, không có sự khác biệt.)",
}
INLINE_3_04 = {
    "(evaṃ sabbaṃ gaṇetabbaṃ)": "(tất cả nên đếm như vậy)",
    "(yattha yattha vatthu labbhati, tattha tattha ninnetabbaṃ)":
        "(chỗ dựa có thể có ở chỗ nào thì nên đưa vào ở chỗ ấy)",                   # termbase ninnetabbaṃ, labbhati
    "(evaṃ nava pañhā. Arūpāyeva kātabbā)": "(như vậy có chín câu hỏi. Chỉ phần phi vật chất nên được làm)",
    "(ārabbhayeva kātabbā)": "(chỉ nên được làm theo cách “lấy làm đối tượng”)",
    "(garukārammaṇā)": "(với các đối tượng được trân trọng)",                       # (3-03 «(tīṇi, garukārammaṇā)»)
    "(tiṇṇampi ārammaṇādhipati, sahajātādhipatipi kātabbā, vibhajitabbā tīṇipi)":
        "(ở cả ba, chủ đạo theo đối tượng và chủ đạo theo sự cùng sinh cũng nên được làm, cả ba đều nên được phân "
        "tích)",                                                                    # termbase vibhajitabbā
    "(evaṃ dvepi kātabbā)": "(cả hai cũng nên được làm như vậy)",
    "(evaṃ tīṇipi)": "(cả ba cũng như vậy)",
    "(vibhajitabbaṃ)": "(nên được phân tích)",                                      # termbase vibhajitabbaṃ
    "(saṃkhittaṃ, āsavasadisaṃ)": "(đã được tóm lược, giống như phần về ô nhiễm)",
    "(āsavasadisaṃ)": "(giống như phần về ô nhiễm)",
    "(vibhajitabbaṃ āsavasadisaṃ)": "(nên được phân tích giống như phần về ô nhiễm)",
    "(anulomamātikā)": f"({G.Q.MAT_A})",                                             # (3-02 anulomamātikā)
    "(yāva asaññasattā, saṃkhittaṃ)": f"({P.YAVA_A}, đã được tóm lược)",
    "(yāva paṭisandhi)": "(cho đến sự kết nối tái sinh)",
    "(paṭiccasadisā)": f"(giống như {PAT})",                                          # (= 3-02 «(paṭiccasadisaṃ)»)
    "(saṃkhittaṃ, evaṃ kātabbaṃ)": "(đã được tóm lược, nên được làm như vậy)",
    "(yāva mahābhūtā)": "(cho đến các yếu tố cơ bản)",
    "(imāsu tīsupi pañhāsu ārammaṇādhipatipi sahajātādhipatipi kātabbā)":
        "(trong cả ba câu hỏi này, chủ đạo theo đối tượng và chủ đạo theo sự cùng sinh cũng nên được làm)",
    "(ninnānākaraṇaṃ, vibhajanā natthi. Ārammaṇasadisā)":
        f"(không có sự khác biệt, không có sự phân tích. Giống như {_c('ārammaṇa')})",
    "(ārammaṇanayena kātabbā)": f"(nên được làm theo cách của {_c('ārammaṇa')})",
    "(anulomapadāni kātabbāni)": "(các thuật ngữ của chiều thuận nên được làm)",     # (2-15 anulomapadāni)
    "(yāva asaññasattā, mahābhūtā)": f"({P.YAVA_A}, các yếu tố cơ bản)",
    "(dve pañhā kātabbā)": "(hai câu hỏi nên được làm)",                             # (= 2-03, 2-06)
}
VOCAB = G7.merge(G.VOCAB, {
    "SLIPS": [],
    "LINE_FIX": [("^7-27-30", "Cùng sinh – không phải là xiềng xích…", "Cùng sinh – một khối không phải là xiềng xích…")],
    "INLINE_NOTES": INLINE_3_04,
    "NOTES": NOTES_3_04,
    "HEADINGS": {"1-7. Paṭiccavārādi": "1-7. Mục về sự tùy thuộc và các mục khác"},   # termbase Paṭiccavārādi
})
REUSED = [
    ("saṃyojanā dhammā", "Các hiện tượng là xiềng xích", "1"),
    ("no saṃyojanā dhammā", "Các hiện tượng không phải là xiềng xích", "1"),
    ("saṃyojaniyā dhammā", "Các hiện tượng là đối tượng của xiềng xích", "1"),
    ("asaṃyojaniyā dhammā", "Các hiện tượng không phải là đối tượng của xiềng xích", "1"),
    ("saṃyojanasampayuttā dhammā", "Các hiện tượng gắn liền với xiềng xích", "1"),
    ("saṃyojanavippayuttā dhammā", "Các hiện tượng không gắn liền với xiềng xích", "1"),
    ("saṃyojanā ceva dhammā saṃyojaniyā ca", "Các hiện tượng vừa là xiềng xích vừa là đối tượng của xiềng xích", "1"),
    ("saṃyojaniyā ceva dhammā no ca saṃyojanā",
     "Các hiện tượng là đối tượng của xiềng xích nhưng không phải là xiềng xích", "1"),
    ("saṃyojanā ceva dhammā saṃyojanasampayuttā ca", "Các hiện tượng vừa là xiềng xích vừa gắn liền với xiềng xích",
     "1"),
    ("saṃyojanasampayuttā ceva dhammā no ca saṃyojanā",
     "Các hiện tượng gắn liền với xiềng xích nhưng không phải là xiềng xích", "1"),
    ("Saṃyojanagocchakaṃ", "Nhóm về xiềng xích", "1"),
    ("kāmarāgasaṃyojanaṃ … avijjāsaṃyojanaṃ (the ten fetters)", "xiềng xích tham đắm dục lạc, xiềng xích ác cảm, "
     "xiềng xích kiêu mạn, xiềng xích quan điểm, xiềng xích hoài nghi, xiềng xích hiểu sai lệch về giới hạnh và nghi "
     "thức, xiềng xích tham đắm hiện hữu, xiềng xích ganh tị, xiềng xích keo kiệt, xiềng xích vô minh", "1"),
]
EXTRA = [
    ("Termbase notes (reported)", [
        ("paṭigha- / bhavarāga- / issā- / macchariyasaññojanaṃ (kinds)", "no termbase entries: pi-1 rails «xiềng xích ác "
         "cảm / tham đắm hiện hữu / ganh tị / keo kiệt» (asserted)"),
        ("saññojana (pi-7 spelling) = saṃyojana (pi-1)", "«xiềng xích», members as pi-1 (asserted)"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
        ("āsavasadisaṃ (notes)", "«giống như phần về ô nhiễm» (no entry; termbase lokuttare «phần về những gì …»)"),
        ("ārabbhayeva / ārammaṇanayena (notes)", "«chỉ … theo cách “lấy làm đối tượng”» / «theo cách của điều kiện đối "
         "tượng» (no entries)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("purimā purimā nosaññojanā khandhā pacchimānaṃ…pe… (^7-27-20, ^7-27-74)", "the cut dative keeps a pronoun: "
         "«… trước, trước nữa cho những gì sau…» (3-03's frame)"),
        ("… hetupaccayā (yāva paṭisandhi), ekaṃ mahābhūtaṃ…pe… (^7-27-51)", "the explanation after the note and a "
         "comma, no dash (3-03's frame)"),
        ("ahetukaṃ saññojanavippayuttaṃ ekaṃ khandhaṃ…pe… (yāva asaññasattā) (^7-27-58)", "the verb cut: the noun phrase "
         "alone"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-3-04.md"


def make_engine():
    return G.Gocchaka("3-04", SANN, PAIRS, VOCAB, titles=TITLES, kinds=KINDS, neuter=True)


def main():
    E = make_engine()
    E.run(NAME, "adh-3-04", NOTES_MD, lambda e: G.gocchaka_notes(e, NAME, "3-04-sannojanagocchaka", VOCAB, EXTRA,
                                                                   REUSED), REUSED)


if __name__ == "__main__":
    main()
