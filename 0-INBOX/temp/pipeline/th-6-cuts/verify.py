"""the written Thai files against the committed ones, with nothing taken from move.py"""
import re,subprocess,collections
T='1-SOURCES/Translations/Thai/th-6-thai_tipitaka'
new=lambda f:open(f,'rb').read(); old=lambda f:subprocess.run(['git','show','c10651e7:'+f],capture_output=True).stdout
def parts(b): s=b.decode('utf8').replace('\r\n','\n'); return s.split('\n---\n',1)
def lines(s):   # plain text lines in order, headings kept
    s=re.sub(r'!\[\[[^\]]*\]\]','',s).replace(' ↩️',''); s=re.sub(r'(?m) \^[\w-]+$','',s); return [l for l in s.split('\n') if l]
for x in ('.md','-subtitle.md'):
    a,b=old(T+x),new(T+x); (fa,ta),(fb,tb)=parts(a),parts(b)
    print(x,'| frontmatter same',fa==fb,'| lone LF',len(re.findall(rb'(?<!\r)\n',b)),'| letters and headings same',re.sub(r'\s','',''.join(lines(ta)))==re.sub(r'\s','',''.join(lines(tb))),'| headings',re.findall(r'(?m)^#+ .*',ta)==re.findall(r'(?m)^#+ .*',tb))
    if x=='.md': print('   every line and space the same:',lines(ta)==lines(tb))
m,s=parts(new(T+'.md'))[1],parts(new(T+'-subtitle.md'))[1]
PI=set(re.findall(r'(?m) \^([\w-]+)$',open('1-SOURCES/Text/pi-6.md',encoding='utf8').read())); PS=[i for i in re.findall(r'(?m) \^([\w-]+)$',open('1-SOURCES/Text/pi-6-subtitle.md',encoding='utf8').read())]
lm,ls=re.findall(r'pi-6\.md#\^([\w-]+)\]\]',m),re.findall(r'pi-6-subtitle\.md#\^([\w-]+)\]\]',s)
print('links that point nowhere',[i for i in lm if i not in PI],[i for i in ls if i not in set(PS)][:5])
B=lambda i:re.sub(r'(?<=\d)[a-z]+$','',i)
# each block of the main file and its pieces in the copy: same text, same count of cuts, and the pieces link to the block's own Pali
bm=[(re.search(r' \^([\w-]+)$',q)[1],q) for q in m.strip('\n').split('\n\n') if q[0] not in '#!']; ps=s.strip('\n').split('\n\n'); pc=collections.defaultdict(list); lk=collections.defaultdict(list); pend=[]
for q in ps:
    if q.startswith('!'): pend=re.findall(r'\^([\w-]+)\]\]',q); continue
    if q.startswith('#'): continue
    i=re.search(r' \^([\w-]+)$',q)[1]; k=i if any(i==x for x,_ in ()) else i; pc[k].append(re.sub(r' \^[\w-]+$','',q)); lk[k]=pend; pend=[]
ids=[i for i,_ in bm]; grp=collections.defaultdict(list); S=set(ids)
for i in pc: grp[i if i in S else B(i)].append(i)
z=lambda t:re.sub(r'\s','',t); bad=[]; ml={}; pend=[]
for q in m.strip('\n').split('\n\n'):
    if q.startswith('!'): pend=re.findall(r'\^([\w-]+)\]\]',q)
    elif q[0]!='#': ml[re.search(r' \^([\w-]+)$',q)[1]]=pend; pend=[]
for i,q in bm:
    t=re.sub(r' \^[\w-]+$','',q).split(' ↩️'); g=grp[i]
    if [z(x) for x in t]!=[z(pc[k][0]) for k in g]: bad.append(('text',i))
    if any(B(l) not in ml[i] for k in g for l in lk[k]): bad.append(('links',i))
    if any(not lk[k] for k in g): bad.append(('no link',i))
print('blocks',len(bm),'pieces',len(pc),'| blocks where main and copy differ',len(bad),bad[:8])
