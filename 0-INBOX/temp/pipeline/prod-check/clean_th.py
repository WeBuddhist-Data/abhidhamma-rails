"""Thai pi-6/pi-7 inbox clean-up (user 2026-12-26). Lists by default, deletes with --delete. Untracked files only."""
import os,sys,re,subprocess,time,collections
R='0-INBOX/temp/pipeline/'; D=['th-6-7-subtitle','th-5-subtitle']
KEEP=re.compile(r'^(th-6-7-subtitle/(lib|sent|cuts|simil|refine|build_main|check_main|drift2|write|judge|validate|groups|refine5|judge5|ends5|runs5|rd5|putback|cmpcopy|neigh|samecut)\.py|th-6-7-subtitle/(send24|toc2)\.sh|th-6-7-subtitle/studio-th-2-thai_tipitaka-subtitle-[12]\.log|th-5-subtitle/((apply|cuts|lib|sent|show|validate)\.py|hand\.json))$')
tracked=set(subprocess.run(['git','ls-files','--']+[R+d for d in D],capture_output=True,text=True,encoding='utf-8').stdout.split('\n'))-{''}
dele=[];keep=[]
for d in D:
    for p,_,fs in os.walk(R+d):
        for f in fs:
            q=os.path.join(p,f).replace('\\','/'); (keep if KEEP.match(q[len(R):]) else dele).append(q)
sz=lambda L:sum(os.path.getsize(x) for x in L)/1e6
print('tracked in git:',len(tracked)); print(f'keep {len(keep)} ({sz(keep):.1f} MB), delete {len(dele)} ({sz(dele):.1f} MB)')
t=[os.path.getmtime(x) for x in dele]; print('dates',time.strftime('%Y-%m-%d',time.localtime(min(t))),time.strftime('%Y-%m-%d',time.localtime(max(t))))
print('delete by folder',dict(collections.Counter(re.sub(r'(ledgers-\d).*',r'\1',os.path.dirname(x)[len(R):]) for x in dele)))
if tracked: sys.exit('STOP: tracked files here')
if '--delete' in sys.argv:
    for x in dele: os.remove(x)
    for d in D:
        for p,_,_ in os.walk(R+d,topdown=False):
            if not os.listdir(p): os.rmdir(p)
    print('deleted')
