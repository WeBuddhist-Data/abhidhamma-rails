"""Russian pi-7: the editor's remarks, clause by clause. rem(text) -> Russian, or raises Miss. Exact remarks stay in lines7.py (REM)."""
import re
import ru7, rumorph
from ru7 import N,C,Miss,count,NUMW,clit,cat,loc,cond,nps,join,number,phrase,adj,CL,up,low,lookup,names
from rumorph import noun
import heads_ru
def D(s): return {N(a.strip()):N(b.strip()) for a,b in (l.split(' = ',1) for l in s.strip().split('\n') if l.strip())}
CASES='NGDAIP'
class Nm:
    """a name: head noun that declines + tail that does not"""
    def __init__(s,head,tail='',n='s',ad=None): s.head=head; s.tail=tail; s.n=n; s.ad=ad or []; s.g=rumorph.gender(head)
    def r(s,c):
        a=' '.join(adj(x,c,s.n,s.g) for x in s.ad)
        return ((a+' ' if a else '')+noun(s.head,c,s.n)+(' '+s.tail if s.tail else '')).strip()
class Fx:
    """fixed text for every case"""
    def __init__(s,forms,n='s',g='n'): s.f=forms; s.n=n; s.g=g
    def r(s,c): return s.f[CASES.index(c)] if isinstance(s.f,(list,tuple)) else s.f
VAR={'sahajāta':'о совозникновении','paṭicca':'о зависимости','paccaya':'об обусловленности','nissaya':'об опоре','saṃsaṭṭha':'о соединённости','sampayutta':'о связанности','pañhā':'разбора вопросов','pucchā':'вопросов'}
FRM={'anuloma':'утвердительный','paccanīya':'отрицательный','anulomapaccanīya':'утвердительно-отрицательный','paccanīyānuloma':'отрицательно-утвердительный'}
for w in 'ход подсчёт круг'.split(): rumorph.SPEC.setdefault(w,'m')
for w in 'форма группа'.split(): rumorph.SPEC.setdefault(w,'f-a')
W={}                                                                     # stems of single names -> Nm (filled below)
def nm(w):
    """a stem without its ending -> Nm or None"""
    if w in W: return W[w]
    m=re.fullmatch(r'(\w+?)vār',w)
    if m and m[1] in VAR: return Nm('раздел',VAR[m[1]])
    if m and m[1] in FRM: return Nm('раздел',adj(FRM[m[1]],'G','s','f')+' формы')
    m=re.fullmatch(r'(\w+?)vāra(anuloma|paccanīya)',w) or re.fullmatch(r'(\w+?)vār(ānuloma)',w)
    if m and m[1] in VAR: return Nm('форма','раздела '+VAR[m[1]],ad=[FRM[m[2].replace('ānu','anu')]])
    m=re.fullmatch(r'(\w+?)gaṇan',w)
    if m and m[1] in FRM: return Nm('подсчёт',adj(FRM[m[1]],'G','s','f')+' формы')
    if m and m[1]=='paccaya': return Nm('подсчёт','условий')
    if m and m[1].removesuffix('vāra') in VAR: return Nm('подсчёт','раздела '+VAR[m[1].removesuffix('vāra')])
    if w in FRM: return Nm('форма',ad=[FRM[w]])
    if w in('anulom','paccanīy','anulomapaccanīy','paccanīyānulom'): return Nm('форма',ad=[FRM[w+'a']])
    m=re.fullmatch(r'(na|no)?(\w+?)paccay',w)
    if m and m[2] in C and not(m[1]=='na' and 'na'+m[2]=='natthi' and False): return Nm('условие',C[m[2]][0]) if not m[1] else Fx(['отсутствие условия '+C[m[2]][0],'отсутствия условия '+C[m[2]][0],'отсутствию условия '+C[m[2]][0],'отсутствие условия '+C[m[2]][0],'отсутствием условия '+C[m[2]][0],'отсутствии условия '+C[m[2]][0]])
    if w.endswith('mūlak') or w.endswith('mūl'):
        x=w.removesuffix('k').removesuffix('mūla').removesuffix('mūl')
        if x.endswith('paccaya'): x=x[:-7]
        if x in C: return Nm('ряд','на основе '+C[x][0])
        if x[:2] in('na','no') and x[2:] in C: return Nm('ряд','на основе отсутствия условия '+C[x[2:]][0])
        n={'eka':'одного условия','du':'двух условий','ti':'трёх условий','catu':'четырёх условий','pañca':'пяти условий','tevīsati':'двадцати трёх условий','sabba':'всех условий'}.get(x)
        if n: return Nm('ряд','на основе '+n)
        t=state(x)
        if t: return Nm('ряд','на основе '+t)
    m=re.fullmatch(r'(\w+?)t?(duk|tik|gocchak)',w)
    if m:
        r=heads_ru.name(m[1],m[2])
        if r: h,t=r.split(' ',1); return Nm(h,t)
        if w in('cūḷantaraduk','mahantaraduk'): return Nm('пара','промежуточные',n='p') and Fx([a+' промежуточн'+b+' пар'+c for a,b,c in (('малые','ые','ы'),('малых','ых',''),('малым','ым','ам'),('малые','ые','ы'),('малыми','ыми','ами'),('малых','ых','ах'))] if w[0]=='c' else [a+' промежуточн'+b+' пар'+c for a,b,c in (('большие','ые','ы'),('больших','ых',''),('большим','ым','ам'),('большие','ые','ы'),('большими','ыми','ами'),('больших','ых','ах'))],'p')
    m=re.fullmatch(r'(\w+?)pad',w)
    if m:
        t=state(m[1],'N')
        if t: return Nm('слово','«'+t+'»')
