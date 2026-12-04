"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-13-atitattika (the past triplet).

Built on build_rails_1-02_vi (the triplet-member slots, importlib, read-only), which runs every body frame of
build_rails_1-01_vi in a private instance. This file gives the three members, the chapter's new strings and two
frames later chapters of this group import (2-14 … 2-17):

  * install_counts(E)   count lines with several locatives sharing one number («sahajāte aññamaññe nissaye ekaṃ»):
                        each locative keeps its count frame, joined with «, », the number once at the end
                        («trường hợp điều kiện cùng sinh, trường hợp điều kiện lẫn nhau, trường hợp điều kiện nương
                        tựa có một»)
  * SHARED              vocabulary (notes, fragments of the cut pañhā lines, the sampadā objects) for this group

usage: python -I -X utf8 -B build_rails_2-13_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-13_vi.py --show a b (debug)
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


TR = _load("build_rails_1-02_vi.py", "build_rails_1_02_vi")      # triplet-slot setter (read-only)
PE = S.PE
NAME = "2-13-atitattika.md"
TIME_VI = {"atīt": "thuộc quá khứ", "anāgat": "thuộc tương lai", "paccuppann": "thuộc hiện tại"}   # pi-1 rails
MEMBERS = [TR.Member(k, k, v) for k, v in TIME_VI.items()]


# ---------------------------------------------------------------------------------------------------------------
# Count lines: several locatives with one number
# ---------------------------------------------------------------------------------------------------------------
def install_counts(E):
    """Wrap the private 1-01 instance's tr_count: a run of count locatives written apart with one number after the
    last («sahajāte aññamaññe nissaye ekaṃ») becomes one item: each locative in its count frame, joined with «, »,
    the number once («trường hợp A, trường hợp B, trường hợp C có một»). Everything else is 1-01's tr_count."""
    T = E.T
    orig = T.tr_count
    TOK = re.compile(r"\([^()]*\)|[^\s,;…()]+|…")

    def tr_count(s):
        toks = [(m.group(0), m.start(), m.end()) for m in TOK.finditer(s)]
        groups, pieces, last, i = [], [], 0, 0
        while i < len(toks):
            t = toks[i][0].rstrip(".")
            if not T.is_loc(t) or (i + 1 < len(toks) and toks[i + 1][0].rstrip(".") in S.PALI_NUM):
                i += 1
                continue
            seq, j = [toks[i][0]], i + 1          # loc ( … | loc )* num
            while j < len(toks) and (toks[j][0] == "…" or T.is_loc(toks[j][0])):
                seq.append(toks[j][0])
                j += 1
            between = s[toks[i][1]:toks[j][1]] if j < len(toks) else ""
            if j < len(toks) and toks[j][0].rstrip(".") in S.PALI_NUM and seq[-1] != "…" \
                    and not re.search(r"[,;()]", between):
                n = toks[j][0].rstrip(".")
                vi = ""
                for w in seq:
                    if w == "…":
                        vi = vi.rstrip(", ") + PE + " "
                    else:
                        vi += T.count_place(*T.loc_word(w)) + ", "
                groups.append(vi.rstrip(", ") + f" có {T.num_vi(n)}")
                ph_end = toks[j][1] + len(n)
                pieces.append(s[last:toks[i][1]] + f"hetuyā {_PH[len(groups) - 1]}")
                last = ph_end
                E.fired["several locatives, one number"] += 1
                i = j + 1
            else:
                i += 1
        if not groups:
            return orig(s)
        out = orig("".join(pieces) + s[last:])          # 1-01's tr_count with a placeholder item per group
        for k, item in enumerate(groups):
            ph = f"{T.count_place('hetu', False)} có {T.num_vi(_PH[k])}"
            if out.count(ph) == 1:
                out = out.replace(ph, item, 1)
            else:
                T.need(out.count(cap1(ph)) == 1, f"count placeholder {s[:60]!r}")
                out = out.replace(cap1(ph), cap1(item), 1)
        return out

    T.tr_count = tr_count


_PH = ["tevīsati", "bāvīsati", "ekavīsati", "vīsati", "ekūnavīsati", "aṭṭhārasa", "sattarasa", "soḷasa"]   # placeholders


def cap1(x):
    return x[:1].upper() + x[1:]


