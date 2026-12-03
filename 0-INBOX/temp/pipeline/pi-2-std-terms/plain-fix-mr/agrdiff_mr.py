"""word diff out-same (the colleague's std, plain stages only) vs out-pi1; hunks that are not term swaps (agreement etc.),
grouped by form, with an example block -> agrdiff-mr.txt"""
import re, pathlib, difflib, collections, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from bdiff import blocks
A, B = blocks("out-same"), blocks("out-pi1")
TERM = re.compile("चक्षु|श्रोत्र|घ्राण|जिह्व|काय|मनो|विज्ञान|इन्द्रिय|सौमनस्य|दौर्मनस्य|आनंद|खिन्नत|काम|छन्द|इच्छ|अनुशय|सुप्त|प्रवृत्ती|"
                  "समुदय|उत्पत्ती|निरोध|अंत|लोप|प्रतिपद|वाटचाल|अभिज्ञ|उच्च|ज्ञान|व्यायाम|प्रयत्न|मान|अहंकार|समापत्ती|प्राप्ती|विमुक्ती|मुक्ती|"
                  "अर्हत|ससंस्कारिक|प्रयास|जरामरण|वार्धक्य|मृत्यू|परिदेव|विलाप|उपायास|निराश|अष्टांगिक|अंग|क्रोध|राग|दृष्टी|मत|स्मृतिमान|सजग|"
                  "सम्प्रजान|जाणीव|नाम|रूप|षडायतन|आयतन|डोळ|कान|नाक|जीभ|जिभ|शरीर|विभव|भव|अस्तित्व|उपादाय|महाभूत|आधारले|मात्सर्य|कंजु|"
                  "धातू|योग|ओघ|संज्ञ|चेतन|इराद|विपाक|परिणाम|कम्म|सुख|मार्ग|च्युती|हिंसा|ऋद्धिपाद|वीर्य|चित्त|आस्रव|उपादान|आसक्ती|तृष्ण|विषय|विचार|लोक|पुंज|स्कन्ध|मिथ्या|चुकीच")
groups = collections.defaultdict(list)
for bid in A:
    a, b = A[bid].split(" "), B[bid].split(" ")
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal": continue
        o, n = " ".join(a[i1:i2]), " ".join(b[j1:j2])
        if TERM.search(o) or TERM.search(n): continue
        groups[(o, n)].append(bid)
out = []
for (o, n), ids in sorted(groups.items(), key=lambda x: -len(x[1])):
    out.append(f"{len(ids):4}  «{o}» → «{n}»  {' '.join(ids[:6])}")
pathlib.Path("agrdiff-mr.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out), "non-term hunk forms;", sum(len(v) for v in groups.values()), "hunks")
