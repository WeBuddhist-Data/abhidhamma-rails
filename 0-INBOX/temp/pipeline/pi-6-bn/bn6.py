"""Bengali formula engine for pi-6 (Yamaka). Words come from the locked termbase; sentence frames are the ones the user
approved on 2026-12-24 (short-forms.md B1..B8). A sentence that no frame matches raises Miss: nothing is guessed."""
import re,sys,pathlib,unicodedata
sys.dont_write_bytecode=True
HERE=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(HERE/'work'))
N=lambda s:unicodedata.normalize('NFC',s)
class Miss(Exception): pass
def _tb():
    d={}
    for l in N(open('AI_translation/bengali/pi-6-pali-bengali-termbase-plain.md',encoding='utf-8-sig').read()).replace('\r','').split('\n'):
        m=re.match(r'^([^:{]+): \{(.+)\}\s*$',l)
        if m: d[m[1].strip()]=[(p.rpartition(': ')[0],p.rpartition(': ')[2]) for p in m[2].split('; ')]
    return d
TB=_tb()
DIG=str.maketrans('0123456789','০১২৩৪৫৬৭৮৯')
LAB={'ka':'ক','kha':'খ','ga':'গ','gha':'ঘ','ṅa':'ঙ','ca':'চ'}
VAR='\ue000'                                   # variant brackets travel as one private-use character per bracket
isv=lambda c:'\ue000'<=c<='\ue0ff'
def cut(w):                                    # word, attached variants
    return ''.join(c for c in w if not isv(c)),''.join(c for c in w if isv(c))
def t(key):
    k,v=cut(key); r=TB.get(k)
    if not r: raise Miss(f'word «{k}»')
    return r[0][1]+v
# ------------------------------------------------------------------ Bengali endings
VOW='ািীুূৃেৈোৌ'
def gen(w):
    b,v=cut(w)
    if b.endswith('ৎ'): b=b[:-1]+'তের'
    elif b[-1] in VOW: b+='র'
    elif b[-1] in 'ইঈউঊএঐওঔ': b+='-এর'
    else: b+='ের'
    return b+v
def gpl(w):
    b,v=cut(w); return b+'দের'+v
def also(w):
    b,v=cut(w); return b+'ও'+v
def join(xs,last=' ও '):
    return xs[0] if len(xs)==1 else ', '.join(xs[:-1])+last+xs[-1]
# ------------------------------------------------------------------ verbs: (present, past, future) x (positive, negative)
V={'uppajj':('উৎপন্ন হয়','উৎপন্ন হয় না','উৎপন্ন হয়েছিল','উৎপন্ন হয়নি','উৎপন্ন হবে','উৎপন্ন হবে না'),
 'nirujjh':('নিরুদ্ধ হয়','নিরুদ্ধ হয় না','নিরুদ্ধ হয়েছিল','নিরুদ্ধ হয়নি','নিরুদ্ধ হবে','নিরুদ্ধ হবে না'),
 'anus':('সুপ্ত থাকে','সুপ্ত থাকে না','সুপ্ত ছিল','সুপ্ত ছিল না','সুপ্ত থাকবে','সুপ্ত থাকবে না'),
 'parijān':('পূর্ণরূপে জানে','পূর্ণরূপে জানে না','পূর্ণরূপে জেনেছিল','পূর্ণরূপে জানেনি','পূর্ণরূপে জানবে','পূর্ণরূপে জানবে না'),
 'pajah':('পরিত্যাগ করে','পরিত্যাগ করে না','পরিত্যাগ করেছিল','পরিত্যাগ করেনি','পরিত্যাগ করবে','পরিত্যাগ করবে না'),
 'bhāv':('ভাবনা করে','ভাবনা করে না','ভাবনা করেছিল','ভাবনা করেনি','ভাবনা করবে','ভাবনা করবে না'),
 'sacchikar':('সাক্ষাৎ করে','সাক্ষাৎ করে না','সাক্ষাৎ করেছিল','সাক্ষাৎ করেনি','সাক্ষাৎ করবে','সাক্ষাৎ করবে না')}
V={k:tuple(N(x) for x in v) for k,v in V.items()}
ST=[('nuppajj','uppajj',1),('uppajj','uppajj',0),('nirujjh','nirujjh',0),('nānus','anus',1),('anus','anus',0),('parijān','parijān',0),
    ('nappajjah','pajah',1),('nappajah','pajah',1),('pajah','pajah',0),('bhāv','bhāv',0),('sacchikar','sacchikar',0)]
END=[(r'(?:iss|ess)(?:ati|anti)',2),(r'(?:ittha|iṃsu)',1),(r'(?:ati|anti|eti|enti|āti|oti|onti)',0)]
PRED={'uppannaṃ':('উৎপন্ন','উৎপন্ন নয়'),'niruddhaṃ':('নিরুদ্ধ','নিরুদ্ধ নয়'),
 'uppajjamānaṃ':('উৎপন্ন হচ্ছে','উৎপন্ন হচ্ছে না'),'nirujjhamānaṃ':('নিরুদ্ধ হচ্ছে','নিরুদ্ধ হচ্ছে না'),
 'pahīno':('প্রহীন','প্রহীন নয়'),'pahīnā':('প্রহীন','প্রহীন নয়'),
 'sānusayo':('অনুশয়যুক্ত','অনুশয়যুক্ত নয়'),'sānusayā':('অনুশয়যুক্ত','অনুশয়যুক্ত নয়'),
 'niranusayo':('অনুশয়মুক্ত','অনুশয়মুক্ত নয়'),'niranusayā':('অনুশয়মুক্ত','অনুশয়মুক্ত নয়')}
PRED={k:tuple(N(x) for x in v) for k,v in PRED.items()}
def verb(w):
    """Pāli verb or verbal adjective -> (positive, negative, polarity) or None"""
    b,v=cut(w)
    if b in('appahīno','appahīnā'): p=PRED['pahīno']; return p[0]+v,p[1]+v,1
    if b in PRED: return PRED[b][0]+v,PRED[b][1]+v,0
    for s,k,neg in ST:
        if b.startswith(s):
            for e,i in END:
                if re.fullmatch(e,b[len(s):]): return V[k][2*i]+v,V[k][2*i+1]+v,neg
    return None
def deti(s):
    """strip the quotative ti of a question's last word"""
    w=s.split(' '); x,v=cut(w[-1]); c=[]
    if x.endswith('nti'): c.append(x[:-3]+'ṃ')
    if x.endswith('ti'):
        y=x[:-2]
        if y.endswith('ī'): c+= [y[:-1]+'i',y]
        elif y.endswith('ā'): c+=[y[:-1]+'a',y]
        elif y.endswith('ū'): c+=[y[:-1]+'u',y]
        else: c.append(y)
    for y in c:
        if verb(y) or y in TB or y in NOUN: w[-1]=y+v; return ' '.join(w)
    return s
# ------------------------------------------------------------------ nouns
NOUN={'itthī':'স্ত্রীলোক','puriso':'পুরুষ','cakkhuṃ':'চক্ষু','kusalahetū':'কুশল-হেতু','nāmahetū':'নাম-হেতু'}
NOUN={k:N(v) for k,v in NOUN.items()}
NOTNOUN={'na','ca','vā','pana','no','ceva','so','te','tassa','tesaṃ','tāsaṃ','tattha','ettha','tato','avasese','avasesā','avaseso','avasesaṃ','puggalā','puggalo','sveva','teva','anāgāmī','arahā','puthujjano','aṭṭhamako','sabbattha','puthujjanassa','anāgāmissa','arahato','puggalassa','puggalānaṃ','itaresaṃ','sabbesaṃ','kati','satteva'}
def noun(w):
    b,v=cut(w)
    if b in NOTNOUN: raise Miss(f'noun «{b}»')
    if b in NOUN: return NOUN[b]+v
    if b in TB: return TB[b][0][1]+v
    for a,z in(('ñca','ṃ'),('ñceva','ṃ')):
        if b.endswith(a) and b[:-len(a)]+z in TB: return TB[b[:-len(a)]+z][0][1]+v
    raise Miss(f'noun «{b}»')
D9=re.compile(r'(akusalā|kusalā|abyākatā)( ca)? dhammā')
NOUN.update({'kusalaṃ_dhammaṃ':N('কুশল ধর্ম'),'akusalaṃ_dhammaṃ':N('অকুশল ধর্ম')})
NOUN.update({'kusalā_dhammā':N('কুশল ধর্ম'),'akusalā_dhammā':N('অকুশল ধর্ম'),'abyākatā_dhammā':N('অব্যাকৃত ধর্ম')})
ISN=re.compile(r'(khandh|āyatan|sacca|indriy|saṅkhār|ānusay|dhātu)')
# ------------------------------------------------------------------ predicate: NOUNS (ca) V [NOUNS (ca) V ...]
def segs(s):
    out=[]; cur=[]; ca=False; neg=0
    for w in s.split(' '):
        b,_=cut(w)
        if b in('ca','ceva'): ca=True; continue
        if b=='na': neg^=1; continue
        v=verb(w)
        if v: out.append((cur,v,neg^v[2],ca)); cur=[]; ca=False; neg=0; continue
        if b.endswith('ñca'): ca=True
        cur.append(w)
    if cur or not out: raise Miss(f'predicate «{s}»')
    return out
def nlist(ws,last_also=False):
    s=' '.join(ws)
    if '…' in s:
        ps=re.split(r'( ?…pe… ?| ?… ?)',s); r=''
        for k,p in enumerate(ps):
            if k%2: r+=p.replace('…pe…','…পে…')
            elif p: r+=nlist(p.split(' '))
        return also(r) if last_also else r
    if cut(ws[-1])[0]=='tadekaṭṭhaṃ' and len(ws)>1: return t(ws[-1])+' '+nlist(ws[:-1],last_also)
    for w in ws:                                   # never read a person, place or time word as the thing that arises
        b=cut(w)[0]
        if b in PART or b in GEND or b in ADJ or b in BEING or b in LOC or b in ABL or MOM.search(b) or re.search(r'(cittassa|naṃ|tesaṃ|tāsaṃ|tassa|puggalānaṃ|samaṅg[iī]|puggal[āo]|vedanā(?:ya|su)|dhātuyā)$',b) and not re.search(r'(āyatanaṃ|ṭhānaṃ|viññāṇaṃ)$',b): raise Miss(f'not a subject «{b}» in «{s}»')
    if any(verb(w) for w in ws): raise Miss(f'verb as a noun in «{s}»')
    xs=[noun(w) for w in ws if w!='ca']
    if last_also: xs[-1]=also(xs[-1])
    return join(xs)
def pred(s,flip=False):
    """Bengali of a predicate; flip = inside «no ca» (B2/B3: the negation is resolved)"""
    S=segs(s); many=len(S)>1; out=[]
    for ws,v,neg,ca in S:
        if flip: neg^=1
        out.append(((nlist(ws,many)+' ') if ws else '')+(v[1] if neg else v[0]))
    return ', '.join(out)
# ------------------------------------------------------------------ persons and places
ADJ={'sacakkhukānaṃ','acakkhukānaṃ','sasotakānaṃ','asotakānaṃ','saghānakānaṃ','aghānakānaṃ','sacittakānaṃ','acittakānaṃ','sahetukānaṃ','ahetukānaṃ',
 'ñāṇasampayuttānaṃ','ñāṇavippayuttānaṃ','sarūpakānaṃ','arūpakānaṃ','abhisametāvīnaṃ','anabhisametāvīnaṃ','pacchimabhavikānaṃ'}
