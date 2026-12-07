"""read-only: the ↩️ pieces of segments in a track copy next to the Pāli. usage: pieces.py <track file> <segment>…"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[4]
rd = lambda p: pathlib.Path(p).read_bytes().decode('utf-8').replace('\r\n', '\n')
ID = re.compile(r' \^([0-9A-Za-z-]+)\s*$')
def segs(t):
    o = {}
    for p in t.split('\n\n'):
        m = ID.search(p.strip().split('\n')[-1].replace(' ↩️', ''))
        if m and not p.startswith('!'): o[m[1]] = re.sub(r'\[\^d\d+\]', '', p)
    return o
T, P = segs(rd(sys.argv[1])), segs(rd(R / '1-SOURCES/Text/pi-1.md'))
for k in sys.argv[2:]:
    a, b = T[k].split(' ↩️'), P[k].split(' ↩️'); print(f'\n^{k}')
    for i in range(max(len(a), len(b))):
        print(f'  RU{i}: {a[i] if i < len(a) else ""}\n  PI{i}: {b[i] if i < len(b) else ""}')
