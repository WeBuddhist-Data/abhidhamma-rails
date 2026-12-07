import sys
sys.path.insert(0,'.')
import blk
ks=sys.argv[1].split(',')
data={k:{i:t for f,i,t in blk.load(k)} for k in ks}
for i in sys.argv[2:]:
    for k in ks: print(f'[{k}] {i}: {data[k].get(i)}')
    print()