NOTYET='anabhisametāvīnaṃ'
GEND={'itthīnaṃ':'স্ত্রীলোক','purisānaṃ':'পুরুষ'}
PART={'upapajjantānaṃ':'জন্মগ্রহণ করছে','upapajjantīnaṃ':'জন্মগ্রহণ করছে','cavantānaṃ':'চ্যুত হচ্ছে','cavantīnaṃ':'চ্যুত হচ্ছে','parinibbantānaṃ':'পরিনির্বাণ লাভ করছে'}
BEING={w for w in TB if re.fullmatch(r'(asaññasattānaṃ|arūpānaṃ|(?:catu|pañca)vokārānaṃ|(?:kām|rūp|arūp)āvacarānaṃ|suddhāvāsānaṃ|nirodhasamāpannānaṃ|arahantānaṃ|āpāyikānaṃ|\w+samaṅgīnaṃ)',w)}
LOC={w:TB[w][0][1] for w in TB if re.fullmatch(r'(kām|rūp|arūp)āvacar(aṃ|e)|(catu|pañca)vokār(aṃ|e)|arūp(aṃ|e)|suddhāvās(aṃ|e)|asaññasatt(aṃ|e)|pavatte',w)}
# «kāmāvacarā cavantānaṃ» …: ablative, "from the … plane" (these forms occur only before cavant-; the termbase rows name the beings)
ABL={'kāmāvacarā':'কামাবচর থেকে','rūpāvacarā':'রূপাবচর থেকে','arūpāvacarā':'অরূপাবচর থেকে','pañcavokārā':'পঞ্চবোকার-ভব থেকে','catuvokārā':'চতুর্বোকার-ভব থেকে',
 'arūpā':'অরূপ থেকে','asaññasattā':'অসংজ্ঞসত্ত্ব-লোক থেকে'}
for k,v in {'paṭhamajjhāne':'প্রথম ধ্যানে','dutiyajjhāne':'দ্বিতীয় ধ্যানে','tatiyajjhāne':'তৃতীয় ধ্যানে','catutthajjhāne':'চতুর্থ ধ্যানে','apāye':'অপায়ে',
 'avitakkaavicārabhūmiyaṃ':'অবিতর্ক-অবিচার ভূমিতে','savitakkasavicārabhūmiyaṃ':'সবিতর্ক-সবিচার ভূমিতে'}.items(): LOC[k]=N(v)
JH=re.compile(r'(?:(?:paṭham|dutiy|tatiy|catutth)ajjhānaṃ )+samāpannānaṃ')
def jh(m):                                     # «dutiyajjhānaṃ tatiyajjhānaṃ samāpannānaṃ» travels as one word
    w=m[0].split(' ')[:-1]; k='JH_'+'_'.join(w); BEING.add(k)
    TB[k]=[('',N(join([TB[x][0][1].replace(N(' ধ্যান'),'') for x in w])+' ধ্যান-সমাপন্ন'))]; return k
def locs(xs):
    """place words, «avasese catuvokāre pañcavokāre» -> locative phrase or None"""
    a=''
    if xs and xs[0]=='avasese': a=N('অবশিষ্ট '); xs=xs[1:]
    return a+join([LOC[p] for p in xs]) if xs and all(p in LOC for p in xs) else None
ADV={'somanassena','upekkhāya'}
for d in(GEND,PART,ABL): 
    for k in d: d[k]=N(d[k])
def places(xs):
    if all(x.endswith(' থেকে') for x in xs) and len(xs)>1: return join([x[:-len(' থেকে')] for x in xs],' বা ')+' থেকে'
    return join(xs,' বা ') if len(xs)>1 else xs[0]
MOM=re.compile(r'(uppādakkhaṇe|bhaṅgakkhaṇe|vattamāne)$')
MIND=re.compile(r'aggaphalassa$|\w*cittassa$|dutiye$|akusale$|citte$|(?:agga)?maggassa$|phalassa$|(?:a?kusal|taṇhāy|vitakkavicār|assāsapassās)\w*$')
QL={'somanassa':'সৌমনস্য','upekkhā':'উপেক্ষা','saddhā':'শ্রদ্ধা','ñāṇa':'জ্ঞান','kusala':'কুশল','akusala':'অকুশল','taṇhā':'তৃষ্ণা','magga':'মার্গ'}
OBL={'kusalānaṃ':'কুশল ধর্ম','akusalānaṃ':'অকুশল ধর্ম','kusalākusalānaṃ':'কুশল ও অকুশল ধর্ম','taṇhāya':'তৃষ্ণা','dutiye':'দ্বিতীয়','akusale':'অকুশল','citte':'চিত্ত','aggaphalassa':'সর্বোচ্চ ফল','avitakkaavicāracittassa':'অবিতর্ক-অবিচার চিত্ত',
 'vitakkavicārehi':'বিতর্ক ও বিচার','assāsapassāsehi':'শ্বাস-প্রশ্বাস'}
def mind_(w):
    b,v=cut(w)
    if b in OBL: return N(OBL[b])+v
    if b in TB: return t(w)
    m=re.fullmatch(r'((?:(?:somanassa|upekkhā|saddhā|ñāṇa|akusala|kusala|taṇhā|magga)(?:sam|vip)payutta)+)(pacchima)?cittassa',b)
    if not m: raise Miss('mind «'+b+'»')
    xs=[QL[a]+('-সম্প্রযুক্ত' if p=='sam' else '-বিপ্রযুক্ত') for a,p in re.findall(r'(somanassa|upekkhā|saddhā|ñāṇa|akusala|kusala|taṇhā|magga)(sam|vip)payutta',m[1])]
    q=[N(x).rsplit('-',1) for x in xs]
    if len(q)==2 and all(len(y)==2 and y[1] in (N('সম্প্রযুক্ত'),N('বিপ্রযুক্ত')) for y in q) and (q[0][1],q[1][1])!=(N('বিপ্রযুক্ত'),)*2: return N((f'{q[0][0]} ও {q[1][0]} উভয়ের সঙ্গে সম্প্রযুক্ত' if q[0][1]==q[1][1] else f'{q[0][0]}-{q[0][1]} কিন্তু {q[1][0]}-{q[1][1]}')+(' অন্তিম চিত্ত' if m[2] else ' চিত্ত'))+v
    if len(xs)>1 and all(x.endswith('-বিপ্রযুক্ত') for x in xs): return N(' ও '.join(x[:-len('-বিপ্রযুক্ত')] for x in xs)+' উভয় থেকে বিপ্রযুক্ত'+(' অন্তিম চিত্ত' if m[2] else ' চিত্ত'))+v
    return N(' ও '.join(xs)+(' অন্তিম চিত্ত' if m[2] else ' চিত্ত'))+v
ANT=r'yassa cittassa anantarā (?:aggamaggaṃ paṭilabhissanti|(?:\w+ )?\w*pacchimacittaṃ uppajjissati)'
def rel_group(s):
    """ye … parinibbāyissanti / paṭilabhissanti (relative clause) -> «যারা …»"""
    m=re.fullmatch(r'(ye|yā)(?: ca)?((?: (?:itthiyo|purisā|puthujjanā|sacakkhukā|saghānakā))*)( eteneva bhāvena katici bhave dassetvā)?((?: \w+)*? upapajjitvā)? parinibbāyissanti',s)
    if m:
        who=[w for w in m[2].split()]
        head=N({'itthiyo':'যেসব স্ত্রীলোক','purisā':'যেসব পুরুষ','sacakkhukā':'চক্ষুযুক্ত যারা','saghānakā':'নাসিকাযুক্ত যারা'}[who[0]]) if who else 'যারা'
        r=head+(N(' এই একই লিঙ্গে কয়েকটি ভব কাটিয়ে') if m[3] else '')
        if m[4]:
            ps=m[4].split()[:-1]; ad=[t(p) for p in ps if p not in LOC]; lo=[LOC[p] for p in ps if p in LOC]; r+=' '+' '.join(ad+([places(lo)] if lo else []))+N(' জন্মগ্রহণ করে')
        return r+N(' পরিনির্বাণ লাভ করবে')
    if s=='ye caññe maggaṃ paṭilabhissanti': return N('অন্য যারা মার্গ লাভ করবে')
    m=re.fullmatch(r'ye(?: ca)?( puthujjanā)? maggaṃ( na)? paṭilabhissanti',s)
    if m: return N(('যেসব পৃথগ্জন' if m[1] else 'যারা')+' মার্গ লাভ করবে'+(' না' if m[2] else ''))
    raise Miss(f'relative «{s}»')
TAN=r'taṇhāya (?:uppād|bhaṅg)akkhaṇe(?: taṇhāvippayuttacitte vattamāne)?'
LIFE=r'(?:cavantānaṃ|upapajjantānaṃ) pavatte cittassa (?:uppād|bhaṅg)akkhaṇe(?: arūpe maggassa ca phalassa ca (?:uppād|bhaṅg)akkhaṇe)?'
def life(s):
    m=re.fullmatch(r'(\w+) pavatte cittassa (\w+)(?: arūpe (?:(\w+) ca phalassa ca|(aggaphalassa)) (\w+))?',s)
    a=[PART[m[1]],LOC['pavatte']+' '+gen(t('citte') if 'citte' in TB else N('চিত্ত'))+' '+t(m[2])+N(' আছে')]
    if m[5]: a.append(LOC['arūpe']+' '+(gen(mind_(m[3]))+N(' ও ফলের') if m[3] else gen(mind_(m[4])))+' '+t(m[5])+N(' আছে'))
    return ', '.join(a[:-1])+N(' বা ')+a[-1]
def moment(s):
    m=re.fullmatch(r'taṇhāya (uppādakkhaṇe|bhaṅgakkhaṇe)( taṇhāvippayuttacitte vattamāne)?',s)
    if not m: raise Miss('moment «'+s+'»')
    return N('তৃষ্ণার ')+t(m[1])+(N(' বা তৃষ্ণা-বিপ্রযুক্ত চিত্ত ')+t('vattamāne') if m[2] else '')
