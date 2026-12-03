import sys, difflib, collections
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6')
import blk
N, o = blk.load('now'); B, _ = blk.load('bk')
C = collections.Counter(); W = collections.defaultdict(list)
for r in o:
    a = B[r][1].split(); b = N[r][1].split()
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != 'equal':
            k = (op, ' '.join(a[i1:i2]), ' '.join(b[j1:j2]))
            C[k] += 1; W[k].append(r)
with open(sys.argv[1], 'w', encoding='utf-8') as f:
    for k, n in C.most_common():
        f.write(f'{n}\t{k[0]}\t[{k[1]}]\t[{k[2]}]\t{" ".join(W[k][:8])}\n')
print(len(C), sum(C.values()))
