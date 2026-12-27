import re,sys,collections,random
M='↩️'
BN='3-TRANSFORMATIONS/Translations/bn-Contemporary-Bengali-Abhidhamma/pi-%d-bengali-plain.md'; PI='1-SOURCES/Text/pi-%d.md'
sys.path.insert(0,'0-INBOX/temp/pipeline/prod-check')
from phrases import B,rd
def load(n):
    X,P=B(rd(BN%n)),B(rd(PI%n))
    bad=[i for i in set(X)|set(P) if i not in X or i not in P or len(X[i])!=len(P[i])]
    return X,P,bad
