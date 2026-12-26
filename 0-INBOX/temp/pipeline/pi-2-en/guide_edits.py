"""Daily Tipitaka days 78 to 173: what the guides quote, list or name from the verses now has the new translation's words
(user, 2026-12-05: "if it s refering a verse(segment), then it shoul db same, word for word"). Explanations and commentary stay.
Edits are in guide_edits.txt (day, then: old => new). Never touches section 4 (the verses) or section 6 (the Pali).
Run once from the repo root. usage: guide_edits.py [--write]"""
import pathlib, re, sys
D = pathlib.Path('3-TRANSFORMATIONS/Plans/Daily-Tipitaka/en/days')
todo, d = {}, None
for l in (pathlib.Path(__file__).parent / 'guide_edits.txt').read_text('utf-8').strip().split('\n'):
    if l.isdigit(): d = int(l)
    else: a, c = l.split(' => '); todo.setdefault(d, []).append((a, c))
bad = n = 0; out = {}
for d, ps in todo.items():
    f = D / f'day-{d:03d}.md'; t = f.read_bytes().decode('utf-8'); nl = '\r\n' if '\r\n' in t else '\n'
    h, fm, b = t.replace('\r\n', '\n').split('---\n', 2)
    p = [re.search(rf'(?m)^## {i}\. ', b).start() for i in (4, 5, 6, 7)]
    part = [b[:p[0]], b[p[0]:p[1]], b[p[1]:p[2]], b[p[2]:p[3]], b[p[3]:]]
    for a, c in ps:
        k = 0
        for i in (0, 2, 4): k += part[i].count(a); part[i] = part[i].replace(a, c)
        n += k
        if not k: bad += 1; print(d, 'NOT FOUND:', a)
    out[f] = '---\n'.join((h, fm, ''.join(part))).replace('\n', nl)
print(len(out), 'days,', n, 'changes,', bad, 'not found')
if '--write' in sys.argv and not bad:
    for f, t in out.items(): f.write_bytes(t.encode('utf-8'))
    print('written')
