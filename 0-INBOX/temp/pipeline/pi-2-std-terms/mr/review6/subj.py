# review6: sentence-subject agreement in the question-and-answer and list passages (Marathi pi-2).
# For each sentence that STARTS with a subject phrase ([numeral] [X-]TERM [हा/ही/हे …]), check every predicate participle /
# gerundive / finite verb in the sentence against the subject's gender and number. Prints suspicious sentences.
# usage: subj.py [--all]   (default: only sentences with «काही बाबतींत» or ending in आहे/आहेत/नाही/नाहीत)
import sys, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from blk import load
from gscan import G
PL = {'इन्द्रिये': 'इन्द्रिय', 'आयतने': 'आयतन', 'सत्ये': 'सत्य', 'चित्ते': 'चित्त', 'विज्ञाने': 'विज्ञान', 'नीवरणे': 'नीवरण',
      'स्कन्ध': 'स्कन्ध', 'धातू': 'धातू', 'हेतू': 'हेतू', 'बोध्यंग': 'बोध्यंग', 'प्रतिसम्भिदा': 'प्रतिसम्भिदा', 'वेदना': 'वेदना',
      'संज्ञा': 'संज्ञा', 'चेतना': 'चेतना', 'स्पर्श': 'स्पर्श', 'आहार': 'आहार', 'ऋद्धिपाद': 'ऋद्धिपाद', 'ध्याने': 'ध्यान',
      'स्मृतिप्रस्थाने': 'स्मृतिप्रस्थान', 'प्रधाने': 'प्रधान', 'अप्रमाणे': 'अप्रमाण', 'शिक्षापदे': 'शिक्षापद', 'अंगे': 'अंग'}
EXTRA = {'सत्य': 'n', 'आहार': 'm', 'ऋद्धिपाद': 'm', 'बोध्यंग': 'n', 'सम्बोध्यंग': 'n', 'अप्रमाण': 'n', 'प्रधान': 'n', 'अंग': 'n',
         'स्मृतिप्रस्थान': 'n', 'शिक्षापद': 'n', 'ध्यान': 'n', 'आयतन': 'n', 'सत्य': 'n'}
GG = dict(G); GG.update(EXTRA)
NUM = set('दोन तीन चार पाच सहा सात आठ नऊ दहा अकरा बारा तेरा चौदा पंधरा सोळा सतरा अठरा बावीस एकवीस वीस'.split())
# predicate ending -> set of (gender, number) it can express
END = [('ल्या', {'fp'}), ('णाऱ्या', {'fp'}), ('यच्या', {'fp'}), ('ाच्या', {'fp'}),
       ('लेला', {'ms'}), ('लेली', {'fs', 'np'}), ('लेले', {'ns', 'mp'}),
       ('णारा', {'ms'}), ('णारी', {'fs', 'np'}), ('णारे', {'ns', 'mp'}),
       ('यचा', {'ms'}), ('यची', {'fs', 'np'}), ('यचे', {'ns', 'mp'}),
       ('ावाचा', {'ms'}), ('ावाची', {'fs', 'np'}), ('ावाचे', {'ns', 'mp'})]
VERB = {'असतो': {'ms'}, 'असते': {'fs', 'ns'}, 'असतात': {'mp', 'fp', 'np'}, 'नसतो': {'ms'}, 'नसते': {'fs', 'ns'}, 'नसतात': {'mp', 'fp', 'np'},
        'होतो': {'ms'}, 'होते': {'fs', 'ns'}, 'होतात': {'mp', 'fp', 'np'}, 'आहे': {'ms', 'fs', 'ns'}, 'आहेत': {'mp', 'fp', 'np'},
        'नाही': {'ms', 'fs', 'ns'}, 'नाहीत': {'mp', 'fp', 'np'}}

def subject(words):
    pl = False
    for k, w in enumerate(words[:6]):
        w0 = w.strip(',“”')
        if w0 in NUM: pl = True; continue
        head = w0.split('-')[-1]
        base = PL.get(head, head)
        if base in GG:
            plural = pl or (head != base)
            # skip oblique / genitive (subject must be direct case: next word not a postposition-like form)
            return GG[base] + ('p' if plural else 's'), k
        if k >= 3: break
    return None, None

def form(w):
    w = w.strip(',.;:?“”…')
    if w in VERB: return VERB[w]
    for e, s in END:
        if w.endswith(e): return s
    return None

if __name__ == '__main__':
    N, order = load('now'); n = 0; per = {}
    allm = '--all' in sys.argv
    for r, c in order:
        for i, ln in enumerate(N[r]):
            for sent in re.split(r'(?<=[.?;])\s+', ln):
                if not allm and 'काही बाबतींत' not in sent and not re.search(r'(आहेत?|नाहीत?)[.;]?$', sent.strip()): continue
                ws = sent.split()
                gs, k = subject(ws)
                if not gs: continue
                bad = []
                for j, w in enumerate(ws[k + 1:], k + 1):
                    if re.search(r'(ना|ला|शी|ने|ंना|ांत|ात|ाच्या)$', ws[j + 1].strip(',.') if j + 1 < len(ws) else ''):
                        continue   # attributive participle before an oblique noun
                    f = form(w)
                    if f and gs not in f: bad.append(w)
                if bad:
                    n += 1; per[r] = per.get(r, 0) + len(bad)
                    print(f'^{r}.{i}\t[{c}]\t{gs}\t{" ".join(bad[:8])}\t{sent[:220]}')
    print('hits', n, file=sys.stderr)
    print(' '.join(f'^{r}({k})' for r, k in per.items()), file=sys.stderr)