# ---------------------------------------------------------------------------------------------------------------
# Shared vocabulary of this group (2-13 … 2-17)
# ---------------------------------------------------------------------------------------------------------------
SAMPADA = {"cakkhu": "mắt", "sota": "tai", "ghāna": "mũi", "jivhā": "lưỡi", "kāya": "thân", "vaṇṇa": "vẻ đẹp",
           "sadda": "âm thanh", "gandha": "mùi", "rasa": "vị", "phoṭṭhabba": "vật xúc chạm"}   # termbase X-sampadaṃ
GIFT2 = "sau khi bố thí, thọ trì giới hạnh"
SHARED = {
    "FRAG": {
        "dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ": TR.T1.GIFT,     # «… uposathakammaṃ…pe…» (cut before katvā)
        "dānaṃ datvā sīlaṃ samādiyitvā": GIFT2,
        "patthayamāno": "trong khi mong ước",
        "vicikicchā": "sự hoài nghi",                                   # «…, vicikicchā… uddhaccaṃ… domanassaṃ uppajjati»
        "uposathakammaṃ": "thực hành ngày trai giới",                   # «uposathakammaṃ…pe…» (cut before karoti)
    },
    "PREMODS": {"vipākaṃ": "là quả của nghiệp", "vipāko": "là quả của nghiệp", "vipākā": "là quả của nghiệp"},  # 1-04
    "NOTES": {
        "(evaṃ gaṇetabbaṃ)": "(nên đếm như vậy)",
        "(Evaṃ gaṇetabbaṃ.)": "(Nên đếm như vậy.)",
    },
    "INLINE_NOTES": {
        "(imesu padesu ekaṃyeva)": "(ở các thuật ngữ này chỉ có một)",
        "(evaṃ gaṇetabbaṃ)": "(nên đếm như vậy)",
    },
    "HEADINGS": {"Natthivigatāvigatapaccayā": TR.BASE_VOCAB["HEADINGS"]["Natthi-vigatāvigatapaccayā"]},
    "ACC_OBJ": {},
    "PLEX": {},
}
for _k, _v in SAMPADA.items():
    SHARED["ACC_OBJ"][f"{_k}sampadaṃ"] = f"sự thành tựu về {_v}"
    SHARED["PLEX"][f"{_k}sampadā"] = ("N", f"sự thành tựu về {_v}")


def merge(*vs):
    return TR.merge_vocab(vs[0], TR.merge_vocab(vs[1], vs[2]) if len(vs) > 2 else vs[1])


