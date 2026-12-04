import re, os, sys
D = r'D:\Work\OpenPecha\abhidhamma-rails\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters'
E = r'D:\Work\OpenPecha\abhidhamma-rails\AI_translation\pali\pi-7_split_chapters'
pats = sys.argv[2:]
src = E if sys.argv[1] == 'p' else D
for p in pats:
    print('==', p)
    for f in sorted(os.listdir(src)):
        t = open(os.path.join(src, f), encoding='utf-8').read()
        m = list(re.finditer(p, t))
        if m: print(f, len(m), '|', ' || '.join(t[max(0, x.start()-40):x.end()+40].replace('\n', ' ') for x in m[:2]))
