import sys, re
F = r'D:\Work\OpenPecha\abhidhamma-rails\1-SOURCES\Translations\Vietnamese\vi-7-tinh_su.md'
txt = open(F, encoding='utf-8').read()
seg = {}
buf = []
for l in txt.split('\n'):
    m = re.search(r'\s\^(\S+)\s*$', l)
    if m:
        buf.append(l[:m.start()])
        seg[m.group(1)] = '\n'.join(x for x in buf if x.strip())
        buf = []
    else:
        buf.append(l)
if len(sys.argv) > 1 and sys.argv[1] == '-k':
    ks = list(seg)
    print(len(ks), [k for k in ks if k.startswith(sys.argv[2])][:40])
else:
    for k in sys.argv[2:]:
        s = seg.get(k, 'NONE')
        print('##', k, len(s), '\n' + s[:int(sys.argv[1])])
