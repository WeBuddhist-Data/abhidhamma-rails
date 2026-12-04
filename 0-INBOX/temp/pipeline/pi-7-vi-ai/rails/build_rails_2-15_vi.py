"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-15-ajjhattattika (the internal triplet).

Built on build_rails_1-02_vi (the triplet-member slots) and build_rails_2-13_vi (this group's count frame and shared
vocabulary), both by importlib, read-only. Members: ajjhatta «ở nơi bản thân» (declined) and bahiddhā «ở bên ngoài
bản thân» (indeclinable: the same form in every case, so the head regexes and the member + noun combinations are
extended here with the bare form); the third member is the pair «Ajjhatto ca bahiddhā ca dhammā» / «Ajjhatto dhammo ca
bahiddhā dhammo ca» = «hiện tượng ở nơi bản thân và hiện tượng ở bên ngoài bản thân». Keep apart: ajjhattika «thuộc
phần bên trong», bāhira «thuộc phần bên ngoài» (1-01).
Exposed for 2-16: MEMBERS, AJJ, BAH, install_indeclinable, VOCAB15.

usage: python -I -X utf8 -B build_rails_2-15_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-15_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


B13 = _load("build_rails_2-13_vi.py", "build_rails_2_13_vi")      # this group's 2-13 (read-only)
TR = B13.TR
PE = S.PE
T0 = TR.T1
NAME = "2-15-ajjhattattika.md"
AJJ_VI, BAH_VI = "ở nơi bản thân", "ở bên ngoài bản thân"         # termbase Ajjhattaṃ / Bahiddhā; pi-1 rails
AJJ = TR.Member("ajjhatta", "ajjhatt", AJJ_VI)
BAH = TR.Member("bahiddha", "bahiddh", BAH_VI)                    # (form «bahiddhā» = stem + ā)
MEMBERS = [AJJ, BAH]
SENSES = [("cakkhu", "mắt"), ("sota", "tai"), ("ghāna", "mũi"), ("jivhā", "lưỡi"), ("kāya", "thân")]


def install_indeclinable(E, word="bahiddhā"):
    """The indeclinable member: every case slot of the head regexes takes the bare form, and every member + noun
    combination 1-02 makes for a declined member is made for it too («bahiddhā khandhā», «bahiddhā cakkhuṃ», «bahiddhā
    kāyassa», «bahiddhā kabaḷīkāro āhāro» …). The pañhā head also takes «A dhammo ca B dhammo ca»."""
    T = E.T
    toks = [m.tok for m in E.members]
    acc = TR.alt([t + e for t in toks for e in ("aṃ", "añca")] + [word], True)
    nom = TR.alt([t + "o" for t in toks] + [word], True)
    dat = TR.alt([t + "assa" for t in toks] + [word], True)
    T.HEAD_TOK = re.compile(rf"""
      (?P<Q>[Ss]iyā)(?=\ )
     |(?P<ACC>(?:(?:{acc})\ )+(?:dhammaṃ\ )?(?:{T.VERB_RE}))(?=[\s….,]|$)
     |(?P<ACC0>(?:{acc})(?:\ (?:{acc}))*(?:\ dhammaṃ)?)(?=…)
     |(?P<NOM>(?:{nom})(?:\ ca)?(?:\ (?:{nom})(?:\ ca)?)*(?:\ (?:dhammo|dhammā))?
              (?:\ (?:uppajjeyyuṃ|uppajjeyya|uppajjanti|uppajjati))?)(?=[\s….,]|$)
     |(?P<ABL>[A-Za-zāīūṃṅñṭḍṇḷĀĪŪṬḌṆḶ]+paccayā)(?=[\s….,;]|$)
     |(?P<CNT>(?:ekaṃ|ekā|dve|tīṇi|tisso|cattāri|pañca|cha|satta|aṭṭha|nava|dasa))(?=[\s.]|$)
     |(?P<NOTE>\([^)]*\))
     |(?P<ELL>…)
     |(?P<SP>\ +)
     |(?P<DOT>\.)
    """, re.X)
    T.PANHA_HEAD = re.compile(rf"(?P<S>(?:{nom})(?: dhammo)?(?: ca(?: (?:{nom})(?: dhammo)? ca)+)?)(?: dhamm(?:o|ā))? "
                              rf"(?P<O>(?:{dat})(?: ca(?: (?:{dat}) ca)+)?)(?: dhammassa)?(?=[\s.,…]|$)")
    key = E.member_of(word)
    vi = E.by_key[key].vi
    mem_first = tuple(f for mb in E.members for f in mb.forms()) + (word,)
    plex = [(k, cv) for k, cv in T.PLEX.items() if "_" not in k and "§" not in k and not k.startswith(mem_first)]
    for k, (c, v) in plex:
        T.PLEX.setdefault(f"{word} {k}", (c, f"{v} {vi}"))
    T.PLEX.setdefault(f"{word}dhipati", ("N", f"yếu tố chủ đạo {vi}"))
    T.PLEX.setdefault(f"{word} kāyassa", ("D", f"thân {vi}"))
    T.PLEX.setdefault(f"{word} kabaḷīkāro āhāro", ("N", f"thức ăn trong vai trò dưỡng chất {vi}"))
    for k, v in [(k, v) for k, v in T.ACC_OBJ.items() if "_" not in k and not k.startswith(mem_first)]:
        T.ACC_OBJ.setdefault(f"{word} {k}", f"{v} {vi}")
    for k, v in [(k, v) for k, v in T.NOMS.items() if "_" not in k and not k.startswith(mem_first)]:
        T.NOMS.setdefault(f"{word} {k}", f"{v} {vi}")
    T.VP.setdefault(f"{word} jhānaṃ uppādeti", f"làm phát sinh tầng thiền {vi}")


