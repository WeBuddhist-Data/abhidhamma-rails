import sys,re
sys.path.insert(0,r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r11_stat import load,CH
c=[x for x in CH if x.startswith(sys.argv[1])][0]
a=int(sys.argv[2]);b=int(sys.argv[3])
p,v=load(c)
for i in range(a,min(b,len(p))):
    x=re.sub(r'\s*\^\S+$','',v[i]);
    print(i,p[i]); print('  ',x)