def group(ws):
    """one group of persons (genitive plural words) -> genitive phrase"""
    s=' '.join(ws)
    m=re.fullmatch(r'(y[eā] .+? (?:parinibbāyissanti|paṭilabhissanti)) (?:tesaṃ|tāsaṃ) ('+LIFE+'|cavantānaṃ|upapajjantānaṃ|parinibbantānaṃ|cavantīnaṃ|upapajjantīnaṃ|taṇhāya .+)',s)
    if m:
        do=PART[m[2]] if m[2] in PART else life(m[2]) if ' pavatte ' in m[2] else moment(m[2])+N(' আছে')
        r=rel_group(m[1]); a=re.match(N(r'(চক্ষুযুক্ত |নাসিকাযুক্ত )?(অন্য যারা|যারা|যেসব \S+) (.+)$'),r)
        return 'REL:'+a[3]+N(' এমন ')+(a[1] or '')+a[2]+' '+do
    if ws[0] in('ye','yā'): return 'REL:'+rel_group(s)
    m=re.fullmatch('('+ANT+')(?: tassa cittassa (uppādakkhaṇe|bhaṅgakkhaṇe))?',s)
    if m:
        k=re.fullmatch(r'yassa cittassa anantarā (?:aggamaggaṃ paṭilabhissanti|((?:\w+ )?\w*)pacchimacittaṃ uppajjissati)',m[1]); q=(k[1] or '').strip()
        if 'aggamaggaṃ' in m[1]: x='সর্বোচ্চ মার্গ লাভ করবে'
        elif not q: x='অন্তিম চিত্ত উৎপন্ন হবে'
        elif q=='kāmāvacarānaṃ': x=gpl(t(q))+' অন্তিম চিত্ত উৎপন্ন হবে'
        elif q=='avitakkaavicāraṃ': x='অবিতর্ক-অবিচার অন্তিম চিত্ত উৎপন্ন হবে'
        else: x=mind_(q+'pacchimacittassa')+' উৎপন্ন হবে'
        return 'REL:'+N(f'যে চিত্তের ঠিক পরে {x}, সেই '+(f'চিত্তের {t(m[2])}' if m[2] else 'চিত্তে')+' যারা আছে')
    m=re.fullmatch(r'(?:(abhisametāvīnaṃ|anabhisametāvīnaṃ) )?('+TAN+')',s)
    if m and (m[1] or 'vattamāne' in m[2]):
        who={None:'যারা','abhisametāvīnaṃ':t('abhisametāvīnaṃ')+' যারা','anabhisametāvīnaṃ':'সত্য-উপলব্ধি হয়নি এমন যারা'}[m[1]]
        return 'REL:'+N(who)+' '+moment(m[2])+N(' আছে')
    m=re.fullmatch(r'(abhisametāvīnaṃ|anabhisametāvīnaṃ) ('+LIFE+'|cavantānaṃ|upapajjantānaṃ)',s)
    if m: return 'REL:'+(t(m[1])+N(' যারা ') if m[1]!=NOTYET else N('সত্য-উপলব্ধি হয়নি এমন যারা '))+(life(m[2]) if ' ' in m[2] else PART[m[2]])
    if s=='suddhāvāsānaṃ upapajjantānaṃ': return 'REL:'+gpl(t('suddhāvāsānaṃ'))+N(' মধ্যে যারা ')+PART['upapajjantānaṃ']
    if s==NOTYET: return 'REL:'+t(s)
    if s in('savitakkasavicārabhūmiyaṃ','avitakkaavicārabhūmiyaṃ'): return 'REL:'+LOC[s]+N(' যারা আছে')
    if re.fullmatch(r'itaresaṃ (savitakkasavicārabhūmiyaṃ|avitakkaavicārabhūmiyaṃ)',s): return 'REL:'+LOC[ws[1]]+N(' অন্য যারা আছে')
    if ws[0]=='tesaṃyeva':
        g=group(ws[1:]); assert g.startswith('REL:'),g
        return 'REL:'+N('তাদেরই মধ্যে ')+g[4:]
    bs=[]
    while len(ws)>1 and ws[0].startswith('JH_') and (ws[1] in BEING or ws[1]=='assāsapassāsānaṃ'): bs.append(t(ws[0])); ws=ws[1:]
    sab=itar=False; pos=[]; neg=[]; gend=None; be=None; pl=[]; adv=[]; mind=[]; last=None; nn=False; mom=None; part=None
    i=0
    while i<len(ws):
        w,_=cut(ws[i])
        if w=='sabbesaṃ': sab=True
        elif w in('itaresaṃ','itarāsaṃ'): itar=True
        elif w=='na': nn=True; i+=1; continue
        elif w=='vinā':
            x=cut(ws[i+1])[0]; adv.append((N(OBL[x]) if x in OBL else re.sub(N('(ের|র) সঙ্গে$'),'',t(ws[i+1])))+N(' ছাড়া')); i+=1
        elif w in ADJ:
            (neg if nn else pos).append(t(w))
        elif w in GEND:
            if nn: neg.append(GEND[w])
            else: gend=GEND[w]
        elif w in BEING: be=t(w)
        elif w in LOC: pl.append(LOC[w])
        elif w in ABL: pl.append(ABL[w])
        elif w in ADV: adv.append(t(w))
        elif w in PART: part=PART[w]
        elif w=='ca': pass
        elif MOM.search(w): mom=t(w)
        elif MIND.match(w): mind.append(mind_(w))
        else: raise Miss(f'group word «{w}» in «{s}»')
        nn=False; i+=1
    if bs: bs=[x if n==len(bs)-1 and not be else gpl(x) for n,x in enumerate(bs)]; be=join(bs+([be] if be else []))
    used=lambda **k:None
    def only(*names):                              # nothing that was read may be left out of the sentence
        have=dict(sab=sab,itar=itar,pos=pos,neg=neg,gend=gend,be=be,pl=pl,adv=adv,mind=mind,mom=mom,part=part)
        lost=[k for k,v in have.items() if v and k not in names]
        if lost: raise Miss(f'group «{s}» would lose {lost}')
    if mom:
        only('mom','mind','adv','pl','be','sab','itar')
        if be and sab: only()
        m_=(' '.join(mind) if mom==t('vattamāne') else join([gen(x) for x in mind]))+' '+mom
        if adv: m_=' '.join(adv)+' '+m_
        if pl: m_=join(pl)+' '+m_
        if be: return ('GEN:'+m_+' '+(N('অন্য ') if itar else '')+gpl(be))
        if sab: return 'GEN:'+m_+N(' আছে এমন সবার')
        return 'REL:'+m_+N(' অন্য যারা আছে' if itar else ' যারা আছে')
    if part:
        only('part','pos','neg','gend','itar','pl','adv','sab')
        if sab and (pos or neg or gend or itar): only()
        a=join(pos) if pos else ''
        if gend: a=(a+' ' if a else ''); head=a+(N('অন্য ') if itar else '')+N('যেসব ')+gend
        else:
            if neg:
                nx=N('ও নয়, ').join(neg)+N('ও নয়') if len(neg)>1 else neg[0]+N(' নয়')
                a=(a+N(' কিন্তু ') if a else '')+nx+N(' এমন')
            head=(a+' ' if a else '')+(N('অন্য যারা') if itar else 'যারা')
        tail=' '.join(([places(pl)] if pl else [])+adv+[part])
        if sab: return 'GEN:'+tail+N(' এমন সবার')
        return 'REL:'+head+' '+tail
    if be:
        only('be','itar','pl')
        if pl: return 'GEN:'+join(pl)+' '+(N('অন্য ') if itar else '')+gpl(be)
        if itar: be=N('অন্য ')+be if be.endswith(N('বচর সত্ত্ব')) else re.sub(N(' সত্ত্ব$'),N(' অন্য সত্ত্ব'),be) if be.endswith(N(' সত্ত্ব')) else N('অন্য ')+be
        return 'GEN:'+gpl(be)
    if gend: only('gend'); return 'GEN:'+gpl(gend)
    if pos: only('pos','pl'); return 'GEN:'+(join([re.sub('ে$','ের',p) for p in pl])+' ' if pl else '')+gpl(join(pos))
    if itar and len(ws)==1: return 'GEN:'+N('অন্যদের')
    raise Miss(f'group «{s}»')
def split_groups(s):
    ws=s.split(' '); G=[]; cur=[]; i=0
    while i<len(ws):
        w,_=cut(ws[i]); rest=' '.join(ws[i:])
        m=re.match(r'(?:(?:ye|yā) (?:ca )?.*?(?:parinibbāyissanti|paṭilabhissanti)(?: (?:tesaṃ|tāsaṃ) (?:'+LIFE+'|cavantānaṃ|upapajjantānaṃ|parinibbantānaṃ|cavantīnaṃ|upapajjantīnaṃ|'+TAN+'))?|(?:abhisametāvīnaṃ|anabhisametāvīnaṃ) '+LIFE+'|(?:abhisametāvīnaṃ |anabhisametāvīnaṃ )?'+TAN+'|(?:itaresaṃ )?s?a?vitakka(?:sa|a)vicārabhūmiyaṃ(?! pacchima)|'+ANT+r'(?: tassa cittassa (?:uppād|bhaṅg)akkhaṇe)?)(?= |$)',rest)
        if m and not cur: n=len(m[0].split(' ')); G.append(ws[i:i+n]); i+=n; continue
        cur.append(ws[i]); i+=1
        if w in PART or MOM.search(w): G.append(cur); cur=[]; continue
        nxt=' '.join(ws[i:])
        if w in BEING:
            if re.match(r'(?:\S+ )?assāsapassāsānaṃ (uppād|bhaṅg)akkhaṇe',nxt) and (w.startswith('JH_') or w=='kāmāvacarānaṃ') and nxt.split(' ')[0] in BEING|{'assāsapassāsānaṃ'}: continue
            if re.match(r'(\w*cittassa) (uppād|bhaṅg)akkhaṇe|dutiye',nxt) or w=='suddhāvāsānaṃ' and nxt.startswith('upapajjantānaṃ'): continue
            G.append(cur); cur=[]
        elif w in ADJ or w in GEND or w in('itaresaṃ',):
            # stays open when more words of the same group follow, up to a participle or a moment
            j=i
            if w=='pacchimabhavikānaṃ' and len(cur)>1 and all(x in LOC for x in cur[:-1]): G.append(cur); cur=[]; continue
            while j<len(ws) and (ws[j] in ADJ or ws[j] in GEND or ws[j] in LOC or ws[j] in ABL or ws[j] in ADV or ws[j] in('na','vinā','ca') or MIND.match(ws[j])): j+=1
            if j<len(ws) and (ws[j] in PART or MOM.search(ws[j]) or (w=='itaresaṃ' and ws[j] in BEING)): continue
            G.append(cur); cur=[]
    if cur: raise Miss(f'open group «{" ".join(cur)}» in «{s}»')
    return G
