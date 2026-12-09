"""read-only: each ↩️ that stood inside a note (old track copy): its index among the segment's cuts, and the pieces on each side of it
in the dry-run track copy next to the Pāli's. usage: cuts_show.py [segments to skip]"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent; R = H.parents[3]
sys.path.insert(0, str(H)); sys.argv_saved = sys.argv; sys.argv = [sys.argv[0]]
rd = lambda p: pathlib.Path(p).read_bytes().decode('utf-8').replace('\r\n', '\n')
src = (H / 'move_variants_ru.py').read_text('utf-8'); NOTE = re.compile(re.search(r"NOTE = re.compile\(r'(.*)'\)\n", src)[1])
ID = re.compile(r' \^([0-9A-Za-z-]+)\s*$'); M = ' ↩️'
def segs(t):
    o = {}
    for p in t.split('\n\n'):
        m = ID.search(p.strip().split('\n')[-1].replace(M, ''))
        if m and not p.startswith('!'): o[m[1]] = p
    return o
book = sys.argv_saved[1]
old = segs(rd(R / f'3-TRANSFORMATIONS/Translations/ru-Contemporary-Russian-Abhidhamma/pi-{book}-russian-plain.md'))
new = segs(rd(H / f'dry/3-TRANSFORMATIONS-pi-{book}-russian-plain.md')); pal = segs(rd(R / f'1-SOURCES/Text/pi-{book}.md'))
skip = set(sys.argv_saved[2:])
for k, p in old.items():
    if k in skip: continue
    for m in NOTE.finditer(p):
        for _ in range(m[0].count(M)):
            q = p[:m.start()] + m[0].replace(M, ' ⟦⟧', 1) + p[m.end():]
            q = NOTE.sub(lambda x: x[0].replace(M, '') if '⟦⟧' not in x[0] else ' ⟦⟧', q)
            i = q[:q.index(' ⟦⟧')].count(M)
            a = re.sub(r'\[\^d\d+\]', '', new[k]).split(M); b = re.sub(r'\[\^d\d+\]', '', pal[k]).split(M)
            print(f'\n^{k} cut {i + 1}/{len(a) - 1} (Pāli {len(b) - 1})  {m[0][:50]}')
            print(f'  RU{i}: …{a[i][-140:]}\n  PI{i}: …{b[i][-140:] if i < len(b) else ""}')
            print(f'  RU{i+1}: {a[i+1][:140]}…\n  PI{i+1}: {b[i+1][:140] if i + 1 < len(b) else ""}…')
            break