def state(x,c='G'):
    """kusala, avitakkavicāramatta -> явления …"""
    t=cat(x[:-1]+'aṃ' if x[-1:]=='a' else x) or cat(x+'ṃ') or cat(x)
    if not t: return None
    if c=='N': return ru7.finish(phrase(t,'N'))
    y=nps([x[:-1]+'aṃ' if x[-1:]=='a' and cat(x[:-1]+'aṃ') else x if cat(x) else x+'ṃ','dhammaṃ'])
    r=ru7.finish(y[0].render('G')); return r+CL if ', ' in r else r
ENDS=('assa','ānaṃ','āni','esu','aṃ','ā','o','e','a','āya','ena','ehi','iṃ','i')
def name(w):
    for e in ENDS:
        if w.endswith(e) and len(w)>len(e):
            x=nm(w[:-len(e)])
            if x:
                if e in('ā','āni','ānaṃ','esu') and isinstance(x,Nm) and not w.endswith(('gaṇanā','mātikā','ghaṭanā')) and x.n=='s' and x.head in('ряд','слово','форма','раздел','условие'):
                    y=Nm(x.head,x.tail,'p',x.ad); return y,e
                return x,e
    return None
V={'vitthāret':'развернуть','kā':'составить','kat':'составить','gaṇet':'посчитать','gaṇat':'посчитать','gaṇit':'посчитать','vibhajit':'разобрать','niyāmet':'уточнить','uddharit':'извлечь','pucchit':'задать','dīpet':'показать','dasset':'показать','pekkhit':'посмотреть','daṭ':'посмотреть','bandhit':'замкнуть','vajjet':'исключить','pahā':'исключить','gahet':'взять','niddisit':'указать','vitthāra':'развернуть','vitthāre':'развернуть','vitthārat':'развернуть','chaḍḍet':'исключить','ñā':'знать','likhit':'написать','ṭhapet':'оставить','parivattet':'перевернуть','saṃkhipit':'сократить','paripūret':'дополнить'}
def gerund(w):
    m=re.fullmatch(r'(\w+?)(?:tabb|bb|ṭṭhabb)(aṃ|o|ā|āni|e)',w)
    if not m: return None
    for k in(m[1]+'t',m[1]):
        if k in V: return V[k]