def persons(s):
    s=JH.sub(jh,s)
    """several groups -> genitive, e.g. «A যারা …, তাদের এবং Bদের»"""
    s0=s; both=re.search(r'(^|(?<= ))itaresaṃ (\w+vokārānaṃ|rūpāvacarānaṃ) (\w+vokārānaṃ|arūpāvacarānaṃ)(?= |$)',s)
    ws=s.split(' '); G=split_groups(' '.join(cut(w)[0] for w in ws)); gs=[]; k=0; vs=[]
    if cut(ws[0])[0]=='itaresaṃ' and False: pass
    TL=re.compile(r' (?:tesaṃ|tāsaṃ) (?:'+LIFE+'|cavantānaṃ|upapajjantānaṃ|parinibbantānaṃ|cavantīnaṃ|upapajjantīnaṃ|'+TAN+')$')
    H=[list(g) for g in G]; FL={}
    for a in range(len(H)-2,-1,-1):                # «ye ca … ye ca … tesaṃ cavantānaṃ»: the participle belongs to both
        if H[a][0] in('ye','yā') and H[a+1][0] in('ye','yā') and not TL.search(' '.join(H[a])):
            x=TL.search(' '.join(H[a+1]))
            if x: H[a]=H[a]+x[0].split()
    for a,(g,h) in enumerate(zip(G,H)):
        r=group(h); nxt=H[a+1] if a+1<len(H) else None
        if nxt and g[0]=='itaresaṃ' and g[-1] in PART and nxt[0]=='pavatte' and r.startswith('REL:'):
            assert N('অন্য ') in r,r; r='REL:'+N('অন্যদের মধ্যে ')+r[4:].replace(N('অন্য '),'',1)
        if nxt and r.startswith('GEN:') and MOM.search(g[-1]) and any(w in BEING for w in g) and 'sabbesaṃ' not in g and 'itaresaṃ' not in g:
            q=group(nxt)
            if (q.startswith('GEN:') or nxt==[NOTYET]) and not any(MOM.search(w) for w in nxt):
                bb=[w for w in g if w in BEING]; b=gpl(t(bb[0])); assert len(bb)==1 and r.endswith(b),(r,b)
                m_=r[4:-len(b)].strip(); c=N(' চলার সময়')
                r='REL:'+b+N(' মধ্যে ')+(N('যাদের ')+m_[:-len(c)]+N(' চলছে') if m_.endswith(c) else N('যারা ')+m_+N(' আছে'))
        if nxt and g==['āpāyikānaṃ'] and nxt[0]=='ye' and TL.search(' '.join(nxt)): gs.append('REL:'+N('যেসব অপায়গত সত্ত্ব')); vs.append(''.join(cut(w)[1] for w in ws[k:k+len(g)])); k+=len(g); continue
        FL[len(gs)]=N(' ও ') in r or any(w in LOC for w in g) and any(w in BEING for w in g)
        gs.append(r); vs.append(''.join(cut(w)[1] for w in ws[k:k+len(g)])); k+=len(g)
    for a in range(1,len(G)):                        # a variant at the first word «ye» concerns the group before it
        if vs[a] and vs[a] in ''.join(cut(w)[1] for w in ws[sum(map(len,G[:a])):][:2]) and G[a][0]=='ye' and G[a-1][-1].startswith('paṭilabhiss'): vs[a-1]+=vs[a]; vs[a]=''
    if any(vs): both=None; gs=[g+v for g,v in zip(gs,vs)]
    if both:
        a,b=t(both[2]),t(both[3]); x=N(' সত্ত্ব')
        if a.endswith(x) and b.endswith(x):
            av=a.endswith(N('বচর সত্ত্ব')); old='GEN:'+gpl(N('অন্য ')+a if av else a[:-len(x)]+N(' অন্য সত্ত্ব')); i=gs.index(old)
            gs[i:i+2]=['GEN:'+(N('অন্য ')+a[:-len(x)]+N(' ও ')+gpl(b) if av else a[:-len(x)]+N(' ও ')+gpl(b[:-len(x)]+N(' অন্য সত্ত্ব')))]
    out=[]; i=0
    while i<len(gs):                                  # neighbours of the same kind are joined first
        k=gs[i][:4]; j=i
        while j<len(gs) and gs[j][:4]==k: j+=1
        out.append((k,[g[4:] for g in gs[i:j]],not both and any(FL.get(n) for n in range(i,j)))); i=j
    parts=[]
    for k,xs,fl in out:
        parts.append(join(xs,' এবং ' if fl else ' ও ') if k=='GEN:' else ''.join((((N(', তাদের এবং ') if N(' এমন ') in x or N('বাসীদের মধ্যে যা') in xs[n-1] or N('অর্হৎদের মধ্যে যা') in xs[n-1] else ' এবং ' if n==len(xs)-1 else ', ') if n else '')+x) for n,x in enumerate(xs))+N(', তাদের'))
    r=parts[0]
    for n,x in enumerate(parts[1:],2):
        rel=re.match(N('যারা |যাদের |যে চিত্তের '),x)
        r+=(' ও ' if n<len(parts) and r.endswith(N('তাদের')) and not rel and N(' ও ') not in x and not x.startswith(N('যেসব ')) else ' এবং ' if n==len(parts) or rel or r.endswith(N('তাদের')) and not x.startswith(N('যেসব ')) else ', ')+x
    r=r.replace(N(', তাদের এবং '),N(' এবং ')).replace(N(' এবং '),N(' এবং ')); assert '' not in r,r
    return r.replace(N('এমন সবার, '),N('এমন সবার এবং ')).replace(N('বাসীদের, সত্য-উপলব্ধি হয়নি এমন যারা'),N('বাসীদের এবং সত্য-উপলব্ধি হয়নি এমন যারা'))
# places of chapter 7 (kāmadhātuyā dvīsu vedanāsu, dukkhāya vedanāya, rūpadhātuyā …)
P7={'kāmadhātuyā dvīsu vedanāsu':'কামধাতুতে দুই বেদনায়','kāmadhātuyā tīsu vedanāsu':'কামধাতুতে তিন বেদনায়','dukkhāya vedanāya':'দুঃখ বেদনায়','rūpadhātuyā':'রূপধাতুতে','arūpadhātuyā':'অরূপধাতুতে',
 'apariyāpanne':'কোনো ধাতুর অন্তর্ভুক্ত নয় এমন ধর্মে','sabbasakkāyapariyāpannesu dhammesu':'সমস্ত সৎকায়ের অন্তর্ভুক্ত ধর্মে','sabbattha':'সর্বত্র'}
P7={k:N(v) for k,v in P7.items()}
def place7(s):
    out=[]; r=s.strip()
    while r:
        for k in sorted(P7,key=len,reverse=True):
            if r==k or r.startswith(k+' '): out.append(P7[k]); r=r[len(k):].strip(); break
        else: return None
    return join(out) if out else None
NUM={'dve':'দুই','dvinnaṃ':'দুই','tayo':'তিন','tiṇṇaṃ':'তিন','cha':'ছয়','satta':'সাত','aṭṭha':'আট','nava':'নয়','pañca':'পাঁচ','cattāro':'চার','catunnaṃ':'চার'}
NUM={k:N(v) for k,v in NUM.items()}
def subj_nom(s):
    """nominative subject -> (Bengali, singular?)"""
    m=re.fullmatch(r'(\w+) puggalā',s)
    if m and m[1] in NUM: return NUM[m[1]]+N(' ব্যক্তি'),False
    m=re.fullmatch(r'(\w+) maggasamaṅgino ṭhapetvā avasesā puggalā',s)
    if m and m[1] in NUM: return (NUM[m[1]]+N('জন')).replace(N('দুইজন'),N('দুজন'))+N(' মার্গসমঙ্গী বাদে অবশিষ্ট ব্যক্তিরা'),False
    m=re.fullmatch(r'(dvinnaṃ|tiṇṇaṃ) maggasamaṅgīnaṃ ṭhapetvā avasesā puggalā',s)
    if m: return (NUM[m[1]]+N('জন')).replace(N('দুইজন'),N('দুজন'))+N(' মার্গসমঙ্গী বাদে অবশিষ্ট ব্যক্তিরা'),False
    m=re.fullmatch(r'dvinnaṃ maggasamaṅgīnañca aṭṭhamakañca ṭhapetvā avasesā puggalā',s)
    if m: return N('দুজন মার্গসমঙ্গী ও ')+t('aṭṭhamakañca')+N(' বাদে অবশিষ্ট ব্যক্তিরা'),False
    if s=='tayo maggasamaṅgino ca arahantañca ṭhapetvā avasesā puggalā': return N('তিনজন মার্গসমঙ্গী ও অর্হৎ বাদে অবশিষ্ট ব্যক্তিরা'),False
    m=re.fullmatch(r'(\w+) maggasamaṅgino([\ue001-\ue0ff]?)( ṭhapetvā avasesā puggalā)?',s)
    if m and m[1] in NUM: return (NUM[m[1]]+N('জন')).replace(N('দুইজন'),N('দুজন'))+N(' মার্গসমঙ্গী')+m[2]+(N(' বাদে অবশিষ্ট ব্যক্তিরা') if m[3] else ''),False
    m=re.fullmatch(r'(\w+)([\ue001-\ue0ff]) puggalā',s)
    if m and m[1] in NUM: return NUM[m[1]]+m[2]+N(' ব্যক্তি'),False
    if s=='yo aggaphalaṃ sacchākāsi so': return N('যে সর্বোচ্চ ফল সাক্ষাৎ করেছিল, সে'),True
    m=re.fullmatch(r'((?:\w+ñca )+)ṭhapetvā avasesā puggalā',s)
    if m: return join([noun(x) for x in m[1].split()])+N(' বাদে অবশিষ্ট ব্যক্তিরা'),False
    m=re.fullmatch(r'(\w+ṃ) ṭhapetvā avasesā puggalā',s)
    if m: return noun(m[1])+N(' বাদে অবশিষ্ট ব্যক্তিরা'),False
    m=re.fullmatch(r'(arahā|aggamaggasamaṅgī) (ye ca puthujjanā maggaṃ na paṭilabhissanti) te',s)
    if m: return t(m[1])+N(' এবং ')+rel_group(m[2])+N(', তারা'),False
    if s=='yo aggaphalaṃ sacchikaroti so': return N('যে সর্বোচ্চ ফল সাক্ষাৎ করে, সে'),True
    if re.fullmatch(r'ye (ca )?(puthujjanā )?maggaṃ (na )?paṭilabhissanti te',s): return rel_group(s[:-3])+N(', তারা'),False
    if s=='sveva puggalo': return N('সেই একই ব্যক্তি'),True
    if s=='teva puggalā': return N('সেই একই ব্যক্তিরা'),False
    if re.fullmatch(r'(anāgāmī|arahā|puthujjano|aṭṭhamako|aggamaggasamaṅgī|anāgāmimaggasamaṅgī)',s): return t(s),True
    return None
def subj_gen(s):
    m=re.fullmatch(r'(\w+) puggalānaṃ',s)
    if m and m[1] in NUM: return NUM[m[1]]+N(' ব্যক্তির')
    if s in('anāgāmissa','puthujjanassa','arahato'): return gen(t(s))
    return None
# ------------------------------------------------------------------ whole sentences
ANS={'āmantā.':'হ্যাঁ।','no.':'না।','natthi.':'এমন ক্ষেত্র নেই।'}
NAV=re.compile(r'na vattabb(?:o|ā) "(?:pahīno|pahīnā)"ti vā "(?:appahīno|appahīnā)"ti vā\.')
NAVB=N('“প্রহীন” বা “প্রহীন নয়” বলা যায় না।')
LINES={}                                        # whole sentences with a hand-written rendering
def sent(s):
    low=s[0].lower()+s[1:]
    if low in LINES: return N(LINES[low])
    if low in ANS: return N(ANS[low])
    if s.startswith('(') and s.endswith(')') and s.lower() in LINES: return N(LINES[s.lower()])
    if s[1:2]: low='('+s[1].lower()+s[2:] if s.startswith('(') else low
    if low in LINES: return N(LINES[low])
    m=re.fullmatch(r'\((\w+mūlakaṃ) ?\)',low)
    if m: return '('+(N('একমূলক') if m[1]=='ekamūlakaṃ' else t(m[1]))+')'
    if NAV.fullmatch(low): return NAVB
    m=re.fullmatch(r'(\(.+\))\.',s)
    if m: return sent(m[1])+N('।')
    m=re.fullmatch(r'(.+) (\(vitthāretabbaṃ\))\.',s)
    if m: return sent(m[1]+'.')[:-1]+' '+N(LINES[m[2]])+N('।')
    e=None
    for f in FRAMES:
        try: r=f(low if f is f_ch1 else re.sub(r'(kusalaṃ) dhammaṃ',r'\1_dhammaṃ',D9.sub(lambda m:m[1]+'_dhammā'+(' ca' if m[2] else ''),low)))
        except Miss as x: e=e or x; continue
        if r: return N(r)
    raise e or Miss(s)
def f_question(s):
    if not s.endswith('?'): return
    q=deti(s[:-1])
    m=re.fullmatch(r'kattha (\w+) (\w+)',q)
    if m: return noun(m[1])+N(' কোথায় ')+verb(m[2])[0]+'?'
    # yassa / yattha / yassa yattha / yo / yato / yo yato
    m=re.fullmatch(r'(yassa|yo|yattha|yato)( vā pana)?( yattha| yato)? (.+?) (tassa tattha|so tato|tassa|tattha|tato|so) (.+)',q)
    if m and not re.search(r'cittaṃ',q):
        a,vp,b,rel,c,main=m.groups(); b=(b or '').strip()
        A={'yassa':'যার','yo':'যে','yattha':'যেখানে','yato':'যেখানে কেউ'}[a]+({'yattha':' যেখানে','yato':' যেখানে'}.get(b,''))
        C={'tassa':'তার কি','so':'সে কি','tattha':'সেখানে কি','tato':'সেখানে কি সে','tassa tattha':'তার কি সেখানে','so tato':'সে কি সেখানে'}[c]
        want={('yassa',''):'tassa',('yo',''):'so',('yattha',''):'tattha',('yato',''):'tato',('yassa','yattha'):'tassa tattha',('yo','yato'):'so tato'}[(a,b)]
        if want!=c: raise Miss(f'relative {a} {b} / {c}: {s}')
        return N(('আর ' if vp else '')+A)+' '+pred(rel)+', '+N(C)+' '+pred(main)+'?'
