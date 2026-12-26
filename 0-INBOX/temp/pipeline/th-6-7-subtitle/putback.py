"""Write parts-N/main.md and the present header + new body of parts-N/sub.md to 1-SOURCES. BOOK=2|4"""
from lib import *
B=Path(__file__).parent/'before'; M=R/TH; S=R/(TH[:-3]+'-subtitle.md'); assert M.read_bytes()==(B/M.name).read_bytes() and S.read_bytes()==(B/S.name).read_bytes(),'changed by someone else'
o=S.read_bytes(); assert o.count(b'\r\n')==o.count(b'\n') and M.read_bytes().count(b'\r\n')==M.read_bytes().count(b'\n')
s=o.decode('utf8').replace('\r\n','\n').partition('\n---\n')[0]+'\n---\n'+(OUT/'sub.md').read_text(encoding='utf8').partition('\n---\n')[2]
M.write_bytes((OUT/'main.md').read_bytes()); S.write_bytes(s.replace('\n','\r\n').encode())
for p in (M,S): print(p.name,'header same',p.read_bytes().split(b'\n---',1)[0]==(B/p.name).read_bytes().split(b'\n---',1)[0])
