"""Step 3, scripted part: Marathi gender and number agreement for the swapped nouns whose gender changed (Marathi pi-2: a copy of ../../pi-1-std-terms/mr/agree.py, extended below for pi-2).

swap.py wraps each such direct-case noun as START[old+new gender] noun END. For each tagged noun:
- PRE: the chain of words right before it that agree with it (pronouns हा/जो/तो/कोणता/असा, participles -लेला,
  -णारा, past झाला, adjectives वेगळा, a genitive -चा right before it), skipping «त्या वेळी», «एक», numerals and
  invariant adjectives (कुशल, अव्याकृत …), and following coordinated participles («X-लेल्या व Y-लेल्या धम्म»).
- POST (predicate): up to the first finite verb or clause boundary, the participles that end a predicate (followed
  by a finite verb, a comma or व / आणि), the interrogative («धम्म कोणत्या?») and the finite verb (असतो / असते …).
Number: read from the old forms (old feminine -ल्या / या = plural, -ली / ही = singular …), a numeral before the noun,
or a plural verb after it; a neuter noun gets its plural form (इन्द्रिय → इन्द्रिये) when plural.
Every change is logged (agree-log.tsv) and the unique clause windows are read by hand (agree-review.txt).
"""
import re, sys, pathlib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *

START = {"": ("f", "m"), "": ("n", "m"), "": ("m", "f"), "": ("n", "f"),
         "": ("f", "n"), "": ("m", "n")}
END = ""
TAGRE = re.compile("([" + "".join(START) + "])([^" + END + "]*)" + END)
LT = "ऀ-ॣॱ-ॿ"

# paradigms: gender -> (singular, plural)
PRON = {
    "हा": {"m": ("हा", "हे"), "f": ("ही", "या"), "n": ("हे", "ही")},
    "जो": {"m": ("जो", "जे"), "f": ("जी", "ज्या"), "n": ("जे", "जी")},
    "तो": {"m": ("तो", "ते"), "f": ("ती", "त्या"), "n": ("ते", "ती")},
    "कोणता": {"m": ("कोणता", "कोणते"), "f": ("कोणती", "कोणत्या"), "n": ("कोणते", "कोणती")},
    "असा": {"m": ("असा", "असे"), "f": ("अशी", "अशा"), "n": ("असे", "अशी")},
}
SUFF = {  # ending paradigms for participles / adjectives / genitives
    "ला": {"m": ("ला", "ले"), "f": ("ली", "ल्या"), "n": ("ले", "ली")},
    "णारा": {"m": ("णारा", "णारे"), "f": ("णारी", "णाऱ्या"), "n": ("णारे", "णारी")},
    "ळा": {"m": ("ळा", "ळे"), "f": ("ळी", "ळ्या"), "n": ("ळे", "ळी")},
    "चा": {"m": ("चा", "चे"), "f": ("ची", "च्या"), "n": ("चे", "ची")},
}
PART_RE = re.compile(r"^(.*(?:ले|झा|गे))(ला|ली|ले|ल्या)$")      # -लेला participles, झाला, गेला
NAR_RE = re.compile(r"^(.*)(णारा|णारी|णारे|णाऱ्या)$")
ALA_RE = re.compile(r"^((?:वेग|निरा|सग|आप)ळ?)(ा|ी|े|्या)$")
GEN_RE = re.compile(r"^(.*[" + LT + r"])(चा|ची|चे|च्या)$")
VERB = {"असत": ("ो", "े", "ात"), "होत": ("ो", "े", "ात"), "नसत": ("ो", "े", "ात"), "राहत": ("ो", "े", "ात"),
        "जात": ("ो", "े", "ात"), "येत": ("ो", "े", "ात")}
