"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 5-10-anulomapaccaniya-duka (the anulomapaccanīya pairs: «Hetuṃ dhammaṃ
paṭicca nahetu dhammo …», «Noāsavaṃ dhammaṃ paṭicca nanoāsavo dhammo …»).

Built on build_rails_5-09_vi (the anulomapaccanīya setter; importlib, read-only): the positive members are the finished
pair chapters' (5-04's POS, read through 3-01 … 3-10, 4-01), the negated members 5-04's NEG_PAIRS. The same surface is
told by its slot: «Nahetuṃ dhammaṃ paṭicca» (positive basis) «không phải là gốc rễ», «nahetu dhammo uppajjati» «không
phải loại gốc rễ» (APPROVED §6); Nadassanena / Nabhāvanāya pahātabbaṃ «không phải loại …» in both (APPROVED §6, 5-10).
Exposed: POS_PAIRS (title → [positive a, b]), pos_of(title, side), make_engine.

usage: python -I -X utf8 -B build_rails_5-10_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_5-10_vi.py --brief a b w (debug)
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


A9 = _load("build_rails_5-09_vi.py", "build_rails_5_09_vi__a10")      # anulomapaccanīya setter (read-only)
N4, N3, P, D, D5 = A9.N4, A9.N3, A9.P, A9.D, A9.D5
POS = N4.POS

# =================================================================================================================
# The positive members
# =================================================================================================================
POS_PAIRS = {}


def pos_of(title, side, extra=None):
    """The positive member of a pair (side «a» / «b») as a slot member, the finished pair chapter's Vietnamese."""
    k = f"{N4._slug(title)}_{side}"
    for mb in POS_PAIRS.get(title, []):
        if mb.key == f"p{k}":
            return mb
    mb = A9.pos_pm(k, getattr(POS[title], side), extra)
    POS_PAIRS.setdefault(title, []).append(mb)
    return mb


# 5-10 writes «Nakenaci viññeyyaṃ» for the pair's second member; 5-04's naK = «nakenaci viññeyyo» is the negated first
_KEN = {e: ["nakenaci viññeyy" + e] for e in N3.SLOT_ENDS}
for _t in POS:
    pos_of(_t, "a")
    pos_of(_t, "b", _KEN if _t == "Kenaciviññeyyadukaṃ" else None)
# Nadassanena / Nabhāvanāya pahātabbaṃ (first slot): 4-01's member «không cần dứt bỏ bằng …», as 5-11, 5-12, 5-14 (user
# decision D6, 2026-12-02; it supersedes APPROVED §6 for this slot); the arising slot keeps 5-04's «không phải loại …»
# «āsavavippayuttañceva no ca āsavañca» (^7-64-20), written so for «āsavasampayuttañceva no ca āsavañca»: as written,
# 3-03's «X nhưng không phải là ô nhiễm»
_AV = P.PM("pasavavippnoca", "xpasavavippnoca",
           f"{POS['Āsavasampayuttadukaṃ'].b.vi} nhưng {N4.no_vi('Āsavadukaṃ')}",
           {"aṃ": ["āsavavippayuttañceva no ca āsavaṃ"], "añca": ["āsavavippayuttañceva no ca āsavañca"]},
           slot_only=True)
_AV.pos_vi = _AV.vi
POSITIVES = [mb for ms in POS_PAIRS.values() for mb in ms] + [_AV]
# «nocitto dhammo uppajjati» (second slot): the negated citta written with «no-» (5-04 writes «na-»): «không phải loại
# tâm», as 5-04's CLUSTER_NO
NOCITTA = N3.neg_pair_member(N4._slug("Cittadukaṃ") + "_a", POS["Cittadukaṃ"].a, prefixes=("na", "no"))
NEGATIVES = [NOCITTA if mb.key == NOCITTA.key else mb for mb in N4.MEMBERS]
assert NOCITTA in NEGATIVES

