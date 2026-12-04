import re, sys
T = r'D:\Work\OpenPecha\abhidhamma-rails\1-SOURCES\Translations\Vietnamese\vi-7-tinh_su.md'
seg = {}; cur = []
for l in open(T, encoding='utf-8'):
    cur.append(l.strip())
    m = re.search(r'\^([\w-]+)\s*$', l)
    if m:
        seg[m.group(1)] = ' / '.join(x for x in cur if x); cur = []
if __name__ == '__main__':
    tot = 0
    print(len(seg))
    for a in sys.argv[1:]:
        k, _, rng = a.partition('@')
        s = seg.get(k, '(none)')
        if rng:
            p, _, n = rng.partition('+'); s = s[int(p):int(p) + int(n or 800)]
        tot += len(s)
        if tot > 24000: print('LIMIT'); break
        print(k, '|', s)
