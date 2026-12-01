"""Step 3, the question-and-answer and list passages: predicate agreement over the whole sentence (the Hindi pi-2 step-6
lesson: the half-done agreement in the pañhāpucchaka). For each sentence whose subject (its first word after numerals,
determiners, «त्यांपैकी») is a gender-changed standard noun in the direct case (farscan_g.G), every predicate participle
(-लेला / -णारा / वेगळा, followed by an auxiliary, a comma, a coordinator or a closing quote) and every singular auxiliary
(असतो / असते, नसतो / नसते, होतो / होते) in that sentence takes the noun's gender and number; attributes of other nouns
(a participle followed by a noun) are left alone. The sentence ends at . ? ; – … and «…पे०…»; it does not reach past
a determiner or a relative pronoun that opens a new clause («ते», «जे», «जो» …). Every change is logged (subjfix-log.tsv)."""
import re
import farscan_g as FG
from common import L

GEN = FG.GEN
NUMW = set("दोन तीन चार पाच सहा सात आठ नऊ दहा अकरा बारा तेरा चौदा पंधरा सोळा सतरा अठरा एकवीस बावीस".split())
DETW = {"हा", "ही", "हे", "या", "जो", "जी", "जे", "ज्या", "तो", "ती", "ते", "त्या", "कोणता", "कोणती", "कोणते", "कोणत्या", "असा", "अशी", "असे", "अशा"}
PL_FORMS = {"विज्ञाने", "इन्द्रिये", "आलम्बने", "नीवरणे", "महाभूते", "स्मृतिप्रस्थाने", "प्रधाने", "शिक्षापदे", "आयतने"}
SUF = {"ला": {"m": ("ला", "ले"), "f": ("ली", "ल्या"), "n": ("ले", "ली")},
       "णारा": {"m": ("णारा", "णारे"), "f": ("णारी", "णाऱ्या"), "n": ("णारे", "णारी")},
       "ळा": {"m": ("ळा", "ळे"), "f": ("ळी", "ळ्या"), "n": ("ळे", "ळी")}}
PART = re.compile(r"^(.*?(?:ले|झा|गे))(ला|ली|ले|ल्या)$|^(.*)(णारा|णारी|णारे|णाऱ्या)$|^(.*(?:वेग|निरा))(ळा|ळी|ळे|ळ्या)$")
AUXF = re.compile(r"^(अस|नस|हो|जा|राह)त(ो|े)$")
PLV = re.compile(r"^(?:असतात|नसतात|होतात|जातात|राहतात|आहेत|नाहीत)$")
SGV = re.compile(r"^(?:असतो|असते|नसतो|नसते|होतो|होते|जातो|जाते|आहे|नाही)$")
NEXT_PRED = re.compile(r"^(?:असतो|असते|असतात|नसतो|नसते|नसतात|होतो|होते|होतात|आहे|आहेत|नाही|नाहीत|असेही|नसेही|असे|व|आणि|पण|किंवा|असेच|असूनही)$")
PUN = "‘’“”\"'()[],.;:?!…–"
STOPW = re.compile(r"[.?;!]$")
LOG = []
FINV = re.compile(r"(?:तात|तो|तोस|(?<![ाीे])तील)$")          # a finite verb right after the noun: the noun is its object («अनुशय जाणतात»)
GENP = re.compile(r"^(.*[" + L + r"])(चा|ची|चे|च्या)$")
ADJ = set("कुशल अकुशल अव्याकृत विपाक क्रिया लौकिक लोकोत्तर कामावचर रूपावचर अरूपावचर मध्यम हीन उत्कृष्ट उन्नत मर्यादित अमर्याद अनिश्चित "
          "निश्चित भौतिक अभौतिक निर्मित अनिर्मित आंतरिक बाह्य स्थूल सूक्ष्म शैक्ष अशैक्ष मिश्र अमिश्र चेतसिक अचेतसिक सर्वोच्च परिमित".split())
