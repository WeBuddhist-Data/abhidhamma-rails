"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-13-dukatika-dassanenapahatabbaduka (the final pairs, piṭṭhiduka,
with the kusala triplet). The engine is build_rails_4-03_vi.MultiDukatika (4-02's Dukatika with several pairs;
read-only, importlib); the members are 4-01's (build_rails_4-01_vi, read-only), the kusalattika Pañhāvāra note 4-15's.

usage: python -I -X utf8 -B build_rails_4-13_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-13_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M = _load("build_rails_4-03_vi.py", "build_rails_4_03_vi__4_13")    # the group module (read-only)
S, D, P = M.S, M.D, M.P
cap, low = S.cap, S.low
F = M.load_builder("4-01")                                          # the final pairs (read-only)
K = _load("build_rails_4-15_vi.py", "build_rails_4_15_vi__4_13")    # tikaduka setter: its Pañhāvāra note (read-only)
PT = F.PITTHI

NAME = "4-13-dukatika-dassanenapahatabbaduka.md"
ROWS = [   # (4-01 pair title, the pair word of the combined heading)
    ("Dassanenapahātabbadukaṃ", "Dassanenapahātabba"), ("Bhāvanāyapahātabbadukaṃ", "Bhāvanāyapahātabba"),
    ("Dassanenapahātabbahetukadukaṃ", "Dassanenapahātabbahetuka"),
    ("Bhāvanāyapahātabbahetukadukaṃ", "Bhāvanāyapahātabbahetuka"), ("Savitakkadukaṃ", "Savitakka"),
    ("Savicāradukaṃ", "Savicāra"), ("Sappītikadukaṃ", "Sappītika"), ("Pītisahagatadukaṃ", "Pītisahagata"),
    ("Sukhasahagatadukaṃ", "Sukhasahagata"), ("Upekkhāsahagatadukaṃ", "Upekkhāsahagata"),
    ("Kāmāvacaradukaṃ", "Kāmāvacara"), ("Rūpāvacaradukaṃ", "Rūpāvacara"), ("Arūpāvacaradukaṃ", "Arūpāvacara"),
    ("Pariyāpannadukaṃ", "Pariyāpanna"), ("Niyyānikadukaṃ", "Niyyānika"), ("Niyatadukaṃ", "Niyata"),
    ("Sauttaradukaṃ", "Sauttara"), ("Saraṇadukaṃ", "Saraṇa"),
]


def side_pf(pm):
    """A side from a 4-01 final-pair member (3-01's compound: one surface per ending)."""
    return M.side_from(pm, {e: pm.pforms[e][0] for e in ("aṃ", "o", "assa")})


def make_pairs():
    return [M.DPair(pali, PT[t].topic, [side_pf(PT[t].a), side_pf(PT[t].b)]) for t, pali in ROWS]


def _frag(t):
    return D.pair_fragment(PT[t].topic)


def _vi(t, k):
    return (PT[t].a if k == 0 else PT[t].b).vi


for _t, _p in ROWS:                                                # «<X>dukasadisaṃ» references (sadisa_note)
    M.like_pair(_p, _frag(_t))
M.like_pair("Dassanena pahātabba", _frag("Dassanenapahātabbadukaṃ"))           # (written apart in the notes)
M.like_pair("Dassanena pahātabbahetuka", _frag("Dassanenapahātabbahetukadukaṃ"))
M.LIKE["Kusala"] = f"{M.TERM} {D.TRIPLETS[0].members[0].vi}"      # «Kusalasadisaṃ» = «giống như thuật ngữ thiện»

_KUS = D.TRIPLETS[0].members
_SK = M.TR.T1.SUBKIND
_T1 = M.TR.T1
_num = _T1.num_vi
_PV = M._PV


