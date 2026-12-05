"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-05-acayagamittika (the accumulation triplet).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-01_vi (the group's shared vocabulary and
frames), both importlib, read-only. The members are i-stems (ācayagāmī, -iṃ, -issa, -ino, -inā …) while 1-02's slots
read a-stem endings: before parsing, each member form is mapped to the a-stem form with the same case (ācayagāmiṃ →
ācayagāmaṃ, ācayagāmī → ācayagāmo, ācayagāmissa → ācayagāmassa …), inside the engine only (I_STEM); the Pāli file
is unchanged and the Vietnamese depends only on the case.

usage: python -I -X utf8 -B build_rails_2-05_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-05_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402,F401  (read-only import; writes nothing)


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


W = _load("build_rails_2-01_vi.py", "build_rails_2_01_vi")       # the group's first chapter (read-only)
TR = W.TR                                                         # build_rails_1-02_vi (triplet-slot setter)
NAME = "2-05-acayagamittika.md"
ACAYA = "dẫn đến sự tích lũy"
APACAYA = "dẫn đến sự giảm trừ"
NEVA = "không dẫn đến sự tích lũy cũng không dẫn đến sự giảm trừ"
MEMBERS = [
    TR.Member("acaya", "ācayagām", ACAYA),
    TR.Member("apacaya", "apacayagām", APACAYA),
    TR.Member("neva", "nevācayagāmināpacayagām", NEVA),
]
# i-stem ending → a-stem ending with the same case (longest first); «i» alone before a compound member (…cittasamaṅgissa)
I_STEM = [("īnañca", "ānañca"), ("īnaṃ", "ānaṃ"), ("iñca", "añca"), ("issa", "assa"), ("inā", "ena"), ("ino", "ā"),
          ("iyā", "āya"), ("iṃ", "aṃ"), ("ī", "o")]
