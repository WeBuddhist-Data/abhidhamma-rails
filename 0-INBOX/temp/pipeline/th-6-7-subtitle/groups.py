"""Thai th-6/th-7: every Thai block with the Pali blocks linked before it. groups(n) -> [(thai id, [pali ids], thai text)]"""
import re
M='↩️'; ID=re.compile(r' \^([\w-]+)\s*$')
rd=lambda f:open(f,encoding='utf-8').read().replace('\r\n','\n').partition('\n---\n')[2]
def pali(n):
    P={}
    for p in rd(f'1-SOURCES/Text/pi-{n}.md').split('\n\n'):
        m=ID.search(p)
        if m and not p.startswith('#'): P[m[1]]=p[:m.start()].strip()
    return P
def groups(n):
    G=[]; l=[]
    for p in rd(f'1-SOURCES/Translations/Thai/th-{n}-thai_tipitaka.md').split('\n\n'):
        l+=re.findall(r'!\[\[[^#\]]*#\^([\w-]+)\]\]',p); q='\n'.join(x for x in p.strip('\n').split('\n') if not x.startswith('![['))
        m=ID.search(q)
        if m:
            if not q.startswith('#'): G.append((m[1],l,q[:m.start()].strip()))
            l=[]
    return G