VOCAB15 = {   # strings of the internal / external pair (2-15, 2-16)
    "SUBJ_N": {"paro": "người khác"},                                      # termbase paro
    "MODS": {"ajjhattikā": "thuộc phần bên trong"},                          # termbase Ajjhattikā (kept apart)
    "PLEX": {"cakkhu": ("N", "mắt")},
    "CLAUSES": {
        "cetopariyañāṇena bahiddhā cittasamaṅgissa cittaṃ jānāti":
            f"bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm {BAH_VI}",   # termbase cittasamaṅgissa
    },
    "FRAG": {
        "cetopariyañāṇena bahiddhā cittasamaṅgissa":
            f"bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm {BAH_VI}",
        "pubbe samudāciṇṇe": "biết các phiền não đã từng quen khởi lên trước đây",    # «pubbe samudāciṇṇe…pe…»
        "jhānā vuṭṭhahitvā": "sau khi xuất khỏi tầng thiền",
        "pubbe suciṇṇāni": "những việc đã khéo làm trước đây",
        "(anantarasadisaṃ)": f"(giống như {S.cname('anantara')})",            # a note between two cuts
        "dve khandhe": "hai khối",                                             # «…pe… dve khandhe…pe…» (pañhā)
    },
}
for _s, _v in SENSES:                       # «bahiddhā rūpāyatanaṃ ajjhattaṃ cakkhuviññāṇassa» (adverbial ajjhattaṃ)
    VOCAB15["PLEX"][f"ajjhattaṃ {_s}viññāṇassa"] = ("D", f"thức qua {_v} {AJJ_VI}")
