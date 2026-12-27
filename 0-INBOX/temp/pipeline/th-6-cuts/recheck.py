"""recheck.py : the phrase check and own integrity tests on main.md / sub.md of this folder"""
import sys,io,contextlib,re,collections; sys.argv=['x','6']; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/thai')
import thlib,check; from pathlib import Path
W=Path('0-INBOX/temp/pipeline/th-6-cuts'); TH='1-SOURCES/Translations/Thai/th-6-thai_tipitaka'; F={TH+'.md':(W/'main.md').read_text(encoding='utf8'),TH+'-subtitle.md':(W/'sub.md').read_text(encoding='utf8')}
_rd=thlib.rd; check.rd=thlib.rd=lambda f:F.get(f) or _rd(f)
import final
with contextlib.redirect_stdout(io.StringIO()): import drift
from check import *
R=final.rows; off={(r[0][0],r[1]) for r in R if r[3][0]}; dr={(e[0][0],e[1]):e for a in drift.ex for e in drift.ex[a]}
if __name__=='__main__':
    print('lost',final.lost,'| flagged',len(R),'really off',len(off),'blocks',len({i for i,_ in off}),'| extra by counting',len(set(dr)-off))
    for q in collections.Counter((r[3][1],r[3][2]) for r in R if r[3][0]).most_common(): print('  ',q)
    O=_rd(TH+'.md'); OS=_rd(TH+'-subtitle.md'); w=lambda s:re.sub(r'\s|↩️','',re.sub(r' \^[\w-]+(?=\n|$)','',re.sub(r'!\[\[[^\]]*\]\]','',s)))
    raw=lambda s:re.sub(r'\n+','\n',re.sub(r' \^[\w-]+(?=\n|$)','',re.sub(r'!\[\[[^\]]*\]\]\n*','',s)).replace(' ↩️',''))
    N,NS=F[TH+'.md'],F[TH+'-subtitle.md']
    print('letters same',w(O)==w(N),w(OS.split('\n---\n',1)[1])==w(NS.split('\n---\n',1)[1]),'| spaces same apart from block breaks',raw(O)==raw(N),'| main and copy same',w(N.split('\n---\n',1)[1])==w(NS.split('\n---\n',1)[1]))
    lk=re.findall(r'pi-6\.md#\^([\w-]+)\]\]',N); print('main links',len(lk),len(set(lk)),'same set as before',lk==re.findall(r'pi-6\.md#\^([\w-]+)\]\]',O))
    sp=[i for i in thlib.pali('1-SOURCES/Text/pi-6-subtitle.md')]; ix={i:k for k,i in enumerate(sp)}; l=re.findall(r'pi-6-subtitle\.md#\^([\w-]+)\]\]',NS); lo=re.findall(r'pi-6-subtitle\.md#\^([\w-]+)\]\]',OS)
    print('copy links in order',[ix[x] for x in l]==sorted(ix[x] for x in l),'| no longer linked',sorted(set(lo)-set(l),key=ix.get)[:8],len(set(lo)-set(l)),'| newly linked',len(set(l)-set(lo)))
    ids=re.findall(r' \^([\w-]+)(?=\n|$)',NS); print('copy ids',len(ids),'twice',len(ids)-len(set(ids)),'before',len(re.findall(r' \^([\w-]+)(?=\n|$)',OS)),'| cuts main',O.count('↩️'),'->',N.count('↩️'))
    pc=lambda s:[re.sub(r'\s','',ID.sub('',p)) for p in s.split('\n---\n',1)[1].split('\n\n') if not p.startswith(('#','!'))]
    a,b=pc(OS),pc(NS); print('pieces under 4 letters',sum(len(x)<4 for x in a),'->',sum(len(x)<4 for x in b),'| over 260',sum(len(x)>260 for x in a),'->',sum(len(x)>260 for x in b),'longest',max(map(len,a)),max(map(len,b)))