def f_citta(s):
    """chapter 8: citta itself is what arises"""
    if not s.endswith('?'): return
    q=deti(s[:-1])
    m=re.fullmatch(r'(yassa yaṃ|yassa|yaṃ)( vā pana)?( yaṃ)? cittaṃ (.+?) no ca (tassa taṃ|tassa|taṃ) cittaṃ (.+?), (tassa taṃ|tassa|taṃ) cittaṃ (.+)',q)
    if m:
        a=m[1]+(m[3] or ''); d={'yassa':('যার চিত্ত','তার চিত্ত','তার কি চিত্ত'),'yaṃ':('যে চিত্ত','সেই চিত্ত','সেই চিত্ত কি'),'yassa yaṃ':('যার যে চিত্ত','তার সেই চিত্ত','তার কি সেই চিত্ত')}[a]
        return (N('আর ') if m[2] else '')+f'{d[0]} {seqv(m[4])}, কিন্তু {d[1]} {seqv(m[6],True)}, {d[2]} {seqv(m[8])}?'
    q=q.replace(' araṇaṃ cittaṃ',' ARAṆAcittaṃ')
    m=re.fullmatch(r'(yassa|yaṃ)( vā pana)?( yaṃ)? (ARAṆA)?cittaṃ (.+?),? (tassa taṃ|tassa|taṃ) (?:ARAṆA)?cittaṃ(?: (.+))?',q)
    if not m: return
    a,vp,b,ar,rel,c,main=m.groups()
    C=N('দ্বন্দ্বহীন চিত্ত') if ar else N('চিত্ত')
    A={('yassa',None):'যার '+C,('yaṃ',None):'যে '+C,('yassa',' yaṃ'):'যার যে '+C}[(a,b)]
    B={'tassa':'তার কি '+C,'taṃ':'সেই চিত্ত কি','tassa taṃ':'তার কি সেই চিত্ত'}[c]
    if {('yassa',None):'tassa',('yaṃ',None):'taṃ',('yassa',' yaṃ'):'tassa taṃ'}[(a,b)]!=c: 
        m2=None; raise Miss('citta relative: '+s)
    pre=N('আর ') if vp else ''
    m=re.fullmatch(r'(na )?(uppajjamānaṃ|nirujjhamānaṃ) khaṇaṃ khaṇaṃ vītikkantaṃ atikkantakālaṃ, (na )?(uppajjamānaṃ|nirujjhamānaṃ) khaṇaṃ khaṇaṃ vītikkantaṃ atikkantakālaṃ',rel)
    if m and not main:
        W={'uppajjamānaṃ':'উৎপন্ন হতে হতে','nirujjhamānaṃ':'নিরুদ্ধ হতে হতে'}
        P=lambda n:'ক্ষণের পর ক্ষণ পেরিয়ে যায়নি এবং তার কাল অতিক্রান্ত হয়নি' if n else 'ক্ষণের পর ক্ষণ পেরিয়ে গেছে এবং তার কাল অতিক্রান্ত হয়েছে'
        return pre+f'{A} {W[m[2]]} {P(m[1])}, {B} {W[m[4]]} {P(m[3])}?'
    m=re.fullmatch(r'(.+) no ca (?:tassa taṃ|tassa|taṃ) cittaṃ (.+),?',rel)
    if m:
        d={'tassa':'তার চিত্ত ','taṃ':'সেই চিত্ত ','tassa taṃ':'তার সেই চিত্ত '}[c]
        return pre+f'{A} {seqv(m[1])}, কিন্তু {d}{seqv(m[2].rstrip(","),True)}, {B} {seqv(main)}?'
    return pre+f'{A} {seqv(rel)}, {B} {seqv(main)}?'
def f_bare(s):
    """uppannaṃ uppajjamānaṃ? : «যা উৎপন্ন, তা কি …?»"""
    m=re.fullmatch(r'(na )?(uppannaṃ|niruddhaṃ|uppajjamānaṃ|nirujjhamānaṃ) (na )?(uppannaṃ|niruddhaṃ|uppajjamānaṃ|nirujjhamānaṃ)',deti(s[:-1])) if s.endswith('?') else None
    if m: return N('যা ')+PRED[m[2]][bool(m[1])]+N(', তা কি ')+PRED[m[4]][bool(m[3])]+'?'
def seqv(s,flip=False):
    """a run of verbs about the same citta: «uppajjati na nirujjhati», «na ceva V na ca V», «V ceva V ca»"""
    m=re.fullmatch(r'na ceva (\w+) na ca (\w+)',s)
    if m:
        return ', '.join(vo(x,1) for x in m.groups())
    m=re.fullmatch(r'na (\w+) ceva (\w+) ca',s)
    if m: return verb(m[1])[1]+N(', আবার ')+verb(m[2])[0]
    m=re.fullmatch(r'(\w+?)(?: ceva|ñceva) (\w+?)(?: ca|ñca)?',s)
    if m and ('ceva' in s):
        a,b=m.groups(); a=a if verb(a) else a+'ṃ'; b=b if verb(b) else b+'ṃ'
        return ', '.join(vo(x,0) for x in (a,b))
    S=segs(s); r=[]
    for ws,v,neg,ca in S:
        if ws: raise Miss('citta verb «'+s+'»')
        if flip: neg^=1
        r.append((neg,v[1] if neg else v[0]))
    if len(r)==1: return r[0][1]
    if len(r)==2: return r[0][1]+(N(' কিন্তু ') if r[0][0]!=r[1][0] else N(' এবং '))+r[1][1]
    raise Miss('citta verbs «'+s+'»')
def vo(w,neg):
    p=verb(w); x=p[1] if neg else p[0]
    if not neg and ' ' not in x: return x+N('ও বটে')          # «উৎপন্নও বটে, উৎপন্নও হয়»
    return re.sub(r'^(\S+)',lambda m:m[1]+'ও',x,count=1)
def f_citta_ans(s):
    if not s.endswith('.'): return
    m=re.fullmatch(r'(.+?) tesaṃ cittaṃ (.+?)(?:, no ca tesaṃ cittaṃ (.+))?\.',s)
    if m:
        who=persons(m[1]); p=m[2]
        if ', ' in p: a,b=p.split(', '); x=seqv(a)+N(', আর ')+seqv(b)
        else: x=seqv(p)
        return who+N(' চিত্ত ')+x+(N(', কিন্তু তাদের চিত্ত ')+seqv(m[3],True) if m[3] else '')+N('।')
def f_clause(s):
    e=None
    for k in (f_clause7,f_clause1):
        try:
            r=k(s)
            if r: return r
        except Miss as x: e=x
    if e: raise e
def f_clause7(s):
    if not s.endswith('.') or '"' in s: return
    parts=re.split(r', no ca ',s[:-1])
    m=re.fullmatch(r'(\w+ puggalānaṃ|anāgāmissa|puthujjanassa|arahato|tesaññeva puggalānaṃ|tasseva puggalassa) (.+?) (tesaṃ tattha|tassa tattha) (.+)',parts[0])
    if not m: return
    who={'tesaññeva puggalānaṃ':N('সেই একই ব্যক্তিদের'),'tasseva puggalassa':N('সেই একই ব্যক্তির')}.get(m[1]) or subj_gen(m[1]); loc=place7(m[2])
    if not who or not loc: return
    r=[who+' '+loc+' '+pred(m[4])]
    for p in parts[1:]:
        n=re.fullmatch(r'(tesaṃ|tassa) tattha (.+)',p)
        if not n: raise Miss('no ca '+s)
        r.append(N('কিন্তু '+('তার' if n[1]=='tassa' else 'তাদের')+' সেখানে ')+pred(n[2],True))
    return ', '.join(r)+N('।')
def f_clause1(s):
    """answers: SUBJECT + predicate [, no ca … predicate]"""
    if not s.endswith('.'): return
    b=s[:-1]
    if not ' ' in b and verb(b): v=verb(b); return (v[1] if v[2] else v[0])+N('।')
    b=re.sub(r'(?<=\S)\s*\(yatthakaṃ paripuṇṇaṃ kātabbaṃ\)$','',b)
    out=[]
    parts=re.split(r', no ca ',b)
    # persons (tesaṃ / tāsaṃ)
    m=re.fullmatch(r'(.+?) (tesaṃ|tāsaṃ)( tattha)? (?!cavant|upapajjant|parinibbant|tattha|taṇhāya)((?:\S+ )*\S+)',parts[0])
    if m and '"' not in s:
        who=m[1]; 
        if m[2]=='tesaṃ' and re.search(r'parinibbāyissanti$',who) and re.match(r'cavantānaṃ tesaṃ',m[4]):
            raise Miss('nested '+s)
        sg=persons(who)
        for i,p in enumerate(parts):
            if i==0: r=sg+(N(' সেখানে') if m[3] else '')+' '+pred(m[4])
            else:
                n=re.fullmatch(r'(tesaṃ|tāsaṃ)( tattha)? (.+)',p)
                if not n or bool(n[2])!=bool(m[3]): raise Miss('no ca '+s)
                r=N('কিন্তু তাদের')+(N(' সেখানে') if n[2] else '')+' '+pred(n[3],True)
            out.append(r)
        return ', '.join(out)+N('।')
    # places: Asaññasatte tattha …
    m=re.fullmatch(r'((?:\w+ )*?\w+) (tattha|ettha|tato) (.+)',parts[0])
    if m and '"' not in s:
        pl=m[1].split(' ')
        loc=place7(m[1]) or locs(pl)
        if loc:
            r=[loc+' '+pred(m[3])]
            for p in parts[1:]:
                n=re.fullmatch(r'(tattha|ettha|tato) (.+)',p)
                if not n: raise Miss('no ca place '+s)
                r.append(N('কিন্তু সেখানে ')+pred(n[2],True))
            return ', '.join(r)+N('।')
        m2=re.fullmatch(r'(\w+(?: puggal\w+)?) (.+) (so|te|tassa|tesaṃ)',m[1])
        if m2: 
            sn=subj_nom(m2[1]); sg=subj_gen(m2[1]) if m2[3] in('tassa','tesaṃ') else None
            loc=place7(m2[2])
            if loc and (sn or sg):
                r=[(sg or sn[0])+' '+loc+' '+pred(m[3])]
                for p in parts[1:]:
                    n=re.fullmatch(r'(so|te|tassa|tesaṃ) (tattha|ettha|tato) (.+)',p)
                    if not n: raise Miss('no ca person place '+s)
                    r.append(N('কিন্তু '+{'so':'সে','te':'তারা','tassa':'তার','tesaṃ':'তাদের'}[n[1]]+' সেখানে ')+pred(n[3],True))
                return ', '.join(r)+N('।')
    # chapter 7 persons in the genitive, chapter 7 and 10 persons in the nominative
    ws=parts[0].split(' ')
    for k in range(min(8,len(ws)-1),0,-1):
        h=' '.join(ws[:k]); sg=subj_gen(h); sn=None if sg else subj_nom(h)
        if not(sg or sn): continue
        rest=' '.join(ws[k:]); ev=''
        if rest.startswith('sabbattha '): ev=P7['sabbattha']+' '; rest=rest[10:]
        r=[(sg or sn[0])+' '+ev+pred(rest)]
        for p in parts[1:]:
            n=re.fullmatch(r'(tassa|tesaṃ) (.+)',p)
            if sg:
                if not n: raise Miss('no ca gen '+s)
                r.append(N('কিন্তু '+('তার ' if n[1]=='tassa' else 'তাদের '))+pred(n[2],True))
            else: r.append(N('কিন্তু ')+pred(re.sub(r'^(so|te) ','',p),True))
        return ', '.join(r)+N('।')
