"""pi-7 Paṭṭhāna, Vietnamese plain RAILS: chapter 2-07-parittattika (the limited triplet).

Built on build_rails_1-02_vi (the triplet-member slots, importlib, read-only), which runs every body frame of
build_rails_1-01_vi in a private instance. This file gives the three members, the chapter's new strings, and a few
frames the earlier chapters never met (exposed for 2-08 … 2-12, which import this file):

  * install(E)          patches the engine's private 1-01 instance with:
      - loc_runs        a count item of several locatives sharing one number («āhāre indriye jhāne magge terasa»)
                        = «trường hợp điều kiện dưỡng chất, trường hợp điều kiện năng lực, …, trường hợp điều kiện
                        con đường có mười ba» (coordinator 2026-11-28; negated «trường hợp không do điều kiện …»)
      - chain_sentence  a vāra line whose explanation holds further conditions with their own explanation
                        («… naāhārapaccayā – A… naindriyapaccayā – B, najhānapaccayā – C …») or ends on a bare
                        condition chain («… nonatthipaccayā… novigatapaccayā.»): each condition chain in its case
                        frame, each explanation by 1-01's tr_expl
      - a note inside an explanation before a cut («asaññasattānaṃ (vitthāretabbaṃ)…»)
      - a cut modifier before a clause («asaññasattānaṃ… cakkhāyatanaṃ paccayā …»)
      - the vāra-likeness notes «(Xvāropi Yvārasadiso.)» / «(Xvāro Yvārasadiso.)»
      - cut narrative pieces «X garuṃ katvā…» and «… vipassati assādeti abhinandati» after a cut insight clause
      - an editorial query variant «{word (?)}» = «[dị bản (?): word]»
  * NOTES_2_07 / VOCAB  the chapter's notes and strings (merged by later chapters)

usage: python -I -X utf8 -B build_rails_2-07_vi.py            (build, check, write)
       python -I -X utf8 -B build_rails_2-07_vi.py --show a b (debug)
"""
import importlib.util
import pathlib
import re
import sys