def loc(t, k, n=None):
    """A member locative in a count note = «ở thuật ngữ <member>» (termbase dassane / nadassane / avitakke /
    narūpāvacare / naarūpāvacare «thuật ngữ …»; 3-02's «lokuttare» «phần về những gì …» is that word's entry)."""
    v = f"ở {M.TERM} {_vi(t, k)}"
    return f"{v} có {_num(n)}" if n else v


def mul(t, k, n=None):
    """A «<member>mūlaka / mūle» series (3-01 «(hetumūlake tīṇi)» «trong chuỗi khởi đầu bằng hiện tượng …»)."""
    v = f"chuỗi khởi đầu bằng hiện tượng {_vi(t, k)}"
    return f"{v} có {_num(n)}" if n else v


def _v(n):
    return M.vara_note(n, _num)[1:-1]


_DAS, _KAM, _RUP, _ARU, _NIY, _AVT = ("Dassanenapahātabbadukaṃ", "Kāmāvacaradukaṃ", "Rūpāvacaradukaṃ",
                                      "Arūpāvacaradukaṃ", "Niyatadukaṃ", "Savitakkadukaṃ")
_KUS_ALL = f"{cap(M.TERM)} {_KUS[0].vi}, {M.TERM} {_KUS[1].vi} và {M.TERM} {_KUS[2].vi}"
_SAPF = _frag("Sappītikadukaṃ")
_CHA_IJ = f"{_T1.count_place('indriya', False)}, {_T1.count_place('jhāna', False)} có sáu"    # indriye jhāne cha
_KT_PV = K.TIKADUKA_NOTES["(Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ.)"]            # (4-15)
VOCAB = {
    "SLIPS": [
        (r"\bkusalaṃ dhamma paṭicca", "kusalaṃ dhammaṃ paṭicca", "slip dhamma = dhammaṃ (^7-47-11)"),
        (r"\(niyate sahajātādhipati, dutiye ārammaṇādhipati sahajātādhipati\)",
         "(niyate sahajātādhipati, dutiye ārammaṇādhipati, sahajātādhipati)",
         "missing comma between two sub-kinds (^7-47-99), rendered as meant"),
    ],
    "INLINE_NOTES": {
        "(dassane ekaṃ, nadassane dve)": f"({loc(_DAS, 0, 'ekaṃ')}, {loc(_DAS, 1, 'dve')})",
        "(dassanena pahātabbamūlakaṃ ekaṃ, nadassane dve, ārammaṇādhipati, sahajātādhipati, ekārammaṇādhipati)":
            f"({mul(_DAS, 0, 'ekaṃ')}, {loc(_DAS, 1, 'dve')}, {_SK['ārammaṇādhipati']}, {_SK['sahajātādhipati']}, "
            f"một {_SK['ārammaṇādhipati']})",
        "(dassanamūlakaṃ ekaṃ, nadassane ekaṃ)": f"({mul(_DAS, 0, 'ekaṃ')}, {loc(_DAS, 1, 'ekaṃ')})",
        "(nadassane dve, ghaṭane ekaṃ, saṃkhittaṃ)":
            f"({loc(_DAS, 1, 'dve')}, trong kết hợp có một, đã được tóm lược)",       # (3-01 «ghaṭanā tīṇi»)
        "(heṭṭhā tīsu sahajātādhipati, avitakke ekaṃ, sahajātādhipati)":
            f"(ở ba câu hỏi phía trước, {_SK['sahajātādhipati']}, {loc(_AVT, 1, 'ekaṃ')}, {_SK['sahajātādhipati']})",
        "(cattāri sahajātādhipati)": f"(trong bốn câu hỏi, {_SK['sahajātādhipati']})",     # (4-12 «majjhe tīṇi …»)
        "(sabbattha cha. Saṃkhittaṃ)": "(ở mọi chỗ đều có sáu. Đã được tóm lược)",
        "(sabbattha dve, saṃkhittaṃ)": "(ở mọi chỗ đều có hai, đã được tóm lược)",
        "(kāmāvacare ekaṃ, nakāmāvacare dve)": f"({loc(_KAM, 0, 'ekaṃ')}, {loc(_KAM, 1, 'dve')})",
        "(kāmāvacare dve, nakāmāvacare ekaṃ)": f"({loc(_KAM, 0, 'dve')}, {loc(_KAM, 1, 'ekaṃ')})",
        "(kāmāvacare ekaṃ, nakāmāvacare tīṇi, kāmāvacare sahajātādhipatiyeva)":
            f"({loc(_KAM, 0, 'ekaṃ')}, {loc(_KAM, 1, 'tīṇi')}, {loc(_KAM, 0)} chỉ có {_SK['sahajātādhipati']})",
        "(rūpāvacare ekaṃ, sahajātādhipatiyeva, narūpāvacare dve)":
            f"({loc(_RUP, 0, 'ekaṃ')}, chỉ có {_SK['sahajātādhipati']}, {loc(_RUP, 1, 'dve')})",
        "(rūpāvacare ekaṃ, narūpāvacare dve)": f"({loc(_RUP, 0, 'ekaṃ')}, {loc(_RUP, 1, 'dve')})",
        "(arūpāvacaramūle dve, naarūpāvacare ekaṃ)": f"(trong {mul(_ARU, 0, 'dve')}, {loc(_ARU, 1, 'ekaṃ')})",
        "(arūpāvacaramūle tīṇi, naarūpe ekaṃ)": f"(trong {mul(_ARU, 0, 'tīṇi')}, {loc(_ARU, 1, 'ekaṃ')})",
        "(niyate sahajātādhipati, dutiye ārammaṇādhipati, sahajātādhipati)":
            f"({loc(_NIY, 0)} có {_SK['sahajātādhipati']}, ở câu hỏi thứ hai có {_SK['ārammaṇādhipati']}, "
            f"{_SK['sahajātādhipati']})",
        "(Yathā kusalattike pañhāvāraṃ evaṃ vitthāretabbaṃ.)": _KT_PV,           # (4-15's note; comma as 4-15)
        "(Yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ.)": _KT_PV,
        "(sappītikadukaabyākatasadisaṃ. Pañhāvāre kusalākusale indriye jhāne cha, abyākate nava)":
            f"(giống như {M.pada_of(2, _SAPF)}. Trong {_PV}, ở {M.TERM} {_KUS[0].vi} và {_KUS[1].vi}, {_CHA_IJ}, "
            f"ở {M.TERM} {_KUS[2].vi} có chín)",                                    # termbase abyākate, kusalākusale
        "(sappītikadukasadisaṃ, upekkhāti nānāupekkhā abyākate. Paccanīye nahetuyā nava, najhāne cha)":
            f"(giống như {_SAPF}, “sự bình thản” là nhiều loại bình thản khác nhau ở {M.TERM} {_KUS[2].vi}. "
            f"Trong chiều nghịch, {_T1.count_place('hetu', True)} có chín, {_T1.count_place('jhāna', True)} có sáu)",
    },
    "NOTES": {
        "(Kusalampi akusalampi abyākatampi sappītikadukasadisaṃ)": f"({_KUS_ALL} cũng giống như {_SAPF})",
        "(Kusalampi akusalampi abyākatampi sappītikadukasadisaṃ. Akusalaṃ dhammaṃ paṭicca… paccanīye nahetuyā ekaṃ. "
        "Abyākataṃ dhammaṃ paṭicca… paccanīye nahetuyā nava… najhāne cha, kātabbā. Paccanīye pañhāvāre kusalākusale "
        "indriye jhāne cha, pañhāvāre abyākate nava)":
            f"({_KUS_ALL} cũng giống như {_SAPF}. Tùy thuộc vào hiện tượng {_KUS[1].vi}… trong chiều nghịch, "
            f"{_T1.count_place('hetu', True)} có một. Tùy thuộc vào hiện tượng {_KUS[2].vi}… trong chiều nghịch, "
            f"{_T1.count_place('hetu', True)} có chín… {_T1.count_place('jhāna', True)} có sáu, nên được làm. Trong "
            f"chiều nghịch, trong {_PV}, ở {M.TERM} {_KUS[0].vi} và {_KUS[1].vi}, {_CHA_IJ}, trong {_PV}, ở "
            f"{M.TERM} {_KUS[2].vi} có chín)",
        "(saṃkhittaṃ. Evaṃ sabbattha akusalaṃ vitthāretabbaṃ. Sappītikadukasadisaṃ)":
            f"(đã được tóm lược. {cap(M.TERM)} {_KUS[1].vi} nên được trình bày chi tiết như vậy ở mọi chỗ. Giống như "
            f"{_SAPF})",
        "(saṃkhittaṃ. Yathā kāmāvacaradukaabyākatasadisaṃ, ettakāyeva pañhā heṭṭhuparikaṃ parivattanti. "
        "Sahajātavārampi… pañhāvārampi sabbattha vitthāretabbaṃ)":
            f"(đã được tóm lược. Theo cách giống như {M.pada_of(2, _frag(_KAM))}, chỉ có chừng ấy câu hỏi, phần "
            f"dưới và phần trên hoán đổi cho nhau. " + _v("(Sahajātavārampi… pañhāvārampi sabbattha vitthāretabbaṃ)") + ")",
        "(saṃkhittaṃ. Sahajātavārampi… pañhāvārampi sabbattha vitthāretabbaṃ lokiyadukaabyākatasadisaṃ)":
            "(đã được tóm lược. " + _v("(Sahajātavārampi… pañhāvārampi sabbattha vitthāretabbaṃ)")
            + f", giống như {M.LIKE['Lokiyadukaabyākata']})",
    },
}
_PITI_ADI = f"{cap(_frag('Pītisahagatadukaṃ'))} và các mục khác với {D.TRIPLETS[0].vi_title}"    # (3-06 «-ādidukāni»)
TITLES = {"1-7. Paṭiccavārādi": f"1-7. {cap(D.TB_PATICCADI)}",
          "90-91-1. Pītisahagatādiduka-kusalattikaṃ": f"90-91-1. {_PITI_ADI}"}
