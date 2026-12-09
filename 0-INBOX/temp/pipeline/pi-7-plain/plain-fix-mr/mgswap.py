"""(pi-7 copy, 2026-12-08, of ../../pi-6-plain/plain-fix-mr/mgswap.py, with two additions for the Paṭṭhāna: CHAIN, PRE goes on
through chains of qualifiers of one noun (f -> m only); POST leaves the «-ल्या» forms when no finite verb follows (nofin).)
Marathi pi-5 plain (2026-12-07): gender agreement for the families whose term changes gender (written for pi-5, after
../plain-fix/gswap.py, the Hindi one; Marathi has three genders, so the tables differ).

from_subs(subs, go, gn) -> func(masked_block) -> (text, n, log), for engine.Family(func=...). subs: [(compiled rx, rep)].
A match is DIRECT when it ends at a word end and no separate postposition follows (Marathi case endings are written on the
noun: «घटनेचा», «घटनांना» are oblique and need no agreement, since the oblique forms of the variable words are the same in
every gender: «-ल्या», «-णाऱ्या», «-च्या»). For a direct match:
- PRE: back to the nearest boundary (punctuation, «आणि» / «किंवा» / «व», a finite verb), at most 6 words: the variable words
  of the OLD gender take the NEW gender (participles -लेला, -णारा, the genitive -चा before the noun, असा / कोणता / हा / तो /
  जो, the listed adjectives and past forms);
- POST: up to the boundary or the first finite verb (inclusive): the predicate (participles, past forms, the present
  -तो / -ते of the listed verbs, pronouns); the genitive and «असे» (also «thus») are left there; then a resumptive pronoun
  right after « – » («घटना – त्या अस्तित्वात आहेत»).
Only forms of the OLD gender are changed, so words agreeing with another noun of another gender are left.
Variable -आ words: m sg -ा, f sg -ी, n sg -े; m pl -े, f pl -्या, n pl -ी (read by the old gender; र + ्या = ऱ्या).
"""
import re, os as _os

L = "ऀ-ॣॱ-ॿ"
END = {"m": ("ा", "े"), "f": ("ी", "्या"), "n": ("े", "ी")}
# stems of variable words (whole stem, or a suffix of the stem with "~")
STEMS_ANY = ["~लेल", "~णार", "~लेलेल"]
STEMS = ["अस", "तस", "जस", "कस", "कोणत", "ह", "दुसर", "पहिल", "सगळ", "वेगळ", "आपल", "चांगल", "मोठ", "सारख",
         "नव", "जुन", "एकट", "उरलेल", "पुढच", "मागच", "थोड", "बर", "वाईटस", "निराळ", "तिसर", "चौथ", "पाचव", "कुठल"]
# past forms used as predicates or attributes: stem + ल + ending
PAST = ["झा", "गे", "आ", "के", "दि", "पाव", "सांगित", "ठेव", "घेत", "मिळा", "उर", "ठर", "पड", "बन", "दिस", "संप", "थांब",
        "टाक", "सोड", "जाण", "पाहि", "ओळख", "लाभ", "पोहोच", "जोड", "भर", "जन्म", "वाढ", "म्हट", "मान", "गण", "तोड", "सुट",
        "मोड", "ऐक", "लिहि", "उठ", "निघा", "राहि", "बोल", "दाखव", "शिकव", "मिसळ", "बांध", "पकड", "चिकट", "जुळ", "वळ",
        "उपट", "नाहीस", "नष्ट झा", "हो"]
SAI = {"अस", "तस", "जस", "कस"}      # असा / अशी / असे / अशा / अशी
PRON = {"m": ("तो", "ते"), "f": ("ती", "त्या"), "n": ("ते", "ती")}
PRONJ = {"m": ("जो", "जे"), "f": ("जी", "ज्या"), "n": ("जे", "जी")}
# present: m sg -तो, f / n sg -ते (the listed verbs only: «कोणते» is an adjective)
PRES = ["हो", "अस", "नस", "ये", "जा", "राह", "मिळ", "उर", "ठर", "पड", "वाढ", "दिस", "घड", "उठ", "टिक", "सुट", "मोड", "जुळ",
        "लाग", "पाव", "संप", "थांब", "बन", "निर्माण हो", "संभव", "आढळ", "मोडत", "समाविष्ट हो", "उद्भव", "शम", "नष्ट हो"]
