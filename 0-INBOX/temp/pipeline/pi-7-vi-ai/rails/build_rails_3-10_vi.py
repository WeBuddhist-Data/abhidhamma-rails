"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 3-10-upadanagocchaka (the clinging cluster).

Built on build_rails_3-03_vi (the gocchaka-pattern setter: Cluster, gocchaka_pairs, Gocchaka; importlib, read-only)
and the strings of 3-08 (build_rails_3-08_vi, read-only; it chains 3-03 … 3-07). This file gives the cluster
(upādāna «sự bám víu», pi-1 / termbase), its kinds and the chapter's own strings. Exposed for the combined chapters
(4-11 …): UPADANA (Cluster), PAIRS, KINDS, TITLES, VOCAB, make_engine.

usage: python -I -X utf8 -B build_rails_3-10_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_3-10_vi.py --show a b (debug)
       python -I -X utf8 -B build_rails_3-10_vi.py --same     (compare with the chapter as written; writes nothing)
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


G = _load("build_rails_3-03_vi.py", "build_rails_3_03_vi__s10")        # gocchaka-pattern setter (read-only)
K = _load("build_rails_3-08_vi.py", "build_rails_3_08_vi__s10")        # 3-08's strings (read-only)
P, G7 = G.P, G.G7
_c, _n, PAT = G._c, G._n, G.PAT
NAME = "3-10-upadanagocchaka.md"
UPA_N = "sự bám víu"                                                                         # termbase / pi-1
UPADANA = G.Cluster("upa", "upādān", UPA_N, obj=("upādāniy", "anupādāniy"),
                    obj_vi=(f"là đối tượng của {UPA_N}", f"không phải là đối tượng của {UPA_N}"),
                    plural=UPA_N, neuter=True)                                               # («sự …»: no «các»)
PAIRS = G.gocchaka_pairs(UPADANA, ["Upādānadukaṃ", "Upādāniyadukaṃ", "Upādānasampayuttadukaṃ",
                                   "Upādānaupādāniyadukaṃ", "Upādānaupādānasampayuttadukaṃ",
                                   "Upādānavippayuttaupādāniyadukaṃ"])
TITLES = {"Upādānagocchakaṃ": P.gocchaka_title(UPA_N)}                                     # termbase / pi-1
KINDS = {"kāmupādān": f"{UPA_N} vào dục lạc", "diṭṭhupādān": f"{UPA_N} vào quan điểm",       # pi-1
         "sīlabbatupādān": f"{UPA_N} vào giới hạnh và nghi thức",
         "attavādupādān": f"{UPA_N} vào học thuyết về tự ngã"}
UD = f"bộ đôi về {UPA_N}"                                                                 # Upādānadukaṃ
_vn6 = ("mục về sự tùy thuộc, mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn "
        "và mục về sự gắn liền")
