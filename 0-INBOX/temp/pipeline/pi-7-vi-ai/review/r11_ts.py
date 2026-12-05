import sys,re
T=r'D:\Work\OpenPecha\abhidhamma-rails\1-SOURCES\Translations\Vietnamese\vi-7-tinh_su.md'
txt=open(T,encoding='utf-8').read()
seg={}; buf=[]
for l in txt.split('\n'):
    if not l.strip(): continue
    buf.append(l)
    m=re.search(r'\^(\S+)\s*$',l)
    if m: seg[m.group(1)]='\n'.join(buf); buf=[]
n=int(sys.argv[1])
for k in sys.argv[2:]:
    s=seg.get(k)
    print('==',k,(s if s is None else (s if n==0 else s[-n:])))
