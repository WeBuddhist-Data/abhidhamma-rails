"""Read only: how the Burmese renders each fixed Pāli phrase, by lining up sentences in lines with equal counts."""
import sys,re,collections; sys.path.insert(0,'0-INBOX/temp/pipeline/prod-check'); from phrases import rd
ID=re.compile(r' \^((?:T|\d+)-[\w-]+)\s*$')
def L(f): return {ID.search(p)[1]:re.sub(r'\[\^\w+\]','',re.sub(r'!\[\[.*?\]\]\n','',ID.sub('',p))).replace(' ↩️','').strip().split('\n') for p in rd(f).split('\n\n') if ID.search(p) and p[0]!='#'}
T='3-TRANSFORMATIONS/Translations/my-Contemporary-Burmese-Abhidhamma/pi-%s-burmese-plain.md'
def ps(l): return [s.strip() for s in re.findall(r'.+?(?:[?.](?:["\'’”]+(?:ti)?)?(?=\s|$)|$)',l) if s.strip()]
def bs(l): return [s.strip() for s in re.findall(r'.+?(?:[။?](?:["\'’”]+)?(?=\s|$)|$)',l) if s.strip()]
if __name__=='__main__':
    for b,ph in (('5',[r'Āmantā',r'Na hevaṃ vattabbe',r'Ājānāhi niggah',r'Ājānāhi paṭik',r'Hañci',r'No ce pana',r'Tena hi',r'Attheva suttant',r'Yaṃ tattha',r'Nanu',r'Vattabbaṃ',r'Na vattabbaṃ',r'.*vuttaṃ bhagavatā',r'.*\?$']),('6',[r'Āmantā',r'Natthi',r'No\.',r'\(Ka\)',r'\(Kha\)',r'.*, no ca ',r'.*\?$',r'.*[^?]$'])):
        P,X=L(f'1-SOURCES/Text/pi-{b}.md'),L(T%b); c=collections.defaultdict(collections.Counter); eq=ne=0
        for i in P:
            if len(P[i])!=len(X[i]): ne+=1; continue
            for a,x in zip(P[i],X[i]):
                a,x=ps(a),bs(x)
                if len(a)!=len(x): ne+=1; continue
                eq+=1
                for s,y in zip(a,x):
                    for r in ph:
                        if re.match(r,s):
                            for k,z in (('S',y[:22]),('E',y[-14:])): c[r,k][z]+=1
        print('=== pi-',b,'lines equal',eq,'not',ne)
        for k in c: print(k,sum(c[k].values()),'\n    ',' | '.join(f'{a}×{n}' for a,n in c[k].most_common(14)))