VERB_RE = re.compile(r"^(असत|होत|नसत|राहत|जात|येत)(ो|े|ात)$")
FINITE = re.compile(r"^(?:असत(?:ो|े|ात)|होत(?:ो|े|ात)|नसत(?:ो|े|ात)|राहत(?:ो|े|ात)|आहे|आहेत|नाही|नाहीत|म्हणतात|म्हणजे)$")
INV = set("कुशल अकुशल अव्याकृत कामावचर रूपावचर अरूपावचर लोकोत्तर लौकिक विपाक क्रिया अभौतिक भौतिक चेतसिक इतरही इतर सर्व "
          "उत्पन्न मानसिक शारीरिक प्रतीत्यसमुत्पन्न उपादाय सूक्ष्म स्थूल आंतरिक बाह्य मिथ्या सम्यक लोकोत्तरही एक काही "
          "विपाकही क्रियाही कुशलही अकुशलही अव्याकृतही अनिश्चित निश्चित उरलेले उन्नत महान पहिले कायम नष्ट".split())
NUM = set("दोन तीन चार पाच सहा सात आठ नऊ दहा अकरा बारा तेरा अठरा बावीस सर्व".split())
NPL = {"इन्द्रिय": "इन्द्रिये", "विज्ञान": "विज्ञाने", "आलम्बन": "आलम्बने", "नीवरण": "नीवरणे", "महाभूत": "महाभूते",
       "स्प्रष्टव्य": "स्प्रष्टव्ये", "वीर्य": "वीर्ये", "स्त्यान": "स्त्याने", "मात्सर्य": "मात्सर्ये", "कौकृत्य": "कौकृत्ये",
       "औद्धत्य": "औद्धत्ये", "मिद्ध": "मिद्धे", "नाम": "नामे", "शील": "शीले", "सम्प्रजन्य": "सम्प्रजन्ये",
       "अपत्राप्य": "अपत्राप्ये", "अनपत्राप्य": "अनपत्राप्ये"}
PUNCT = "‘’“”\"'()[],.;:?!…–\n#"
LOG = []


def PART_OR_NAR(w):
    return bool(PART_RE.match(w) or NAR_RE.match(w) or ALA_RE.match(w))


def split_tok(tok):
    """'आहेत.' -> ('', 'आहेत', '.'); also leading punctuation"""
    m = re.match(r"^([" + re.escape(PUNCT) + r"]*)(.*?)([" + re.escape(PUNCT) + r"]*)$", tok, re.S)
    return m.group(1), m.group(2), m.group(3)


def number_of(word, g):
    """the number a form shows for gender g (old gender): 'sg', 'pl' or None"""
    for tbl in PRON.values():
        if word == tbl[g][0] and word != tbl[g][1]: return "sg"
        if word == tbl[g][1] and word != tbl[g][0]: return "pl"
    for rx, key in ((PART_RE, "ला"), (NAR_RE, "णारा"), (ALA_RE, "ळा"), (GEN_RE, "चा")):
        m = rx.match(word)
        if m:
            end = m.group(2) if key != "ळा" else "ळ" + m.group(2)
            sg, pl = SUFF[key][g]
            if key == "ळा": sg, pl = sg, pl
            e = end if key != "ळा" else end
            if e == sg and e != pl: return "sg"
            if e == pl and e != sg: return "pl"
    m = VERB_RE.match(word)
    if m: return "pl" if m.group(2) == "ात" else "sg"
    if word in ("आहेत", "नाहीत"): return "pl"
    return None


def conv(word, g0, g1, num, kinds=("pron", "suff", "gen")):
    """the form of word for gender g1 (from g0), number num; None if word is not an agreeing form of g0"""
    if "pron" in kinds:
        for tbl in PRON.values():
            for i, n in ((0, "sg"), (1, "pl")):
                if word == tbl[g0][i] and (num is None or num == n or tbl[g0][0] == tbl[g0][1]):
                    return tbl[g1][0 if n == "sg" else 1] if num is None else tbl[g1][0 if num == "sg" else 1]
    if "suff" in kinds or "gen" in kinds:
        for rx, key in ((PART_RE, "ला"), (NAR_RE, "णारा"), (ALA_RE, "ळा"), (GEN_RE, "चा")):
            if key == "चा" and "gen" not in kinds: continue
            if key != "चा" and "suff" not in kinds: continue
            m = rx.match(word)
            if not m: continue
            stem, end = m.group(1), m.group(2)
            if key == "ळा":
                stem, end = stem[:-1] if stem.endswith("ळ") else stem, "ळ" + end
            sg0, pl0 = SUFF[key][g0]
            n = num or ("sg" if end == sg0 else "pl" if end == pl0 else None)
            if end not in (sg0, pl0): return None
            new = SUFF[key][g1][0 if n == "sg" else 1]
            return stem + new
    return None


