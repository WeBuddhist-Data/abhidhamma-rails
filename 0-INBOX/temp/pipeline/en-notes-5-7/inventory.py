"""Every note of English pi-N (durchen marker, footnote marker, inline bracket) beside the Pali root's marker group in the same place."""
import re, sys, csv
from pathlib import Path
R = Path(__file__).resolve().parents[4]; H = Path(__file__).parent; n = sys.argv[1]
def load(p):
    t = (R/p).read_text(encoding='utf-8').replace('\r\n','\n')
    fm = re.match(r'---\n.*?\n---\n', t, re.S); t = t[fm.end():] if fm else t
    defs = dict(re.findall(r'^\[\^([df]\d+)\]: (.*)$', t, re.M))
    m = re.search(r'^\[\^[df]\d+\]: ', t, re.M); body = t[:m.start()] if m else t
    blocks, cur = {}, []
    for l in body.split('\n'):
        if not l.strip(): cur = []; continue
        if l.startswith('![['): continue
        cur.append(l); k = re.search(r' \^(\S+)$', l)
        if k: blocks[k.group(1)] = '\n'.join(cur); cur = []
    return blocks, defs
MARK = r'\[\^[df]\d+\]'
P, pd = load(f'1-SOURCES/Text/pi-{n}.md')
A, ad = load(f'AI_translation/english/pi-{n}-english-plain.md')
T, td = load(f'3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/pi-{n}-english-plain.md')
INL = r'\[(?!\^)[^\]\[]*(?:\[[^\]\[^]*\][^\]\[]*)*\]' + (r'|\{[^}]*\}' if n == '7' else '')
out, bad = [], []
for b in P:
    g = [re.findall(r'[df]\d+', m.group(0)) for m in re.finditer(f'(?:{MARK})+', P[b])]
    e = [(m.start(), m.group(0)) for m in re.finditer(f'(?:{MARK})+|{INL}', A.get(b, ''))]
    t = [m.group(0) for m in re.finditer(f'(?:{MARK})+|{INL}', T.get(b, ''))]
    if len(g) != len(e): bad.append((b, g, [x for _, x in e]))
    for i in range(max(len(g), len(e))):
        ks = g[i] if i < len(g) else []; pos, x = e[i] if i < len(e) else (0, '')
        out.append([b, i+1, ' '.join(ks), ' || '.join(f'{k}: {pd[k]}' for k in ks), x, ' || '.join(ad[k] for k in re.findall(r'\^([df]\d+)', x)), A[b][max(0,pos-70):pos].replace('\n',' / ')])
print(f'pi-{n}: blocks pali {len(P)} ai {len(A)} track {len(T)} same ids {list(P)==list(A)==list(T)}; notes {len(out)}; mismatched blocks {len(bad)}')
for x in bad: print('  ', x)
print('same text, AI and track without notes:', sum(re.sub(f'{MARK}|↩️|\\s','',A[b]) != re.sub(f'{MARK}|↩️|\\s','',T[b]) for b in A), 'differ')
print('markers', {k: sum(v.count('↩️') for v in d.values()) for k, d in (('pali',P),('ai',A),('track',T))}, 'blocks where track differs from the pali', [b for b in P if P[b].count('↩️') != T[b].count('↩️')][:20])
with open(H/f'inv-{n}.tsv','w',encoding='utf-8',newline='') as f: csv.writer(f,delimiter='\t',quoting=csv.QUOTE_NONE,quotechar=None).writerows([['block','nr','root_keys','root_note','en_note','en_def','before']]+out)
