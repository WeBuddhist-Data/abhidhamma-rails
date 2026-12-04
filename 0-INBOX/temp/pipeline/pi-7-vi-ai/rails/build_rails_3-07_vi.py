"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 3-07-nivaranagocchaka (the hindrance cluster).

Built on build_rails_3-03_vi (the gocchaka-pattern setter: Cluster, gocchaka_pairs, Gocchaka; importlib, read-only)
and the strings of 3-05 (build_rails_3-05_vi, read-only). This file gives the cluster (nīvaraṇa «chướng ngại», pi-1 /
termbase), its kinds and the chapter's own strings.

usage: python -I -X utf8 -B build_rails_3-07_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_3-07_vi.py --show a b (debug)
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


G = _load("build_rails_3-03_vi.py", "build_rails_3_03_vi__s7")         # gocchaka-pattern setter (read-only)
H = _load("build_rails_3-05_vi.py", "build_rails_3_05_vi__s7")         # 3-05's strings (read-only)
P, G7 = G.P, G.G7
_c, _n, PAT = G._c, G._n, G.PAT
NAME = "3-07-nivaranagocchaka.md"
NIV = G.Cluster("niv", "nīvaraṇ", "chướng ngại", obj=("nīvaraṇiy", "anīvaraṇiy"),         # pi-1 / termbase
                obj_vi=("là đối tượng của chướng ngại", "không phải là đối tượng của chướng ngại"), neuter=True)
PAIRS = G.gocchaka_pairs(NIV, ["Nīvaraṇadukaṃ", "Nīvaraṇiyadukaṃ", "Nīvaraṇasampayuttadukaṃ",
                               "Nīvaraṇanīvaraṇiyadukaṃ", "Nīvaraṇanīvaraṇasampayuttadukaṃ",
                               "Nīvaraṇavippayuttanīvaraṇiyadukaṃ"])
TITLES = {"Nīvaraṇagocchakaṃ": P.gocchaka_title("chướng ngại")}                           # termbase / pi-1
KINDS = {"kāmacchandanīvaraṇ": "chướng ngại ý muốn dục lạc",                              # pi-1
         "byāpādanīvaraṇ": "chướng ngại ác ý",                                              # pi-1
         "thinamiddhanīvaraṇ": "chướng ngại uể oải và đờ đẫn",                              # termbase / pi-1
         "uddhaccanīvaraṇ": "chướng ngại xao động",                                         # termbase
         "kukkuccanīvaraṇ": "chướng ngại hối tiếc",                                         # (pi-1 kukkucca «hối tiếc»)
         "vicikicchānīvaraṇ": "chướng ngại hoài nghi",                                      # termbase / pi-1
         "avijjānīvaraṇ": "chướng ngại vô minh"}                                            # termbase / pi-1
_vn5 = ("Mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và mục về sự gắn "
        "liền")
