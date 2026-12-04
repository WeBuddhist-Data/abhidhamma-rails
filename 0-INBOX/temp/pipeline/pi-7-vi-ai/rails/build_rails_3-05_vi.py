"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 3-05-ganthagocchaka (the tie cluster).

Built on build_rails_3-03_vi (the gocchaka-pattern setter: Cluster, gocchaka_pairs, Gocchaka; importlib, read-only)
and the strings of 3-04 (build_rails_3-04_vi, read-only). This file gives the cluster (gantha «nút thắt», pi-1 /
termbase), its kinds and the chapter's own strings.

usage: python -I -X utf8 -B build_rails_3-05_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_3-05_vi.py --show a b (debug)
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


G = _load("build_rails_3-03_vi.py", "build_rails_3_03_vi__s5")         # gocchaka-pattern setter (read-only)
F = _load("build_rails_3-04_vi.py", "build_rails_3_04_vi__s5")         # 3-04's strings (read-only)
P, G7 = G.P, G.G7
_c, _n, PAT = G._c, G._n, G.PAT
NAME = "3-05-ganthagocchaka.md"
GANTHA = G.Cluster("gantha", "ganth", "nút thắt", obj=("ganthaniy", "aganthaniy"),         # pi-1 / termbase
                   obj_vi=("là đối tượng của nút thắt", "không phải là đối tượng của nút thắt"))
PAIRS = G.gocchaka_pairs(GANTHA, ["Ganthadukaṃ", "Ganthaniyadukaṃ", "Ganthasampayuttadukaṃ", "Ganthaganthaniyadukaṃ",
                                  "Ganthaganthasampayuttadukaṃ", "Ganthavippayuttaganthaniyadukaṃ"])
TITLES = {"Ganthagocchakaṃ": P.gocchaka_title("nút thắt")}                                # termbase / pi-1
KINDS = {"kāyaganth": "nút thắt của thân",                                                 # termbase / pi-1
         "abhijjhākāyaganth": "nút thắt của thân bằng sự thèm muốn",
         "sīlabbataparāmāsakāyaganth": "nút thắt của thân bằng sự hiểu sai lệch về giới hạnh và nghi thức",
         "idaṃsaccābhinivesakāyaganth": "nút thắt của thân bằng sự cố chấp rằng chỉ điều này là sự thật"}
_vn6 = ("Mục về sự tùy thuộc, mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn "
        "và mục về sự gắn liền")
