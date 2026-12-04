"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-16-ajjhattarammanattika (the internal-object triplet).

Built on build_rails_1-02_vi (the triplet-member slots), build_rails_2-13_vi (this group's frames), build_rails_2-14_vi
(the ārammaṇa member pattern, the paccavekkhati objects, the anupassanā nouns) and build_rails_2-15_vi (ajjhatta /
bahiddhā, the indeclinable member), all by importlib, read-only. The members are the ārammaṇa members; ajjhatta and
bahiddhā are added as members too, so they stand as modifiers («ajjhattārammaṇā bahiddhā khandhā» = «các khối có đối
tượng ở nơi bản thân, ở bên ngoài bản thân», as 2-14).

usage: python -I -X utf8 -B build_rails_2-16_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-16_vi.py --show a b (debug)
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


B13 = _load("build_rails_2-13_vi.py", "build_rails_2_13_vi")
B14 = _load("build_rails_2-14_vi.py", "build_rails_2_14_vi")
B15 = _load("build_rails_2-15_vi.py", "build_rails_2_15_vi")
TR = B13.TR
NAME = "2-16-ajjhattarammanattika.md"
AJJ_AR = TR.Member("ajjhattarammana", "ajjhattārammaṇ", f"có đối tượng {B15.AJJ_VI}")     # termbase Ajjhattārammaṇaṃ
BAH_AR = TR.Member("bahiddharammana", "bahiddhārammaṇ", f"có đối tượng {B15.BAH_VI}")    # termbase Bahiddhārammaṇaṃ
AR_MEMBERS = [AJJ_AR, BAH_AR]
MEMBERS = [AJJ_AR, B15.AJJ, B15.BAH, BAH_AR]
CETO = "bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm"
VOCAB = B13.merge(B13.SHARED, B15.VOCAB15, {
    "SLIPS": [(r"\(sabbattha dve \)", "(sabbattha dve)", "stray space before ) dropped (^7-22-24)")],
    "ACC_OBJ": B14.ACC_NEW,
    "PLEX": B14.PLEX_NEW,
    "FRAG": {"diṭṭhi": "quan điểm"},
    "HEADINGS": {"Ajjhattārammaṇattikaṃ": "Bộ ba về những gì có đối tượng ở nơi bản thân",
                 **{k: v for k, v in B14.VOCAB["HEADINGS"].items() if k.startswith("2-6.")}},
    "CLOSING": {"Ajjhattārammaṇattikaṃ niṭṭhitaṃ.": "Bộ ba về những gì có đối tượng ở nơi bản thân đã hoàn tất."},
    "CLAUSES": {
        "cetopariyañāṇena ajjhattārammaṇabahiddhācittasamaṅgissa cittaṃ jānāti":       # termbase, as written there
            f"{CETO} vừa có đối tượng {B15.AJJ_VI} vừa {B15.BAH_VI}",
        "cetopariyañāṇena bahiddhārammaṇabahiddhācittasamaṅgissa cittaṃ jānāti":       # the termbase sibling
            f"{CETO} vừa có đối tượng {B15.BAH_VI} vừa {B15.BAH_VI}",
    },
    "INLINE_NOTES": {
        **{k: B15.VOCAB["INLINE_NOTES"][k] for k in ("(anulomasahajātasadisaṃ, ninnānākaraṇaṃ)", "(paṭisandhi natthi)",
                                                      "(saṃkhittaṃ, sabbattha dve)")},
        "(nahetusadiso. Moho natthi)": B15.VOCAB["INLINE_NOTES"]["(nahetusadisaṃ. Moho natthi)"],
        "(sabbattha dve)": "(ở mọi chỗ đều có hai)",
        "(saṃkhittaṃ, sabbattha cattāri)": "(đã được tóm lược, ở mọi chỗ đều có bốn)",
        "(sabbattha dve. Evaṃ gaṇetabbaṃ)": "(ở mọi chỗ đều có hai. Nên đếm như vậy)",
    },
    "NOTES": {k: v for k, v in B14.VOCAB["NOTES"].items() if "paṭiccavārasadisā" in k},
})
REUSED = [
    ("ajjhattārammaṇā dhammā", "các hiện tượng có đối tượng ở nơi bản thân", "1"),
    ("bahiddhārammaṇā dhammā", "các hiện tượng có đối tượng ở bên ngoài bản thân", "1"),
]
EXTRA = [
    ("Member slots with two members (as 2-14)", [
        ("ajjhattārammaṇā bahiddhā khandhā", f"các khối có đối tượng {B15.AJJ_VI}, {B15.BAH_VI}"),
        ("Ajjhattārammaṇaṃ bahiddhā dibbaṃ cakkhuṃ paccavekkhati", f"quán xét thiên nhãn có đối tượng {B15.AJJ_VI}, "
         f"{B15.BAH_VI}"),
    ]),
    ("Termbase notes", [
        ("cetopariyañāṇena ajjhattārammaṇabahiddhācittasamaṅgissa cittaṃ jānāti", f"{CETO} vừa có đối tượng "
         f"{B15.AJJ_VI} vừa {B15.BAH_VI} (termbase)"),
        ("bahiddhārammaṇabahiddhācittasamaṅgissa (not in the termbase)", f"«… tâm vừa có đối tượng {B15.BAH_VI} vừa "
         f"{B15.BAH_VI}» (the termbase sibling; 2-14's atītārammaṇapaccuppanna- likewise «vừa … vừa …»)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-16.md"


def add_double_members(E):
    """«A B noun» with an ārammaṇa member A and ajjhatta / bahiddhā B: «noun A, B» (2-14's pattern)."""
    T = E.T
    mem_first = tuple(f for mb in E.members for f in mb.forms()) + ("bahiddhā",)
    base_acc = [(k, v) for k, v in T.ACC_OBJ.items() if "_" not in k and not k.startswith(mem_first)
                and " " not in k.replace("dibbaṃ ", "")]
    for ar in AR_MEMBERS:
        for tm in (B15.AJJ, B15.BAH):
            for k, v in base_acc:
                for e in ("aṃ", "e"):
                    tw = "bahiddhā" if tm is B15.BAH else tm.tok + e
                    T.ACC_OBJ.setdefault(f"{ar.tok}{e} {tw} {k}", f"{v} {ar.vi}, {tm.vi}")


def make_engine():
    E = B13.make_engine("2-16", MEMBERS, VOCAB)
    B15.install_indeclinable(E)
    add_double_members(E)
    B13.category_first(E)
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-16", NOTES_MD,
          lambda e: B15.fix_notes(TR.generic_notes(e, NAME, "2-16-ajjhattarammanattika", VOCAB, EXTRA, REUSED)),
          REUSED)


if __name__ == "__main__":
    main()
