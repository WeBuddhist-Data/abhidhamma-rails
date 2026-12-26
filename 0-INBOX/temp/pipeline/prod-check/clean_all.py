"""Uncommitted files in 0-INBOX/temp/pipeline, sorted (user 2026-12-26: list only). Deletes nothing."""
import os,re,subprocess,collections
from pathlib import Path
B='0-INBOX/temp/pipeline/'
Z=[x for x in subprocess.run(['git','status','--porcelain=v1','-z','-uall','--',B],capture_output=True).stdout.decode('utf8').split('\0') if x]; F=[(x[:2],x[3+len(B):]) for x in Z]
VI=re.compile(r'^vi-standard-terms/')
GO=re.compile(r'^(my-std-terms/(before|text)/.*|(my|vi)-std-verify/(?!decisions-).*|(durchen-test|en-variants|hi-upload|pi-1-en-live|pe-marks|pi-2-subtitle-markers|subtitle-markers-check|upload-skill-rules|skill-update|pali-footnotes(?!/vi_pi4_subtitle)|pi-2-status|pi-2-upload|pi-3-upload|pi-4-upload|pi-5-hi-mr-variants|pi-5-vi-footnotes|pi-[567]-vi-std-footnotes|ru-notes-3-4|ru-notes-5-6)/.*|bn-all7/hits\.tsv|pi-[67]-subtitle/(before/.*|landed\.py|tocdiff\.py)|cleanup-pi-1-list\.txt|pi-1-languages-brief\.md|pi-[567]-vi-ai/.*|prod-check/(clean-.*|clean_en7\.py))$')
G=collections.defaultdict(list)
for s,r in F: G['vi' if VI.match(r) else 'go' if GO.match(r) and 'M' not in s else 'keep'].append((s,r))
sz=lambda L:sum(os.path.getsize(B+r) for _,r in L if os.path.exists(B+r))/1e6
if __name__=='__main__':
    print('all',len(F))
    for k in ('go','keep','vi'):
        print(f'== {k}: {len(G[k])} files {sz(G[k]):.1f} MB'); C=collections.defaultdict(list); [C[r.split('/')[0]].append((s,r)) for s,r in G[k]]
        for d,L in sorted(C.items(),key=lambda x:-len(x[1])): print(f'  {len(L):3} {sz(L):6.2f} MB {d} {dict(collections.Counter(s for s,_ in L))}')
    Path(B+'prod-check/clean-all-list.txt').write_text('\n'.join(r for _,r in sorted(G['go'],key=lambda x:x[1]))+'\n',encoding='utf8',newline='\n')
