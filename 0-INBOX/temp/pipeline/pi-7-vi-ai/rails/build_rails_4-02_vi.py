"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 4-02-dukatika-hetuduka, the DUKATIKA SETTER (pair member x triplet
member, 4-02 … 4-14).

Every later dukatika chapter (4-03 … 4-14) imports this file (importlib: the name contains "-") and supplies only its
pair:

    D = importlib … build_rails_4-02_vi.py
    E = D.Dukatika("4-03", "Sahetuka", [D.side_a("sahetuka", "sahetuk", P.SAHETUKA.vi),
                                        D.side_a("ahetuka", "ahetuk", P.AHETUKA.vi)], vocab)
    E.run("4-03-dukatika-sahetukaduka.md", "adh-4-03", notes_path, notes_fn, reused)

The engine is 3-01's Pair (build_rails_3-01_vi, read-only), itself 1-02's Triplet running every body frame of 1-01 in
a private instance. This file plugs COMBINED categories into the same slots:

  * TRIPLETS / TripletDef / TMember   the 22 triplets of the matrix, each member with its Pāli surface (a-stem, i-stem
                                      or indeclinable «bahiddhā») and its Vietnamese read from the finished triplet
                                      builder (1-01 … 2-17, importlib, read-only), so the member is byte-identical
  * PairSide / side_u / side_a        the pair member as it stands before the triplet word (hetuṃ / hetu / hetussa …);
                                      its Vietnamese is the finished pair chapter's (3-01 …)
  * combined_vi(pair_vi, triplet_vi)  THE JOIN, set once: «<pair member>, <triplet member>», the Pāli order, the two
                                      predicates joined by «, » as 1-01 / 1-02 join a pair member and a triplet member
                                      after one noun («một khối không có gốc rễ, không xác định về mặt đạo đức …»,
                                      «một khối không có gốc rễ, gắn liền với cảm giác dễ chịu»)
  * combined_member(side, tdef, tm)   one combined category (3-01's PM, a rewritten member): «hetuṃ kusalaṃ dhammaṃ»
                                      = «hiện tượng là gốc rễ, thiện»; «Hetuṃ kusalañca nahetuṃ kusalañca dhammaṃ» =
                                      «hiện tượng là gốc rễ, thiện và hiện tượng không phải là gốc rễ, thiện» (1-02's cats)
  * combined_heading / pada_vi / closing
                                      «1-1 Hetuduka-kusalattikaṃ» = «1-1 Bộ đôi về gốc rễ với bộ ba về thiện» (termbase
                                      Hetuduka, Kusalattika: heading fragments, joined with «với» as dukatikapaṭṭhānaṃ);
                                      «Kusalapadaṃ» = «Thuật ngữ thiện» (termbase); «Hetudukakusalattikaṃ niṭṭhitaṃ.» =
                                      «Bộ đôi về gốc rễ với bộ ba về thiện đã hoàn tất.»
  * DUKATIKA_NOTES / dukatika_vocab   the notes every dukatika chapter shares
  * Dukatika(tag, pair_pali, sides, vocab)
                                      the engine (a Pair subclass); dukatika_notes(E, …) writes notes-rails-<N>.md
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_4-02_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_4-02_vi.py --show a b (debug: non-empty source lines a … b)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
TERMBASE = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese"
                        r"\pi-7-pali-vietnamese-termbase-plain.md")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

PE = S.PE
cap, low = S.cap, S.low


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


P = _load("build_rails_3-01_vi.py", "build_rails_3_01_vi__d")      # pair-family setter (read-only)
TR = P.TR                                                          # 1-02, triplet-slot setter (read-only)
G7 = P.G7                                                          # 2-07, shared runs and notes (read-only)
ENDS = ("aṃ", "añca", "o", "assa")                                 # the slot endings of a combined category


# =================================================================================================================
# The triplet members (Vietnamese from the finished triplet builders)
# =================================================================================================================
_VI_CACHE = {}


def triplet_vi(chapter):
    """{Pāli stem: Vietnamese} of the members of a finished triplet chapter (its builder, importlib, read-only)."""
    if chapter in _VI_CACHE:
        return _VI_CACHE[chapter]
    if chapter == "1-01":
        out = dict(TR.T1.CATW)
    else:
        mod = _load(f"build_rails_{chapter}_vi.py", f"build_rails_{chapter.replace('-', '_')}_vi__d")
        out = {}
        for v in list(vars(mod).values()):
            for x in (v if isinstance(v, (list, tuple)) else [v]):
                if all(hasattr(x, a) for a in ("key", "pali", "vi")) and isinstance(getattr(x, "vi"), str):
                    out.setdefault(x.pali, x.vi)
    _VI_CACHE[chapter] = out
    return out


class TMember:
    """A triplet member: kind «a» (a-stem: kusalaṃ, kusalo, kusalassa), «i» (i-stem: ācayagāmiṃ, ācayagāmī /
    maggādhipati, ācayagāmissa) or «ind» (indeclinable: bahiddhā); stem = the Pāli surface stem (with its spaces);
    src = the member's stem in its finished builder; pada = its «…padaṃ» heading (generated when None)."""

    def __init__(self, key, kind, stem, src=None, pada=None):
        self.key, self.kind, self.stem, self.src = key, kind, stem, src or stem
        self.vi = None
        self.pada = pada or cap(stem.replace(" ", "")) + {"a": "a", "i": "i", "ind": ""}[kind] + "padaṃ"

    def forms(self, e):
        s = self.stem
        if self.kind == "a":
            return [s + e]
        if self.kind == "i":
            return {"aṃ": [s + "iṃ"], "añca": [s + "iñca"], "o": [s + "ī", s + "i"], "assa": [s + "issa"]}[e]
        return [s + " ca"] if e == "añca" else [s]

    def citation(self):
        return self.forms("o")[0]


class TripletDef:
    """One triplet of the matrix: key, the Pāli word in a combined heading («kusalattikaṃ»), its finished chapter,
    its members, and its Vietnamese title (termbase «bộ ba về …»)."""

    def __init__(self, key, pali, chapter, vi_title, members):
        self.key, self.pali, self.chapter, self.vi_title, self.members = key, pali, chapter, vi_title, members
        src = triplet_vi(chapter)
        for tm in members:
            assert tm.src in src, f"member {tm.src!r} not in {chapter}'s builder"
            tm.vi = src[tm.src]


def _a(key, stem, src=None, pada=None):
    return TMember(key, "a", stem, src, pada)


def _i(key, stem, src=None):
    return TMember(key, "i", stem, src)


TRIPLETS = [   # termbase «Xttikaṃ» / «Xttika» heading titles; members as the finished chapters have them
    TripletDef("kusala", "kusalattikaṃ", "1-01", "bộ ba về thiện",
               [_a("kusala", "kusal"), _a("akusala", "akusal"), _a("abyakata", "abyākat")]),
    TripletDef("vedana", "vedanāttikaṃ", "1-02", "bộ ba về cảm giác",
               [_a("sukha", "sukhāya vedanāya sampayutt"), _a("dukkha", "dukkhāya vedanāya sampayutt"),
                _a("adukkhamasukha", "adukkhamasukhāya vedanāya sampayutt")]),
    TripletDef("vipaka", "vipākattikaṃ", "1-03", "bộ ba về quả của nghiệp",
               [_a("vipaka", "vipāk"), _a("vipakadhamma", "vipākadhammadhamm", pada="Vipākadhammapadaṃ"),
                _a("neva", "nevavipākanavipākadhammadhamm", pada="Nevavipākanavipākadhammapadaṃ")]),
    TripletDef("upadinna", "upādinnattikaṃ", "1-04", "bộ ba về những gì do nghiệp tạo ra",
               [_a("upadinna", "upādinnupādāniy"), _a("anupadinna", "anupādinnupādāniy"),
                _a("anupadinnaanupadaniya", "anupādinnaanupādāniy")]),
    TripletDef("sankilittha", "saṃkiliṭṭhattikaṃ", "1-05", "bộ ba về những gì bị phiền não làm vẩn đục",
               [_a("sankilittha", "saṃkiliṭṭhasaṃkilesik"), _a("asankilittha", "asaṃkiliṭṭhasaṃkilesik"),
                _a("asankilitthaasankilesika", "asaṃkiliṭṭhaasaṃkilesik")]),
    TripletDef("vitakka", "vitakkattikaṃ", "2-01", "bộ ba về sự hướng tâm",
               [_a("savitakka", "savitakkasavicār"), _a("vicaramatta", "avitakkavicāramatt"),
                _a("avitakka", "avitakkaavicār")]),
    TripletDef("piti", "pītittikaṃ", "2-02", "bộ ba về sự hân hoan",
               [_a("piti", "pītisahagat"), _a("sukha", "sukhasahagat"), _a("upekkha", "upekkhāsahagat")]),
    TripletDef("dassana", "dassanenapahātabbattikaṃ", "2-03", "bộ ba về những gì cần dứt bỏ bằng sự thấy chân lý",
               [_a("dassana", "dassanena pahātabb"), _a("bhavana", "bhāvanāya pahātabb"),
                _a("neva", "nevadassanena nabhāvanāya pahātabb")]),
    TripletDef("dassanahetuka", "dassanenapahātabbahetukattikaṃ", "2-04",
               "bộ ba về những gì có gốc rễ cần dứt bỏ bằng sự thấy chân lý",
               [_a("dassana", "dassanena pahātabbahetuk"), _a("bhavana", "bhāvanāya pahātabbahetuk"),
                _a("neva", "nevadassanena nabhāvanāya pahātabbahetuk")]),
    TripletDef("acaya", "ācayagāmittikaṃ", "2-05", "bộ ba về những gì dẫn đến sự tích lũy",
               [_i("acaya", "ācayagām"), _i("apacaya", "apacayagām"), _i("neva", "nevācayagāmināpacayagām")]),
    TripletDef("sekkha", "sekkhattikaṃ", "2-06", "bộ ba về những gì thuộc về người còn đang tu học",
               [_a("sekkha", "sekkh"), _a("asekkha", "asekkh"), _a("neva", "nevasekkhanāsekkh")]),
    TripletDef("paritta", "parittattikaṃ", "2-07", "bộ ba về những gì hạn hẹp",
               [_a("paritta", "paritt"), _a("mahaggata", "mahaggat"), _a("appamana", "appamāṇ")]),
    TripletDef("parittarammana", "parittārammaṇattikaṃ", "2-08", "bộ ba về những gì có đối tượng hạn hẹp",
               [_a("paritta", "parittārammaṇ"), _a("mahaggata", "mahaggatārammaṇ"),
                _a("appamana", "appamāṇārammaṇ")]),
    TripletDef("hina", "hīnattikaṃ", "2-09", "bộ ba về những gì thấp kém",
               [_a("hina", "hīn"), _a("majjhima", "majjhim"), _a("panita", "paṇīt")]),
    TripletDef("micchatta", "micchattaniyatattikaṃ", "2-10", "bộ ba về những gì cố định theo hướng sai lầm",
               [_a("micchatta", "micchattaniyat"), _a("sammatta", "sammattaniyat"), _a("aniyata", "aniyat")]),
    TripletDef("maggarammana", "maggārammaṇattikaṃ", "2-11", "bộ ba về những gì lấy con đường làm đối tượng",
               [_a("maggarammana", "maggārammaṇ"), _a("maggahetuka", "maggahetuk"),
                _i("maggadhipati", "maggādhipat", "maggādhipatik")]),
    TripletDef("uppanna", "uppannattikaṃ", "2-12", "bộ ba về những gì đã sinh khởi",
               [_a("uppanna", "uppann"), _a("anuppanna", "anuppann"), _i("uppadi", "uppād", "uppādik")]),
    TripletDef("atita", "atītattikaṃ", "2-13", "bộ ba về những gì thuộc quá khứ",
               [_a("atita", "atīt"), _a("anagata", "anāgat"), _a("paccuppanna", "paccuppann")]),
    TripletDef("atitarammana", "atītārammaṇattikaṃ", "2-14", "bộ ba về những gì có đối tượng thuộc quá khứ",
               [_a("atita", "atītārammaṇ"), _a("anagata", "anāgatārammaṇ"), _a("paccuppanna", "paccuppannārammaṇ")]),
    TripletDef("ajjhatta", "ajjhattattikaṃ", "2-15", "bộ ba về những gì ở nơi bản thân",
               [_a("ajjhatta", "ajjhatt"), TMember("bahiddha", "ind", "bahiddhā", "bahiddh")]),
    TripletDef("ajjhattarammana", "ajjhattārammaṇattikaṃ", "2-16", "bộ ba về những gì có đối tượng ở nơi bản thân",
               [_a("ajjhatta", "ajjhattārammaṇ"), _a("bahiddha", "bahiddhārammaṇ")]),
    TripletDef("sanidassana", "sanidassanasappaṭighattikaṃ", "2-17",
               "bộ ba về những gì thấy được và có tính va chạm",
               [_a("san", "sanidassanasappaṭigh"), _a("ans", "anidassanasappaṭigh"), _a("ana", "anidassanaappaṭigh")]),
]


# =================================================================================================================
# The pair side and THE JOIN
# =================================================================================================================
class PairSide:
    """The pair member as it stands before the triplet word: forms = {slot ending: Pāli word} (the «ca» of a slot
    list follows the triplet word, so «añca» takes the accusative of the pair word); vi = the pair chapter's."""

    def __init__(self, key, vi, forms):
        self.key, self.vi, self.forms = key, vi, forms


def side_u(pm):
    """A u-stem pair member of 3-01 (hetu / nahetu): its own Pāli forms and Vietnamese."""
    f = pm.pforms
    return PairSide(pm.key, pm.vi, {"aṃ": f["aṃ"][0], "añca": f["aṃ"][0], "o": f["o"][0], "assa": f["assa"][0]})


def side_a(key, stem, vi):
    """An a-stem pair member (sahetuk-, hetusampayutt- …)."""
    return PairSide(key, vi, {"aṃ": stem + "aṃ", "añca": stem + "aṃ", "o": stem + "o", "assa": stem + "assa"})


def combined_vi(pair_vi, triplet_vi):
    """THE DUKATIKA JOIN: the pair member, then the triplet member, joined by «, » (Pāli order; 1-01 / 1-02 join a
    pair member and a triplet member after one noun this way): «là gốc rễ, thiện», «không phải là gốc rễ, gắn liền
    với cảm giác dễ chịu»."""
    return f"{pair_vi}, {triplet_vi}"


def combined_member(side, tdef, tm):
    """One combined category as 3-01's rewritten member (PM): every surface «<pair word> <triplet word>»."""
    key = f"{side.key}_{tdef.key}_{tm.key}"
    forms = {e: [f"{side.forms[e]} {f}" for f in tm.forms(e)] for e in ENDS}
    mb = P.PM(key, "x" + key, combined_vi(side.vi, tm.vi), forms)
    mb.side, mb.tdef, mb.tm = side, tdef, tm
    return mb


def pair_fragment(topic):
    """«bộ đôi về <topic>» (termbase Hetuduka … heading fragments)."""
    return low(P.pair_title(topic))


# a first title that ends with a verb phrase (a plain «với» would read as that verb's complement; review r9): the final
# verb of the pair and triplet titles («… nắm giữ», «… làm vẩn đục», «… nhận biết», «vận hành theo tâm», «sinh khởi» …)
VERB_END = re.compile(r"(?:nắm giữ|làm vẩn đục|nhận biết|vận hành theo tâm|sinh khởi|sinh ra|tạo ra|tạo thành)$")


def title_join(first, second):
    """The two members of a combined heading: «<first> với <second>»; «<first> cùng với <second>» when the first
    already has the word «với» («Bộ đôi về những gì hòa lẫn với tâm cùng với bộ ba về thiện») or ends with a verb
    phrase (VERB_END: «Bộ đôi về những gì bị sự hiểu sai lệch nắm giữ cùng với bộ ba về thiện»); a first title with a
    colon (termbase «sáu nhóm: nhóm về xiềng xích và các mục khác»): «<first>, cùng với <second>»."""
    if ":" in first:
        return f"{first}, cùng với {second}"
    joiner = "cùng với" if "với" in first.split() or VERB_END.search(first) else "với"
    return f"{first} {joiner} {second}"


def combined_heading(pair_frag, tdef):
    """«Bộ đôi về X với bộ ba về Y» (termbase dukatikapaṭṭhānaṃ «theo bộ đôi với bộ ba»; title_join)."""
    return title_join(cap(pair_frag), tdef.vi_title)


def pada_vi(tm):
    """«Xpadaṃ» = «Thuật ngữ <member>» (termbase Kusalapadaṃ «thuật ngữ thiện» …)."""
    return f"Thuật ngữ {tm.vi}"


# =================================================================================================================
# Notes every dukatika chapter meets
# =================================================================================================================
_V = S.VARA
_FIVE = (f"{_V['Sahajātavāro']}, {low(_V['Paccayavāro'])}, {low(_V['Nissayavāro'])}, {low(_V['Saṃsaṭṭhavāro'])} "
         f"và {low(_V['Sampayuttavāro'])}")
_SIX = (f"{low(_V['Paṭiccavāro'])}, {low(_V['Sahajātavāro'])}, {low(_V['Paccayavāro'])}, {low(_V['Nissayavāro'])}, "
        f"{low(_V['Saṃsaṭṭhavāro'])}, {low(_V['Sampayuttavāro'])}")
_PAT = low(_V["Paṭiccavāro"])
_KT = ("Cũng như chiều thuận, chiều nghịch, chiều thuận rồi nghịch và chiều nghịch rồi thuận của mục hỏi đáp đã "
       "được đếm trong bộ ba về thiện, nên đếm như vậy.")
_KT_P = ("Yathā kusalattike pañhāvārassa anulomampi paccanīyampi anulomapaccanīyampi paccanīyānulomampi gaṇitaṃ, "
         "evaṃ gaṇetabbaṃ.")
_IMAMHI = "Trong bộ đôi với bộ ba này, " + _SIX + ", {x} đều không có."      # (termbase Imamhi «này»)
_c = S.cname
DUKATIKA_NOTES = {
    "(Sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi sampayuttavārampi paṭiccavārasadisā "
    "vitthāretabbā.)": f"({_FIVE} cũng nên được trình bày chi tiết giống như {_PAT}.)",
    "(Sahajātavāropi paccayavāropi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi paṭiccavārasadisā "
    "vitthāretabbā.)": f"({_FIVE} cũng nên được trình bày chi tiết giống như {_PAT}.)",
    f"({_KT_P})": f"({_KT})",
    "(anulomaṃ)": "(chiều thuận)", "(Anulomaṃ)": "(Chiều thuận)", "(paccanīyaṃ)": "(chiều nghịch)",
    "(saṃkhittaṃ, anulomaṃ)": "(đã được tóm lược, chiều thuận)",
    "(saṃkhittaṃ, paccanīyaṃ)": "(đã được tóm lược, chiều nghịch)",
    "(saṃkhittaṃ, anulomapaccanīyaṃ)": "(đã được tóm lược, chiều thuận rồi nghịch)",
    "(saṃkhittaṃ, paccanīyānulomaṃ)": "(đã được tóm lược, chiều nghịch rồi thuận)",
    "(ārammaṇādhipatiyeva)": f"(chỉ có {TR.T1.SUBKIND['ārammaṇādhipati']})",
    "(sahajātādhipatiyeva labbhati, ārammaṇādhipati natthi)":
        f"(chỉ có thể có {TR.T1.SUBKIND['sahajātādhipati']}, không có {TR.T1.SUBKIND['ārammaṇādhipati']})",
    "(sabbe paccayā kātabbā)": "(tất cả các điều kiện nên được làm)",                # termbase paccayā, kātabbā
}
SLIPS = [
    (r"\bnaṇitaṃ\b", "gaṇitaṃ", "slip naṇitaṃ = gaṇitaṃ (14 notes «Yathā kusalattike …»)"),
    (r"(?<=paccanīyānulomampi gaṇitaṃ) evaṃ", ", evaṃ", "missing comma before «evaṃ gaṇetabbaṃ» (^7-36-354), "
     "rendered as meant"),
    (r"\(saṃkhittaṃ, anuloma paccanīyaṃ\)", "(saṃkhittaṃ, anulomapaccanīyaṃ)",
     "anuloma paccanīyaṃ written apart (^7-36-11) = anulomapaccanīyaṃ"),
    (r"\bkamma nava\b", "kamme nava", "slip kamma nava = kamme nava (^7-36-390)"),
    (r"\bavigata nava\b", "avigate nava", "slip avigata nava = avigate nava (^7-36-534)"),
    (r"vippayutte nava atthiyā", "vippayutte nava, atthiyā", "missing comma in a count line (^7-36-109)"),
    (r"\bnahetu asakkho dhammo", "nahetu asekkho dhammo", "slip asakkho = asekkho (^7-36-338)"),
]


def dukatika_vocab():
    return {"SLIPS": list(SLIPS), "INLINE_NOTES": dict(DUKATIKA_NOTES), "NOTES": {}}


# =================================================================================================================
# The engine
# =================================================================================================================
class Dukatika(P.Pair):
    """Combined categories (pair side x triplet member) in 3-01's / 1-02's slots. pair_pali: the pair word in the
    headings («Hetu»: «Hetuduka-kusalattikaṃ», «Hetudukakusalattikaṃ niṭṭhitaṃ.»); topic: its «bộ đôi về <topic>»;
    sides: [PairSide, PairSide]; triplets: TripletDef list (default: all 22)."""

    def __init__(self, tag, pair_pali, topic, sides, vocab, triplets=TRIPLETS, name=None):
        self.sides, self.triplets, self.pair_pali, self.topic = sides, triplets, pair_pali, topic
        self.pair_frag = pair_fragment(topic)
        cms = [combined_member(sd, td, tm) for td in triplets for tm in td.members for sd in sides]
        titles = {"Paṭiccavārādi": cap(TB_PATICCADI), "1-6. Paṭiccavārādi": f"1-6. {cap(TB_PATICCADI)}"}
        closings = {}
        for td in triplets:
            hv = combined_heading(self.pair_frag, td)
            titles[f"{pair_pali}duka-{td.pali}"] = hv
            closings[f"{pair_pali}duka{td.pali} niṭṭhitaṃ."] = f"{hv} đã hoàn tất."
            for tm in td.members:
                titles[tm.pada] = pada_vi(tm)
        if name:                                     # numbered combined headings («1-1 …», «1-2. …») as the file has
            for ln in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines():
                if ln.startswith("#"):
                    t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1]
                    m = re.fullmatch(r"(\d+-\d+\.? )(\w+duka-\w+)", t)
                    if m and m.group(2) in titles:
                        titles[t] = m.group(1) + titles[m.group(2)]
        base = G7.merge(dukatika_vocab(), vocab)
        super().__init__(tag, [], base, extra_members=cms, titles=titles, closings=closings)
        self.combined = cms
        self._dukatika_install()

    CNT_OLD = r"(?:ekaṃ|ekā|dve|tīṇi|tisso|cattāri|pañca|cha|satta|aṭṭha|nava|dasa))(?=[\s.]|$)"

    def _dukatika_install(self):
        T = self.T
        # a count cut before the next condition inside a vāra chain («… napurejātapaccayā… nava… napacchājātapaccayā…
        # nava…»): 1-02's count token also before «…» («… có chín…»)
        pat = T.HEAD_TOK.pattern
        assert self.CNT_OLD in pat, "1-02 HEAD_TOK count token changed"
        T.HEAD_TOK = re.compile(pat.replace(self.CNT_OLD, self.CNT_OLD.replace(r"[\s.]", r"[\s.…]")), re.X)
        T.H_EXTRA.update({
            "Dhammānulome dukatikapaṭṭhānaṃ":
                f"{S.PATTHANA_TITLES['Dukatikapaṭṭhānaṃ']} trong {low(S.MODES['Dhammānulome'])}",   # (= 3-01)
            "Paccayacatukkaṃ": "Bộ bốn về điều kiện",                                  # coordinator / 1-02
        })
        # the narrative cut of 2-12 («uppannaṃ utuṃ upanissāya …»): a triplet member before a narrative noun, as the
        # triplet chapter has it (1-02's member + ACC_OBJ combination)
        for td in self.triplets:
            for tm in td.members:
                for k, v in list(TR.T1.ACC_OBJ.items()):
                    if " " not in k and tm.kind == "a":
                        T.ACC_OBJ.setdefault(f"{tm.stem}aṃ {k}", f"{v} {tm.vi}")

    PANHA_OFF = P.Pair.PANHA_OFF + ("Paṭiccavārādi", "1-6. Paṭiccavārādi")

    def check_extra(self, segs):
        super().check_extra(segs)
        probs = []
        stems = sorted({tm.stem.split()[0] for td in self.triplets for tm in td.members}, key=len, reverse=True)
        left = re.compile(r"\b(?:" + "|".join(re.escape(s) for s in stems) + r")\w*", re.I)
        for k, ln in enumerate((x for s in segs for x in s), 1):
            body = re.sub(r" ?\[[^\]]*\]", "", re.sub(r"\^\S+$", "", ln))
            if left.search(body) or re.search(r"\b(?:padaṃ|duka|ttikaṃ|niṭṭhitaṃ)\b", body):
                probs.append(f"line {k}: Pāli word left: {body[:90]!r}")
        assert not probs, "\n".join(probs[:40])