ADV=D('''
evaṃ = так же
tathā = так же
idha = здесь
iha = здесь
ettha = здесь
etthāpi = и здесь
idhāpi = и здесь
sabbattha = везде
iminā kāraṇena = таким же образом
iminākārena = таким же образом
iminā nayena = таким же способом
etenupāyena = этим способом
anumajjantena = проходя по порядку
asammohantena = не путаясь
asammuyhantena = не путаясь
sajjhāyantena = читая вслух
sajjhāyamaggena = в порядке чтения вслух
vācanāmaggena = в порядке чтения
gaṇentena = при подсчёте
upadhāretvā = внимательно рассмотрев
passitvā = посмотрев
ñatvā = зная
vitthārena = подробно
sādhukaṃ = тщательно
visuṃ = отдельно
paccayavasena = по образцу раздела об обусловленности
arūpe = в мире без форм
arūpeyeva = только в мире без форм
paṭisandhikkhaṇe = в момент перерождения
paṭisandhikkhaṇepi = и в момент перерождения
pavatte = в ходе жизни
pavatteyeva = только в ходе жизни
pañcavokāreyeva = только в мире с пятью совокупностями
pāḷiyaṃ = в тексте
kāmāvacare = в относящемся к сфере чувственного
rūpāvacare = в относящемся к сфере форм
arūpāvacare = в относящемся к сфере без форм
ante = в конце
pacchā = затем
dvīsupi = в обоих
dvīsu = в двух
tīsu = в трёх
tīsupi = во всех трёх
imesu dvīsu = в этих двух
imesu padesu = при этих словах
heṭṭhā = выше
gaṇitakena = по подсчёту
gaṇanāya = в подсчёте
puna = снова
pana = же
''')
AFT={'проходя по порядку','не путаясь','читая вслух','внимательно рассмотрев','посмотрев','зная'}
SAD=re.compile(r'(\w+?)(?:sadis|sadisa)(aṃyeva|āyeva|oyeva|aṃ|o|ā|āni|e)')
def like(x):
    """what something is like: the nominative after «как»"""
    x=x.rstrip('-')
    if x.endswith('paccaya') and x[:2] in('na','no') and x[2:-7] in C and x!='natthipaccaya': return 'без условия '+C[x[2:-7]][0]
    for e in('','ṃ'):
        y=name(x+e) or name(x[:-1]+'aṃ') if x else None
        if y: return y[0].r('N')
    c=x[:-7] if x.endswith('paccaya') else x
    if x in C: return 'при '+C[x][1]
    if x[:2] in('na','no') and x[2:] in C: return 'без '+C[x[2:]][0]
    if x.endswith('paccaya') and x[:2] in('na','no') and x[2:-7] in C: return 'без условия '+C[x[2:-7]][0]
    m=re.fullmatch(r'(\w+?duka|\w+?ttika)(\w+)',x)
    if m:
        a=name(m[1][:-1]+'aṃ'); b=m[2]
        if a:
            if b in('kusala','akusala','abyākata'): return {'kusala':'благое','akusala':'неблагое','abyākata':'этически неопределённое'}[b]+' с '+heads_ru.ins(a[0].r('N')).replace('пара','парой',1)
            y=name(b[:-1]+'aṃ') 
            if y: return y[0].r('N')+' '+a[0].r('G')
    if x in LIKE: return LIKE[x]
    y=nps([x[:-1]+'aṃ' if x[-1]=='a' else x+'ṃ'])
    return ru7.finish(join(y,'N'))
LIKE=D('''
paṭhamagamana = первый ход
dutiyagamana = второй ход
paṭicca = в разделе о зависимости
paccaya = в разделе об обусловленности
nissaya = при опоре
vāra = раздел
purima = раньше
dutiyavāra = второй раздел
dutiyaupanissaya = при второй сильной опоре
paṭhamaghaṭana = первое сочетание
''')
FIXCL=D('''
evaṃ itare dve gaṇanāpi sampayuttavāropi kātabbo = так следует составить два других подсчёта и раздел о связанности
evaṃ itare dve gaṇanāpi nissayavāropi kātabbo = так следует составить два других подсчёта и раздел об опоре
evaṃ itare dve gaṇanāpi sahajātavāropi kātabbo = так следует составить два других подсчёта и раздел о совозникновении
''')
import rem_fix; FIXCL.update(D(rem_fix.CL_)); WHOLE=D(rem_fix.WH)
def pi(w):
    """Xpi, Xyeva, X-ca -> (X, и, только)"""
    a=t=False; w0=w
    if w in('pañca','ca'): return w,a,t
    if w[:-2] in NUMW or count(w[:-2]) :
        if w.endswith('pi'): return w[:-2],True,t
    if w.endswith('yeva') and len(w)>6: w=w[:-4]; t=True
    if re.search('(aṃ|iṃ|uṃ|ā|e|o|i)pi$',w) and w!='pi': w=w[:-2]; a=True
    elif w.endswith('mpi'): w=w[:-3]+'ṃ'; a=True
    elif w.endswith('ñca'): w=w[:-3]+'ṃ'; a='ca'
    elif w.endswith('meva'): w=w[:-4]+'ṃ'; t=True
    return w,a,t
def fin(r):
    r=ru7.finish(r); return r+CL if ', ' in r else r
