"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 1-02-vedanattika, the TRIPLET-MEMBER SLOT SETTER (1-02 … 2-17).

Every later triplet chapter imports this file (importlib: the name contains "-") and builds its own engine:

    E = TR.Triplet("1-03", [TR.Member("vipaka", "vipāk", "là quả của nghiệp"), …], vocab)
    E.run("1-03-vipakattika.md", "adh-1-03", notes_path, notes_extra)

The engine takes a FRESH, private instance of build_rails_1-01_vi (the body-frame setter; its file is only read) and
fills the triplet slots into it, so every frame of 1-01 (vāra sentences, counts, runs, Pañhāvāra frame, sub-kinds,
narratives, headings, notes, closings) is reused unchanged and only the category words change:

  * Member(key, pali_stem, vi)            one triplet member: Pāli stem before its case ending (a multi-word stem such as
                                          "sukhāya vedanāya sampayutt" is joined into one token "sukhāya_vedanāya_sampayutt"
                                          while parsing), and its Vietnamese predicate after a noun («gắn liền với cảm giác
                                          dễ chịu», «là quả của nghiệp» …)
  * Triplet.cat(key) / cats(keys)         «hiện tượng X» / «hiện tượng X và hiện tượng Y» (the slot in every vāra
                                          sentence, Siyā question and Pañhāvāra frame)
  * Triplet.vara_head(acc, verb, nom, c)  «Tùy thuộc vào hiện tượng X mà hiện tượng Y sinh khởi do điều kiện Z» (six vāras)
  * Triplet.vara_question(…)              «Phải chăng … có thể sinh khởi …?»
  * Triplet.np(member, noun_vi, num)      «một khối X» (member as a modifier after the noun; with another modifier
                                          the two are joined by «, »: «một khối không có gốc rễ, gắn liền với …»)
  * Triplet.panha_frame(s, cond, o)       «Hiện tượng X làm điều kiện bằng điều kiện Z cho hiện tượng Y»
  * Triplet.with_mind(key)                Xena cittena = «với tâm X» (placed before the verb it qualifies; after the
                                          dāna chain: «sau khi bố thí, thọ trì giới hạnh, thực hành ngày trai giới với tâm X thì …»)
  * kusalattika_note(n)                   the «(Yathā kusalattikassa … evaṃ …)» notes of the triplet chapters
  * Triplet.tr_line / build / run         parse + translate + check + write one chapter
Importing writes nothing; the chapter is written only under `if __name__ == "__main__":`.

