import re,sys,os,glob,json
R='/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/'
D={'hi':R+'AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters/',
   'bk':R+'0-INBOX/temp/pipeline/pi-4-std-terms/backup-hi-text/pi-4-hindi-plain-rails_split_chapters/',
   'pi':R+'AI_translation/pali/pi-4_split_chapters/'}
ORDER=['preamble.md']+['%d-'%i for i in range(1,12)]
def files(k):
    fs=sorted(os.listdir(D[k]))
    out=[]
    for o in ORDER:
        for f in fs:
            if f==o or (o.endswith('-') and f.startswith(o) and f.endswith('.md')): out.append(f)
    return out
def load(k):
    """returns list of (file, id, text, footnote-defs dict)"""
    res=[]
    for f in files(k):
        txt=open(D[k]+f,encoding='utf8').read()
        buf=[]
        for line in txt.split('\n'):
            m=re.search(r'\s\^([\w-]+)\s*$',line)
            if m:
                buf.append(line[:m.start()])
                res.append((f,m.group(1),'\n'.join(buf).strip()))
                buf=[]
            elif line.strip() and not line.startswith('[^') and not line.startswith('---'):
                buf.append(line)
    return res
def fndefs(k):
    d={}
    for f in files(k):
        for line in open(D[k]+f,encoding='utf8'):
            m=re.match(r'\[\^(\w+)\]:\s*(.*)',line)
            if m: d[(f,m.group(1))]=m.group(2).strip()
    return d
if __name__=='__main__':
    ids=sys.argv[1:]
    data={k:{i:(f,t) for f,i,t in load(k)} for k in ('pi','bk','hi')}
    for i in ids:
        for k in ('pi','bk','hi'):
            v=data[k].get(i)
            print(f'[{k}] {i}:', v[1] if v else None)
        print()