def objs(ws,c):
    """names -> (Russian in case c, number, gender)"""
    out=[]; grp=[]; kinds=[]
    def flush():
        nonlocal grp
        if grp:
            for y in nps(grp): out.append((fin(y.render(c)),y.n,y.g,False))
            grp=[]
    i=0
    while i<len(ws):
        w,a,t=pi(ws[i]); k=i+1
        if w=='ca': i+=1; continue
        al=''; AL=w in('sabbe','sabbā')
        num=None
        if w in('sabbe','sabbā','sabbāni') and i+1==len(ws): flush(); out.append(({'G':'всех','P':'всех','D':'всем','I':'всеми'}.get(c,'все'),'p','m',False)); i+=1; continue
        if w in('sabbe','sabbā','sabbāni','sabbaṃ','sabbo','avasesā','avasesāni','itare','ime','imāni','imaṃ','idaṃ','imā','taṃ','tāni','taṃyeva','ye','te') and i+1<len(ws):
            al={'sabb':'весь','avas':'остальной','itar':'другой','ime':'этот','imān':'этот','imaṃ':'этот','imā':'этот','idaṃ':'этот','taṃ':'тот же'}.get(w[:4],{'taṃ':'тот же','ime':'этот','imā':'этот'}.get(w)); i+=1; w,a2,t2=pi(ws[i]); a=a or a2; t=t or t2
        if w in NUMW or count(w): num=NUMW.get(w) or w; i+=1; na=a; nt=t; w,a,t=(pi(ws[i]) if i<len(ws) else ('',a,t)); a=a or na; t=t or nt
        if num is not None and na is True and not al: al='оба' if num==2 else 'весь'; a=False
        if num is not None and (w=='' or not(re.fullmatch('pañh(ā|o|āsu)',w) or w in('vārā','paccayā','kātabbā','padāni','mūlāni','upanissayā','nānākkhaṇikā','ghaṭanā','khandhā','gaṇanā'))):
            flush(); out.append((('только ' if t else '')+number(num,c,'m') if isinstance(num,int) and al=='' else 'оба' if al=='оба' else (qual(al,c,'p','m')+' ' if al else '')+(count(pi(ws[i-1])[0]) or str(num)),'p','m',a)); continue
        if num is not None:
            flush(); h={'pañh':'вопрос','vārā':'раздел','pacc':'условие','padā':'слово','mūlā':'начало','gaṇa':'подсчёт','upan':'опора','nānā':'другой момент','ghaṭ':'сочетание','khan':'совокупность'}[w[:4]]
            q=numphr(num,h if h not in('другой момент',) else 'раздел',c,al)
            if h=='вопрос' and len(out)==1 and len(out[0])>4 and isinstance(out[0][4],Nm) and out[0][4].head=='ряд': q+=' в ряду '+out.pop()[4].tail
            if h=='опора': q=numphr(num,'опора',c,al,'сильный')
            if h=='другой момент': q=(count(ws[i-1]) or str(num))+', '+'относящиеся к другому моменту'
            out.append((('только ' if t else '')+q,'p','m',a)); i+=1; continue
        y=name(w)
        if re.fullmatch('pañh(aṃ|ā|o|e|āsu|ānaṃ)',w): y=(Nm('вопрос',n='p' if w!='pañho' else 's'),'')
        if y:
            flush(); y=y[0]
            if AL and isinstance(y,Nm) and y.n=='s': y=Nm(y.head,y.tail,'p',y.ad)
            if AL and a is True: a=False
            r=y.r(c)
            if al: r=qual(al,c,y.n,y.g)+' '+r
            out.append((('только ' if t else '')+r,y.n,y.g,a,None if t or al else y)); i+=1; continue
        if t: flush()
        if al:
            flush(); z=nps([w]); y=z[0]; out.append((qual(al,c,y.n,y.g)+' '+ru7.finish(y.render(c)),y.n,y.g,a)); i+=1; continue
        if a is True or t:
            flush(); z=nps([w]); y=z[0]; out.append((('только ' if t else '')+ru7.finish(y.render(c)),y.n,y.g,a)); i+=1; continue
        grp.append(ws[i]); i+=1
    flush()
    if not out: raise Miss('no name')
    out=fold(out,c)
    r=[o[0] for o in out]
    if all(o[3] is True for o in out): s=', '.join('и '+x for x in r) if len(r)>1 else 'и '+r[0]
    else: s=heads_ru.lst(r)
    one=len(out)==1
    return s,'s' if one and out[0][1]=='s' else 'p',out[0][2]
def fold(out,c):
    """раздел о A, раздел о B -> разделы о A и о B; утвердительная форма, отрицательная форма -> утвердительная и отрицательная формы"""
    o=[]; i=0
    while i<len(out):
        y=out[i][4] if len(out[i])>4 else None; j=i+1
        if isinstance(y,Nm) and y.head in('раздел','форма') and y.n=='s' and (y.ad or y.tail[:1]=='о'):
            same=lambda z: len(z)>4 and isinstance(z[4],Nm) and z[4].head==y.head and z[4].n=='s' and (bool(z[4].ad)==bool(y.ad)) and (z[4].ad or z[4].tail[:1]=='о') and (not y.ad or z[4].tail==y.tail)
            while j<len(out) and same(out[j]): j+=1
        if j>i+1:
            ys=[z[4] for z in out[i:j]]
            if y.ad: s=heads_ru.lst([' '.join(adj(a,c,'s','f') for a in z.ad) for z in ys])+' '+noun('форма',c,'p')+(' '+y.tail if y.tail else '')
            else: s=noun('раздел',c,'p')+' '+heads_ru.lst([z.tail for z in ys])
            o.append((s,'p',y.g,False))
        else: o.append(out[i])
        i=j
    return o