# =================================================================================================================
# Chapter 5-10-anulomapaccaniya-duka
# =================================================================================================================
NAME = "5-10-anulomapaccaniya-duka.md"
_ADI = "và các mục khác"
TITLES = {
    **N4.titles(),
    # «Xdukādi» / «Xādidukāni»: 5-04's «32-49. Oghādidukāni» «… và các mục khác» (5-02, termbase)
    "7-8. Sappaccayadukādi": f"7-8. {N4.PAIR_TITLES['Sappaccayadukaṃ']} {_ADI}",
    "20-49. Saññojanadukādi": f"20-49. {N4.PAIR_TITLES['Saññojanadukaṃ']} {_ADI}",
    "50-54. Parāmāsadukāni": f"50-54. Các {low(N4.PAIR_TITLES['Parāmāsadukaṃ'])}",      # plural (review r12)
    "57-68. Cetasikadukādi": f"57-68. {N4.PAIR_TITLES['Cetasikadukaṃ']} {_ADI}",
    "69-74. Upādānagocchakaṃ": f"69-74. {N4.GROUP_TITLES['Upādānagocchakaṃ']}",
    "75-82. Kilesagocchakaṃ": f"75-82. {N4.GROUP_TITLES['Kilesagocchakaṃ']}",
    "87-88. Savitakkadukādi": f"87-88. {N4.PAIR_TITLES['Savitakkadukaṃ']} {_ADI}",
    "89-92. Sappītikadukādi": f"89-92. {N4.PAIR_TITLES['Sappītikadukaṃ']} {_ADI}",
    "93-95. Kāmāvacarādidukāni": f"93-95. Các {low(N4.PAIR_TITLES['Kāmāvacaradukaṃ'])} {_ADI}",     # (plural)
}
# ^7-64-14: a bracketed sentence and the editors' remark in braces (written as [ ], the sample's variant brackets)
_LO, _NLI, _NLO = (pos_of("Lokiyadukaṃ", "b").vi, N4.neg_of("Lokiyadukaṃ", "a").vi, N4.neg_of("Lokiyadukaṃ", "b").vi)
LOK_PALI = ("(Lokuttaraṃ dhammaṃ paṭicca nalokiyo ca nalokuttaro ca dhammā uppajjanti hetupaccayā.) {ayaṃ saṅkhyā "
            "vicāretabbā, nalokiyanalokuttaradhammo nāma natthi} (3)")
LOK_VI = (f"(Tùy thuộc vào hiện tượng {_LO} mà hiện tượng {_NLI} và hiện tượng {_NLO} sinh khởi do điều kiện gốc rễ.) "
          f"[số đếm này nên được xem xét, không có hiện tượng nào gọi là vừa {_NLI} vừa {_NLO}] (3)")