NOTES_3_10 = {
    "(Sahajātavāro paṭiccavārasadiso vibhajantena diṭṭhupādānaṃ \"sahajātaṃ kāmupādāna\"nti kātabbaṃ.)":
        f"(Mục về sự cùng sinh giống như {PAT}, khi phân tích nên được làm là “cùng sinh với "
        f"{KINDS['diṭṭhupādān']} mà có {KINDS['kāmupādān']}”.)",                                                  # termbase vibhajantena
    "(yathā lokiyadukaṃ, evaṃ kātabbaṃ. Ninnānākaraṇaṃ)":
        "(cũng như bộ đôi về thế gian, nên được làm như vậy. Không có sự khác biệt)",
    "(Itare dve gaṇanāpi kātabbā. Sahajātavāro paṭiccavārasadiso.)":
        f"(Hai cách đếm còn lại cũng nên được làm. Mục về sự cùng sinh giống như {PAT}.)",   # termbase itare
    "(Saṃkhittaṃ. Ārammaṇapaccayamhi pañca viññāṇā kātabbā.)":
        f"(Đã được tóm lược. Trong {_c('ārammaṇa')}, năm loại thức nên được làm.)",
    "(imesu catūsupi yathā kammapaccaye diṭṭhigatavippayutto lobho dassito evaṃ dassetabbo. Cattāri cattāri pañhā)":
        f"(Trong cả bốn điều kiện này, cũng như sự tham lam {G.DGV} đã được chỉ ra ở {_c('kamma')}, nên được chỉ ra "
        "như vậy. Mỗi điều kiện có bốn câu hỏi)",                                                # termbase dassetabbo
    "(Yathā upādānadukaṃ evaṃ paṭiccavāropi sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi "
    "sampayuttavāropi kātabbā, ninnānākaraṇā, āmasanaṃ nānākaraṇaṃ.)":
        f"(Cũng như {UD}, {_vn6} cũng nên được làm như vậy, không có sự khác biệt, sự đề cập là điểm khác biệt.)",
    "(Ghaṭanā adhipati tīṇi, upādānadukasadisā. Sabbe paccayā upādānadukasadisā. Upādāniye lokuttaraṃ natthi, "
    "paccanīyampi itare dve gaṇanāpi upādānadukasadisaṃ.)":
        f"(Trong kết hợp, {_c('adhipati')} có ba, giống như {UD}. Tất cả các điều kiện đều giống như {UD}. Ở phần về "
        f"những gì là đối tượng của {UPA_N} không có điều vượt thế gian, chiều nghịch và hai cách đếm còn lại cũng "
        f"giống như {UD}.)",                                                          # termbase (note frame)
    "(Saṃkhittaṃ. Āmasanaṃ nānākaraṇaṃ upādānadukasadisaṃ nava pañhā. Rūpaṃ natthi. Evaṃ sabbepi vārā "
    "vitthāretabbā. Arūpaṃyeva.)":
        f"(Đã được tóm lược. Sự đề cập là điểm khác biệt, giống như {UD}, chín câu hỏi. Không có vật chất. Tất cả các "
        "mục cũng nên được trình bày chi tiết như vậy. Chỉ có phi vật chất.)",       # termbase āmasanaṃ
    "(Imaṃ dukaṃ cūḷantaraduke lokiyadukasadisaṃ, ninnānākaraṇaṃ.)":
        "(Bộ đôi này giống như bộ đôi về thế gian trong bộ đôi xen giữa nhỏ, không có sự khác biệt.)",   # (= 3-04)
}
INLINE_3_10 = {
    "(sabbaṃ cakkaṃ kātabbaṃ)": "(tất cả nên được làm thành vòng xoay)",
    "(sabbe cakkā kātabbā)": "(tất cả các vòng xoay nên được làm)",
    "(navapi pañhā kātabbā, rūpaṃ chaḍḍetabbaṃ)": "(cả chín câu hỏi nên được làm, vật chất nên được bỏ ra)",
    "(saṃkhittaṃ, navapi pañhā arūpe dve upādānā)":
        f"(đã được tóm lược, cả chín câu hỏi, ở cõi không hình sắc có hai {UPA_N})",
    "(ārammaṇe noupādānamūlake pañcāyatanañca vatthuñca kātabbā)":
        f"(ở {_c('ārammaṇa')}, trong chuỗi khởi đầu bằng hiện tượng không phải là {UPA_N}, năm lĩnh vực nhận biết và "
        "chỗ dựa nên được làm)",                                                      # termbase pañcāyatanāni
    "(cakkaṃ. Evaṃ navapi pañhā kātabbā)": "(vòng xoay. Cả chín câu hỏi nên được làm như vậy)",
    "(ārabbha kātabbā, ārammaṇādhipatiyeva)":
        "(nên được làm theo cách “lấy làm đối tượng”, chỉ có chủ đạo theo đối tượng)",   # (3-05, 3-07)
    "(paccayasadisaṃ)": "(giống như mục về sự làm điều kiện)",
    "(paccayavārasadisaṃ)": "(giống như mục về sự làm điều kiện)",
    "(ekoyeva kabaḷīkāro āhāro)": "(chỉ một thức ăn trong vai trò dưỡng chất)",         # termbase ekoyeva
    "(rūpajīvitindriyaṃ ekaṃyeva)": "(chỉ một năng lực sống thuộc vật chất)",
    "(iminā kāraṇena nava pañhā kātabbā)": "(chín câu hỏi nên được làm theo cách này)",   # (3-01 iminā kāraṇena)
    "(saṃkhittaṃ, paṭiccasadisaṃ)": f"(đã được tóm lược, giống như {PAT})",
    "(saṃkhittaṃ, sahajātasadisaṃ sahajātaṃ vibhajitabbaṃ, purejātasadisaṃ purejātaṃ)":
        f"(đã được tóm lược, cùng sinh nên được phân tích giống như {_c('sahajāta')}, sinh trước giống như "
        f"{_c('purejāta')})",
    "(yāva asaññasattā )": f"({P.YAVA_A})",                                           # (stray space dropped)
    "(paṭiccasadisaṃ, arūpaṃyeva kātabbaṃ)": f"(giống như {PAT}, chỉ phần phi vật chất nên được làm)",
    "(sabbaṃ paripuṇṇaṃ)": "(tất cả đều đầy đủ)",
    "(yāva kāyaviññāṇaṃ)": "(cho đến thức qua thân)",
    "(imesu sahajātaṃ sahajātasadisaṃ, purejātaṃ purejātasadisaṃ)":
        f"(trong các điều kiện này, cùng sinh giống như {_c('sahajāta')}, sinh trước giống như {_c('purejāta')})",
    "(upādānadukasadisā ninnānā, nava pañhā)": f"(giống như {UD}, không có sự khác biệt, chín câu hỏi)",   # termbase
    "(saṃkhittaṃ, itare dve upādānadukasadisā)": f"(đã được tóm lược, hai câu còn lại giống như {UD})",
    "(heṭṭhā adhipati tīṇi, upādānadukasadisā)": f"(ở phần trước, {_c('adhipati')} có ba, giống như {UD})",
    "(avasesā dvepi ārammaṇādhipati sahajātādhipatipi upādānadukasadisā)":
        f"(cả hai câu còn lại, chủ đạo theo đối tượng và chủ đạo theo sự cùng sinh cũng giống như {UD})",
    "(tīṇipi kātabbā, ghaṭane tīṇipi kātabbā)": "(cả ba nên được làm, trong kết hợp cả ba cũng nên được làm)",
    "(tīṇipi, tīsupi dvepi adhipati kātabbā, ghaṭanādhipatipi tīṇi)":
        f"(cả ba, trong cả ba, cả hai loại chủ đạo nên được làm, {_c('adhipati')} trong các kết hợp cũng có ba)",
    "(evaṃ navapi pañhā kātabbā, āvajjanāpi vuṭṭhānampi natthi)":
        "(cả chín câu hỏi nên được làm như vậy, sự hướng đến và sự xuất khỏi cũng không có)",
    "(tīṇi ghaṭanupanissayepi tīṇi)": f"(có ba, trong {_c('upanissaya')} kết hợp cũng có ba)",
    "(evaṃ navapi kātabbā, ekekassa mūle tīṇi tīṇi pañhā)":
        "(cả chín nên được làm như vậy, ở phần khởi đầu của mỗi cái có ba câu hỏi)",
}
CRIME_FIRST = ("pāṇaṃ", "adinnaṃ", "musā", "pisuṇaṃ", "pharusaṃ", "samphaṃ", "sandhiṃ", "nillopaṃ", "ekāgārikaṃ",
               "paripanthe", "paradāraṃ", "gāmaghātaṃ", "nigamaghātaṃ")