QT={'весь':['весь','вся','всё','все','всего','всей','всего','всех','всему','всей','всему','всем','весь','всю','всё','все','всем','всей','всем','всеми','всём','всей','всём','всех'],
 'этот':['этот','эта','это','эти','этого','этой','этого','этих','этому','этой','этому','этим','этот','эту','это','эти','этим','этой','этим','этими','этом','этой','этом','этих'],
 'тот же':['тот же','та же','то же','те же','того же','той же','того же','тех же','тому же','той же','тому же','тем же','тот же','ту же','то же','те же','тем же','той же','тем же','теми же','том же','той же','том же','тех же']}
def qual(q,c,n,g):
    if q=='оба': return ''
    if q in QT: return QT[q][CASES.index(c)*4+(3 if n=='p' else 'mfn'.index(g))]
    return adj(q,c,n,g)
def numphr(num,h,c,al='',ad=None):
    if al=='оба': return ({'f':'обе'}.get(rumorph.gender(h),'оба') if c in 'NA' else {'f':'обеих'}.get(rumorph.gender(h),'обоих'))+' '+noun(h,'G' if c in 'NA' else c,'s' if c in 'NA' else 'p')
    k=num if isinstance(num,int) else {'ekavīsa':21}.get(num,11)
    g=rumorph.gender(h)
    if k==1: return number(1,c,g)+' '+(adj(ad,c,'s',g)+' ' if ad else '')+noun(h,c,'s')
    q=qual(al,c,'p',g)+' ' if al else ''
    if al=='другой': return number(num,c,g)+' '+q+(noun(h,'G','s') if k in(2,3,4) and c in 'NA' else noun(h,'G' if c in 'NA' else c,'p')) if False else number(num,c,g)+' '+adj('другой','G' if c in 'NA' else c,'p',g)+' '+(noun(h,'G','s') if k in(2,3,4) and c in 'NA' else noun(h,'G' if c in 'NA' else c,'p'))
    last=(k%10) if k>20 or k<10 else 0
    nw=number(num,c,g) if isinstance(num,int) else count(num)
    if c in 'NA':
        if k==21: return q+'двадцать один '+noun(h,'N','s')
        if last in(2,3,4) or num in('tettiṃsa','catuttiṃsa','bāttiṃsa','dvattiṃsa','tevīsati','bāvīsa','tevīsa','catuvīsati'): return q+nw+' '+(adj(ad,'N' if g=='f' else 'G','p',g)+' ' if ad else '')+noun(h,'G','s')
        return q+nw+' '+(adj(ad,'G','p',g)+' ' if ad else '')+noun(h,'G','p')
    return q+nw+' '+noun(h,c,'p')
def inloc(w):
    """paṭiccavāre, kusalattike, hetumūlake, ārammaṇe -> в …, при …"""
    w,a,t=pi(w)
    if w in ADV: r=ADV[w]
    elif loc(w) and w!='paccaye': r=loc(w)
    else:
        if not w.endswith(('e','esu')): return None
        y=name(w)
        if not y or y[1] not in('e','esu'): return None
        y=y[0]
        r=('в ряду ' +y.tail) if isinstance(y,Nm) and y.head=='ряд' and y.n=='s' else ('при '+y.r('P') if isinstance(y,Nm) and y.head=='условие' or isinstance(y,Fx) and 'отсутствие' in y.r('N') else ('во ' if y.r('P').startswith('вт') else 'в ')+y.r('P'))
    return ('и ' if a is True else '')+('только ' if t else '')+r
PART={'gaṇit':'посчитан','naṇit':'посчитан','vitthārit':'развёрнут','vibhatt':'разобран','dassit':'показан','kat':'составлен','samuddiṭṭh':'показан','saṃkhitt':'сокращён','likhit':'написан','niṭṭhit':'завершён','saṅkhit':'сокращён'}
def part(w,n,g):
    for k,r in PART.items():
        m=re.fullmatch(k+'(aṃ|o|ā|āni)',w)
        if m:
            e='ы' if n=='p' else {'m':'','f':'а','n':'о'}[g]
            r=r.replace('ён','ен') if e and r.endswith('ён') else r
            return r+e
    return None