BOUND = r"[।?;:()“”,\n…!]|–|—|(?<![%s])(?:आणि|किंवा|व|पण|परंतु|की|तर)(?![%s])" % (L, L)
FIN = r"(?<![%s])(?:आहे|आहेत|नाही|नाहीत|असतात|होतात|नसतात|होईल|असेल|नसेल|होतील|असतील)(?![%s])" % (L, L)
SEPPOST = re.compile(r"^ (?:मध्ये|पासून|बरोबर|सह|विषयी|बाबत|द्वारे|प्रमाणे|शिवाय|साठी|सारख\S*|मुळे|पेक्षा|वर|खाली)(?![%s])" % L)
# «X असलेला / नसलेला / रहित …» (having X): the noun is inside a modifier; the words around agree with another noun
HAVING = re.compile(r"^ (?:न )?(?:असलेल|नसलेल|असणार|नसणार|रहित|युक्त|सहित)")
PASSIVE = re.compile(r"^ (?:जातो|जाते|जातात|जात|गेला|गेली|गेले|गेल्या)(?![%s])" % L)
WORD = re.compile(r"[%s]+" % L)


def _parse(w):
    """-> (stem, gender-forms key, sg/pl index list of candidate (g, i)) or None; ending classes"""
    if w.endswith("ऱ्या"):
        return w[:-4] + "र", "्या"
    if w.endswith("्या"):
        return w[:-3], "्या"
    if w[-1:] in ("ा", "ी", "े"):
        return w[:-1], w[-1]
    return None


def _form(stem, g, i):
    e = END[g][i]
    if stem in SAI:
        return stem[:-1] + {"ा": "सा", "ी": "शी", "े": "से", "्या": "शा"}[e]
    if e == "्या" and stem.endswith("र"):
        return stem[:-1] + "ऱ्या"
    return stem + e


def _var(stem, gen):
    if stem in SAI or stem[:-1] + "स" in SAI and stem.endswith("श"):
        return True
    if stem in STEMS or any(stem.endswith(s[1:]) for s in STEMS_ANY):
        return True
    if any(stem == p + "ल" or stem.endswith(" " + p + "ल") for p in PAST):
        return True
    if gen and stem.endswith("च") and len(stem) > 2:
        return True
    return False


def agree(w, go, gn, gen=True, sai=True):
    """the word in the new gender, or None if it is not a variable word of the old gender"""
    suf = ""
    if w.endswith("ही") and len(w) > 3 and agree(w[:-2], go, gn, gen, sai):
        return agree(w[:-2], go, gn, gen, sai) + "ही"
    for tab in (PRON, PRONJ):
        for i in (0, 1):
            if w == tab[go][i]:
                # ते is n sg and m pl: read by the old gender's table
                return tab[gn][i]
    for v in PRES:
        if w == v + "तो" and go == "m":
            return v + "ते" if gn in ("f", "n") else None
        if w == v + "ते" and go in ("f", "n"):
            return v + "तो" if gn == "m" else None
    p = _parse(w)
    if not p:
        return None
    stem, e = p
    if stem.endswith("श") and stem[:-1] + "स" in SAI:
        stem = stem[:-1] + "स"
    if stem in SAI and not sai:
        return None
    if not _var(stem, gen):
        return None
    for i in (0, 1):
        if _form(stem, go, i) == w:
            return _form(stem, gn, i) + suf
    return None


INVAR = set("""निर्माण उत्पन्न प्राप्त पूर्ण नष्ट सर्व काही अनेक इतर हितकारक हानिकारक कुशल अकुशल अव्याकृत वाईट भौतिक अभौतिक
मानसिक शारीरिक निर्मित अनिर्मित सूक्ष्म स्थूल आर्य न लोकोत्तर लौकिक पवित्र परिणामरूप क्रियात्मक एक दोन तीन चार पाच सहा सात आठ नऊ
दहा बारा अठरा बावीस सुखद दुःखद योग्य मिथ्या सम्यक अमर्याद मर्यादित श्रेष्ठ हीन मध्यम उच्च नीच विविध फक्त केवळ विरुद्ध
संबंधित""".split())


DEM = {"हा", "ही", "हे", "ह्या", "तो", "ती", "ते", "त्या", "जो", "जी", "जे", "ज्या"}
START = {"काय", "जर", "तर", "मग", "पण", "की", "आणि", "म्हणजे", "हो", "नाही", "किंवा", "जेव्हा", "तेव्हा", "कारण", "म्हणून", "त्याचप्रमाणे", "तसेच", "म्हणजेच"}
ADJ_CH = ("आधीच", "नंतरच", "पुढच", "मागच", "पूर्वीच")
OBL = ("नी", "ना", "ला", "ने", "त", "शी", "मध्ये", "पासून", "कडे", "वर", "साठी", "च्या", "चा", "ची", "चे", "मुळे", "विषयी", "बद्दल")
GOV = {"विरुद्ध", "संबंधित", "सारख्या", "विषयीच्या", "बाबतच्या"}


def _invar(w):
    return w in INVAR or w.endswith(("ील", "रहित", "युक्त", "मुक्त", "संपन्न", "रूपी"))


def _anyvar(w):
    return any(agree(w, g, h) for g in "mfn" for h in "mfn" if g != h)


