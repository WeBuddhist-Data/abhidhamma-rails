import sys
sys.path.insert(0, 'D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-7-vi-ai/review')
from r7_lib import *
# print-only: shows the asked segments of the reference translation on the console
t = open(R + '1-SOURCES/Translations/Vietnamese/vi-7-tinh_su.md', encoding='utf-8').read()
seg = {}
buf = []
for l in t.split('\n'):
    if not l.strip():
        continue
    buf.append(l)
    m = IDRE.search(l)
    if m:
        seg[m.group(1)] = '\n'.join(buf)
        buf = []
mode = sys.argv[1]
if mode == 'has':
    ids = []
    for i, p, v in pairs():
        if i not in ids:
            ids.append(i)
    print(len(ids), 'present', sum(1 for i in ids if i in seg))
    print([nat(i) for i in ids if i not in seg][:40])
else:
    w = int(sys.argv[2])
    for a in sys.argv[3:]:
        s = seg.get('7-' + a, 'NONE')
        print('##', a, len(s), s[:w])