ACC={'пара':'пару','тройка':'тройку','группа':'группу','утвердительная форма':'утвердительную форму','отрицательная форма':'отрицательную форму'}
def acc(s):
    for a,b in ACC.items():
        if s==a or s.startswith(a+' '): return b+s[len(a):]
    return s
def clause(c,st):
    """one clause without marks"""
    c=c.strip()
    if c in FIXCL: return FIXCL[c]
    if c in ru7.REM: return ru7.REM[c]
    if c.endswith('yeva') and count(c[:-4]): return 'только '+count(c[:-4])
    if count(c): return count(c)
    ws=c.split(' '); pre=[]
    if 'anumajjantena' in ws and ws.index('anumajjantena')>0:
        i=ws.index('anumajjantena'); r=clause(' '.join(ws[i+1:]),{})
        if i==1 and ws[0]=='evaṃ': return 'так '+r+', проходя по порядку'
        o=[w for w in ws[:i]]; L=[inloc(w) for w in o if inloc(w)]; o=[w for w in o if not inloc(w)]
        return (' '.join(L)+' ' if L else '')+r+', проходя по порядку '+objs(o,'A')[0]
    aft=[]; verb=None; pred=None
    def adv(ws):
        for k in(2,1):
            x=' '.join(ws[:k])
            if len(ws)>=k and x in ADV: return ADV[x],k
        r=inloc(ws[0])
        return (r,1) if r else None
    i=0; rest=[]
    while i<len(ws):
        w=ws[i]; a=adv(ws[i:])
        if a: pre.append((w,a[0])); i+=a[1]; continue
        g=gerund(w)
        if g: verb=g; i+=1; continue
        rest.append(w); i+=1
    p=[x for _,x in pre]; ev=[x for w,x in pre if w in('evaṃ','tathā')]; p=[x for w,x in pre if w not in('evaṃ','tathā')]
    LAST=[x for x in p if x in AFT]; p=[x for x in p if x not in AFT]
    if LAST:
        r=clause(' '.join(w for w in ws if ADV.get(w) not in AFT),st); return r+', '+' '.join(LAST)
    MID=''.join(x+' ' for x in p if x in('подробно','тщательно')); p=[x for x in p if x not in('подробно','тщательно')]
    P=''.join(x+(', ' if x.startswith('и ') and i+1<len(p) and p[i+1].startswith('и ') else ' ') for i,x in enumerate(p))
    so=('так ' if verb else 'так же ') if ev else ''
    if len(rest)==2 and rest[0].endswith('e') and cat(rest[0]) and count(pi(rest[1])[0]) and not verb:
        y=nps([rest[0][:-1]+'aṃ'])[0]; q,a,t=pi(rest[1]); return so+P+'при '+ru7.finish(y.render('P')+CL+' ').strip()+(', ' if ', ' in y.render('P') else ' ')+('только ' if t else '')+count(q)
    if len(rest)==2 and rest[0].endswith('mūlaṃ') and rest[0]!='mūlaṃ' and count(pi(rest[1])[0]) and not verb:
        q,a,t=pi(rest[1]); return so+(P if 'по образцу' not in P else '')+'в ряду '+name(rest[0])[0].tail+(' только ' if t else ' ')+count(q)+(', '+P.strip() if 'по образцу' in P else '')
    sad=None; extra=''
    k=0
    while k<len(rest):
        w=rest[k]; m=SAD.fullmatch(w)
        if m: sad=like(m[1]); rest.pop(k); continue
        if w in('sadisaṃ','sadisā','sadiso') : 
            if k and rest[k-1]=='dassanena': sad='при устраняемом видением истины'; del rest[k-1:k+1]; k-=1; continue
            sad='SAME'; rest.pop(k); continue
        if re.fullmatch('ninnān(ākaraṇ)?(aṃ|ā|o)',w): extra=', без отличий'; rest.pop(k); continue
        if re.fullmatch('(paripuṇṇ|sampuṇṇ)(aṃ|ā|o|āni)',w): extra=' полностью' if not sad else ', полностью'; rest.pop(k); continue
        k+=1
    neg=False
    if rest[-1:] in(['natthi'],['atthi'],['labbhati'],['labbhanti'],['honti'],['hoti']):
        v=rest.pop(); neg=v=='natthi'
        if rest[-1:]==['na']: rest.pop(); neg=True
        if neg: s,n,g=objs(rest,'G'); s=s.replace(', ни ',', '); return P+so+s+' нет'+extra
        s,n,g=objs(rest,'N'); return P+so+'есть '+s+extra
    if rest and rest[0]=='yāva': s,n,g=objs(rest[1:],'G'); r='вплоть до '+s; rest=[]; return P+('следует '+verb+' ' if verb else '')+('так же, как '+re.sub('^раздел ','в разделе ',sad)+', ' if sad else '')+r+extra
    if rest and part(rest[-1],'s','m'): 
        w=rest.pop()
        if not rest: return P+so+part(w,'s','n')
        s,n,g=objs(rest,'N'); return P+so+s+' '+part(w,n,g)+extra
    if verb:
        tail=(' так же, как '+acc(sad)) if sad else ''
        FUL='полностью ' if sad and 'полностью' in extra else ''
        if FUL: extra=''
        if sad: so=''
        if not rest: return P+so+'следует '+FUL+MID+verb+tail+extra
        if verb=='составить' and rest==['mūlaṃ']: pass
        s,n,g=objs(rest,'A')
        if st.get('names'): return s+' '+P+so+'следует '+FUL+MID+verb+tail+extra
        return P+so+'следует '+FUL+MID+verb+' '+s+tail+extra
    if sad:
        if 'полностью' in extra: sad_='полностью '; extra=extra.replace(', полностью','').replace(' полностью','')
        else: sad_=''
        if not rest: return P+sad_+'так же, как '+re.sub('^раздел ','в разделе ',sad)+extra
        s,n,g=objs(rest,'N')
        if st.get('names'): n='p'
        t='такие же' if n=='p' else {'m':'такой же','f':'такая же','n':'такое же'}[g]
        if sad=='SAME': return P+s+' '+({'p':'одинаковы'}.get(n) or {'m':'такой же','f':'такая же','n':'такое же'}[g])
        if len(rest)==1 and sad.startswith(('при ','без ','в ')): return P+s+' '+sad_+'так же, как '+sad+extra
        return P+s+' '+sad_+t+', как '+sad+extra
    if not rest: 
        if not p and not so and not extra: raise Miss('empty '+c)
        return (P+so).strip()+extra if p or so else extra.strip(', ')
    s,n,g=objs(rest,'N'); return (so+P if so.startswith('так же') else P+so)+s+extra
