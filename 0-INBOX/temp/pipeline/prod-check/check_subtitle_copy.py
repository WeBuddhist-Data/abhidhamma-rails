import sys,re,json; sys.path.insert(0,'4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import payloads
D=sys.argv[1].removesuffix('.md'); N=re.search(r'(?:pi|th)-(\d)',D.split('/')[-1])[1]   # usage: check_subtitle_copy.py <main note.md>
a=payloads.build(D+'.md','translation'); b=payloads.build(D+'-subtitle.md','translation'); f=lambda s:re.sub(r'[\s↩️]','',s); A,B=a['edition']['content'],b['edition']['content']; print('same letters',f(A)==f(B),len(A),len(B))
def heads(ns,d=0):
    for n in ns: yield (d,json.dumps(n['title'],ensure_ascii=False)); yield from heads(n.get('subsections') or [],d+1)
print('headings',len(list(heads(a['toc']))),list(heads(a['toc']))==list(heads(b['toc'])))
print('durchens',len(a['durchens']),len(b['durchens']),[(f(A[x['span']['start']:x['span']['end']]),x['text']) for x in a['durchens']]==[(f(B[x['span']['start']:x['span']['end']]),x['text']) for x in b['durchens']])
print('footnotes',len(a['footnotes']),len(b['footnotes']),[(len(f(A[:x['position']])),x['text']) for x in a['footnotes']]==[(len(f(B[:x['position']])),x['text']) for x in b['footnotes']])
print('segments',len(a['edition']['segmentation']['segments']),len(b['edition']['segmentation']['segments'])); al=b['alignment']; print('alignment',type(al).__name__,len(al) if al else al,str(al)[:200]); print('lint',a['lint']['status'],b['lint']['status'])
s=open(D+'-subtitle.md',encoding='utf-8').read(); r=open(f'1-SOURCES/Text/pi-{N}-subtitle.md',encoding='utf-8').read()
ids=re.findall(r' \^([\w-]+)\s*$',s,re.M); rid=re.findall(r' \^([\w-]+)\s*$',r,re.M); t=set(re.findall(r'!\[\[[^#\]]*#\^([\w-]+)\]\]',s)); print('ids',len(ids),len(set(ids)),'same as Pāli',ids==rid,'marks left',s.count('↩️')); h={m for m in re.findall(r'^#.* \^([\w-]+)\s*$',r,re.M)}; print('Pāli pieces not linked',[x for x in rid if x not in h and x not in t])
