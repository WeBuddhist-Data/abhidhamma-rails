"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 3-08-paramasagocchaka (the misapprehension cluster, five pairs).

Built on build_rails_3-03_vi (the gocchaka-pattern setter: Cluster, gocchaka_pairs, Gocchaka; importlib, read-only)
and the strings of 3-07 (build_rails_3-07_vi, read-only). This file gives the cluster (parāmāsa «sự hiểu sai lệch»,
parāmaṭṭha «bị sự hiểu sai lệch nắm giữ», pi-1 / termbase) and the chapter's own strings.

usage: python -I -X utf8 -B build_rails_3-08_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_3-08_vi.py --show a b (debug)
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


G = _load("build_rails_3-03_vi.py", "build_rails_3_03_vi__s8")         # gocchaka-pattern setter (read-only)
J = _load("build_rails_3-07_vi.py", "build_rails_3_07_vi__s8")         # 3-07's strings (read-only)
P, G7 = G.P, G.G7
_c, _n, PAT = G._c, G._n, G.PAT
NAME = "3-08-paramasagocchaka.md"
PARA = G.Cluster("para", "parāmās", "sự hiểu sai lệch", obj=("parāmaṭṭh", "aparāmaṭṭh"),   # pi-1 / termbase
                 obj_vi=("bị sự hiểu sai lệch nắm giữ", "không bị sự hiểu sai lệch nắm giữ"),
                 plural="sự hiểu sai lệch")                                                 # («sự …» takes no «các»)
PAIRS = G.gocchaka_pairs(PARA, ["Parāmāsadukaṃ", "Parāmaṭṭhadukaṃ", "Parāmāsasampayuttadukaṃ",
                                "Parāmāsaparāmaṭṭhadukaṃ", "Parāmāsavippayuttaparāmaṭṭhadukaṃ"],
                         which=(0, 1, 2, 3, 5))                                             # (pi-1: five pairs)
