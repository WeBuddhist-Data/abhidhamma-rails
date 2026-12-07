"""Step 5 scans for the Hindi pi-4 (hi-brief.md): on the written chapters (or DIR), with the variant brackets and the
first-use Pāli brackets masked (common.mask), the footnote definitions left out:
 nuqta (none expected), धर्म / कर्म (none, except कर्मान्त), चेतना in a block whose Pāli has viññāṇ (none),
 the old phrase-long person paraphrases of D37 (none), the old plain wordings «मन के मैल», «अवस्थाओं», «शिक्षाओं»,
 «इंद्रिय», «पवित्र जीवन» (none), footnotes paired (each [^n] once as a marker and once as a definition, 1…N in order).
usage: scans.py [DIR]"""
import sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
Pi = pali_index()
FNDEF = re.compile(r"(?m)^\[\^(\d+)\]: .*$")
NUQ = re.compile("[\u0900-\u097f]*(?:[\u0915\u0916\u0917\u091c\u092b]\u093c|[\u0958-\u095b\u095e\u095f])[\u0900-\u097f]*")  # क़ ख़ ग़ ज़ फ़ य़ (not ड़ ढ़)
OLD = ["धारा में प्रवेश कर चुका", "एक बार लौटने वाला", "फिर न लौटने वाला", "पूर्ण रूप से जागृत बुद्ध", "एकाकी बुद्ध",
       "दोनों प्रकार से मुक्त", "प्रज्ञा द्वारा मुक्त", "शरीर से साक्षी", "सही दृष्टि तक पहुँच", "श्रद्धा द्वारा मुक्त",
       "शिक्षा का अनुसरण करने वाला", "श्रद्धा का अनुसरण करने वाला", "मन के मैल", "अवस्थाओं", "शिक्षाओं", "इंद्रिय",
       "पवित्र जीवन", "हानिकर", "हितकर"]
c = collections.Counter(); ex = collections.defaultdict(list); marks = []; defs = []
for ch, bl, tail in load(d):
    for i, t in bl:
        defs += [int(x) for x in FNDEF.findall(t)]
        body = FNDEF.sub("", t)
        marks += [int(x) for x in re.findall(r"\[\^(\d+)\](?!:)", body)]
        m, _ = mask(body)
        for w in NUQ.findall(m): c["nuqta " + w] += 1; ex["nuqta " + w].append(i)
        for w in re.findall(W + r"(?:धर्म|कर्म)(?!ान्त)[ऀ-ॿ]*", m): c["धर्म/कर्म " + w] += 1; ex["धर्म/कर्म " + w].append(i)
        if "viññāṇ" in Pi.get(i, "") and "चेतना" in m: c["चेतना where the Pāli has viññāṇa"] += 1; ex["चेतना where the Pāli has viññāṇa"].append(i)
        for o in OLD:
            k = m.count(o)
            if k: c["old wording «" + o + "»"] += k; ex["old wording «" + o + "»"].append(i)
    defs += [int(x) for x in FNDEF.findall(tail)]
N = len(marks)
fn_ok = marks == list(range(1, N + 1)) and sorted(defs) == marks
print(f"total findings {sum(c.values())}; footnotes: {N} markers, {len(defs)} definitions, paired and in order: {fn_ok}")
for k, v in c.most_common(): print(v, k, ex[k][:5])
