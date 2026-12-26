"""Bengali pi-6/pi-7 inbox clean-up (user 2026-12-26). Lists by default, deletes with --delete. Untracked files only."""
import os,sys,re,subprocess,time,collections
R='0-INBOX/temp/pipeline/'; D=['pi-6-bn','pi-7-bn','bn-all7','bn-6-7-subtitle']
KEEP=re.compile(r'^(pi-6-bn/(bn6|lines6|build)\.py|pi-7-bn/(bn7|lines7|heads7|rem7|build)\.py|pi-7-bn/work/(adjstems\.txt|build_tb\.py|samplelist\.py|load\.py)|pi-6-bn/work/slips\.txt|pi-[67]-bn/(decisions-pi-[67]-bengali\.md|later\.md|short-forms\.md|termbase-review\.md|termbase-sources\.tsv|notes/notes-for-approval\.md|reader/(reader-brief\.md|known\.md|findings-\d\.tsv))|bn-all7/(decisions-bengali-all7\.md|hits\.tsv|rules7\.py))$')
tracked=set(subprocess.run(['git','ls-files','--']+[R+d for d in D],capture_output=True,text=True,encoding='utf-8').stdout.split('\n'))-{''}
dele=[];keep=[]
for d in D:
    for p,_,fs in os.walk(R+d):
        for f in fs:
            q=os.path.join(p,f).replace('\\','/'); (keep if KEEP.match(q[len(R):]) else dele).append(q)
print('tracked in git:',len(tracked)); sz=lambda L:sum(os.path.getsize(x) for x in L)/1e6
print(f'keep {len(keep)} ({sz(keep):.1f} MB), delete {len(dele)} ({sz(dele):.1f} MB)')
t=[os.path.getmtime(x) for x in dele]; print('dates',time.strftime('%Y-%m-%d',time.localtime(min(t))),time.strftime('%Y-%m-%d',time.localtime(max(t)))) if t else 0
print('kinds',collections.Counter(os.path.splitext(x)[1] for x in dele).most_common(12)); print('KEEP',*[k[len(R):] for k in keep],sep='\n  ')
if tracked: sys.exit('STOP: tracked files here')
if '--delete' in sys.argv:
    for x in dele: os.remove(x)
    for d in D:
        for p,_,_ in os.walk(R+d,topdown=False):
            if not os.listdir(p): os.rmdir(p)
    print('deleted')
