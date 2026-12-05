import sys,re,collections
sys.path.insert(0,r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r11_stat import load,CH
def idof(p,i):
    for j in range(i,len(p)):
        m=re.search(r'\^(\S+)$',p[j])
        if m: return m.group(1)
G=collections.defaultdict(list)
pats=dict(gan='gaṇitak',mule=r'mūl(e|epi|assa|aṃ|āni|akaṃ)\b',duka='dukamūl',labbh='labbhati',natthi='natthi',ekaend=r'paccayā (ekaṃ|tīṇi)\b',vuavua=r'ceva (nana|nano|na na|noā|nahetuñca|n)?',sadisa='sadis',kata='kātabb',cula='ūḷantara|ahantara|iṭṭhiduk')
VP=dict(theocach='[Tt]heo cách đếm',chuoi='chuỗi khởi đầu|Chuỗi khởi đầu',phankd='phần khởi đầu',thienva='thiện và bất thiện',htgiong=r'[Hh]iện tượng [^.]*? giống như',thuatngu='[Tt]huật ngữ')
for c in CH:
    p,v=load(c)
    for i,(a,b) in enumerate(zip(p,v)):
        for k,r in pats.items():
            if k!='vuavua' and re.search(r,a): G[k].append((c[:4],i,idof(p,i)))
        for k,r in VP.items():
            if re.search(r,b) and not (k=='thienva' and 'loại bất' in b and 'một khối' not in b): G['V_'+k].append((c[:4],i,idof(p,i)))
        # same member two frames
        for m in re.finditer(r'ceva (na ?na ca hetu|nano ca|nanoā|nanos|nanop|nanog|na ?nahetu|noāsavo ca|no ca|na ca hetu)',a): G['F_'+m.group(1)].append((c[:4],i,idof(p,i)))
for k in G: print(k,len(G[k]),' '.join(f'{x[0]}:{x[1]}=^{x[2]}' for x in (G[k] if len(G[k])<45 else G[k][:45])))
print()
for s in sys.argv[1:]:
    c,i=s.split(':'); ch=[x for x in CH if x.startswith(c)][0]; p,v=load(ch); print(s,idof(p,int(i)))
