"""The D30 method words back to the plain pi-1 / pi-2 forms (user 2026-12-06, plain-approval.md item 1), as one more stage of
the re-run (rerun.py / rerun_mr.py --pi1, after the colleague's rework, so the D30 formulas keep their structure): counted,
Pāli-anchored substitutions, block by block (a block is changed only if its Pāli has the term; the book totals are frozen
in EXP). The participles agree with their subject:
- Hindi: saṅgahita वर्गीकृत (pi-1 / pi-2 «… के अंतर्गत वर्गीकृत»), asaṅgahita अवर्गीकृत, vippayutta अलग (invariant);
  sampayutta जुड़ा / जुड़ी / जुड़े; the nouns as verbal nouns («वर्गीकृत होना और अवर्गीकृत होना», «जुड़ा होना और अलग होना»,
  the plain's own shape); saṅgahena «के हिसाब से» (the plain; pi-1 / pi-2 lack it).
- Marathi: saṅgahita समाविष्ट (pi-1 / pi-2 «… या भागात समाविष्ट»), asaṅgahita असमाविष्ट; sampayutta जोडलेला / जोडलेली /
  जोडलेले / जोडलेल्या, vippayutta वेगळा / वेगळी / वेगळे / वेगळ्या; nouns «समाविष्ट असणे आणि असमाविष्ट असणे», «जोडलेले असणे
  आणि वेगळे असणे» (the plain's shape); saṅgahena «च्या दृष्टीने» (the plain).
Agreement: the subject of each predicate is found by walking back through the block's sentences (? । . ; and the block
start are boundaries; a sentence that starts with a count or «कितनों / किती» continues the previous one) to its subject
phrase, whose head noun gives the gender (lexicon below) and the finite verb (है / हैं, आहे / आहेत, नाही / नाहीत) the
number; an attributive participle before धम्म (Hindi) / before a noun with a postposition (Marathi oblique) takes the
plural / oblique form. An occurrence whose subject cannot be found stops the run (no guess)."""
import re

L = "ऀ-ॣॱ-ॿ"
W, E = f"(?<![{L}])", f"(?![{L}])"
NUM = ("एक|दो|तीन|चार|पाँच|छह|सात|आठ|नौ|दस|ग्यारह|बारह|तेरह|चौदह|पंद्रह|सोलह|सत्रह|अठारह|"
       "दोन|पाच|सहा|नऊ|दहा|अकरा|तेरा|पंधरा|सोळा|सतरा|अठरा|एका|कोणत्याही|कोणताही|कोणतेही|कोणतीही|किसी")
CNT = ("स्कन्ध|स्कन्धों|आयतन|आयतनों|धातु|धातुओं|स्कन्धात|स्कन्धांत|आयतनात|आयतनांत|धातूत|धातूंत|स्कन्धाशी|स्कन्धांशी|"
       "आयतनाशी|आयतनांशी|धातूशी|धातूंशी|स्कन्धापासून|स्कन्धांपासून|आयतनापासून|आयतनांपासून|धातूपासून|धातूंपासून|"
       "स्कन्धांच्या|आयतनांच्या|धातूंच्या|भी")

HI_G = {  # head noun -> gender (m / f)
    "m": "स्कन्ध आयतन सत्य धम्म विज्ञान स्पर्श चित्त निश्चय मनस्कार वितर्क विचार संस्कार भव जन्म शोक विलाप दुःख उपादान "
         "नामरूप षडायतन मार्ग रूप ध्यान ऋद्धिपाद प्रधान स्मृतिप्रस्थान अप्रमाण बल बोध्यंग मन जीवन बुढ़ापा मरण",
    "f": "धातु इन्द्रिय वेदना संज्ञा चेतना प्रीति उपेक्षा तृष्णा अविद्या निराशा उदासी प्रसन्नता मृत्यु जरा",
}
MR_G = {  # head noun -> gender (m / f / n)
    "m": "स्कन्ध धम्म स्पर्श निश्चय मनस्कार वितर्क विचार संस्कार भव जन्म शोक विलाप मार्ग ऋद्धिपाद धातू आनंद मृत्यू",
    "f": "वेदना संज्ञा चेतना प्रीती उपेक्षा तृष्णा अविद्या निराशा खिन्नता",
    "n": "आयतन सत्य विज्ञान चित्त दुःख उपादान रूप ध्यान प्रधान स्मृतिप्रस्थान अप्रमाण बल बोध्यंग इन्द्रिय वार्धक्य "
         "जीवितेन्द्रिय मन",
}