RAILS_DIR = pathlib.Path(r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\rails")
sys.path.insert(0, str(RAILS_DIR))
import build_rails_sample_vi as S  # noqa: E402  (read-only import; writes nothing)

PE = S.PE
cap, low = S.cap, S.low


def _load(fname, modname):
    spec = importlib.util.spec_from_file_location(modname, RAILS_DIR / fname)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


TR = _load("build_rails_1-02_vi.py", "build_rails_1_02_vi")      # triplet-slot setter (read-only)
NAME = "2-07-parittattika.md"
PARITTA_VI, MAHAGGATA_VI, APPAMANA_VI = "hạn hẹp", "rộng lớn", "không thể đo lường"     # termbase = pi-1 rails
MEMBERS = [
    TR.Member("paritta", "paritt", PARITTA_VI),
    TR.Member("mahaggata", "mahaggat", MAHAGGATA_VI),
    TR.Member("appamana", "appamāṇ", APPAMANA_VI),
]


def _is_unplaced(e):
    return type(e).__name__ in ("Unplaced", "KeyError")


# ---------------------------------------------------------------------------------------------------------------
# Notes and strings shared by the triplet chapters of this group (2-07 … 2-12)
# ---------------------------------------------------------------------------------------------------------------
def _c(stem):
    return S.cname(stem)


GROUP_INLINE_NOTES = {
    "(evaṃ gaṇetabbaṃ)": "(nên đếm như vậy)",
    "(Evaṃ gaṇetabbaṃ)": "(Nên đếm như vậy)",
    "(vitthāretabbaṃ)": "(nên được trình bày chi tiết)",
    "(sabbepi mahābhūtā kātabbā)": "(tất cả các yếu tố cơ bản cũng nên được làm)",
    "(sabbe mahābhūtā kātabbā)": "(tất cả các yếu tố cơ bản nên được làm)",
    "(tisso pañhā kātabbā)": "(ba câu hỏi nên được làm)",
    "(paṭisandhikkhaṇe tīṇipi kātabbā)": "(khoảnh khắc kết nối tái sinh, cả ba cũng nên được làm)",
    "(avasesā cha pañhā hetupaccayasadisā satta kātabbā)":
        f"(sáu câu hỏi còn lại giống như {_c('hetu')}, bảy câu nên được làm)",
    "(paṭisandhi natthi, sattarasa pañhā paripuṇṇā)": "(không có sự kết nối tái sinh, mười bảy câu hỏi đầy đủ)",
    "(pavattipaṭisandhi kātabbā)": "(đời sống và sự kết nối tái sinh nên được làm)",
    "(tisso pañhā, pavattipaṭisandhi kātabbā)": "(ba câu hỏi, đời sống và sự kết nối tái sinh nên được làm)",
    "(pavattimeva)": "(chỉ trong đời sống)",
    "(cakkaṃ kātabbaṃ)": "(vòng xoay nên được làm)",
    "(saṃkhittaṃ, kusalattike paccayavārasadisaṃ vibhajitabbaṃ)":
        "(đã được tóm lược, nên được phân tích giống như mục về sự làm điều kiện trong bộ ba về thiện)",
    "(paṭisandhi natthi)": "(không có sự kết nối tái sinh)",
    "(paripuṇṇaṃ)": "(đầy đủ)",
    "(paripuṇṇā dvepi)": "(cả hai đều đầy đủ)",
    "(vipākopi paṭisandhipi natthi)": "(quả của nghiệp và sự kết nối tái sinh cũng không có)",
    "(cakkaṃ kātabbaṃ kusalattikasadisaṃ)": "(vòng xoay nên được làm giống như bộ ba về thiện)",
}


GROUP_FRAG = {   # cut narrative pieces; the verb that stands before its object stays with it (1-02's rule)
    "jhānā": "sau khi xuất khỏi tầng thiền",            # «jhānā…pe…» (1-01 jhānā vuṭṭhahitvā)
}
GROUP_SLIPS = [
    (r"aniccato… vipassa(?:ti|nti)(?=[ ,;.]|$)", "aniccato…",
     "a cut insight clause «X aniccato…pe… vipassati»: the verb already stands before the object («nhìn thấy rõ X là "
     "vô thường…», 1-02's frame), so it is not said twice"),
    (r"\bgaṇatabbaṃ", "gaṇetabbaṃ", "slip gaṇatabbaṃ = gaṇetabbaṃ"),
    (r"paccayā\(", "paccayā (", "missing space before a note"),
]


_VARA5 = ("Mục về sự cùng sinh, mục về sự làm điều kiện, mục về sự nương tựa, mục về sự hòa lẫn và mục về sự gắn "
          "liền")                                        # 1-05's «2-6 Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro»
GROUP_HEADINGS = {"2-6. Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro": f"2-6. {_VARA5}",
                  "2-6 Sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro": f"2-6 {_VARA5}"}


def group_vocab(T):
    """Strings every chapter of this group needs (built from the 1-01 tables of the engine's private instance)."""
    acc = {"uposathaṃ": "ngày trai giới", "uposathakammaṃ": "ngày trai giới",       # termbase (accusative)
           "dibbaṃ cakkhuṃ": "thiên nhãn", "dibbaṃ sotadhātuṃ": "yếu tố thiên nhĩ"}
    for k, vi in T._ARUPA.items():
        acc[k + "ṃ"] = vi
    for k, vi in T._ORD.items():
        acc[f"{k}aṃ jhānaṃ"] = f"tầng thiền {vi}"
        acc[f"{k}aṃ maggaṃ"] = f"con đường {vi}"
    for k, vi in T._ABHI.items():
        acc[k + "aṃ"] = vi
    return {
        "ACC_OBJ": acc,
        "VP": {"phalasamāpattiṃ uppādeti": "làm phát sinh thành tựu thiền thuộc thành quả"},
        "PLEX": {"tasseva": ("D", "chính điều ấy"),                                     # termbase tasseva
                 "nirodhā vuṭṭhahantassa": ("G", "người đang xuất khỏi sự chấm dứt")},
        "INLINE_NOTES": dict(GROUP_INLINE_NOTES),
        "FRAG": dict(GROUP_FRAG),
    }


def member_vocab(members):
    """vāra-clause strings with the members: «Xādhipati» (termbase «yếu tố chủ đạo X») and «vipāke X khandhe»."""
    fixed = {}
    for mb in members:
        fixed[f"{mb.tok}ādhipati"] = f"yếu tố chủ đạo {mb.vi}"
    return {"FIXED_NP": fixed,
            "PREMODS": {"vipākaṃ": "là quả của nghiệp", "vipāko": "là quả của nghiệp", "vipākā": "là quả của nghiệp",
                        "vipāke": "là quả của nghiệp"}}


def merge(*vs):
    out = {}
    for v in vs:
        for k, x in v.items():
            if isinstance(x, list):
                out[k] = list(out.get(k, [])) + list(x)
            else:
                out[k] = {**out.get(k, {}), **x}
    return out


# ---------------------------------------------------------------------------------------------------------------
# install(E): the new frames, patched into the engine's private 1-01 instance only
# ---------------------------------------------------------------------------------------------------------------
VARA_NOTE = re.compile(r"\((\w+?vāro)(pi)? (\w+?vāra)sadiso(\.?)\)")
VARA_NOTES = re.compile(r"\(((?:\w+?vāropi ){2,})(\w+?vāra)sadiso(\.?)\)")
VARA_DONE = re.compile(r"\((\w+?vāra)sadisā kātabbā(\.?)\)")
LIKE_COUNT = re.compile(r"\((\w+?)sadis(?:aṃ|ā|o), (\w+) (pañhā|kātabbā)(\.?)\)")
COUNT_LIKE = re.compile(r"\((\w+) pañhā(,?) (\w+?)sadis(?:aṃ|ā|o)(\.?)\)")
COUNT_ONLY = re.compile(r"\(([Tt]isso|[Ee]kā) pañhā(\.?)\)")
LIKE_ONLY = re.compile(r"\((\w+?)(?:paccaya)?sadis(?:ā|o)(\.?)\)")


def install(E, like=None):
    """like: extra «…sadisaṃ» references of a chapter (e.g. 2-10's short «micchatta»)."""
    T = E.T
    for k, (c, v) in group_vocab(T)["PLEX"].items():
        T.PLEX.setdefault(k, (c, v))
    for k, v in group_vocab(T)["ACC_OBJ"].items():
        T.ACC_OBJ.setdefault(k, v)
        for mb in E.members:                     # «parittārammaṇaṃ iddhividhañāṇaṃ» (1-02's member + object combos)
            for e in TR.A_END:
                T.ACC_OBJ.setdefault(f"{mb.tok}{e} {k}", f"{v} {mb.vi}")
    for k, v in group_vocab(T)["VP"].items():
        T.VP.setdefault(k, v)
    for k, v in GROUP_INLINE_NOTES.items():
        T.INLINE_NOTES.setdefault(k, v)
    for k, v in GROUP_FRAG.items():
        E.frag.setdefault(k, v)

    # --- count items: several locatives sharing one number -----------------------------------------------------
    loc_forms = []
    for k in T.LOC:
        loc_forms += [k, "na" + k, "no" + k]
    loc_alt = TR.alt(loc_forms, True)
    num_alt = TR.alt(list(S.PALI_NUM))
    item_re = re.compile(rf"(?<![\w(])((?:(?:{loc_alt})(?: |…\s*))+)({num_alt})(?![\w])")
    orig_count, orig_item, orig_is_count = T.tr_count, T.count_item, T.is_count_sentence
    state = {"queue": None, "i": 0}

    def collapse(s):
        """Keep only the first locative of each shared-number group; queue the groups by item index."""
        masked = re.sub(r"\([^()]*\)", lambda m: " " * len(m.group(0)), s)
        queue, out, last, idx = {}, "", 0, 0
        for m in item_re.finditer(masked):
            toks = re.findall(r"[^\s…]+|…", m.group(1))
            words = [t for t in toks if t != "…"]
            if len(words) > 1:
                T.need(toks[0] != "…" and toks[1] != "…", f"cut after the first locative {m.group(0)!r}")
                cuts = [toks[k + 1] == "…" for k in range(len(toks) - 1) if toks[k] != "…"]
                queue[idx] = ([T.loc_word(w) for w in words], cuts)
                out += s[last:m.start(1)] + words[0] + " "
                last = m.start(2)
            idx += 1
        return out + s[last:], queue

    def group_text(group, n):
        # coordinator 2026-11-28: separate locatives repeat «trường hợp» each (as 2-01, 2-02, 2-13 … 2-17); the
        # grouped «trường hợp các điều kiện A, B và C» stays only for hyphenated ghaṭanā runs (1-01)
        stems, cuts = group
        items = [T.count_place(st, neg) for st, neg in stems]
        txt = items[0]
        for k, it in enumerate(items[1:]):
            txt = txt + (PE + " " if cuts[k] else ", ") + it
        E.fired["shared-number locatives"] += 1
        return f"{txt} có {T.num_vi(n)}"

    def count_item(stem, neg, n, first=False):
        if state["queue"] is not None:
            i = state["i"]
            state["i"] += 1
            if i in state["queue"]:
                t = group_text(state["queue"][i], n)
                return cap(t) if first else t
        return orig_item(stem, neg, n, first)

    def tr_count(s):
        s2, queue = collapse(s)
        if not queue:
            return orig_count(s)
        state["queue"], state["i"] = queue, 0
        try:
            return orig_count(s2)
        finally:
            state["queue"] = None

    def is_count_sentence(s):
        return orig_is_count(collapse(s)[0])

    T.count_item, T.tr_count, T.is_count_sentence = count_item, tr_count, is_count_sentence

    # --- explanations: a note before a cut; a cut modifier before a clause -------------------------------------
    orig_expl = T.tr_expl

    def tr_expl(e):
        r = tr_expl1(e)
        if PE + PE in r:            # «utusamuṭṭhānaṃ… ekaṃ mahābhūtaṃ…pe…»: the noun moves before its cut modifiers,
            E.fired["two cuts meeting after a moved noun"] += 1      # so both cuts meet at the end: one «…»
            r = r.replace(PE + PE, PE)
        return r

    def tr_expl1(e):
        try:
            return orig_expl(e)
        except Exception as ex:                          # noqa: BLE001
            if not _is_unplaced(ex):
                raise
            m = re.fullmatch(r"(.*?\S)\s*(\([^()]*\))(…)\s*(.*)", e)
            if not m:
                raise
            E.fired["note inside an explanation"] += 1
            res = tr_expl(m.group(1)) + " " + (T.INLINE_NOTES.get(m.group(2)) or T.note_vi(m.group(2))) + PE
            return res + (" " + tr_expl(m.group(4)) if m.group(4) else "")

    T.tr_expl = tr_expl
    orig_vara = T.vara_clause

    def vara_clause(c):
        try:
            return orig_vara(c)
        except Exception as ex:                          # noqa: BLE001
            if not _is_unplaced(ex):
                raise
            ws = c.split()
            if ws and all(low(w) in T.MODS or low(w) in T.PREMODS for w in ws):   # «ahetukaṃ aniyataṃ» (cut)
                pre = [T.PREMODS[low(w)] for w in ws if low(w) in T.PREMODS]
                mods = [T.MODS[low(w)] for w in ws if low(w) not in T.PREMODS]
                E.fired["cut modifiers only"] += 1
                out = ", ".join(pre + mods)
                return cap(out) if c[:1].isupper() else out
            for k in [i for i, ch in enumerate(c) if ch == "…"]:
                left, right = c[:k].split(), c[k + 1:].strip()
                if left and right and all(low(w) in T.MODS or low(w) in T.PREMODS for w in left):
                    lv = " ".join(T.PREMODS.get(low(w)) or T.MODS[low(w)] for w in left)
                    E.fired["cut modifier before a clause"] += 1
                    out = lv + PE + " " + vara_clause(right)
                    return cap(out) if c[:1].isupper() else out
            raise

    T.vara_clause = vara_clause

    # --- vāra lines with further condition chains inside the explanation ----------------------------------------
    abl_w = r"[A-Za-zāīūṃṅñṭḍṇḷĀĪŪṬḌṆḶ]+paccayā"
    note_w = r"\([^()]*\)"
    chain = rf"(?:{abl_w}(?: {note_w})?(?:… ?|, ))*{abl_w}(?: {note_w})?"
    lead_re = re.compile(rf"(?:^|(?<=… )|(?<=…)|(?<=, )|(?<=\) )|(?<=; ))({chain})$")
    tail_re = re.compile(rf"(?:(?<=… )|(?<=, )|(?<=\) )|(?<=…))({chain})(\.?)$")

    def chain_vi(t, start=False):
        out = ""
        for tok in re.findall(rf"{note_w}|{abl_w}|…|, |\s+", t):
            if tok.startswith("("):
                out = out.rstrip() + " " + (T.INLINE_NOTES.get(tok) or T.note_vi(tok))
            elif tok == "…":
                out = out.rstrip() + PE
            elif tok == ", ":
                out = out.rstrip() + ", "
            elif tok.isspace():
                out = out if out.endswith(" ") else out + " "
            else:
                st, neg = T.abl_word(tok)
                v = T.abl_vi(st, neg)
                out += (cap(v) if start and not out else v)
        T.need("".join(re.findall(rf"{note_w}|{abl_w}|…|, |\s+", t)) == t, f"chain {t!r}")
        return out.strip()

    def joined(prev_txt, sep, nxt):
        if sep.startswith("…"):
            return prev_txt.rstrip() + (" " if prev_txt.endswith(PE) else PE + " ") + nxt
        if sep.startswith(","):
            return prev_txt.rstrip(", ") + ", " + nxt
        return prev_txt.rstrip() + " " + nxt

    def chain_sentence(s, ctx):
        dashes = [m.start() for m in re.finditer(" – ", s)]
        if not dashes:
            return None
        pieces = []                     # (chain, explanation) after the head
        cur_start = dashes[0] + 3
        bounds = []
        for d in dashes[1:]:
            m = lead_re.search(s, cur_start, d)
            if not m:
                return None
            bounds.append((m.start(1), d))
            cur_start = d + 3
        expl_parts, pos = [], dashes[0] + 3
        for cstart, d in bounds:
            expl_parts.append(s[pos:cstart])
            pieces.append(s[cstart:d])
            pos = d + 3
        last = s[pos:]
        tail = None
        if mt := tail_re.search(last):
            before = last[:mt.start(1)]
            if before.strip():
                tail = (before, mt.group(1), mt.group(2))
                last = None
        if not pieces and tail is None:
            return None
        head = s[:dashes[0]]

        def ex_sep(x):
            xs = x.rstrip()
            if xs.endswith(","):
                return xs[:-1], ", "
            if xs.endswith("…"):
                return xs, "… "
            return xs, " "

        expls = expl_parts + [last if tail is None else tail[0]]
        split = [ex_sep(x) for x in expls[:-1]] + [ex_sep(expls[-1]) if tail is not None else (expls[-1], "")]
        out = prev_sentence(f"{head} – {split[0][0]}", ctx)
        for k, ch in enumerate(pieces):
            out = joined(out, split[k][1], f"{chain_vi(ch)} – {T.tr_expl(split[k + 1][0])}")
        if tail is not None:
            out = joined(out, split[-1][1], chain_vi(tail[1]) + tail[2])
        E.fired["condition chains inside an explanation"] += 1
        return out

    prev_sentence = T.tr_sentence

    def tr_sentence(s, ctx):
        try:
            return prev_sentence(s, ctx)
        except Exception as ex:                          # noqa: BLE001
            if not _is_unplaced(ex) or ctx.get("panha"):
                raise
            s2 = re.sub(rf"({abl_w}), (?={abl_w})", r"\1 ", s)
            if s2 != s:              # «… nakammapaccayā, navipākapaccayā (…)»: two head conditions joined by «, »
                r = E._try(prev_sentence, s2, ctx)                 # (1-01's flow writes «, » between them itself)
                if r is not None:
                    E.fired["comma between head conditions"] += 1
                    return r
            r = chain_sentence(s, ctx)
            if r is None:
                raise
            return r

    T.tr_sentence = tr_sentence

    # --- notes ---------------------------------------------------------------------------------------------------
    base_note = E.note_vi

    def note_vi(n):
        if n in T.NOTES or n in T.INLINE_NOTES:
            return base_note(n)
        if m := VARA_NOTE.fullmatch(n):
            a, b = S.VARA[cap(m.group(1))], S.VARA[cap(m.group(3))[:-1] + "o"]
            also = " cũng" if m.group(2) else ""
            return f"({a}{also} giống như {low(b)}{m.group(4)})"
        if m := VARA_NOTES.fullmatch(n):                 # (Sahajātavāropi paccayavāropi … paṭiccavārasadiso)
            names = [S.VARA[cap(x)] for x in re.findall(r"(\w+vāro)pi", m.group(1))]
            names = [names[0]] + [low(x) for x in names[1:]]
            b = S.VARA[cap(m.group(2))[:-1] + "o"]
            return f"({', '.join(names[:-1])} và {names[-1]} cũng giống như {low(b)}{m.group(3)})"
        if m := VARA_DONE.fullmatch(n):                  # (paṭiccavārasadisā kātabbā)
            b = S.VARA[cap(m.group(1))[:-1] + "o"]
            return f"(nên được làm giống như {low(b)}{m.group(2)})"
        if (m := LIKE_COUNT.fullmatch(n)) and (r := like_ref(m.group(1))):     # (kusalattikasadisā, terasa pañhā)
            num = TR.num_any(T, m.group(2))
            what = "câu hỏi" if m.group(3) == "pañhā" else "câu nên được làm"
            return f"(giống như {r}, {num} {what}{m.group(4)})"
        if (m := COUNT_LIKE.fullmatch(n)) and (r := like_ref(m.group(3))):     # (dve pañhā micchattaniyatasadisā)
            return f"({TR.num_any(T, m.group(1))} câu hỏi{m.group(2)} giống như {r}{m.group(4)})"
        if (m := LIKE_ONLY.fullmatch(n)) and (r := like_ref(m.group(1))):       # (anantarasadisā)
            g = "Giống" if m.group(1)[0].isupper() else "giống"
            return f"({g} như {r}{m.group(2)})"
        if m := COUNT_ONLY.fullmatch(n):                                      # (tisso pañhā)
            num = TR.num_any(T, m.group(1))
            return f"({cap(num) if m.group(1)[0].isupper() else num} câu hỏi{m.group(2)})"
        return base_note(n)

    def like_ref(x):
        """The thing a «…sadisaṃ» note points to: a vāra, the kusala triplet, a condition, a member of the chapter."""
        lx = low(x)
        if lx.endswith("vāra"):
            return low(S.VARA[cap(lx)[:-1] + "o"])
        if lx == "kusalattika":
            return TR.KUSALATTIKA
        if lx in (like or {}):
            return like[lx]
        if (k := E.member_of(lx + "ṃ")) is not None:
            return E.cat(k)
        return E._try(T.cond_heading_name, lx)

    E.note_vi = note_vi
    T.note_vi = note_vi

    # --- cut narrative pieces --------------------------------------------------------------------------------------
    base_frag = E.frag_vi

    def frag_vi(lc):
        r = base_frag(lc)
        if r is not None:
            return r
        if m := re.fullmatch(r"(.+) garuṃ katvā", lc):                     # «paṭhamaṃ jhānaṃ garuṃ katvā…»
            o = E._try(T.obj_list, m.group(1))
            if o:
                return f"lấy {o} làm điều trân trọng"
        if m := re.fullmatch(r"(.+) aniccato dukkhato anattato", lc):      # the insight clause cut before its verb
            o = E._try(T.obj_list, m.group(1))
            if o:
                return f"nhìn thấy rõ {o} {T.INSIGHT}"
        if lc in T.NOMS:                                                   # a cut subject («vicikicchā…»)
            return T.NOMS[lc]
        return None

    E.frag_vi = frag_vi
    base_narr1 = E.narr1

    def narr1(lc):
        """A narrative clause cut at its end («ariyā maggaṃ upanissāya saṅkhāre aniccato…»): the clause, then «…»."""
        try:
            return base_narr1(lc)
        except Exception as ex:                          # noqa: BLE001
            if not _is_unplaced(ex):
                raise
            if lc.endswith("…") and len(lc) > 1:
                E.fired["narrative clause cut at its end"] += 1
                return narr1(lc[:-1].rstrip()) + PE
            sj = next((k for k in sorted(T.SUBJ_N, key=len, reverse=True) if lc.startswith(k + " ")), None)
            if sj:                                       # «ariyā parittārammaṇe pahīne kilese paccavekkhanti»
                r = E._try(narr1, lc[len(sj) + 1:])
                if r is not None:
                    E.fired["subject before a member clause"] += 1
                    return f"{T.SUBJ_N[sj]} {r}"
            raise

    E.narr1 = narr1
    T.narr_clause1 = narr1
    base_piece = E.piece_vi

    def piece_vi(p):
        p = p.replace("\x00", ", ")
        if re.fullmatch(r"\s*\((?:[^()]|\([^()]*\))*\)\s*", p):            # a lone note between two cuts
            return E.note_vi(p.strip())
        return base_piece(p)

    E.piece_vi = piece_vi
    base_loose = E.panha_loose

    def panha_loose(s):
        """1-02's loose renderer; a «, » inside a note does not split the pieces («(paṭiccavārasadisaṃ, nava pañhā)»)."""
        return base_loose(re.sub(r"\([^()]*\)", lambda m: m.group(0).replace(", ", "\x00"), s))

    E.panha_loose = panha_loose

    # --- {word (?)}: an editorial query in the variant brackets ----------------------------------------------------
    base_panha = T.tr_panha
    q_re = re.compile(r" \{([^{}()]+) \(\?\)( [^{}]+)?\}")

    def tr_panha(s):
        # a frame never opens on a comma («…aniccato…, maggo … paccayo»: the comma stays with the narrative)
        T.need(not s.startswith(","), f"pañhā frame opening on a comma {s[:40]!r}")
        out = tr_panha_q(s)
        if "  " in out:                       # an empty group before the verb («… ca…pe… Xpaccayena paccayo»)
            out = re.sub(r"  +", " ", out)
            E.fired["empty group before the verb"] += 1
        mm = re.search(r"(\w+)paccayena paccayo(\.?)$", s)
        if mm and out.endswith(PE + mm.group(2)) and mm.group(2):
            # «… khandhānaṃ…pe… Xpaccayena paccayo.»: nothing after the cut but the verb; the verb stays there
            verb = f"làm điều kiện {S.instr(mm.group(1))}"
            T.need(out.count(" " + verb) == 1, f"verb place {s[:60]!r}")
            out = out.replace(" " + verb, "", 1)[:-len(mm.group(2))] + " " + verb + mm.group(2)
            E.fired["verb after a final cut"] += 1
        return out

    def tr_panha_q(s):
        m = q_re.search(s)
        if not m:
            return base_panha(s)
        word = s[:m.start()].rsplit(" ", 1)[-1]
        plain = s[:m.start()] + s[m.end():]
        out = base_panha(plain)
        vi = T.PLEX.get(low(word), (None, None))[1]
        T.need(vi and out.count(vi) == 1, f"query variant place {s[:60]!r}")
        extra = QUERY_REMARK[m.group(2).strip()] if m.group(2) else ""
        E.fired["editorial query variant"] += 1
        return out.replace(vi, f"{vi} [dị bản (?): {m.group(1)}{extra}]", 1)

    T.tr_panha = tr_panha


QUERY_REMARK = {"aññesu tikesu oloketabbaṃ": "; nên xem trong các bộ ba khác"}

# ---------------------------------------------------------------------------------------------------------------
# Chapter 2-07
# ---------------------------------------------------------------------------------------------------------------
VOCAB = merge(member_vocab(MEMBERS), {
    "SLIPS": GROUP_SLIPS + [
        (r"paccayā,…", "paccayā…", "stray comma before … dropped (^7-13-8)"),
    ],
    "HEADINGS": {"Parittattikaṃ": "Bộ ba về những gì hạn hẹp"},
    "CLOSING": {"Parittattikaṃ niṭṭhitaṃ.": "Bộ ba về những gì hạn hẹp đã hoàn tất."},
    "INLINE_NOTES": {
        "(paṭiccavārasadisaṃ. Pañca)": "(giống như mục về sự tùy thuộc. Có năm)",
        "(paṭiccavārasadisā dvādasa pañhā)": "(mười hai câu hỏi giống như mục về sự tùy thuộc)",
        "(paripuṇṇaṃ, vipākoti niddisitabbaṃ cittasamuṭṭhānaṃ rūpaṃ vipākoti na kātabbaṃ)":
            "(đầy đủ, “quả của nghiệp” nên được chỉ rõ; vật chất do tâm sinh ra thì không nên được làm là “quả của "
            "nghiệp”)",
        "(paṭisandhivipākopi natthi)": "(cũng không có quả của nghiệp lúc kết nối tái sinh)",
        "(sabbe mahābhūtā vitthāretabbā, arūpe parittamūlake tisso pañhā)":
            "(tất cả các yếu tố cơ bản nên được trình bày chi tiết; ở cõi không hình sắc, trong chuỗi khởi đầu bằng "
            "hiện tượng hạn hẹp có ba câu hỏi)",
    },
    "FRAG": {"appamāṇe… tīṇi": f"{APPAMANA_VI}… có ba", "53asaññasattānaṃ": "53 ở chúng sinh Vô Tưởng",
             "ahetukapaṭisandhikkhaṇe ekaṃ": "khoảnh khắc kết nối tái sinh không có gốc rễ, một"},
})
REUSED = [
    ("parittā dhammā", "các hiện tượng hạn hẹp", "1"),
    ("mahaggatā dhammā", "các hiện tượng rộng lớn", "1"),
    ("appamāṇā dhammā", "các hiện tượng không thể đo lường", "1"),
]
EXTRA = [
    ("Frames set here (install, exposed for 2-08 … 2-12)", [
        ("āhāre indriye jhāne magge terasa (one number for several locatives)",
         "trường hợp điều kiện dưỡng chất, trường hợp điều kiện năng lực, trường hợp điều kiện tầng thiền, trường "
         "hợp điều kiện con đường có mười ba (coordinator 2026-11-28: «trường hợp» for each locative)"),
        ("naaññamaññe naupanissaye pañca", "trường hợp không do điều kiện lẫn nhau, trường hợp không do điều kiện "
         "nương tựa mạnh mẽ có năm"),
        ("… naāhārapaccayā – A… naindriyapaccayā – B, najhānapaccayā – C (conditions inside the explanation)",
         "… không do điều kiện dưỡng chất – A… không do điều kiện năng lực – B, không do điều kiện tầng thiền – C"),
        ("… – A…pe… nonatthipaccayā… novigatapaccayā. (a bare chain closing the explanation)",
         "… – A… không do điều kiện vắng mặt… không do điều kiện đã mất đi."),
        ("asaññasattānaṃ (vitthāretabbaṃ)…", "ở chúng sinh Vô Tưởng (nên được trình bày chi tiết)…"),
        ("asaññasattānaṃ… cakkhāyatanaṃ paccayā cakkhuviññāṇaṃ", "ở chúng sinh Vô Tưởng… lấy lĩnh vực mắt làm điều "
         "kiện mà có thức qua mắt"),
        ("(Sahajātavāropi paṭiccavārasadiso.)", "(Mục về sự cùng sinh cũng giống như mục về sự tùy thuộc.)"),
        ("(Nissayavāro paccayavārasadiso.)", "(Mục về sự nương tựa giống như mục về sự làm điều kiện.)"),
        ("paṭhamaṃ jhānaṃ garuṃ katvā… (a cut piece)", "lấy tầng thiền thứ nhất làm điều trân trọng…"),
        ("X aniccato…pe… vipassati assādeti abhinandati", "nhìn thấy rõ X là vô thường… thỏa thích, vui thích "
         "(«nhìn thấy rõ» stands before the object, 1-02's frame; vipassati not said twice)"),
        ("Pakatūpanissayo parittaṃ saddhaṃ upanissāya … (label without its dash, ^7-13-72)",
         "Nương tựa mạnh mẽ tự nhiên, nương tựa vào niềm tin hạn hẹp mà …"),
        ("nevasaññānāsaññāyatanaṃ nirodhā vuṭṭhahantassa phalasamāpattiyā …paccayena paccayo",
         "lĩnh vực … làm điều kiện … cho thành tựu thiền thuộc thành quả của người đang xuất khỏi sự chấm dứt"),
        ("tasseva {paṭhamassa jhānassa (?)}", "chính điều ấy [dị bản (?): paṭhamassa jhānassa]"),
        ("{nevasaññānāsaññāyatanassa (?) aññesu tikesu oloketabbaṃ}",
         "[dị bản (?): nevasaññānāsaññāyatanassa; nên xem trong các bộ ba khác]"),
    ]),
    ("Group notes (GROUP_INLINE_NOTES, for 2-07 … 2-12)", list(GROUP_INLINE_NOTES.items())),
    ("Termbase notes", [
        ("locatives sharing one number (āhāre indriye … terasa)", "each locative in its own «trường hợp …» form "
         "(coordinator 2026-11-28)"),
        ("tasseva", "«chính điều ấy» (termbase)"),
        ("pavattimeva", "«chỉ trong đời sống» (termbase pavattipaṭisandhi «đời sống và sự kết nối tái sinh»; no own "
         "entry)"),
        ("(avasesā cha pañhā … satta kātabbā)", "«bảy câu nên được làm» (termbase kātabbā; «câu» as the classifier "
         "of pañhā)"),
    ]),
    ("Unsure Pāli (translated as written)", [
        ("53asaññasattānaṃ (^7-13-34)", "a stray «53» in the Pāli, kept as it stands: «53 ở chúng sinh Vô Tưởng»"),
        ("appamāṇe… tīṇi (^7-13-29)", "«không thể đo lường… có ba» (the noun cut with the clause)"),
    ]),
]
NOTES_MD = RAILS_DIR / "notes-rails-2-07.md"


def make_engine():
    E = TR.Triplet("2-07", MEMBERS, VOCAB)
    install(E)
    return E


def main():
    E = make_engine()
    E.run(NAME, "adh-2-07", NOTES_MD, lambda e: TR.generic_notes(e, NAME, "2-07-parittattika", VOCAB, EXTRA, REUSED),
          REUSED)


if __name__ == "__main__":
    main()