def f_small(s):
    if s=='tadekaṭṭhaṃ pajahati.': return N('সেই অনুশয়ের সঙ্গে একত্র-স্থিত যা, তা পরিত্যাগ করে।')
    if s=='tadekaṭṭhaṃ parijānāti.': return N('সেই অনুশয়ের সঙ্গে একত্র-স্থিত যা, তা পূর্ণরূপে জানে।')
    m=re.fullmatch(r'(\w+)[.]',s)
    if m and re.search(r'vāro$',m[1]) and m[1] in TB: return t(m[1])+N('।')
    m=re.fullmatch(r'(\w+) (niṭṭhito|niṭṭhitaṃ|niṭṭhitā)\.',s)
    if m: return t(m[1])+N(' সমাপ্ত।')
    ws=s[:-1].split(' ')
    if s.endswith('.') and len(ws)>1 and verb(ws[-1]) and all(ISN.search(w) or w in('ca','tadekaṭṭhaṃ') or verb(w) for w in ws[:-1]) and not re.search(r' (?:tattha|ettha|tato|tesaṃ|tassa) ',s) and cut(ws[0])[0] not in LOC: return pred(s[:-1])+N('।')
    m=re.fullmatch(r'(\w+vāre) (anulomaṃ|paṭilomaṃ)\.',s)
    if m: return re.sub(N('পর্ব$'),N('পর্বে'),t(m[1]))+' '+t(m[2])+N('।')
    m=re.fullmatch(r'(pañcakkhandhā|sattānusayā|bāvīsatindriyāni|dvādasāyatanāni|aṭṭhārasa dhātuyo|cattāri saccāni) – (.+)\.',s)
    if m: return N({'pañcakkhandhā':'পঞ্চস্কন্ধ','sattānusayā':'সাত অনুশয়','bāvīsatindriyāni':'বাইশ ইন্দ্রিয়','dvādasāyatanāni':'দ্বাদশ আয়তন','aṭṭhārasa dhātuyo':'আঠারো ধাতু','cattāri saccāni':'চার সত্য'}[m[1]])+' – '+', '.join(noun(x) for x in m[2].replace(' ',', ').replace(',,',',').split(', '))+N('।')
    m=re.fullmatch(r'(yassa yattha|yassa|yattha|yo)( vā pana)?( yattha)?…pe…\?',s)
    if m: return N(('আর ' if m[2] else '')+{'yassa':'যার','yattha':'যেখানে','yo':'যে','yassa yattha':'যার যেখানে'}[m[1]]+(' যেখানে' if m[3] else '')+'…পে…?')
NV=r'na vattabb(?:o|ā) "(?:pahīno|pahīnā)"ti vā "(?:appahīno|appahīnā)"ti vā'
def f_navat(s):
    """«P; X (ca Y ca) na vattabbā "pahīnā"ti vā "appahīnā"ti vā.»: clauses divided by semicolons"""
    if not s.endswith('.') or 'cutassa' in s or (';' not in s and not re.fullmatch(r'((?:\w+ (?:ca )?)+)'+NV+r'\.',s)): return
    out=[]
    for p in s[:-1].split('; '):
        m=re.fullmatch(r'((?:\w+ (?:ca )?)+)'+NV,p)
        if m: out.append(noun_acc([w for w in m[1].split() if w!='ca'])+' '+NAVB[:-1]); continue
        r=f_clause(p+'.')
        if not r and all(isnoun(w) or w=='ca' or verb(w) for w in p.split(' ')): r=pred(p)+N('।')
        if not r: raise Miss('clause «'+p+'»')
        out.append(r[:-1])
    return '; '.join(out)+N('।')
def noun_acc(ws): return join([noun(w) for w in ws])+N('কে')
def isnoun(x):
    try: noun(x); return True
    except Miss: return False
def f_def(s):
    """what is X, is it Y? (paṇṇattivāra)"""
    if s.endswith('?'):
        q=deti(s[:-1]).split(' ')
        if len(q)==1 and '_dhammā' in q[0] and isnoun(q[0]): return N({'k':'কুশল','a':'অকুশল'}.get(q[0][0]) if not q[0].startswith('aby') else 'অব্যাকৃত')+N(' কি ধর্ম?')
        if len(q)==1 and isnoun(q[0]): return noun(q[0])+'?'
        if len(q)==2 and q[0]=='na' and isnoun(q[1]): return noun(q[1])+N(' নয়?')
        if len(q)==1 or q[0] in('yassa','yo','yattha','yato'): return
        if len(q)==2 and all(isnoun(x) for x in q) and not any(verb(x) for x in q): return noun(q[0])+N(' কি ')+noun(q[1])+'?'
        if len(q)==4 and q[0]==q[2]=='na' and isnoun(q[1]) and isnoun(q[3]) and not verb(q[1]): return N('যা ')+noun(q[1])+N(' নয়, তা কি ')+noun(q[3])+N(' নয়?')
        return
    b=s[:-1]; b=b.replace('kāyikaṃ dukkhaṃ cetasikaṃ dukkhaṃ ','KAYCET '); av=''
    m=re.search(r'avases\w+(?: na)?(?: (\w+))?([\ue001-\ue0ff])',b)
    if m: av=m[2]; b=b.replace(av,'')
    r=f_def2(b)
    if not(r and av): return r
    i=r.index(N('অবশিষ্ট'))+len(N('অবশিষ্ট'))
    if m[1]: x=noun(m[1]); i=r.index(x,i)+len(x); i+=re.match(r'[^ ,।]*',r[i:]).end(); i+=len(N(' নয়')) if r[i:].startswith(N(' নয়')) else 0
    return r[:i]+av+r[i:]
NOUN['KAYCET']=N('কায়িক দুঃখ ও চৈতসিক দুঃখ')
def f_def2(b):
    m=re.fullmatch(r'KAYCET (\w+?)ñceva (\w+)ñca',b)
    if m: return noun('KAYCET')+N(' হলো ')+also(noun(m[1]+'ṃ'))+', '+also(noun(m[2]+'ṃ'))+N('।')
    m=re.fullmatch(r'(\w+) ṭhapetvā avases\w+ (\w+) na (\w+)',b)
    if m and all(isnoun(x) for x in m.groups()): return noun(m[1])+N(' বাদে অবশিষ্ট ')+noun(m[2])+' '+noun(m[3])+N(' নয়।')
    m=re.fullmatch(r'(?:yaṃ|yo|yā) (\w+) (\w+) (?:taṃ|so|sā) (\w+?)(?:ñceva| ceva) (\w+)ñca',b)
    if m and isnoun(m[1]) and isnoun(m[2]): return N('যে ')+noun(m[1])+' '+noun(m[2])+N(', তা ')+also(noun(m[1]))+N(' বটে, ')+also(noun(m[2]))+N(' বটে।')
    m=re.fullmatch(r'avases(?:aṃ|o|ā) (sotaṃ|kāyo|upekkhā) na indriy(?:aṃ|ā)',b)
    if m: return N('অবশিষ্ট ')+noun(m[1])+N(' ইন্দ্রিয় নয়।')
    m=re.fullmatch(r'(\w+) (\w+?)(?:ñceva| ceva) (\w+?)(?:ñca| ca)',b)
    fx=lambda w:w if isnoun(w) else w+'ṃ'
    if m and isnoun(m[1]): return noun(m[1])+' '+also(noun(fx(m[2])))+', '+also(noun(fx(m[3])))+N('।')
    m=re.fullmatch(r'avasesā (\w+) na (\w+)',b)
    if m and isnoun(m[1]) and isnoun(m[2]): return N('অবশিষ্ট ')+noun(m[1])+' '+noun(m[2])+N(' নয়।')
    m=re.fullmatch(r'(\w+?)(?:ñca| ca) (\w+?)(?:ñca| ca) ṭhapetvā avases\w+ na ceva (\w+) na ca (\w+)',b)
    if m: return noun(m[3])+N(' ও ')+noun(m[4])+N(' বাদে অবশিষ্ট যা আছে, তা ')+also(noun(m[3]))+N(' নয়, ')+also(noun(m[4]))+N(' নয়।')
    m=re.fullmatch(r'(\w+) ṭhapetvā avases\w+ (?:(\S+?) )?na (\w+), (\w+)',b)
    if m: return noun(m[1])+N(' বাদে অবশিষ্ট ')+noun(m[2] or m[4])+' '+noun(m[3])+N(' নয়, কিন্তু ')+noun(m[4])+N('।')
    m=re.fullmatch(r'(\w+) ṭhapetvā avases\w+ (\S+), na (\w+)',b)
    if m: return noun(m[1])+N(' বাদে অবশিষ্ট ')+noun(m[2])+N(' হলো ')+noun(m[2])+N(', কিন্তু ')+noun(m[3])+N(' নয়।')
    m=re.fullmatch(r'(.+?) (\w+), na (\w+)',b)
    if m and all(isnoun(x) for x in m[1].split(' ')) and isnoun(m[2]) and isnoun(m[3]) and 'ṭhapetvā' not in b:
        return join([noun(x) for x in m[1].split(' ')])+N(' হলো ')+noun(m[2])+N(', কিন্তু ')+noun(m[3])+N(' নয়।')
    m=re.fullmatch(r'(.+?) na (\w+), (\w+)',b)
    if m and all(isnoun(x) for x in m[1].split(' ')) and isnoun(m[2]) and isnoun(m[3]):
        return join([noun(x) for x in m[1].split(' ')])+' '+noun(m[2])+N(' নয়, কিন্তু ')+noun(m[3])+N('।')
# ------------------------------------------------------------------ chapter 1
Q1={'kusal':'কুশল','akusal':'অকুশল','abyākat':'অব্যাকৃত','nām':'নাম'}
def c1(x):
    """predicate of chapter 1 -> Bengali"""
    x=x.strip(); m=re.fullmatch(r'(\w+mūlena) (na )?(\w+)',x)
    if m: return gen(t(m[1]))+N(' সঙ্গে ')+t(m[3]),bool(m[2])
    if x in('kusalā','akusalā','abyākatā','nāmā','kusalaṃ','akusalaṃ','abyākataṃ','nāmaṃ'): return N(Q1[re.sub(r'(ā|aṃ)$','',x)]),False
    return (t(x) if x in TB else noun(x)),False
