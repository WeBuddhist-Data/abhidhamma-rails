import sys,re
sys.path.insert(0,'.')
import blk
rx=sys.argv[1]; k=sys.argv[2] if len(sys.argv)>2 else 'hi'; only=sys.argv[3].split(",") if len(sys.argv)>3 and sys.argv[3] else None
w=int(sys.argv[4]) if len(sys.argv)>4 else 60
for f,i,t in blk.load(k):
    if only and i not in only: continue
    s=t if k!='pi' else t
    for m in re.finditer(rx,s, re.I if k=='pi' else 0):
        print(i, '…'+s[max(0,m.start()-w):m.end()+w].replace('\n',' ⏎ ')+'…')