NOTES_3_07 = {
    "(Avasesā pañhā sabbe vitthāretabbā. Arūpaṃ paṭhamaṃ kātabbaṃ, rūpaṃ pacchā yathā labhati.)":
        "(Tất cả các câu hỏi còn lại nên được trình bày chi tiết. Phần phi vật chất nên được làm trước, vật chất làm "
        "sau, theo như có thể có.)",                                                  # (3-05 «… yattha labbhati …»)
    "(Evaṃ itare dve gaṇanāpi sampayuttavāropi kātabbo.)":
        "(Hai cách đếm còn lại và mục về sự gắn liền cũng nên được làm như vậy.)",    # termbase itare
    "(Nīvaraṇadukassa mātikā idha katā.)": "(Ma trận của bộ đôi về chướng ngại đã được làm ở đây.)",   # termbase
    "(Evaṃ itare dve gaṇanāpi nissayavāropi kātabbo.)":
        "(Hai cách đếm còn lại và mục về sự nương tựa cũng nên được làm như vậy.)",
    "(Evaṃ sabbe gaṇanā vibhajitabbā, nīvaraṇadukasadisaṃ ninnānākaraṇaṃ.)":
        "(Tất cả các cách đếm nên được phân tích như vậy, giống như bộ đôi về chướng ngại, không có sự khác biệt.)",
    "(Ārammaṇasadisā adhipatipaccayā, purejātampi ārammaṇasadisaṃ. Upanissayepi lokuttaraṃ na kātabbaṃ. Saṃkhittaṃ, "
    "evaṃ vitthāretabbaṃ yathā nīvaraṇadukaṃ, evaṃ paccavekkhitvā kātabbaṃ.)":
        f"({cap(_c('adhipati'))} giống như {_c('ārammaṇa')}, {_c('purejāta')} cũng giống như {_c('ārammaṇa')}. Ở "
        f"{_c('upanissaya')}, điều vượt thế gian cũng không nên được làm. Đã được tóm lược, nên được trình bày chi "
        "tiết như vậy, như bộ đôi về chướng ngại; nên được làm như vậy sau khi đã quán xét.)",   # termbase paccavekkhitvā
    "(Evaṃ sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadisā "
    "ninnānākaraṇā.)":
        f"({_vn5} cũng giống như {PAT}, không có sự khác biệt.)",
    "(Sahajātavāropi evaṃ vitthāretabbo)": "(Mục về sự cùng sinh cũng nên được trình bày chi tiết như vậy)",
}
INLINE_3_07 = {
    "(yāva ajjhattikā mahābhūtā)": "(cho đến các yếu tố cơ bản thuộc phần bên trong)",
    "(cakkaṃ. Sabbaṃ nīvaraṇaṃ vitthāretabbaṃ)": "(vòng xoay. Tất cả các chướng ngại nên được trình bày chi tiết)",
    "(cakkaṃ. Sabbepi nīvaraṇā kātabbā)": "(vòng xoay. Tất cả các chướng ngại cũng nên được làm)",
    "(cakkaṃ. Saṃkhittaṃ.)": "(vòng xoay. Đã được tóm lược.)",
    "(ārammaṇādhipatiyeva)": "(chỉ có chủ đạo theo đối tượng)",
    "(Mūlaṃ pucchitabbaṃ )": "(Phần khởi đầu nên được hỏi)",                         # (stray space dropped)
    "(purejātaṃ ārammaṇasadisaṃ kusalākusalassa vibhajitabbaṃ)":
        f"({_c('purejāta')} giống như {_c('ārammaṇa')}, nên được phân tích cho tâm thiện và bất thiện)",   # (1-02)
    "(evaṃ avasesā cattāri pañhā kātabbā)": "(bốn câu hỏi còn lại nên được làm như vậy)",
    "(evaṃ nīvaraṇamūle tīṇi )": "(như vậy, trong chuỗi khởi đầu bằng hiện tượng là chướng ngại có ba)",   # (3-01)
    "(nīvaraṇiyadukaṃ yathā lokiyadukaṃ evaṃ kātabbaṃ ninnānākaraṇaṃ)":
        "(bộ đôi về những gì là đối tượng của chướng ngại: cũng như bộ đôi về thế gian, nên được làm như vậy, không "
        "có sự khác biệt)",
    "(yāva asaññasattā. Saṃkhittaṃ)": f"({P.YAVA_A}. Đã được tóm lược)",
    "(yāva āvajjanāya)": "(cho đến sự hướng đến)",
    "(idha purimā purimāti natthi)": "(ở đây không có “trước, trước nữa”)",
    "(anulomagaṇanā)": "(cách đếm theo chiều thuận)",                                 # termbase anulomagaṇanā
    "(yāva āvajjanā tāva kātabbā)": "(nên được làm cho đến sự hướng đến)",
    "(evaṃ itarepi tīṇi kātabbā)": "(ba câu còn lại cũng nên được làm như vậy)",
    "(garukārammaṇāyeva)": "(chỉ với các đối tượng được trân trọng)",
    "(āvajjanāpi vuṭṭhānampi natthi, sabbattha purimā purimā kātabbā)":
        "(sự hướng đến và sự xuất khỏi cũng không có, ở mọi chỗ “trước, trước nữa” nên được làm)",
    "(ārammaṇasadisaṃ, vipāko natthi)": f"(giống như {_c('ārammaṇa')}, không có quả của nghiệp)",   # termbase vipāko
    "(evaṃ navapi tīsu padesu parivattetabbā)": "(cả chín cũng nên được hoán đổi trong ba thuật ngữ như vậy)",
}
VERSE = {   # the summary verse (^7-30-…): termbase Dvikkhattuṃ, kāmacchandena, catukkhattuṃ, paṭighena, ubhopete
    "Dvikkhattuṃ kāmacchandena, catukkhattuṃ paṭighena ca;": "Hai lần với ý muốn dục lạc, và bốn lần với sự ác cảm;",
    "Uddhaccaṃ vicikicchā ca, ubhopete sakiṃ sakiṃ;": "Sự xao động và sự hoài nghi, cả hai thứ này mỗi thứ một lần;",
    "Nīvaraṇānaṃ nīvaraṇehi, aṭṭhavidhaṃ payojanaṃ.": "Sự kết hợp các chướng ngại với các chướng ngại có tám loại.",
}
VOCAB = G7.merge(H.VOCAB, {
    "SLIPS": [],
    "LINE_FIX": [("^7-30-5", "… có hai… khoảnh khắc", "… hai… khoảnh khắc")],      # dve [khandhe], cut: not a count
    "INLINE_NOTES": INLINE_3_07,
    "NOTES": NOTES_3_07,
    "EXACT": VERSE,
    "FRAG": {"pubbe samudāciṇṇe": "biết các phiền não đã từng quen khởi lên trước đây"},   # (3-03 «vikkhambhite…»)
    "HEADINGS": {"Pacchājātāsevanapaccayā": f"{cap(_c('pacchājāta'))} và {_c('āsevana')}"},   # termbase
})
REUSED = [
    ("nīvaraṇā dhammā", "Các hiện tượng là chướng ngại", "1"),
    ("no nīvaraṇā dhammā", "Các hiện tượng không phải là chướng ngại", "1"),
    ("nīvaraṇiyā dhammā", "Các hiện tượng là đối tượng của chướng ngại", "1"),
    ("anīvaraṇiyā dhammā", "Các hiện tượng không phải là đối tượng của chướng ngại", "1"),
    ("nīvaraṇasampayuttā dhammā", "Các hiện tượng gắn liền với chướng ngại", "1"),
    ("nīvaraṇavippayuttā dhammā", "Các hiện tượng không gắn liền với chướng ngại", "1"),
    ("nīvaraṇā ceva dhammā nīvaraṇiyā ca", "Các hiện tượng vừa là chướng ngại vừa là đối tượng của chướng ngại", "1"),
    ("nīvaraṇiyā ceva dhammā no ca nīvaraṇā",
     "Các hiện tượng là đối tượng của chướng ngại nhưng không phải là chướng ngại", "1"),
    ("nīvaraṇā ceva dhammā nīvaraṇasampayuttā ca", "Các hiện tượng vừa là chướng ngại vừa gắn liền với chướng ngại",
     "1"),
    ("nīvaraṇasampayuttā ceva dhammā no ca nīvaraṇā",
     "Các hiện tượng gắn liền với chướng ngại nhưng không phải là chướng ngại", "1"),
    ("Nīvaraṇagocchakaṃ", "Nhóm về chướng ngại", "1"),
    ("kāmacchandanīvaraṇaṃ, byāpādanīvaraṇaṃ, thinamiddhanīvaraṇaṃ",
     "chướng ngại ý muốn dục lạc, chướng ngại ác ý, chướng ngại uể oải và đờ đẫn", "1"),
    ("uddhaccakukkuccanīvaraṇaṃ", "chướng ngại xao động và hối tiếc", "1"),
]
EXTRA = [
    ("Termbase notes (reported)", [
        ("kāmacchanda- / byāpādanīvaraṇaṃ (kinds)", "«chướng ngại ý muốn dục lạc» / «chướng ngại ác ý»: no termbase "
         "entries, pi-1 rails (asserted)"),
        ("kukkuccanīvaraṇaṃ (kind)", "«chướng ngại hối tiếc»: no entry and no pi-1 line for it alone; built from pi-1's "
         "«chướng ngại xao động và hối tiếc» (uddhaccakukkucca-)"),
        ("Nonīvaraṇaṃ (positive pair member)", "«không phải là chướng ngại» (pi-1; the termbase «không phải loại …» is "
         "the paccanīya form, APPROVED §1 / §6 as 3-01's nahetu): adherence misses, decision-level"),
        ("Nahetuyā / Naārammaṇapaccayādi", "frame-level (coordinator; 1-01's heading)"),
        ("sakiṃ sakiṃ / aṭṭhavidhaṃ payojanaṃ (verse)", "«mỗi thứ một lần» / «sự kết hợp … có tám loại» (no entries)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("thinamiddhanīvaraṇaṃ {thīnamiddhanīvaraṇaṃ (syā.)} (^7-30-1)", "a spelling-only variant: «[khác chính tả "
         "(Syā.): thīnamiddhanīvaraṇaṃ]» after the word"),
        ("rūpaṃ pacchā yathā labhati (^7-30-8)", "labhati read as labbhati «có thể có» (3-05 «yattha labbhati»)"),
        ("jhānā vuṭṭhahitvā jhānaṃ…pe… (^7-30-27)", "the verb cut: «sau khi xuất khỏi tầng thiền thì tầng thiền…»"),
        ("Ārammaṇādhipati nīvaraṇasampayutte … (^7-30-102)", "the dash after the label missing: 2-07's comma "
         "(«Chủ đạo theo đối tượng, lấy …»)"),
        ("Dvikkhattuṃ … / Uddhaccaṃ … / Nīvaraṇānaṃ … (^7-30-51, the summary verse)", "an explicit table (EXACT), the "
         "Pāli «;» kept"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-3-07.md"


def make_engine():
    return G.Gocchaka("3-07", NIV, PAIRS, VOCAB, titles=TITLES, kinds=KINDS, neuter=True)


def main():
    E = make_engine()
    if len(sys.argv) > 1 and sys.argv[1] == "--same":
        G.same(E, NAME)
        return
    E.run(NAME, "adh-3-07", NOTES_MD, lambda e: G.gocchaka_notes(e, NAME, "3-07-nivaranagocchaka", VOCAB, EXTRA,
                                                                   REUSED), REUSED)


if __name__ == "__main__":
    main()