TITLES = {"Parāmāsagocchakaṃ": P.gocchaka_title("sự hiểu sai lệch")}                       # termbase / pi-1
PARA_D = "bộ đôi về sự hiểu sai lệch"                                                     # termbase Parāmāsadukaṃ
NOTES_3_08 = {
    "(Evaṃ itare dve gaṇanāpi sampayuttavārāpi kātabbā.)":
        "(Hai cách đếm còn lại và các mục về sự gắn liền cũng nên được làm như vậy.)",    # (= 3-09; vārā, plural)
    "(Mūlaṃ kātabbaṃ.)": "(Phần khởi đầu nên được làm.)",                            # (3-01 «(Mūlaṃ kātabbaṃ)»)
    "(Sabbe vārā yathā parāmāsadukaṃ evaṃ kātabbaṃ ninnānākaraṇaṃ.)":
        f"(Tất cả các mục: cũng như {PARA_D}, nên được làm như vậy, không có sự khác biệt.)",
    "(Evaṃ itarepi tīṇi ārabbha kātabbāni. Imaṃ dukaṃ parāmāsadukasadisaṃ. Lokuttaraṃ yahiṃ na labbhati tahiṃ na "
    "kātabbaṃ.)":
        f"(Ba câu còn lại cũng nên được làm như vậy theo cách “lấy làm đối tượng”. Bộ đôi này giống như {PARA_D}. Ở "
        "chỗ nào điều vượt thế gian không thể có thì ở chỗ ấy không nên được làm.)",   # termbase labbhati
}
INLINE_3_08 = {
    "(yāva asaññasattā mahābhūtā)": f"({P.YAVA_A}, các yếu tố cơ bản)",              # (= 3-04's «…, mahābhūtā»)
    "(evaṃ sabbattha kātabbaṃ)": "(ở mọi chỗ nên được làm như vậy)",
    "(evaṃ pañca pañhā kātabbā arūpeyeva, saṃsaṭṭhavāropi sampayuttavāropi evaṃ kātabbā)":
        "(năm câu hỏi nên được làm như vậy, chỉ trong phần phi vật chất, mục về sự hòa lẫn và mục về sự gắn liền cũng "
        "nên được làm như vậy)",                                                      # (3-01 «arūpeyeva»)
    "(ārammaṇādhipatiyeva kātabbā)": "(chỉ chủ đạo theo đối tượng nên được làm)",     # (3-07 «ārammaṇādhipatiyeva»)
    "(pacchājātā kātabbā)": "(những gì sinh ra sau nên được làm)",                    # termbase pacchājātā
    "(evaṃ pañca pañhā kātabbā)": "(năm câu hỏi nên được làm như vậy)",
    "(anulomamātikā )": f"({G.Q.MAT_A})",                                             # (= 3-04, stray space)
    "(parāmaṭṭhadukaṃ yathā cūḷantaraduke lokiyadukaṃ evaṃ kātabbaṃ ninnānākaraṇaṃ)":
        "(bộ đôi về những gì bị sự hiểu sai lệch nắm giữ: cũng như bộ đôi về thế gian trong bộ đôi xen giữa nhỏ, nên "
        "được làm như vậy, không có sự khác biệt)",
    "(ārabbha kātabbāni parāmāsadukasadisaṃ)":
        f"(nên được làm theo cách “lấy làm đối tượng”, giống như {PARA_D})",
    "(yāva āvajjanā sabbaṃ kātabbaṃ)": "(tất cả nên được làm cho đến sự hướng đến)",
}
VOCAB = G7.merge(J.VOCAB, {
    "SLIPS": [
        (r"\bparāmāsampayuttakānaṃ", "parāmāsasampayuttakānaṃ", "slip parāmāsampayuttakānaṃ = parāmāsasampayuttakānaṃ"),
        (r"\bahetukaparāmāsavippayuttā khandhā", "ahetukā parāmāsavippayuttā khandhā",
         "compound ahetukaparāmāsavippayuttā read as ahetukā parāmāsavippayuttā (same sense, as 1-01's "
         "ahetukavipākābyākatā)"),
        (r"– tīṇi upanissayā parāmāso ca", "– tīṇi upanissayā, parāmāso ca",
         "missing comma after the label «tīṇi upanissayā» (^7-31-29), rendered as meant"),
    ],
    "INLINE_NOTES": INLINE_3_08,
    "NOTES": NOTES_3_08,
    "SUBKIND": {"pacchājāto": "sinh ra sau"},                                  # (1-01 pacchājātā)
    "PLEX": {"parāmāsāni maggaṅgāni": ("N", "các chi phần của con đường vốn là sự hiểu sai lệch")},
    "FRAG": {"tīṇi upanissayā": "ba loại nương tựa mạnh mẽ"},                          # (3-05 «(tīṇi upanissayā)»)
})
REUSED = [
    ("parāmāsā dhammā", "Các hiện tượng là sự hiểu sai lệch", "1"),
    ("no parāmāsā dhammā", "Các hiện tượng không phải là sự hiểu sai lệch", "1"),
    ("parāmaṭṭhā dhammā", "Các hiện tượng bị sự hiểu sai lệch nắm giữ", "1"),
    ("aparāmaṭṭhā dhammā", "Các hiện tượng không bị sự hiểu sai lệch nắm giữ", "1"),
    ("parāmāsasampayuttā dhammā", "Các hiện tượng gắn liền với sự hiểu sai lệch", "1"),
    ("parāmāsavippayuttā dhammā", "Các hiện tượng không gắn liền với sự hiểu sai lệch", "1"),
    ("parāmāsā ceva dhammā parāmaṭṭhā ca",
     "Các hiện tượng vừa là sự hiểu sai lệch vừa bị sự hiểu sai lệch nắm giữ", "1"),
    ("parāmaṭṭhā ceva dhammā no ca parāmāsā",
     "Các hiện tượng bị sự hiểu sai lệch nắm giữ nhưng không phải là sự hiểu sai lệch", "1"),
    ("Parāmāsagocchakaṃ", "Nhóm về sự hiểu sai lệch", "1"),
]
EXTRA = [
    ("Termbase notes (reported)", [
        ("noparāmāso / Noparāmāsaṃ (positive pair member)", "«không phải là sự hiểu sai lệch» (pi-1; termbase «không "
         "phải loại …», the paccanīya form: APPROVED §1 «single pair-member forms keep «không phải là X»», as 3-01's "
         "nahetu and the termbase's own Noāsavo «không phải là ô nhiễm»): adherence misses, decision-level"),
        ("parāmāsā / parāmāse (plural)", "«sự hiểu sai lệch» without «các» (a «sự …» noun; the Cluster's plural)"),
        ("Nahetuyā (count line)", "frame-level (coordinator)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("(yāva asaññasattā mahābhūtā) (^7-31-2)", "= 3-04's «(yāva asaññasattā, mahābhūtā)»: «(cho đến chúng sinh Vô "
         "Tưởng, các yếu tố cơ bản)»"),
        ("tīṇi upanissayā parāmāso ca … (^7-31-29)", "the label without punctuation: a comma supplied"),
        ("parāmāsañca sampayuttake ca khandhe garuṃ katvā parāmāso… tīṇi (^7-31-22)", "the verb cut after the subject: "
         "«lấy … làm điều trân trọng mà sự hiểu sai lệch… có ba»"),
        ("Pacchājāto – parāmāso … (^7-31-35)", "the singular label = 1-01's «Sinh ra sau»"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-3-08.md"


def make_engine():
    return G.Gocchaka("3-08", PARA, PAIRS, VOCAB, titles=TITLES)


def main():
    E = make_engine()
    if len(sys.argv) > 1 and sys.argv[1] == "--same":
        G.same(E, NAME)
        return
    E.run(NAME, "adh-3-08", NOTES_MD, lambda e: G.gocchaka_notes(e, NAME, "3-08-paramasagocchaka", VOCAB, EXTRA,
                                                                   REUSED), REUSED)


if __name__ == "__main__":
    main()
