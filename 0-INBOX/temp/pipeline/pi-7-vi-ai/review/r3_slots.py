import sys, re
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r3_lib import *
from r3_clauses import mark, VC, PC, clauses
from r3_lex import ptoks, vtoks, CN, LOC, NUM
from collections import Counter

tot = bad = 0


def cat(s):
    return Counter(re.findall('‹(.)›', s))


for n in range(4):
    a, b = pair(CH[n])
    for k, (x, y) in enumerate(zip(a, b)):
        if x[1].startswith('#'):
            continue
        p = mark(x[1], PC[n], True); v = mark(y[1], VC[n], False)
        cp, cv = clauses(p), clauses(v)
        if len(cp) != len(cv):
            continue
        for c, d in zip(cp, cv):
            c = re.sub(r'\([^)]*\)', '', c); d = re.sub(r'\([^)]*\)', '', d)
            L = [q for q in re.split(r', (?=[^,]*(?:paṭicca|paccayā|saṃsaṭṭh))', c) if re.search(r'(?<!\w)(paṭicca|paccayā|saṃsaṭṭh[oā])(?!\w)', q)]
            R = re.findall(r'(?i)(?:tùy thuộc vào|hòa lẫn với|lấy) (.*?)(?: làm điều kiện)? (?:mà có|mà(?= hiện tượng)) (.*?)(?=, (?:tùy thuộc vào|hòa lẫn với|lấy) |$)', d)
            L2 = []
            for q in L:
                m = re.split(r'(?<!\w)(?:paṭicca|paccayā|saṃsaṭṭh[oā])(?!\w)', q, maxsplit=1)
                if m[1].strip():
                    L2.append(m)
            if not L2 and not R:
                continue
            tot += 1
            if len(L2) != len(R):
                bad += 1
                print('LEN', n, k, c, '||', d); continue
            for (l1, r1), (l2, r2) in zip(L2, R):
                for t, u, w in (('left', l1, l2), ('right', r1, r2)):
                    pc = ptoks(u)[0]; vc = vtoks(w)[0]
                    for z in ('UPP', 'PTS', 'PACCAYO', 'PACCAYA', 'ELL'):
                        pc.pop(z, 0); vc.pop(z, 0)
                    if pc != vc or cat(u) != cat(w):
                        bad += 1
                        print('TOK', n, k, t, '|', u, '|', w, dict(pc - vc), dict(vc - pc))
print('clauses', tot, 'flag', bad)
# counts
print('--- count sequence')
CV = {v: p for p, v, _ in CN}
tc = 0
for n in range(4):
    a, b = pair(CH[n])
    for k, (x, y) in enumerate(zip(a, b)):
        s = x[1]
        seq = []
        for m in re.finditer(r'(?<!\w)(na|no)?(' + '|'.join(sorted(LOC, key=len, reverse=True)) + r')(?!\w)|(?<!\w)(' + '|'.join(sorted(NUM, key=len, reverse=True)) + r')(?!\w)', s.lower()):
            if m.group(2):
                seq.append(('-' if m.group(1) else '') + LOC[m.group(2)])
            else:
                seq.append(NUM[m.group(3)])
        if not any(t in seq for t in ('hetu', 'ārammaṇa', '-hetu', '-ārammaṇa')):
            continue
        tc += 1
        vs = []
        for m in re.finditer(r'(?i)trường hợp (không do )?điều kiện (' + '|'.join(sorted(CV, key=len, reverse=True)) + r')(?!\w)|(?<!\w)(' + '|'.join(sorted(set(NUM.values()), key=len, reverse=True)) + r')(?!\w)', y[1]):
            if m.group(2):
                vs.append(('-' if m.group(1) else '') + CV[m.group(2).lower()])
            else:
                vs.append(m.group(3).lower())
        if seq != vs:
            print('SEQ', n, k, x[0], [t for t in zip(seq, vs) if t[0] != t[1]][:4], len(seq), len(vs))
print('count lines', tc)