# the number a determiner shows for a gender (the noun form itself is often the same in both numbers: संस्कार, धम्म, धातू)
DETNUM = {"m": {"जो": "sg", "हा": "sg", "तो": "sg", "कोणता": "sg", "असा": "sg", "जे": "pl", "हे": "pl", "ते": "pl", "कोणते": "pl", "असे": "pl"},
          "f": {"जी": "sg", "ही": "sg", "ती": "sg", "कोणती": "sg", "अशी": "sg", "ज्या": "pl", "या": "pl", "त्या": "pl", "कोणत्या": "pl", "अशा": "pl"},
          "n": {"जे": "sg", "हे": "sg", "ते": "sg", "कोणते": "sg", "असे": "sg", "जी": "pl", "ही": "pl", "ती": "pl", "कोणती": "pl", "अशी": "pl"}}
# the first word is not the subject when it is the object of 'having' / 'doing' or of an absolutive / causal form
NOT_SUBJ = re.compile(r"^(?:अस|नस)लेल|^(?:करणार|करत|केलेल|करू|होऊन|घडवणार)|(?:(?<!पास)ून|ऊन|ल्यामुळे|ल्याने|ल्यावर|ल्यानंतर|ताना|ण्यासाठी|ण्याने)$")


def split(tok):
    m = re.match(r"^([" + re.escape(PUN) + r"]*)(.*?)([" + re.escape(PUN) + r"]*)$", tok, re.S)
    return m.group(1), m.group(2), m.group(3)


def conv(word, g, num):
    m = PART.match(word)
    if not m: return None
    if m.group(2): stem, end, key = m.group(1), m.group(2), "ला"
    elif m.group(4): stem, end, key = m.group(3), m.group(4), "णारा"
    else: stem, end, key = m.group(5), m.group(6), "ळा"
    return stem + SUF[key][g][0 if num == "sg" else 1]


def word(toks, k):
    """the word of token k, skipping bracket tokens «(थिन)»"""
    while k < len(toks) and (toks[k].startswith(("(", "[")) or re.fullmatch(r"[\ue000-\ue0ff]?\d+[\ue000-\ue0ff]?", toks[k])):
        k += 1
    return (split(toks[k])[1] if k < len(toks) else ""), k