def f_ch1(s):
    if s.endswith('?'):
        q=deti(s[:-1])
        m=re.fullmatch(r'ye keci (.+?) dhammā, sabbe te (.+)',q)
        if m: return N('যেসব ধর্ম ')+c1(m[1])[0]+N(', সেসবের সবই কি ')+c1(m[2])[0]+'?'
        m=re.fullmatch(r'ye vā pana (.+?), sabbe te dhammā (.+)',q)
        if m: return N('আর যেসব ')+c1(m[1])[0]+N(', সেসব ধর্মের সবই কি ')+c1(m[2])[0]+'?'
        return
    b=s[:-1]
    m=re.fullmatch(r'(tīṇeva|naveva) (\w+)',b)
    if m: return c1(m[2])[0]+N(' মাত্র '+{'tīṇeva':'তিনটি','naveva':'নয়টি'}[m[1]]+'।')
    m=re.fullmatch(r'avasesā (kusal|akusal|abyākat|nām)ā dhammā na (.+)',b)
    if m: return N('অবশিষ্ট ')+N(Q1[m[1]])+N(' ধর্ম ')+c1(m[2])[0]+N(' নয়।')
    m=re.fullmatch(r'mūlāni yāni ekato uppajjanti (\w+) (\w+) ceva (\w+) ca',b)
    if m: return N('যেসব ')+c1(m[1])[0]+N(' একসঙ্গে উৎপন্ন হয়, সেসব ')+also(t(m[2]))+', '+also(t(m[3]))+N('।')
    m=re.fullmatch(r'avasesā (\w+sahajātā) dhammā (.+?), na ca (\w+)',b)
    if m: return N('অবশিষ্ট যেসব ধর্ম ')+N(re.sub(N(' ধর্ম$'),'',(TB.get(m[1]) or TB[m[1]+' dhammā'])[0][1]))+N(', সেসব ')+c1(m[2])[0]+N(', কিন্তু ')+t(m[3])+N(' নয়।')
    m=re.fullmatch(r'(\w+samuṭṭhānaṃ) rūpaṃ (.+?),? na (\w+)',b)
    if m: return t(m[1])+N(' রূপ ')+c1(m[2])[0]+N(', কিন্তু ')+c1(m[3])[0]+N(' নয়।')
    m=re.fullmatch(r'(kusal|akusal|abyākat|nām)aṃ (.+?)ñceva (\w+)ñca',b)
    if m: return N('যা ')+N(Q1[m[1]])+N(', তা ')+also(c1(m[2]+'ṃ')[0])+', '+also(c1(m[3]+'ṃ')[0])+N('।')
    m=re.fullmatch(r'(ahetukaṃ|sahetukaṃ) (kusal|akusal|abyākat|nām)aṃ (na )?(.+)',b)
    if m:
        x,n=c1(m[4]); return t(m[1])+' '+N(Q1[m[2]])+N(' ধর্ম ')+x+(N(' নয়।') if n or m[3] else N('।'))
# ------------------------------------------------------------------ chapter 7, dhātuvāra
DH={'kāmadhātu':'কামধাতু','rūpadhātu':'রূপধাতু','arūpadhātu':'অরূপধাতু'}
def dh(s,case):
    """«kāmadhātuyā» / «na kāmadhātuṃ na arūpadhātuṃ» -> from / in"""
    xs=re.findall(r'(na )?(kāma|arūpa|rūpa)dhātu(?:yā|ṃ)',s); e={'from':' থেকে','in':'তে'}[case]
    if len(xs)==1 and not xs[0][0]: return DH[xs[0][1]+'dhātu']+e
    b=DH[xs[0][1]+'dhātu']+' নয় এমন ধাতু' if len(xs)==1 else 'ও নয়, '.join(DH[x[1]+'dhātu'] for x in xs)+'ও নয় এমন ধাতু'
    return b+e
D_='(?:na )?(?:kāma|arūpa|rūpa)dhātu(?:yā|ṃ)'
def PERS(b): return N(' ব্যক্তি') if N(' নয়') in N(b) or N('ও নয়') in N(b) else ''
def f_dhatu(s):
    m=re.match(rf'((?:{D_} ?)+?) cutassa ((?:{D_} ?)+?)(?: upapajjantassa (.+)| upapatti ?nāma natthi, heṭṭhā upapajjamāno kāmadhātuṃyeva upapajjati, satteva anusayā anusenti; anusayā bhaṅgā natthi\.)$',s)
    if not m: return
    a=dh(m[1],'from'); r=m[3]; NOB='; বিভাজ্য অনুশয় নেই।'
    if not r: return f'{a} চ্যুত হলে {dh(m[2],"in")} পুনর্জন্ম বলে কিছু নেই, যে নিচে জন্মগ্রহণ করে, সে কামধাতুতেই জন্মগ্রহণ করে, তার সাতটি অনুশয়ই সুপ্ত থাকে'+NOB
    b=dh(m[2],'in')
    if r=='kati anusayā anusenti, kati anusayā nānusenti, kati anusayā bhaṅgā?':
        return f'{a} চ্যুত হয়ে যে{PERS(b)} {b} জন্মগ্রহণ করছে, তার কয়টি অনুশয় সুপ্ত থাকে, কয়টি অনুশয় সুপ্ত থাকে না, কয়টি অনুশয় বিভাজ্য?'
    if r=='satteva anusayā anusenti; anusayā bhaṅgā natthi.': return f'{a} চ্যুত হয়ে যে{PERS(b)} {b} জন্মগ্রহণ করছে, তার সাতটি অনুশয়ই সুপ্ত থাকে'+NOB
    k=re.fullmatch(r'(kassaci \w+ anusayā anusenti(?:, kassaci \w+ anusayā anusenti)*); anusayā bhaṅgā natthi\.',r)
    if k:
        n=[NUM[x] for x in re.findall(r'kassaci (\w+)',k[1])]
        return f'{a} চ্যুত হয়ে যারা {b} জন্মগ্রহণ করছে, তাদের '+', '.join(f'কারও {x}টি অনুশয় সুপ্ত থাকে' for x in n)+NOB
C8={'bhaṅgakkhaṇe cittaṃ':'ভঙ্গক্ষণের চিত্ত','uppādakkhaṇe cittaṃ':'উৎপত্তিক্ষণের চিত্ত','atītaṃ cittaṃ':'অতীত চিত্ত','anāgataṃ cittaṃ':'অনাগত চিত্ত','paccuppannaṃ cittaṃ':'বর্তমান চিত্ত',
 'atītānāgataṃ cittaṃ':'অতীত ও অনাগত চিত্ত','uppādakkhaṇe anāgatañca cittaṃ':'উৎপত্তিক্ষণের ও অনাগত চিত্ত','bhaṅgakkhaṇe anāgatañca cittaṃ':'ভঙ্গক্ষণের ও অনাগত চিত্ত',
 'bhaṅgakkhaṇe atītañca cittaṃ':'ভঙ্গক্ষণের ও অতীত চিত্ত','bhaṅgakkhaṇe':'ভঙ্গক্ষণে','uppādakkhaṇe':'উৎপত্তিক্ষণে'}
def f_c8(s):
    m=re.fullmatch(r'('+'|'.join(sorted(C8,key=len,reverse=True))+r') (.+?)(?:, no ca (?:(tassa )?(taṃ) cittaṃ )?(.+))?\.',s)
    if not m or 'tesaṃ' in s: return
    r=N(C8[m[1]])+' '+seqv(m[2])
    if m[5]: r+=N(', কিন্তু ')+(N('তার ') if m[3] else '')+(N('সেই চিত্ত ') if m[4] else '')+seqv(m[5],True)
    return r+N('।')
def f_break(s):
    """sentences that break off or run on with …pe…"""
    if '…' not in s: return
    m=re.fullmatch(r'(yassa yattha|yassa|yattha|yo)( vā pana)?( yattha)?((?: \w+)*) ?…pe…( \w+)?([.?]?)',s)
    if m:
        r=N(('আর ' if m[2] else '')+{'yassa':'যার','yattha':'যেখানে','yo':'যে','yassa yattha':'যার যেখানে'}[m[1]]+(' যেখানে' if m[3] else ''))
        x=(m[4] or '').strip()
        if x:
            ws=x.split(' '); r+=' '+(pred(x) if verb(ws[-1]) else nlist(ws))
        r+=N('…পে…')
        if m[5]: r+=N(' কি ')+(lambda v:v[1] if v[2] else v[0])(verb(deti(m[5].strip())))
        return r+N({'?':'?','.':'।','':''}[m[6]])
    m=re.fullmatch(r'((?:\w+(?: ṭhapetvā)? ?(?:…pe…|…) ?)+)(na ca (\w+))?\.',s)
    if m:
        r=re.sub(r'(\w+)( ṭhapetvā)?( ?)(…pe…|…)',lambda k:noun(k[1])+(N(' বাদে') if k[2] else '')+k[3]+(N('…পে…') if 'pe' in k[4] else '…'),m[1].strip()) if all(isnoun(w) for w in re.findall(r'(\w+)(?: ṭhapetvā)? ?(?:…pe…|…)',m[1])) else None
        if r: return r+((' '+also(noun(m[3]))+N(' নয়')) if m[2] else '')+N('।')
    if s.endswith('?'):
        ps=re.split(r' ?…pe… ',s[:-1])
        if len(ps)>1:
            try: return N('…পে… ').join(sent(p+'?')[:-1] for p in ps)+'?'
            except Miss: return
    if s.endswith('.'):                              # persons …pe… persons …pe…
        out=[]
        for p in re.split(r'(?<=…pe…) (?=\S)',s[:-1]):
            q=p.endswith('…pe…'); x=re.sub(r' ?…pe…$','',p)
            out.append(half(x)+(N('…পে…') if q else ''))
        return ' '.join(out)+N('।')
def half(x):
    """the start of an answer: persons, persons + tattha, persons + first noun, or a whole clause"""
    for y in('.',):
        try:
            r=f_clause(x+y)
            if r: return r[:-1]
        except Miss: pass
    m=re.fullmatch(r'(.+?)(?: (tesaṃ|tāsaṃ)( tattha)?(?: (?!cavant|upapajjant|parinibbant|taṇhāya)(\w+))?)?(, no ca tesaṃ tattha)?',x)
    if x in('dvinnaṃ puggalānaṃ sabbattha','arahato sabbattha'): return subj_gen(x[:-10])+' '+P7['sabbattha']
    m2=re.fullmatch(r'(.+?) tesaṃ tattha (.+), no ca tesaṃ tattha',x)
    if m2: return f_clause(m2[1]+' tesaṃ tattha '+m2[2]+'.')[:-1]+N(', কিন্তু তাদের সেখানে')
    ws=x.split(' ')
    for k in range(len(ws),0,-1):
        h=' '.join(ws[:k]); rest=ws[k:]
        h2=re.sub(r' (tesaṃ|tāsaṃ)( tattha)?$','',h); there=h.endswith(' tattha')
        try: p=persons(h2)
        except Miss: continue
        if rest and not all(isnoun(w) for w in rest): continue
        return p+(N(' সেখানে') if there else '')+(' '+nlist(rest) if rest else '')
    raise Miss('half «'+x+'»')
FRAMES=[f_break,f_c8,f_dhatu,f_ch1,f_small,f_citta,f_bare,f_navat,f_citta_ans,f_def,f_question,f_clause]
# ------------------------------------------------------------------ lines, headings, files
ROM=re.compile(r'\[[^\]]*\]')
H={}
def heading(h):
    m=re.fullmatch(r'(#+) (.+)',h); a,x=m.groups()
    if x in H: return a+' '+N(H[x])
    r=[]; y=x
    m=re.fullmatch(r'(.+? dhammā) (\(\d+\) \w+)',y)
    if m: return a+' '+tk(m[1])+' '+heading('# '+m[2][:1]+m[2][1:])[2:]
    m=re.fullmatch(r'\((\w+)\) (.+)',y)
    if m:
        l=LAB.get(m[1].lower()) or m[1].translate(DIG); return f'{a} ({l}) '+tk(m[2])
    m=re.fullmatch(r'(\d+) (\w+)',y)
    if m: return a+' '+m[1].translate(DIG)+' '+tk(m[2])
    m=re.fullmatch(r'(\w+) (\d+)\. (\w+)',y)
    if m: return a+' '+tk(m[1])+' '+m[2].translate(DIG)+'. '+tk(m[3])
    m=re.fullmatch(r'([\d-]+)\. (\w+)',y)
    if m: return a+' '+m[1].translate(DIG)+'. '+tk(m[2])
    return a+' '+tk(y)
