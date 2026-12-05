import sys,re
sys.path.insert(0,r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
import r11_parse as R
from r11_stat import load,CH
def toks(s): return s
for c in CH:
    p,v=load(c); pos=c[2:4]>='15'
    for i,(a,b) in enumerate(zip(p,v)):
        idm=re.search(r'\^\S+$',' '.join(p[i:i+6]))
        b0=re.sub(r'\s*\^\S+$','',b)
        a0=re.sub(r'\s*\^\S+$','',a)
        for m in re.finditer(r'(?:Tùy thuộc vào|Lấy) (.+?) (?:làm điều kiện )?mà (.+?) sinh khởi',b0,re.I):
            x,y=m.group(1),m.group(2)
            if pos and 'không phải loại' in y: print(c[:4],i,'ARISE-NEG',y,'|',a0[:160])
            if pos and 'không phải loại' not in x: print(c[:4],i,'BASE-POS',x,'|',a0[:160])
            if not pos and 'không phải loại' not in y: print(c[:4],i,'ARISE-POS',y,'|',a0[:160])
            if not pos and 'không phải loại' not in x: print(c[:4],i,'BASE-POS',x,'|',a0[:160])
        for m in re.finditer(r'(Hiện tượng .+?) làm điều kiện bằng điều kiện .+? cho (.+?)(?=[.…;]|$)',b0,re.I):
            x,y=m.group(1),m.group(2)
            if pos and 'không phải loại' in y: print(c[:4],i,'P-ARISE-NEG',y,'|',a0[:160])
            if 'không phải loại' not in x: print(c[:4],i,'P-BASE-POS',x,'|',a0[:160])
            if not pos and 'không phải loại' not in y: print(c[:4],i,'P-ARISE-POS',y,'|',a0[:160])
    # na count vs loai count per line
        np=len(re.findall(r'\b(?:[Nn]a|[Nn]o)\w*',a0))
