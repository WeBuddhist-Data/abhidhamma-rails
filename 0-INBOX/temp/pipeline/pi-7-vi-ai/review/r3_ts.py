import sys, re
# print named Tinh Su segments to the console only
T = r'D:\Work\OpenPecha\abhidhamma-rails\1-SOURCES\Translations\Vietnamese\vi-7-tinh_su.md'
txt = open(T, encoding='utf-8').read()
segs = {}
prev = 0
for m in re.finditer(r'\^(7-[0-9A-Za-z-]+)[ \t]*$', txt, re.M):
    segs[m.group(1)] = txt[prev:m.start()].strip()
    prev = m.end()
if sys.argv[1] == 'count':
    print(len(segs)); sys.exit()
lim = int(sys.argv[1])
pat = sys.argv[3] if len(sys.argv) > 3 else None
for i in sys.argv[2].split(','):
    s = segs.get(i)
    if s is None:
        print('==', i, 'MISSING'); continue
    if pat:
        hits = [s[max(0, m.start() - lim):m.end() + lim].replace('\n', ' / ') for m in re.finditer(pat, s, re.I)]
        print('==', i, len(s)); [print('   ..', h) for h in hits[:6]]
    else:
        print('==', i, len(s)); print(s[:lim])