def tk(x):
    x=x[0].lower()+x[1:]
    if x=='nāmā dhammā': return N('নাম ধর্ম')
    if x in TB: return TB[x][0][1]
    y=x.replace('-','')
    if y in TB: return TB[y][0][1]
    raise Miss('heading «'+x+'»')
FILL='…পে…'
SPLIT=re.compile(r'(?<=[.?]) (?=\S)|(?<=\?) ?(?=\()|(?<=\.) ?(?=\()')
def line(l):
    vs=ROM.findall(l); 
    if vs:
        k=iter(range(len(vs))); l=re.sub(r' ?\[[^\]]*\]',lambda m:chr(0xE001+next(k)),l)
    l=l.replace(' =93 ',' ')                       # B8: a leftover of a quotation mark in ^6-3-118
    for x,y in SLIP: l=re.sub(x,y,l)
    l=re.sub(r'(?<=niranusayo) no ca so tato',', no ca so tato',l)
    low=l[0].lower()+l[1:]
    if low in LINES: return bring(N(LINES[low]),vs)
    m=re.match(r'\((Ka|Kha|Ga|Gha|Ṅa|Ca)\) ',l); lab=''
    if m: lab=f'({LAB[m[1].lower()]}) '; l=l[m.end():]
    if l[0].lower()+l[1:] in LINES: return bring(lab+N(LINES[l[0].lower()+l[1:]]),vs)
    marks=[]
    def nt(m):
        k=re.sub(r'\.$','',m[2].lower()) ; x=NOTES.get(k) or NOTES.get(m[2].lower())
        if not x: return m[0]
        marks.append((' ' if m.start() else '')+'('+N(x)+(N('।') if m[2].endswith('.') else '')+')'+(N('।') if m[3] else '')); return m[1]+' '+chr(0xF100+len(marks)-1)+' '
    l=re.sub(r'()\(((?!Ka\)|Kha\))[^()]+)\)(\.?)',nt,l)
    def mk(m):
        marks.append(m[2]+('…পে…' if m[3] else '…')+(N('।') if m[4] else '')); return m[1]+' '+chr(0xF100+len(marks)-1)+' '
    l=re.sub(r'([?.])( ?)…(?:([Pp]e)…)?(\.?)(?= |$|[^.\s])',mk,l).strip()
    l=re.sub(' +',' ',l); out=''
    lead=''
    if l.startswith('… '): lead='… '; l=l[2:]
    for s in re.split(r'(?<=[.?\uf100-\uf1ff]) (?=\S)| (?=[\uf100-\uf1ff])',l):
        if '\uf100'<=s[0]<='\uf1ff' and len(s)==1: out+=marks[ord(s)-0xF100]; continue
        m=re.fullmatch(r'(.+[^ ]) (\(yatthakaṃ paripuṇṇaṃ kātabbaṃ\))\.',s)
        if m: r=frag(m[1])+' '+N(LINES[m[2]])+N('।')
        elif s[-1] not in '.?…': r=re.sub(N('।$'),'',whole(s+'.'))
        elif s.endswith('…pe…'): r=re.sub(N('।$'),'',whole(s+'.'))
        elif re.fullmatch(r'āmantā ?…pe…\.',s[0].lower()+s[1:]): r='হ্যাঁ'+(' ' if ' …' in s else '')+FILL+N('।')
        else: r=whole(s)
        out+=(' ' if out else '')+r
    return bring(lab+lead+out,vs)
NOTES={}
def whole(s):
    m=re.fullmatch(r'(.+?)( ?)…pe…\.',s)
    if m:
        if m[1][0].lower()+m[1][1:]+'….' in LINES: pass
        try: return frag(m[1])+m[2]+FILL+N('।')
        except Miss: pass
        try: return sent(m[1]+'.')[:-1]+m[2]+FILL+N('।')
        except Miss: pass
    m=re.fullmatch(r'(.+[^.…]|.+\w)….',s) if s.endswith('….') and not s.endswith('pe….') else None
    if m:
        try: return sent(m[1]+'.')[:-1]+N('…।')
        except Miss: pass
    return sent(s)
SLIP=[(r'(?<=uppajjissati)\. Somanassindriyañca uppajjissati\.',' somanassindriyañca uppajjissati.'),(r'uppajjittharūpāyatanañca','uppajjittha rūpāyatanañca'),(r'^(?!.*cittaṃ)(.*?\w) no ca (?=(?:tattha|tato|tesaṃ|so tato) )',r'\1, no ca '),(r'(?<=avijjānusayo ca appahīno), ',' '),(r'(?<=kati anusayā bhaṅgā)\.$','?'),(r'(?<=paṭilabhissanti), (?=ye caññe|asaññasattānaṃ|āpāyikānaṃ)',' '),(r'\bye([\ue001-\ue0ff]) caññe maggaṃ',r'ye caññe\1 maggaṃ'),(r'asaññattā cavant','asaññasattā cavant'),(r'(?<=nirujjhittha), (?=\w+ ca na )',' '),
 (r'(?<=parijānāti), (?=\w+ṃ tadekaṭṭhaṃ)',' '),(r'(?<=uppajjissati), (?=tassa )',' '),(r' ariyāpanne',' apariyāpanne'),(r'bhāvessanti no ca','bhāvessanti, no ca'),(r'(?<=pajahissanti), pañca','. Pañca'),(r'aññindriyañca bhavissanti','aññindriyañca bhāvessanti'),
 (r'pajahanti anāgāmimaggasamaṅgi aññindriyañca bhāvessanti, ','pajahanti. Anāgāmimaggasamaṅgī aññindriyañca bhāvessanti '),(r' \)',')'),(r'dukkhaṃ([\ue001-\ue0ff]?) dukkhasaccaṃ\.(?= Dukkhañca)',r'dukkhaṃ\1, dukkhasaccaṃ.'),(r'(?<=nirujjhatī) ti…','ti…'),(r'\b([Nn])āyatan',lambda m:m[1]+'a āyatan'),(r'nirujjhattha\b','nirujjhittha'),(r'(?<=ṃ na )upapajjissati\b|(?<=ndriyaṃ )upapajjissati\b|(?<=yatanaṃ )upapajjissati\b','uppajjissati'),(r'\btasaṃ tattha','tesaṃ tattha'),
 (r'parinibbāntānaṃ','parinibbantānaṃ'),(r'paṭilabhissānti','paṭilabhissanti'),(r'nirujjhiti\b','nirujjhati'),(r'(?<=uppajjati) no ca tesaṃ',', no ca tesaṃ'),(r'sotāyananti','sotāyatananti'),
 (r'(?<=issati), (?=parinibbantānaṃ)','. '),(r'(?<=uppajjissati) (?=pacchimacittassa)','. '),(r'samaṅgīna tesaṃ','samaṅgīnaṃ tesaṃ'),(r'cavantāna tesaṃ','cavantānaṃ tesaṃ'),
 (r'(?<=ñāṇasampayuttānaṃ )uppajjantīnaṃ','upapajjantīnaṃ'),(r'(?<=purisānaṃ )uppajjantānaṃ','upapajjantānaṃ'),(r'(?<=Yassa vā pana purisindriyaṃ uppajjittha )tattha','tassa'),(r'(?<=yassa vā pana purisindriyaṃ uppajjittha )tattha(?= cakkhu)','tassa'),
 (r'\bjivha ṭhapetvā','jivhaṃ ṭhapetvā'),(r'Cakkhu ca dhātuñca','Cakkhuñca dhātuñca'),(r'(?<=vedanāsu), (?=apariyāpanne)',' '),(r', (?=\w+ñca (?:na )?\w+(?:ti|tha|nti)\.)',' '),
 (r'(?<=arahantānaṃ), ',' '),(r'(saṅkhārakkhandhoti|nirujjhitthāti|na bhāvessatīti|na parijānissatīti)\.','\\1?'),(r'bhāvessati\. So anaññāta','bhāvessati so anaññāta'),(r' \]',']'),(r'\] \)',']'+')'),(r'\] \.','].')]
def frag(x):
    """an opening clause that breaks off: «Yattha rūpakkhandho nirujjhati…pe….»"""
    x=x[0].lower()+x[1:]; m=re.fullmatch(r'(yassa yattha|yattha|yassa|yo) (?!vā pana)(.+)',x)
    if not m: raise Miss('fragment «'+x+'»')
    return N({'yassa yattha':'যার যেখানে','yattha':'যেখানে','yassa':'যার','yo':'যে'}[m[1]])+' '+pred(m[2])
REM={'evamuparipi':'এর পরেও এভাবে','aññehi yamakehi saṃsanditabbaṃ':'অন্য যমকগুলোর সঙ্গে মিলিয়ে দেখা উচিত','evaṃ avasesesu tīsu saccesu':'অবশিষ্ট তিন সত্যেও এভাবে',
 'evaṃ puggalokāsepi nirodhavārepi':'ব্যক্তি-ও-স্থান-অংশে ও নিরোধ পর্বেও এভাবে','puggalokāsavārepi':'ব্যক্তি-ও-স্থান-অংশেও এভাবে','uppādavāre pana pāṭhantaraṃ natthi':'কিন্তু উৎপত্তি পর্বে পাঠভেদ নেই','anusayavārena pana na sameti':'কিন্তু অনুশয় পর্বের সঙ্গে মেলে না'}
def var(v):
    m=re.fullmatch(r'\[([^()]+?) \(([^()]+)\), ([^()]+?) \(([^()]+)\)\]',v)
    if m: return '['+N('পাঠভেদ')+f' ({m[2]}): {m[1]}, ({m[4]}): {m[3]}]'
    m=re.fullmatch(r'\[([^()]+?) \(([^()]+)\) ([^()]+)\]',v)
    if m and m[3] in REM: return '['+N('পাঠভেদ')+f' ({m[2]}): {m[1]}; {N(REM[m[3]])}]'
    m=re.fullmatch(r'\[(.+?) \(([^()]+)\)\]',v)
    if not m: raise Miss('variant '+v)
    return '['+N(VARLAB.get(v,'পাঠভেদ'))+f' ({m[2]}): {m[1]}]'
VARLAB={}
def bring(s,vs):
    for i,v in enumerate(vs):
        c=chr(0xE001+i)
        if s.count(c)!=1: raise Miss(f'variant {v} lost: {s}')
        s=re.sub(' ?'+c,lambda m:' '+var(v),s)
    return N(s)
ID=re.compile(r' (\^[\w-]+)$')
def text(p,misses=None):
    out=[]
    for l in p.split('\n'):
        if not l.strip(): out.append(''); continue
        m=ID.search(l); i=m[0] if m else ''; b=l[:m.start()] if m else l
        try: r=heading(b) if b.startswith('#') else line(b.rstrip())
        except Miss as e:
            if misses is None: raise
            misses.append((i.strip(),str(e),b)); r='<<MISS>> '+b
        out.append(re.sub(N('(সেই একই ব্যক্তি(?:রা)?) (?=কোনো ধাতুর অন্তর্ভুক্ত নয়)'),r'\1, ',r)+i)
    return '\n'.join(out)
# ------------------------------------------------------------------ whole lines (keys: first letter in lower case)
LINES.update({
 'namo tassa bhagavato arahato sammāsambuddhassa':'সেই ভগবান অর্হৎ সম্যকসম্বুদ্ধকে নমস্কার।',
 '(yatthakaṃ paripuṇṇaṃ kātabbaṃ)':'(স্থান-অংশ পরিপূর্ণ করতে হবে)',
})
H.update({'Abhidhammapiṭake':'অভিধর্ম পিটকে','Yamakapāḷi':'যমকপালি'})
