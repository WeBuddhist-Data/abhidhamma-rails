# review6 helper: parse block files into {ref: [lines]}; show / grep / diff.
# usage: blk.py show REF [REF...]      Pāli, backup, now for each block (line by line)
#        blk.py grep REGEX [--bak] [--pali] [--ch N]   hits with ref and line no
#        blk.py diff REF                word diff backup->now
import sys, os, re, glob, difflib
S = os.environ.get('RV6', '/private/tmp/claude-501/-Users-lobsangtseten-Desktop-Abhidhamma-rails-abhidhamma-rails/dc1a3a3b-932a-40b3-bfd2-a095ac02e53f/scratchpad')
IDRE = re.compile(r'\s\^([0-9A-Za-z-]+)\s*$')

def chap(fn):
    b = os.path.basename(fn)
    return b.split('-')[0] if b[0].isdigit() else 'pre'

ALIAS = {'bak': 'bak2', 'pali': 'pali2'}   # scratch copies of the backup and the Pāli

def load(kind):
    kind = ALIAS.get(kind, kind)
    out = {}; order = []
    for fn in sorted(glob.glob(f'{S}/{kind}/*.md')):
        c = chap(fn); buf = []
        for ln in open(fn, encoding='utf-8').read().split('\n'):
            if ln.startswith('[^') and ']:' in ln[:8]:
                out.setdefault(('FN', c), []).append(ln); continue
            if not ln.strip():
                buf = []; continue
            m = IDRE.search(ln)
            if m:
                ref = m.group(1); buf.append(ln[:m.start()])
                out[ref] = buf; order.append((ref, c)); buf = []
            else:
                buf.append(ln)
    return out, order

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'show':
        P, _ = load('pali'); B, _ = load('bak'); N, _ = load('now')
        for r in sys.argv[2:]:
            r = r.lstrip('^')
            print(f'===== ^{r}')
            for i in range(max(len(P.get(r, [])), len(N.get(r, [])))):
                for tag, D in (('P', P), ('B', B), ('N', N)):
                    L = D.get(r, [])
                    if i < len(L): print(f'{tag}{i}: {L[i]}')
                print()
    elif cmd == 'grep':
        rx = re.compile(sys.argv[2]); kind = 'now'
        if '--bak' in sys.argv: kind = 'bak'
        if '--pali' in sys.argv: kind = 'pali'
        ch = sys.argv[sys.argv.index('--ch') + 1] if '--ch' in sys.argv else None
        D, order = load(kind); n = 0
        for r, c in order:
            if ch and c != ch: continue
            for i, ln in enumerate(D[r]):
                for m in rx.finditer(ln):
                    n += 1
                    s = max(0, m.start() - 60); e = min(len(ln), m.end() + 60)
                    print(f'^{r}.{i} [{c}]: …{ln[s:e]}…')
        print('hits', n, file=sys.stderr)
    elif cmd == 'diff':
        B, _ = load('bak'); N, _ = load('now')
        for r in sys.argv[2:]:
            r = r.lstrip('^'); print(f'===== ^{r}')
            for i, (b, n) in enumerate(zip(B.get(r, []), N.get(r, []))):
                bw, nw = b.split(' '), n.split(' ')
                sm = difflib.SequenceMatcher(None, bw, nw, autojunk=False)
                segs = []
                for op, a1, a2, b1, b2 in sm.get_opcodes():
                    if op != 'equal':
                        segs.append(f"[{' '.join(bw[a1:a2])} → {' '.join(nw[b1:b2])}]")
                print(f'{i}: ' + ' '.join(segs))
