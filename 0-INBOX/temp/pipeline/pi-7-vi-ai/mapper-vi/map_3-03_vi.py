"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 3-03-asavagocchaka (the āsava gocchaka; sets the gocchaka
pattern for 3-04 … 3-08 and the later gocchaka references).

usage: python -I -X utf8 -B map_3-03_vi.py                   (writes 3-03-asavagocchaka.mapped.md, verifies)
       python -I -X utf8 -B map_3-03_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_3-03_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_3-03_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value303(kw, kws, text, pali)
= your table → context303 → gocchaka pair rules (PAIR303 …) → T303 → map_3-02_vi.value302 (→ 3-01 … 1-01 chains).
"""
import importlib.util
import pathlib
import re
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map_common_vi as M  # noqa: E402,F401
from map_common_vi import build_part, verify  # noqa: E402


def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, HERE / fn)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M302 = _load("map_302", "map_3-02_vi.py")
M301 = M302.M301
M101 = M302.M101
pick, lc, present = M.pick, M.lc, M.present

PART = "3-03-asavagocchaka"


# ============================================================================ gocchaka tools (reused by 3-04 … 3-08)
def gocchaka_tables(noun, nv, obj, obj_pred, anti, anti_pred, obj_bare=None):
    """The six pairs of one gocchaka (pi-1 matrix; zeroshot notes-3-03 … 3-08), every case form (map_3-01_vi.a_forms).
    noun: the defilement stem without the final a («āsav», «saññojan», «parāmās»); nv its noun value («ô nhiễm»: the
    predicate «là» of «hiện tượng là ô nhiễm» dropped, as 3-01 hetu «gốc rễ»; kept inside «không phải là …» and inside
    the fused members, as written). obj / anti: the object pair stems («sāsav» / «anāsav», «parāmaṭṭh» /
    «aparāmaṭṭh»); obj_pred / anti_pred their predicate forms as written inside a fused member («là đối tượng của ô
    nhiễm» / «không phải là đối tượng của ô nhiễm»; «bị sự hiểu sai lệch nắm giữ» …); obj_bare the free member («đối
    tượng của ô nhiễm», pi-1 «là» dropped; default obj_pred without a leading «là »).
    Returns (MEMBERS, STEMS, DUKA, GOCCHAKA, MULAKA) for map_3-01_vi.pair_rules / pair_mulaka_value / member_ref_value."""
    obj_bare = obj_bare or (obj_pred[3:] if obj_pred.startswith("là ") else obj_pred)
    anti_bare = anti_pred                                  # «không phải là đối tượng …» keeps «là» (pi-2 negation)
    n = noun
    stems = {
        n: nv, "no" + n: "không phải là " + nv,
        obj: obj_bare, anti: anti_bare,
        n + "asampayutt": "gắn liền với " + nv, n + "avippayutt": "không gắn liền với " + nv,
        n + "asampayuttak": "gắn liền với " + nv, n + "avippayuttak": "không gắn liền với " + nv,
        # fused compounds (a pair name inside a heading / a mūlaka series)
        n + "a" + obj: "vừa là " + nv + " vừa " + obj_pred,
        n + "a" + n + "asampayutt": "vừa là " + nv + " vừa gắn liền với " + nv,
        n + "avippayutta" + obj: "không gắn liền với " + nv + " nhưng " + obj_pred,
        n + "avippayutta" + anti: "không gắn liền với " + nv + " và " + anti_pred,
    }
    members = {}
    for s, v in stems.items():
        members.update(M301.a_forms(s, v))
    duka = {n + "a": "bộ đôi về " + nv,
            obj + "a": "bộ đôi về những gì " + obj_pred,
            n + "asampayutta": "bộ đôi về những gì gắn liền với " + nv,
            n + "a" + obj + "a": "bộ đôi về những gì vừa là " + nv + " vừa " + obj_pred,
            n + "a" + n + "asampayutta": "bộ đôi về những gì vừa là " + nv + " vừa gắn liền với " + nv,
            n + "avippayutta" + obj + "a": "bộ đôi về những gì không gắn liền với " + nv + " nhưng " + obj_pred}
    gocchaka = {n + "a": "nhóm về " + nv}
    # <member>mūlak- series («chuỗi khởi đầu bằng hiện tượng là ô nhiễm»: the series phrase keeps «là», as written)
    mulaka = {n + "a": "là " + nv, "no" + n + "a": "không phải là " + nv,
              obj + "a": obj_pred, anti + "a": anti_pred,
              n + "asampayutta": "gắn liền với " + nv, n + "avippayutta": "không gắn liền với " + nv}
    return members, stems, duka, gocchaka, mulaka


def names_forms(names, compounds=False):
    """The defilements by name (kāmāsavo «ô nhiễm dục lạc» …): {stem: value} -> every a-stem case form."""
    out = {}
    for s, v in names.items():
        out.update(M301.a_forms(s, v, compounds))
    return out


def sadisa_value(kw, text, refs):
    """<ref>sadisaṃ / -sadisā / -sadiso («Āsavagocchakasadisaṃ» «Giống như nhóm về ô nhiễm»; «āsavasadisaṃ» «giống như
    bộ đôi về ô nhiễm»): «giống như <ref value>» where the text has it (refs: {pāli stem: value}); an «đều» before it
    («Cả … đều giống như …») is the frame of the -pi … -pi list, as every earlier -sadisa value («giống như …»)."""
    k = kw[:1].lower() + kw[1:]
    for s, v in sorted(refs.items(), key=lambda x: -len(x[0])):
        for e in ("sadisaṃ", "sadisā", "sadiso", "sadisāni"):
            if k == s + e:
                return pick(text, "giống như " + v)
    return None


# ============================================================================ the āsava gocchaka (pi-1 ^1-M2-14 … 19)
ASAVA = "ô nhiễm"
PAIR303, STEMS303, DUKA303, GOCCHAKA303, MULAKA303 = gocchaka_tables(
    "āsav", ASAVA, "sāsav", "là đối tượng của ô nhiễm", "anāsav", "không phải là đối tượng của ô nhiễm")
NAMES303 = {"kāmāsav": "ô nhiễm dục lạc", "bhavāsav": "ô nhiễm hiện hữu", "diṭṭhāsav": "ô nhiễm quan điểm",
            "avijjāsav": "ô nhiễm vô minh"}
PAIR303.update(names_forms(NAMES303))
# references to the gocchaka / the first pair («giống như nhóm về ô nhiễm», «giống như bộ đôi về ô nhiễm»)
SADISA303 = {"āsavagocchaka": "nhóm về " + ASAVA, "āsava": "bộ đôi về " + ASAVA, "āsavaduka": "bộ đôi về " + ASAVA,
             # pair references of the later gocchaka notes (3-04: «Giống như bộ đôi về thế gian …», «… bộ đôi thứ nhất»)
             "lokiyaduka": "bộ đôi về thế gian", "paṭhamaduka": "bộ đôi thứ nhất"}

# domanassasahagata «có nỗi buồn đi kèm» (pi-1 ^1-413; zeroshot notes-3-03), every case form, as the chain's
# vicikicchā- / uddhaccasahagata-
T303 = dict(M301.a_forms("domanassasahagat", "có nỗi buồn đi kèm"))
T303.update({
    "ekekampi": "từng cái một",                  # «(từng cái một cũng nên làm thành vòng xoay)»: -pi «cũng» = frame
    "garukārammaṇā": "đối tượng được trân trọng",  # «nên được làm thành các đối tượng được trân trọng» («các» frame)
    "dassetabbaṃ": "nên được chỉ ra",            # as 3-02 dassetabbāni
    "assādanā": "sự thỏa thích",                 # «(Ở đây không có sự thỏa thích)»
    "samuddiṭṭhaṃ": "được nêu ra",
})

OVERRIDES = {}

ALLOWED = {}

_CEVA_NEG = re.compile(r"(?<!\S)ceva\s+n[ao]\s+ca(?!\S)")
_CEVA = re.compile(r"(?<!\S)ceva(?!\S)")


def ceva_value(kw, text, pali):
    """A free-standing ceva keyword («āsavo ceva sāsavo ca» «vừa là ô nhiễm vừa là …»): «vừa» (the pi-6 chain's value)
    where its first occurrence in the Pāli is «A ceva B ca»; where the first one is «A ceva no ca B» («là đối tượng của
    ô nhiễm nhưng không phải là ô nhiễm») the text has no word for it (no direct equivalent; «nhưng» = no ca, first-
    rendering rule)."""
    if kw != "ceva" or not pali:
        return None
    m = _CEVA.search(pali)
    if m is None:
        return None
    if _CEVA_NEG.match(pali, m.start()):
        return M.NDE
    return pick(text, "vừa") or M.NDE


def note_rules(kw, text, pali):
    """Note words of the gocchaka chapters (see notes-map-3-03.md)."""
    k = kw[:1].lower() + kw[1:]
    if k == "jānitvā":                           # «sau khi đã hiểu rõ» (3-03) / «sau khi đã biết rõ» (3-02)
        return pick(text, "sau khi đã hiểu rõ", "sau khi đã biết rõ")
    if k == "lokuttaraṃ":                        # «phần vượt thế gian không nên được làm» (nominaliser kept, as
        return pick(text, "phần vượt thế gian")  # 2-01 suddhikaṃ «phần đơn thuần»); else the 3-02 member
    if k == "arūpaṃ":                            # «phần phi vật chất nên được làm trước» (3-05 note); else the member
        return pick(text, "phần phi vật chất")
    return ceva_value(kw, text, pali)


def dukepi_value(kw, text, dukas):
    """<name>dukepi («(Āsavadukepi anantaraṃ …)» «(Trong bộ đôi về ô nhiễm, … cũng …)»): the heading value («trong» /
    «cũng» = frame)."""
    if kw.endswith("dukepi"):
        return M301.duka_value(kw[:-2], text, dukas)
    return None


def gocchaka_rules(kw, text, pali, members, stems, dukas, gocchakas, mulakas, sadisa):
    """The gocchaka rule chain a later gocchaka chapter calls with its own tables: note words (jānitvā, lokuttaraṃ,
    ceva) → <ref>sadisa → <name>dukepi → member locative reference → pair rules (member → heading → gocchaka →
    mūlaka)."""
    for v in (note_rules(kw, text, pali), sadisa_value(kw, text, sadisa), dukepi_value(kw, text, dukas),
              M302.member_ref_value(kw, text, stems)):
        if v is not None:
            return v
    return M301.pair_rules(kw, text, pali, members, dukas, gocchakas, mulakas, ambiguous=())


def value303(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → gocchaka rules (3-03 tables) → T303 → map_3-02_vi.value302."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = gocchaka_rules(kw, text, pali, PAIR303, STEMS303, DUKA303, GOCCHAKA303, MULAKA303, SADISA303)
    if v is not None:
        return v
    t = dict(T303)
    if table:
        t.update(table)
    return M302.value302(kw, kws, text, pali, t)


VALUE = value303


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


if __name__ == "__main__":
    if M301.main(sys.argv[1:], PART, resolver()):
        build()
