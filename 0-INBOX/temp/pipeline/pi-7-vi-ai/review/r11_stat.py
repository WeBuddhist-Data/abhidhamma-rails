import os,re
R=r'D:\Work\OpenPecha\abhidhamma-rails\AI_translation'
P=R+r'\pali\pi-7_split_chapters'
V=R+r'\vietnamese\pi-7-vietnamese-plain-rails_split_chapters'
CH='5-03-paccaniya-tika 5-04-paccaniya-duka 5-05-paccaniya-dukatika 5-06-paccaniya-tikaduka 5-07-paccaniya-tikatika 5-08-paccaniya-dukaduka 5-15-paccaniyanuloma-tika 5-16-paccaniyanuloma-duka 5-17-paccaniyanuloma-dukatika 5-18-paccaniyanuloma-tikaduka 5-19-paccaniyanuloma-tikatika 5-20-paccaniyanuloma-dukaduka'.split()
def load(c):
    p=[l.strip() for l in open(os.path.join(P,c+'.md'),encoding='utf-8') if l.strip()]
    v=[l.strip() for l in open(os.path.join(V,c+'.md'),encoding='utf-8') if l.strip()]
    return p,v
if __name__=='__main__':
    for c in CH:
        p,v=load(c)
        ip=[re.findall(r'\^\S+$',l) for l in p]; iv=[re.findall(r'\^\S+$',l) for l in v]
        print(c,len(p),len(v),sum(map(len,p)),sum(map(len,v)),'mismatch',sum(a!=b for a,b in zip(ip,iv)), 'noid',sum(not a for a in ip))
