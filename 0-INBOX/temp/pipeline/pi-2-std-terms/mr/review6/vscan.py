# review6: verb / participle / adjective agreement right after or right before a gender-changed term (Marathi pi-2).
# A) TERM + verb/participle whose gender cannot fit (sg base form of TERM)
# B) relative clause «जो/जी/जे … TERM असते/असतो, तोही/तीही/तेही» with mismatched pronouns
# C) participle / adjective immediately before TERM (…णारा/…लेला/…ली/…ले TERM)
# usage: vscan.py [now|bak]
import sys, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from blk import load
from gscan import G
DEV = r'ऀ-ॿ'
TERMS = sorted(G, key=len, reverse=True)
T = '(' + '|'.join(TERMS) + ')'
END = r'(?=[ ,.;:?–)\]]|$)'
# endings: m sg -ा / -तो ; f sg -ी / -ते ; n sg -े / -ते
def gend_of(word):
    if re.search(r'(असतो|होतो|आहे)$', word):  # आहे is neutral
        return {'असतो': 'm', 'होतो': 'm'}.get(word[-4:], None) if not word.endswith('आहे') else None
    if word.endswith('ला') or word.endswith('णारा') or word.endswith('लेला'): return 'm'
    if word.endswith('ली') or word.endswith('णारी'): return 'f|npl'
    if word.endswith('ले') or word.endswith('णारे'): return 'n|mpl'
    return None

rxA = re.compile(r'(?<![' + DEV + r'])' + T + END + r' ((?:[' + DEV + r']+(?:ला|ली|ले))|असतो|असते|होतो|होते)(?![' + DEV + r'])')
rxC = re.compile(r'(?<![' + DEV + r'])([' + DEV + r']+(?:णारा|णारी|णारे|लेला|लेली|लेले)) ' + T + END)

def fits(g, a, verb=None):
    if verb in ('असतो', 'होतो'): return g == 'm'
    if verb in ('असते', 'होते'): return g in ('f', 'n')
    if a is None: return True
    if g == 'm': return a in ('m', 'n|mpl')
    if g == 'f': return a.startswith('f')
    if g == 'n': return a.startswith('n') or a == 'f|npl'  # n pl uses -ी: allow (base form ambiguity)

if __name__ == '__main__':
    kind = sys.argv[1] if len(sys.argv) > 1 else 'now'
    D, order = load(kind); n = 0
    for r, c in order:
        for i, ln in enumerate(D[r]):
            for m in rxA.finditer(ln):
                t, w = m.group(1), m.group(2)
                verb = w if w in ('असतो', 'असते', 'होतो', 'होते') else None
                a = gend_of(w) if not verb else None
                # n sg must not take -ी (that is n pl / f); allow only when the term is plural-looking (skip)
                bad = not fits(G[t], a, verb)
                if G[t] == 'n' and a == 'f|npl': bad = True
                if bad:
                    n += 1; s = max(0, m.start() - 40); e = min(len(ln), m.end() + 25)
                    print(f'A\t^{r}.{i}\t[{c}]\t{t}({G[t]}) {w}\t{ln[s:e]}')
            for m in rxC.finditer(ln):
                w, t = m.group(1), m.group(2)
                a = gend_of(w); g = G[t]
                bad = (g == 'm' and a.startswith('f')) or (g == 'f' and not a.startswith('f')) or (g == 'n' and a == 'm')
                if g == 'n' and a == 'f|npl': bad = True
                if bad:
                    n += 1; s = max(0, m.start() - 25); e = min(len(ln), m.end() + 25)
                    print(f'C\t^{r}.{i}\t[{c}]\t{w} {t}({g})\t{ln[s:e]}')
    print('hits', n, file=sys.stderr)
