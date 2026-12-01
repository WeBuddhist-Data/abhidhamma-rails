# review6: attributes of «… धातू उत्पन्न झालेला असतो» (manodhātu / manoviññāṇadhātu, m sg) that still carry the
# neuter of the old «तत्त्व»: n-sg forms (…असलेले, …करणारे, …नसलेले, …जोडलेले, …वेगळे) in the same clause, before the
# noun or after it up to «त्या वेळी». usage: dhatu.py
import sys, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from blk import load
NF = re.compile(r'(?<![ऀ-ॿ])(\S*(?:असलेले|करणारे|नसलेले|जोडलेले|वेगळे))(?=[, …]|$)')
if __name__ == '__main__':
    N, order = load('now'); tot = 0; blocks = []
    for r, c in order:
        k = 0
        for ln in N[r]:
            for m in re.finditer(r'धातू (?:उत्पन्न झालेला असतो|उत्पन्न होतो)', ln):
                s = max(ln.rfind('?', 0, m.start()), ln.rfind('. ', 0, m.start()), 0)
                e = ln.find('त्या वेळी', m.end()); e = len(ln) if e < 0 else e
                seg = ln[s:m.start()] + ' ' + ln[m.end():e]
                k += len(NF.findall(seg))
        if k: tot += k; blocks.append(f'^{r}({k})')
    print(len(blocks), 'blocks,', tot, 'forms:', ' '.join(blocks))
