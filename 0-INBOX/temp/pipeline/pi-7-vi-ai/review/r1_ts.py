# r1: print to the console only: chosen segments of the reference (by block ID), nothing written
import sys, re
F = r'D:\Work\OpenPecha\abhidhamma-rails\1-SOURCES\Translations\Vietnamese\vi-7-tinh_su.md'
segs, buf = {}, []
with open(F, encoding='utf-8') as f:
    for l in f:
        l = l.rstrip('\n')
        m = re.search(r'\^(\S+)\s*$', l)
        if l.strip():
            buf.append(l)
        if m:
            segs.setdefault(m.group(1), []).append('\n'.join(buf))
            buf = []
if sys.argv[1] == 'list':
    k = list(segs)
    print(len(k), k[:15], sum(1 for x in k if x.startswith('7-1-') or x.startswith('7-2-')))
else:
    for a in sys.argv[1:]:
        m = re.match(r'(.*-)(\d+)\.\.(\d+)$', a)
        ids = [m.group(1) + str(n) for n in range(int(m.group(2)), int(m.group(3)) + 1)] if m else [a]
        for i in ids:
            print(i, '::', ' // '.join(segs.get(i, ['(none)'])))