I_COMPOUND = ("citta", "ādhipati")
AMEM = f"hiện tượng {ACAYA}"
VARIANT_219 = "{ācayagāmi (sī. syā.) evamuparipi}"
VARIANT_219_VI = "[dị bản (Sī., Syā.): ācayagāmi, ở các chỗ sau cũng vậy]"
VOCAB = W.group_vocab({
    "SLIPS": [
        (r"\bNevācayagāmīnāpacayagāmī\b", "Nevācayagāmināpacayagāmī",
         "slip Nevācayagāmīnāpacayagāmī = Nevācayagāmināpacayagāmī (^7-11-5x)"),
        (r"attānaṃ ātāpeti paritāpeti pariyiṭṭhimūlakaṃ", "attānaṃ ātāpeti paritāpeti, pariyiṭṭhimūlakaṃ",
         "missing comma between two verb phrases supplied, as meant (^7-11-5x)"),
        (r"dhammaṃ paṭicca, ", "dhammaṃ paṭicca ", "stray comma after paṭicca in a vāra head dropped (^7-11-6)"),
    ],
    "ACC_OBJ": {"uposathakammaṃ": "ngày trai giới"},
    "PLEX": {"sekkhānaṃ anulomaṃ": ("N", "sự thuận theo của những người còn đang tu học"),
             "paṭibhānapaṭisambhidāya": ("D", "hiểu biết thông suốt về tài ứng đáp")},   # (spelling of -ppaṭi-)
    "VP": {"anuppannaṃ kusalasamāpattiṃ uppādenti": "làm phát sinh thành tựu thiền thiện chưa sinh khởi"},
    "FRAG": {"cakkhuṃ garuṃ katvā assādeti": "lấy mắt làm điều trân trọng mà thỏa thích"},
    "HEADINGS": {"Ācayagāmittikaṃ": "Bộ ba về những gì dẫn đến sự tích lũy"},
    "CLOSING": {"Ācayagāmittikaṃ niṭṭhitaṃ.": "Bộ ba về những gì dẫn đến sự tích lũy đã hoàn tất."},
    "NOTES": {
        "(Paṭiccavārasadisaṃ)": "(Giống như mục về sự tùy thuộc)",
        "(Nissayavāro paccayavārasadiso)": "(Mục về sự nương tựa giống như mục về sự làm điều kiện)",
        "(Sampayuttavāro saṃsaṭṭhavārasadiso.)": "(Mục về sự gắn liền giống như mục về sự hòa lẫn.)",
        "(Cattāripi hi visuṃ ghaṭanā natthi.)": "(Vì cả bốn đều không có sự kết hợp riêng.)",
        "(Nissayapaccaye paccayavāre nissayavārasadisaṃ.)":
            f"(Trong {S.cname('nissaya')}, giống như mục về sự nương tựa trong mục về sự làm điều kiện.)",
        "(Aññamaññapaccaye paṭiccavāre aññamaññasadisaṃ tīṇi.)":
            f"(Trong {S.cname('aññamañña')}, giống như {S.cname('aññamañña')} trong mục về sự tùy thuộc, có ba.)",
        "(Sahajātapaccaye paṭiccavāre sahajātavārasadisā nava pañhā.)":
            f"(Trong {S.cname('sahajāta')}, chín câu hỏi giống như mục về sự cùng sinh trong mục về sự tùy thuộc.)",
    },
    "INLINE_NOTES": {
        "(sabbepi mahābhūtā kātabbā)": "(tất cả các yếu tố cơ bản cũng nên được làm)",
        "(cittasamuṭṭhānampi kaṭattārūpampi upādārūpampi natthi)":
            "(cũng không có vật chất do tâm sinh ra, vật chất do nghiệp đã tạo sinh ra, vật chất phái sinh)",
        "(kusalattikasadisā satta pañhā)": "(bảy câu hỏi giống như bộ ba về thiện)",
        "(ekā pañhā sabbe mahābhūtā kātabbā)": "(một câu hỏi, tất cả các yếu tố cơ bản nên được làm)",
        "(idhāpi ghaṭanā hetusadisā)": f"(ở đây các kết hợp cũng giống như {S.cname('hetu')})",
        "(saṃkhittaṃ, sabbe ghaṭanā kātabbā)": "(đã được tóm lược, tất cả các kết hợp nên được làm)",
        "(paṭiccavārasadisā, satta pañhā)": "(giống như mục về sự tùy thuộc, bảy câu hỏi)",
        "(paripuṇṇaṃ kātabbaṃ, paṭisandhikkhaṇe natthi)":
            "(nên được làm đầy đủ, không có vào khoảnh khắc kết nối tái sinh)",
        "(ācayagāminayena kātabbaṃ)": f"(nên được làm theo phương pháp của {AMEM})",
        "(paṭiccavārasadisaṃ, tīṇi)": "(giống như mục về sự tùy thuộc, có ba)",
        "(tīṇi)": "(có ba)",
        "(dve kātabbā dassitanayena)": "(hai mục nên được làm theo phương pháp đã được chỉ ra)",
    },
})
REUSED = [
    ("ācayagāmino dhammā", ACAYA, "1"),
    ("apacayagāmino dhammā", APACAYA, "1"),
    ("nevācayagāmināpacayagāmino", NEVA, "1"),
]
EXTRA = [
    ("i-stem members (I_STEM, inside the engine only)", [
        (f"{a} → {b}", "same case, same Vietnamese") for a, b in I_STEM] + [
        ("ācayagāmi- before citta / ādhipati", "read as the a-stem compound member (…acittasamaṅgissa, …ādhipati)"),
        ("ācayagāmī before an accusative plural (ācayagāmī khandhe)", "read as the accusative plural -e")]),
    ("Chapter frames (2-01's group frames, first used here)", [
        ("vatthuṃ paccayā ahetukā nevācayagāmināpacayagāmī…pe… (what arises cut after its modifiers)",
         "«lấy chỗ dựa làm điều kiện mà có không có gốc rễ, không dẫn đến sự tích lũy cũng không dẫn đến sự giảm "
         "trừ…»"),
        ("Kāyikaṃ dukkhaṃ… utuṃ… senāsanaṃ upanissāya…pe… vipassati.", "«Nương tựa vào sự khó chịu nơi thân… thời "
         "tiết… chỗ ở… nhìn thấy rõ.»"),
        ("ācayagāmiṃ saddhaṃ upanissāya dānaṃ deti, sīlaṃ…pe… uposathakammaṃ…pe… samāpattiṃ uppādeti",
         "the cut objects bare, as 1-02 («giới hạnh… ngày trai giới… làm phát sinh thành tựu thiền»)"),
    ]),
    ("Variant", [
        ("Ācayagāmī {ācayagāmi (sī. syā.) evamuparipi} dhammo … (^7-11-4x)",
         f"«Hiện tượng {ACAYA} {VARIANT_219_VI} …» (taken out before parsing, put back after the member)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-05.md"


def i_stem_map(t):
    for mb in sorted(MEMBERS, key=lambda m: -len(m.pali)):
        # -ī before an accusative plural noun («ācayagāmī khandhe», «… pahīne kilese») is the accusative plural (-e)
        t = re.sub(rf"(?<!\w)({TR.ci(mb.pali)})ī(?= \w+e(?!\w))", r"\1e", t)
        ends = "|".join(re.escape(a) for a, _ in I_STEM)
        t = re.sub(rf"(?<!\w)({TR.ci(mb.pali)})({ends})(?!\w)",
                   lambda m: m.group(1) + dict(I_STEM)[m.group(2)], t)
        t = re.sub(rf"(?<!\w)({TR.ci(mb.pali)})i(?=(?:{'|'.join(I_COMPOUND)}))", r"\1a", t)
    return t


def back_map(text):
    """notes: the pseudo a-stem forms written back as the Pāli i-stem forms."""
    for mb in sorted(MEMBERS, key=lambda m: -len(m.pali)):
        for a, b in sorted(I_STEM, key=lambda x: -len(x[1])):
            text = re.sub(rf"(?<!\w)({TR.ci(mb.pali)}){re.escape(b)}(?!\w)", lambda m: m.group(1) + a, text)
        text = re.sub(rf"(?<!\w)({TR.ci(mb.pali)})a(?=- \(member\))", r"\1i", text)
    return text


def make_engine():
    E = W.install_shared(TR.Triplet("2-05", MEMBERS, VOCAB))
    T = E.T
    base = T.norm_pali

    def norm_pali(t):
        t = t.replace(f"Ācayagāmī {VARIANT_219} dhammo", "Ācayagāmī dhammo")
        t = re.sub(r"\bNevācayagāmīnāpacayagāmī\b", "Nevācayagāmināpacayagāmī", t)   # (the slip, before I_STEM)
        t2 = i_stem_map(t)
        if t2 != t:
            E.fired["i-stem member forms read with the a-stem slots"] += 1
        return base(t2)
    T.norm_pali = norm_pali
    base_line = E.tr_line

    def tr_line(p, ctx):
        """The variant after the first member (^7-11-4x) is taken out before parsing and put back after the
        member's Vietnamese."""
        r = base_line(p, ctx)
        if VARIANT_219 in p:
            head = f"Hiện tượng {ACAYA}"
            T.need(r.startswith(head), "variant place")
            r = f"{head} {VARIANT_219_VI}" + r[len(head):]
            E.fired["variant after the first member put back"] += 1
        return r
    E.tr_line = tr_line
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-05", NOTES_MD,
          lambda e: back_map(TR.generic_notes(e, NAME, "2-05-acayagamittika", VOCAB, EXTRA, REUSED)), REUSED)


if __name__ == "__main__":
    main()