VOCAB = merge(SHARED, {
    "SLIPS": [
        (r"\bpaccuppano\b", "paccuppanno", "slip paccuppano = paccuppanno (^7-19-13)"),
        (r"dānaṃ deti sīlaṃ samādiyati", "dānaṃ deti, sīlaṃ samādiyati",
         "missing comma between dānaṃ deti and sīlaṃ samādiyati (^7-19-8), rendered as meant"),
        (r"phoṭṭhabbasampadaṃ…patthayamāno", "phoṭṭhabbasampadaṃ… patthayamāno",
         "missing space after … (^7-19-8)"),
        (r"ghānasampadaṃ jivhāsampadaṃ", "ghānasampadaṃ, jivhāsampadaṃ",
         "missing separator between ghānasampadaṃ and jivhāsampadaṃ (^7-19-8): a comma supplied, as meant"),
        (r"paññāya kāyikassa…", "paññāya, kāyikassa…", "missing comma between paññāya and kāyikassa (^7-19-8)"),
    ],
    "ACC_OBJ": {"paccuppannaṃ bhojanaṃ senāsanaṃ": "thức ăn, chỗ ở thuộc hiện tại"},
    "PLEX": {"kāyikassa": ("D", "sự dễ chịu nơi thân")},     # «kāyikassa…pe…» cut before sukhassa: as meant
    "HEADINGS": {"Atītattikaṃ": "Bộ ba về những gì thuộc quá khứ"},
    "CLOSING": {"Atītattikaṃ niṭṭhitaṃ.": "Bộ ba về những gì thuộc quá khứ đã hoàn tất."},
    "INLINE_NOTES": {
        "(uppannattike atthisadisaṃ)": f"(giống như {S.cname('atthi')} trong bộ ba về những gì đã sinh khởi)",
    },
})
REUSED = [
    ("atītā dhammā", "các hiện tượng thuộc quá khứ", "1"),
    ("anāgatā dhammā", "các hiện tượng thuộc tương lai", "1"),
    ("paccuppannā dhammā", "các hiện tượng thuộc hiện tại", "1"),
]
EXTRA = [
    ("Frames set here (imported by 2-14 … 2-17)", [
        ("sahajāte aññamaññe nissaye ekaṃ (several count locatives, one number; install_counts)",
         "trường hợp điều kiện cùng sinh, trường hợp điều kiện lẫn nhau, trường hợp điều kiện nương tựa có một"),
        ("dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ…pe… (cut before katvā)", TR.T1.GIFT + PE),
        ("dānaṃ datvā sīlaṃ samādiyitvā…pe…", GIFT2 + PE),
        ("X-sampadaṃ patthayamāno (narrative object + present participle)", "trong khi mong ước sự thành tựu về X"),
        ("anāgate khandhe patthayamāno dānaṃ deti", "trong khi mong ước các khối thuộc tương lai mà bố thí"),
        ("…, vipassanaṃ…pe… X upanissāya VP (^7-19-8)", "…, sự thấu suốt… nương tựa vào X mà VP (the cut object of "
         "the verb before, then a new clause)"),
        ("vicikicchā… uddhaccaṃ… domanassaṃ uppajjati", "sự hoài nghi… sự xao động… nỗi buồn sinh khởi"),
        ("Y…pe… X aniccato…pe… vipassati (first used in 2-14)", "Y… nhìn thấy rõ X là vô thường… (the verb before "
         "its last object, as 1-03's cut frame)"),
        ("X aniccato…pe… vipassati…pe… taṃ ārabbha … (2-14 ^7-20-22)", "X là vô thường… nhìn thấy rõ… lấy việc ấy làm "
         "đối tượng mà … (a second cut after the verb: the verb keeps its Pāli place)"),
        ("Ariyā Xe pahīne kilese paccavekkhanti (2-14)", "Các bậc thánh quán xét các phiền não X đã được dứt bỏ"),
        ("X garuṃ katvā…pe… (cut before the verb, 2-14)", "lấy X làm điều trân trọng…"),
        ("taṃ garuṃ katvā rāgo…pe… (2-15)", "lấy việc ấy làm điều trân trọng mà sự tham đắm…"),
        ("paro … (narrative subject, 2-15)", "người khác …; «paro X…pe… Y aniccato…pe… …» = «người khác nhìn thấy rõ "
         "X… Y là vô thường… …» (a subject: the verb right after it)"),
        ("X upanissāya with commas inside the object list (2-15 ^7-21-35)", "the commas kept inside «nương tựa vào A… "
         "B, C… D mà …»"),
    ]),
    ("Head and explanation frames (install_heads, first used in 2-15 … 2-17)", [
        ("… uppajjati anantarapaccayā, samanantarapaccayā, sahajātapaccayā – …", "… sinh khởi do điều kiện kế cận, do "
         "điều kiện kế cận liền ngay, do điều kiện cùng sinh – …"),
        ("… ārammaṇapaccayā (paṭiccavārasadisaṃ), cakkhāyatanaṃ paccayā …", "… do điều kiện đối tượng (giống như mục "
         "về sự tùy thuộc), lấy lĩnh vực mắt làm điều kiện …"),
        ("… sahajātapaccayā… (note) mahābhūte paccayā…pe… (note) aññamaññapaccayā…", "… do điều kiện cùng sinh… "
         "(…) lấy các yếu tố cơ bản làm điều kiện… (…) do điều kiện lẫn nhau…"),
        ("Paṭisandhikkhaṇe (paripuṇṇaṃ) ekaṃ mahābhūtaṃ…", "Khoảnh khắc kết nối tái sinh (đầy đủ), một yếu tố cơ bản…"),
        ("Āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… asaññasattānaṃ ekaṃ mahābhūtaṃ paṭicca… (a sentence opening on cut "
         "modifiers)", "Tùy thuộc vào một yếu tố cơ bản do dưỡng chất sinh ra… do thời tiết sinh ra… ở chúng sinh Vô "
         "Tưởng… (as 1-01 mid-sentence)"),
        ("… asaññasattānaṃ… cakkhāyatanaṃ… (cut modifiers before a cut object)", "… ở chúng sinh Vô Tưởng… lĩnh vực "
         "mắt…"),
        ("… asaññasattānaṃ…pe… nonatthipaccayā, novigatapaccayā.", "… ở chúng sinh Vô Tưởng… không do điều kiện vắng "
         "mặt, không do điều kiện đã mất đi."),
        ("Paṭisandhikkhaṇe…pe… napacchājātapaccayā… … – … (2-16)", "Khoảnh khắc kết nối tái sinh… không do điều kiện "
         "sinh sau… – …"),
        ("… tayo khandhā…pe… namaggapaccayā (note)… navippayuttapaccayā – … (two dashes, 2-16)", "… mà có ba khối… "
         "không do điều kiện con đường (…)… không do điều kiện không gắn liền – …"),
        ("pañcaviññāṇasahagataṃ ajjhattārammaṇaṃ ekaṃ…pe… (2-16)", "một khối có năm loại thức đi kèm, có đối tượng ở "
         "nơi bản thân… (the cut number takes «khối», as meant)"),
        ("X (note), navipākapaccayā (note), naāhārapaccayā – … (2-17)", "X (…), không do điều kiện quả của nghiệp (…), "
         "không do điều kiện dưỡng chất – …"),
        ("(note), namaggapaccayā… (…). (2-17)", "(…), không do điều kiện con đường… (…)."),
        ("loose pañhā line ending «… A Dat, Dat, … Xpaccayena paccayo»", "the last frame rendered whole: «… A làm điều "
         "kiện bằng điều kiện X cho …, cho …»"),
        ("Khoảnh khắc kết nối tái sinh,… (1-01 tr_panha / panha_np_only before a cut)", "Khoảnh khắc kết nối tái sinh… "
         "(no comma before «…», the Pāli has none)"),
    ]),
    ("Pāli read as meant (reported)", [
        ("paccuppannaṃ bhojanaṃ senāsanaṃ upanissāya (^7-19-8)", "«nương tựa vào thức ăn, chỗ ở thuộc hiện tại» "
         "(no comma between the two objects; the member after both)"),
        ("kāyikassa…pe… (^7-19-8, cut before sukhassa)", "«cho sự dễ chịu nơi thân…» (the cut word takes the noun of "
         "the list it opens, as 1-02's cut ordinal)"),
        ("ghānasampadaṃ jivhāsampadaṃ (^7-19-8)", "no separator: a comma supplied"),
    ]),
    ("Termbase gaps (filled from the sibling entries, reported)", [
        ("jivhāsampadaṃ / kāyasampadaṃ", "«sự thành tựu về lưỡi» / «sự thành tựu về thân» (as cakkhusampadaṃ «sự thành "
         "tựu về mắt»)"),
        ("cakkhusampadā / vaṇṇasampadā / phoṭṭhabbasampadā (N)", "as the accusative entries"),
        ("(imesu padesu ekaṃyeva) / (evaṃ gaṇetabbaṃ)", "«(ở các thuật ngữ này chỉ có một)» / «(nên đếm như vậy)» "
         "(padāni «thuật ngữ», gaṇetabbaṃ «nên đếm»)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-13.md"


def install_narr(E):
    """«X patthayamāno VP» = «trong khi mong ước X mà VP»; «X patthayamāno» = «trong khi mong ước X»."""
    T = E.T
    prev = E.narr1                                    # the bound 1-02 method

    def narr1(lc):
        if m := re.fullmatch(r"(vipassanaṃ|maggaṃ|abhiññaṃ|samāpattiṃ)… (\S+ \S+.* upanissāya .+)", lc):
            # «…, vipassanaṃ…pe… paccuppannaṃ bhojanaṃ senāsanaṃ upanissāya jhānaṃ uppādeti…»: the cut object of the
            # verb before, then a new «X upanissāya …» clause (not one object list)
            r = E._try(narr1, m.group(2))
            if r is not None:
                E.fired["cut object, then a new upanissāya clause"] += 1
                return f"{T.ACC_OBJ[m.group(1)]}{PE} {r}"
        subj_re = "|".join(sorted(map(re.escape, T.SUBJ_N), key=len, reverse=True))
        if m := re.fullmatch(rf"(?:({subj_re}) )?(.+) aniccato… vipassa(?:ti|nti)(?:…(?: (.+))?)?", lc):
            # «… Y… X aniccato…pe… vipassati»: «Y… nhìn thấy rõ X là vô thường…» (the verb before its last object, as
            # the cut frame of 1-03); with a second cut after the verb («vipassati…pe… taṃ ārabbha …») the verb keeps
            # its Pāli place: «X là vô thường… nhìn thấy rõ… …»
            items = [x.strip() for x in m.group(2).split("…")]
            pre = E._try(E.obj_list, "… ".join(items[:-1])) if len(items) > 1 else ""
            o = E._try(E.obj_list, items[-1])
            second = lc.endswith("…") or m.group(3) is not None
            rest = E._try(E.narr_any, m.group(3)) if m.group(3) else ""
            if o is not None and pre is not None and rest is not None:
                sj = T.SUBJ_N[m.group(1)] + " " if m.group(1) else ""
                lead_ = f"{pre}{PE} " if pre else ""
                if sj and not second:                   # a subject: the verb right after it (1-03's subject frame)
                    return f"{sj}nhìn thấy rõ {lead_}{o} là vô thường{PE}"
                if second:
                    E.fired["aniccato…pe… vipassati…pe…"] += 1
                    return f"{lead_}{sj}{o} là vô thường{PE} nhìn thấy rõ{PE}" + (f" {rest}" if rest else "")
                return f"{lead_}{sj}nhìn thấy rõ {o} là vô thường{PE}"
        if m := re.fullmatch(rf"({subj_re}) (\S+ (?:pahīne|vikkhambhite) kilese paccavekkha(?:ti|nti))", lc):
            r = E._try(prev, m.group(2))                # «Ariyā atītārammaṇe pahīne kilese paccavekkhanti»
            if r is not None:
                return f"{T.SUBJ_N[m.group(1)]} {r}"
        if m := re.fullmatch(r"(.+) garuṃ katvā", lc):  # «X garuṃ katvā…pe…» (cut before the verb)
            o = E._try(E.obj_list, m.group(1))
            if o is not None:
                return f"lấy {o} làm điều trân trọng"
        if (m := re.fullmatch(r"(.+) garuṃ katvā (\S+)", lc)) and m.group(2) in T.NOMS:   # «taṃ garuṃ katvā rāgo…pe…»
            o = E._try(E.obj_list, m.group(1))
            if o is not None:
                return f"lấy {o} làm điều trân trọng mà {T.NOMS[m.group(2)]}"
        if m := re.fullmatch(r"paro ((?:[^…]+… )*[^…]+) aniccato…(?: (.+))?", lc):
            # «paro X…pe… Y aniccato…pe… domanassaṃ uppajjati»: «người khác nhìn thấy rõ X… Y là vô thường… …»
            o = E._try(E.obj_list, m.group(1))
            rest = E._try(E.narr_any, m.group(2)) if m.group(2) else ""
            if o is not None and rest is not None:
                return f"{T.SUBJ_N['paro']} nhìn thấy rõ {o} là vô thường{PE}" + (f" {rest}" if rest else "")
        if m := re.fullmatch(r"paro (.+)", lc):        # «paro …» (2-15): the subject, then the clause
            r = E._try(E.narr_any, m.group(1))
            if r is not None:
                return f"{T.SUBJ_N['paro']} {r}"
        if m := re.fullmatch(r"(.+?) patthayamāno(?: (.+))?", lc):
            o = E._try(E.obj_list, m.group(1))
            if o is not None:
                if m.group(2) is None:
                    return f"trong khi mong ước {o}"
                return f"trong khi mong ước {o} mà {E.narr_any(m.group(2))}"
        return prev(lc)

    E.narr1 = narr1                                   # (instance attribute: every self.narr1 call takes it)
    T.narr_clause1 = narr1
    nl = T.narrative_like
    T.narrative_like = lambda core: nl(core) or "patthayamāno" in core


def install_heads(E):
    """Vāra heads and explanations of this group:
      * «… uppajjati anantarapaccayā, samanantarapaccayā, sahajātapaccayā – …»: the ablative chain with the Pāli's
        commas (1-01's flow reads «, » after an ablative as the start of the explanation)
      * a clause opening on a note («Paṭisandhikkhaṇe (paripuṇṇaṃ) ekaṃ mahābhūtaṃ…»): the note, then the clause
      * cut modifiers before an object of a cut verb («āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ… asaññasattānaṃ…
        cakkhāyatanaṃ…»): the modifiers stand alone, the object is its own fragment
      * ablatives resuming the head chain after the explanation («… asaññasattānaṃ…pe… nonatthipaccayā,
        novigatapaccayā.»)"""
    T = E.T
    for k, v in list(T.MODS.items()):         # a cut modifier opening a sentence («Āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ…
        T.MODS.setdefault(TR.cap(k), v)       # asaññasattānaṃ ekaṃ mahābhūtaṃ paṭicca…») joins the next, as in 1-01
    flow0 = E.flow

    def flow(p):
        if (m := re.fullmatch(r"(\S+)… ([a-zāīū]\w*paccayā(?:[\s…(].*)?)", p)) and low1(m.group(1)) in T.TIME:
            # «Paṭisandhikkhaṇe…pe… napacchājātapaccayā… …»: a cut time word, then the head chain resumes (2-16)
            E.fired["cut time word, then the chain"] += 1
            t = T.TIME[low1(m.group(1))]
            return f"{TR.cap(t) if m.group(1)[:1].isupper() else t}{PE} {low1(flow(m.group(2)))}"
        if (m := re.fullmatch(r"(.+?paccayā \([^()]*\)), (.+)", p)) and not re.match(r"[a-zāīū]\w*paccayā", m.group(2)):
            # «… uppajjati ārammaṇapaccayā (paṭiccavārasadisaṃ), cakkhāyatanaṃ paccayā …»: the explanation after the
            # note and «, » (no dash), as 1-01's «… kammapaccayā, akusalaṃ …»
            E.fired["explanation after a note and «, »"] += 1
            return flow(m.group(1)) + ", " + T.tr_expl(m.group(2))
        if (m := re.fullmatch(r"(.+? \([^()]*\)), ([a-zāīū]\w*paccayā.*)", p)) and not T.HEAD_TOK.match(p):
            # «Anidassanasappaṭighe mahābhūte paṭicca … upādārūpaṃ (note), navipākapaccayā (note), naāhārapaccayā»
            # (2-17): an explanation clause with its note, then the chain resumes after «, »
            E.fired["clause and note, then the chain"] += 1
            return f"{T.tr_expl(m.group(1))}, {low1(flow(m.group(2)))}"
        if m := re.fullmatch(r"(.+?\)) ((?![a-zāīū]\w*paccayā)\S+ .+?) (\([^()]*\)) ([a-zāīū]\w*paccayā(?:…|\s).*)", p):
            # «… sahajātapaccayā… (note) mahābhūte paccayā…pe… (note) aññamaññapaccayā… …»: a clause between two
            # notes inside the chain (1-02's «… (note) Xpaccayā…» resumption, after a note instead of a cut)
            E.fired["clause between notes in a chain"] += 1
            note = T.INLINE_NOTES.get(m.group(3)) or E.note_vi(m.group(3))
            return f"{flow(m.group(1))} {T.tr_expl(m.group(2))} {note} {low1(flow(m.group(4)))}"
        parts = re.split(r"(?<=paccayā), (?=[a-zāīū]\w*paccayā(?:[\s….,;(]|$))|(?<=\)), (?=[a-zāīū]\w*paccayā)", p)
        if len(parts) == 1:
            return flow0(p)
        E.fired["ablatives joined by «, » in a head"] += 1
        out = flow0(parts[0])
        for x in parts[1:]:
            out += ", " + low1(flow0(x))
        return out

    E.flow = flow
    T.flow = flow
    vc0 = T.vara_clause

    def vara_clause(c):
        cs = c.strip()
        if (m := re.fullmatch(r"(\S+) (\([^()]*\)) (.+)", low1(cs))) and m.group(1) in T.TIME:
            # «Paṭisandhikkhaṇe (paripuṇṇaṃ) ekaṃ mahābhūtaṃ…»: «Khoảnh khắc kết nối tái sinh (đầy đủ), …»
            note = T.INLINE_NOTES.get(m.group(2)) or E.note_vi(m.group(2))
            r = f"{T.TIME[m.group(1)]} {note}, {vara_clause(m.group(3))}"
            return TR.cap(r) if cs[:1].isupper() else r
        if m := re.fullmatch(r"(\([^()]*\)) (.+)", cs):
            note = T.INLINE_NOTES.get(m.group(1)) or E.note_vi(m.group(1))
            return f"{note} {vara_clause(m.group(2))}"
        ws = cs.split(" ")
        if len(ws) > 1 and ws[-1] == "ekaṃ" and all(w in T.MODS or w in T.PREMODS for w in ws[:-1]):
            # «pañcaviññāṇasahagataṃ ajjhattārammaṇaṃ ekaṃ…pe…» (2-16): the number cut before its noun takes «khối»
            E.fired["cut number takes its noun"] += 1
            return vc0(cs + " khandhaṃ")
        if len(ws) > 1 and all(w.endswith("…") and w.rstrip("…") in T.MODS for w in ws[:-1]) \
                and ws[-1].rstrip("…") not in T.NOUNS and ws[-1].rstrip("…") not in T.MODS:
            mods = " ".join(T.MODS[w.rstrip("…")] + PE for w in ws[:-1])
            return f"{mods} {vc0(ws[-1])}"
        return vc0(c)

    T.vara_clause = vara_clause
    te0 = T.tr_expl

    def tr_expl(e):
        if m := re.fullmatch(r"(.+?) (\([^()]*[,.][^()]*\))…(?: (.*))?", e):
            # «… rūpajīvitindriyaṃ (saṃkhittaṃ, sabbe pañhā vibhajitabbā)… najhānapaccayā – …» (2-17): a note with its
            # own commas inside the explanation, then a cut (1-01's clause split would cut the note at «, »)
            note = T.INLINE_NOTES.get(m.group(2)) or E.note_vi(m.group(2))
            rest = m.group(3) or ""
            if rest and (mm := re.fullmatch(r"([a-zāīū]\w*paccayā(?:… [a-zāīū]\w*paccayā)*) – (.+)", rest)):
                rest_vi = f"{low1(flow(mm.group(1)))} – {tr_expl(mm.group(2))}"
            else:
                rest_vi = tr_expl(rest) if rest else ""
            E.fired["note with commas before a cut"] += 1
            return f"{tr_expl(m.group(1))} {note}{PE}" + (f" {rest_vi}" if rest_vi else "")
        if m := re.fullmatch(r"(.+?…) ([a-zāīū]\w*paccayā(?: \([^()]*\))?(?:… [a-zāīū]\w*paccayā(?: \([^()]*\))?)*) – "
                             r"(.+)", e):
            # «… tayo khandhā…pe… namaggapaccayā (…)… navippayuttapaccayā – arūpe …» (2-16): the chain resumes after
            # the explanation, then its own explanation after the second dash
            if all(T.is_abl(w) for w in re.findall(r"\w+paccayā", m.group(2))):
                E.fired["chain and a second dash in an explanation"] += 1
                return f"{te0(m.group(1))} {low1(flow(m.group(2)))} – {tr_expl(m.group(3))}"
        if m := re.fullmatch(r"(.+?…) ((?:[a-zāīū]\w*paccayā, )*[a-zāīū]\w*paccayā)(\.?)", e):
            if all(T.is_abl(w) for w in m.group(2).split(", ")):
                E.fired["ablatives after the explanation"] += 1
                return te0(m.group(1)) + " " + low1(flow(m.group(2))) + m.group(3)
        return te0(e)

    T.tr_expl = tr_expl
    ts0 = E.tr_sentence

    def tr_sentence(s, ctx):
        if m := re.fullmatch(r"(\([^()]*\)), (.+)", s):     # «(Evaṃ … vibhajitabbā), namaggapaccayā… (…).» (2-17)
            note = T.INLINE_NOTES.get(m.group(1)) or E.note_vi(m.group(1))
            E.fired["note, then «, » and a chain"] += 1
            return f"{note}, {low1(tr_sentence(m.group(2), ctx))}"
        return ts0(s, ctx)

    E.tr_sentence = tr_sentence
    T.tr_sentence = tr_sentence
    pl0 = E.panha_loose

    def panha_loose(s):                       # (a cut piece after «…» can leave two spaces: one is kept)
        core = s.rstrip()
        cuts = [mm.end() for mm in re.finditer(r"… ", core)]
        if cuts and re.search(r"\w+paccayena paccayo\.?$", core):
            tail = core[cuts[-1]:]                 # «… nibbānaṃ gotrabhussa, vodānassa, …, phalassa Xpaccayena paccayo.»:
            if "…" not in tail and not T.narrative_like(tail):   # the last frame after the cuts is one pañhā frame
                r = E._try(T.tr_panha, tail)
                if r is not None:
                    E.fired["loose line: the last frame whole"] += 1
                    head = pl0(core[:cuts[-1] - 1])
                    out = (head if head.endswith(PE) else head + PE) + " " + r
                    return re.sub(r" {2,}", " ", out).replace(",…", "…")
        return re.sub(r" {2,}", " ", pl0(s)).replace(",…", "…")

    E.panha_loose = panha_loose
    pn0 = E.panha_np_only

    def panha_np_only(s):                     # (a time word before a cut keeps no comma, as tr_panha)
        return pn0(s).replace(",…", "…")

    E.panha_np_only = panha_np_only
    tp0 = E.tr_panha

    def tr_panha(s):                          # (1-01's tr_panha: an empty group before the verb leaves two spaces;
        out = re.sub(r" {2,}", " ", tp0(s))   # a time word cut by …pe… keeps no comma: «Khoảnh khắc …… »)
        if ",…" in out:
            E.fired["time word before a cut: no comma"] += 1
            out = out.replace(",…", "…")
        return out

    E.tr_panha = tr_panha
    T.tr_panha = tr_panha
    ns0 = E.narr_sub

    def narr_sub(s):
        """«paro bahiddhā saddhaṃ…pe… patthanaṃ, kāyikaṃ sukhaṃ…pe… senāsanaṃ upanissāya …»: the commas inside the
        object list of «upanissāya» do not split clauses (1-02 joins only a one-word object before the comma)."""
        if " upanissāya " in s and ", " in s.split(" upanissāya ", 1)[0]:
            head, tail = s.split(" upanissāya ", 1)
            chunks = head.split(", ")
            first = re.sub(r"^(?:paro|Paro) ", "", chunks[0])
            k = len(chunks) - 1                        # the trailing chunks that are object lists join the object
            while k >= 1 and E._try(E.orig["obj_list"], low1(chunks[k])) is not None:
                k -= 1
            if k == 0 and E._try(E.orig["obj_list"], low1(first)) is not None and len(chunks) > 1:
                E.fired["commas inside an upanissāya object list"] += 1
                return ns0("§".join(chunks) + " upanissāya " + tail)
        return ns0(s)

    E.narr_sub = narr_sub


def low1(x):
    return x[:1].lower() + x[1:]


_OWN = r"(?:thuộc (?:quá khứ|tương lai|hiện tại)|ở nơi bản thân|ở bên ngoài bản thân)"
_OBJ_OWN = re.compile(rf"(có đối tượng {_OWN}), ({_OWN})(?![\w ]*đối tượng)")
_CUT_KNOW = re.compile(r"lấy (hiểu biết bao quát tâm… (?:hiểu biết [^.;–,…]+… )+)(?=các khối)")


def category_first(E):
    """2-14 / 2-16: the noun's own category before its object («các khối thuộc tương lai, có đối tượng thuộc quá khứ»,
    review M1); «lấy» stands before the khandhas, not before the cut knowledges (^7-20-23 (2), review M6)."""
    base = E.T.tr_body

    def tr_body(body, ctx):
        return _CUT_KNOW.sub(r"\1lấy ", _OBJ_OWN.sub(r"\2, \1", base(body, ctx)))
    E.T.tr_body = tr_body


def make_engine(tag="2-13", members=MEMBERS, vocab=VOCAB):
    E = TR.Triplet(tag, members, vocab)
    install_counts(E)
    install_narr(E)
    install_heads(E)
    E.T.EXACT["Paṭisandhikkhaṇe…."] = "Khoảnh khắc kết nối tái sinh…"           # 1-02's cut sentence
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-13", NOTES_MD, lambda e: TR.generic_notes(e, NAME, "2-13-atitattika", VOCAB, EXTRA, REUSED),
          REUSED)


if __name__ == "__main__":
    main()
