# review6: pronoun / question-word agreement with the gender-changed and core terms (Marathi pi-2).
# Flags "PRON (0-3 words) TERM" where PRON's gender cannot fit TERM's (sg base form).
# usage: gscan.py [now|bak]   -> prints hits (ref.line, pronoun, term, context)
import sys, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from blk import load
M = 'धम्म संस्कार व्यापाद शमथ ग्रन्थ परामर्श प्रतीत्यसमुत्पाद पृथग्जन भव हेतू योग धातू समुदय विमोक्ष अनुशय छन्द कामच्छन्द उपायास काय विभव कामधातू मिथ्याचार स्पर्श स्कन्ध द्वेष लोभ मोह वितर्क विचार मान क्रोध कायग्रन्थ आस्रव ओघ'.split()
F = 'चेतना संचेतना प्रीती उपेक्षा अभिध्या मुदिता विचिकित्सा अविद्या अनुपश्यना प्रतिसम्भिदा अभिज्ञा च्युती वेदना संज्ञा स्मृती समाधी प्रज्ञा तृष्णा प्रतिपदा श्रद्धा प्रश्रब्धी करुणा मैत्री जिह्वा एकाग्रता'.split()
N = 'विज्ञान इन्द्रिय सम्प्रजन्य अपत्राप्य अनपत्राप्य औद्धत्य मिद्ध नाम वीर्य आलम्बन नीवरण कौकृत्य स्त्यान मात्सर्य शील महाभूत स्मृतिप्रस्थान शिक्षापद नैष्क्रम्य चक्षू श्रोत्र घ्राण सौमनस्य दौर्मनस्य नामरूप षडायतन जरामरण चित्त आयतन ध्यान ज्ञान उपादान'.split()
G = {}
for w in M: G[w] = 'm'
for w in F: G[w] = 'f'
for w in N: G[w] = 'n'
P = {'हा': 'm', 'जो': 'm', 'तो': 'm', 'तोच': 'm', 'हाच': 'm', 'कोणता': 'm', 'तोही': 'm', 'जोही': 'm',
     'ही': 'f|npl', 'जी': 'f|npl', 'ती': 'f|npl', 'तीच': 'f|npl', 'हीच': 'f|npl', 'कोणती': 'f|npl', 'तीही': 'f|npl',
     'हे': 'n|mpl', 'जे': 'n|mpl', 'ते': 'n|mpl', 'तेच': 'n|mpl', 'हेच': 'n|mpl', 'कोणते': 'n|mpl', 'तेही': 'n|mpl'}
# term must be followed by end of word (not an oblique/genitive suffix)
TERMS = sorted(G, key=len, reverse=True)
rx = re.compile(r'(?<![ऀ-ॿ])(' + '|'.join(P) + r')((?: [^ ,.;:–?]+){0,3}?) (' + '|'.join(TERMS) + r')(?=[ ,.;:?–)\]]|$)')

def ok(p, g):
    a = P[p]
    if g == 'm': return a in ('m', 'n|mpl')
    if g == 'f': return a.startswith('f')
    if g == 'n': return a.startswith('n')

if __name__ == '__main__':
    kind = sys.argv[1] if len(sys.argv) > 1 else 'now'
    D, order = load(kind); n = 0
    for r, c in order:
        for i, ln in enumerate(D[r]):
            for m in rx.finditer(ln):
                p, mid, t = m.group(1), m.group(2), m.group(3)
                # skip if an intervening word is itself a noun of the right gender (heuristic) -- keep simple
                if not ok(p, G[t]):
                    n += 1
                    s = max(0, m.start() - 30); e = min(len(ln), m.end() + 30)
                    print(f'^{r}.{i}\t[{c}]\t{p}…{t}({G[t]})\t{ln[s:e]}')
    print('hits', n, file=sys.stderr)
