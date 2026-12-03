import sys, re, collections
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6')
import blk
N, o = blk.load('now'); P, _ = blk.load('pi')
def cm(s):
    s = re.sub(r'\[\^\d+\]', '', s); s = re.sub(r'\s*\([^)]*\)', '', s); s = re.sub(r'\[[^\]]*\]', '', s)
    return re.sub(r'\s+', ' ', s).strip(' ,.;')
def cp(s):
    s = re.sub(r'\[[^\]]*\]', '', s); s = re.sub(r'\(([^)]*)\)', r'\1', s)
    return re.sub(r'\s+', ' ', s).strip(' ,.;').lower()
def segs(t, pali):
    t = t.replace('…pe…', ' PE ').replace('…पे०…', ' PE ')
    parts = re.split(r'…|\n|(?<=[.?;])\s+', t)
    return [x for x in parts if x.strip() and x.strip() != 'PE']
G = collections.defaultdict(lambda: collections.defaultdict(list)); mism = 0
for r in o:
    a = segs(P[r][1], 1); b = segs(N[r][1], 0)
    if len(a) != len(b): mism += 1; continue
    for x, y in zip(a, b): G[cp(x)][cm(y)].append(r)
multi = {k: v for k, v in G.items() if len(v) > 1}
print('segments', len(G), 'multi', len(multi), 'blocks not aligned', mism)
with open('ident.out', 'w', encoding='utf-8') as f:
    for k, v in sorted(multi.items(), key=lambda kv: -sum(len(x) for x in kv[1].values())):
        f.write('PI: ' + k[:160] + '\n')
        for m, rs in sorted(v.items(), key=lambda x: -len(x[1])): f.write(f'   {len(rs)} [{" ".join(rs[:6])}] {m[:300]}\n')
