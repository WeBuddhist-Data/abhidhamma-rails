import sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from r4_lib import *
TS = os.path.join(ROOT, '1-SOURCES', 'Translations', 'Vietnamese', 'vi-7-tinh_su.md')
d = {}
cur = []
with open(TS, encoding='utf-8') as f:
    for l in f:
        l = l.rstrip('\n')
        if not l.strip():
            continue
        m = re.search(r'\s*(\^[0-9A-Za-z-]+)\s*$', l)
        if m:
            cur.append(l[:m.start()])
            d[m.group(1)] = cur
            cur = []
        else:
            cur.append(l)
if __name__ == '__main__':
    n = int(sys.argv[1])
    for i in sys.argv[2:]:
        i = '^7-' + i
        print(i)
        for l in d.get(i, ['(none)']):
            print('  T', l[:n])
