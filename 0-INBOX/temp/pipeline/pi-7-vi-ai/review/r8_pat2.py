import re, sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r8_show import pi, vi
from r8_uniq import ID
print('== nuong tua after ellipsis, not clause-initial')
for i, v in enumerate(vi):
    for m in re.finditer(r'… nương tựa vào (?!niềm)', v): print(ID[i], v[max(0, m.start()-70):m.end()+30])
print('== upanissaya cut without verb: Pāli "senāsanaṃ … ca X-āya saddhāya" / VI')
for i, (p, v) in enumerate(zip(pi, vi)):
    for m in re.finditer(r'(chỗ ở|trí tuệ)( và [^.;…]{0,30})? cho niềm tin', v): print(ID[i], m.group())
print('== rows: dhamm..ssa dhammassa...pe / cho without verb')
for i, (p, v) in enumerate(zip(pi, vi)):
    for m in re.finditer(r'mắt…[^.;]{0,160}nhìn thấy rõ|nhìn thấy rõ mắt…', v):
        vip = 'vipass' in p
        print(ID[i], 'vipassati-in-line' if vip else '-', m.group()[:60], '|| before:', v[max(0, m.start()-25):m.start()])
print('== dve khandhā ca')
for i, (p, v) in enumerate(zip(pi, vi)):
    a, b = len(re.findall(r'dve khandh(?:ā|e) ca…', p)), len(re.findall(r'hai khối và…', v))
    if a or b: print(ID[i], a, b)