VOCAB = N3.G7.merge(D5.P09.citta_vocab(), {                         # 3-09's citta noun («tâm»), as 5-04
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"\bnanahetu dhammo ca uppajjati", "nanahetu ca dhammo uppajjati", "«nanahetu dhammo ca» = «nanahetu ca "
         "dhammo» (^7-64-7), a misplaced word read as meant"),
        (r"\bnanoanāsavo\b", "naanāsavo", "slip nanoanāsavo = naanāsavo (^7-64-21), rendered as meant"),
        (r"\bnanaaraṇo\b", "naaraṇo", "slip nanaaraṇo = naaraṇo (^7-64-53), translated as meant (APPROVED §6)"),
    ],
    "INLINE_NOTES": {
        # termbase pañhāvāraṃ, vitthāretabbaṃ; evaṃ «như vậy» (5-01)
        "(Pañhāvārampi evaṃ vitthāretabbaṃ.)": f"({S.VARA['Pañhāvāro']} cũng nên được trình bày chi tiết như vậy.)",
        # termbase sappaccayasadisaṃ «giống như phần về những gì có điều kiện», Saṅkhataṃ «do điều kiện tạo thành»
        "(Saṅkhataṃ sappaccayasadisaṃ.)":
            f"(Phần về những gì {POS['Saṅkhatadukaṃ'].a.vi} giống như phần về những gì {POS['Sappaccayadukaṃ'].a.vi}.)",
        "(Āsavagocchakasadisaṃ.)": f"(Giống như {low(N4.GROUP_TITLES['Āsavagocchakaṃ'])}.)",
        "(Pañca)": "(Có năm)",                          # «(Saṃkhittaṃ. Pañca).» (4-15's «(năm)» «(có năm)»)
        LOK_PALI: LOK_VI,
    },
    "NOTES": {},
})
REUSED = []
NOTES_MD = RAILS_DIR / "notes-rails-5-10.md"
EXTRA = [
    ("The slots (APPROVED §6 «by slot»)", [
        ("Nahetuṃ dhammaṃ paṭicca … (first slot, the pair's second member)", "«hiện tượng không phải là gốc rễ» (3-01); "
         "Noāsavaṃ «không phải là ô nhiễm» (3-03), Nocittaṃ, Noupādā, Nakenaci viññeyyaṃ, Napītisahagataṃ, Nakāmāvacaraṃ "
         "… likewise the finished pair chapters' members"),
        ("… nahetu dhammo uppajjati / nahetussa dhammassa (second slot)", "«hiện tượng không phải loại gốc rễ» (5-04); "
         "noāsavo «không phải loại ô nhiễm» …"),
        ("Nadassanena pahātabbaṃ / Nabhāvanāya pahātabbaṃ dhammaṃ (first slot)", "«không cần dứt bỏ bằng sự thấy chân lý / "
         "sự tu tập» (4-01's member; user decision D6 supersedes APPROVED §6 here)"),
        ("āsavavippayuttañceva no ca āsavañca (^7-64-20)", _AV.vi),
    ]),
    ("Termbase notes (reported)", [
        ("vicāretabbā (^7-64-14, the editor's note)", "no entry; «nên được xem xét»; saṅkhyā «số đếm» (S.VARA "
         "Saṅkhyāvāro «Mục đếm số»)"),
        ("nanaaraṇo (^7-64-53)", "termbase doubly negated; APPROVED §6 / coordinator rules: translated as meant, «không phải "
         "loại không có xung đột»"),
        ("Nahetuṃ, Noāsavaṃ, Nakāmāvacaraṃ, Narūpāvacaraṃ, Naarūpāvacaraṃ, Napītisahagataṃ … in the first slot",
         "termbase «không phải loại …» (its sense covers both); the positive pair members by slot (APPROVED §6, noāsavañca "
         "«không phải là ô nhiễm»)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Āsavañceva āsavasampayuttañca āsavavippayuttañceva no ca āsavañca (^7-64-20)", "«āsavavippayuttañceva» where the "
         "pair has «āsavasampayuttañceva»: translated as written"),
        ("noāsavo ceva naāsavavippayutto ca (^7-64-20)", "«no-» where the line above has «na-»: the same Vietnamese (5-04)"),
        ("naanāsavo … / nanoanāsavo (^7-64-21)", "read as naanāsavo"),
        ("nocitto dhammo uppajjati (^7-64-25)", "«không phải loại tâm» (the negated citta); Nocittaṃ dhammaṃ (first slot) "
         "«không phải là tâm»"),
    ]),
]


def make_engine():
    E = A9.AnulomaPaccaniya("5-10", POSITIVES, NEGATIVES, VOCAB, name=NAME, titles=TITLES, explain=N4.POSITIVES)
    A9.check_titles(E, NAME)
    return E


def notes_md(E):
    return A9.ap_notes(E, NAME, "5-10-anulomapaccaniya-duka", VOCAB, EXTRA, REUSED)


def main():
    E = make_engine()
    E.run(NAME, "adh-5-10", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