TOK=re.compile(r'…pe…|…|\s*–\s*|[.,;]')
def rem(x):
    """a whole remark, without its brackets"""
    x=x.strip()
    m=re.match(r'(?i)yathā ',x)
    # yathā A, evaṃ B
    out=''; k=0; st={}; parts=[]; 
    for m in TOK.finditer(x): parts.append((x[k:m.start()],m[0])); k=m.end()
    parts.append((x[k:],''))
    i=0
    while i<len(parts):
        t,d=parts[i]; s=t.strip()
        if not s: out+=(' ' if t else '')+D_(d); i+=1; continue
        cap=s[0].isupper(); l=low(s)
        m=re.fullmatch(r'yathā (.+?) ((?:evaṃ|tathā) .+)',l); 
        if m: r=pair(m[1],m[2])
        elif l.startswith('yathā ') and d==',' and i+1<len(parts) and re.match('(evaṃ|tathā)( |$)',parts[i+1][0].strip()):
            r=pair(l[6:],parts[i+1][0].strip()); d=parts[i+1][1]; i+=1
        elif l in FIXCL: r=FIXCL[l]
        elif l.startswith('yathā ') : r='так же, как '+pairA(l[6:])[0]
        elif d in('…pe…','…') and len(l.split())==1 and name(pi(l)[0]):
            w,a,_=pi(l); y=name(w)
            r=(inloc(w) if y[1] in('e','esu') else y[0].r('N')); r=('и ' if y[1] in('e','esu') else '')+r; st['names']=True
        else:
            r=clause(l,st)
            if st.get('names') and not r.startswith('и '): r='и '+r
            st={}
        out+=(' ' if t.startswith(' ') and out else '')+(up(r) if cap else r)+D_(d); i+=1
    out=ru7.finish(re.sub(' +',' ',out).strip())
    return out
def D_(d): return '…' if d=='…pe…' else ' – ' if '–' in d else d
def pairA(a):
    """yathā A: (text, has it a verb)"""
    if a in FIXCL: return FIXCL[a],False
    if ' ' not in a and a.endswith('paccayā') and cond(a): return ('при условии '+C[a[:-7]][0] if a[:-7] in C else 'без условия '+C[a[2:-7]][0]),False
    ws=a.split(' '); w=part(ws[-1],'s','m')
    pre=[]; rest=[]
    for y in ws[:-1] if w else ws:
        z=inloc(y)
        if z: pre.append(z)
        else: rest.append(y)
    P=' '.join(pre)
    if w:
        if not rest: return part(ws[-1],'s','n')+(' '+P if P else ''),True
        adv_=[ADV[y] for y in rest if y in ADV]; rest=[y for y in rest if y not in ADV]
        s,n,g=gens(rest); return (P+' ' if P else '')+(', '.join(adv_)+' ' if adv_ else '')+part(ws[-1],n,g)+' '+s,True
    if not rest: return P,False
    if cond(rest[0]) and len(rest)==1: return 'при '+C[rest[0][:-7]][1] if rest[0][:-7] in C else 'без '+C[rest[0][2:-7]][0],False
    s,n,g=gens(rest); return s+(' '+P if P else ''),False
