"""Russian pi-7: headings, put together from the locked termbase. head(text) -> Russian or None"""
import re
from ru7 import N,TB,C,cat,cond,P,FEEL,Miss,dbl
INS={'hetu':'корнем','ārammaṇa':'объектом','adhipati':'преобладанием','anantara':'непосредственным предшествованием','samanantara':'непосредственной смежностью','sahajāta':'совозникновением','aññamañña':'взаимностью','nissaya':'опорой','upanissaya':'сильной опорой','purejāta':'предшествующим возникновением','pacchājāta':'последующим возникновением','āsevana':'повторением','kamma':'действием','vipāka':'результатом','āhāra':'питанием','indriya':'способностью','jhāna':'медитативным погружением','magga':'путём','sampayutta':'связанностью','vippayutta':'несвязанностью','atthi':'наличием','natthi':'отсутствием','vigata':'исчезновением','avigata':'неисчезновением'}
def so(x): return ('со ' if re.match('вза|вре|спос|св[яю]|сме|всем',x) else 'с ')+x
def up(s):
    if re.match(r'[(*«]*[А-ЯЁ]',s): return s
    m=re.search('[а-яё]',s); return s if not m else s[:m.start()]+s[m.start()].upper()+s[m.end():]
def lst(xs): return xs[0] if len(xs)==1 else ', '.join(xs[:-1])+' и '+xs[-1]
CS=sorted(C,key=len,reverse=True)
def conds(s):
    """'hetu-ārammaṇa', 'natthivigatāvigata' -> [(condition, negated)] or None"""
    out=[]
    for y in s.split('-'):
        while y:
            for p in('','na','no'):
                c=next((c for c in CS if y.startswith(p+c) or y.startswith(p+c[:-1]) and c[-1]=='a' and y[len(p+c)-1:len(p+c)]=='ā' and len(y)>len(p+c)),None)
                if c and not(p=='na' and y.startswith('natthi')): break
            else: return None
            if not c: return None
            out.append((c,bool(p))); k=len(p+c); y=y[k:] if y[k-1]!='ā' or c[-1]!='a' else ('ā' if ('ā'+y[k:]).startswith(('āhāra','āsevana','ārammaṇa')) else 'a')+y[k:]
    return out
def commas(r):
    r=re.sub(r'(?<!,) (но|ни (?=развитием|завершившим|к убыванию|к завершившим|приятным)|порождённ\S+ им и|устраняем\S+ (?=видением|развитием)|только с)',r', \1',r)
    return re.sub('^, |(?<=о), |(?<=об), ',lambda m:' ' if m.start() else '',r)
T={}
for l in '''gaṇanā hetumūlakā = подсчёт на основе корня
dumūlakādi = ряд на основе двух условий и следующие
hetumūlakaṃ = ряд на основе корня
nahetumūlakaṃ = ряд на основе отсутствия условия корня
ārammaṇamūlakādi = ряд на основе объекта и следующие
ekamūlakaṃ = ряд на основе одного условия
tikādi = тройки и следующие
chakkādi = шестёрки и следующие
dukaṃ = пары
naadhipatyādi = без преобладания и следующие
paccayānulomādi = утвердительная форма условий и следующие
paccayavārādi = раздел об обусловленности и следующие разделы
vārasattakaṃ = семь разделов
paṭiccavāro = раздел о зависимости
sahajātavāro = раздел о совозникновении
nissaya-saṃsaṭṭha-sampayuttavāro = разделы об опоре, о соединённости и о связанности
nissaya-saṃsaṭṭhavāro = разделы об опоре и о соединённости
sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro = разделы о совозникновении, об обусловленности, об опоре, о соединённости и о связанности
nahetupadapaccayacatukkaṃ = четвёрка условий для слова «не являющийся корнем»
mahaggatādipadāni = слово «возвышенный» и следующие
tatiyapadaṃ = третье слово
sahajātādisabhāgaṃ = совместимое с условием совозникновения и следующими
sabhāgaṃ = совместимое
hetusāmaññaghaṭanā = общие сочетания с корнем
sahajātasāmaññaghaṭanā = общие сочетания с совозникновением
sahajāta-sāmaññaghaṭanā = общие сочетания с совозникновением
maggasāmaññaghaṭanā = общие сочетания с путём
jhānasāmaññaghaṭanā = общие сочетания с медитативным погружением
sahajātachandādhipatighaṭanā = сочетания с совозникшим преобладанием желания
sahajāta-chandādhipatighaṭanā = сочетания с совозникшим преобладанием желания
ghaṭanā = сочетания
sāsevanaṃ = с повторением
savipākaṃ = с результатом
saupanissayaṃ = с сильной опорой
sakammaṃ = с действием
sāhāraṃ = с питанием
saindriyaṃ = со способностью
paṭhamo bhāgo = первая часть
dutiyo bhāgo = вторая часть
tatiyo bhāgo = третья часть
catuttho bhāgo = четвёртая часть
pañcamo bhāgo = пятая часть
paccanīyaṃ = отрицательная форма
anulomaṃ = утвердительная форма
paccanīyānulomaṃ = отрицательно-утвердительная форма
anulomapaccanīyaṃ = утвердительно-отрицательная форма
paccayuddeso = перечень условий
pucchāvāro = раздел вопросов
sahetādhipati-indriyaghaṭanā = сочетания с корнем, преобладанием и способностью
sahetādhipati-maggaghaṭanā = сочетания с корнем, преобладанием и путём
sahetu-adhipati-maggaghaṭanā = сочетания с корнем, преобладанием и путём'''.split('\n'):
    a,b=l.split(' = '); T[N(a)]=N(b)
