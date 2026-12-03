# Usage: python3 -I -X utf8 blk.py show REF... | grep REGEX [now|bk|pi|p1] | diff REF... | refs FILE
import sys, re, os, glob, difflib
S = '/private/tmp/claude-501/-Users-lobsangtseten-Desktop-Abhidhamma-rails-abhidhamma-rails/dc1a3a3b-932a-40b3-bfd2-a095ac02e53f/scratchpad'
IDRX = re.compile(r'\^([0-9A-Za-z-]+)\s*$')
def load(which):
    d = {}; order = []
    for f in sorted(glob.glob(f'{S}/{which}/*.md')):
        fn = os.path.basename(f)
        buf = []
        for line in open(f, encoding='utf-8'):
            line = line.rstrip('\n')
            m = IDRX.search(line)
            if m:
                buf.append(line[:m.start()].rstrip())
                ref = m.group(1)
                d[ref] = (fn, '\n'.join(x for x in buf if x.strip()))
                order.append(ref); buf = []
            elif line.startswith('[^') and ']:' in line[:8]:
                d.setdefault('FN:'+fn, []).append(line) if False else None
                buf.append(line) if False else None
            else:
                buf.append(line)
    return d, order
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'show':
        N, _ = load('now'); B, _ = load('bk'); P, _ = load('pi')
        for r in sys.argv[2:]:
            print('==', r, N.get(r, ('?',))[0]); print('PI:', P.get(r, ('', ''))[1]); print('NOW:', N.get(r, ('', ''))[1]); print()
    elif cmd == 'bk':
        B, _ = load('bk')
        for r in sys.argv[2:]: print('BK', r, B.get(r, ('', ''))[1]); print()
    elif cmd == 'grep':
        w = sys.argv[3] if len(sys.argv) > 3 else 'now'
        D, order = load(w); rx = re.compile(sys.argv[2]); n = 0
        for r in order:
            t = D[r][1]
            for m in rx.finditer(t):
                n += 1
                if n <= int(os.environ.get('MAX', '40')):
                    print(r, D[r][0], '…' + t[max(0, m.start()-60):m.end()+60].replace('\n', ' ') + '…')
        print('TOTAL', n)
    elif cmd == 'diff':
        N, _ = load('now'); B, _ = load('bk')
        for r in sys.argv[2:]:
            a = B[r][1].split(); b = N[r][1].split()
            sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
            print('==', r)
            for op, i1, i2, j1, j2 in sm.get_opcodes():
                if op != 'equal': print(f'  {op}: [{" ".join(a[i1:i2])}] -> [{" ".join(b[j1:j2])}]')
