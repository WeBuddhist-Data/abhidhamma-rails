"""read-only: for each ↩️ that stood inside a note (old track copy), the dry-run track pieces on each side of it next to the Pāli's"""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent; R = H.parents[3]
rd = lambda p: pathlib.Path(p).read_bytes().decode('utf-8').replace('\r\n', '\n')
ID = re.compile(r' \^([0-9A-Za-z-]+)\s*$')
NOTE = re.compile(r' \[(?:вариант (?:написания|чтения) [^\[\]]*|\(что такое здесь жажда несуществования\) \(\?\))\]')
def segs(t):
    o = {}
    for p in t.split('\n\n'):
        m = ID.search(p.strip().split('\n')[-1].replace(' ↩️', ''))
        if m and not p.startswith('!'): o[m[1]] = p
    return o
old = segs(rd(R / '3-TRANSFORMATIONS/Translations/ru-Contemporary-Russian-Abhidhamma/pi-2-russian-plain.md'))
new = segs(rd(H / 'dry/3-TRANSFORMATIONS-pi-2-russian-plain.md')); pal = segs(rd(R / '1-SOURCES/Text/pi-2.md'))
rows = {int(r['K']): r for r in csv.DictReader(open(H / 'variants.tsv', encoding='utf-8'), delimiter='\t')}
skip = set(sys.argv[1:])
for k, p in old.items():
    for m in NOTE.finditer(p):
        if '↩️' not in m[0] or k in skip: continue
        # the lemma's end in the old text, without ↩️, → the first cut at or after it in the new text
        before = re.sub(r'\[\^d\d+\]', '', NOTE.sub('', p[:m.start()])).replace(' ↩️', '')
        q = re.sub(r'\[\^d\d+\]', '', new[k]); plain, cuts, acc = '', [], 0
        for part in q.split(' ↩️')[:-1]: acc += len(part); cuts.append(acc)
        x = len(before); i = next(j for j, c in enumerate(cuts) if c >= x - len(' ↩️') * sum(1 for c2 in cuts if c2 < x) - 0)
        a = q.split(' ↩️'); b = re.sub(r'\[\^d\d+\]', '', pal[k]).split(' ↩️')
        print(f'\n^{k} cut {i + 1}/{len(cuts)} (Pāli {len(b) - 1})  {m[0][:60]}')
        for j in (i, i + 1):
            print(f'  RU{j}: …{a[j][-150:] if j == i else a[j][:150]}' + ('…' if j > i else ''))
            print(f'  PI{j}: …{b[j][-150:] if j == i else b[j][:150]}' + ('…' if j > i else '') if j < len(b) else '')