def head_of(toks, j, end):
    """the subject a clause opens with, from token j: (gender or None, index, numeral seen, is_subject)"""
    k = j; numeral = False
    while k <= end and (split(toks[k])[1] in NUMW | DETW | {"त्यांपैकी", "सर्व", "तसेच"} and not split(toks[k])[2]
                        or re.fullmatch(r"\(\d+\)", toks[k])):
        numeral = numeral or split(toks[k])[1] in NUMW; k += 1
    if k > end: return None, k, numeral, False
    lead, w, trail = split(toks[k])
    if w == "काही" and word(toks, k + 1)[0] in ("बाबतींत", "बाबतीत"):
        return None, k, numeral, False                                    # «काही बाबतींत …»: the same subject goes on
    if re.search(r"(?:चा|ची|चे|च्या)$", w) and not trail and k + 1 <= end:      # «कायविज्ञानाचा धातू …»: the head follows
        k += 1; lead, w, trail = split(toks[k])
    elif w in ADJ and not trail and k + 1 <= end and GEN.get(split(toks[k + 1])[1]):  # «तीन अव्याकृत हेतू …»: an adjective before the noun
        k += 1; lead, w, trail = split(toks[k])
    elif not lead and not trail and not (GEN.get(w)):                             # «पूर्ण ज्ञानाचे इन्द्रिय …»: a genitive phrase
        for kk in range(k + 1, min(k + 3, end + 1)):
            l3, w3, t3 = split(toks[kk - 1])
            if t3 or l3: break
            b3 = re.sub(r"^\S*-(?=इन्द्रिय|प्रतिसम्भिदा|चेतोविमुक्ती)", "", split(toks[kk])[1])
            if re.search(r"(?:चा|ची|चे|च्या)$", w3) and (GEN.get(split(toks[kk])[1]) or GEN.get(b3)):
                k = kk; lead, w, trail = split(toks[k]); break
    nx0, kn0 = word(toks, k + 1)
    if nx0 in ("हा", "ही", "हे") and not trail and kn0 + 1 <= end:   # «चित्त हा ऋद्धिपाद …», «मोह हा अकुशल हेतू»: the head is after हा
        if not GEN.get(split(toks[kn0 + 1])[1]):
            return None, k, numeral, True                                 # a subject of its own (not a changed noun)
        k = kn0 + 1; lead, w, trail = split(toks[k])
    base = re.sub(r"^\S*-(?=इन्द्रिय|प्रतिसम्भिदा|चेतोविमुक्ती)", "", w)
    g = GEN.get(w) or GEN.get(base)
    nxt, kn = word(toks, k + 1)
    nnx, _ = word(toks, kn + 1)
    if g and (FINV.search(nxt) and not (AUXF.match(nxt) or PLV.match(nxt) or SGV.match(nxt))
              or nxt in ("उत्पन्न", "प्राप्त", "पार", "दूर") and re.match(r"कर|केल|झालेल्या", nnx)
              or re.match(r"(?:अस|नस)लेल", nnx) and (kn + 1 == end or split(toks[kn + 1])[2])):
        return None, k, numeral, False                                    # the object of a verb, or «इन्द्रिये अपूर्ण नसलेला»
    if not g and not PART.match(w) and (AUXF.match(nxt) or PLV.match(nxt) or SGV.match(nxt)) and w not in ADJ:
        return None, k, numeral, True                                     # «वेदना असते»: a new subject of its own
    if lead or (trail and trail not in ("",)) or nxt in ("व", "आणि", "किंवा", "म्हणजे", "हे", "हा", "ही") \
            or re.search(r"च्या$|चे$|चा$|ची$", nxt) or NOT_SUBJ.search(nxt):
        return None, k, numeral, numeral                                  # not a subject here (or a new, unknown one)
    if g:
        return g, k, numeral, True
    return None, k, numeral, numeral                                      # a numeral + another noun: a new subject


# list lines that continue a subject from an earlier line (the Ñāṇavibhaṅga ekaka: «पाच विज्ञाने … असलेली» over lines
# 2-6 of ^2-751 and 2-5 of ^2-762, as the Hindi step-6 major #2): block -> {line index: (gender, number, noun)}
CARRY = {"2-751": {k: ("n", "pl", "विज्ञाने") for k in (2, 3, 4, 5, 6)},
         "2-762": {k: ("n", "pl", "विज्ञाने") for k in (2, 3, 4, 5)}}


# the pañhāpucchaka blocks whose sentences carry no subject of their own: the chapter's items, named once before the block
# («चार स्मृतिप्रस्थाने – …», «चार सम्यक प्रधाने», «पाच शिक्षापदे», «चार प्रतिसम्भिदा»; the others keep the plain's gender:
# ऋद्धिपाद m, बोध्यंग / मार्गाची अंगे n, ध्यानाच्या अवस्था f, अप्रमाण as the plain)
BLOCK_SUBJ = {"2-464": ("m", "pl", "ऋद्धिपाद"), "2-465": ("m", "pl", "ऋद्धिपाद"), "2-388": ("n", "pl", "स्मृतिप्रस्थाने"), "2-389": ("n", "pl", "स्मृतिप्रस्थाने"),
              "2-429": ("n", "pl", "सम्यक प्रधाने"), "2-430": ("n", "pl", "सम्यक प्रधाने"),
              "2-716": ("n", "pl", "शिक्षापदे"), "2-717": ("n", "pl", "शिक्षापदे"),
              "2-749": ("f", "pl", "प्रतिसम्भिदा"), "2-750": ("f", "pl", "प्रतिसम्भिदा")}


