import re, sys
T = r'D:\Work\OpenPecha\abhidhamma-rails\1-SOURCES\Translations\Vietnamese\vi-7-tinh_su.md'
t = open(T, encoding='utf-8').read()
t = t[t.index('7-34-1]]'):]
tot = 0
for a in sys.argv[1:]:
    num, n = a.split(':')
    m = re.search(r'(?<!\d)' + num + r'\.\s', t)
    if not m: print(num, 'none'); continue
    s = re.sub(r'\s*\n+\s*', ' / ', t[m.start():m.start() + int(n)])
    tot += len(s)
    if tot > 24000: print('LIMIT'); break
    print('##', s)
