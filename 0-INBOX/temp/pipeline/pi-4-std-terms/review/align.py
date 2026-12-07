import re
def load(p):
    out=[]
    for i,l in enumerate(open(p,encoding='utf8').read().split('\n'),1):
        m=re.match(r'^(.*?): \{(.*)\}$',l)
        if m: out.append((i,m.group(1),[s.rpartition(': ') for s in m.group(2).split('; ')]))
    return out
H=load('pi-4-pali-hindi-termbase-std.md'); M=load('pi-4-pali-marathi-termbase-std.md')
Hp=load('backup-hi-plain/pi-4-pali-hindi-termbase-plain.md'); Mp=load('backup-mr-plain/pi-4-pali-marathi-termbase-plain.md')
print(len(H),len(M))
import difflib
hk=[k for _,k,_ in H]; mk=[k for _,k,_ in M]
sm=difflib.SequenceMatcher(None,hk,mk,autojunk=False)
for op in sm.get_opcodes():
    if op[0]!='equal': print(op, hk[op[1]:op[2]], mk[op[3]:op[4]])