def _fix(seg, go, gn, log, side, gen, maxw=None, nofin=False):
    words = list(WORD.finditer(seg))
    if side == "post" and nofin:
        # pi-7: no finite verb before the boundary: the «-ल्या» forms there are oblique, of the next noun phrase
        # («… घटना स्वतः मूळ असलेल्या, हितकारक घटनेसाठी …»): left
        words = [m for m in words if not m.group(0).endswith("्या")]
    if maxw is not None:
        words = words[-maxw:]
    out = seg
    if side == "pre":
        # the noun phrase only: walk back over the old gender's variable words and invariable adjectives; stop at
        # anything else (a subject, a topic noun, a variable word of another gender)
        keep = []; prev = ""
        for m in reversed(words):
            w = m.group(0)
            if w.endswith("च्या") and (prev.endswith("ील") or prev in GOV):
                break                      # a genitive governed by «पलीकडील», «विरुद्ध» …, not agreeing with the noun
            prev = w
            if agree(w, go, gn, gen=gen, sai=True) is not None:
                if w in DEM:
                    # a demonstrative agrees with the noun only at the head of its phrase («काय हे तत्त्व»), not as the
                    # topic marker after another noun («इच्छांचा अभाव हा विषय असलेले»)
                    lw = WORD.findall(seg[:m.start()])
                    if lw and lw[-1] not in START:
                        break
                keep.append(m)
                if re.search(r"च(?:ा|ी|े|्या)(?:ही)?$", w) and not w.startswith(ADJ_CH):
                    break                  # a genitive: the words before it belong to its own (oblique) phrase
                continue
            if _invar(w):
                continue
            break
        words = list(reversed(keep))
    else:
        # a pronoun further on opens a new clause («… लोप पावल्यावर तो दुराचारी होतो»): stop before it
        for j, m in enumerate(words):
            if j and m.group(0) in DEM:
                words = words[:j + 1]; break
    for m in reversed(words):
        w = m.group(0)
        if side == "post" and w in DEM:
            nx = WORD.match(seg, m.end() + 1) if m.end() + 1 <= len(seg) else None
            if m is not words[0] or (nx and nx.group(0).endswith(OBL)):
                continue                   # a demonstrative further on, or before an oblique noun, opens the next phrase
        # two-word past («नष्ट झाली»): the second word carries the ending
        nx = WORD.match(seg, m.end() + 1) if side == "post" and m.end() + 1 <= len(seg) else None
        if side == "post" and w.endswith("्या") and nx and nx.group(0).endswith(OBL) and not nx.group(0).endswith(("तात", "तो", "ते")) \
                and not re.fullmatch(FIN, nx.group(0)):
            continue                       # an oblique form before its own noun («भरलेल्या चित्ताची»)
        # a predicate genitive right before the finite verb agrees with the subject («… चित्ताची आहे» -> «चित्ताचा आहे»)
        pgen = side == "post" and nx is not None and re.fullmatch(r"आहे|आहेत|नाही|नाहीत|असतो|असते|नसतो|नसते", nx.group(0))
        new = agree(w, go, gn, gen=gen or pgen, sai=(side == "pre"))
        if new is None and side == "post" and PASSIVE.match(seg[m.end():]) and re.search(r"ल(?:ा|ी|े|्या)$", w):
            for i in (0, 1):
                st = _parse(w)[0]
                if _form(st, go, i) == w:
                    new = _form(st, gn, i); break
        if new and new != w:
            log[f"{side} {w}>{new}"] = log.get(f"{side} {w}>{new}", 0) + 1
            if _os.environ.get("MGLOG"):
                print("MG", side, w, ">", new, "::", (seg[:m.start()] + "[" + new + "]" + seg[m.end():]).replace("\n", " ")[-90:] if side == "pre" else (seg[:m.start()] + "[" + new + "]" + seg[m.end():]).replace("\n", " ")[:90])
            out = out[:m.start()] + new + out[m.end():]
    return out


# a chain member never holds another noun phrase of the clause: the head noun itself (another «धम्म» / «घटना», also
# oblique: the earlier matches are already replaced), «… वर अवलंबून», «… च्या आधाराने / प्रत्ययाने», «… शी मिसळून», «… साठी»
CHAIN_STOP = re.compile(r"धम्म|घटन|अवलंबून|आधाराने|प्रत्ययाने|मिसळून|साठी(?![%s])|–" % L)


