"""Russian pi-7, whole book: build.py <part> <parts>  (from the vault root) -> AI_translation/russian/pi-7-russian-plain-rails_split_chapters"""
import sys,glob,os; D='0-INBOX/temp/pipeline/pi-7-ru/'; sys.path[:0]=[D]; sys.dont_write_bytecode=True
import ru7,lines7
O=os.environ.get('RU7_OUT','AI_translation/russian/pi-7-russian-plain-rails_split_chapters/'); os.makedirs(O,exist_ok=True)
F=sorted(glob.glob('AI_translation/pali/pi-7_split_chapters/*.md'),key=os.path.getsize,reverse=True)
p,n=map(int,sys.argv[1:]); miss=[]
B=[[0,[]] for _ in range(n)]
for f in F: b=min(B,key=lambda x:x[0]); b[0]+=os.path.getsize(f); b[1].append(f)
for f in B[p][1]:
    r=ru7.text(open(f,encoding='utf-8-sig',newline='').read(),miss)
    open(O+os.path.basename(f),'w',encoding='utf-8',newline='\n').write(r.rstrip('\n')+'\n')
print(p,len(B[p][1]),'files, misses',len(miss),miss[:3])