NOTES_3_05 = {
    "(Nissayavāro paccayavārasadisova. Saṃsaṭṭhavāropi sampayuttavāropi nava pañhā kātabbā, rūpaṃ natthi.)":
        "(Mục về sự nương tựa giống hệt như mục về sự làm điều kiện. Ở mục về sự hòa lẫn và mục về sự gắn liền, chín "
        "câu hỏi cũng nên được làm, không có vật chất.)",
    "(Yathā cūḷantaraduke lokiyadukaṃ evaṃ vibhajitabbaṃ ninnānākaraṇaṃ.)":
        "(Cũng như bộ đôi về thế gian trong bộ đôi xen giữa nhỏ, nên được phân tích như vậy, không có sự khác "
        "biệt.)",                                                                   # (3-03's yathā cūḷantaraduke …)
    "(Sahajātavāropi evaṃ kātabbo.)": "(Mục về sự cùng sinh cũng nên được làm như vậy.)",
    "(Paṭiccavārampi sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi "
    "ganthadukasadisaṃ ninnānākaraṇaṃ.)":
        f"({_vn6} cũng giống như bộ đôi về nút thắt, không có sự khác biệt.)",
    "(Evaṃ itare dve gaṇanāpi sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi "
    "paṭiccavārasadisā.)":
        "(Như vậy, hai cách đếm còn lại, mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về "
        f"sự hòa lẫn và mục về sự gắn liền cũng giống như {PAT}.)",                     # (3-03's «Evaṃ itare …»)
    "(Evaṃ itarepi tīṇi pañhā kātabbā ārammaṇasadisaṃyeva.)":
        f"(Ba câu hỏi còn lại cũng nên được làm như vậy, giống hệt như {_c('ārammaṇa')}.)",
    "(Arūpaṃyeva paccayaṃ, ekekassa tīṇi tīṇi kātabbā. Ārammaṇañca sahajātañca upanissayañca navasupi "
    "parivattetabbaṃ. Evaṃ pañhāvārepi sabbaṃ kātabbaṃ.)":
        f"(Chỉ có điều kiện phi vật chất, mỗi cái nên được làm ba câu. {cap(_c('ārammaṇa'))}, "
        f"{_c('sahajāta')} và {_c('upanissaya')} nên được hoán đổi ở cả chín. Như vậy, trong mục hỏi đáp tất cả cũng "
        "nên được làm.)",                                                            # termbase parivattetabbā
    "(Ārabbha kātabbā.)": "(Nên được làm theo cách “lấy làm đối tượng”.)",
    "(Ārabbha kātabbā. Imasmiṃ duke lokuttaraṃ natthi, ganthadukasadisaṃ, ninnānākaraṇaṃ. \"Ganthaniya\"nti "
    "niyāmetabbaṃ, magge nava pañhā kātabbā.)":
        "(Nên được làm theo cách “lấy làm đối tượng”. Trong bộ đôi này không có điều vượt thế gian, giống như bộ đôi "
        "về nút thắt, không có sự khác biệt. Nên được xác định là “đối tượng của nút thắt”, ở "
        f"{_c('magga')} nên được làm chín câu hỏi.)",                                 # (3-02 «… niyāmetabbaṃ»)
    "(Evaṃ itarepi tīṇi pañhā kātabbā ārammaṇasadisaṃyeva. Adhipatiyāpi anantarepi upanissayepi vibhāgo natthi.)":
        f"(Ba câu hỏi còn lại cũng nên được làm như vậy, giống hệt như {_c('ārammaṇa')}. Ở {_c('adhipati')}, "
        f"{_c('anantara')} và {_c('upanissaya')} cũng không có sự phân chia.)",
}
INLINE_3_05 = {
    "(saṃkhittaṃ, evaṃ gaṇetabbaṃ)": "(đã được tóm lược, nên đếm như vậy)",
    "(ārabbha kātabbā)": "(nên được làm theo cách “lấy làm đối tượng”)",           # (3-04 ārabbhayeva)
    "(ārammaṇasadisā, garukārammaṇā kātabbā)":
        f"(giống như {_c('ārammaṇa')}, nên được làm với các đối tượng được trân trọng)",   # (3-03)
    "(dve āvajjanā kātabbā, paṭhamo natthi)": "(hai sự hướng đến nên được làm, câu hỏi thứ nhất không có)",
    "(ekampi vuṭṭhānaṃ kātabbaṃ, majjhe)": "(một sự xuất khỏi cũng nên được làm, ở giữa)",   # termbase majjhe
    "(anulomapadāni paripuṇṇāni kātabbāni)": "(các thuật ngữ của chiều thuận nên được làm đầy đủ)",
    "(napurejāte vibhajantena arūpaṃ paṭhamaṃ kātabbaṃ, rūpaṃ yattha labbhati pacchā kātabbaṃ, paṭighañca arūpe "
    "natthi)":
        f"(khi phân tích {_n('purejāta')}, phần phi vật chất nên được làm trước, vật chất có thể có ở đâu thì nên được "
        "làm sau, và sự ác cảm không có ở cõi không hình sắc)",                     # termbase vibhajantena
    "(evaṃ gaṇetabbaṃ, saṃkhittaṃ)": "(nên đếm như vậy, đã được tóm lược)",
    "(Tīsupi mūlā pucchitabbā)": "(Trong cả ba, các phần khởi đầu nên được hỏi)",   # (3-01 mūlāni pucchitabbāni)
    "(Mūlā pucchitabbā)": "(Các phần khởi đầu nên được hỏi)",
    "(Mūlaṃ pucchitabbaṃ, tīṇipi upanissayā)": "(Phần khởi đầu nên được hỏi, cả ba loại nương tựa mạnh mẽ)",
    "(Mūlaṃ, tīṇipi upanissayā)": "(Phần khởi đầu, cả ba loại nương tựa mạnh mẽ)",  # termbase upanissayā
    "(tīṇi upanissayā)": "(ba loại nương tựa mạnh mẽ)",
    "(anantarasadisaṃ, āvajjanāpi vuṭṭhānampi natthi)":
        f"(giống như {_c('anantara')}, sự hướng đến và sự xuất khỏi cũng không có)",
    "(saṃkhittaṃ, vibhajitabbaṃ)": "(đã được tóm lược, nên được phân tích)",
    "(anulomamātikā vitthāretabbā)": f"({G.Q.MAT_A} nên được trình bày chi tiết)",
    "(evaṃ nava pañhā vitthāretabbā)": "(chín câu hỏi nên được trình bày chi tiết như vậy)",
    "(Sabbaṃ vitthāretabbaṃ)": "(Tất cả nên được trình bày chi tiết)",
    "(evaṃ itarepi tīṇi vitthāretabbā)": "(ba câu còn lại cũng nên được trình bày chi tiết như vậy)",
    "(Idha nahetupaccayo natthi)": f"(Ở đây không có {_n('hetu')})",
    "(Cakkaṃ)": "(Vòng xoay)",                                                       # (3-03 «(Cakkaṃ.)»)
    "(cakkaṃ bandhitabbaṃ. Saṃkhittaṃ)": "(nên kết thành vòng xoay. Đã được tóm lược)",
    "(arūpe sīlabbataparāmāso natthi, evaṃ nava pañhā kātabbā)":
        "(ở cõi không hình sắc không có sự hiểu sai lệch về giới hạnh và nghi thức, chín câu hỏi nên được làm như "
        "vậy)",                                                                       # termbase sīlabbataparāmāso
    "(yathā cūḷantaraduke lokiyadukaṃ evaṃ vitthāretabbaṃ ninnānākaraṇaṃ)":
        "(cũng như bộ đôi về thế gian trong bộ đôi xen giữa nhỏ, nên được trình bày chi tiết như vậy, không có sự "
        "khác biệt)",
}
VOCAB = G7.merge(F.VOCAB, {
    "SLIPS": [
        (r"\b([Ss]īlabbataparāmās|[Ii]daṃsaccābhinives)(?:aṃ|o|assa|añca) kāyaganth", r"\1akāyaganth",
         "the tie written apart («sīlabbataparāmāso kāyagantho») read as the one word it is elsewhere in the chapter "
         "(«sīlabbataparāmāsakāyaganthañca»; pi-1 renders both alike)"),
    ],
    "INLINE_NOTES": INLINE_3_05,
    "NOTES": NOTES_3_05,
    "HEADINGS": {"1-7. Vārasattakaṃ": "1-7. Bộ bảy mục"},                            # (as Paccayacatukkaṃ)
})
REUSED = [
    ("ganthā dhammā", "Các hiện tượng là nút thắt", "1"),
    ("no ganthā dhammā", "Các hiện tượng không phải là nút thắt", "1"),
    ("ganthaniyā dhammā", "Các hiện tượng là đối tượng của nút thắt", "1"),
    ("aganthaniyā dhammā", "Các hiện tượng không phải là đối tượng của nút thắt", "1"),
    ("ganthasampayuttā dhammā", "Các hiện tượng gắn liền với nút thắt", "1"),
    ("ganthavippayuttā dhammā", "Các hiện tượng không gắn liền với nút thắt", "1"),
    ("ganthā ceva dhammā ganthaniyā ca", "Các hiện tượng vừa là nút thắt vừa là đối tượng của nút thắt", "1"),
    ("ganthaniyā ceva dhammā no ca ganthā", "Các hiện tượng là đối tượng của nút thắt nhưng không phải là nút thắt",
     "1"),
    ("ganthā ceva dhammā ganthasampayuttā ca", "Các hiện tượng vừa là nút thắt vừa gắn liền với nút thắt", "1"),
    ("ganthasampayuttā ceva dhammā no ca ganthā", "Các hiện tượng gắn liền với nút thắt nhưng không phải là nút thắt",
     "1"),
    ("Ganthagocchakaṃ", "Nhóm về nút thắt", "1"),
    ("abhijjhā kāyagantho … idaṃ saccābhiniveso kāyagantho", "nút thắt của thân bằng sự thèm muốn, nút thắt của thân "
     "bằng sự ác ý, nút thắt của thân bằng sự hiểu sai lệch về giới hạnh và nghi thức, nút thắt của thân bằng sự cố "
     "chấp rằng chỉ điều này là sự thật", "1"),
]
EXTRA = [
    ("Termbase notes (reported)", [
        ("diṭṭhigatavippayuttalobhasahagata- / diṭṭhigatavippayutta-", f"«{G.LOBHA_SG} {G.DGV}» / «{G.DGV}» (termbase); "
         "written apart before lobhasahagata- the two are joined with «, » (1-02's premodifier rule: both apply)"),
        ("lobhasahagata- (written apart)", f"«{G.LOBHA_SG}» (no standalone entry; the termbase compound has it)"),
        ("paṭighaṃ / paṭighassa", "«sự ác cảm» (user decision, termbase)"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
        ("1-7. Vārasattakaṃ (heading)", "«1-7. Bộ bảy mục» (no entry; as Paccayacatukkaṃ «Bộ bốn về điều kiện»)"),
        ("vibhāgo (note)", "«sự phân chia» (no entry)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("sīlabbataparāmāsaṃ kāyaganthaṃ / idaṃsaccābhinivesaṃ kāyaganthaṃ (^7-28-1 …)", "the tie written apart, read as "
         "the one word the chapter also writes («sīlabbataparāmāsakāyaganthañca»; pi-1 renders both alike)"),
        ("vatthuṃ noganthe khandhe garuṃ katvā taṃ assādeti abhinandati (^7-28-23)", "the «taṃ» after «garuṃ katvā» "
         "kept: «… làm điều trân trọng mà thỏa thích, vui thích việc ấy»"),
        ("…, domanassasahagatā khandhā ca paṭighañca uppajjanti (^7-28-72)", "the «ārabbha» of the clause before is not "
         "repeated: «…, các khối có nỗi buồn đi kèm và sự ác cảm sinh khởi»"),
        ("… aniccato…pe… vipassati, assādeti abhinandati (^7-28-73)", "the verb already before the object (3-01): "
         "«… là vô thường…, thỏa thích, vui thích», the Pāli comma kept"),
        ("(Arūpaṃyeva paccayaṃ, ekekassa tīṇi tīṇi kātabbā. …) (^7-28-116)", "«Chỉ có điều kiện phi vật chất, mỗi cái "
         "nên được làm ba, ba câu»"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-3-05.md"


def make_engine():
    return G.Gocchaka("3-05", GANTHA, PAIRS, VOCAB, titles=TITLES, kinds=KINDS)


def main():
    E = make_engine()
    E.run(NAME, "adh-3-05", NOTES_MD, lambda e: G.gocchaka_notes(e, NAME, "3-05-ganthagocchaka", VOCAB, EXTRA,
                                                                   REUSED), REUSED)


if __name__ == "__main__":
    main()
