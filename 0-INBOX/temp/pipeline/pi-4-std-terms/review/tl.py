import sys
for l in open(sys.argv[1],encoding='utf8'):
    if not l.startswith('| ') or l.startswith('| #') : continue
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    if len(c)<9 or not c[0].isdigit(): continue
    print(' | '.join([c[0],c[1],c[2],c[5],c[6],c[7],c[8],c[9][:40]]))