CLOSINGS = {"Piṭṭhidukakusalattikaṃ niṭṭhitaṃ.": f"{F.TITLES['Piṭṭhidukaṃ']} với {D.TRIPLETS[0].vi_title} đã hoàn tất."}
PURE = [PT["Upekkhāsahagatadukaṃ"].a, PT["Upekkhāsahagatadukaṃ"].b]   # «Upekkhāsahagatañca naupekkhāsahagatañca dhammaṃ»
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-4-13.md"
EXTRA = [
    ("Group frames used here (build_rails_4-03_vi.vara_note, sadisa_note)", [
        (n, M.sadisa_note(n.replace("…pe… ", "… ").replace(" …", "…"), _num)) for n in (
            "(saṃkhittaṃ. Dassanena pahātabbadukaakusalasadisaṃ. Sahajātavārepi …pe… pañhāvārepi sabbattha "
            "vitthāretabbaṃ)",
            "(saṃkhittaṃ. Savitakkadukakusalasadisaṃ. Sahajātavārampi…pe… pañhāvārampi vitthāretabbaṃ)",
            "(saṃkhittaṃ. Kusalasadisaṃ. Sahajātavāropi…pe… pañhāvāropi vitthāretabbā)")]),
    ("Termbase notes (reported)", [
        ("Pītisahagatādiduka-kusalattikaṃ (heading)", f"«{_PITI_ADI}» (no entry; 3-06's «-ādidukāni … và các mục "
         "khác»)"),
        ("heṭṭhā tīsu / heṭṭhuparikaṃ parivattanti (notes)", "«ở ba câu hỏi phía trước» (3-10 «ở phần trước») / «phần "
         "dưới và phần trên hoán đổi cho nhau» (no entries; review r9)"),
        ("nānāupekkhā (note)", "«nhiều loại bình thản khác nhau» (no entry; termbase upekkhāti «sự bình thản»)"),
        ("ekārammaṇādhipati (note)", "«một chủ đạo theo đối tượng» (eka + ārammaṇādhipati, 1-01 sub-kind)"),
        ("ettakāyeva pañhā (note)", "«chỉ có chừng ấy câu hỏi» (as 4-10 «tattakā eva pañhā»)"),
        ("dassane / nadassane / avitakke / kāmāvacare / narūpāvacare … (count-note locatives)", "«ở thuật ngữ <member>» "
         "(termbase dassane «thuật ngữ cần dứt bỏ …» etc.; 3-02 / 4-11 «ở phần về những gì …» follow the lokuttare "
         "entry: open for the consistency step)"),
        ("noX of the final pairs (nadassanena pahātabbo …)", "4-01's members («không cần dứt bỏ …»): termbase misses on "
         "the paccanīya forms are decision-level"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Upekkhāsahagatañca naupekkhāsahagatañca dhammaṃ (^7-47-59)", "no triplet word: the two pair members alone "
         "(4-01's members, «hiện tượng có sự bình thản đi kèm và hiện tượng không có sự bình thản đi kèm»)"),
        ("… uppajjati hetupaccayā nava pañhā (^7-47-61)", "a count «nava pañhā» after the head: kept"),
        ("naarūpe (^7-47-84)", "= naarūpāvacare (abbreviated): the member"),
        ("(Yathā kusalattike pañhāvāraṃ evaṃ vitthāretabbaṃ.) (^7-47-36, ^7-47-108)", "no comma before evaṃ: 4-15's "
         "Vietnamese (with the comma Vietnamese needs)"),
    ]),
]