FORM={'dhammānulome':'утвердительной','dhammapaccanīye':'отрицательной','dhammānulomapaccanīye':'утвердительно-отрицательной','dhammapaccanīyānulome':'отрицательно-утвердительной'}
PAT={'tikapaṭṭhānaṃ':'троек','dukapaṭṭhānaṃ':'пар','dukatikapaṭṭhānaṃ':'пар с тройками','tikadukapaṭṭhānaṃ':'троек с парами','tikatikapaṭṭhānaṃ':'троек с тройками','dukadukapaṭṭhānaṃ':'пар с парами'}
# groups: (nominative, instrumental)
FIXED={'cūḷantaraduk':('малые промежуточные пары','малыми промежуточными парами'),'mahantaraduk':('большие промежуточные пары','большими промежуточными парами'),'piṭṭhiduk':('заключительные пары','заключительными парами'),
 'oghayogagocchak':('группа потоков и группа ярм','группой потоков и группой ярм'),'chagocchak':('шесть групп','шестью группами'),'chagocchakaduk':('пары шести групп','парами шести групп'),'dvigocchak':('две группы','двумя группами'),
 'atītattikadvay':('две тройки о прошлом','двумя тройками о прошлом'),'ajjhattattikadvay':('две тройки о внутреннем','двумя тройками о внутреннем'),'parittattikadvay':('две тройки об ограниченном','двумя тройками об ограниченном')}
MORE={'citta':'пара об уме','dassanenapahātabba':'пара об устраняемом видением истины','bhāvanāyapahātabba':'пара об устраняемом развитием ума','dassana':'пара об устраняемом видением истины','nīvaraṇasampayutta':'пара о связанном с помехами','parāmāsa':'пара об искажениях','saṃkilesasaṃkilesika':'пара об омрачениях и подверженном омрачению','ogha':'пара о потоках','hetu':'пара о корнях','ajjhatta':'пара о внутреннем','sahetuka':'пара об имеющем корни'}
MORET={'sanidassanasappaṭigha':'тройка о видимом и способном к соударению','dassanahetuka':'тройка об имеющем корни, устраняемые видением истины','micchatta':'тройка о предопределённо ведущем к ложному','uppanna':'тройка о возникшем'}
MOREG={'parāmāsa':'группа искажений'}
def tb(k): return commas(TB[k][-1]) if k in TB else None
def ins(r):
    r=r.replace('и следующие группы','и следующими группами').replace('и следующие','и следующими')
    return re.sub('^тройка','тройкой',re.sub('^пара','парой',re.sub('^группа','группой',r)))
def name(x,k):
    """x: hetu, kusala; k: duk, tik, gocchak"""
    if k=='duk': r=MORE.get(x) or tb(x+'dukaṃ') or tb(x+'duka')
    elif k=='tik': r=MORET.get(x) or tb(x+'ttikaṃ') or tb(x+'ttika')
    else: r=MOREG.get(x) or tb(x+'gocchakaṃ')
    if r and re.match('пара |тройка |группа ',r): return r
def group(s):
    """one group name: kusalattikaṃ, hetuduka, vedanādittikāni, saññojanādichagocchakāni -> (nominative, instrumental)"""
    m=re.fullmatch(r'(.+?)(?:aṃ|āni|ādi|a|ā|assa)',s)
    if not m: return None
    b=m[1]; ad=s.endswith('kādi')
    if b in FIXED: r=FIXED[b]; return (r[0]+' и следующие',r[1]+' и следующими') if ad else r
    m=re.fullmatch(r'(.+?)t?(duk|tik|gocchak)',b)
    if m:
        r=name(m[1],m[2])
        if r: return (r+(' и следующие' if ad else ''),ins(r)+(' и следующими' if ad else ''))
    m=re.fullmatch(r'(.+?)()ādi(cha)?t?(duk|tik|gocchak)',b) or re.fullmatch(r'(.+?)()ādi(cha)?t?(duk|tik|gocchak)',b)
    if m:
        x=m[1]
        for y in([x[:-1]+'u'] if x.endswith('tv') else [])+[x+'a',x,x+'ā',x+'i',x+'ī']+(['hetu'] if x=='het' else []):
            r=name(y,m[4])
            if r:
                if m[3]: g=r.replace('группа ','группы '); return ('шесть групп начиная с '+g,'шестью группами начиная с '+g)
                return r+' и следующие',ins(r)+' и следующими'
