"""read-only: the subtitle blocks whose text changed, old and new, without notes and durchens"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[4]
rd = lambda p: pathlib.Path(p).read_bytes().decode('utf-8').replace('\r\n', '\n')
NOTE = re.compile(r' \[вариант (?:написания|чтения) [^\[\]]*\]')
ID = re.compile(r' \^([0-9A-Za-z-]+)\s*$')
def bl(t):
    o = {}
    for p in t.split('\n\n'):
        m = ID.search(p.strip())
        if m and not p.startswith('!'): o[m[1]] = re.sub(r'\[\^d\d+\]', '', NOTE.sub('', p))
    return o
o = bl(rd(R / '3-TRANSFORMATIONS/Translations/ru-Contemporary-Russian-Abhidhamma/pi-1-russian-plain-subtitle.md'))
n = bl(rd(sys.argv[1]))
d = [k for k in n if n[k] != o[k]]; print(len(d), 'blocks differ')
for k in d[:int(sys.argv[2]) if len(sys.argv) > 2 else 8]: print(f'\n^{k}\n  old {o[k][:300]!r}\n  new {n[k][:300]!r}')