def fix_line(line, bid, li=None):
    forced = CARRY.get(bid, {}).get(li) or BLOCK_SUBJ.get(bid)
    parts = re.split(r"(\s+)", line)
    toks = parts[0::2]; seps = parts[1::2] + [""]
    n = len(toks); i = 0
    while i < n:
        k = i
        while k < n and not STOPW.search(toks[k]):
            k += 1
        end = min(k, n - 1)
        if i == 0 or not toks[i - 1].endswith(("…", "…पे०…")):
            cur = forced                                                   # (gender, number, noun)
            x = i; clause_start = True; changes = []
            while x <= end:
                if clause_start:
                    g, h, numeral, is_subj = head_of(toks, x, end)
                    if g:
                        # the clause's number: plural form, a numeral, or its first verb
                        y = h + 1; num = "pl" if (split(toks[h])[1] in PL_FORMS or numeral) else None
                        if num is None and h > x:
                            num = DETNUM[g].get(split(toks[h - 1])[1])
                            if split(toks[h - 1])[1] in ("हा", "ही") and h - 2 >= x:   # «चित्त हा ऋद्धिपाद» is singular
                                num = "sg"
                        while num is None and y <= end:
                            v = split(toks[y])[1]
                            if PLV.match(v): num = "pl"
                            elif SGV.match(v): num = "sg"
                            y += 1
                        cur = (g, num or "sg", split(toks[h])[1]); x = h + 1; clause_start = False; continue
                    elif is_subj:
                        cur = None                                         # a new subject of unknown gender («वेदना असते», «तीन अप्रमाण …»)
                    elif forced and cur and cur != forced and cur[1] == "sg":
                        y = x
                        while y <= end:
                            if PLV.match(split(toks[y])[1]): cur = forced; break
                            if SGV.match(split(toks[y])[1]) or split(toks[y])[2].startswith(","): break
                            y += 1
                    clause_start = False
                l2, v, t2 = split(toks[x])
                if v == "वेळी" and x > i and split(toks[x - 1])[1] == "त्या":      # «त्या वेळी स्पर्श असतो, वेदना असते …»: own subjects
                    cur = None; clause_start = True; x += 1; continue
                if toks[x] == "–" and x >= 2 and split(toks[x - 1])[1] == "नाही" and split(toks[x - 2])[1] == "येत":
                    x += 1; continue                                   # «… त्याला म्हणता येत नाही – “…” असेही»: the same subject
                if toks[x] == "–":                                   # «… – पाच विज्ञाने …»: a new clause, maybe a new subject
                    cur = forced; clause_start = True; x += 1; continue
                if v in ("जो", "जी", "जे", "ज्या") and x > i and not t2:       # a relative clause opens: its own subject
                    cur = forced
                if v == "म्हणजे" and x > i:                          # «…, म्हणजे …»: the explanation has its own subjects
                    cur = None
                if cur:
                    g, num, noun = cur
                    c = None
                    if PART.match(v):
                        nx, _ = word(toks, x + 1)
                        if t2 and re.search(r"[,”]", t2) or NEXT_PRED.match(nx) or x == end:
                            c = conv(v, g, num)
                    elif GENP.match(v) and (AUXF.match(word(toks, x + 1)[0]) or PLV.match(word(toks, x + 1)[0])):   # «… स्वभावाचे असतो»
                        a = GENP.match(v); c = a.group(1) + {"m": ("चा", "चे"), "f": ("ची", "च्या"), "n": ("चे", "ची")}[g][0 if num == "sg" else 1]
                    elif AUXF.match(v) and num == "sg":
                        a = AUXF.match(v); c = a.group(1) + "त" + ("ो" if g == "m" else "े")
                    elif v in ("त्याला", "तिला") and num == "sg" and word(toks, x + 1)[0] == "म्हणता":   # «असे त्याला म्हणता येत नाही»
                        c = "तिला" if g == "f" else "त्याला"
                    if c and c != v:
                        toks[x] = l2 + c + t2; changes.append(f"{v}→{c}")
                if t2.endswith(","):
                    clause_start = True
                x += 1
            if changes:
                LOG.append((bid, "", "", "; ".join(changes)))
        i = k + 1
    return "".join(t + s for t, s in zip(toks, seps))


