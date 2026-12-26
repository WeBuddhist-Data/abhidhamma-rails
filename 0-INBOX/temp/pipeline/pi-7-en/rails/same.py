"""same.py: negated states that share their English with another stem (no-/na- and -ttaka forms may, nothing else)"""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'.')
import frames_en as F, collections
d=collections.defaultdict(list)
for k,e in F.ADJ.items():
    d[F.single(e)].append(k)
for e,k in d.items():
    if len(k)>1 and any(x in F.NEG for x in k): print(e,k)