class Lang:
    def __init__(self, lg):
        self.lg = lg
        G = HI_G if lg == "hi" else MR_G
        self.gender = {w: g for g, ws in G.items() for w in ws.split()}
        if lg == "hi":
            self.verb = re.compile(W + r"(हैं|है)" + E)
            self.dh = re.compile(W + r"(?:जो|वे|उन|जिन)? ?धम्म(?:ों)?" + E)
        else:
            self.verb = re.compile(W + r"(आहेत|आहे|नाहीत|नाही|असतात|असते|असतो)" + E)
            self.dh = re.compile(W + r"(?:जे|ते|ज्या|त्या)? ?धम्म(?:ां\S*)?" + E)


def _sentences(block):
    """[(start, end)] of the sentences of a block (boundaries ? । . ; newline)"""
    out, pos = [], 0
    for m in re.finditer(r"[?।.;\n]", block):
        out.append((pos, m.end())); pos = m.end()
    out.append((pos, len(block)))
    return out


CONT = re.compile(r"^\s*(?:#+\s*)?(?:\(\d+\)\s*)?(?:(?:" + NUM + r")(?!\s+\S+\s+प्रत्यय)|कितनों|कितने|कितनी|किती|किन्हीं|काहींशी|काहींपासून|"
                  r"पण|परंतु|लेकिन|और|आणि|व)" + E)


def _head(sent, LG):
    """the head noun of the subject phrase: the last «…» piece of the sentence that has one (an elided list shares the
    predicate of its last member), or None"""
    for piece in reversed([x for x in sent.split("…") if x.strip(" \n")]):
        h = _head1(piece, LG)
        if h:
            return h
    return None


def _head1(sent, LG):
    s = re.sub(r"[“”‘’()\[\]^0-9-]", " ", sent)
    toks = [t.strip(" ,:") for t in s.split()]
    toks = [t for t in toks if t]
    if not toks:
        return None
    if LG.lg == "hi":
        if toks[0] in ("जो", "वे", "जिन", "उन") and len(toks) > 1 and toks[1].startswith("धम्म"):
            return ("m", "pl")
        if toks[0] in ("जो", "वे") and len(toks) > 1 and toks[1] in ("जुड़ा", "अलग", "वर्गीकृत", "अवर्गीकृत", "सम्प्रयुक्त",
                                                                  "विप्रयुक्त", "संगृहीत", "असंगृहीत"):
            return ("m", "sg")          # «जो जुड़ा है, …» (the section names: whatever is …)
    else:
        if toks[0] in ("जे", "ते", "ज्या", "त्या") and len(toks) > 1 and toks[1].startswith("धम्म"):
            return ("m", "pl")
        if toks[0] in ("जे", "ते") and len(toks) > 1 and toks[1] in ("जोडलेले", "वेगळे", "समाविष्ट", "असमाविष्ट", "सम्प्रयुक्त",
                                                                  "विप्रयुक्त", "संगृहीत", "असंगृहीत"):
            return ("n", "sg")          # «जे जोडलेले आहे, …»
    if toks[-1] in ("जो", "जे"):     # «… उसके आधार पर जो सम्प्रयुक्त है» (the section names: whatever is …)
        return ("m", "sg") if LG.lg == "hi" else ("n", "sg")
    # the subject phrase: up to the first count («तीन स्कन्धों», «कितनों», «एका स्कन्धात») or postposition phrase
    head = None
    for i, t in enumerate(toks):
        nxt = toks[i + 1] if i + 1 < len(toks) else ""
        nx2 = toks[i + 2] if i + 2 < len(toks) else ""
        if re.fullmatch(NUM, t) and re.match(CNT, nxt) and not nx2.startswith("प्रत्यय") or t in ("कितनों", "कितने", "कितनी", "किती", "कोणत्याही", "किसी"):
            break
        if t in ("से", "में", "के", "का", "की", "साथ"):
            # a modifier before the head («सुख के साथ होने वाले धम्म», «आँख का आयतन»), or, «X की धातु», «X के प्रत्यय से होने वाले Y»: the genitive belongs to the phrase
            continue
        if LG.lg == "mr" and re.search(r"(?:शी|पासून|सोबत|ांत|ात|ूत|ूंत)$", t) and head is not None and t not in LG.gender:
            break
        base = t.split("-")[-1]
        for cand in (base, re.sub(r"(?:ों|ें|ाएँ|ाओं|ियाँ|ियों|ाँ|े|ां|ाचा|ाची|ाचे|ाच्या)$", "", base)):
            if cand in LG.gender:
                head = cand; break
        else:
            if head is None and t.startswith("धम्म"):
                head = "धम्म"
    if head is None:
        return None
    return (LG.gender[head], None)


