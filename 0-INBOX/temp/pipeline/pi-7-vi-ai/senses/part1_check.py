"""Part 1 check: the 104 sample lines are byte-identical in part1-senses.md; no em/en dash in the part-1 files."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def raw_lines(name):
    with open(os.path.join(HERE, name), 'rb') as f:
        return f.read().split(b'\n')


sample = [l for l in raw_lines('sample-senses.md') if l]
part = {l for l in raw_lines('part1-senses.md') if l}
missing = [l.decode('utf-8') for l in sample if l not in part]
print(f'sample lines: {len(sample)} | byte-identical in part1-senses.md: {len(sample) - len(missing)}')
for l in missing:
    print('  differs: ' + l[:120])
for name in ('decisions-part1.txt', 'part1-senses.md', 'part1_check.py'):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        text = f.read()
    n = sum(text.count(chr(c)) for c in (0x2013, 0x2014))
    print(f'{name}: em/en dashes {n}, CR {text.count(chr(13))}')
