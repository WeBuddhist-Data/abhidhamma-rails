"""all misses of the whole book, unique, with counts: miss.py part parts -> work/miss.<part>.tsv"""
import sys,glob,collections,os; D='0-INBOX/temp/pipeline/pi-7-ru/'; sys.path[:0]=[D]
import ru7,lines7; a,b=int(sys.argv[1]),int(sys.argv[2]); c=collections.Counter(); ex={}; t=m=0; memo={}
for f in sorted(glob.glob('AI_translation/pali/pi-7_split_chapters/*.md'))[a::b]:
    for l in ru7.N(open(f,encoding='utf-8-sig').read()).replace('\r','').split('\n'):
        if not l.strip(): continue
        t+=1; k=ru7.IDR.sub('',l)
        if k not in memo: x=[]; ru7.text(k,x); memo[k]=x[0][1] if x else ''
        if memo[k]: m+=1; i=ru7.IDR.search(l); c[memo[k]]+=1; ex.setdefault(memo[k],(f.split('/')[-1].split(chr(92))[-1],k))
os.makedirs(D+'work',exist_ok=True)
with open(D+f'work/miss.{a}.tsv','w',encoding='utf-8') as o:
    for k,n in c.most_common(): o.write(f'{n}\t{k}\t{ex[k][0]}\t{ex[k][1]}\n')
print(a,t,m)
