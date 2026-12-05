"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 3-02-culantaraduka (the minor intermediate pairs).

Built on build_rails_3-01_vi (the pair-family setter: Pair, members, pair notes; importlib, read-only), which runs
1-02's triplet slots, 1-01's body frames and 2-07's install. This file gives the seven pairs (sappaccaya,
saṅkhata, sanidassana, sappaṭigha, rūpī, lokiya, kenaci viññeyya), their members (pi-1 rails / termbase) and the
chapter's own strings.

usage: python -I -X utf8 -B build_rails_3-02_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_3-02_vi.py --show a b (debug)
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


P = _load("build_rails_3-01_vi.py", "build_rails_3_01_vi__p")          # pair-family setter (read-only)
NAME = "3-02-culantaraduka.md"
_c = S.cname
PAT = P.PAT

SAPPACCAYA = P.aa_member("sappaccaya", "sappaccay", "có điều kiện")                       # pi-1
APPACCAYA = P.aa_member("appaccaya", "appaccay", "không có điều kiện")
SANKHATA = P.aa_member("sankhata", "saṅkhat", "do điều kiện tạo thành")
ASANKHATA = P.aa_member("asankhata", "asaṅkhat", "không do điều kiện tạo thành")
SANIDASSANA = P.aa_member("sanidassana", "sanidassan", "thấy được")
ANIDASSANA = P.aa_member("anidassana", "anidassan", "không thấy được")
SAPPATIGHA = P.aa_member("sappatigha", "sappaṭigh", "có tính va chạm")
APPATIGHA = P.aa_member("appatigha", "appaṭigh", "không có tính va chạm")
RUPI = P.i_member("rupi", "rūp", "thuộc vật chất")                                       # termbase rūpī
ARUPI = P.i_member("arupi", "arūp", "phi vật chất")
LOKIYA = P.aa_member("lokiya", "lokiy", "thuộc thế gian")
LOKUTTARA = P.aa_member("lokuttara", "lokuttar", "vượt thế gian")
KV = P.compound("kv", "có thể được một loại thức nào đó nhận biết", ["kenaci "], "viññeyy")   # termbase viññeyya-
KN = P.compound("kn", "không thể được một loại thức nào đó nhận biết", ["kenaci "], "naviññeyy")
PAIRS = [
    P.PairDef("Sappaccayadukaṃ", "những gì có điều kiện", SAPPACCAYA, APPACCAYA),               # termbase
    P.PairDef("Saṅkhatadukaṃ", "những gì do điều kiện tạo thành", SANKHATA, ASANKHATA),
    P.PairDef("Sanidassanadukaṃ", "những gì thấy được", SANIDASSANA, ANIDASSANA),
    P.PairDef("Sappaṭighadukaṃ", "những gì có tính va chạm", SAPPATIGHA, APPATIGHA),
    P.PairDef("Rūpīdukaṃ", "những gì thuộc vật chất", RUPI, ARUPI),
    P.PairDef("Lokiyadukaṃ", "thế gian", LOKIYA, LOKUTTARA),
    P.PairDef("Kenaciviññeyyadukaṃ", "những gì có thể được một loại thức nào đó nhận biết", KV, KN),  # APPROVED §6
]
TITLES = {"Cūḷantaradukaṃ": "Bộ đôi xen giữa nhỏ"}                                          # pi-1 / termbase
APO = "yếu tố nước"                                                                         # termbase āpodhātu
FOOD = "thức ăn trong vai trò dưỡng chất"                                                   # (1-01 kabaḷīkāro āhāro)
INDR = {"itthindriy": "năng lực nữ tính", "purisindriy": "năng lực nam tính", "jīvitindriy": "năng lực sống"}
VANNA = "sự thành tựu về vẻ đẹp"                                                             # termbase vaṇṇasampadaṃ
LOKU = "phần về những gì vượt thế gian"                                                     # termbase lokuttare
MAT_A = "ma trận của chiều thuận"                                                           # termbase anulomamātikā
_n = P._n
_vn = (lambda *ws: ", ".join(ws[:-1]) + " và " + ws[-1])
VARA_ALL = _vn("Mục về sự cùng sinh", "mục về sự làm điều kiện", "mục về sự nương tựa", "mục về sự hòa lẫn",
               "mục về sự gắn liền")