TB_PATICCADI = "mục về sự tùy thuộc và các mục khác"            # termbase Paṭiccavārādi


def check_titles(E):
    """The triplet titles and the «…padaṃ» headings against the locked termbase (where it has the entry)."""
    tb = TERMBASE.read_text(encoding="utf-8")
    for td in E.triplets:
        assert f": {td.vi_title}}}" in tb, f"triplet title {td.vi_title!r} not in the termbase"
        for tm in td.members:
            m = re.search(rf"^{re.escape(tm.pada)}: \{{[^}}]*\(heading\): ([^}}]*)\}}", tb, re.M)
            if m:
                assert low(m.group(1)) == low(pada_vi(tm)), f"pada {tm.pada}: termbase {m.group(1)!r}"
    assert f": {E.pair_frag}}}" in tb, f"pair fragment {E.pair_frag!r} not in the termbase"


# =================================================================================================================
# notes-rails-<N>.md for a dukatika chapter
# =================================================================================================================
def dukatika_notes(E, name, title, vocab, extra=(), reused=(), setter=False):
    T = E.T
    out = [f"# pi-7 rails {title}: " + ("the dukatika slots (setter for 4-02 … 4-14)" if setter else
                                         "dukatika members and new strings"), "",
           f"Generated by build_rails_{name[:4]}_vi.py (do not edit by hand). Format: Pāli = tiếng Việt. Every frame is "
           "1-01's, every slot 1-02's (Triplet), the pair machinery 3-01's (Pair); " +
           ("this file sets the combined categories (pair member x triplet member)." if setter else
            "this file lists the chapter's pair and own strings.")]
    if setter:
        out += ["", "Later dukatika chapters: `D = importlib (spec_from_file_location) of rails\\build_rails_4-02_vi.py`; "
                "`E = D.Dukatika(tag, pair_pali, topic, [side_a, side_b], vocab, name=NAME)` (pair_pali «Sahetuka» "
                "for «Sahetukaduka-kusalattikaṃ»; topic as 3-01's PairDef, «những gì có gốc rễ»); sides: "
                "`D.side_u(P.HETU)` (a 3-01 u-member) or `D.side_a(key, stem, vi)` (an a-stem pair word, vi = the "
                "finished pair chapter's member), or `D.PairSide(key, vi, {ending: Pāli word})`; "
                "`E.run(NAME, 'adh-<N>', notes_path, lambda e: D.dukatika_notes(e, NAME, title, vocab, extra, "
                "reused), reused)`; `D.check_titles(E)` before the run. Exposed: TRIPLETS (TripletDef, TMember), "
                "PairSide, side_u, side_a, combined_vi (THE JOIN), combined_member, pair_fragment, combined_heading, "
                "pada_vi, DUKATIKA_NOTES, SLIPS, dukatika_vocab, Dukatika, check_titles, dukatika_notes."]

    def row(p, v):
        out.append(f"{p} = {v}")

    def h(t):
        out.extend(["", f"## {t}", ""])

    sa, sb = E.sides
    td0 = E.triplets[0]
    tm0 = td0.members[0]
    if setter:
        h("The dukatika pattern (THE JOIN, combined_vi)")
        row("combined category «<pair word> <triplet word> dhammaṃ / dhammo / dhammassa»",
            "«hiện tượng <pair member>, <triplet member>» (Pāli order, «, » between the two predicates, as 1-01 / "
            "1-02 join a pair member and a triplet member after one noun: «một khối không có gốc rễ, không xác định "
            "về mặt đạo đức thuộc quả của nghiệp», «một khối không có gốc rễ, gắn liền với cảm giác dễ chịu»)")
        row("the members", "byte-identical to the finished chapters: the pair member from 3-01 (P.HETU / P.NAHETU …), "
            "the triplet member read from the triplet builder (1-01 CATW, 1-02 … 2-17 Member.vi)")
        row("Xduka-Yttikaṃ (combined heading)", "«Bộ đôi về <pair topic> với bộ ba về <triplet topic>» (termbase "
            "heading fragments; «với» as dukatikapaṭṭhānaṃ «theo bộ đôi với bộ ba»; «cùng với» when the first title "
            "already has «với» or ends with a verb phrase, title_join)")
        row("XdukaYttikaṃ niṭṭhitaṃ.", "«Bộ đôi về … với bộ ba về … đã hoàn tất.»")
        row("Ypadaṃ (a triplet member's part)", "«Thuật ngữ <triplet member>» (termbase Kusalapadaṃ …)")
        row("1-6. Paṭiccavārādi", E.titles["1-6. Paṭiccavārādi"])
    h("Combined categories (every member of the chapter)")
    for td in E.triplets:
        row(f"{E.pair_pali}duka-{td.pali} (heading)", combined_heading(E.pair_frag, td))
        for tm in td.members:
            row(f"{tm.pada} (heading)", pada_vi(tm))
            for sd in E.sides:
                cit = tm.citation() + ("" if tm.citation().endswith("dhammo") else " dhammo")   # (vipākadhammadhammo)
                row(f"{sd.forms['o']} {cit}", cap(E.cats([f"{sd.key}_{td.key}_{tm.key}"])))
    h("The vāra frames with a combined category (examples)")
    ka, kb = f"{sa.key}_{td0.key}_{tm0.key}", f"{sb.key}_{td0.key}_{tm0.key}"
    ta, tb = "x" + ka, "x" + kb
    pa = f"{sa.forms['aṃ']} {tm0.forms('aṃ')[0]}"
    pb = f"{sb.forms['o']} {tm0.forms('o')[0]}"
    for verb in T.VARA_LEAD:
        p = f"{cap(ta)}aṃ dhammaṃ {verb} {tb}o dhammo uppajjati hetupaccayā"
        row(f"{cap(pa)} dhammaṃ {verb} {pb} dhammo uppajjati hetupaccayā", E.flow(p))
    p = f"{cap(ta)}aṃ dhammaṃ paṭicca {ta}o ca {tb}o ca dhammā uppajjanti hetupaccayā"
    row(f"{cap(pa)} dhammaṃ paṭicca {sa.forms['o']} {tm0.forms('o')[0]} ca {pb} ca dhammā uppajjanti hetupaccayā",
        E.flow(p))
    p = f"{cap(ta)}añca {tb}añca dhammaṃ paṭicca {ta}o dhammo uppajjati hetupaccayā"
    row(f"{cap(sa.forms['añca'])} {tm0.forms('añca')[0]} {sb.forms['añca']} {tm0.forms('añca')[0]} dhammaṃ paṭicca "
        f"{sa.forms['o']} {tm0.forms('o')[0]} dhammo uppajjati hetupaccayā", E.flow(p))
    row(f"{cap(sa.forms['o'])} {tm0.forms('o')[0]} dhammo {sb.forms['assa']} {tm0.forms('assa')[0]} dhammassa "
        "hetupaccayena paccayo.",
        T.tr_panha_line_sentence(f"{cap(ta)}o dhammo {tb}assa dhammassa hetupaccayena paccayo."))
    row(f"{cap(sa.forms['o'])} {tm0.forms('o')[0]} ca {pb} ca dhammā {sa.forms['assa']} {tm0.forms('assa')[0]} ca "
        f"{sb.forms['assa']} {tm0.forms('assa')[0]} ca dhammassa hetupaccayena paccayo.",
        T.tr_panha_line_sentence(f"{cap(ta)}o ca {tb}o ca dhammā {ta}assa ca {tb}assa ca dhammassa hetupaccayena "
                                 "paccayo."))
    if setter:
        h("Shared notes (DUKATIKA_NOTES)")
        for k, v in DUKATIKA_NOTES.items():
            row(k, v)
    labels = {"NOTES": "note", "INLINE_NOTES": "note", "ACC_OBJ": "narrative object", "HEADINGS": "heading",
              "EXACT": "sentence", "CLAUSES": "clause", "PLEX": "noun phrase"}
    h("New strings of the chapter")
    for key in ("NOTES", "INLINE_NOTES", "CLAUSES", "PLEX", "ACC_OBJ", "EXACT", "HEADINGS"):
        for k, v in vocab.get(key, {}).items():
            if key == "INLINE_NOTES" and k in DUKATIKA_NOTES:
                continue
            row(f"{k} ({labels[key]})", v[1] if key == "PLEX" else v)
    for sec, rows in extra:
        h(sec)
        for p_, v in rows:
            row(p_, v)
    h("Headings (every heading of the chapter)")
    seen = set()
    for ln in (x for x in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines() if x.startswith("#")):
        t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1]
        if t not in seen:
            seen.add(t)
            row(t.strip("*") + (" (italic)" if t.startswith("*") else ""), T.heading_vi(t).strip("*"))
    h("Pāli slips and spacing read as meant (the Pāli file is unchanged)")
    for a_, b_, note in vocab.get("SLIPS", []):
        row(f"/{a_}/ → {b_}", note)
    row("1-01 SLIPS, 1-02's negated-run expansion, 2-07's GROUP_SLIPS, 3-01's SLIPS", "applied unchanged where they occur")
    if reused:
        h("Reuse from pi-1 … pi-6 (asserted)")
        for p_, v, bk in reused:
            row(f"{p_} (pi-{bk})", v)
    out.append("")
    return "\n".join(out)