def make_engine():
    E = M.MultiDukatika("4-13", make_pairs(), M.group_vocab(VOCAB), NAME, titles=TITLES, closings=CLOSINGS,
                        pure=PURE)
    M.check_titles(E, fragment_misfits=FRAGMENT_MISFITS)
    # «… uppajjati hetupaccayā nava pañhā (note).» (^7-47-61): the head, then the count with its noun («có chín câu
    # hỏi», as «hetupaccayā… tīṇi» «do điều kiện gốc rễ… có ba»), then the note
    T = E.T
    head = "Xups_kusala_abyakataaṃ dhammaṃ paṭicca xups_kusala_abyakatao dhammo uppajjati hetupaccayā"
    note = "(sappītikadukaabyākatasadisaṃ. Pañhāvāre kusalākusale indriye jhāne cha, abyākate nava)"
    key = E.norm_pali(NAVA_PANHA)
    assert key == f"{head} nava pañhā {note}.", key
    T.EXACT[key] = f"{E.flow(head)}, có {_num('nava')} câu hỏi {VOCAB['INLINE_NOTES'][note]}."
    EXTRA.append(("A count after a head (explicit)", [(NAVA_PANHA, T.EXACT[key])]))
    return E


NAVA_PANHA = ("Upekkhāsahagataṃ abyākataṃ dhammaṃ paṭicca upekkhāsahagato abyākato dhammo uppajjati hetupaccayā nava "
              "pañhā (sappītikadukaabyākatasadisaṃ. Pañhāvāre kusalākusale indriye jhāne cha, abyākate nava).")


FRAGMENT_MISFITS = ("Bhāvanāyapahātabba",)       # termbase gap (no Bhāvanāyapahātabbaduka(ṃ)): 4-01's topic used


def notes_md(E):
    return M.multi_notes(E, NAME, "4-13-dukatika-dassanenapahatabbaduka", M.group_vocab(VOCAB), EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-13", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
