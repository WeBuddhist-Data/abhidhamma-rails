"""Step 5 scans for the Marathi pi-3 (mr-brief): every count must be 0 (the listed exceptions are counted apart).
1. leftover plain wording (no plain paraphrase where the Pāli has the term): the plain words the swap replaces;
2. no धर्म / कर्म (except कर्मान्त); 3. no चेतना for *viññāṇa* (a चेतना in a line whose Pāli has no *cetan*);
4. no «अंशतः», «समाविष्ट», «जोडलेल्या», «वेगळ्या», «बाहेर» for the method terms; 5. no इंद्रिय-क्षेत्र / तत्त्व / समूह;
6. agreement: a feminine / oblique adjective before a direct धम्म, «ज्या / त्या धम्म», a genitive whose gender does not fit
   the std noun (धातू m, भव m, आयतन n, विज्ञान n, इन्द्रिय n, उपादान n, वेदना f …), a feminine participle predicate;
7. the footnotes: every marker has one definition in its chapter, numbered 1…n in reading order through the book.
usage: scans.py [DIR]   (default: the chapters in AI_translation/marathi/)"""
import sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *

d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
data = load(d)
PL = {i: [re.sub(r"\[[^\]]*\]", " ", l).lower() for l in t.split("\n") if l.strip()] for i, t in pali_raw().items()}
LT = L
NB = r"(?<![" + LT + r"\-])"; NE = r"(?![" + LT + r"])"

LEFT = ["घटना", "समूह", "तत्त्व", "इंद्रिय-क्षेत्र", "क्षमत", "अनुभूती", "ओळख", "मानसिक रचन", "संपर्क", "इराद", "मनोयोग",
        "आरंभिक विचार", "सततचा विचार", "उल्हास", "समभाव", "खिन्नत", "अज्ञान", "आसक्ती", "मनाचे मळ", "बंधन", "गाठी", "जोखड",
        "अडथळ", "चुकीची धारणा", "चुकीच्या धारणे", "मनाच्या सहचर", "परस्परावलंबी", "सजगत", "उत्साह", "एकाग्रत", "उत्पत्ती",
        "म्हातारपण", "मानसिक बाजू", "मूळ भौतिक घटक", "योग्य प्रयत्न", "सिद्धीच", "अमर्याद भाव", "ध्यानाची अवस्था",
        "जागृतीच", "मनाच्या विषयां", "कर्माच", "साखळी", "पद्धत", "जीवनशक्ती"]
SCANS = {
    "1 leftover plain wording": [(NB + re.escape(w), None) for w in LEFT],
    "2 धर्म / कर्म (not कर्मान्त)": [(NB + r"धर्म", None), (NB + r"कर्म(?!ान्त)", None)],
    "4 method terms (अंशतः, समाविष्ट, जोडलेल्या, वेगळ्या, बाहेर)": [(NB + w, None) for w in ("अंशतः", "समाविष्ट", "जोडलेल", "वेगळ", "बाहेर")],
    "5 इंद्रिय-क्षेत्र / तत्त्व / समूह": [(NB + w, None) for w in ("इंद्रिय-क्षेत्र", "तत्त्व", "समूह")],
    "6a f / oblique adjective before a direct धम्म": [(r"(?:ल्या|ऱ्या|ळ्या|ची|ली|री) धम्म" + NE, None)],
    "6b «ज्या / त्या / अशा धम्म» (direct)": [(NB + r"(?:ज्या|त्या|अशा|या) धम्म" + NE, None)],
    "6c genitive gender": [(r"(?:ची|ली|णारी) (?:धातू|भव|स्कन्ध|हेतू|आस्रव|परामर्श|ओघ|योग|ग्रन्थ|समुदय|निरोध|नय|स्पर्श|मनस्कार|संस्कार|धम्म|"
                            r"आयतन|विज्ञान|इन्द्रिय|उपादान|आलम्बन|ध्यान|नामरूप|षडायतन|वार्धक्य)" + NE, None),
                           (r"(?:चा|णारा|लेला) (?:आयतन|विज्ञान|इन्द्रिय|उपादान|आलम्बन|ध्यान|नामरूप|षडायतन|वार्धक्य|वेदना|संज्ञा|चेतना|"
                            r"स्मृती|प्रीती|उपेक्षा|अविद्या|तृष्णा)" + NE, None),
                           (r"(?:चे|णारे|लेले) (?:वेदना|संज्ञा|चेतना|स्मृती|प्रीती|उपेक्षा|अविद्या|तृष्णा)" + NE, None),
                           (r"(?:चे|चं) धातू" + NE + r"(?! [^ ]*(?:आयतन|स्कन्ध))", "चे धातू (pl. «विज्ञानाचे सात धातू») allowed"),
                           (r"(?:चे|ते|हे) (?:भव|स्कन्ध)" + NE, None)],
    "6d feminine participle predicate": [(r"(?:ल्या|ऱ्या|ळ्या|ली|ची) (?:आहेत|नाहीत|आहे|नाही)" + NE, None)],
}
res = collections.OrderedDict(); ex = collections.defaultdict(list)
for name, rules in SCANS.items():
    n = 0
    for rx, allow in rules:
        r = re.compile(rx)
        for ch, bl, _ in data:
            for i, c in bl:
                t = re.sub(r"\[[^\]]*\]", "", IDRE.sub("", c))
                t = "\n".join(l for l in t.split("\n") if not l.startswith("[^"))
                for m in r.finditer(t):
                    ctx = t[max(0, m.start() - 30):m.end() + 20].replace("\n", " / ")
                    if allow:
                        if re.search(r"(?:सात|अठरा|सतरा) धातू|चे धातू", ctx) and "धातू" in m.group(0):
                            continue
                    n += 1; ex[name].append(f"{i}: …{ctx}…")
    res[name] = n
# 3: चेतना for viññāṇa: a चेतना in a line whose own Pāli line has no cetan
n3 = 0
for ch, bl, _ in data:
    for i, c in bl:
        m_, _ = mask(c)
        lines = [l for l in m_.split("\n") if l.strip()]
        for k, l in enumerate(lines):
            if l.startswith("#") or l.startswith("[^"):
                continue
            if re.search(NB + r"चेतन", l) and (k >= len(PL[i]) or "cetan" not in PL[i][k]):
                n3 += 1; ex["3 चेतना for viññāṇa"].append(f"{i}: {l[:80]}")
res["3 चेतना for viññāṇa"] = n3
# 7: footnotes paired, in order
FM = re.compile(r"\[\^(\d+)\](?!:)"); FD = re.compile(r"^\[\^(\d+)\]: ", re.M)
marks, defs, bad = [], [], []
for ch, bl, tail in data:
    t = "".join(c for _, c in bl) + tail
    mk = [int(x) for x in FM.findall(t)]; df = [int(x) for x in FD.findall(t)]
    if mk != df: bad.append(ch)
    marks += mk; defs += df
ok7 = marks == list(range(1, len(marks) + 1)) and defs == marks and not bad
res["7 footnotes paired, in order"] = 0 if ok7 else 1
for k, v in res.items():
    print(f"{'OK ' if v == 0 else 'BAD'} {k}: {v}")
    for e in ex[k][:6]:
        print("     ", e)
print("footnotes", len(marks), "markers,", len(defs), "definitions", ("chapters off: " + str(bad)) if bad else "")