def verb_conv(word, g0, g1, num):
    m = VERB_RE.match(word)
    if not m: return None
    if m.group(2) == "ात": return word
    want = {"m": "ो", "f": "े", "n": "े"}
    have = {"m": "ो", "f": "े", "n": "े"}
    if m.group(2) != have[g0]: return None
    return m.group(1) + want[g1]


DETS = None


def _dets(g):
    return {tb[g][i] for tb in PRON.values() for i in (0, 1)}


def process(text, bid):
    # tokens and the whitespace between them; a separator with a newline is a clause boundary
    parts = re.split(r"(\s+)", text)
    toks = parts[0::2]; seps = parts[1::2] + [""]
    def nl_before(k):          # a newline between toks[k-1] and toks[k]
        return k > 0 and "\n" in seps[k - 1]
    for idx in range(len(toks)):
        m = TAGRE.search(toks[idx])
        if not m: continue
        g0, g1 = START[m.group(1)]; noun = m.group(2)
        before_tok, after_tok = toks[idx][:m.start()], toks[idx][m.end():]
        num = None
        # ---------------- PRE
        pre_idx, has_det = [], False
        k = idx - 1
        if before_tok or nl_before(idx): k = -1
        coord = False
        while k >= 0:
            lead, w, trail = split_tok(toks[k])
            if TAGRE.search(toks[k]): break
            if trail and not (trail == "," and coord is not None and pre_idx and PART_OR_NAR(w) and conv(w, g0, g1, None, ("suff",))):
                break
            if w == "वेळी" and k > 0 and split_tok(toks[k-1])[1] == "त्या" and not split_tok(toks[k-1])[2]:
                if nl_before(k) or nl_before(k - 1): break
                k -= 2; continue
            if re.fullmatch(r"\ue000?\d+\ue001?", w) or w in INV or w in NUM or (w == "न" and pre_idx):
                if w in NUM and w != "सर्व": num = num or "pl"
                if lead or nl_before(k): break
                k -= 1; continue
            c = conv(w, g0, g1, None, ("pron", "suff", "gen"))
            if c is None:
                # coordinated participles with their own complements («स्वतः हेतू असलेल्या व हेतूंसहही असलेल्या धम्म»,
                # «… विषय होणाऱ्या, पण स्वतः आस्रव नसलेल्या धम्म»): over up to 4 complement words to a coordinator
                found = False
                if pre_idx and PART_OR_NAR(split_tok(toks[pre_idx[-1]])[1]):
                    kk, hop = k, 0
                    while kk >= 0 and hop < 5 and not nl_before(kk + 1):
                        l2, w2, t2 = split_tok(toks[kk])
                        if l2 or (t2 and t2 != ",") or TAGRE.search(toks[kk]): break
                        if w2 in ("व", "आणि", "पण", "किंवा") and kk > 0:
                            l3, w3, t3 = split_tok(toks[kk-1])
                            if t3 in ("", ",") and not l3 and PART_OR_NAR(w3) and conv(w3, g0, g1, None, ("suff",)):
                                k = kk - 1; found = True
                            break
                        if t2 == "," and PART_OR_NAR(w2) and conv(w2, g0, g1, None, ("suff",)):
                            k = kk; found = True; break
                        kk -= 1; hop += 1
                if found:
                    coord = True; continue
                break
            pre_idx.append(k)
            n = number_of(w, g0)
            if n: num = num or n
            if w in _dets(g0):
                has_det = True                    # a determiner ends the chain; a repeated one («ज्या ज्या») goes with it
                if k > 0 and split_tok(toks[k-1])[1] == w and not split_tok(toks[k-1])[2] and not nl_before(k):
                    pre_idx.append(k - 1)
                break
            if GEN_RE.match(w) and not PART_RE.match(w): break   # so does a genitive
            if lead or nl_before(k): break
            coord = False
            k -= 1
        # ---------------- POST (direct case only)
        post_idx, verb_idx = [], None
        if not re.match("[" + LT + "]", after_tok) and not re.search(r"[.?;:–…,]", after_tok) \
                and not (idx + 1 < len(toks) and nl_before(idx + 1)):
            k = idx + 1
            # «X असलेला / नसलेला / प्रमुख असलेला» (having X): the participle agrees with the head, not with X
            if k < len(toks) and re.match(r"^(?:अस|नस)लेल", split_tok(toks[k])[1]):
                k = len(toks)
            strong = has_det or noun == "धम्म"
            if k < len(toks) and split_tok(toks[k])[1] in ("आणि", "व"):   # a coordinated subject («नाम आणि रूप होतात»)
                k = len(toks)
            # pi-2: «X हा / हे हेतू असलेला Y होतो» (X is the hetu of Y): the clause's verb belongs to Y, not to X
            if k < len(toks) and split_tok(toks[k])[1] in ("हा", "ही", "हे", "या") and not split_tok(toks[k])[2]:
                k = len(toks)
            cand, comma, steps, pnum = [], False, 0, None
            while k < len(toks):
                if k > idx + 1 and nl_before(k): break
                lead, w, trail = split_tok(toks[k])
                if lead: break
                steps += 1
                if TAGRE.search(toks[k]):          # a swapped noun inside the predicate («स्वतः नीवरण असलेला»): pass over it
                    if trail and re.search(r"[.?;:–…,]", trail): break
                    k += 1; continue
                isverb = VERB_RE.match(w) or w in ("आहे", "आहेत", "नाही", "नाहीत") or re.fullmatch(r"झा(?:ला|ली|ले|ल्या)", w)
                if isverb:
                    if strong or (not comma and steps <= 10):
                        if re.fullmatch(r"झा(?:ला|ली|ले|ल्या)", w):
                            cand.append(k); pnum = pnum or number_of(w, g0)
                        else:
                            verb_idx = k
                            vn = number_of(w, g0) if VERB_RE.match(w) else ("pl" if w in ("आहेत", "नाहीत") else "sg")
                            pnum = pnum or vn
                        post_idx += cand
                        num = num or pnum
                    break
                if w in ("म्हणतात", "म्हणजे", "वगळून", "करून", "म्हणून") or re.search(r"(?:ल्यामुळे|ऊन|ताना|ल्यावर|ल्यानंतर)$", w): break
                if w.startswith("कोण") and conv(w, g0, g1, None, ("pron",)):
                    if steps == 1 or strong:
                        post_idx += cand + [k]; num = num or number_of(w, g0)
                    break
                nxt = split_tok(toks[k+1])[1] if k + 1 < len(toks) else ""
                if conv(w, g0, g1, None, ("suff",)) and not GEN_RE.match(w) and (
                        trail == "," or nxt in ("व", "आणि", "किंवा", "पण") or FINITE.match(nxt) or VERB_RE.match(nxt)
                        or re.fullmatch(r"झा(?:ला|ली|ले|ल्या)", nxt)):
                    cand.append(k); pnum = pnum or number_of(w, g0)
                if trail == ",": comma = True
                if trail and re.search(r"[.?;:–…]", trail):
                    if strong: post_idx += cand; num = num or pnum
                    break
                k += 1
        if verb_idx is not None and not has_det:
            # «काही रूप शरीराचे तत्त्व नसते», «… असते, ते कानाचे तत्त्व नसते»: the noun is the predicate of रूप / ते,
            # and the verb agrees with that subject: not changed
            kk = (min(pre_idx) if pre_idx else idx) - 1
            while kk >= 0 and not nl_before(kk + 1):
                l2, w2, t2 = split_tok(toks[kk])
                if t2 and re.search(r"[,.;?–:]", t2): break
                if w2 in ("रूप", "ते", "जे", "काही") and not t2:
                    verb_idx = None; post_idx = [k for k in post_idx if split_tok(toks[k])[1].startswith("कोण")]; break
                kk -= 1
        if verb_idx is not None and has_det:
            vw = split_tok(toks[verb_idx])[1]
            vnum = number_of(vw, g0) if VERB_RE.match(vw) else ("pl" if vw in ("आहेत", "नाहीत") else "sg")
            dets = [k for k in pre_idx if split_tok(toks[k])[1] in _dets(g0)]
            dnum = number_of(split_tok(toks[dets[0]])[1], g0) if dets else None
            if dnum and vnum and dnum != vnum and not any(split_tok(toks[k])[1] in NUM for k in range(max(0, idx - 3), idx)):
                # «जे रूप … असते, ते मूळ भौतिक घटक नसते»: ते is the clause's own subject, not a determiner of the noun
                pre_idx = [k for k in pre_idx if k not in dets]; num = vnum
        if num is None: num = "sg"
        changes = []
        for k in pre_idx + post_idx:
            lead, w, trail = split_tok(toks[k])
            c = conv(w, g0, g1, num)
            if c and c != w:
                toks[k] = lead + c + trail; changes.append((w, c))
        if verb_idx is not None:
            lead, w, trail = split_tok(toks[verb_idx])
            c = verb_conv(w, g0, g1, num)
            if c and c != w:
                toks[verb_idx] = lead + c + trail; changes.append((w, c))
        new_noun = noun
        if g1 == "n" and num == "pl":
            for a, b in NPL.items():
                if noun == a or noun.endswith("-" + a) or (a == "इन्द्रिय" and noun.endswith(a)):
                    new_noun = noun[: len(noun) - len(a)] + b; break
            if new_noun != noun: changes.append((noun, new_noun))
        toks[idx] = before_tok + new_noun + after_tok
        if changes:
            LOG.append((bid, f"{g0}>{g1}", noun, num, "; ".join(f"{a}→{b}" for a, b in changes)))
    return "".join(t + s for t, s in zip(toks, seps))


