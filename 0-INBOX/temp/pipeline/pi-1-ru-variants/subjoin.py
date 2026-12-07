"""read-only: per segment, where the joined subtitle texts (old live copy, new) differ, without notes and durchens"""
import difflib, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[4]
rd = lambda p: pathlib.Path(p).read_bytes().decode('utf-8').replace('\r\n', '\n')
sp = lambda t: re.match(r'---\n(.*?\n)---\n(.*)\Z', t, re.S).groups()
NOTE = re.compile(r' \[вариант (?:написания|чтения) [^\[\]]*\]')
ID = re.compile(r' \^([0-9A-Za-z-]+)\s*$')
def segs(t):
    o = {}
    for x in re.sub(r'(?m)^\[\^d\d+\]: .*$', '', sp(t)[1]).split('\n\n'):
        m = ID.search(x.strip())
        if not m: continue
        k = re.sub(r'[a-z]+$', '', m[1]); o[k] = o.get(k, '') + ' ' + ID.sub('', x.strip())
    return {k: re.sub(r'\s+', ' ', NOTE.sub('', re.sub(r'\[\^d\d+\]', '', v))).strip() for k, v in o.items()}
a = segs(rd(R / '3-TRANSFORMATIONS/Translations/ru-Contemporary-Russian-Abhidhamma/pi-1-russian-plain-subtitle.md'))
b = segs(rd(sys.argv[1]))
print('segments', len(a), len(b), list(a) == list(b))
bad = [k for k in a if a[k] != b.get(k)]; print('differ', len(bad))
for k in bad[:8]:
    x, y = a[k].split(), b[k].split()
    for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if t != 'equal': print(f'^{k}', t, ' '.join(x[max(0, i1 - 5):i2 + 3]), ' -> ', ' '.join(y[max(0, j1 - 5):j2 + 3]))