VOCAB = B13.merge(B13.SHARED, VOCAB15, {
    "SLIPS": [
        (r"\bsotudhātuyā", "sotadhātuyā", "slip sotudhātuyā = sotadhātuyā (^7-21-28)"),
        (r"saṅghaṃ bhindati bahiddhā saddhā", "saṅghaṃ bhindati. Bahiddhā saddhā",
         "missing full stop between two sentences (^7-21-35), rendered as meant"),
    ],
    "HEADINGS": {"Ajjhattattikaṃ": "Bộ ba về những gì ở nơi bản thân",
                 "4-6. Nissaya-saṃsaṭṭha-sampayuttavāro":
                     "4-6. Mục về sự nương tựa, mục về sự hòa lẫn và mục về sự gắn liền"},
    "CLOSING": {"Ajjhattattikaṃ niṭṭhitaṃ.": "Bộ ba về những gì ở nơi bản thân đã hoàn tất."},
    "INLINE_NOTES": {
        "(purejātepi āsevanepi paṭisandhi natthi)":
            f"(trong {T0.count_place('purejāta', False)} và {T0.count_place('āsevana', False)} cũng không có sự "
            f"kết nối tái sinh)",                                                                 # as 2-14
        "(anulomasahajātasadisaṃ, ninnānākaraṇaṃ)":
            f"(giống như {S.cname('sahajāta')} trong chiều thuận, không có sự khác biệt)",
        "(paripuṇṇaṃ)": "(đầy đủ)",
        "(paṭisandhi natthi)": "(không có sự kết nối tái sinh)",
        "(nahetusadisaṃ. Moho natthi)": f"(giống như {T0.name_of('hetu', True)}. Không có sự si mê)",
        "(saṃkhittaṃ, sabbattha dve)": "(đã được tóm lược, ở mọi chỗ đều có hai)",
        "(paṭiccavārasadisaṃ)": "(giống như mục về sự tùy thuộc)",
        "(vatthuṃ atirekaṃ, paṭiccavārasadisaṃ)": "(thêm chỗ dựa, giống như mục về sự tùy thuộc)",
        "(sahajātavāre paripuṇṇā)": "(trong mục về sự cùng sinh thì đầy đủ)",
        "(mahābhūtānaṃ khandhānañca pacchā pañcāyatanāni ca vatthu ca kātabbā)":
            "(sau các yếu tố cơ bản và các khối, năm lĩnh vực nhận biết và chỗ dựa nên được làm)",
        "(pavattipaṭisandhipi mahābhūtāpi kātabbā)":
            "(đời sống và sự kết nối tái sinh cũng như các yếu tố cơ bản cũng nên được làm)",
        "(paṭiccavārapaccanīye vippayuttasadisaṃ)":
            f"(giống như {S.cname('vippayutta')} trong chiều nghịch của mục về sự tùy thuộc)",
        "(purimā purimā bahiddhāti nānākaraṇaṃ, taṃyeva gamanaṃ)":
            f"(“trước, trước nữa {BAH_VI}” là điểm khác biệt, vẫn là hướng đi ấy)",
        "(ajjhattasadisaṃyeva)": f"(giống hệt như thuật ngữ {AJJ_VI})",
        "(paripuṇṇaṃ, paṭiccavārasadisaṃ)": "(đầy đủ, giống như mục về sự tùy thuộc)",
        "(rūpajīvitindriyampi vitthāretabbaṃ)": "(năng lực sống thuộc vật chất cũng nên được trình bày chi tiết)",
        "(mātikāpadāni anumajjantena vitthāretabbāni)":
            "(các thuật ngữ của ma trận nên được trình bày chi tiết trong khi rà soát lần lượt)",
        "(pavattipaṭisandhi)": "(đời sống và sự kết nối tái sinh)",
        "(bahiddhā ninnānākaraṇaṃ, mātikāpadāni vitthāretabbāni)":
            f"({BAH_VI} thì không có sự khác biệt, các thuật ngữ của ma trận nên được trình bày chi tiết)",
        "(saṃkhittaṃ, sabbattha cha kātabbā)": "(đã được tóm lược, ở mọi chỗ nên được làm thành sáu)",
        "(anulomapadāni gaṇetabbāni)": "(các thuật ngữ của chiều thuận nên đếm)",
    },
    "NOTES": {
        "(Sahajātavāro paṭiccavārasadiso.)": "(Mục về sự cùng sinh giống như mục về sự tùy thuộc.)",
        "(Nissayavāro paccayavārasadiso. Saṃsaṭṭhavāropi sampayuttavāropi vitthāretabbo.)":
            "(Mục về sự nương tựa giống như mục về sự làm điều kiện. Mục về sự hòa lẫn và mục về sự gắn liền cũng "
            "nên được trình bày chi tiết.)",
    },
})
REUSED = [
    ("ajjhattā dhammā", "các hiện tượng ở nơi bản thân", "1"),
    ("bahiddhā dhammā", "các hiện tượng ở bên ngoài bản thân", "1"),
]
EXTRA = [
    ("The pair member (both members together)", [
        ("Ajjhatto ca bahiddhā ca dhammā / Ajjhatto dhammo ca bahiddhā dhammo ca",
         f"hiện tượng {AJJ_VI} và hiện tượng {BAH_VI}"),
        ("bahiddhā (indeclinable member, every case)", BAH_VI),
        ("paro (narrative subject)", "người khác"),
        ("ajjhattikā indriyā", "các năng lực thuộc phần bên trong (ajjhattika kept apart from ajjhatta)"),
        ("bahiddhā rūpāyatanaṃ ajjhattaṃ cakkhuviññāṇassa", f"lĩnh vực hình sắc {BAH_VI} cho thức qua mắt {AJJ_VI} "
         "(ajjhattaṃ before a dative read as the member, as meant)"),
    ]),
    ("Termbase notes", [
        ("(…taṃyeva gamanaṃ) / (ajjhattasadisaṃyeva)", "gamana «hướng đi» (termbase dutiyagamanasadisaṃ); X-sadisaṃ "
         "«giống như thuật ngữ X» (termbase atītasadisaṃ)"),
        ("(sabbattha cha kātabbā)", "«ở mọi chỗ nên được làm thành sáu» (kātabbā «nên được làm»)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-15.md"


def fix_notes(text):
    """generic_notes writes the sample rows with declined forms of the last member; bahiddhā does not decline."""
    return (text.replace("bahiddho dhammo", "bahiddhā dhammo").replace("bahiddhassa dhammassa", "bahiddhā dhammassa")
            .replace("bahiddha- (member)", "bahiddhā (member, indeclinable)"))


def make_engine(tag="2-15", members=MEMBERS, vocab=VOCAB):
    E = B13.make_engine(tag, members, vocab)
    install_indeclinable(E)
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-15", NOTES_MD,
          lambda e: fix_notes(TR.generic_notes(e, NAME, "2-15-ajjhattattika", VOCAB, EXTRA, REUSED)), REUSED)


if __name__ == "__main__":
    main()
