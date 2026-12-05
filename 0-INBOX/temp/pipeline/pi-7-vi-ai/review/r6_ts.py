import sys, re
# read-only: prints the requested segments to the console, writes nothing
F = r'D:\Work\OpenPecha\abhidhamma-rails\1-SOURCES\Translations\Vietnamese\vi-7-tinh_su.md'
txt = open(F, encoding='utf-8').read().split('\n')
d = {}
buf = []
for l in txt:
    if not l.strip(): continue
    m = re.search(r'\^([0-9][0-9a-z-]*(?:-U\d+)?|7-U\d+)\s*$', l)
    buf.append(re.sub(r'\s*\^\S+\s*$', '', l))
    if m:
        d[m.group(1)] = buf
        buf = []
if sys.argv[1] == 'stat':
    for pre in ('7-28-', '7-29-', '7-30-', '7-31-', '7-33-', '7-U'):
        print(pre, sum(1 for k in d if k.startswith(pre)))
else:
    for a in sys.argv[1:]:
        print('@', a)
        print('\n'.join(d.get(a, ['(none)'])))