PASSIVE = re.compile(r"(?<![" + LT + r"])([" + LT + r"]+)(ल्या|ली|ला|ले) ((?:न )?जाणा)(रा|रे|री|ऱ्या)(?![" + LT + r"])")
PASS_FORM = {"रा": "ला", "रे": "ले", "री": "ली", "ऱ्या": "ल्या"}   # the participle before जाणारा agrees with it (pi-2: also «जाणाऱ्या»)


def passive(text, bid):
    """«सोडल्या जाणारे धम्म» → «सोडले जाणारे धम्म»: the past participle of a passive agrees with जाणारा"""
    def rep(m):
        want = PASS_FORM[m.group(4)]
        if m.group(1).endswith(("सोड", "जाण", "कर", "पाह", "मान", "ओळख", "घे")) and m.group(2) != want:
            LOG.append((bid, "passive", m.group(0), "", m.group(1) + m.group(2) + "→" + m.group(1) + want))
            return m.group(1) + want + " " + m.group(3) + m.group(4)
        return m.group(0)
    return PASSIVE.sub(rep, text)


def run(data):
    for ch, bl, _ in data:
        for b in bl:
            m, restore = mask(b[1])
            b[1] = restore(passive(process(m, b[0]), b[0]))
    return data


if __name__ == "__main__":
    data = load(STAGE2)
    run(data)
    left = sum(len(re.findall("[-]", c)) for _, bl, _ in data for _, c in bl)
    print("changes", len(LOG), "tags left", left)
    c = collections.Counter(x[4] for x in LOG)
    with open(HERE / "agree-log.tsv", "w", encoding="utf-8") as f:
        f.write("block\tgender\tnoun\tnumber\tchanges\n")
        for r in LOG: f.write("\t".join(r) + "\n")
    for k, v in c.most_common(int(sys.argv[1]) if len(sys.argv) > 1 else 40): print(v, k)
