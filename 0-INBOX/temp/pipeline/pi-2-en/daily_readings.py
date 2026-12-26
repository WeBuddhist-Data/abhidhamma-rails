"""Daily Tipitaka, English, days 78 to 173 (user, 2026-12-05): the first and last verse printed in section 4, and the working notes (assets),
now come from pi-2-english-plain.md, not en-vibhanga-ai.md (days 78 to 95) or the zeroshot text (96 to 173). Same rules as pi-1's script
(../pi-1-en/daily_readings.py). Notes about the old text's wording are replaced; the other notes stay.
usage (from the repo root): python -I -X utf8 -B daily_readings.py [--write]"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[4]
T = R / '3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma'
DAYS, ASSETS = R / '3-TRANSFORMATIONS/Plans/Daily-Tipitaka/en/days', R / '0-INBOX/daily-tipitaka'
WRITE = '--write' in sys.argv; SRC = '3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/pi-2-english-plain.md'
ID = re.compile(r'\s\^([0-9A-Za-z-]+)\s*$')


def segments(f):
    o, buf = {}, []
    for l in f.read_text('utf-8').split('---\n', 2)[2].split('\n'):
        if not l.strip() or l.startswith(('#', '![[')) or re.match(r'\[\^\w+\]:', l): continue
        l = re.sub(r'\[\^\w+\]', '', l.replace(' ↩️', ''))
        m = ID.search(l); buf.append(ID.sub('', l).strip())
        if m: o[m[1]] = buf; buf = []
    assert not buf, buf
    return o


new = segments(T / 'pi-2-english-plain.md'); order = list(new)
ENTRY = re.compile(r'(?ms)^\*\*v\. (\w+)\.\*\* .*?(?=\n\n(?:…\n|\*Source:))')


def entry(n):
    v = new[f'2-{n}']
    return ' '.join(v) if len(v) < 3 else f'{v[0]} *(…)* {v[-1]}'


def header(t, where):
    """translation_source and its note in the frontmatter, if the file has them."""
    fm, body = t.split('---\n', 2)[1:] if t.startswith('---\n') else ('', t)
    m = re.search(r'(?m)^translation_source:.*\n', fm)
    if not m: return t
    fm = fm.replace(m[0], f'translation_source: {SRC}\n')
    n = re.search(r'(?ms)^translation_source_note:.*?(?=^\w+:|\Z)', fm)
    if n:
        u = re.search(r'Last block `\^2-U\d+`\s+is\s+unnumbered;\s+see\s+the\s+schedule\s+correction\s+below\.', n[0])
        fm = fm.replace(n[0], 'translation_source_note: >\n  §4 verbatim from `pi-2-english-plain.md`, which replaced the earlier English text of this book in\n  December 2026.\n' + (f"  {re.sub(chr(92) + 's+', ' ', u[0])}\n" if u else ''))
    return '---\n' + fm + '---\n' + body


days = notes = 0; same = []
for d in range(78, 174):
    f = DAYS / f'day-{d:03d}.md'; t = f.read_bytes().decode('utf-8'); nl = '\r\n' if '\r\n' in t else '\n'; t0 = t = t.replace('\r\n', '\n')
    a = re.search(r'(?m)^## 4\. .*Reading for Meaning', t).start(); b = re.search(r'(?m)^## 5\. ', t).start(); s = t[a:b]
    ns = re.findall(r'(?m)^\*\*v\. (\w+)\.\*\*', s); assert len(ns) in (1, 2) and len(ENTRY.findall(s)) == len(ns), d
    s2 = ENTRY.sub(lambda m: f'**v. {m[1]}.** {entry(m[1])}', s)
    assert ENTRY.sub('#', s) == ENTRY.sub('#', s2), d
    e = [x[0] for x in re.findall(r'(?m)^\*\*v\. \w+\.\*\* ((.*))$', s2)]
    if len(e) == 2 and e[0] == e[1]: same.append(d)
    t = header(t[:a] + s2 + t[b:], d); days += t != t0
    if WRITE and t != t0: f.write_bytes(t.replace('\n', nl).encode('utf-8'))
    rng = order[order.index(f'2-{ns[0]}'):order.index(f'2-{ns[-1]}') + 1]
    f = ASSETS / f'day-{d:03d}-assets.md'; t = f.read_bytes().decode('utf-8'); nl = '\r\n' if '\r\n' in t else '\n'; t0 = t = t.replace('\r\n', '\n')
    i = t.index('## English translation'); assert '\n## ' not in t[i:], d
    ids = re.findall(r'(?m)\s\^(2-\w+)\s*$', t[i:])
    if ids != rng: print('assets', d, 'had other verses than its range:', len(ids), 'of', len(rng), [x for x in rng if x not in ids][:6], [x for x in ids if x not in rng][:6])
    t = header(t[:i], d) + f'## English translation (from `{SRC}`)\n\n' + '\n\n'.join('\n'.join(new[x]) + f' ^{x}' for x in rng) + '\n'
    notes += t != t0
    if WRITE and t != t0: f.write_bytes(t.replace('\n', nl).encode('utf-8'))
print('days changed', days, '| working notes changed', notes, 'written' if WRITE else '(dry run)', '| first and last entry the same:', same)