def _attr(after, LG):
    """a title: «आस्रवों से विप्रयुक्त, पर उनका विषय बनने वाले धम्म», no finite verb before the धम्म of the same «…» piece"""
    piece = re.split(r"[…?।;]|\.(?!\.)", after)[0]
    d = re.search(W + r"धम्म(ां\S*|ों)?" + E, piece)
    if d and not LG.verb.search(piece[:d.start()]):
        return ("obl", None) if d.group(1) else ("m", "pl")
    return None


HI_FORMS = {("m", "sg"): "जुड़ा", ("f", "sg"): "जुड़ी", ("m", "pl"): "जुड़े", ("f", "pl"): "जुड़ी", ("obl", None): "जुड़े"}
MR_STEM = {"सम्प्रयुक्त": "जोडलेल", "विप्रयुक्त": "वेगळ"}
MR_END = {("m", "sg"): "ा", ("f", "sg"): "ी", ("n", "sg"): "े", ("m", "pl"): "े", ("f", "pl"): "्या", ("n", "pl"): "ी",
          ("obl", None): "्या"}


def agree(block, LG, term, log, sents=None):
    """replace every `term` (सम्प्रयुक्त / विप्रयुक्त) in a masked block by the agreeing form; -> (block, n, errors)"""
    errs, out, last = [], [], 0
    sents = _sentences(block)
    for m in re.finditer(W + term + E, block):
        after = block[m.end():m.end() + 60]
        # attributive: Hindi before धम्म / धम्मों; Marathi before a noun phrase (धम्म / धम्मांशी …)
        if LG.lg == "hi" and re.match(r" धम्म(?:ों)?" + E, after):
            key = ("obl", None)
        elif LG.lg == "mr" and re.match(r" धम्मां", after):
            key = ("obl", None)
        elif LG.lg == "mr" and re.match(r" धम्म" + E, after):
            key = ("m", "pl")
        elif re.match(r" (?:" + NUM + r")[;,]", after) and not re.match(r" (?:एक|एका)\b", after):
            key = ("obl", None) if LG.lg == "hi" else ("n", "pl")     # «मनाशी जोडलेली दोन» (पदे); the verse «मन से सम्प्रयुक्त दो» (^3-316)
        elif _attr(after, LG):
            key = _attr(after, LG)
        else:
            # number: the finite verb after the term in the same sentence (or right after «…»)
            v = LG.verb.search(re.split(r"[?।.;]", after)[0] if LG.lg == "hi" else re.split(r"[?।;]|\.(?!\.)", after)[0])
            num = None
            if v:
                num = "pl" if v.group(1) in ("हैं", "आहेत", "नाहीत", "असतात") else "sg"
            # subject: walk back through the sentences
            si = max(i for i, (a, b) in enumerate(sents) if a <= m.start())
            g = None
            j = si
            while j >= 0:
                a, b = sents[j]
                seg = block[a:m.start()] if j == si else block[a:b]
                if not CONT.match(seg):
                    g = _head(seg, LG)
                    if g:
                        break
                j -= 1
            if not g:
                errs.append(f"no subject: …{block[max(0, m.start() - 120):m.end() + 20]}…")
                out.append(block[last:m.end()]); last = m.end(); continue
            gender, n0 = g
            num = num or n0 or "sg"
            if gender == "m" and n0 == "pl":
                num = "pl"
            key = (gender, num)
        if LG.lg == "hi":
            rep = HI_FORMS[key] if term == "सम्प्रयुक्त" else "अलग"
        else:
            rep = MR_STEM[term] + MR_END[key]
        log[rep] = log.get(rep, 0) + 1
        out.append(block[last:m.start()] + rep); last = m.end()
    out.append(block[last:])
    return "".join(out), sum(log.values()), errs


