import sys,re,glob,os
d=sys.argv[1]
words=sys.argv[2:]
files=sorted(glob.glob(os.path.join(d,'*.txt')))
txt={os.path.basename(f).split('-')[1]+('-'+os.path.basename(f).split('-')[0]):open(f,encoding='utf8',errors='ignore').read() for f in files}
agg={}
for k,t in txt.items():
    for w in words:
        n=len(re.findall(r'(?<![ऀ-ॿ])'+re.escape(w),t))
        agg.setdefault(w,{}); agg[w][k]=agg[w].get(k,0)+n
for w in words:
    print(w, {k:v for k,v in agg[w].items() if v})