def _chainfix(seg, go, gn, log):
    """pi-7: the earlier members of a chain of qualifiers (CHAIN): every participle / variable word of the old gender takes
    the new one; not a genitive (it agrees with its own noun), a demonstrative, a present verb, nor a «-ल्या» right before
    an oblique noun (attributive to that noun)"""
    out = seg
    for m in reversed(list(WORD.finditer(seg))):
        w = m.group(0)
        if w in DEM or re.fullmatch(r"\S+त[ोे]", w) or re.search(r"च(?:ा|ी|े|्या)(?:ही)?$", w):
            continue
        nx = WORD.match(seg, m.end() + 1) if m.end() + 1 <= len(seg) else None
        if w.endswith("्या") and nx and nx.group(0).endswith(OBL):
            continue
        new = agree(w, go, gn, gen=False, sai=False)
        if new and new != w:
            log[f"chain {w}>{new}"] = log.get(f"chain {w}>{new}", 0) + 1
            out = out[:m.start()] + new + out[m.end():]
    return out


def from_subs(subs, go, gn, maxpre=6, pre_having=False):
    def mk(rx, rep):
        return rx, (lambda m: rep(m) if callable(rep) else m.expand(rep))
    comp = [mk(rx, rep) for rx, rep in subs]

    def func(t):
        log = {}; n = 0
        for rx, newf in comp:
            ms = list(rx.finditer(t))
            for j in range(len(ms) - 1, -1, -1):
                m = ms[j]; n += 1
                new = newf(m)
                after = t[m.end():]
                prev_end = ms[j - 1].end() if j else 0
                next_gap = (ms[j + 1].start() - m.end()) if j + 1 < len(ms) else None
                atword = not re.match(r"[%s]" % L, after[:1] or " ")
                direct = atword and SEPPOST.match(after) is None and HAVING.match(after) is None
                if direct:
                    b = re.search(BOUND, after); lim = b.start() if b else len(after)
                    if next_gap is not None: lim = min(lim, next_gap)
                    f = re.search(FIN, after[:lim]); lim = f.end() if f else lim
                    seg2 = _fix(after[:lim], go, gn, log, "post", gen=False, nofin=f is None)
                    rest = after[lim:]
                    r = re.match(r"^ – (त्या|ती|तो|ते)(?![%s])" % L, rest)
                    if r and b and after[b.start():b.start() + 1] == "–" and lim == b.start():
                        w2 = agree(r.group(1), go, gn)
                        if w2:
                            log[f"post-dash {r.group(1)}>{w2}"] = log.get(f"post-dash {r.group(1)}>{w2}", 0) + 1
                            rest = " – " + w2 + rest[r.end():]
                    after = seg2 + rest
                before = t[:m.start()]
                cut = prev_end
                for bx in (BOUND, FIN):
                    last = None
                    for x in re.finditer(bx, before):
                        last = x
                    if last and last.end() > cut:
                        cut = last.end()
                # pi-7 (CHAIN, f -> m): the Paṭṭhāna's chains of qualifiers of one noun, set off by commas or joined by «आणि / व»
                # («स्वतः मूळ असलेली, हितकारक घटना», «… झालेल्या व धरून ठेवण्याचा विषय होणाऱ्या घटना»): PRE goes on past the
                # separator when the word before it is a participle of the old gender or an invariable adjective
                orig = cut
                while direct and (go, gn) == ("f", "m") and not CHAIN_STOP.search(before[orig:]):
                    x = None  # the member right before the separator; else across a «noun व noun» pair or a quoted name
                    for tail in ("", r"(?: [%s]+ (?:व|आणि)| “[^“”\n]*”)" % L):
                        x = re.search(r"([%s]+)(?:ही)?(?:,|,? (?:आणि|व|पण))(?: (?:पण|स्वतः))?%s ?$" % (L, tail), before[:cut])
                        w = x.group(1) if x else ""
                        if x and (_invar(w) or (agree(w, go, gn) is not None and w not in DEM and not re.fullmatch(r"\S+त[ोे]", w))):
                            break
                        x = None
                    if not x:
                        break
                    c2 = prev_end
                    for bx in (BOUND, FIN):
                        last = None
                        for y in re.finditer(bx, before[:x.start(1)]):
                            last = y
                        if last and last.end() > c2:
                            c2 = last.end()
                    for y in CHAIN_STOP.finditer(before[:x.start(1)]):  # start the link after the last stop word
                        if y.end() > c2:
                            c2 = y.end()
                    if c2 >= cut:
                        break
                    cut = c2
                chain = _chainfix(before[cut:orig], go, gn, log) if orig > cut else ""
                seg = before[orig:]
                # pi-7 (pre_having, the hetu family): «सोडली जाणारी मुळे असलेल्या» -> «सोडले जाणारे हेतू असलेल्या»: before a
                # «… असलेला» the words still agree with the noun itself
                if direct or (pre_having and atword and HAVING.match(after) is not None):
                    seg = _fix(seg, go, gn, log, "pre", gen=True, maxw=maxpre)
                seg = chain + seg
                t = before[:cut] + seg + new + after
        return t, n, log
    return func