def pada(x):
    if x=='kusalākusalābyākata': return 'благой, неблагой и этически неопределённый'
    for a,b in FEEL.items():
        if x in(a+'vedanāyasampayutta','adukkhamasukhavedanāyasampayutta' if a=='adukkhamasukhāya' else ''): return b
    if x=='vipāka': return P['vipāk']
    if x=='vipākadhamma': return P['vipākadhammadhamm']
    if x=='nevavipākanavipākadhamma': return P['nevavipākanavipākadhammadhamm']
    if x+'padaṃ' in TB:
        m=re.search('«(.+)»',TB[x+'padaṃ'][0])
        if m: return commas(m[1])
    if x=='hetu': return 'являющийся корнем'
    if x=='maggādhipati': return P['maggādhipat']
    if x=='bahiddhā': return P['bahiddh']
    r=cat(x[:-1]+'o' if x[-1]=='a' else x)
    return r and r.rstrip('\x01')
def head1(x,star):
    x=x[:1].lower()+x[1:]
    if x.endswith('.'): r=head1(x[:-1],star); return r and r+'.'
    if x in T: return T[x]
    m=re.fullmatch(r'\((.+)\)',x)
    if m: r=head1(m[1],star); return r and '('+up(r)+')'
    m=re.fullmatch(r'(.+) \((.+)\)',x)
    if m: a=head1(m[1],star); b=m[2] if m[2].isdigit() else T.get(m[2]); return a and b and f'{a} ({b})'
    m=re.fullmatch(r'(.+?) – ?(.+)',x)
    if m: a,b=head1(m[1],star),head1(m[2],star); return a and b and f'{a} – {b}'
    m=re.fullmatch(r'(dhamm\w+) (\w+)',x)
    if m and m[1] in FORM and m[2] in PAT: return f'отношения обусловленности {PAT[m[2]]} в {FORM[m[1]]} форме явлений'
    if x in FORM: return f'в {FORM[x]} форме явлений'
    m=re.fullmatch(r'(.+?)-?(ādi|iādi)?paccay(o|ā|ādi)',x)
    if m:
        c=conds(m[1]) or conds(m[1]+'a')
        if not c and m[2]: c=conds(m[1]+'i') or conds(m[1]+'ā')
        if not c: return None
        no=c[0][1]
        if any(k[1]!=no for k in c): return None
        r=('без условия ' if len(c)==1 else 'без условий ') if no else 'условие ' if len(c)==1 else 'условия '
        return r+lst([C[k[0]][0] for k in c])+(' и следующие' if m[2] or m[3]=='ādi' else '')
    m=re.fullmatch(r'(.+)sabhāgaṃ',x)
    if m and conds(m[1]): return 'совместимое с условием '+C[conds(m[1])[0][0]][0]
    m=re.fullmatch(r'(.+)ghaṭanā',x)
    if m:
        if x in TB and TB[x][0].startswith(('соч','сме','общ','раз')): return TB[x][0]
        ps=[]
        for y in m[1].split('-'):
            for z in(y,'h'*0+re.sub('^sa(?!ha|ma|mp)','',y),re.sub('^sā','ā',y),re.sub('^sā','a',y),re.sub('^sa','',y)):
                c=conds(z)
                if c: ps+=[INS[k[0]] for k in c]; break
            else: return None
        return 'сочетания '+so(lst(ps))
    m=re.fullmatch(r'(.+?)(i?ādi)?(duk|tik)(aṃ|āni|ādi)',x)
    if m and (star or not group(x)):
        c=conds(m[1]) if not m[2] else next((conds(m[1]+z) for z in('a','i','','u') if conds(m[1]+z)),None)
        if c and all(k[1]==c[0][1] for k in c):
            w={'duk':'пары ','tik':'тройки '}[m[3]]
            r=w+('без '+lst([C[k[0]][0] for k in c]) if c[0][1] else so(lst([INS[k[0]] for k in c])))
            return r+(' и следующие' if m[2] or m[4]=='ādi' else '')
    m=re.fullmatch(r'(.+)padaṃ',x)
    if m: r=pada(m[1]); return r and f'слово «{r}»'
    ps=x.split('-'); r=[group(p) for p in ps]
    if all(r) and len(r)==1: return r[0][0]
    if all(r) and len(r)==2: return r[0][0]+(',' if re.search(', устраняемые [^,]+$',r[0][0]) else '')+' с '+r[1][1]
    if x in TB: return commas(TB[x][0])
def head(x):
    m=re.fullmatch(r'(\*?)((?:\(?\d[\d., ()-]*)?)(.+?)(\*?)',x)
    r=head1(m[3],bool(m[1]))
    return r and m[1]+m[2]+up(r)+m[4]
if __name__=='__main__':
    import glob,sys; seen={}
    for f in sorted(glob.glob('AI_translation/pali/pi-7_split_chapters/*.md')):
        for l in N(open(f,encoding='utf-8-sig').read()).replace('\r','').split('\n'):
            m=re.match(r'#+ (.+?) \^[\w-]+\s*$',l)
            if m:
                k=re.sub(r'^(\*?)\(?[\d., -]+\)?\.? ?',r'\1',m[1])
                if k not in seen: seen[k]=head(m[1])
    for k,v in seen.items(): print(('NO  ' if not v else '')+k,'=',v)
