"""Daily Tipitaka, English, days 12 to 77 (user, 2026-12-04): the first and last verse printed in section 4 now come from
pi-1-english-plain.md, not en-dhammasangani-ai.md. The assets notes (days 38 to 77) get the new text of their whole range.
Rule of the daily-tipitaka-day skill: a verse of several lines is printed as opening line + *(…)* + closing line (two lines: both, nothing is left out).
usage (from the repo root): python -I -X utf8 -B daily_readings.py [--write]"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[4]
T = R / '3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma'
DAYS, ASSETS = R / '3-TRANSFORMATIONS/Plans/Daily-Tipitaka/en/days', R / '0-INBOX/daily-tipitaka'
WRITE = '--write' in sys.argv
ID = re.compile(r'\s\^([0-9A-Za-z-]+)\s*$')


def segments(f):
    o, buf = {}, []
    for l in f.read_text('utf-8').split('---\n', 2)[2].split('\n'):
        if not l.strip() or l.startswith(('#', '![[')) or re.match(r'\[\^\w+\]:', l): continue
        l = re.sub(r'\[\^\w+\]', '', l.replace(' ↩️', ''))
        m = ID.search(l); buf.append(ID.sub('', l).strip())
        if m: o[m[1]] = buf; buf = []
    assert not buf
    return o


new = segments(T / 'pi-1-english-plain.md')


def entry(n):
    v = new[f'1-{n}']
    return ' '.join(v) if len(v) < 3 else f'{v[0]} *(…)* {v[-1]}'


changed = 0
for d in range(12, 78):
    f = DAYS / f'day-{d:03d}.md'; t = f.read_bytes().decode('utf-8'); nl = '\r\n' if '\r\n' in t else '\n'
    t0 = t = t.replace('\r\n', '\n')
    a = re.search(r'(?m)^## 4\. .*Reading for Meaning', t).start(); b = re.search(r'(?m)^## 5\. ', t).start()
    s = t[a:b]; nums = re.findall(r'(?m)^\*\*v\. (\d+)\.\*\*', s)
    h = re.search(r'\*\*Verses? (\d+)(?:–(\d+))?\.\*\*', s)
    assert nums == [x for x in h.groups() if x], (d, nums, h.groups())
    # an entry runs until the … line or the source line
    s2 = re.sub(r'(?ms)^\*\*v\. (\d+)\.\*\* .*?(?=\n\n(?:…\n|\*Source:))', lambda m: f'**v. {m[1]}.** {entry(m[1])}', s)
    skel = lambda x: re.sub(r'(?ms)^(\*\*v\. \d+\.\*\*) .*?(?=\n\n(?:…\n|\*Source:))', r'\1', x)
    assert skel(s) == skel(s2) and len(re.findall(r'(?m)^\*\*v\. ', s2)) == len(nums), d
    e = re.findall(r'(?m)^\*\*v\. \d+\.\*\* (.*)$', s2)
    if len(e) == 2 and e[0] == e[1]: print('first and last entry are the same', d)
    t = t[:a] + s2 + t[b:]
    changed += t != t0
    if WRITE and t != t0: f.write_bytes(t.replace('\n', nl).encode('utf-8'))
print('days changed', changed, 'of 66')

done = 0
for d in range(38, 78):
    f = ASSETS / f'day-{d:03d}-assets.md'; t = f.read_bytes().decode('utf-8'); nl = '\r\n' if '\r\n' in t else '\n'
    t = t.replace('\r\n', '\n'); i = t.index('## English translation (from `'); head, s = t[:i], t[i:]
    assert s.count('\n## ') == 0 and 'en-dhammasangani-ai.md' in s.split('\n')[0], d
    m = re.search(r'\*\*Verses? (\d+)(?:–(\d+))?\.\*\*', (DAYS / f'day-{d:03d}.md').read_text('utf-8')); A, B = int(m[1]), int(m[2] or m[1])
    ids = [int(x) for x in re.findall(r'(?m)\s\^1-(\d+)\s*$', s)]
    if ids != list(range(A, B + 1)): print('assets', d, 'had other verses than its range', A, B, len(ids))
    body = '\n\n'.join('\n'.join(new[f'1-{n}']) + f' ^1-{n}' for n in range(A, B + 1))
    out = head + s.split('\n')[0].replace('en-dhammasangani-ai.md', 'pi-1-english-plain.md') + '\n\n' + body + '\n'
    done += 1
    if WRITE: f.write_bytes(out.replace('\n', nl).encode('utf-8'))
print('assets notes', done, 'written' if WRITE else '(dry run)')
for d in (13, 50, 77): print(d, [entry(n)[:230] for n in re.findall(r'(?m)^\*\*v\. (\d+)\.\*\*', (DAYS / f'day-{d:03d}.md').read_text('utf-8'))])