# asaṅgahita in the Pāli: at a word start, or after «-ena» in the joined section names (saṅgahitenaasaṅgahita-), not the
# «-enasaṅgahita-» of saṅgahitena saṅgahita
ASG = r"(?<![a-zāīūṃñṅṇṭḍḷ])asaṅgahit|(?<=ena)asaṅgahit|(?<=hitā)saṅgahit"   # + saṅgahitā-asaṅgahita (sandhi)
# (key, Pāli anchor (MINUS …), [(regex, replacement)]) per language; run in this order
HI = [
    ("saṅgahena", r"saṅgahena", [(W + "के संग्रह से" + E, "के हिसाब से")]),
    ("saṅgaha noun", r"saṅgah(?!it|en)",
     [(W + r"संग्रह और असंग्रह(?= (?:की|का|के|से|में)" + E + ")", "वर्गीकृत होने और अवर्गीकृत होने"),
      (W + "संग्रह और असंग्रह" + E, "वर्गीकृत होना और अवर्गीकृत होना"),
      (W + "असंग्रह" + E, "अवर्गीकृत होना"), (W + "संग्रह" + E, "वर्गीकृत होना")]),
    ("sampayoga noun", r"sampayog|vippayog",
     [(W + r"सम्प्रयोग और विप्रयोग(?= (?:की|का|के|से|में)" + E + ")", "जुड़े होने और अलग होने"),
      (W + "सम्प्रयोग और विप्रयोग" + E, "जुड़ा होना और अलग होना"),
      (W + "विप्रयोग" + E, "अलग होना"), (W + "सम्प्रयोग" + E, "जुड़ा होना")]),
    ("asaṅgahita", ASG, [(W + "असंगृहीत" + E, "अवर्गीकृत")]),
    ("saṅgahita", r"saṅgahit|saṅgahaṃ gat MINUS " + ASG, [(W + "संगृहीत" + E, "वर्गीकृत")]),
    ("vippayutta", r"vippayutt", [(W + "विप्रयुक्त" + E, "अलग")]),
    ("sampayutta", r"sampayutt", "AGREE सम्प्रयुक्त"),
]
MR = [
    ("saṅgahena", r"saṅgahena", [(r"(?<=च्या) संग्रहाने" + E, " दृष्टीने")]),
    ("saṅgaha noun", r"saṅgah(?!it|en)",
     [(W + "संग्रह आणि असंग्रह यांचे" + E, "समाविष्ट असण्याचे आणि असमाविष्ट असण्याचे"),
      (W + "संग्रह आणि असंग्रह" + E, "समाविष्ट असणे आणि असमाविष्ट असणे"),
      (W + "असंग्रह" + E, "असमाविष्ट असणे"), (W + "संग्रह" + E, "समाविष्ट असणे")]),
    ("sampayoga noun", r"sampayog|vippayog",
     [(W + "सम्प्रयोग आणि विप्रयोग यांचे" + E, "जोडलेले असण्याचे आणि वेगळे असण्याचे"),
      (W + "सम्प्रयोग आणि विप्रयोग" + E, "जोडलेले असणे आणि वेगळे असणे"),
      (W + "विप्रयोग" + E, "वेगळे असणे"), (W + "सम्प्रयोग" + E, "जोडलेले असणे"),
      (W + "कशाशीही सम्प्रयुक्त आढळत" + E, "कशाशीही जोडलेली आढळत")]),     # sampayoge na labbhati (^3-305, ^3-408)
    ("asaṅgahita", ASG, [(W + "असंगृहीत" + E, "असमाविष्ट")]),
    ("saṅgahita", r"saṅgahit|saṅgahaṃ gat MINUS " + ASG, [(W + "संगृहीत" + E, "समाविष्ट")]),
    ("vippayutta", r"vippayutt", "AGREE विप्रयुक्त"),
    ("sampayutta", r"sampayutt", "AGREE सम्प्रयुक्त"),
]


def _pcount(spec, pali):
    parts = spec.split(" MINUS ")
    return max(len(re.findall(parts[0], pali)) - sum(len(re.findall(x, pali)) for x in parts[1:]), 0)


def run(data, P, lg, mask, log_rows, EXP=None):
    """data: [(chapter, [[id, text]], tail)]; P: id -> lower-case Pāli. -> errors"""
    LG = Lang(lg)
    errors = []
    for key, spec, subs in (HI if lg == "hi" else MR):
        n = 0; blocks = 0; diff = []; forms = {}
        for ch, bl, _ in data:
            for b in bl:
                m, restore = mask(b[1])
                pc = _pcount(spec, P.get(b[0], ""))
                if isinstance(subs, str):
                    term = subs.split()[1]
                    hc = len(re.findall(W + term + E, m))
                    if not hc:
                        continue
                    if pc == 0:
                        errors.append(f"d30 {key} ^{b[0]}: {hc} in a block whose Pāli lacks the term"); continue
                    m2, _, errs = agree(m, LG, term, forms)
                    errors += [f"d30 {key} ^{b[0]}: {e}" for e in errs]
                    k = hc
                else:
                    k = 0; m2 = m
                    for rx, rep in subs:
                        m2, kk = re.subn(rx, rep, m2); k += kk
                    if not k:
                        continue
                    if pc == 0:
                        errors.append(f"d30 {key} ^{b[0]}: {k} in a block whose Pāli lacks the term"); continue
                if k != pc:
                    diff.append(f"{b[0]}:{k}/{pc}")
                b[1] = restore(m2); n += k; blocks += 1
        log_rows.append((key, n, blocks, forms, diff))
        if EXP is not None and EXP.get(key) is not None and EXP[key] != n:
            errors.append(f"d30 {key}: {n} != frozen {EXP[key]}")
    return errors
