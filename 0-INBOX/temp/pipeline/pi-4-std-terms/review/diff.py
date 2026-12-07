import re,sys
lang=sys.argv[1]
L={'hi':'hindi','mr':'marathi'}[lang]
std=open(f'pi-4-pali-{L}-termbase-std.md',encoding='utf8').read().split('\n')
pl=open(f'backup-{lang}-plain/pi-4-pali-{L}-termbase-plain.md',encoding='utf8').read().split('\n')
assert len(std)==len(pl),(len(std),len(pl))
pat=re.compile(r'^(.*?): \{(.*)\}$')
def parse(l):
    m=pat.match(l)
    if not m: return None
    key=m.group(1); body=m.group(2)
    senses=[s.strip() for s in body.split('; ')]
    out=[]
    for s in senses:
        g,_,r=s.rpartition(': ')
        out.append((g,r))
    return key,out
n=0
with open(f'review/diff-{lang}.txt','w',encoding='utf8') as f, open(f'review/all-{lang}.txt','w',encoding='utf8') as fa:
    for i,(a,b) in enumerate(zip(pl,std),1):
        pa,pb=parse(a),parse(b)
        if pb: fa.write(f"{i}\t{pb[0]}\t"+' | '.join(f"{g[:50]}: {r}" for g,r in pb[1])+'\n')
        if a!=b:
            n+=1
            if not pa or not pb or len(pa[1])!=len(pb[1]) or pa[0]!=pb[0]:
                f.write(f"{i}\tSTRUCT\t{a}\n\t\t{b}\n"); continue
            parts=[]
            for (g1,r1),(g2,r2) in zip(pa[1],pb[1]):
                if g1!=g2: parts.append(f"GLOSS CHANGED [{g1}]->[{g2}]")
                if r1!=r2: parts.append(f"{r1} → {r2}  [{g2[:60]}]")
            f.write(f"{i}\t{pb[0]}\t"+' || '.join(parts)+'\n')
print(lang,n)
