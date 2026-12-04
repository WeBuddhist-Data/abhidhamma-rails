import sys, re, unicodedata
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r3_lib import *
from collections import OrderedDict, Counter

# ---- category marks
VC = {
 0: [('M', r'không có sự hướng tâm chỉ có sự duy trì tâm'), ('A', r'không có sự hướng tâm cũng không có sự duy trì tâm'), ('S', r'có sự hướng tâm và sự duy trì tâm')],
 1: [('N', r'không cần dứt bỏ bằng sự thấy chân lý cũng không cần dứt bỏ bằng sự tu tập'), ('D', r'cần dứt bỏ bằng sự thấy chân lý'), ('B', r'cần dứt bỏ bằng sự tu tập')],
 2: [('N', r'không có gốc rễ nào cần dứt bỏ bằng sự thấy chân lý cũng không có gốc rễ nào cần dứt bỏ bằng sự tu tập'), ('D', r'có gốc rễ cần dứt bỏ bằng sự thấy chân lý'), ('B', r'có gốc rễ cần dứt bỏ bằng sự tu tập')],
 3: [('N', r'không dẫn đến sự tích lũy cũng không dẫn đến sự giảm trừ'), ('A', r'dẫn đến sự tích lũy'), ('P', r'dẫn đến sự giảm trừ')]}
PC = {
 0: [('M', r'[Aa]vitakkavicāramatt\w*'), ('A', r'[Aa]vitakkaavicār\w*'), ('S', r'[Ss]avitakkasavicār\w*')],
 1: [('N', r'[Nn]evadassanena nabhāvanāya pahātabb\w*'), ('D', r'[Dd]assanena pahātabb\w*'), ('B', r'[Bb]hāvanāya pahātabb\w*')],
 2: [('N', r'[Nn]evadassanena nabhāvanāya pahātabbahetuk\w*'), ('D', r'[Dd]assanena pahātabbahetuk\w*'), ('B', r'[Bb]hāvanāya pahātabbahetuk\w*')],
 3: [('N', r'[Nn]evācayagāmināpacayagām\w*'), ('P', r'[Aa]pacayagām\w*'), ('A', r'[Āā]cayagām\w*')]}


def mark(s, pats, pali):
    for L, p in pats:
        if pali:
            def f(m):
                w = m.group(0)
                # keep ending letters after stem (last 5 chars) for case
                e = re.search(r'(?:avicār|vicāramatt|hetuk|pahātabb|gām)(?!.*(?:hetuk))(\w*)$', w)
                return '‹' + L + '›' + (e.group(1) if e else '')
            s = re.sub(p, f, s)
        else:
            s = re.sub(p, '‹' + L + '›', s)
    return s


def mask(s):
    seen = {}
    def f(m):
        k = m.group(1)
        if k not in seen:
            seen[k] = str(len(seen) + 1)
        return '‹' + seen[k] + '›'
    return re.sub('‹(.)›', f, s)


def low(s):
    s = s.strip()
    return s[:1].lower() + s[1:]


SPL = re.compile(r'\s*(?:…pe…|…|–|;|\.(?=\s|$))\s*')


def clauses(s):
    s = s.replace('…pe…', '…')
    return [low(x) for x in SPL.split(s) if x.strip(' .')]


if __name__ == '__main__':
    n = int(sys.argv[1])
    f, t = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 10**9)
    a, b = pair(CH[n])
    D = OrderedDict()
    for k, (x, y) in enumerate(zip(a, b)):
        p = mark(x[1], PC[n], True); v = mark(y[1], VC[n], False)
        cp, cv = clauses(p), clauses(v)
        if len(cp) != len(cv):
            print(f'## LEN [{k}] {x[0]} {len(cp)} {len(cv)}\n   {p}\n   {v}')
            continue
        for i, (c, d) in enumerate(zip(cp, cv)):
            cs = re.findall('‹(.)›', c); ds = re.findall('‹(.)›', d)
            if cs != ds:
                print(f'## CAT [{k}] {x[0]}: {c}  ||  {d}')
                continue
            key = (mask(c), mask(d))
            D.setdefault(key, []).append(k)
    out = OrderedDict()
    for (c, d), ks in D.items():
        out.setdefault(c, []).append((d, ks))
    import pickle
    if len(sys.argv) > 4 and sys.argv[4] == 'inc':
        for c, L in out.items():
            if len(L) > 1:
                print('P:', c)
                for d, ks in L:
                    print('    V:', d, len(ks), ks[:5])
    elif len(sys.argv) > 4:
        pass
    else:
        for c, L in out.items():
            if any(f <= ks[0] < t for d, ks in L):
                print('P:', c)
                for d, ks in L:
                    print('    V:', d, f'[{ks[0]} x{len(ks)}]')