# the cut crime pieces («musā…pe… pisuṇaṃ…pe…») with 1-01's full verb phrases (APPROVED §6: every chapter that cuts
# them copies 1-01)
CRIME_FRAG = {k.split(" ")[0]: v for k, v in P.TR.T1.VP.items()
              if k.split(" ")[0] in CRIME_FIRST and len(k.split(" ")) == 2}
assert set(CRIME_FRAG) == set(CRIME_FIRST), sorted(set(CRIME_FIRST) - set(CRIME_FRAG))
VOCAB = G7.merge(K.VOCAB, {
    "SLIPS": [
        (r"anantarūpanissayo pakatūpanissayo", "anantarūpanissayo, pakatūpanissayo",
         "missing comma between the two sub-kinds (^7-33-76), rendered as meant"),
        (r"cittasamuṭṭhānānañca rūpaṃ", "cittasamuṭṭhānañca rūpaṃ",
         "slip cittasamuṭṭhānānañca rūpaṃ = cittasamuṭṭhānañca rūpaṃ (^7-33-95)"),
    ],
    "INLINE_NOTES": INLINE_3_10,
    "NOTES": NOTES_3_10,
    "PLEX": {"pacchimānaṃ pacchimānaṃ upādānānaṃ khandhānaṃ": ("D", "các khối là sự bám víu sau, sau nữa"),
             "upādānāni maggaṅgāni": ("N", "các chi phần của con đường vốn là sự bám víu")},            # (3-08)
    "FRAG": {**CRIME_FRAG, "senāsanaṃ upanissāya adinnaṃ": "nương tựa vào chỗ ở mà lấy của không được cho",   # (1-01's phrase)
             "uposathakammaṃ katvā": "thực hành ngày trai giới",
             "pubbe samudāciṇṇe kilese": "biết các phiền não đã từng quen khởi lên trước đây",   # (3-07)
             "ariyā maggā vuṭṭhahitvā": "các bậc thánh sau khi xuất khỏi con đường",            # (3-03)
             "vipāko upādānavippayutto eko": "một khối là quả của nghiệp, không gắn liền với sự bám víu"},
    "CLAUSES": {"uposathakammaṃ katvā taṃ paccavekkhati assādeti abhinandati":
                    "thực hành ngày trai giới thì quán xét việc ấy, thỏa thích, vui thích",      # (comma supplied)
                "vicikicchā uddhaccaṃ domanassaṃ uppajjati":
                    "sự hoài nghi, sự xao động, nỗi buồn sinh khởi"},                            # (commas supplied)
    "CLOSING": {"Tatiyo bhāgo niṭṭhito.": "Phần thứ ba đã hoàn tất."},                          # APPROVED §6
})
REUSED = [
    ("upādānā dhammā", "Các hiện tượng là sự bám víu", "1"),
    ("no upādānā dhammā", "Các hiện tượng không phải là sự bám víu", "1"),
    ("upādāniyā dhammā", "Các hiện tượng là đối tượng của sự bám víu", "1"),
    ("anupādāniyā dhammā", "Các hiện tượng không phải là đối tượng của sự bám víu", "1"),
    ("upādānasampayuttā dhammā", "Các hiện tượng gắn liền với sự bám víu", "1"),
    ("upādānavippayuttā dhammā", "Các hiện tượng không gắn liền với sự bám víu", "1"),
    ("upādānā ceva dhammā upādāniyā ca", "Các hiện tượng vừa là sự bám víu vừa là đối tượng của sự bám víu", "1"),
    ("upādāniyā ceva dhammā no ca upādānā",
     "Các hiện tượng là đối tượng của sự bám víu nhưng không phải là sự bám víu", "1"),
    ("upādānā ceva dhammā upādānasampayuttā ca", "Các hiện tượng vừa là sự bám víu vừa gắn liền với sự bám víu", "1"),
    ("upādānasampayuttā ceva dhammā no ca upādānā",
     "Các hiện tượng gắn liền với sự bám víu nhưng không phải là sự bám víu", "1"),
    ("Upādānagocchakaṃ", "Nhóm về sự bám víu", "1"),
    ("kāmupādānaṃ, diṭṭhupādānaṃ, sīlabbatupādānaṃ, attavādupādānaṃ", "sự bám víu vào dục lạc, sự bám víu vào quan "
     "điểm, sự bám víu vào giới hạnh và nghi thức, sự bám víu vào học thuyết về tự ngã", "1"),
]
EXTRA = [
    ("Termbase notes (reported)", [
        ("kāmupādāna- … attavādupādāna- (kinds)", "pi-1 rails «sự bám víu vào dục lạc / quan điểm / giới hạnh và nghi "
         "thức / học thuyết về tự ngã» (asserted; no termbase entries)"),
        ("upādānā / upādāne (plural)", "«sự bám víu» without «các» (a «sự …» noun, as 3-08's parāmāsa)"),
        ("cut crime pieces (musā…pe… pisuṇaṃ…pe… …)", "1-01's full verb phrases (APPROVED §6), read from 1-01's table"),
        ("Nahetuyā / Naārammaṇapaccayādi", "frame-level (coordinator; 1-01's heading)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("… cittasamuṭṭhānañca rūpaṃ, kāmupādānaṃ…pe… (^7-33-1)", "an accusative left alone after the list: no verb "
         "added (as 3-03's «bhavāsavaṃ»)"),
        ("vipāko upādānavippayutto eko…pe… (^7-33-82)", "the cut number keeps its noun (1-02): «một khối …»"),
        ("… taṃ paccavekkhati assādeti abhinandati / vicikicchā uddhaccaṃ domanassaṃ uppajjati", "commas supplied"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-3-10.md"


def make_engine():
    return G.Gocchaka("3-10", UPADANA, PAIRS, VOCAB, titles=TITLES, kinds=KINDS, neuter=True)


def main():
    E = make_engine()
    if len(sys.argv) > 1 and sys.argv[1] == "--same":
        G.same(E, NAME)
        return
    E.run(NAME, "adh-3-10", NOTES_MD, lambda e: G.gocchaka_notes(e, NAME, "3-10-upadanagocchaka", VOCAB, EXTRA,
                                                                   REUSED), REUSED)


if __name__ == "__main__":
    main()
