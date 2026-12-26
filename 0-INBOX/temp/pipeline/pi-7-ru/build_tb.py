"""Russian pi-7 termbase: Russian words from ru1..4.txt (one line per English rendering) + the 24 conditions below.
python -X utf8 -B build_tb.py -> AI_translation/russian/pi-7-pali-russian-termbase-plain.md, termbase-sources.tsv"""
import sys,glob; sys.path.insert(0,'0-INBOX/temp/pipeline/pi-7-ru')
from groups import *
W={int(a):b.strip() for f in sorted(glob.glob('0-INBOX/temp/pipeline/pi-7-ru/ru?.txt')) for a,b in (l.split(' ',1) for l in open(f,encoding='utf-8') if l.strip())}
# condition: (genitive after "условие", prepositional after "при", genitive after "без")
C={'hetu':('корня','корне'),'ārammaṇa':('объекта','объекте'),'adhipati':('преобладания','преобладании'),'anantara':('непосредственного предшествования','непосредственном предшествовании'),
 'samanantara':('непосредственной смежности','непосредственной смежности'),'sahajāta':('совозникновения','совозникновении'),'aññamañña':('взаимности','взаимности'),'nissaya':('опоры','опоре'),'upanissaya':('сильной опоры','сильной опоре'),
 'purejāta':('предшествующего возникновения','предшествующем возникновении'),'pacchājāta':('последующего возникновения','последующем возникновении'),'āsevana':('повторения','повторении'),'kamma':('действия','действии'),'vipāka':('результата','результате'),
 'āhāra':('питания','питании'),'indriya':('способности','способности'),'jhāna':('медитативного погружения','медитативном погружении'),'magga':('пути','пути'),'sampayutta':('связанности','связанности'),'vippayutta':('несвязанности','несвязанности'),
 'atthi':('наличия','наличии'),'natthi':('отсутствия','отсутствии'),'vigata':('исчезновения','исчезновении'),'avigata':('неисчезновения','неисчезновении')}
LOC={(x+'yā' if x[-1] in 'iu' else x[:-1]+'e'):x for x in C}
def rucond(k):
    m=re.fullmatch(r'(\w+?)paccay(ā|ena|o|e|aṃ|assa|oti)',k)
    if m:
        c=m[1]; g=c not in C
        if g: c=c[2:]
        G=C[c][0]
        if m[2]=='ā': return ('без условия ' if g else 'в силу условия ')+G
        if m[2]=='ena': return ('условие не по типу ' if g else 'условие по типу ')+G
        return ('без условия ' if g else 'условие ')+G
    if k in LOC: return 'при '+C[LOC[k]][1]
    return 'без '+C[LOC[k[2:]]][0]
OV={('ceva',):'и',('dvinnampi',):'оба',('katvā',):'сделать',('anantarā',):'сразу после',('paccavekkhaṇā',):'рассмотрение',('duṭṭhena',):'злой',('sahajāto',):'совозникший с',('sahajātā',):'совозникший',('pacchājātā',):'возникший позже',
 ('paripuṇṇaṃ','paripuṇṇā','paripuṇṇo'):'полный'}
OV={k:v for ks,v in OV.items() for k in ks}
for k in BN:   # the pi-1 matrix keeps the pair (ajjhattika / bāhira) apart from the triad (ajjhatta / bahiddhā)
    if re.fullmatch(r'ajjhattik(aṃ|o|ā|assa|e|aṃ|añca|ānañca|ānaṃ)',k): OV[k]='относящийся к внутреннему'
    if re.fullmatch(r'bāhir(aṃ|o|ā|assa|e|añca|ānañca|ānaṃ)',k): OV[k]='относящийся к внешнему'
EXTRA={'hetusahetukadukādi':[('the pair on roots that have roots, and the pairs after it','пара о корнях и имеющем корни и следующие')],'nti':[('quotation mark of the Pāli','закрывающая кавычка')]}
gi={t:i for i,t in enumerate(g)}
out=[];rows=[];stat=collections.Counter()
for k in BN:
    if k in EXTRA: v=EXTRA[k]
    elif auto(k): v=[(EN[k][0][0],rucond(k))]
    else: v=[(s,OV.get(k,W[gi[t]])) for s,t in EN[k]]
    out.append(f"{k}: {{{'; '.join(f'{s}: {r}' for s,r in v)}}}")
    old=[];
    for n in '123456':
        for s,r in RU[n].get(k,[]):
            if r not in [x for x,_ in old]: old.append((r,n))
    st='NEW' if not old else 'SAME' if all(any(r==o for o,_ in old) for _,r in v) else 'CHANGED'; stat[st]+=1
    s=SRC.get(k,['']*4); rows.append('\t'.join([k,s[1],s[2],' / '.join(r for _,r in v),st,' | '.join(f'{o} (pi-{n})' for o,n in old)]))
if __name__=='__main__':
    open('AI_translation/russian/pi-7-pali-russian-termbase-plain.md','w',encoding='utf-8',newline='').write(N('\r\n'.join(out)+'\r\n'))
    open('0-INBOX/temp/pipeline/pi-7-ru/termbase-sources.tsv','w',encoding='utf-8',newline='\n').write(N('\n'.join(rows)+'\n'))
    print(len(out),stat)
    for r in rows:
        f=r.split('\t')
        if f[4]=='CHANGED': print(f[1],f[0],'→',f[3],'| before:',f[5][:110])
