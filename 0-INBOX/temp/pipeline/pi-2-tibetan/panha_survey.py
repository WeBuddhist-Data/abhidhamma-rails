import re, collections, build as b
items=b.parse(b.SOURCE.read_text(encoding="utf-8-sig"))
done=0; subj=collections.Counter(); of=[]; other=collections.Counter()
inp=False
for i,m,p in items:
    if m:
        if len(m)<=4: inp = "Pañhāpucchak" in p
        if inp and not b.HEADS.get(i): other["HEAD "+p]+=1
        continue
    if not inp or b.block(p): continue
    for c in b.SPLIT.split(p)[::2]:
        c=re.sub(r"\s+"," ",c.strip().lower())
        if not c or b.clause(c): continue
        mm=re.match(r"(.+?) kati ",c+" ")
        if mm: of.append(mm[1]); continue
        mm=re.match(r"(.+?) (siyā|na|no) ",c)
        if mm: subj[mm[1]]+=1
        else: other[c]+=1
print("OF",sorted(set(of)))
print("SUBJ",subj.most_common())
print("OTHER",len(other))
print("\n".join(f"{n} {c}" for c,n in other.most_common()))