# =================================================================================================================
# Chapter 4-02-dukatika-hetuduka
# =================================================================================================================
NAME = "4-02-dukatika-hetuduka.md"
HETU_SIDE = side_u(P.HETU)                    # «là gốc rễ» (3-01)
NAHETU_SIDE = side_u(P.NAHETU)                # «không phải là gốc rễ» (3-01)
_AJB = "các hiện tượng ở nơi bản thân và ở bên ngoài bản thân"        # pi-1 ajjhattabahiddhā dhammā
_TERM = "thuật ngữ"                                                     # termbase atītasadisaṃ «giống như thuật ngữ …»
_UPP = {m.key: m.vi for m in next(t for t in TRIPLETS if t.key == "uppanna").members}
_ATI = {m.key: m.vi for m in next(t for t in TRIPLETS if t.key == "atita").members}
VOCAB = {
    "SLIPS": list(P.VOCAB["SLIPS"]) + [
        (r"\b(Nahetu|Hetu) (?=\w+aṃ dhammaṃ paṭicca)", r"\1ṃ ",
         "slip Nahetu / Hetu = Nahetuṃ / Hetuṃ before an accusative category (^7-36-196, ^7-36-421)"),
        (r"– ārammaṇādhipati sahajātādhipati…", "– ārammaṇādhipati, sahajātādhipati…",
         "missing comma between two sub-kinds (^7-36-549), rendered as meant"),
    ],
    "INLINE_NOTES": {
        "(tadārammaṇāyeva labbhanti)": "(chỉ có thể có theo cách lấy cùng đối tượng ấy)",   # termbase tadārammaṇatā
        "(itare dve anantarūpanissayo pakatūpanissayoyeva)":
            f"(hai mục còn lại chỉ có {TR.T1.SUBKIND['anantarūpanissayo']}, {TR.T1.SUBKIND['pakatūpanissayo']})",
        "(sahajātakammameva, saṃkhittaṃ)": "(chỉ có nghiệp cùng sinh, đã được tóm lược)",
    },
    "NOTES": {
        f"({_KT_P} Imamhi dukatike paṭiccavārampi sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi "
        "sampayuttavārampi anuppannampi uppādīpi natthi.)":
            f"({_KT} " + _IMAMHI.format(x=f"{_TERM} {_UPP['anuppanna']} và {_TERM} {_UPP['uppadi']}") + ")",
        f"({_KT_P} Imamhi dukatike paṭiccavārampi sahajātavārampi paccayavārampi nissayavārampi saṃsaṭṭhavārampi "
        "sampayuttavārampi atītampi anāgatampi natthi.)":
            f"({_KT} " + _IMAMHI.format(x=f"{_TERM} {_ATI['atita']} và {_TERM} {_ATI['anagata']}") + ")",
        f"({_KT_P} Ajjhattabahiddhā na labbhanti.)": f"({_KT} {cap(_AJB)} không thể có.)",     # termbase labbhati
    },
}
REUSED = [
    ("ajjhattabahiddhā dhammā", cap(_AJB), "1"),
]
NOTES_MD = RAILS_DIR / "notes-rails-4-02.md"
EXTRA = [
    ("Termbase notes (reported)", [
        ("nahetu (pair member, positive basis)", "«không phải là gốc rễ» (3-01, APPROVED §6; termbase «không phải "
         "loại gốc rễ» is the paccanīya form): adherence misses, decision-level"),
        ("Nahetuyā (count line)", "«trường hợp không do điều kiện gốc rễ» (coordinator: frame-level)"),
        ("Imamhi dukatike … atītampi anāgatampi / anuppannampi uppādīpi natthi", "the members named alone = «thuật ngữ "
         "<member>» (termbase atītasadisaṃ «giống như thuật ngữ thuộc quá khứ»; the padaṃ headings «Thuật ngữ …»)"),
        ("Ajjhattabahiddhā na labbhanti", "«Các hiện tượng ở nơi bản thân và ở bên ngoài bản thân không thể có» "
         "(pi-1 ajjhattabahiddhā dhammā; termbase labbhati «có thể có»)"),
        ("itare dve (note)", "«hai mục còn lại» (termbase itare «còn lại»; «mục» as 2-05 «(dve kātabbā …)» «hai mục»)"),
        ("tadārammaṇā (note)", "«theo cách lấy cùng đối tượng ấy» (termbase tadārammaṇatā; review r9)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("Nahetuṃ dukkhāya … uppajjati nahetupaccayā (1) (^7-36-85)", "no full stop before the case count: kept"),
        ("…Vipākapaccayena paccayo. (^7-36-78)", "a line opening on a cut: kept («… Làm điều kiện bằng điều kiện "
         "quả của nghiệp.»)"),
        ("Hetuduka-… (heading) / Hetudukakusalattikaṃ niṭṭhitaṃ.", "the combined title with and without the hyphen: "
         "one Vietnamese title"),
        ("Vipākapadaṃ", "«Thuật ngữ là quả của nghiệp» (no termbase entry; pada_vi with 1-03's member, as termbase "
         "Nahetupadaṃ «thuật ngữ không phải là gốc rễ» keeps the member's «là»)"),
    ]),
]


def make_engine():
    E = Dukatika("4-02", "Hetu", "gốc rễ", [HETU_SIDE, NAHETU_SIDE], VOCAB, name=NAME)
    T = E.T
    # «Nahetu-naārammaṇapaccayādi» (two names, then «ādi»): «Phần không do điều kiện gốc rễ, phần không do điều kiện
    # đối tượng và các mục khác»; the slip «Nahetunaārammaṇapaccayādi» (hyphen missing) read the same
    v = f"{cap(T.cond_heading_name('Nahetu'))}, {T.cond_heading_name('Naārammaṇa')} và các mục khác"
    T.H_EXTRA["Nahetu-naārammaṇapaccayādi"] = T.H_EXTRA["Nahetunaārammaṇapaccayādi"] = v
    VOCAB.setdefault("HEADINGS", {})["Nahetu-naārammaṇapaccayādi"] = v
    check_titles(E)
    return E


def notes_md(E):
    return dukatika_notes(E, NAME, "4-02-dukatika-hetuduka", VOCAB, EXTRA, REUSED, setter=True)


def main():
    E = make_engine()
    E.run(NAME, "adh-4-02", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
