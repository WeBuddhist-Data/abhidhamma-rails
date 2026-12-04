"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-04-dassanenapahatabbahetukattika (roots abandoned by seeing ...).

Built on build_rails_1-02_vi (the triplet-member slots), build_rails_2-01_vi (the group's shared vocabulary and
frames) and build_rails_2-03_vi (the abandonment vocabulary), all importlib, read-only. This file gives the three
members and the chapter's new strings.

usage: python -I -X utf8 -B build_rails_2-04_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-04_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402,F401  (read-only import; writes nothing)


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P3 = _load("build_rails_2-03_vi.py", "build_rails_2_03_vi")       # 2-03 (read-only): abandonment vocabulary
W = P3.W                                                          # build_rails_2-01_vi (group frames)
TR = W.TR                                                         # build_rails_1-02_vi (triplet-slot setter)
NAME = "2-04-dassanenapahatabbahetukattika.md"
DASSANA_H = "có gốc rễ cần dứt bỏ bằng sự thấy chân lý"
BHAVANA_H = "có gốc rễ cần dứt bỏ bằng sự tu tập"
NEVA_H = "không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý cũng không có gốc rễ nào cần dứt bỏ bằng sự tu tập"
MEMBERS = [
    TR.Member("dassana", "dassanena pahātabbahetuk", DASSANA_H),
    TR.Member("bhavana", "bhāvanāya pahātabbahetuk", BHAVANA_H),
    TR.Member("neva", "nevadassanena nabhāvanāya pahātabbahetuk", NEVA_H),
]
DTIKA = "bộ ba về những gì cần dứt bỏ bằng sự thấy chân lý"     # dassanattika (termbase Dassanenapahātabbattika)
DMEM = f"hiện tượng {DASSANA_H}"                                  # dassanena (sadisaṃ): the member, as meant
VOCAB = W.group_vocab({
    "SLIPS": [
        (r"\bsattārasa\b", "sattarasa", "slip sattārasa = sattarasa (^7-10-5x)"),
        (r"(Nevadassanena nabhāvanāya pahātabbahetukaṃ dhammaṃ) (nevadassanena nabhāvanāya pahātabbahetuko dhammo "
         r"uppajjati vippayuttapaccayā)", r"\1 paccayā \2",
         "the vāra verb paccayā missing in a Paccayavāra head (^7-10-4x), supplied as meant"),
        (r"(Bhāvanāya pahātabbahetukañca nevadassanena nabhāvanāya pahātabbahetukañca dhammaṃ) (bhāvanāya "
         r"pahātabbahetuko dhammo uppajjati hetupaccayā – uddhaccasahagataṃ ekaṃ khandhañca mohañca saṃsaṭṭhā)",
         r"\1 saṃsaṭṭho \2", "the vāra verb saṃsaṭṭho missing in a Saṃsaṭṭhavāra head (^7-10-64), supplied as meant"),
        (r"\b51anantarūpanissayo", "anantarūpanissayo",
         "a stray «51» glued to anantarūpanissayo (^7-10-8x), dropped: unsure, reported"),
    ],
    "PLEX": {k: v for k, v in P3.VOCAB["PLEX"].items() if "chandarāg" in k},
    "FRAG": {"nevadassanena nabhāvanāya": NEVA_H, "bhāvanāya": BHAVANA_H, "dassanena": DASSANA_H},
    "CUT_MEMBER": {"nevadassanena nabhāvanāya": "neva", "nevadassanena": "neva", "bhāvanāya": "bhavana",
                   "dassanena": "dassana"},
    "HEADINGS": {"Dassanenapahātabbahetukattikaṃ": "Bộ ba về những gì có gốc rễ cần dứt bỏ bằng sự thấy chân lý"},
    "CLOSING": {"Dassanenapahātabbahetukattikaṃ niṭṭhitaṃ.":
                "Bộ ba về những gì có gốc rễ cần dứt bỏ bằng sự thấy chân lý đã hoàn tất."},
    "NOTES": {**P3.VOCAB["NOTES"],
              "(Dassanena sadisaṃ vibhajitabbaṃ.)": f"(Nên được phân tích giống như {DMEM}.)",
              "(Nissayavāro paccayavārasadiso.)": "(Mục về sự nương tựa giống như mục về sự làm điều kiện.)",
              "(Sampayuttavāro saṃsaṭṭhavārasadiso)": "(Mục về sự gắn liền giống như mục về sự hòa lẫn)",
              "(Paccayavāre nissayavārasadisaṃ.)":
                  "(Trong mục về sự làm điều kiện, giống như mục về sự nương tựa.)",
              "(Hetusadisaṃ kātabbaṃ)": f"(Nên được làm giống như {S.cname('hetu')})",
              "(Idha sahajātaṃ, purejātaṃ, missagataṃ atthi, pāḷiyaṃ kātabbaṃ.)":
                  "(Ở đây có cùng sinh, sinh trước, loại hỗn hợp, nên được làm trong kinh văn.)",
              "(Gaṇanāya upadhāretvā gaṇetabbaṃ.)": "(Nên đếm sau khi cân nhắc trong cách đếm.)",
              "(Idhāpi ārammaṇapaccayā upanissayapaccayā atthi, pāḷiyaṃ natthi.)":
                  f"(Ở đây cũng có {S.cname('ārammaṇa')}, {S.cname('upanissaya')}, trong kinh văn thì không có.)",
              "(Gaṇentena upadhāretvā gaṇetabbaṃ.)": "(Khi đếm, nên đếm sau khi cân nhắc.)",
              '(Idhāpi "sahajātaṃ, purejātaṃ" yaṃ missakapañhā atthi, pāḷiyaṃ kātabbaṃ)':
                  "(Ở đây cũng có câu hỏi hỗn hợp “cùng sinh, sinh trước”, nên được làm trong kinh văn)",
              "(Idhāpi sahajātaṃ, purejātaṃ atthi.)": "(Ở đây cũng có cùng sinh, sinh trước.)",
              "(Ye te pañhā na likhitā, te pāḷiyaṃ gaṇentānaṃ byañjanena na samenti.)":
                  "(Những câu hỏi nào không được ghi ra, những câu hỏi ấy không khớp câu chữ đối với những người đếm "
                  "trong kinh văn.)",
              "(Te pāḷiyaṃ na likhitā gaṇanā pākaṭā honti.)":
                  "(Những câu hỏi không được ghi ra trong kinh văn ấy trở nên rõ ràng qua cách đếm.)",
              "(Yadi saṃsayo uppajjati, anulome atthipaccaye pekkhitabbaṃ.)":
                  f"(Nếu sự nghi ngờ sinh khởi, nên xem ở {S.cname('atthi')} trong chiều thuận.)",
              "(Paṭiccavāre sahajātasadisaṃ)": f"(Trong mục về sự tùy thuộc, giống như {S.cname('sahajāta')})",
              "(Paṭiccavāre aññamaññasadisaṃ)": f"(Trong mục về sự tùy thuộc, giống như {S.cname('aññamañña')})",
              "(Visuṃ ghaṭanā natthi)": "(Không có sự kết hợp riêng)",
              "(Moho kātabbo)": "(Sự si mê nên được làm)",
              '(Tisso pañhā, dassanena nayena vibhajitabbā, "uddhacca"nti niyāmetabbaṃ)':
                  f"(Ba câu hỏi, nên được phân tích theo phương pháp của {DMEM}, nên được xác định là “sự xao động”)",
              "(Ekādasa)": "(Mười một)"},
    "INLINE_NOTES": {**{k: v for k, v in P3.VOCAB["INLINE_NOTES"].items() if "dassanena" not in k},
                     "(paṭiccavārasadisaṃ)": "(giống như mục về sự tùy thuộc)",
                     "(paṭiccavārasadisā)": "(giống như mục về sự tùy thuộc)",
                     "(dassanena sadisā)": f"(giống như {DMEM})", "(dassanena sadisā )": f"(giống như {DMEM})",
                     "(Dassanena sadisā )": f"(Giống như {DMEM})",
                     "(dassanena sadisaṃ)": f"(giống như {DMEM})",
                     "(dassanena sadisaṃ gamanaṃ)": f"(hướng đi giống như {DMEM})",
                     "(dassanattikasadisaṃ)": f"(giống như {DTIKA})",
                     "(yathā dassanattikaṃ)": f"(như {DTIKA})",
                     "(vitthāretabbaṃ dassanattikasadisaṃ)": f"(nên được trình bày chi tiết giống như {DTIKA})",
                     "(dassanattikasadisaṃ, dasa pañhā)": f"(giống như {DTIKA}, mười câu hỏi)",
                     "(hetusadisā)": f"(giống như {S.cname('hetu')})",
                     "(hetusadisā, adhipatiyā moho natthi)":
                         f"(giống như {S.cname('hetu')}, trong {S.loc('adhipati')} không có sự si mê)",
                     "(imepi dve kātabbā)": "(hai mục này cũng nên được làm)",
                     "(paṭiccavāre ārammaṇasadisā)":
                         f"(giống như {S.cname('ārammaṇa')} trong mục về sự tùy thuộc)",
                     "( evaṃ gaṇetabbaṃ)": "(nên đếm như vậy)",
                     "(mahābhūtā kātabbā)": "(các yếu tố cơ bản nên được làm)",
                     "(paṭiccavāre paccanīyasadisaṃ, terasa pañhā.)":
                         "(giống như chiều nghịch trong mục về sự tùy thuộc, mười ba câu hỏi.)",
                     "(Ninnānaṃ)": "(Không khác)",
                     "(paripuṇṇaṃ)": "(đầy đủ)",
                     "(paṭiccavārapaccanīye navippayuttasadisaṃ, ninnānaṃ.)":
                         f"(giống như {W.NAME_NEG('vippayutta')} trong chiều nghịch của mục về sự tùy thuộc, không "
                         "khác.)",
                     "(Āsevanamūlake vuṭṭhānassapi āvajjanāyapi pahātabbaṃ, sattarasa pañhā paripuṇṇā, "
                     "anantarasadisā)":
                         f"(Trong chuỗi khởi đầu bằng {S.cname('āsevana')}, sự xuất khỏi và cả sự hướng đến cũng "
                         f"nên được bỏ ra, mười bảy câu hỏi đầy đủ, giống như {S.cname('anantara')})",
                     "(pavattipaṭisandhi)": "(đời sống và sự kết nối tái sinh)",
                     "(ime sahetukā kātabbā)": "(các mục này nên được làm có gốc rễ)",
                     "(paṭiccavāre sampayuttavārasadisaṃ)":
                         "(trong mục về sự tùy thuộc, giống như mục về sự gắn liền)",
                     '(idhāpi "sahajātaṃ, purejātaṃ" yaṃ missakapañhā atthi )':
                         "(ở đây cũng có câu hỏi hỗn hợp “cùng sinh, sinh trước”)",
                     "(idhāpi ārammaṇaupanissayā atthi)":
                         f"(ở đây cũng có {S.cname('ārammaṇa')} và {S.cname('upanissaya')})"},
})
REUSED = [
    ("dassanena pahātabbahetukā dhammā", DASSANA_H, "1"),
    ("bhāvanāya pahātabbahetukā dhammā", BHAVANA_H, "1"),
]
EXTRA = [
    ("Chapter frames (2-01's group frames, first used here)", [
        ("vicikicchāsahagataṃ uddhaccasahagataṃ mohaṃ paṭicca …", "«tùy thuộc vào sự si mê có sự hoài nghi đi kèm hay "
         "có sự xao động đi kèm mà có …» (1-01's moho with its modifiers)"),
        ("… khandhā moho ca / … khandhe ca mohañca ārabbha …", "«… các khối và sự si mê» / «lấy các khối … và sự si mê "
         "làm đối tượng …»"),
        ("mohaṃ vippayuttapaccayā (relation clause)", "«lấy sự si mê làm điều kiện, do điều kiện không gắn liền» (D3)"),
        ("cakkhuṃ aniccato…pe… vipassati", "«nhìn thấy rõ mắt là vô thường…» (the verb rendered once, before its "
         "object)"),
        ("arūpe bhāvanāya…pe… (a cut member after a time word)", "«ở cõi không hình sắc, có gốc rễ cần dứt bỏ bằng sự "
         "tu tập…»"),
        ("(…) inside a pañhā line with «, » in the note", "the note kept whole"),
    ]),
    ("Termbase notes (reported)", [
        ("nevadassanena nabhāvanāya pahātabbahetuka (member)", "«không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý "
         "cũng không có gốc rễ nào cần dứt bỏ bằng sự tu tập» (termbase Nevadassanenanabhāvanāyapahātabbahetukapadaṃ; "
         "pi-1 rails put a comma after «chân lý»; no comma kept, as the other members): the adherence misses on "
         "nabhāvanāya and pahātabbahetuko are this member"),
        ("(dassanena sadisaṃ) / (Dassanena sadisaṃ vibhajitabbaṃ.) …", "dassanena read as the member «hiện tượng có "
         "gốc rễ cần dứt bỏ bằng sự thấy chân lý» (noun not written); dassanattika = «bộ ba về những gì cần dứt bỏ "
         "bằng sự thấy chân lý»"),
        ("pāḷiyaṃ, missagataṃ, missakapañhā, likhitā, byañjanena, samenti (notes ^7-10-11x)", "termbase «kinh văn», "
         "«loại hỗn hợp», «câu hỏi hỗn hợp», «được ghi ra», «câu chữ», «khớp»"),
    ]),
    ("Unsure Pāli (translated as meant)", [
        ("51anantarūpanissayo (^7-10-8x)", "a stray «51» glued to the label: dropped (1-05 kept its «=19»; this one "
         "is inside a word)"),
        ("(Āsevanamūlake vuṭṭhānassapi āvajjanāyapi pahātabbaṃ, …) (^7-10-95)", "editorial «to be left out» (review r3): "
         "«sự xuất khỏi và cả sự hướng đến cũng nên được bỏ ra»"),
        ("(Te pāḷiyaṃ na likhitā gaṇanā pākaṭā honti.) (^7-10-112)", "read as «… trở nên rõ ràng qua cách đếm»"),
        ("two vāra heads without their verb (^7-10-4x paccayā, ^7-10-64 saṃsaṭṭho)", "the verb supplied, as meant"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-04.md"


def make_engine():
    E = W.install_shared(TR.Triplet("2-04", MEMBERS, VOCAB))
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-04", NOTES_MD,
          lambda e: TR.generic_notes(e, NAME, "2-04-dassanenapahatabbahetukattika", VOCAB, EXTRA, REUSED), REUSED)


if __name__ == "__main__":
    main()