NOTES_3_02 = {
    "(Appaṭighamūlakaṃ itarepi dve pañhā kātabbā. Ghaṭanepi tīṇi pañhā kātabbā. Ajjhattikā bāhirā mahābhūtā sabbe "
    "jānitvā kātabbā.)":
        "(Chuỗi khởi đầu bằng hiện tượng không có tính va chạm: hai câu hỏi còn lại cũng nên được làm. Trong kết hợp, ba "
        "câu hỏi cũng nên được làm. Tất cả các yếu tố cơ bản thuộc phần bên trong, thuộc phần bên ngoài nên được làm "
        "sau khi đã biết rõ.)",
    "(Avasesā pañca pañhā paṭiccavārasadisā.)": f"(Năm câu hỏi còn lại giống như {PAT}.)",
    "(Evaṃ paccanīyādīni gaṇanāpi sampayuttavārepi sabbe kātabbā. Ekoyeva pañho)":
        "(Như vậy, cả các cách đếm theo chiều nghịch và các cách đếm khác, cả trong mục về sự gắn liền, tất cả nên được "
        "làm. Chỉ có một câu hỏi)",
    "(Evaṃ paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi vitthāretabbo, sabbattha ekāyeva pañhā.)":
        f"({_vn('Mục về sự làm điều kiện', 'mục về sự nương tựa', 'mục về sự hòa lẫn', 'mục về sự gắn liền')} cũng nên "
        "được trình bày chi tiết như vậy, ở mọi chỗ chỉ một câu hỏi.)",                 # termbase ekāyeva
    "(Evaṃ sabbe kātabbā.)": "(Tất cả nên được làm như vậy.)",
    "(Imaṃ dukaṃ yathā sappaccayadukaṃ, evaṃ gaṇetabbaṃ, ninnānākaraṇaṃ.)":
        "(Bộ đôi này, cũng như bộ đôi về những gì có điều kiện, nên đếm như vậy, không có sự khác biệt.)",
    "(Nissayavāropi evaṃ kātabbo.)": "(Mục về sự nương tựa cũng nên được làm như vậy.)",
    "(Sahajātapaccaye satta, iha ghaṭanā natthi. Aññamaññapaccaye cha, nissayapaccaye satta pañhā, iha ghaṭanā "
    "natthi)":
        f"(Ở {_c('sahajāta')} có bảy, ở đây không có kết hợp. Ở {_c('aññamañña')} có sáu, ở {_c('nissaya')} có bảy câu "
        f"hỏi, ở đây không có kết hợp)",
    "(Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi evaṃ vitthāretabbā. Paccayavāre "
    "vatthu ca pañcāyatanāni ca dassetabbāni. Yathā yathā labbhati taṃ taṃ kātabbaṃ)":
        f"({VARA_ALL} cũng nên được trình bày chi tiết như vậy. Trong mục về sự làm điều kiện, chỗ dựa và năm lĩnh vực "
        "nhận biết nên được chỉ ra. Có thể có như thế nào thì điều ấy nên được làm như thế ấy)",
    "(Saṃkhittaṃ, sabbe kātabbā.)": "(Đã được tóm lược, tất cả nên được làm.)",
    "(Saṃsaṭṭhavārepi sabbattha ekaṃ, saṃkhittaṃ. Avigatapaccayā, ekāyeva pañhā. Dvepi vārā kātabbā.)":
        f"(Trong mục về sự hòa lẫn cũng ở mọi chỗ đều có một, đã được tóm lược. {cap(_c('avigata'))}, chỉ một câu "
        "hỏi. Cả hai mục nên được làm.)",
    "(Saṃsaṭṭhavāro evaṃ vitthāretabbo, saha gaṇanāhi dve pañhā)":
        "(Mục về sự hòa lẫn nên được trình bày chi tiết như vậy, cùng với các cách đếm, hai câu hỏi)",
}
INLINE_3_02 = {
    "(anulomamātikā gaṇetabbā)": f"(nên đếm {MAT_A})",
    "(anulomamātikā kātabbā)": f"({MAT_A} nên được làm)",
    "(avasesā dvepi pañhā kātabbā, paṭisandhi kabaḷīkāro āhāro dvīsupi kātabbo agge)":
        f"(cả hai câu hỏi còn lại nên được làm, sự kết nối tái sinh, {FOOD} nên được làm ở phần đầu trong cả hai)",
    "(dve pañhā upanissayamūlaṃ)": f"(hai câu hỏi, {low(S.mulaka_of('upanissaya'))})",
    "(dvinnampi mūlā kātabbā)": "(phần khởi đầu của cả hai nên được làm)",
    "(evaṃ avasesā pañhā, pavattipaṭisandhi vibhajitabbā)":
        "(các câu hỏi còn lại cũng như vậy, đời sống và sự kết nối tái sinh nên được phân tích)",
    "(evaṃ cattāripi gaṇanā paripuṇṇā)": "(như vậy cả bốn cách đếm đều đầy đủ)",
    "(evaṃ paccanīyagaṇanāpi kātabbā)": "(cách đếm theo chiều nghịch cũng nên được làm như vậy)",
    "(evaṃ sabbaṃ sappaccayagaṇanāhi saddhiṃ kātabbaṃ)":
        "(tất cả nên được làm như vậy, cùng với các cách đếm của bộ đôi về những gì có điều kiện)",
    "(ime ajjhattikabāhirā mahābhūtā kātabbā)":
        "(các yếu tố cơ bản thuộc phần bên trong và thuộc phần bên ngoài này nên được làm)",
    "(itarepi dve kātabbā. Saṃkhittaṃ)": "(hai câu còn lại cũng nên được làm. Đã được tóm lược)",
    "(itarepi dve pañhā kātabbā)": "(hai câu hỏi còn lại cũng nên được làm)",      # termbase itare
    "(lokuttare arūpe vipākanti niyāmetabbaṃ)":
        f"(ở {LOKU}, ở cõi không hình sắc, nên được xác định là “quả của nghiệp”)",
    "(naanantarapadādī paccanīyasadisā)":
        f"(các thuật ngữ khởi đầu bằng {_n('anantara')} giống như chiều nghịch)",
    "(nasamanantarapadādī paccanīyasadisā)":
        f"(các thuật ngữ khởi đầu bằng {_n('samanantara')} giống như chiều nghịch)",
    "(nahetupaccayā nava pañhā, ahetukanti niyāmetabbaṃ)":
        f"({S.nabl('hetu')} có chín câu hỏi, nên được xác định là “không có gốc rễ”)",
    "(naāsevanamūlake lokuttare suddhake vipākoti niyāmetabbaṃ, avasesā pakatikāyeva)":
        f"(trong chuỗi khởi đầu bằng {_n('āsevana')}, ở {LOKU}, ở phần đơn thuần, nên được xác định là “quả của "
        "nghiệp”, các phần còn lại vẫn như bình thường)",                                      # termbase suddhake
    "(pañca pañhā, ghaṭanā natthi)": "(năm câu hỏi, không có kết hợp)",
    "(paṭiccasadisaṃ yāva asaññasattā)": f"(giống như {PAT}, {P.YAVA_A})",
    "(paṭiccasadisaṃ)": f"(giống như {PAT})",                                                # (= 2-02)
    "(paṭiccasadisā paṭhamapañhā)": f"(câu hỏi thứ nhất giống như {PAT})",
    "(paṭisandhi kātabbā)": "(sự kết nối tái sinh nên được làm)",
    "(paṭisandhi vajjetabbā, kaṭattārūpā ca)":
        "(sự kết nối tái sinh nên được loại trừ, và vật chất do nghiệp đã tạo sinh ra)",
    "(sabbattha ekāyeva pañhā)": "(ở mọi chỗ chỉ một câu hỏi)",
    "(sabbaṃ saṃkhittaṃ)": "(tất cả đã được tóm lược)",
    "(sabbe kātabbā)": "(tất cả nên được làm)",
    "(saṃkhittaṃ, sabbe kātabbā)": "(đã được tóm lược, tất cả nên được làm)",
    "(Yāva asaññasattā)": f"({cap(P.YAVA_A)})",
    "(tīsupi jīvitindriyaṃ agge kātabbaṃ)": "(trong cả ba, năng lực sống nên được làm ở phần đầu)",
    "(tīsupi kabaḷīkāro āhāro kātabbo)": f"(trong cả ba, {FOOD} nên được làm)",
    "(tīsupi rūpajīvitindriyaṃ)": "(trong cả ba, năng lực sống thuộc vật chất)",
}
VOCAB = P.G7.merge(P.G7.member_vocab([]), {
    "SLIPS": list(P.G7.GROUP_SLIPS) + [
        (r"\blokuttarasa\b", "lokuttarassa", "slip lokuttarasa = lokuttarassa (APPROVED §6)"),
    ],
    "INLINE_NOTES": {**P.PAIR_NOTES, **INLINE_3_02},
    "NOTES": NOTES_3_02,
    "LINE_FIX": [("^7-25-79", "– là quả của nghiệp, không có", "– một khối là quả của nghiệp, không có")],   # cut noun
    "FRAG": {"dānaṃ": "bố thí", "sīlaṃ": "giới hạnh",                                         # the cut objects bare
             "vaṇṇasampadaṃ patthayamāno dānaṃ": f"trong khi mong ước {VANNA} mà bố thí"},    # termbase patthayamāno
    "ACC_OBJ": {"rūpaṃ": "vật chất", "āpodhātuṃ": APO, "kabaḷīkāraṃ āhāraṃ": FOOD,
                **{k + "aṃ": v for k, v in INDR.items()}},
    "NOUNS": {"āpodhātu": (APO + "{M}", False), "āpodhātuṃ": (APO + "{M}", False)},
    "FIXED_NP": {"āpodhātu": APO, **{k + "aṃ": v for k, v in INDR.items()}},
    "CA_PRODUCTS": {"āpodhātu ca": APO},
    "PLEX": {"āpodhātu": ("N", APO), "āpodhātuyā": ("D", APO), "kabaḷīkārassa āhārassa": ("D", FOOD),
             "vaṇṇasampadā": ("N", VANNA),
             **{k + "aṃ": ("N", v) for k, v in INDR.items()}, **{k + "assa": ("D", v) for k, v in INDR.items()}},
    "HEADINGS": {"Vipākāhārapaccayā": f"{cap(_c('vipāka'))} và {_c('āhāra')}"},
})
REUSED = [
    ("sappaccayā dhammā", "Các hiện tượng có điều kiện", "1"),
    ("appaccayā dhammā", "Các hiện tượng không có điều kiện", "1"),
    ("saṅkhatā dhammā", "Các hiện tượng do điều kiện tạo thành", "1"),
    ("asaṅkhatā dhammā", "Các hiện tượng không do điều kiện tạo thành", "1"),
    ("sanidassanā dhammā", "Các hiện tượng thấy được", "1"),
    ("anidassanā dhammā", "Các hiện tượng không thấy được", "1"),
    ("sappaṭighā dhammā", "Các hiện tượng có tính va chạm", "1"),
    ("appaṭighā dhammā", "Các hiện tượng không có tính va chạm", "1"),
    ("rūpino dhammā", "Các hiện tượng thuộc vật chất", "1"),
    ("arūpino dhammā", "Các hiện tượng phi vật chất", "1"),
    ("lokiyā dhammā", "Các hiện tượng thuộc thế gian", "1"),
    ("lokuttarā dhammā", "Các hiện tượng vượt thế gian", "1"),
    ("Cūḷantaradukaṃ", "Bộ đôi xen giữa nhỏ", "1"),
]
EXTRA = [
    ("New pair strings of the chapter", [
        ("anidassanaṃ cittasamuṭṭhānañca rūpaṃ / anidassanānaṃ cittasamuṭṭhānānañca rūpānaṃ (member on matter)",
         "«vật chất do tâm sinh ra không thấy được» (the member after the matter phrase, as 1-02 and 2-17)"),
        ("sanidassanañca anidassanañca cittasamuṭṭhānañca rūpaṃ (two members joined)",
         "«vật chất do tâm sinh ra thấy được và không thấy được»"),
        ("kenaci viññeyyā ca kenaci naviññeyyā ca tayo khandhā",
         "«ba khối có thể được một loại thức nào đó nhận biết và không thể được một loại thức nào đó nhận biết»"),
        ("… sappaṭighānañca appaṭighānañca…pe… (a joined pair cut before its noun)",
         "«cho những gì có tính va chạm và không có tính va chạm…»"),
        ("…, lokiye ekaṃ, lokuttare tīṇi (member locative with a count)",
         "«…, ở phần về những gì thuộc thế gian có một, ở phần về những gì vượt thế gian có ba» (termbase lokuttare)"),
        ("arūpino khandhe (acc. pl. = nom. pl. of the i-stem)", "«các khối phi vật chất»"),
        ("vaṇṇasampadaṃ patthayamāno dānaṃ…pe… sīlaṃ…pe… uposathakammaṃ karoti, vaṇṇasampadā saddhāya…",
         "«trong khi mong ước sự thành tựu về vẻ đẹp mà bố thí… giới hạnh… thực hành ngày trai giới, sự thành tựu về vẻ "
         "đẹp làm điều kiện … cho niềm tin…» (the frame kept whole after the narrative)"),
        ("āpodhātu / itthindriyaṃ / purisindriyaṃ / jīvitindriyaṃ / kabaḷīkāraṃ āhāraṃ",
         f"{APO} / {INDR['itthindriy']} / {INDR['purisindriy']} / {INDR['jīvitindriy']} / {FOOD}"),
    ]),
    ("Termbase notes (reported)", [
        ("Kenaciviññeyyadukaṃ (heading)", "«Bộ đôi về những gì có thể được một loại thức nào đó nhận biết» (APPROVED §6: "
         "the Kenaci viññeyya heading aligned to viññeyya- «có thể được … nhận biết»; the termbase heading entry has "
         "«… có thể nhận biết»): adherence miss, decision-level"),
        ("kenaci viññeyya / kenaci naviññeyya (members)", "«có thể được một loại thức nào đó nhận biết» / «không thể được "
         "một loại thức nào đó nhận biết» (termbase Kenaci, viññeyyaṃ, naviññeyyo; pi-1 «mà một loại thức nào đó có "
         "thể nhận biết» not used: APPROVED §5)"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
        ("Naārammaṇapaccayādi (heading)", "1-01's «… và các phần khác» (termbase «… và các mục khác»): frame-level"),
        ("pakatikāyeva (note)", "«vẫn như bình thường» (no termbase entry)"),
        ("mūlā / mūlaṃ (notes)", "«phần khởi đầu» (as 3-01; no entry for this sense)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("cakkhuṃ…pe… vatthuṃ anidassane khandhe aniccato… / … garuṃ katvā (^7-25-35, ^7-25-36, ^7-25-151)",
         "two objects with no «…» or comma between: a comma supplied («chỗ dựa, các khối không thấy được»)"),
        ("Sappaṭigho dhammo appaṭighassa dhammassa atthipaccayena paccayo sahajātaṃ, purejātaṃ. (^7-25-83)",
         "the dash before the labels missing: 1-01's «…: cùng sinh, sinh trước.»"),
        ("lokuttarasa (^7-25-156)", "= lokuttarassa (APPROVED §6 slip list)"),
        ("kāyaviññāṇasahagataṃ…pe… arūpiṃ ekaṃ khandhañca vatthuñca paccayā … (^7-25-102, ^7-25-106)",
         "1-01's rule joins the cut modifier to the next noun phrase: «một khối có thức qua thân đi kèm… phi vật chất "
         "và chỗ dựa»"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-3-02.md"


def make_engine():
    return P.Pair("3-02", PAIRS, VOCAB, titles=TITLES)


def main():
    E = make_engine()
    E.run(NAME, "adh-3-02", NOTES_MD, lambda e: P.pair_notes(e, NAME, "3-02-culantaraduka", VOCAB, EXTRA, REUSED),
          REUSED)


if __name__ == "__main__":
    main()
