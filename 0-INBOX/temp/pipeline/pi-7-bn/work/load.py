"""P, E: block id -> text of the Pāli and of the English pi-7; ORDER: ids in book order"""
import glob,re,unicodedata,sys,os
sys.stdout.reconfigure(encoding='utf-8')
N=lambda x:unicodedata.normalize('NFC',x)
def bl(fs):
    d={};fo={}
    for f in fs:
        c=[]
        for l in N(open(f,encoding='utf-8-sig').read()).replace('\r','').split('\n'):
            if l.startswith('![[') or l.startswith('[^'): continue
            if not l.strip(): c=[]; continue
            c.append(l); m=re.search(r' \^([\w-]+)\s*$',l)
            if m: d[m[1]]=re.sub(r' ?↩️|\[\^\w+\]','','\n'.join(c)).replace(' ^'+m[1],''); fo[m[1]]=os.path.basename(f)[:4]; c=[]
    return d,fo
P,FO=bl(sorted(glob.glob('AI_translation/pali/pi-7_split_chapters/*.md'),key=lambda f:(not f.endswith('preamble.md'),f)))
ORDER=list(P)