def gens(ws):
    """kusalattikassa anulomagaṇanā -> подсчёт … тройки о благом"""
    if len(ws)>1 and ws[0].endswith('assa') and name(ws[0]): 
        g0=name(ws[0])[0].r('G'); s,n,g=objs(ws[1:],'N')
        return s+' '+g0,n,g
    return objs(ws,'N')
def pair(a,b):
    A,v=pairA(a); b=re.sub('^(evaṃ|tathā) ?','',b)
    if not v:
        if not b: return 'так же, как '+A
        r=re.sub(' так же$','',clause(b,{}))
        if 'следует' in r: A=acc(A)
        if r=='без отличий': return 'так же, как '+A+', без отличий'
        return r+' так же, как '+A if not r.endswith(', без отличий') else r[:-13]+' так же, как '+A+', без отличий'
    r=clause(b,{}) if b else 'и здесь'
    r=re.sub(' так же$','',r)
    if re.fullmatch('(и здесь )?следует [а-яё]+',r): r=r.replace('и здесь ','')+' и здесь'
    return 'как '+A+', так '+r
def paren(s):
    x=s[1:-1].strip()
    if re.fullmatch(r'\d+\.?',x): return s
    for y in(x,low(x)):
        if y in WHOLE: r=WHOLE[y]; return '('+(up(r) if x[0].isupper() else r)+')'
        if y in ru7.REM: r=ru7.REM[y]; return '('+(up(r) if x[0].isupper() else r)+')'
    vs=re.findall('[\ue000-\ue0ff]',x)
    if vs:
        v=vs[0]; k=x[:x.index(v)].count('.'); y=re.sub(' ?'+v+' ?(?=[.,)]|$)','',x); y=re.sub(' ?'+v,'',y)
        r=paren('('+y+')')[1:-1]; p=r.split('.'); p[k]+=' '+v; return '('+'.'.join(p)+')'
    try: r=rem(x)
    except Miss as e: raise Miss(f'remark «{x}» {e}')
    except (IndexError,KeyError,TypeError,AttributeError) as e: raise Miss(f'remark «{x}» {e!r}')
    return '('+r+')'
W.update({
 'ghaṭan':Nm('сочетание'),'cakk':Nm('круг'),'pañhāghaṭan':Nm('сочетание','вопросов',n='p'),'gaṇan':Nm('подсчёт'),'mātik':Nm('матрица'),'anulomamātik':Nm('матрица',ad=['утвердительный']),'pad':Nm('слово'),'vibhajan':Nm('разбор') if False else Fx(['подробный разбор','подробного разбора','подробному разбору','подробный разбор','подробным разбором','подробном разборе'],'s','m'),
 'vitthār':Fx(['подробное изложение','подробного изложения','подробному изложению','подробное изложение','подробным изложением','подробном изложении']),'gaman':Fx(['ход','хода','ходу','ход','ходом','ходе'],'s','m'),
 'paṭisandh':Nm('перерождение'),'pavattipaṭisandh':Fx(['ход жизни и перерождение','хода жизни и перерождения','ходу жизни и перерождению','ход жизни и перерождение','ходом жизни и перерождением','ходе жизни и перерождении'],'p','m'),'pavatt':Fx(['ход жизни','хода жизни','ходу жизни','ход жизни','ходом жизни','ходе жизни'],'s','m'),
 'nānākaraṇ':Fx(['отличие','отличия','отличию','отличие','отличием','отличии']),'nānatt':Fx(['отличие','отличия','отличию','отличие','отличием','отличии']),'nān':Fx(['отличие','отличия','отличию','отличие','отличием','отличии']),
 'mūlak':Nm('ряд','на этой основе') if False else Fx(['исходный ряд','исходного ряда','исходному ряду','исходный ряд','исходным рядом','исходном ряду'],'s','m'),'mūl':Nm('начало','вопроса'),'paccay':Nm('условие'),'vār':Nm('раздел'),
 'mātikāpad':Nm('слово','матрицы'),'anulomapad':Nm('слово','утвердительной формы')})
