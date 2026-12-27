"""pieces that begin with the tail '... ก็หาไม่' of a 'but' clause, so the piece before says the opposite"""
import re,sys
z=lambda s:re.sub(r'\s| \^[\w-]+$','',s)
def L(f):
    ps=[p for p in open(f,encoding='utf8').read().replace('\r\n','\n').split('\n---\n',1)[1].split('\n\n') if p[0] not in '#!']; r=[]
    for a,b in zip(ps,ps[1:]):
        m=re.match(r'((?:(?!แต่).){0,95}?)หาไม่',z(b)); k=z(a).rfind('แต่')
        if m and k>=0 and 'หาไม่' not in z(a)[k:]: r.append((re.search(r'\^([\w-]+)$',b)[1],z(a)[-30:],z(b)[:45]))
    return r
a,b=L('1-SOURCES/Translations/Thai/th-6-thai_tipitaka-subtitle.md'),L(sys.argv[1]); print(len(a),'->',len(b))
for x in b: print(*x,sep=' | ')