# ---------------------------------------------------------------------------------------------------- dative subjects
# «सोळा धातूंना म्हणता येत नाही – “स्वतः ग्रन्थ असलेली …” असे, ती ग्रन्थांचा विषय होणारी, पण स्वतः ग्रन्थ नसलेली आहेत»: the
# subject stands in the dative before «म्हणता येत नाही»; the quoted labels, the pronoun that takes it up (ती / ते / त्या / तो)
# and the predicates up to the sentence end agree with it. Also «“न जाणलेले मी जाणीन” या भावाचे इन्द्रिय …» (a quoted
# genitive phrase before the noun).
DAT = re.compile(r"^(\S+?)(ांना|ाला|ला|ना)$")
DAT_STEM = {"धातूं": ("m", "pl", "धातू"), "धातू": ("m", "sg", "धातू"), "इन्द्रियां": ("n", "pl", "इन्द्रिये"), "इन्द्रिया": ("n", "sg", "इन्द्रिय"),
            "विज्ञानां": ("n", "pl", "विज्ञाने"), "विज्ञाना": ("n", "sg", "विज्ञान"), "आयतनां": ("n", "pl", "आयतने"), "आयतना": ("n", "sg", "आयतन"),
            "प्रतिसम्भिदां": ("f", "pl", "प्रतिसम्भिदा"), "प्रतिसम्भिदे": ("f", "sg", "प्रतिसम्भिदा"), "स्कन्धां": ("m", "pl", "स्कन्ध"),
            "स्कन्धा": ("m", "sg", "स्कन्ध"), "सत्यां": ("n", "pl", "सत्ये"), "सत्या": ("n", "sg", "सत्य")}
PRONS = {"m": ("तो", "ते"), "f": ("ती", "त्या"), "n": ("ते", "ती")}
DLOG = []


def dative_fix(line, bid):
    parts = re.split(r"(\s+)", line)
    toks = parts[0::2]; seps = parts[1::2] + [""]
    n = len(toks); changes = []
    for i in range(n - 3):
        l0, w, t0 = split(toks[i])
        if t0 or split(toks[i + 1])[1] != "म्हणता" or split(toks[i + 2])[1] != "येत" or split(toks[i + 3])[1] != "नाही":
            continue
        m = re.match(r"^(\S+?)(ना|ला)$", w)
        if not m: continue
        stem = m.group(1)
        sub = None
        for k_, v_ in sorted(DAT_STEM.items(), key=lambda kv: -len(kv[0])):
            if stem.endswith(k_) or stem.endswith(k_.rstrip("ं")) and k_.endswith("ं") is False:
                if stem.endswith(k_): sub = v_; break
        if not sub: continue
        g, num, _ = sub
        # to the sentence end
        x = i + 4
        while x < n:
            l2, v, t2 = split(toks[x])
            if v in ("ती", "ते", "त्या", "तो") and (x == i + 4 or split(toks[x - 1])[2].endswith(",")
                                                   or split(toks[x - 1])[1] == "बाबतींत" and split(toks[x - 2])[1] == "काही"):
                c = PRONS[g][0 if num == "sg" else 1]
                if c != v: toks[x] = l2 + c + t2; changes.append(f"{v}→{c}")
            elif PART.match(v):
                nx, _k = word(toks, x + 1)
                if re.search(r"[,”]", t2) or NEXT_PRED.match(nx):
                    c = conv(v, g, num)
                    if c and c != v: toks[x] = l2 + c + t2; changes.append(f"{v}→{c}")
            elif AUXF.match(v) and num == "sg":
                a = AUXF.match(v); c = a.group(1) + "त" + ("ो" if g == "m" else "े")
                if c != v: toks[x] = l2 + c + t2; changes.append(f"{v}→{c}")
            if STOPW.search(toks[x]): break
            x += 1
    if changes:
        DLOG.append((bid, "dative", "", "; ".join(changes)))
    return "".join(t + s for t, s in zip(toks, seps))
