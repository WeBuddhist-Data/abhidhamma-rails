"""read-only: where the Russian pi-1 track copy (without transclusions and ↩️) differs from the book file"""
import difflib, pathlib, re
R = pathlib.Path(__file__).resolve().parents[4]
rd = lambda p: (R / p).read_bytes().decode('utf-8').replace('\r\n', '\n')
sp = lambda t: re.match(r'---\n(.*?\n)---\n(.*)\Z', t, re.S).groups()
a = sp(rd('AI_translation/russian/pi-1-russian-plain.md'))[1].strip('\n').split('\n\n')
t = [p.replace(' ↩️', '') for p in sp(rd('3-TRANSFORMATIONS/Translations/ru-Contemporary-Russian-Abhidhamma/pi-1-russian-plain.md'))[1].strip('\n').split('\n\n') if not p.startswith('![[')]
print(len(a), len(t))
n = 0
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, t, autojunk=False).get_opcodes():
    if tag == 'equal': continue
    n += 1
    if n > 12: continue
    print(tag, i1, i2, j1, j2)
    for x, y in zip(a[i1:i2], t[j1:j2]):
        for d in difflib.ndiff([x], [y]):
            if d[0] in '?': print('   ', d.rstrip()[:300])
        print('  A', repr(x[:200])); print('  T', repr(y[:200]))
    if (i2 - i1) != (j2 - j1): print('  A only', [p[:80] for p in a[i1:i2]][:3], ' T only', [p[:80] for p in t[j1:j2]][:3])
print('differences', n)
