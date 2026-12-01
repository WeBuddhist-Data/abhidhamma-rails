# review6: Q&A predicate agreement for singular subjects of the form «<genitive> HEAD» / «HEAD-compound» at the start of a
# sentence (… धातू m, … इन्द्रिय n, … स्कन्ध m, … आयतन n, … सत्य n, … स्पर्श m, … चेतना/वेदना/संज्ञा f, … प्रतिसम्भिदा f,
# … सम्बोध्यंग n, … ऋद्धिपाद m, … हेतू m). Checks predicate forms up to the sentence end; stops at «, <numeral>» (a new subject).
# usage: headscan.py
import sys, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from blk import load
HEADS = {'धातू': 'm', 'स्कन्ध': 'm', 'स्पर्श': 'm', 'हेतू': 'm', 'ऋद्धिपाद': 'm', 'आहार': 'm', 'अनुशय': 'm',
         'इन्द्रिय': 'n', 'आयतन': 'n', 'सत्य': 'n', 'सम्बोध्यंग': 'n', 'विज्ञान': 'n', 'चित्त': 'n', 'ज्ञान': 'n',
         'चेतना': 'f', 'वेदना': 'f', 'संज्ञा': 'f', 'प्रतिसम्भिदा': 'f', 'प्रज्ञा': 'f', 'स्मृती': 'f', 'प्रतिपदा': 'f'}
OK = {'m': r'(ला|णारा|यचा|ावाचा|असतो|नसतो|होतो)', 'f': r'(ली|णारी|यची|ावाची|असते|नसते|होते)', 'n': r'(ले|णारे|यचे|ावाचे|असते|नसते|होते)'}
ALL = r'(लेला|लेली|लेले|णारा|णारी|णारे|यचा|यची|यचे|ावाचा|ावाची|ावाचे|असतो|असते|नसतो|नसते)'
NUM = 'दोन|तीन|चार|पाच|सहा|सात|आठ|नऊ|दहा|अकरा|बारा|तेरा|चौदा|पंधरा|सोळा|सतरा|अठरा|बावीस'
START = re.compile(r'^(?:“)?((?:\S+(?:चा|ची|चे|च्या) )?(?:\S+-)?(' + '|'.join(HEADS) + r'))(?= )')
if __name__ == '__main__':
    N, order = load('now'); hits = 0; per = {}
    for r, c in order:
        for i, ln in enumerate(N[r]):
            for sent in re.split(r'(?<=[.?;])\s+', ln):
                m = START.match(sent)
                if not m: continue
                g = HEADS[m.group(2)]
                rest = sent[m.end():]
                cut = re.search(r'[,;] (?:' + NUM + r') ', rest)
                if cut: rest = rest[:cut.start()]
                cut = re.search(r'[,;] (?:\S+(?:चा|ची|चे) )?(?:\S+-)?(?:' + '|'.join(HEADS) + r') ', rest)
                if cut: rest = rest[:cut.start()]
                bad = []
                for w in rest.split():
                    w0 = w.strip(',.;:?“”…')
                    if re.search(ALL + '$', w0) and not re.search(OK[g] + '$', w0):
                        bad.append(w0)
                if bad:
                    hits += 1; per[r] = per.get(r, 0) + len(bad)
                    print(f'^{r}.{i}\t[{c}]\t{m.group(1)}({g})\t{" ".join(bad[:6])}\t{sent[:200]}')
    print('hits', hits, file=sys.stderr)
    print(' '.join(f'^{r}({k})' for r, k in per.items()), file=sys.stderr)
