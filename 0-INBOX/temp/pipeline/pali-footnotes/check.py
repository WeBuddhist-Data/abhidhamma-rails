# usage: python -I -X utf8 -B check.py <file.md> [...]
# For each file: footnote markers vs definitions (1..N in order, each once), durchen markers vs
# definitions, leftover [ ] / { } notes in the body, CR characters.
import re, sys
for p in sys.argv[1:]:
    t = open(p, encoding='utf-8', newline='').read()
    lines = t.split('\n')
    body = '\n'.join(l for l in lines if not re.match(r'\[\^[df]\d+\]:', l))
    fm = [int(x) for x in re.findall(r'\[\^f(\d+)\]', body)]
    fd = [int(x) for x in re.findall(r'^\[\^f(\d+)\]:', t, re.M)]
    dm = [int(x) for x in re.findall(r'\[\^d(\d+)\]', body)]
    dd = [int(x) for x in re.findall(r'^\[\^d(\d+)\]:', t, re.M)]
    probs = []
    if fm != list(range(1, len(fm) + 1)): probs.append('footnote markers not 1..N in order')
    if sorted(fd) != sorted(fm): probs.append('footnote defs != markers')
    if sorted(dm) != sorted(dd) or len(set(dm)) != len(dm): probs.append(f'durchen markers/defs differ {sorted(set(dm) ^ set(dd))}')
    left = [m for m in re.findall(r'\[(?!\^)[^\]\n]*\]', body) if 'WZOr8' not in m]
    left += re.findall(r'\{[^}\n]*\}', body)
    print(f'{p}: footnotes {len(fm)}, durchens {len(dd)} (max d{max(dd) if dd else 0}), '
          f'notes left {len(left)}, CR {t.count(chr(13))}', '; '.join(probs) or 'OK')
    for m in left[:20]: print('   left:', m)
