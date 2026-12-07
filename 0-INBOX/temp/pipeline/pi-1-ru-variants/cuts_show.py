"""read-only: for each ↩️ that stood inside a note, the Russian pieces around it (track copy, notes removed) next to the Pāli pieces"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[4]
rd = lambda p: (R / p).read_bytes().decode('utf-8').replace('\r\n', '\n')
T = rd('3-TRANSFORMATIONS/Translations/ru-Contemporary-Russian-Abhidhamma/pi-1-russian-plain.md')
P = rd('1-SOURCES/Text/pi-1.md')
NOTE = re.compile(r' \[вариант (?:написания|чтения) [^\[\]]*\]')
ID = re.compile(r' \^([0-9A-Za-z-]+)\s*$')
def segs(t):
    o = {}
    for p in t.split('\n\n'):
        m = ID.search(p.strip().split('\n')[-1].replace(' ↩️', ''))
        if m and not p.startswith('!'): o[m[1]] = p
    return o
ts, ps = segs(T), segs(P)
for k, p in ts.items():
    for m in NOTE.finditer(p):
        if '↩️' not in m[0]: continue
        q = p[:m.start()] + ' ⟦CUT⟧' + p[m.end():]
        q = NOTE.sub('', q).replace(' ⟦CUT⟧', ' ↩️⟦')
        pieces = q.split(' ↩️'); i = next(j for j, x in enumerate(pieces) if x.startswith('⟦'))
        pp = re.sub(r'\[\^d\d+\]', '', ps[k]).split(' ↩️')
        print(f'\n^{k} cut #{i} (of {len(pieces)-1}, Pāli {len(pp)-1})')
        for j in range(max(0, i - 2), min(len(pieces), i + 2)):
            print(f'  RU{j}: {pieces[j].lstrip("⟦")[-110:]}')
            print(f'  PI{j}: {pp[j][-110:] if j < len(pp) else ""}')
