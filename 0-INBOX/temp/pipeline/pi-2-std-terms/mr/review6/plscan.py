# review6: Q&A predicate agreement for plural subjects «<numeral> HEAD-pl» at the start of a sentence or after «, ».
# usage: plscan.py
import sys, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from blk import load
H = {'धातू': 'm', 'स्कन्ध': 'm', 'स्पर्श': 'm', 'हेतू': 'm', 'ऋद्धिपाद': 'm', 'आहार': 'm', 'अनुशय': 'm', 'संस्कार': 'm', 'धम्म': 'm',
     'इन्द्रिये': 'n', 'आयतने': 'n', 'सत्ये': 'n', 'बोध्यंग': 'n', 'विज्ञाने': 'n', 'चित्ते': 'n', 'नीवरणे': 'n', 'स्मृतिप्रस्थाने': 'n', 'ध्याने': 'n',
     'चेतना': 'f', 'वेदना': 'f', 'संज्ञा': 'f', 'प्रतिसम्भिदा': 'f', 'प्रतिपदा': 'f'}
OK = {'m': r'(ले|णारे|यचे|ावाचे|असतात|नसतात|होतात)', 'f': r'(ल्या|णाऱ्या|यच्या|ावाच्या|असतात|नसतात|होतात)',
      'n': r'(ली|णारी|यची|ावाची|असतात|नसतात|होतात)'}
ALL = r'(लेला|लेली|लेले|लेल्या|णारा|णारी|णारे|णाऱ्या|यचा|यची|यचे|यच्या|ावाचा|ावाची|ावाचे|ावाच्या|असतो|असते|नसतो|नसते)'
NUM = 'दोन|तीन|चार|पाच|सहा|सात|आठ|नऊ|दहा|अकरा|बारा|तेरा|चौदा|पंधरा|सोळा|सतरा|अठरा|बावीस'
RX = re.compile(r'(?:^|[.;,] )(?:“)?(' + NUM + r') (?:\S+ ){0,1}?(' + '|'.join(H) + r')(?= )')
if __name__ == '__main__':
    N, order = load('now'); hits = 0; per = {}
    for r, c in order:
        for i, ln in enumerate(N[r]):
            for m in RX.finditer(ln):
                g = H[m.group(2)]
                rest = ln[m.end():]
                e = re.search(r'[.;?]|, (?:\S+ )?(?:' + NUM + r'|\S+(?:चा|ची|चे) \S+) |, \S+-\S+ ', rest)
                rest = rest[:e.start()] if e else rest
                bad = [w.strip(',.;:?“”…') for w in rest.split() if re.search(ALL + '$', w.strip(',.;:?“”…')) and not re.search(OK[g] + '$', w.strip(',.;:?“”…'))]
                # attributive before an oblique noun is fine
                bad = [b for b in bad if not re.search(r'(ल्या|णाऱ्या)$', b) or g == 'f' or True]
                if bad:
                    hits += 1; per[r] = per.get(r, 0) + len(bad)
                    print(f'^{r}.{i}\t[{c}]\t{m.group(1)} {m.group(2)}({g}p)\t{" ".join(bad[:6])}\t{ln[m.start():m.start()+200]}')
    print('hits', hits, file=sys.stderr)
    print(' '.join(f'^{r}({k})' for r, k in per.items()), file=sys.stderr)
