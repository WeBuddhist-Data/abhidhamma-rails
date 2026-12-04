import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from r9_lib import *
from r9_cat import psplit, vsplit, COND, lem
from collections import OrderedDict, Counter
ACC = {v: k for k, v in COND.items()}
# Pali sentence: nominative part + dative part ending dhammassa + conditions
PRX = re.compile(r"((?:^|(?<=\. )|(?<=\) )|(?<=– ))[A-ZĀĪŪṬḌṆṢÑa][^.()…–]*? dhamm(?:o|ā)) ([^.()…–]*?dhammassa) ((?:[^.()–]*?paccayena paccayo)(?:(?:…pe…|…|,)? ?(?:…)?\s*[a-zāīūṭḍṇḷñṅṃ]+paccayena paccayo)*)")
COL = re.compile(r'([a-zāīūṭḍṇḷñṅṃ]+)paccayena paccayo')
VRX = re.compile(r"((?:^|(?<=\. )|(?<=\) )|(?<=– )|(?<=… ))Hiện tượng [^.()…–]*?) làm điều kiện bằng điều kiện")
M = OrderedDict(); ord_ = Counter(); ex = {}
def sents(s):
    # split into sentences at ". " outside parentheses, and drop parentheses
    s = re.sub(r'\([^()]*\)', ' ', s)
    return [x.strip() for x in re.split(r'(?<=\.)\s+', s) if x.strip() and 'làm điều kiện bằng' in x or 'paccayena paccayo' in x]
if __name__ == '__main__':
    tot = 0
    for ch, i, n, p, v in pairs():
        if p.startswith('#') or 'paccayena paccayo' not in p:
            if 'làm điều kiện bằng' in v: print('VONLY', i)
            continue
        a = sents(p); b = sents(v)
        if len(a) != len(b): print('CNT', i, n, len(a), len(b)); continue
        for s, t in zip(a, b):
            tot += 1
            pc = [re.sub('^paccay', '', c) for c in COL.findall(s)]
            vc = re.findall(r'bằng điều kiện ([a-zà-ỹđ ]+?)(?= cho |…|,| –|\.|$)', t)
            pc2 = [COND.get(c, '?' + c) for c in pc]
            if pc2 != vc: print('COND', i, n, pc2, vc)
            m = re.match(r"(.*?dhamm(?:o|ā)) (.*?dhammassa) ", s)
            mv = re.match(r"(.*?) làm điều kiện bằng điều kiện (.*?) cho (hiện tượng [^…–.]*?)(?=…| –|\.| làm điều kiện|, làm|$)", t)
            if not m or not mv: print('FORM', i, n, s[:150], '|', t[:150]); continue
            for x, X in ((m.group(1), mv.group(1)), (m.group(2), mv.group(3))):
                ps, vs = psplit(x), vsplit(X)
                if 'ceva' in x: ps = [' '.join(ps)]
                if len(ps) != len(vs):
                    if 'ceva' not in x: print('SLOT', i, ps, vs)
                    else: M.setdefault(x.lower(), Counter())[X + ' @' + i] += 1
                    continue
                for q, Q in zip(ps, vs):
                    Q = re.sub('^[Hh]iện tượng ', '', Q); M.setdefault(q, Counter())[Q] += 1; ex.setdefault((q, Q), i)
            if len(pc) > 1:
                k = 'cho-first' if mv and '…' not in mv.group(2) else 'cho-last'
                ord_[k] += 1; ex.setdefault(k, []).append(i)
    print(tot, ord_)
    for k in ord_: print(k, ' '.join(ex[k]))
    import r9_cat, io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        for ch, i, n, p, v in pairs():
            if p.startswith('#'): continue
            A = r9_cat.PREL.findall(p); B = r9_cat.VREL.findall(v)
            if len(A) != len(B): continue
            for (x, y, c), (X, Y, C) in zip(A, B):
                for s, S in ((x, X), (y, Y)):
                    ps, vs = psplit(s), vsplit(S)
                    if 'ceva' in s: ps = [' '.join(ps)]
                    if len(ps) == len(vs):
                        for q, Q in zip(ps, vs): r9_cat.M.setdefault(q, Counter())[re.sub('^[Hh]iện tượng ', '', Q)] += 1
    for k, c in M.items():
        if k in r9_cat.M and len(c) == 1 and set(c) <= set(r9_cat.M[k]): continue
        print(k, '=>', ' || '.join(f'{x} ({m}) {ex.get((k,x),"")}' for x, m in c.items()))