usage: python -I -X utf8 -B build_rails_1-02_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_1-02_vi.py --show a b (debug: non-empty source lines a … b)
"""
import collections
import importlib.util
import pathlib
import re
import sys
import unicodedata

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

PE = S.PE
cap, low = S.cap, S.low
T1_PATH = RAILS_DIR / "build_rails_1-01_vi.py"


def load_t1(tag):
    """A fresh, private instance of build_rails_1-01_vi (the file is only read; importing writes nothing)."""
    spec = importlib.util.spec_from_file_location(f"build_rails_1_01_vi__{tag}", T1_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T1 = load_t1("pristine")            # never patched: the 1-01 strings as 1-01 has them
Unplaced = T1.Unplaced              # (each instance has its own class; the engine catches Exception subclasses by name)

# endings a member stem takes in the triplet chapters (sg. / pl., all cases met; extra compounds via the vocab)
ENDINGS = ("akānaṃ", "akā", "ake", "ānañca", "ānaṃ", "assa", "āya", "ena", "añca", "aṃ", "āni", "o", "ā", "e")
N_END = ("aṃ", "o", "ā")                 # nominative forms (with a noun after them)
D_END = ("assa", "āya", "ānaṃ", "akānaṃ")  # dative / genitive forms
A_END = ("aṃ", "e")                      # accusative forms (narrative objects)


class Member:
    """One triplet member: key, Pāli stem (before the case ending), Vietnamese predicate after a noun."""

    def __init__(self, key, pali, vi):
        self.key, self.pali, self.vi = key, pali, vi
        self.tok = pali.replace(" ", "_")

    def forms(self):
        return [self.tok + e for e in ENDINGS]


def ci(word):
    """Regex for a word with a case-insensitive first letter."""
    return f"[{word[0].upper()}{word[0].lower()}]" + re.escape(word[1:])


def alt(words, first_ci=False):
    ws = sorted(set(words), key=len, reverse=True)
    return "|".join(ci(w) if first_ci else re.escape(w) for w in ws)


# ---------------------------------------------------------------------------------------------------------------
# The «(Yathā kusalattikassa … evaṃ …)» notes (every triplet chapter)
# ---------------------------------------------------------------------------------------------------------------
GANANA_VI = {"paccayagaṇanā": "cách đếm theo điều kiện", "paccanīyagaṇanā": "cách đếm theo chiều nghịch",
             "anulomapaccanīyagaṇanā": "cách đếm theo chiều thuận rồi nghịch",
             "paccanīyānulomagaṇanā": "cách đếm theo chiều nghịch rồi thuận",
             "anulomagaṇanā": "cách đếm theo chiều thuận"}
KUSALATTIKA = "bộ ba về thiện"            # kusalattikassa (termbase)


KT_OBJ = {**GANANA_VI, "gaṇanā": "cách đếm",
          "nahetumūlakaṃ": "chuỗi khởi đầu bằng phần không do điều kiện gốc rễ",
          "paccanīyānulomaṃ": "chiều nghịch rồi thuận", "anulomapaccanīyaṃ": "chiều thuận rồi nghịch",
          "paccanīyaṃ": "chiều nghịch", "anulomaṃ": "chiều thuận",
          "pañhāvārassa anulomagaṇanā": "cách đếm theo chiều thuận của mục hỏi đáp",
          "pañhāvārassa paccanīyagaṇanā": "cách đếm theo chiều nghịch của mục hỏi đáp",
          "paṭiccavāro": "mục về sự tùy thuộc", "paccanīyavāro": "phần chiều nghịch",
          "paṭiccagaṇanā": "cách đếm trong mục về sự tùy thuộc"}
KT_DONE = {"gaṇitā": "đã được đếm", "gaṇitaṃ": "đã được đếm", "vitthāritā": "đã được trình bày chi tiết",
           "vitthāritaṃ": "đã được trình bày chi tiết", "vitthārito": "đã được trình bày chi tiết",
           "vibhattā": "đã được phân tích", "vibhattaṃ": "đã được phân tích"}
KT_TODO = {"gaṇetabbaṃ": "nên đếm", "gaṇetabbā": "nên đếm", "vibhajitabbaṃ": "nên được phân tích",
           "vitthāretabbaṃ": "nên được trình bày chi tiết",
           "vitthāretabbā": "nên được trình bày chi tiết", "vitthāretabbo": "nên được trình bày chi tiết"}
KT_RE = re.compile(rf"\(Yathā kusalattik(assa|e|aṃ)(?: ({alt(KT_OBJ)}))?( sajjhāyamaggena)?(?: ({alt(KT_DONE)}))?,? "
                   rf"evaṃ (?:(idampi|idhāpi|idaṃ) )?(asammuyhantena sabbaṃ mūlakaṃ )?({alt(KT_TODO)})"
                   rf"( \{{[^{{}}]*\}})?(\.?)\)")


def kusalattika_note(n):
    """(Yathā kusalattikassa X [sajjhāyamaggena] [gaṇitā], evaṃ [idampi | idhāpi | idaṃ] [asammuyhantena sabbaṃ
    mūlakaṃ] gaṇetabbaṃ | vitthāretabbaṃ [{v}].) and the locative kusalattike («trong bộ ba về thiện») /
    kusalattikaṃ («Cũng như bộ ba về thiện») forms. None if the note is not of this family."""
    m = KT_RE.fullmatch(n)
    if not m:
        return None
    case, obj, saj, done, idam, asam, todo, var_, dot = m.groups()
    sj = " theo lối tụng đọc" if saj else ""
    d = f" {KT_DONE[done]}" if done else ""
    o = KT_OBJ[obj] if obj else ""
    if case == "aṃ":
        main = KUSALATTIKA
    elif case == "assa":
        main = f"{o} của {KUSALATTIKA}{d}{sj}"
    else:
        main = f"{(o + ' ') if o else ''}{d.strip()}{sj} trong {KUSALATTIKA}".replace("  ", " ").strip()
    verb = KT_TODO[todo]
    var_txt = " " + S.variant(var_.strip()) if var_ else ""
    if asam:
        rest = f"ở đây tất cả các chuỗi khởi đầu cũng {verb} như vậy một cách không nhầm lẫn{var_txt}"
    elif idam in ("idampi", "idhāpi"):
        rest = f"ở đây cũng {verb} như vậy{var_txt}"
    elif idam == "idaṃ":
        rest = f"điều này cũng {verb} như vậy{var_txt}"
    else:
        rest = f"{verb} như vậy{var_txt}"
    return f"(Cũng như {main}, {rest}{dot})"


# ---------------------------------------------------------------------------------------------------------------
# Shared vocabulary of the triplet chapters (merged under each chapter's own vocab)
# ---------------------------------------------------------------------------------------------------------------
BASE_VOCAB = {
    "NOUNS": {"rāgo": ("sự tham đắm{M}", False), "doso": ("sự sân hận{M}", False),
              "jhānaṅgā": ("chi phần{M} của tầng thiền", True), "maggaṅgā": ("chi phần{M} của con đường", True),
              "adhipati": ("yếu tố chủ đạo{M}", False)},
    "NOUN_CASE": {"jhānaṅgā": "N", "maggaṅgā": "N"},
    "PLEX": {
        "cuticittaṃ": ("N", "tâm lúc chết"), "upapatticittassa": ("D", "tâm tái sinh"),
        "bhavaṅgassa": ("D", "dòng sống tiềm tàng"),
        "vipākamanodhātu": ("N", "yếu tố ý là quả của nghiệp"), "vipākamanodhātuyā": ("D", "yếu tố ý là quả của nghiệp"),
        "vipākamanoviññāṇadhātu": ("N", "yếu tố ý thức là quả của nghiệp"),
        "vipākamanoviññāṇadhātuyā": ("D", "yếu tố ý thức là quả của nghiệp"),
        "kiriyamanoviññāṇadhātuyā": ("D", "yếu tố ý thức mang tính chức năng"),
        "kusalākusalaṃ": ("N", "tâm thiện và bất thiện"), "phalaṃ": ("N", "thành quả"),
        "nirodhā vuṭṭhahantassa nevasaññānāsaññāyatanaṃ": (
            "N", "lĩnh vực không phải tri giác cũng không phải không tri giác của người đang xuất khỏi sự chấm dứt"),
        "doso": ("N", "sự sân hận"),
        "dhammo": ("N", "hiện tượng"), "dhammassa": ("D", "hiện tượng"),
        "pañcaviññāṇaṃ": ("N", "năm loại thức"), "pañcannaṃ viññāṇānaṃ": ("D", "năm loại thức"),
        "cittasamuṭṭhānañca rūpānaṃ": ("D+", "vật chất do tâm sinh ra"),
        "kusalākusalaṃ kammaṃ": ("N", "nghiệp thiện và bất thiện"),
        "vipākassa vitakkassa": ("D", "sự hướng tâm là quả của nghiệp"),
        "vipākassa vicārassa": ("D", "sự duy trì tâm là quả của nghiệp"),
        "vipākassa cittassa": ("D", "tâm là quả của nghiệp"),
        "tiṇṇannaṃ§": ("D", "ba"), "dvinnaṃ§": ("D", "hai"), "ekassa§": ("D", "một"),
        "ariyānaṃ": ("G", "các bậc thánh"),
    },
    "MODS": {},
    "ACC_OBJ": {"khandhe": "các khối", "vipassanaṃ": "sự thấu suốt", "abhiññaṃ": "sự hiểu biết trực tiếp",
                "samāpattiṃ": "thành tựu thiền"},
    "NOMS": {"doso": "sự sân hận", "moho": "sự si mê", "khandhā": "các khối"},
    "SUBJ_N": {"ariyā": "các bậc thánh"},
    "CLAUSES": {
        "vippaṭisārissa domanassaṃ uppajjati": "nỗi buồn sinh khởi nơi người ân hận",
        "vikkhambhite kilese paccavekkhanti": "quán xét các phiền não đã bị đè nén",
        "pahīne kilese paccavekkhanti": "quán xét các phiền não đã được dứt bỏ",
        "sekkhā pahīne kilese paccavekkhanti": "những người còn đang tu học quán xét các phiền não đã được dứt bỏ",
        "assādeti abhinandati": "thỏa thích, vui thích",
        "assādenti abhinandanti": "thỏa thích, vui thích",
        "assādenti abhinandati": "thỏa thích, vui thích",
        "kusalākusale niruddhe vipāko tadārammaṇatā uppajjati":
            "khi điều thiện và bất thiện đã chấm dứt, quả của nghiệp sinh khởi theo cách lấy cùng đối tượng ấy",
    },
    "VP": {"paccavekkhati": "quán xét", "phalasamāpattiṃ samāpajjati": "nhập vào thành tựu thiền thuộc thành quả",
           "uppannaṃ samāpattiṃ samāpajjanti": "nhập vào thành tựu thiền đã sinh khởi",
           "uppannaṃ samāpattiṃ samāpajjati": "nhập vào thành tựu thiền đã sinh khởi"},
    "HEADINGS": {"Sabhāgaṃ": "Phần tương hợp", "1-4. Paccayacatukkaṃ": "1-4. Bộ bốn về điều kiện",
                 "Natthi-vigatāvigatapaccayā": f"{cap(S.cname('natthi'))}, {S.cname('vigata')} và "
                                               f"{S.cname('avigata')}"},
    "NOTES": {
        "(Sabbāni padāni vitthāretabbāni.)": "(Tất cả các thuật ngữ nên được trình bày chi tiết.)",
        "(Sabbāni padāni vibhajitabbāni.)": "(Tất cả các thuật ngữ nên được phân tích.)",
        "(Vitthārena gaṇetabbaṃ.)": "(Nên đếm một cách chi tiết.)",
        "(vitthārena gaṇetabbaṃ)": "(nên đếm một cách chi tiết)",
    },
    "INLINE_NOTES": {
        "(anantarasadisaṃ)": f"(giống như {S.cname('anantara')})",
    },
    "FRAG": {   # cut fragments (text before or after a «…pe…»), as written
        "paṭisandhikkhaṇe": "khoảnh khắc kết nối tái sinh", "assādenti": "thỏa thích", "assādeti": "thỏa thích",
        "domanassaṃ": "nỗi buồn", "rāgo": "sự tham đắm", "dibbena cakkhunā": "bằng thiên nhãn",
        "dibbena cakkhunā rūpaṃ": "bằng thiên nhãn thấy hình sắc",
        "dibbāya sotadhātuyā saddaṃ": "bằng yếu tố thiên nhĩ nghe âm thanh",
        "vipāko tadārammaṇatā": "quả của nghiệp theo cách lấy cùng đối tượng ấy",
        "tadārammaṇatā uppajjati": "sinh khởi theo cách lấy cùng đối tượng ấy",
        "kusalākusale niruddhe vipāko tadārammaṇatā":
            "khi điều thiện và bất thiện đã chấm dứt, quả của nghiệp theo cách lấy cùng đối tượng ấy",
        "purimā purimā": "trước, trước nữa", "paccayo": "làm điều kiện",
        "nirodhā vuṭṭhahantassa": "của người đang xuất khỏi sự chấm dứt", "dānaṃ datvā": "sau khi bố thí",
        "sota": "tai", "ghāna": "mũi", "jivhā": "lưỡi", "kāya": "thân",
    },
}
for _vin, _ay, _ind, _vi, _objp, _objvi in S.SENSE:          # the five senses (S.SENSE, as 1-01)
    _indr = "cakkhundriya" if _ind == "cakkhu" else f"{_ind}indriya"
    BASE_VOCAB["PLEX"][f"{_ay}āyatanañca"] = ("N+", f"lĩnh vực {_vi}")
    BASE_VOCAB["PLEX"][f"{_objp}āyatanañca"] = ("N+", f"lĩnh vực {_objvi}")
    BASE_VOCAB["PLEX"][f"{_vin}viññāṇañca"] = ("N+", f"thức qua {_vi}")
    BASE_VOCAB["PLEX"][f"{_indr}ñca"] = ("N+", f"năng lực {_vi}")
    BASE_VOCAB["PLEX"][f"{_vin}viññāṇasahagatānaṃ khandhānaṃ"] = ("D", f"các khối có thức qua {_vi} đi kèm")
    for _e in ("aṃ", "o", "ā", "e", "ānaṃ", "assa"):
        BASE_VOCAB["MODS"][f"{_vin}viññāṇasahagat{_e}"] = f"có thức qua {_vi} đi kèm"
BASE_VOCAB["PLEX"]["ghāṇaviññāṇañca"] = BASE_VOCAB["PLEX"]["ghānaviññāṇañca"]


def num_any(T, w):
    """A Pāli number word → Vietnamese («ekā» = «một», the feminine of eka)."""
    w = w.rstrip(".,")
    return {"ekā": "một", "tisso": "ba"}.get(w) or T.num_vi(w)


def merge_vocab(base, vocab):
    out = {}
    for k in set(base) | set(vocab):
        b, v = base.get(k), vocab.get(k)
        if isinstance(b if b is not None else v, list):
            out[k] = list(b or []) + list(v or [])
        else:
            out[k] = {**(b or {}), **(v or {})}
    return out


# ---------------------------------------------------------------------------------------------------------------
# The engine
# ---------------------------------------------------------------------------------------------------------------
class Triplet:
    """Triplet-member slots filled into a private build_rails_1-01_vi instance (see the module docstring)."""

    def __init__(self, tag, members, vocab):
        self.tag = tag
        self.T = T = load_t1(tag)
        self.members = members
        self.by_key = {m.key: m for m in members}
        self.form2key = {}
        for mb in members:
            for f in mb.forms():
                self.form2key[f] = mb.key
        self.chapter_vocab = vocab
        self.vocab = vocab = merge_vocab(BASE_VOCAB, vocab)
        self.frag = dict(vocab.get("FRAG", {}))
        self.slips = list(vocab.get("SLIPS", []))
        self.fired = collections.Counter()
        self._install()

    # --- slot functions (exposed) ------------------------------------------------------------------------------
    def member_of(self, word):
        """A member form (any case, joined token) → its key, or None."""
        return self.form2key.get(low(word))

    def vi_of(self, word):
        k = self.member_of(word)
        if k is None:
            raise self.T.Unplaced(f"member form {word!r}")
        return self.by_key[k].vi

    def members_in(self, text):
        return [self.form2key[low(w)] for w in re.findall(r"\w+", text) if low(w) in self.form2key]

    def cat(self, key):
        return f"hiện tượng {self.by_key[key].vi}"

    def cats(self, keys):
        parts = [self.cat(k) for k in keys]
        return parts[0] if len(parts) == 1 else f"{', '.join(parts[:-1])} và {parts[-1]}"

    def vara_head(self, acc, verb, nom, stem, question=False):
        a, b = self.T.VERBS[verb]
        if question:
            return f"Phải chăng {a}{self.cats(acc)}{b} mà {self.cats(nom)} có thể sinh khởi {S.abl(stem)}?"
        return f"{cap(a)}{self.cats(acc)}{b} mà {self.cats(nom)} sinh khởi {S.abl(stem)}"

    def vara_question(self, acc, verb, nom, stem):
        return self.vara_head(acc, verb, nom, stem, question=True)

    def np(self, key, noun_vi, num=None, plural=False):
        body = f"{noun_vi} {self.by_key[key].vi}"
        return f"{num} {body}" if num else (f"các {body}" if plural else body)

    def panha_frame(self, subj, stem, obj):
        return f"{cap(self.cats(subj))} làm điều kiện {S.instr(stem)} cho {self.cats(obj)}"

    def with_mind(self, key):
        return f"với tâm {self.by_key[key].vi}"

    # --- installation into the private 1-01 instance -----------------------------------------------------------
    def _install(self):
        T, E = self.T, self
        toks = [m.tok for m in self.members]
        acc = alt([t + e for t in toks for e in ("aṃ", "añca")], True)
        nom = alt([t + "o" for t in toks], True)
        dat = alt([t + "assa" for t in toks], True)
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
        T.PANHA_HEAD = re.compile(rf"(?P<S>(?:{nom})(?: ca(?: (?:{nom}) ca)+)?)(?: dhamm(?:o|ā))? "
                                  rf"(?P<O>(?:{dat})(?: ca(?: (?:{dat}) ca)+)?)(?: dhammassa)?(?=[\s.,…]|$)")
        T.cats = self.cats
        T.panha_head = lambda m: (cap(self.cats(self.members_in(m.group("S")))),
                                  "cho " + self.cats(self.members_in(m.group("O"))))
        T.flow = self.flow
        self.orig = {n: getattr(T, n) for n in ("norm_pali", "narr_clause1", "obj_list", "tr_panha_body",
                                                "note_vi", "heading_core", "tr_panha_line_sentence", "closing_vi",
                                                "tr_sentence", "vara_clause", "panha_chunks", "tr_panha")}
        T.tr_sentence = self.tr_sentence
        T.vara_clause = self.vara_clause
        T.panha_chunks = self.panha_chunks
        T.tr_panha = self.tr_panha
        T.norm_pali = self.norm_pali
        T.np_simple = self.np_simple
        T.narr_clause1 = self.narr1
        T.obj_list = self.obj_list
        T.tr_narrative = self.tr_narrative
        T.tr_panha_body = self.tr_panha_body
        T.note_vi = self.note_vi
        T.heading_core = self.heading_core
        T.tr_panha_line_sentence = self.tr_panha_line_sentence
        T.closing_vi = self.closing_vi
        T.GANANA.update({k: v for k, v in GANANA_VI.items() if k not in T.GANANA})
        # member forms are modifiers (MODS); the chapter's own vocabulary
        self.member_forms = set()
        for mb in self.members:
            for f in mb.forms():
                T.MODS[f] = mb.vi
                self.member_forms.add(f)
        V = self.vocab
        T.PREMODS.update(V.get("PREMODS", {}))
        T.MODS.update(V.get("MODS", {}))
        T.NOUNS.update(V.get("NOUNS", {}))
        T.NOUN_CASE.update(V.get("NOUN_CASE", {}))
        T.FIXED_NP.update(V.get("FIXED_NP", {}))
        T.TIME.update(V.get("TIME", {}))
        for k, (c, v) in V.get("PLEX", {}).items():
            T.PLEX[k] = (c, v)
        T.ACC_OBJ.update(V.get("ACC_OBJ", {}))
        T.NOMS.update(V.get("NOMS", {}))
        T.SUBJ_N.update(V.get("SUBJ_N", {}))
        T.CLAUSES.update(V.get("CLAUSES", {}))
        T.VP.update(V.get("VP", {}))
        T.SUBKIND.update(V.get("SUBKIND", {}))
        T.NOTES.update(V.get("NOTES", {}))
        T.INLINE_NOTES.update(V.get("INLINE_NOTES", {}))
        T.CLOSING_X.update(V.get("CLOSING", {}))
        T.H_EXTRA.update(V.get("HEADINGS", {}))
        T.EXACT.update(V.get("EXACT", {}))
        # member + noun combinations (pañhā NPs, narrative objects / subjects, verb phrases)
        base_plex = [(k, cv) for k, cv in T.PLEX.items() if "_" not in k]
        base_acc = [(k, v) for k, v in T.ACC_OBJ.items() if "_" not in k]
        base_nom = [(k, v) for k, v in T.NOMS.items() if "_" not in k]
        for mb in self.members:
            for k, (c, v) in base_plex:
                ends = N_END if c.startswith("N") else D_END if c.startswith("D") else ()
                if k in ("kabaḷīkāro āhāro", "kabaḷīkāro āhāro ca") and not re.search(r" (?:và|nhưng) ", mb.vi):
                    # the member stays with «thức ăn» (review r7); a compound member stays last («…, loại A và loại B»)
                    T.PLEX.setdefault(f"{mb.tok}o {k}", (c, f"thức ăn {mb.vi} trong vai trò dưỡng chất"))
                for e in ends:
                    T.PLEX.setdefault(f"{mb.tok}{e} {k}", (c, f"{v} {mb.vi}"))
            T.PLEX.setdefault(f"{mb.tok}ādhipati", ("N", f"yếu tố chủ đạo {mb.vi}"))   # termbase sampayuttādhipati
            # the body (kāya) and edible food with a member inside the phrase
            T.PLEX.setdefault(f"purejātassa imassa {mb.tok}assa kāyassa", ("D", f"thân này {mb.vi} đã sinh ra trước"))
            T.PLEX.setdefault(f"purejātassa imassa {mb.tok}assa ca kāyassa",          # «… khandhānaṃ … ca kāyassa»
                              ("D+", f"thân này {mb.vi} đã sinh ra trước"))
            T.PLEX.setdefault(f"imassa {mb.tok}assa kāyassa", ("D", f"thân này {mb.vi}"))
            T.PLEX.setdefault(f"{mb.tok}assa kāyassa", ("D", f"thân {mb.vi}"))
            T.PLEX.setdefault(f"{mb.tok}o kabaḷīkāro āhāro", ("N", f"thức ăn trong vai trò dưỡng chất {mb.vi}"))
            for mb2 in self.members:            # «A ca B ca kāyassa» / «Ao ca Bo ca kabaḷīkāro āhāro» (joined by
                if mb2 is not mb:               # panha_chunks into one token «A§ca§B§ca»)
                    both = f", loại {mb.vi} và loại {mb2.vi}"
                    dd, nn = f"{mb.tok}assa§ca§{mb2.tok}assa§ca", f"{mb.tok}o§ca§{mb2.tok}o§ca"
                    T.PLEX.setdefault(f"purejātassa imassa {dd} kāyassa", ("D", f"thân này{both}, đã sinh ra trước"))
                    T.PLEX.setdefault(f"imassa {dd} kāyassa", ("D", f"thân này{both}"))
                    T.PLEX.setdefault(f"{dd} kāyassa", ("D", f"thân{both}"))
                    T.PLEX.setdefault(f"{nn} kabaḷīkāro āhāro", ("N", f"thức ăn trong vai trò dưỡng chất{both},"))
            for k, v in base_acc:
                for e in A_END:
                    T.ACC_OBJ.setdefault(f"{mb.tok}{e} {k}", f"{v} {mb.vi}")
            for k, v in base_nom:
                for e in ("o", "ā", "aṃ"):
                    T.NOMS.setdefault(f"{mb.tok}{e} {k}", f"{v} {mb.vi}")
            T.VP.setdefault(f"{mb.tok}aṃ jhānaṃ uppādeti", f"làm phát sinh tầng thiền {mb.vi}")

    # --- parsing helpers ---------------------------------------------------------------------------------------
    def norm_pali(self, t):
        t = self.orig["norm_pali"](t)
        for a, b, _ in self.slips:
            t2 = re.sub(a, b, t)
            if t2 != t:
                self.fired[a] += 1
            t = t2
        for mb in sorted(self.members, key=lambda m: -len(m.pali)):
            if " " in mb.pali:
                t = re.sub(r"(?<!\w)" + ci(mb.pali) + r"(?=\w)",
                           lambda m: m.group(0).replace(" ", "_"), t)
        t = re.sub(r"(?<!\w)((?:n[ao][^\s-]+-)+n[ao][^\s-]+?)paccayā", self._neg_run, t)
        return t

    def _neg_run(self, m):
        """naārammaṇa-naadhipati-…-noatthipaccayā (one hyphenated word, hyphens sometimes missing) → the ablatives."""
        T = self.T
        body = m.group(1).replace("-", "")
        order = sorted(T.STEMS, key=len, reverse=True)

        def rec(i):
            if i == len(body):
                return []
            for pre in ("na", "no"):
                if body.startswith(pre, i):
                    for s in order:
                        if body.startswith(s, i + 2):
                            r = rec(i + 2 + len(s))
                            if r is not None:
                                return [pre + s] + r
            return None

        parts = rec(0)
        if not parts:
            raise T.Unplaced(f"negated run {m.group(0)!r}")
        self.fired["negated run"] += 1
        return " ".join(p + "paccayā" for p in parts)

    def np_simple(self, words):
        """[premods] [mods] [num] noun → «[num | các] noun mods» (1-01's np_simple; a member modifier is joined to
        another modifier with «, » instead of 1-01's «hay»)."""
        T = self.T
        mods, pre, num, noun = [], [], None, None
        for w in words:
            bare = w.rstrip("…")
            if bare in T.PREMODS:
                pre.append(T.PREMODS[bare])
            elif bare in T.MODS:
                mods.append((T.MODS[bare], w.endswith("…"), bare in self.member_forms))
            elif w in T.NUMW:
                num = T.NUMW[w]
            elif w in T.NOUNS:
                T.need(noun is None, f"two nouns in {words!r}")
                noun = T.NOUNS[w]
            else:
                raise T.Unplaced(f"np word {w!r} in {' '.join(words)!r}")
        T.need(noun, f"no noun in {' '.join(words)!r}")
        m_txt = ""
        own = {T.MODS[x + "aṃ"] for x in T.CUT_LIST} | {T.MODS["asaññasattānaṃ"]}
        front = [v for v, ell, mem in mods if mem and not ell]
        if front and any(v in own for v, ell, mem in mods):     # the member belongs to the noun, not to the beings
            mods = [x for x in mods if not (x[2] and not x[1])]
            m_txt = ", ".join(front) + " "
        for i, (v, ell, mem) in enumerate(mods):
            if ell:
                m_txt += v + PE + " "
            elif i < len(mods) - 1:
                m_txt += v + (", " if mem or mods[i + 1][2] or v in own and mods[i + 1][0] in own else " hay ")
            else:
                m_txt += v
        m_txt = m_txt.strip()
        if pre:
            m_txt = ", ".join(pre) + (", " + m_txt if m_txt else "")
        body = T.put_mods(noun[0], m_txt)
        return f"{num} {body}" if num else (f"các {body}" if noun[1] else body)

    def flow(self, p):
        """1-01's flow (vāra heads, Siyā questions, condition chains) with the triplet members in the slots."""
        T = self.T
        out, last, question, pos = "", None, False, 0
        while pos < len(p):
            m = T.HEAD_TOK.match(p, pos)
            if not m and last in ("ELL", "SP") and out.endswith((PE, PE + " ")):
                rest = p[pos:].strip()
                if mm := re.fullmatch(r"(.+?) (\([^()]*\)) (\w+paccayā(?:…|\s).*)", rest):
                    # «… upādārūpaṃ (idaṃ nānattaṃ) naaññamaññapaccayā… …»: the head's condition chain resumes
                    a = T.tr_expl(mm.group(1))
                    return (out.rstrip() + " " + (cap(a) if mm.group(1)[:1].isupper() else a) + " "
                            + (T.INLINE_NOTES.get(mm.group(2)) or T.note_vi(mm.group(2))) + " "
                            + low(self.flow(mm.group(3))))
                return out.rstrip() + " " + (cap(T.tr_expl(rest)) if rest[:1].isupper() else T.tr_expl(rest))
            if not m and p.startswith(", ", pos) and last == "ABL":
                return out.rstrip() + ", " + T.tr_expl(p[pos + 2:])
            if not m and p.startswith("; ", pos) and last == "ABL":       # explanation after «; » (^7-5-3x)
                return out.rstrip() + "; " + T.tr_expl(p[pos + 2:])
            if not m and last == "ABL" and out.endswith(" "):
                # the explanation follows the condition with no dash (^7-4-55): rendered after a comma, as meant
                self.fired["explanation without dash"] += 1
                return out.rstrip() + ", " + T.tr_expl(p[pos:])
            T.need(m, f"head at {p[pos:pos + 50]!r}")
            pos = m.end()
            kind, t = m.lastgroup, m.group(0)
            if kind == "SP":
                if out and not out.endswith(" "):
                    out += " "
                continue
            if kind == "ELL":
                out = out.rstrip() + PE
                last = "ELL"
                continue
            if kind == "DOT":
                out = out.rstrip()
                if question:
                    out += "?"
                elif last != "ELL":
                    out += "."
                question = False
                last = "DOT"
                continue
            start = not out or out.endswith(". ") or out.endswith("? ")
            if kind == "Q":
                out += "Phải chăng" if t[0] == "S" else "phải chăng"
                question = True
            elif kind == "ACC":
                verb = t.split(" ")[-1]
                out += T.lead(verb, self.cats(self.members_in(t)), capital=t[0].isupper() and not question)
            elif kind == "ACC0":
                c = self.cats(self.members_in(t))
                out += cap(c) if start else c
            elif kind == "NOTE":
                out = out.rstrip() + " " + (T.INLINE_NOTES.get(t) or T.note_vi(t))
            elif kind == "NOM":
                verb = " có thể sinh khởi" if "uppajjey" in t else (" sinh khởi" if "uppajj" in t else "")
                c = self.cats(self.members_in(t))
                out += f"{cap(c)}{verb}" if not out else f"mà {c}{verb}"     # a sentence opening on the arising
            elif kind == "ABL":
                stem, neg = T.abl_word(t)
                v = T.abl_vi(stem, neg)
                if last == "ABL" and out.endswith(" "):
                    out = out[:-1] + ", "
                out += cap(v) if (t[0].isupper() or start) else v
            elif kind == "CNT":
                out += f"có {num_any(T, t)}"
            last = kind
        return out.rstrip()

    # --- narratives -------------------------------------------------------------------------------------------
    def subj_vi(self, w):
        T = self.T
        return T.SUBJ_N.get(w)

    def nom_vi(self, x):
        T = self.T
        if x in T.NOMS:
            return T.NOMS[x]
        return T.products_vi(x)

    def obj_list(self, t):
        if "§" in t:
            return ", ".join(self.orig["obj_list"](x) for x in t.split("§"))
        return self.orig["obj_list"](t)

    def narr1(self, lc):
        T = self.T
        if lc in T.CLAUSES and T.CLAUSES[lc]:
            return T.CLAUSES[lc]
        if lc in T.VP:
            return T.VP[lc]
        if m := re.fullmatch(r"(.+?) (\{[^{}]*\})", lc):                       # a variant after a clause
            return f"{self.narr1(m.group(1))} {S.variant(m.group(2).replace('§', ', ').replace('_', ' '))}"
        if m := re.fullmatch(r"(?:(\S+ena) cittena )?dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā (.+)", lc):
            ins = f" {self.with_mind(self.member_of(m.group(1)))}" if m.group(1) else ""
            T.need(not m.group(1) or self.member_of(m.group(1)), f"mind {m.group(1)!r}")
            return f"{T.GIFT}{ins} thì {self.narr1(m.group(2))}"
        if m := re.fullmatch(r"(?:(\S+ā) )?jhānā vuṭṭhahitvā§maggā vuṭṭhahitvā§phalā vuṭṭhahitvā (.+)", lc):
            mm = f" {self.vi_of(m.group(1))}" if m.group(1) else ""
            return (f"sau khi xuất khỏi tầng thiền{mm}, sau khi xuất khỏi con đường, sau khi xuất khỏi thành quả "
                    f"thì {self.narr1(m.group(2))}")
        subj_re = "|".join(sorted(map(re.escape, T.SUBJ_N), key=len, reverse=True))
        if "upanissāya…" not in lc and (m := re.fullmatch(rf"(?:({subj_re}) )?(.+?) upanissāya (.+)", lc)):
            # (before the mind «với tâm X»: Pāli order «nương tựa vào … mà với tâm X …»)
            sj = T.SUBJ_N[m.group(1)] + " " if m.group(1) else ""
            return f"{sj}nương tựa vào {self.obj_list(m.group(2))} mà {self.narr_any(m.group(3))}"
        if (m := re.fullmatch(r"(?:(.+?) )?(\S+ena) cittena (.+)", lc)) and self.member_of(m.group(2)):
            mind = self.with_mind(self.member_of(m.group(2)))
            left, right = m.group(1), m.group(3)
            if left is None:
                r = self.narr1(right)
                for gift in (T.GIFT, "sau khi bố thí"):         # the giving is with that mind («sau khi bố thí với tâm X»)
                    if r.startswith(gift):
                        return f"{gift} {mind}{r[len(gift):]}"
                return f"{mind} {r}"
            if self.subj_vi(left):
                return f"{self.subj_vi(left)} {mind} {self.narr1(right)}"
            return f"{mind} {self.narr1(left + ' ' + right)}"
        if (m := re.fullmatch(r"(\S+e) jhāne parihīne (.+)", lc)) and self.member_of(m.group(1)):
            return f"khi tầng thiền {self.vi_of(m.group(1))} đã suy thoái, {self.narr1(m.group(2))}"
        if (m := re.fullmatch(r"(\S+e) (pahīne|vikkhambhite) kilese (paccavekkha(?:ti|nti))", lc)) \
                and self.member_of(m.group(1)):
            how = "đã được dứt bỏ" if m.group(2) == "pahīne" else "đã bị đè nén"
            return f"quán xét các phiền não {self.vi_of(m.group(1))} {how}"
        if m := re.fullmatch(r"cetopariyañāṇena (\S+?)acittasamaṅgissa cittaṃ jān(?:āti|anti)", lc):
            T.need(m.group(1) + "a" in [mb.tok + "a" for mb in self.members], f"cetopariya {lc!r}")
            vi = next(mb.vi for mb in self.members if mb.tok == m.group(1))
            return f"bằng hiểu biết bao quát tâm mà biết tâm của người có được tâm {vi}"
        subj_re = "|".join(sorted(map(re.escape, T.SUBJ_N), key=len, reverse=True))
        if (m := re.fullmatch(r"dibbena cakkhunā (\S+aṃ) rūpaṃ passa(?:ti|nti)", lc)) and self.member_of(m.group(1)):
            return f"bằng thiên nhãn thấy hình sắc {self.vi_of(m.group(1))}"
        if (m := re.fullmatch(rf"({subj_re}) (.+) garuṃ katvā paccavekkha(?:ti|nti)", lc)) \
                and "vuṭṭhahitvā" not in m.group(2):
            return f"{T.SUBJ_N[m.group(1)]} lấy {self.obj_list(m.group(2))} làm điều trân trọng mà quán xét"
        if (m := re.fullmatch(rf"({subj_re}) (.+) paccavekkha(?:ti|nti)", lc)) and " " not in m.group(2).strip() \
                or (m := re.fullmatch(rf"({subj_re}) (pahīne kilese|vikkhambhite kilese) paccavekkha(?:ti|nti)", lc)):
            o = self._try(self.obj_list, m.group(2))
            if o is None:
                o = {"pahīne kilese": "các phiền não đã được dứt bỏ",
                     "vikkhambhite kilese": "các phiền não đã bị đè nén"}.get(m.group(2))
            if o is not None:
                return f"{T.SUBJ_N[m.group(1)]} quán xét {o}"
        if m := re.fullmatch(rf"({subj_re}) cetopariyañāṇena (.+)", lc):
            return f"{T.SUBJ_N[m.group(1)]} {self.narr1('cetopariyañāṇena ' + m.group(2))}"
        if m := re.fullmatch(rf"({subj_re}) (jhānā|maggā) vuṭṭhahitvā (.+)", lc):    # (1-01's frame, any subject)
            src = "tầng thiền" if m.group(2) == "jhānā" else "con đường"
            return f"{T.SUBJ_N[m.group(1)]} sau khi xuất khỏi {src} thì {self.narr1(m.group(3))}"
        if m := re.fullmatch(rf"(?:({subj_re}) )?(.+) garuṃ katvā (assādenti abhinanda(?:nti|ti))", lc):
            sj = T.SUBJ_N[m.group(1)] + " " if m.group(1) else ""             # (plural of 1-01's frame)
            return f"{sj}lấy {self.obj_list(m.group(2))} làm điều trân trọng mà thỏa thích, vui thích"
        if m := re.fullmatch(r"(.+?) assādenti,? abhinanda(?:nti|ti)", lc):
            return f"thỏa thích, vui thích {self.obj_list(m.group(1))}"
        if m := re.fullmatch(r"(.+) (ārabbha|garuṃ katvā) (.+) uppajja(?:ti|nti)", lc):
            how = "làm đối tượng" if m.group(2) == "ārabbha" else "làm điều trân trọng"
            return f"lấy {self.obj_list(m.group(1))} {how} mà {self.nom_vi(m.group(3))} sinh khởi"
        try:
            return self.orig["narr_clause1"](lc)
        except Exception as e:                           # noqa: BLE001
            if type(e).__name__ != "Unplaced":
                raise
            f = self.frag_vi(lc)
            if f is None:
                raise
            return f

    def frag_vi(self, lc):
        """A cut fragment of a narrative (text before / after a «…pe…»), as written; None if not one. The Vietnamese
        verb that stands before its object is kept with the object («nhìn thấy rõ mắt là vô thường…»)."""
        T = self.T

        def tryf(fn):
            try:
                return fn()
            except Exception as e:                       # noqa: BLE001
                if type(e).__name__ != "Unplaced":
                    raise
                return None

        if lc in self.frag:
            return self.frag[lc]
        subj_re = "|".join(sorted(map(re.escape, T.SUBJ_N), key=len, reverse=True))
        if m := re.fullmatch(rf"(?:({subj_re}) )?(.+) aniccato", lc):
            sj = T.SUBJ_N[m.group(1)] + " " if m.group(1) else ""
            o = tryf(lambda: self.obj_list(m.group(2)))
            if o:
                return f"{sj}nhìn thấy rõ {o} là vô thường"
        if m := re.fullmatch(rf"({subj_re}) (.+)", lc):
            o = tryf(lambda: self.obj_list(m.group(2)))
            if o:                                          # «ariyā maggaṃ…pe…»: the cut verb is paccavekkhanti
                vv = "quán xét" if m.group(2).split("…")[0] in ("maggaṃ", "phalaṃ", "nibbānaṃ", "jhānaṃ", "gotrabhuṃ",
                                                                "vodānaṃ") else "nhìn thấy rõ"
                return f"{T.SUBJ_N[m.group(1)]} {vv} {o}"
        if m := re.fullmatch(r"(?:(.+) )?ārabbha (.+)", lc):
            nom = tryf(lambda: self.nom_vi(m.group(2)))
            obj = tryf(lambda: self.obj_list(m.group(1))) if m.group(1) else ""
            if nom and obj is not None:
                return f"lấy {obj + ' ' if obj else ''}làm đối tượng mà {nom}"
        if m := re.fullmatch(r"(.+) ārabbha", lc):                               # «vicikicchaṃ ārabbha…»
            o = tryf(lambda: self.obj_list(m.group(1)))
            if o:
                return f"lấy {o} làm đối tượng"
        if m := re.fullmatch(r"(.+) assāde(?:ti|nti)", lc):                      # «diṭṭhiṃ assādeti…»
            o = tryf(lambda: self.obj_list(m.group(1)))
            if o:
                return f"thỏa thích {o}"
        if m := re.fullmatch(r"(.+) niruddhe vipāko tadārammaṇatā", lc):
            o = tryf(lambda: self.obj_list(m.group(1)))
            if o:
                return f"khi {o} đã chấm dứt, {self.frag['vipāko tadārammaṇatā']}"
        o = tryf(lambda: self.obj_list(lc))
        if o:
            return o
        return None

    def narr_any(self, lc):
        """A clause, or a clause list cut by «…» (1-01's narr_clause without the capital handling)."""
        T = self.T
        try:
            return self.narr1(lc)
        except Exception as e:                           # noqa: BLE001 (Unplaced of the private instance)
            if type(e).__name__ != "Unplaced":
                raise
        for k in [i for i, ch in enumerate(lc) if ch == "…"]:
            left, right = lc[:k], lc[k + 1:].strip()
            if not right:
                continue
            try:
                return self.narr1(left) + PE + " " + self.narr_any(right)
            except Exception as e:                       # noqa: BLE001
                if type(e).__name__ != "Unplaced":
                    raise
        raise T.Unplaced(f"narrative clause {lc!r}")

    def protect(self, s):
        s = s.replace("dānaṃ datvā, sīlaṃ samādiyitvā, uposathakammaṃ katvā",
                      "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā")
        s = s.replace("jhānā vuṭṭhahitvā, maggā vuṭṭhahitvā, phalā vuṭṭhahitvā",
                      "jhānā vuṭṭhahitvā§maggā vuṭṭhahitvā§phalā vuṭṭhahitvā")
        s = re.sub(r"\{[^{}]*\}", lambda m: m.group(0).replace(", ", "§"), s)
        return s

    def tr_narrative(self, s):
        """1-01's tr_narrative (clauses at «, » / «; », final «.», trailing note) with the triplet protections: the
        dāna chain and the jhānā / maggā / phalā chain stay one clause, commas inside a variant or inside an object
        list before «upanissāya» do not split."""
        T = self.T
        s = self.protect(s)
        if m := re.fullmatch(r"(.+?) (\([^()]*\))(\.?)", s):
            note = T.INLINE_NOTES.get(m.group(2)) or T.note_vi(m.group(2))
            return self.tr_narrative(m.group(1)).rstrip(".") + " " + note + m.group(3)
        end = ""
        if s.endswith("…."):
            s, end = s[:-1], ""
        elif s.endswith("."):
            s, end = s[:-1], "."
        if "; " in s:                                 # sub-sentences first: a pañhā frame keeps its own commas
            subs = s.split("; ")
            return "; ".join(self.narr_sub(x) for x in subs) + end
        return self.narr_sub(s) + end

    def narr_sub(self, s):
        """One sub-sentence of a narrative (no «; »): a whole pañhā frame, or narrative clauses at «, » with a
        pañhā frame at the end («…, Xpaccayena paccayo» whose subject list may itself hold commas)."""
        T = self.T
        if re.search(r"\w+paccayena paccayo$", s):
            if not T.narrative_like(s):
                try:
                    return T.tr_panha(s)
                except Exception as e:                   # noqa: BLE001
                    if type(e).__name__ != "Unplaced":
                        raise
            cuts = [m.end() for m in re.finditer(r"(?:…|, )\s*", s)]
            for k in cuts:                                # leftmost start whose tail is one pañhā frame
                tail, head = s[k:], s[:k]
                if T.narrative_like(tail):
                    continue
                try:
                    tail_vi = T.tr_panha(tail)
                except Exception as e:                   # noqa: BLE001
                    if type(e).__name__ != "Unplaced":
                        raise
                    continue
                h = head.rstrip()
                if h.endswith("…"):
                    return self.narr_sub(h[:-1].rstrip()).rstrip() + PE + " " + tail_vi
                if h.endswith(","):
                    return self.narr_sub(h[:-1]) + ", " + tail_vi
        parts = re.split(r"(, )", s)
        merged = []                                   # «Mohaṃ, dukkhasahagataṃ kāyaviññāṇaṃ upanissāya …»
        for p in parts:
            if merged and len(merged) >= 2 and merged[-1] == ", " and " " not in merged[-2].strip() \
                    and low(merged[-2]) in T.ACC_OBJ and " upanissāya " in p:
                merged.pop()
                merged[-1] = merged[-1] + "§" + p
            else:
                merged.append(p)
        out = []
        for p in merged:
            if p in (", ", "; "):
                out.append(p)
            elif re.search(r"\w+paccayena paccayo$", p):
                out.append(T.tr_panha(p))
            else:
                out.append(T.narr_clause(p))
        return "".join(out)

    def tr_panha_body(self, s):
        T = self.T
        if " – " in s:
            a, b = s.split(" – ", 1)
            return self.tr_panha_body(a) + " – " + self.tr_panha_body(b)
        if s.endswith("…."):
            return self.tr_panha_body(s[:-2]).rstrip(".") + PE
        if "paccayena paccayo" not in s:
            try:
                return self.panha_np_only(s)
            except Exception as e:                       # noqa: BLE001
                if type(e).__name__ != "Unplaced":
                    raise
        try:
            return self.orig["tr_panha_body"](s)
        except Exception as e:                           # noqa: BLE001
            if type(e).__name__ != "Unplaced":
                raise
            if (m := re.fullmatch(r"(\w+) (.+)", s)) and low(m.group(1)) in T.SUBKIND:
                # a label without its dash («nānākkhaṇikā anupādinnupādāniyā cetanā …»), as 1-01's «purejātaṃ …»
                r = self._try(self.orig["tr_panha_body"], m.group(2))
                if r is not None:
                    lab = T.SUBKIND[low(m.group(1))]
                    return f"{cap(lab) if s[0].isupper() else lab}: {r}"
            return self.panha_loose(s)

    # --- abbreviated pañhā lines (the loose renderer: every piece between «…» / «, » / «; » in Pāli order) --------
    def _try(self, fn, *a):
        try:
            return fn(*a)
        except Exception as e:                           # noqa: BLE001
            if type(e).__name__ not in ("Unplaced", "KeyError"):
                raise
            return None

    def piece_vi(self, p):
        """One piece of an abbreviated pañhā line: a frame, a head, NPs (D with «cho»), labels, a count, a
        narrative clause or a cut fragment."""
        T = self.T
        p = p.strip()
        if not p:
            return ""
        lp = low(p)
        capital = p[:1].isupper()

        def C(x):
            return cap(x) if capital else x

        if m := re.fullmatch(r"(.+?) (\((?:[^()]|\([^()]*\))*\))", p):          # trailing note
            return self.piece_vi(m.group(1)) + " " + self.note_vi(m.group(2))
        if m := re.fullmatch(r"(.+?) (=\d+)", p):                               # a stray «=19» mark: kept as is
            self.fired["stray =N mark kept"] += 1
            return self.piece_vi(m.group(1)) + " " + m.group(2)
        if m := re.fullmatch(r"(\((?:[^()]|\([^()]*\))*\)) (.+)", p):           # leading note
            return self.note_vi(m.group(1)) + " " + self.piece_vi(m.group(2))
        if lp in self.frag:
            return C(self.frag[lp])
        if lp in S.PALI_NUM or lp in ("ekā", "tisso"):
            return f"có {num_any(T, lp)}"
        if T.PANHA_HEAD.match(p):
            r = self._try(self.tr_panha_line_sentence, p)
            if r is not None:
                return cap(r) if capital else low(r)
        if (lw := p.rsplit(" ", 1)[-1]) in T.COND and " " in p:     # «X Y purejāta…»: the condition word cut
            r = self._try(T.tr_panha, p + "paccayena paccayo")
            if r is not None:
                self.fired["cut condition word"] += 1
                return r
        if re.search(r"\w+paccayena paccayo$", p):
            r = self._try(T.tr_panha, p)
            if r is not None:
                return r
            m = re.fullmatch(r"(.*?)\s*(\w+)paccayena paccayo", p)                # D only: «làm điều kiện … cho D»
            words = re.findall(r"…|,|[^\s,…]+", m.group(1))
            ch = self._try(T.panha_chunks, words) if words else []
            if ch is not None and m.group(2) in T.COND and all(c[0] == "D" and c[3] == "np" for c in ch):
                ds = "".join((" và " if c[2] else ", ") * bool(k) + "cho " + c[1] for k, c in enumerate(ch))
                return C(f"làm điều kiện {S.instr(m.group(2))}" + (f" {ds}" if ds else ""))
        if all(low(w) in T.SUBKIND for w in p.split(" ")) and " " not in p:
            return T.labels_vi(p)
        ws = p.split(" ")
        if all(w in T.MODS or w in T.PREMODS for w in map(low, ws)):          # a modifier left before a cut
            return C(" ".join(T.PREMODS.get(low(w)) or T.MODS[low(w)] for w in ws))
        r = self._try(self.panha_np_only, p)
        if r is not None:
            return r
        words = re.findall(r"…|,|[^\s,…]+", p)
        ch = self._try(T.panha_chunks, words)
        if ch and all(c[3] == "np" and c[0] == "D" for c in ch):                # datives only
            return ", ".join("cho " + c[1] for c in ch)
        r = self._try(self.narr_any, lp)
        if r is not None:
            return C(r)
        raise T.Unplaced(f"loose piece {p!r}")

    def panha_loose(self, s):
        """An abbreviated pañhā sentence: pieces between «…», «, », «; » rendered one by one in Pāli order."""
        end = ""
        core = s.strip()
        if core.endswith("…."):
            core, end = core[:-2], PE
        elif core.endswith("…"):
            core, end = core[:-1], PE
        elif core.endswith("."):
            core, end = core[:-1], "."
        core = re.sub(r"\{[^{}]*\}", lambda m: m.group(0).replace(", ", "§"), core)
        out = ""
        for p in re.split(r"(…|, |; )", core):
            if p == "…":
                out = out.rstrip() + PE + " "
            elif p in (", ", "; "):
                out = out.rstrip() + p
            elif p.strip():
                v = self.piece_vi(p.replace("§", ", ") if "{" not in p else p)
                out += v + " "
        out = out.strip()
        if end == PE:
            out = out if out.endswith(PE) else out + PE
        elif end:
            out = out.rstrip(".") + end
        return out

    def head_loose(self, s):
        """A pañhā head «A … B» whose rest fits no 1-01 frame: the head, then the rest piece by piece."""
        T = self.T
        m = T.PANHA_HEAD.match(s)
        subj, obj = T.panha_head(m)
        rest = s[m.end():]
        if " – " in rest:                     # «… Xpaccayena paccayo… Ypaccayena paccayo – labels…»: the chain, then
            a, b = rest.split(" – ", 1)       # the explanation
            head = self._try(self.orig["tr_panha_line_sentence"], s[:m.end()] + a)
            if head is None and a.strip():
                head = self.head_loose(s[:m.end()] + a)
            if head is not None:
                return head + " – " + self.tr_panha_body(b)
        end = ""
        if rest.endswith("…."):
            rest, end = rest[:-2], PE
        elif rest.endswith("."):
            rest, end = rest[:-1], "."
        if mm := re.match(r" (\w+)paccayena paccayo", rest):
            T.need(mm.group(1) in T.COND, f"condition {mm.group(1)!r}")
            head = f"{subj} làm điều kiện {S.instr(mm.group(1))} {obj}"
            rest = rest[mm.end():]
        else:
            head = f"{subj} {obj}"
        if not rest:
            return head + end
        if rest.startswith(" – "):
            return head + " – " + self.tr_panha_body(rest[3:] + end)
        if rest.startswith(("; ", ", ")):                   # the explanation after «;» instead of the dash
            return head + rest[:2] + self.tr_panha_body(rest[2:] + end)
        if rest.startswith("…"):
            body = rest[1:].strip()
            if not body:
                return head + PE
            return head + PE + " " + self.panha_loose(body + (end if end != PE else "…"))
        body = rest.strip()
        labs = [x for x in re.split(r"…|, ", body) if x.strip()]
        if labs and all(low(x.strip()) in T.SUBKIND for x in labs):        # «… dhammassa sahajātaṃ… purejātaṃ.»
            out = re.sub(r"[^…, ]+", lambda mm: T.SUBKIND[low(mm.group(0))], body)
            return f"{head}: {out}{end}"
        return head + " " + self.panha_loose(body + (end if end != PE else "…"))

    def panha_np_only(self, s):
        """A pañhā sentence cut before its verb: «Hai khối cho một khối…» (NPs only; D takes «cho»)."""
        T = self.T
        end = ""
        core = s
        if core.endswith("…"):
            core, end = core[:-1], PE
        elif core.endswith("."):
            core, end = core[:-1], "."
        words = re.findall(r"\([^)]*\)|…|,|[^\s,…]+", core)
        chunks = T.panha_chunks(words)
        T.need(chunks and all(c[3] in ("np", "ell", "time") for c in chunks) and chunks[0][0] in ("N", "T"),
               f"np-only {s[:60]!r}")
        out, prev, run = "", None, []
        for case, vi, with_ca, kind in chunks:
            if kind == "ell":
                out = out.rstrip() + PE + " "
                prev = None
                continue
            if kind == "time":
                out += vi + (", " if [c[3] for c in chunks[chunks.index((case, vi, with_ca, kind)) + 1:]][:1] not in ([], ["ell"]) else "")
                continue
            piece = vi if case == "N" else "cho " + vi
            if prev == case == "N" and with_ca and run:
                out = out.rstrip()[:-len(T.join_items(run))]
                run.append(piece)
                out += T.join_items(run) + " "
            elif prev == case:
                out = out.rstrip() + (" và " if with_ca else ", ") + piece + " "
                run = []
            else:
                out += piece + " "
                run = [piece]
            prev = case
        out = out.strip()
        if end == PE:
            out = out if out.endswith(PE) else out + PE
        else:
            out += end
        return cap(out) if s[:1].isupper() else out

    def tr_panha_line_sentence(self, s):
        T = self.T
        r = self._try(self.orig["tr_panha_line_sentence"], s)
        if r is not None:
            return r
        if s.endswith("…."):
            r = self._try(self.orig["tr_panha_line_sentence"], s[:-2])
            if r is not None:
                return r + PE
        if m := re.fullmatch(r"(.+?) (\((?:[^()]|\([^()]*\))*\))(\.?)", s):
            note = T.INLINE_NOTES.get(m.group(2)) or T.note_vi(m.group(2))
            r = self._try(self.orig["tr_panha_line_sentence"], m.group(1))
            if r is None and T.PANHA_HEAD.match(m.group(1)):
                r = self.head_loose(m.group(1))
            if r is not None:
                return r + " " + note + m.group(3)
        if T.PANHA_HEAD.match(s):
            return self.head_loose(s)
        return self.orig["tr_panha_line_sentence"](s)

    def note_vi(self, n):
        T = self.T
        if n in T.NOTES:
            return T.NOTES[n]
        if n in T.INLINE_NOTES:
            return T.INLINE_NOTES[n]
        if (k := kusalattika_note(n)) is not None:
            return k
        inner = n[1:-1]
        if inner and T.is_abl_chain(inner):                     # (Atthipaccayā… natthipaccayā… …)
            return f"({self.flow(inner)})"
        if re.fullmatch(r"\(\d+\)", n):                         # a case count inside a sentence
            return n
        if m := re.fullmatch(r"\((\w+)vāropi (\w+)vāropi sadiso(\.?)\)", n):       # (Paṭiccavāropi … sadiso.)
            a, b = S.VARA[cap(m.group(1)) + "vāro"], S.VARA[cap(m.group(2)) + "vāro"]
            return f"({a} và {low(b)} cũng giống nhau{m.group(3)})"
        if (m := re.fullmatch(r"\((\w+) pañhā(\.?)\)", n)) and (low(m.group(1)) in S.PALI_NUM or
                                                                low(m.group(1)) == "ekā"):   # (Terasa pañhā)
            num = num_any(T, low(m.group(1)))
            return f"({cap(num) if m.group(1)[0].isupper() else num} câu hỏi{m.group(2)})"
        if m := re.fullmatch(r"\((\w+) idaṃ nānākaraṇaṃ(\.?)\)", n):             # (sahajāte idaṃ nānākaraṇaṃ)
            stem, neg = T.loc_word(m.group(1))
            t = f"trong {T.count_place(stem, neg)}, đây là điểm khác biệt{m.group(2)}"
            return f"({cap(t) if m.group(1)[0].isupper() else t})"
        if (m := re.fullmatch(r"\(([Nn]?\w+?)(?:paccaya)?sadisaṃ(\.?)\)", n)) and self._try(T.cond_heading_name,
                                                                                         m.group(1)):
            g = "Giống" if m.group(1)[0].isupper() else "giống"
            return f"({g} như {T.cond_heading_name(m.group(1))}{m.group(2)})"
        parts = re.split(r"(?<=\.) (?=[A-ZĀĪŪṬḌṆḶ])", inner)                  # several sentences in one note
        if len(parts) > 1:
            outs = []
            for p in parts:
                v = self.note_vi(f"({p})")
                outs.append(v[1:-1])
            return f"({' '.join(outs)})"
        return self.orig["note_vi"](n)

    # --- wrappers of 1-01 functions ------------------------------------------------------------------------------
    def tr_sentence(self, s, ctx):
        """1-01's tr_sentence; a sentence opening on the arising member («Vipāko ca … dhammā uppajjanti …») is a
        head too."""
        T = self.T
        try:
            return self.orig["tr_sentence"](s, ctx)
        except Exception as e:                           # noqa: BLE001
            if type(e).__name__ != "Unplaced":
                raise
            m = T.HEAD_TOK.match(s)
            if m and m.lastgroup == "NOM" and not ctx.get("panha"):
                r = self._try(self.flow, s)
                if r is not None:
                    return r
            raise

    def vara_clause(self, c):
        lc = low(c.strip())
        if lc in self.frag:
            v = self.frag[lc]
            return cap(v) if c.strip()[:1].isupper() else v
        return self.orig["vara_clause"](c)

    def panha_chunks(self, words):
        """1-01's chunker; a bare number dative cut before its noun («tiṇṇannaṃ…») stands alone («cho ba…»)."""
        ws = list(words)
        i = 0
        while i + 4 < len(ws):                          # «A ca B ca kāyassa / kabaḷīkāro» → one token «A§ca§B§ca»
            a, c1, b, c2, nxt = ws[i:i + 5]
            if c1 == c2 == "ca" and nxt in ("kāyassa", "kabaḷīkāro") and self.member_of(a) and self.member_of(b):
                ws[i:i + 4] = [f"{low(a)}§ca§{b}§ca"]
            i += 1
        out = []
        for i, w in enumerate(ws):
            cut = i + 1 == len(ws) or ws[i + 1] in ("…", ",")
            if w in ("tiṇṇannaṃ", "dvinnaṃ", "ekassa") and cut:
                out.append(w + "§")
            elif low(w) in ("paṭhamassa", "dutiyassa", "tatiyassa", "catutthassa") and cut and i > 0:
                # «paṭhamassa jhānassa parikammaṃ paṭhamassa…»: the ordinal cut from its noun takes the noun of the
                # same pair (jhāna / magga), rendered as meant
                prev = " ".join(ws[max(0, i - 3):i])
                noun = "jhānassa" if "jhān" in prev else "maggassa" if "magg" in prev else None
                out.append(w)
                if noun:
                    out.append(noun)
                    self.fired["cut ordinal + noun"] += 1
            else:
                out.append(w)
        return self.orig["panha_chunks"](out)

    def tr_panha(self, s):
        """1-01's tr_panha; a variant {…} after a word stays after that word's Vietnamese."""
        T = self.T
        if "{" not in s:
            return self.orig["tr_panha"](s)
        m = re.search(r"(\S+) (\{[^{}]*\})", s)
        word, var_ = m.group(1), m.group(2)
        plain = s[:m.start(2) - 1] + s[m.end(2):]
        out = self.orig["tr_panha"](plain)
        vi = T.PLEX.get(low(word), (None, None))[1]
        T.need(vi and out.count(vi) == 1, f"variant place {s[:60]!r}")
        return out.replace(vi, f"{vi} {S.variant(var_.replace('§', ', '))}", 1)

    def heading_core(self, t):
        T = self.T
        if t.endswith(".") and not t.endswith(".)"):
            return self.heading_core(t[:-1]) + "."
        if m := re.fullmatch(r"Ghaṭanā(?: (\(\d+\)))?", t):
            return "Kết hợp" + (f" {m.group(1)}" if m.group(1) else "")
        if m := re.fullmatch(r"(\w+?)ādisabhāgaṃ", t):
            return f"Phần tương hợp với {T.cond_heading_name(m.group(1))} và các điều kiện khác"
        if (m := re.fullmatch(r"(\w+?)(?:paccaya)?mūlakaṃ", t)) and t not in S.HEADINGS:
            return f"Chuỗi khởi đầu bằng {T.cond_heading_name(m.group(1))}"
        return self.orig["heading_core"](t)

    def closing_vi(self, s):
        return self.orig["closing_vi"](s)

    # --- build ---------------------------------------------------------------------------------------------------
    def tr_line(self, p, ctx):
        return self.T.tr_line(p, ctx)

    def build(self, name):
        T = self.T
        segs = S.segments_of(name)
        res, lineno, panha, errors = [], 0, False, []
        for seg in segs:
            bid = re.search(r"\^\S+$", seg[-1]).group(0)
            outseg = []
            for ln in seg:
                lineno += 1
                if ln.startswith("#") and "*Pañhāvāro*" in ln:
                    panha = True
                try:
                    outseg.append(self.tr_line(ln, {"bid": bid, "panha": panha}))
                except Exception as e:                   # noqa: BLE001
                    if type(e).__name__ not in ("Unplaced", "KeyError"):
                        raise
                    errors.append((lineno, bid, f"{type(e).__name__}: {e}"))
                    outseg.append("<<ERR>>")
            res.append(outseg)
        return res, errors

    def check_extra(self, segs):
        self.T.check_extra(segs)
        probs = []
        for k, ln in enumerate((x for s in segs for x in s), 1):
            body = re.sub(r" ?\[[^\]]*\]", "", re.sub(r"\^\S+$", "", ln))
            for bad in ("_", "§", "<<ERR>>", "cho cho", " ,", "… ,", "với tâm với"):
                if bad in body:
                    probs.append(f"line {k}: {bad!r}")
            if re.search(r"\b(?:vedanā|sampayutt|cittena|vipāk|sahagat|ārabbha|upanissāya)\w*", body):
                probs.append(f"line {k}: Pāli word left: {body[:80]!r}")
        assert not probs, "\n".join(probs[:40])

    def show(self, name, a, b):
        pl = [x for x in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines() if x.strip()]
        first = next(i for i, x in enumerate(pl, 1) if x.startswith("#") and "*Pañhāvāro*" in x)
        for k in range(int(a), int(b) + 1):
            print(f"[{k}] PI: {pl[k - 1]}")
            try:
                print(f"[{k}] VI: {self.tr_line(pl[k - 1], {'panha': k >= first})}")
            except Exception as e:                       # noqa: BLE001
                print(f"[{k}] ERR: {type(e).__name__}: {e}")

    def run(self, name, adh_dir, notes_path, notes_fn, reused=()):
        if len(sys.argv) > 1 and sys.argv[1] == "--show":
            self.show(name, *sys.argv[2:4])
            return
        segs, errors = self.build(name)
        if errors:
            c = collections.Counter(e[2][:110] for e in errors)
            ex = {}
            for e in errors:
                ex.setdefault(e[2][:110], e[0])
            for k, v in c.most_common(80):
                print(v, f"[line {ex[k]}]", k)
            print(len(errors), "unplaced lines")
            sys.exit(1)
        check_reused(reused)
        S.check_against_pali(name, segs)
        self.check_extra(segs)
        S.write(name, segs)
        adh = RAILS_DIR / adh_dir
        adh.mkdir(exist_ok=True)
        (adh / name).write_text(S.render(segs), encoding="utf-8", newline="\n")
        print("wrote", adh / name)
        notes_path.write_text(unicodedata.normalize("NFC", notes_fn(self)), encoding="utf-8", newline="\n")
        print("wrote", notes_path)
        print("slips fired:", dict(self.fired))


def generic_notes(E, name, title, vocab, extra, reused=()):
    """notes-rails-<N>.md for a later triplet chapter: members, the vāra heads and the Pañhāvāra frame with them,
    every new string of the chapter's vocab, its headings, notes and slips; extra = [(section, [(pāli, vi)])]."""
    T = E.T
    out = [f"# pi-7 rails {title}: triplet members and new strings", "",
           f"Generated by build_rails_{name[:4]}_vi.py (do not edit by hand). Format: Pāli = tiếng Việt. Every frame is "
           "1-01's and every triplet slot is 1-02's (build_rails_1-02_vi.Triplet, importlib, read-only); this file "
           "lists the members and the chapter's own strings."]

    def row(p, v):
        out.append(f"{p} = {v}")

    def h(t):
        out.extend(["", f"## {t}", ""])

    h("Members")
    for mb in E.members:
        row(f"{mb.pali}a- (member)", mb.vi)
    m0, m1 = E.members[0], E.members[-1]
    cap0 = m0.tok[0].upper() + m0.tok[1:]
    for verb in T.VARA_LEAD:
        p = f"{cap0}aṃ dhammaṃ {verb} {m1.tok}o dhammo uppajjati hetupaccayā"
        row(p.replace("_", " "), E.flow(p))
    p = f"{cap0}o dhammo {m1.tok}assa dhammassa hetupaccayena paccayo."
    row(p.replace("_", " "), T.tr_panha_line_sentence(p))
    row(f"{m0.tok}aṃ ekaṃ khandhaṃ paṭicca tayo khandhā".replace("_", " "),
        T.vara_clause(f"{m0.tok}aṃ ekaṃ khandhaṃ paṭicca tayo khandhā"))
    row(f"{m0.tok}ena cittena".replace("_", " "), E.with_mind(m0.key))
    row(f"{m0.tok}ādhipati".replace("_", " "), T.PLEX[f"{m0.tok}ādhipati"][1])
    labels = {"PREMODS": "modifier joined with «, »", "MODS": "modifier", "NOUNS": "noun", "FIXED_NP": "noun phrase",
              "TIME": "time / place", "ACC_OBJ": "narrative object", "NOMS": "narrative subject",
              "SUBJ_N": "subject", "CLAUSES": "clause", "VP": "verb phrase", "SUBKIND": "sub-kind",
              "INLINE_NOTES": "note", "NOTES": "note", "CLOSING": "closing", "HEADINGS": "heading", "EXACT": "sentence"}
    h("New strings of the chapter")
    for key in ("PREMODS", "MODS", "NOUNS", "FIXED_NP", "TIME", "PLEX", "ACC_OBJ", "NOMS", "SUBJ_N", "CLAUSES", "VP",
                "SUBKIND", "HEADINGS", "CLOSING", "INLINE_NOTES", "NOTES", "EXACT"):
        for k, v in vocab.get(key, {}).items():
            if key == "PLEX":
                row(f"{k.replace('_', ' ')} ({v[0]})", v[1])
            elif key == "NOUNS":
                row(f"{k} (noun)", v[0].replace("{M}", ""))
            else:
                row(f"{k.replace('_', ' ')} ({labels[key]})", v)
    for sec, rows in extra:
        h(sec)
        for p, v in rows:
            row(p, v)
    h("Headings (every heading of the chapter)")
    seen = set()
    for ln in (x for x in (S.PALI_DIR / name).read_text(encoding="utf-8").splitlines() if x.startswith("#")):
        t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
        if t not in seen:
            seen.add(t)
            row(t, T.heading_vi(t))
    h("Pāli slips and spacing read as meant (the Pāli file is unchanged)")
    for a, b, note in vocab.get("SLIPS", []):
        row(f"/{a}/ → {b}", note)
    row("1-01 SLIPS and 1-02's negated-run expansion", "applied unchanged where they occur")
    if reused:
        h("Reuse from pi-1 … pi-6 (asserted)")
        for p, v, b in reused:
            row(f"{p} (pi-{b})", v)
    out.append("")
    return "\n".join(out)


def check_reused(reused):
    texts = S.rails_texts()
    bad = [(p, v, b) for p, v, b in reused if unicodedata.normalize("NFC", v).lower() not in texts[b]]
    assert not bad, "reused strings not found in their rails: " + repr(bad)


# =================================================================================================================
# Chapter 1-02-vedanattika
# =================================================================================================================
NAME = "1-02-vedanattika.md"
MEMBERS = [
    Member("sukha", "sukhāya vedanāya sampayutt", "gắn liền với cảm giác dễ chịu"),
    Member("dukkha", "dukkhāya vedanāya sampayutt", "gắn liền với cảm giác khó chịu"),
    Member("adukkhamasukha", "adukkhamasukhāya vedanāya sampayutt",
           "gắn liền với cảm giác không khó chịu cũng không dễ chịu"),
]
KAYA_SUKHA = "thức qua thân có sự dễ chịu đi kèm"       # sukhasahagataṃ kāyaviññāṇaṃ (with body-consciousness)
KAYA_DUKKHA = "thức qua thân có sự khó chịu đi kèm"     # dukkhasahagataṃ kāyaviññāṇaṃ
T0 = T1                                                  # 1-01 names used below (pristine)
VOCAB = {
    "SLIPS": [
        (r"Adhipati-sahajātaṃ-", "Adhipati-sahajāta-", "slip sahajātaṃ- in a run = sahajāta- (^7-U245)"),
        (r"paccayo,…", "paccayo…", "stray comma before … dropped (^7-3-83)"),
        (r"avigatanti dve hetu-adhipati-", "avigatanti dve. Hetu-adhipati-",
         "missing full stop between two runs (^7-3-65), rendered as meant"),
    ],
    "PREMODS": {"dukkhasahagataṃ": "có sự khó chịu đi kèm", "sukhasahagataṃ": "có sự dễ chịu đi kèm",
                "kāyaviññāṇasahagataṃ": "có thức qua thân đi kèm", "catuviññāṇasahagataṃ": "có bốn loại thức đi kèm",
                "vipāko": "là quả của nghiệp"},
    "FIXED_NP": {"sukhasahagataṃ kāyaviññāṇaṃ": KAYA_SUKHA, "dukkhasahagataṃ kāyaviññāṇaṃ": KAYA_DUKKHA},
    "PLEX": {
        "sukhasahagataṃ kāyaviññāṇaṃ": ("N", KAYA_SUKHA), "dukkhasahagataṃ kāyaviññāṇaṃ": ("N", KAYA_DUKKHA),
        "sukhasahagatassa kāyaviññāṇassa": ("D", KAYA_SUKHA), "dukkhasahagatassa kāyaviññāṇassa": ("D", KAYA_DUKKHA),
    },
    "ACC_OBJ": {"sukhasahagataṃ kāyaviññāṇaṃ": KAYA_SUKHA, "dukkhasahagataṃ kāyaviññāṇaṃ": KAYA_DUKKHA},
    "HEADINGS": {"Vedanāttikaṃ": "Bộ ba về cảm giác"},
    "CLOSING": {"Vedanāttikaṃ niṭṭhitaṃ.": "Bộ ba về cảm giác đã hoàn tất."},
    "INLINE_NOTES": {
        "(adhipatiyā paṭisandhi natthi)": f"(trong {T0.count_place('adhipati', False)} không có sự kết nối tái sinh)",
        "(nādhipati paripuṇṇaṃ paṭisandhikaṃ)": f"({T0.name_of('adhipati', True)} đầy đủ, có sự kết nối tái sinh)",
        "(napacchājātampi naāsevanampi paripuṇṇaṃ paṭisandhikaṃ)":
            f"({T0.name_of('pacchājāta', True)} và {T0.name_of('āsevana', True)} cũng đầy đủ, có sự kết nối tái sinh)",
        "(aññamaññampi nissayampi sahajātapaccayasadisaṃ)":
            f"({S.cname('aññamañña')} và {S.cname('nissaya')} cũng giống như {S.cname('sahajāta')})",
        '(saddhāpañcamakesu "mānaṃ jappeti, diṭṭhiṃ gaṇhātī"ti kātabbaṃ, avasesesu na kātabbaṃ)':
            "(ở năm mục khởi đầu bằng niềm tin thì “nuôi dưỡng sự kiêu mạn, chấp giữ quan điểm” nên được làm, "
            "ở các mục còn lại thì không nên được làm)",
    },
    "NOTES": {
        "(Dukkhāya_vedanāya_sampayuttapaṭisandhi na labbhati.)":
            "(Sự kết nối tái sinh gắn liền với cảm giác khó chịu không thể có.)",
    },
}
CUT_VIPAKA = ("Adukkhamasukhāya vedanāya… vipāko adukkhamasukhāya_vedanāya_sampayutto eko khandho dvinnaṃ "
              "khandhānaṃ… paṭisandhikkhaṇe….")
REUSED = [   # (Pāli, Vietnamese, book): strings taken unchanged from the pi-1 … pi-6 rails (asserted)
    ("sukhāya vedanāya sampayuttā dhammā", "gắn liền với cảm giác dễ chịu", "1"),
    ("dukkhāya vedanāya sampayuttā dhammā", "gắn liền với cảm giác khó chịu", "1"),
    ("adukkhamasukhāya vedanāya sampayuttā dhammā", "gắn liền với cảm giác không khó chịu cũng không dễ chịu", "1"),
]


def make_engine():
    E = Triplet("1-02", MEMBERS, VOCAB)
    T = E.T
    T.EXACT["Paṭisandhikkhaṇe…."] = "Khoảnh khắc kết nối tái sinh…"
    T.EXACT[CUT_VIPAKA] = (f"Với cảm giác không khó chịu cũng không dễ chịu… "
                           f"một khối là quả của nghiệp, {MEMBERS[2].vi} cho hai khối… khoảnh khắc kết nối tái sinh…")
    return E


NOTES_MD = RAILS_DIR / "notes-rails-1-02.md"


def notes_md(E):
    T = E.T
    out = []

    def row(p, v):
        out.append(f"{p} = {v}")

    def h(t):
        out.extend(["", f"## {t}", ""])

    out += ["# pi-7 rails 1-02-vedanattika: the triplet-member slots (setter for 1-02 … 2-17)", "",
            "Generated by build_rails_1-02_vi.py (do not edit by hand). Format: Pāli = tiếng Việt. Every body frame "
            "is 1-01's (build_rails_1-01_vi, read-only, a private importlib instance per chapter); this file sets "
            "only the triplet-member slots and the new strings of the vedanā triplet.",
            "",
            "Later triplet chapters: `TR = importlib (spec_from_file_location) of rails\\build_rails_1-02_vi.py`; "
            "`E = TR.Triplet(tag, [TR.Member(key, pali_stem, vi), …], vocab)`; `E.run(name, 'adh-<N>', notes_path, "
            "notes_fn, reused)`. Exposed: Member, Triplet (cat, cats, vara_head, vara_question, np, panha_frame, "
            "with_mind, members_in, member_of, vi_of, flow, np_simple, narr1, tr_narrative, tr_panha_body, "
            "panha_np_only, note_vi, heading_core, build, run), kusalattika_note, GANANA_VI, ENDINGS, load_t1, "
            "check_reused. vocab keys: SLIPS, PREMODS, MODS, NOUNS, NOUN_CASE, FIXED_NP, TIME, PLEX, ACC_OBJ, NOMS, "
            "SUBJ_N, CLAUSES, VP, SUBKIND, NOTES, INLINE_NOTES, CLOSING, HEADINGS, EXACT."]
    h("The triplet-member slot pattern")
    row("member (Pāli stem + case ending) after a noun", "«noun + member predicate»: «một khối gắn liền với cảm giác "
        "dễ chịu»")
    row("Xaṃ dhammaṃ / Xo dhammo / Xassa dhammassa (category)", "«hiện tượng X» (cat)")
    row("Xañca Yañca dhammaṃ / Xo ca Yo ca dhammā", "«hiện tượng X và hiện tượng Y» (cats)")
    for mb in E.members:
        row(f"{mb.pali}a- (member)", mb.vi)
    sk, dk, ak = (m.key for m in E.members)
    m0 = E.members[0]
    for verb in T.VARA_LEAD:
        p = f"Sukhāya vedanāya sampayuttaṃ dhammaṃ {verb} sukhāya vedanāya sampayutto dhammo uppajjati hetupaccayā"
        row(p, E.flow(E.norm_pali(p)))
    p = "Siyā sukhāya vedanāya sampayuttaṃ dhammaṃ paṭicca dukkhāya vedanāya sampayutto dhammo uppajjeyya hetupaccayā."
    row(p + " (pattern)", E.vara_question([sk], "paṭicca", [dk], "hetu"))
    for c in ("sukhāya vedanāya sampayuttaṃ ekaṃ khandhaṃ paṭicca dve khandhā",
              "dve khandhe paṭicca eko khandho",
              "sukhāya vedanāya sampayutte khandhe paṭicca sukhāya vedanāya sampayuttā cetanā",
              "ahetukaṃ sukhāya vedanāya sampayuttaṃ ekaṃ khandhaṃ paṭicca dve khandhā",
              "dukkhasahagataṃ kāyaviññāṇasahagataṃ ekaṃ khandhaṃ paṭicca dve khandhā",
              "sukhasahagataṃ kāyaviññāṇasahagataṃ ekaṃ khandhaṃ paṭicca dve khandhā",
              "catuviññāṇasahagataṃ ekaṃ khandhaṃ paṭicca dve khandhā",
              "arūpe adukkhamasukhāya vedanāya sampayuttaṃ ekaṃ khandhaṃ paṭicca dve khandhā",
              "sukhāya vedanāya sampayuttaṃ ekaṃ khandhaṃ sampayuttā dve khandhā"):
        row(c, T.vara_clause(E.norm_pali(c)))
    for s in ("Sukhāya vedanāya sampayutto dhammo sukhāya vedanāya sampayuttassa dhammassa hetupaccayena paccayo – "
              "sukhāya vedanāya sampayuttā hetū sampayuttakānaṃ khandhānaṃ hetupaccayena paccayo.",
              "Sukhāya vedanāya sampayutto dhammo dukkhāya vedanāya sampayuttassa dhammassa ārammaṇapaccayena paccayo.",
              "Sahajātādhipati – sukhāya vedanāya sampayuttādhipati sampayuttakānaṃ khandhānaṃ adhipatipaccayena "
              "paccayo.",
              "Nānākkhaṇikā – sukhāya vedanāya sampayuttā cetanā vipākānaṃ dukkhāya vedanāya sampayuttakānaṃ "
              "khandhānaṃ kammapaccayena paccayo.",
              "Vipāko sukhāya vedanāya sampayutto eko khandho dvinnaṃ khandhānaṃ vipākapaccayena paccayo."):
        row(s, T.tr_panha_line_sentence(E.norm_pali(s)))
    row("Xena cittena (instrumental: the mind of a narrative)", f"«{E.with_mind(sk)}» (before the verb it qualifies)")
    h("Pañhā narratives with the members")
    for s in ("sukhāya vedanāya sampayuttena cittena dānaṃ datvā, sīlaṃ samādiyitvā, uposathakammaṃ katvā sukhāya "
              "vedanāya sampayuttena cittena paccavekkhati.",
              "Sukhāya vedanāya sampayuttā jhānā vuṭṭhahitvā, maggā vuṭṭhahitvā, phalā vuṭṭhahitvā sukhāya vedanāya "
              "sampayuttena cittena paccavekkhati.",
              "Ariyā sukhāya vedanāya sampayuttena cittena sukhāya vedanāya sampayutte pahīne kilese paccavekkhanti, "
              "vikkhambhite kilese paccavekkhanti, pubbe samudāciṇṇe kilese jānanti.",
              "Sukhāya vedanāya sampayutte khandhe sukhāya vedanāya sampayuttena cittena aniccato dukkhato anattato "
              "vipassati, assādeti abhinandati; taṃ ārabbha sukhāya vedanāya sampayutto rāgo uppajjati, diṭṭhi "
              "uppajjati; sukhāya vedanāya sampayutte khandhe ārabbha sukhāya vedanāya sampayuttā khandhā uppajjanti.",
              "Sukhāya vedanāya sampayutte jhāne parihīne vippaṭisārissa domanassaṃ uppajjati.",
              "cetopariyañāṇena sukhāya vedanāya sampayuttacittasamaṅgissa cittaṃ jānāti.",
              "Sukhāya vedanāya sampayutte khandhe sukhāya vedanāya sampayuttena cittena garuṃ katvā assādeti "
              "abhinandati; taṃ garuṃ katvā sukhāya vedanāya sampayutto rāgo uppajjati, diṭṭhi uppajjati.",
              "sukhāya vedanāya sampayuttaṃ saddhaṃ upanissāya sukhāya vedanāya sampayuttena cittena dānaṃ deti, "
              "sīlaṃ samādiyati, uposathakammaṃ karoti, sukhāya vedanāya sampayuttaṃ jhānaṃ uppādeti.",
              "Mohaṃ, dukkhasahagataṃ kāyaviññāṇaṃ upanissāya pāṇaṃ hanati.",
              "dosaṃ ārabbha doso uppajjati, moho uppajjati."):
        row(s, T.tr_narrative(E.norm_pali(s)))
    h("New noun phrases and words (pañhā)")
    for k, (c, v) in E.vocab["PLEX"].items():
        if "§" not in k:
            row(f"{k} ({c.rstrip('+')})", v)
    for k, v in VOCAB["PREMODS"].items():
        row(f"{k} (modifier, joined with «, »)", v)
    for k, v in {**E.vocab["SUBJ_N"], **E.vocab["CLAUSES"], **E.vocab["VP"], **E.vocab["FRAG"]}.items():
        row(k, v)
    row("sukhāya vedanāya sampayuttādhipati (N, termbase «yếu tố chủ đạo gắn liền»)",
        T.PLEX[f"{m0.tok}ādhipati"][1])
    h("Headings, notes, closings")
    seen = {}
    for ln in (x for x in (S.PALI_DIR / NAME).read_text(encoding="utf-8").splitlines() if x.startswith("#")):
        t = re.sub(r" \^\S+$", "", ln).split(" ", 1)[1].strip("*")
        if t not in seen:
            seen[t] = T.heading_vi(t)
            row(t, seen[t])
    for k, v in {**VOCAB["INLINE_NOTES"], **VOCAB["NOTES"], **VOCAB["CLOSING"]}.items():
        row(k.replace("_", " "), v)
    for n in ("(Yathā kusalattikassa paccayagaṇanā, evaṃ vitthāretabbā)", "(Yathā kusalattikaṃ, evaṃ gaṇetabbaṃ.)",
              "(Yathā kusalattikassa paccanīyagaṇanā gaṇitā, evaṃ idampi asammuyhantena sabbaṃ mūlakaṃ gaṇetabbaṃ "
              "{gahetabbaṃ (syā.)}.)",
              "(Yathā kusalattikassa anulomapaccanīyagaṇanā sajjhāyamaggena gaṇitā, evaṃ idampi gaṇetabbaṃ.)",
              "(Yathā kusalattikassa paccanīyānulomagaṇanā sajjhāyamaggena gaṇitā, evaṃ gaṇetabbaṃ.)"):
        row(n + " (kusalattika_note)", kusalattika_note(n))
    row("(Atthipaccayā… natthipaccayā… vigatapaccayā… avigatapaccayā…pe….)",
        E.note_vi(E.norm_pali("(Atthipaccayā… natthipaccayā… vigatapaccayā… avigatapaccayā…pe….)")))
    row("Paṭisandhikkhaṇe…pe…. (a cut sentence)", T.EXACT["Paṭisandhikkhaṇe…."])
    row("Adukkhamasukhāya vedanāya…pe… vipāko adukkhamasukhāya vedanāya sampayutto eko khandho dvinnaṃ khandhānaṃ…pe… "
        "paṭisandhikkhaṇe…pe….", T.EXACT[CUT_VIPAKA])
    h("Pāli slips and spacing read as meant (the Pāli file is unchanged)")
    for a, b, note in VOCAB["SLIPS"]:
        row(f"/{a}/ → {b}", note)
    row("naārammaṇa-naadhipati-…-noatthipaccayā (^7-U265)", "one hyphenated word of negated conditions (hyphens missing "
        "in nasamanantaranasahajāta, navipākanaāhāra) = the ablatives «không do điều kiện …» one by one")
    row("1-01 SLIPS", "applied unchanged (spacing, …pe…, written-apart na-, stray space before a hyphen)")
    h("Suspected slips (translated as written)")
    row("^7-3-13 first line: Sukhāya … paṭicca dukkhāya vedanāya sampayutto dhammo … sukhasahagataṃ kāyaviññāṇa…",
        "the arising member is «dukkhāya» while the explanation is sukhasahagata (expected sukhāya)")
    row("^7-U251: Āhāra-sahajāta-aññamañña-nissaya-kamma-sampayutta-avigatanti tīṇi", "atthi missing in the run")
    row("^7-3-58 (1) / ^7-3-57 (1): Paṭisandhikkhaṇe…pe….", "a cut sentence rendered «Khoảnh khắc kết nối tái sinh…»")
    row("sukhasahagatassa kāyaviññāṇassa sukhāya … khandhānaṃ (^7-3-54, ^7-3-55)", "two datives with no «…» between: "
        "joined with «, » as 1-01's dative lists")
    h("Termbase notes (reported)")
    row("kusalākusalaṃ (N, pañhā)", "«tâm thiện và bất thiện» (termbase «thiện và bất thiện»; «tâm» made explicit as "
        "1-01 does for -kusalaṃ / -kiriyaṃ)")
    row("Ariyā", "«các bậc thánh» (termbase «bậc thánh», plural «các»)")
    row("dukkhasahagataṃ kāyaviññāṇasahagataṃ / sukhasahagataṃ … (one citta, both apply)", "joined with «, », not 1-01's "
        "either-or «hay»")
    row("Xena cittena", "«với tâm X» (termbase cittena «tâm»; «với» as 1-01's duṭṭhena cittena «với tâm độc ác»)")
    h("Reuse from pi-1 … pi-6 (asserted)")
    for p, v, b in REUSED:
        row(f"{p} (pi-{b})", v)
    out.append("")
    return "\n".join(out)


def main():
    E = make_engine()
    E.run(NAME, "adh-1-02", NOTES_MD, notes_md, REUSED)


if __name__ == "__main__":
    main()
