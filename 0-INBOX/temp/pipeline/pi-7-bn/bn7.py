"""Bengali sentence engine for pi-7 (Paṭṭhāna). Words come from the locked termbase, sentence patterns from short-forms.md
(B1 to B9, approved 2026-12-24). A word or a remark that the engine does not know raises Miss: nothing is guessed.

A line is cut at its punctuation; every piece is read from left to right. A run of nouns and adjectives is held back until the
word that governs it (paṭicca, nissāya, vuṭṭhahitvā …) shows which Bengali ending it needs. Bengali keeps the Pāli order,
except that "arises through a condition" becomes: condition, thing, arises."""
import re,sys,unicodedata,pathlib
sys.dont_write_bytecode=True
N=lambda s:unicodedata.normalize('NFC',s)
class Miss(Exception): pass
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent/'work')); import build_tb
VOWEL='ািীুূৃেৈোৌ'
DIG=str.maketrans('0123456789','০১২৩৪৫৬৭৮৯')

# ---------------------------------------------------------------- termbase
def _tb():
    d={}
    for l in N(open('AI_translation/bengali/pi-7-pali-bengali-termbase-plain.md',encoding='utf-8-sig').read()).replace('\r','').split('\n'):
        m=re.match(r'^([^:{]+): \{(.+)\}\s*$',l)
        if m: d[m[1]]=[x.rpartition(': ')[2] for x in re.split(r'; (?=[^;]+: )',m[2])]
    return d
TB=_tb()
CONDS='hetu ārammaṇa adhipati anantara samanantara sahajāta aññamañña nissaya upanissaya purejāta pacchājāta āsevana kamma vipāka āhāra indriya jhāna magga sampayutta vippayutta atthi natthi vigata avigata'.split()
CB={c:TB[c+'paccayo'][0] for c in CONDS}                       # হেতু-প্রত্যয় …
LOCS={(c+'yā' if c[-1] in 'iu' else c[:-1]+'e'):c for c in CONDS}
def neg(w):
    """nahetu…, noatthi… : the negated condition"""
    for p in('na','no'):
        if w.startswith(p): return w[2:]
    return None
def cond(w):
    """hetupaccayā, nahetupaccayena -> হেতু-প্রত্যয়ে, না-হেতু-প্রত্যয়ে"""
    m=re.fullmatch(r'(\w+?)paccay(?:ā|ena)',w)
    if not m: return None
    c=m[1]
    if c in CB: return CB[c]+'ে'
    if neg(c) in CB: return 'না-'+CB[neg(c)]+'ে'
def loc(w):
    if w in LOCS: return CB[LOCS[w]].replace('-প্রত্যয়','')+('তে' if CB[LOCS[w]].replace('-প্রত্যয়','')[-1] in VOWEL else 'ে')
    if neg(w) in LOCS: return 'না-'+loc(neg(w))

# ---------------------------------------------------------------- numbers
CARD={'eka':'এক','dv':'দুই','t':'তিন','catu':'চার','pañca':'পাঁচ','cha':'ছয়','satta':'সাত','aṭṭha':'আট','nava':'নয়','dasa':'দশ'}
NUM={}
for ks,b in(('ekaṃ eko ekā ekassa','এক'),('dve dvinnaṃ dvīsu','দুই'),('tīṇi tayo tisso tiṇṇannaṃ tīsu','তিন'),('cattāri cattāro catasso catunnaṃ catūsu','চার'),
  ('pañca pañcannaṃ pañcasu','পাঁচ'),('cha channaṃ','ছয়'),('satta sattannaṃ','সাত'),('aṭṭha aṭṭhannaṃ','আট'),('nava navannaṃ','নয়'),('dasa','দশ')):
    for k in ks.split(): NUM[k]=N(b)
CNT={'এক':'একটি','দুই':'দুটি','তিন':'তিনটি','চার':'চারটি','পাঁচ':'পাঁচটি','ছয়':'ছয়টি','সাত':'সাতটি','আট':'আটটি','নয়':'নয়টি','দশ':'দশটি'}
CNT={N(k):N(v) for k,v in CNT.items()}
COUNTS={v[0] for k,v in TB.items() if re.search('(?<!ষ্)টি$',v[0]) and not re.search('সৃষ্টি|দৃষ্টি',v[0])}
def count(w):
    if N(w) in('tīṇiyeva','ekaṃyeva','dveyeva'): return 'কেবল '+count(w[:-4])
    if w in NUM: return CNT[NUM[w]]
    if w in('vīsati','chattiṃsa'): return N({'vīsati':'বিশটি','chattiṃsa':'ছত্রিশটি'}[w])
    if w in TB and TB[w][0] in COUNTS: return TB[w][0]
    if re.search('(vīsa|tiṃsa|vīsati|cattālīsa|cattārīsa|paññāsa|saṭṭhi|sattati|asīti|navuti|rasa|dasa)$',w) and w not in TB:
        try: r=ren(w)
        except Miss: return None
        if r in COUNTS: return r

# ---------------------------------------------------------------- Bengali endings
def gen(b):
    if b.endswith('ৎ'): return b[:-1]+'তের'
    if b[-1] in VOWEL: return b+'র'
    if b[-1] in 'অআইঈউঊএঐওঔ': return b+'-এর'
    return b+'ের'
def ke(b): return b+'কে'
def ins(b):
    return b[:-1]+'তে' if b.endswith('ৎ') else b+('তে' if b[-1] in VOWEL else 'ে')
END={'G':gen,'K':ke,'I':ins,'D':lambda b:b}

# ---------------------------------------------------------------- Pāli words
ENDS=['assa','ānaṃ','ena','āya','ussa','ūnaṃ','unaṃ','issa','īnaṃ','ino','iyā','uyā','āni','ehi','esu','aṃ','uṃ','iṃ','o','ā','e','ū','ī','u','i','a']
def clit(w):
    """strip ca, eva, pi : (word, has ca)"""
    if w=='pañca': return w,False
    for a,z in(('ñceva','ṃ'),('ñca','ṃ')):
        if w.endswith(a): return w[:-len(a)]+z,True
    return w,False
def stem(w):
    for e in ENDS:
        if w.endswith(e) and len(w)>len(e)+1: return w[:-len(e)]
    return w
BADREN=re.compile('(করে|হয়|হবে|দেয়|দিয়ে|দেখে|জানে|হলে|থেকে|দ্বারা|সদৃশ|প্রত্যয়ে|(?<!ষ্)টি)$')
STEM={}
for k,v in TB.items():
    k2,_=clit(k)
    if k in LOCS or neg(k) in LOCS or cond(k) or BADREN.search(v[0]) or k in NUM: continue
    STEM.setdefault(stem(k2),{}).setdefault(v[0],0); STEM[stem(k2)][v[0]]+=1
EXTRA={N(k):N(v) for k,v in {'abhijjhākāyagantho':'অভিধ্যা-কায়গ্রন্থি','namaggādhipati':'মার্গ-অধিপতি নয় এমন','nīvaraṇiyā':'নীবরণীয়','saññojaniyā':'সংযোজনীয়','upādāniyā':'উপাদানীয়','ubhayaṃ':'উভয়','anupādāniyo':'অনুপাদানীয়','anupādāniye':'অনুপাদানীয়','anupādāniyā':'অনুপাদানীয়','anupādāniyassa':'অনুপাদানীয়','anīvaraṇiyo':'অনীবরণীয়','anīvaraṇiyassa':'অনীবরণীয়','asaññojaniyassa':'অসংযোজনীয়','asaññojaniye':'অসংযোজনীয়','asaññojaniyā':'অসংযোজনীয়','nibbānapaccavekkhaṇaṃ':'নির্বাণের প্রত্যবেক্ষণ','dibbacakkhupaccavekkhaṇaṃ':'দিব্যচক্ষুর প্রত্যবেক্ষণ','dibbasotadhātupaccavekkhaṇaṃ':'দিব্য শ্রোত্রধাতুর প্রত্যবেক্ষণ','niruttipaṭisambhidāya':'নিরুক্তি-প্রতিসম্ভিদা','paṭibhānapaṭisambhidāya':'প্রতিভান-প্রতিসম্ভিদা','atthapaṭisambhidāya':'অর্থ-প্রতিসম্ভিদা','dukkhānupassanā':'দুঃখ-অনুদর্শন','dukkhānupassanāya':'দুঃখ-অনুদর্শন','anattānupassanā':'অনাত্মা-অনুদর্শন','anattānupassanāya':'অনাত্মা-অনুদর্শন','anupādāniyaṃ':'অনুপাদানীয়','asaññojaniyaṃ':'অসংযোজনীয়','asaññojaniyo':'অসংযোজনীয়',
 'naasaññojaniyaṃ':'অসংযোজনীয় নয় এমন','naasaññojaniyo':'অসংযোজনীয় নয় এমন','anīvaraṇiyaṃ':'অনীবরণীয়','phalapaccavekkhaṇaṃ':'ফলের প্রত্যবেক্ষণ','nevasaññānāsaññāyatanapaccavekkhaṇaṃ':'নৈবসংজ্ঞা-নাসংজ্ঞা-আয়তনের প্রত্যবেক্ষণ','anāgataṃsañāṇapaccavekkhaṇaṃ':'অনাগত-জ্ঞানের প্রত্যবেক্ষণ',
 'ākiñcaññāyatanakiriyaṃ':'আকিঞ্চন-আয়তন-ক্রিয়া','ākāsānañcāyatanakiriyaṃ':'আকাশ-অনন্ত-আয়তন-ক্রিয়া','chandarāgo':'ছন্দরাগ','chandarāgassa':'ছন্দরাগ','upādānavippayuttakānaṃ':'উপাদান-বিপ্রযুক্ত','vippayuttakā':'বিপ্রযুক্ত','aniyatamicchādiṭṭhi':'অনিয়ত মিথ্যাদৃষ্টি','vicāramattassa':'বিচারমাত্র',
 'issāsaññojanaṃ':'ঈর্ষা-সংযোজন','macchariyasaññojanaṃ':'মাৎসর্য-সংযোজন','kukkuccanīvaraṇaṃ':'কৌকৃত্য-নীবরণ','sīlabbatupādānaṃ':'শীলব্রত-উপাদান','dhammapaṭisambhidāya':'ধর্ম-প্রতিসম্ভিদা','vibhaṅgo':'বিভঙ্গ','nanevāsekkhanāsekkhaṃ':'“শৈক্ষ্যও নয় অশৈক্ষ্যও নয়” নয় এমন','cittaṃ':'চিত্ত',
 'naabyākatānaṃ':'অব্যাকৃত নয় এমন','tassa':'তা','taṃ':'তা','tesaṃ':'তা','sabbe':'সব','nāmarūpaṃ':'নাম-রূপ','vuṭṭhānassa':'ব্যুত্থান','hetū':'হেতু','hetu':'হেতু','hetuṃ':'হেতু','hetussa':'হেতু','hetūnaṃ':'হেতু',
 'vipāko':'বিপাক','imesaṃ':'এই','kiriyaṃ':'ক্রিয়া','pisuṇāya':'পিশুন','pharusāya':'কর্কশ','vatthu':'বস্তু','vatthussa':'বস্তু','kaṭattā':'কৃতকর্মজাত','jhānā':'ধ্যান','rūpaṃ':'রূপ','sampayuttakā':'সম্প্রযুক্ত',
 'micchādiṭṭhi':'মিথ্যাদৃষ্টি','micchādiṭṭhiyā':'মিথ্যাদৃষ্টি','ākiñcaññāyatanakusalaṃ':'আকিঞ্চন-আয়তন-কুশল','chandādhipati':'ছন্দ-অধিপতি','vipākābyākatakiriyābyākatādhipati':'বিপাক-অব্যাকৃত বা ক্রিয়া-অব্যাকৃত অধিপতি','vīriyādhipati':'বীর্য-অধিপতি','vīmaṃsādhipati':'মীমাংসা-অধিপতি',
 'dibbāya':'দিব্য','cittena':'চিত্ত','jhāne':'ধ্যান','magge':'মার্গ','kamme':'কর্ম','āhāre':'আহার','utu':'ঋতু','dhātu':'ধাতু','nahetu':'হেতু নয় এমন','nahetussa':'হেতু নয় এমন',
 'nanahetu':'“হেতু নয়” নয় এমন','nanahetuṃ':'“হেতু নয়” নয় এমন','nanahetussa':'“হেতু নয়” নয় এমন'}.items()}
SENSE={N(k):N(v) for k,v in {'cakkhu':'চক্ষু','sota':'শ্রোত্র','ghāna':'ঘ্রাণ','ghāṇa':'ঘ্রাণ','jivhā':'জিহ্বা','kāya':'কায়','mano':'মনো','viññāṇa':'বিজ্ঞান'}.items()}
SENSE1={N(k):N(v) for k,v in {'jivh':'জিহ্বা','ghān':'ঘ্রাণ','sot':'শ্রোত্র','cakkh':'চক্ষু','kāy':'কায়'}.items()}
WITH={N(k):N(v) for k,v in {'hetu':'হেতু','chanda':'ছন্দ','vīriya':'বীর্য','citta':'চিত্ত','vīmaṃsa':'মীমাংসা','jhāna':'ধ্যান','magga':'মার্গ'}.items()}
def form(w):
    if w.endswith('paccavekkhaṇaṃ'): return gen(ren(w[:-14]+'ṃ'))+N(' প্রত্যবেক্ষণ')
    """a form that is not in the termbase itself: built from the locked stems"""
    m=re.fullmatch(r'(hetu|chanda|vīriya|citta|vīmaṃsa|jhāna|magga)sampayuttak\w+',w)
    if m: return gen(WITH[m[1]])+' সঙ্গে সম্প্রযুক্ত'
    if re.fullmatch(r'kāmāsav(o|ā|aṃ|e|assa|ānaṃ|ena)',w): return N('কামাসব')      # as in pi-1 to pi-6
    if w.startswith('taṃsamuṭṭhān'): return N('তা থেকে সমুত্থিত')
    m=re.fullmatch(r'(ghāna|ghāṇa|jivhā|cakkhu|sota|kāya)viññāṇadhātu\w*',w)
    if m: return SENSE[m[1]]+'-'+N('বিজ্ঞানধাতু')
    m=re.fullmatch(r'(jivh|ghān|sot|cakkh|kāy)(āyatan|indriy)aṃ',w)
    if m: return SENSE1[m[1]]+'-'+N({'āyatan':'আয়তন','indriy':'ইন্দ্রিয়'}[m[2]])
    m=re.fullmatch(r'(?:na)?hetu(ka)?ṃ',w) and None
    if w.startswith(('rūpin','rūpīn')): return N('রূপী')
    if w.startswith('samanantaraniruddh'): return N('ঠিক আগে নিরুদ্ধ')
    if w.startswith('samanantaravigat'): return N('ঠিক আগে বিগত')
    if w.startswith('paṭuppann'): return N('বর্তমান')
    if w.startswith('nanevācayagām'): return '“'+N('আচয়গামীও নয় অপচয়গামীও নয়')+'” '+N('নয় এমন')
    m=re.fullmatch(r'navipāk(?:o|ā|aṃ|e|assa|ānaṃ)',w)
    if m: return N('বিপাক নয় এমন')
    return build_tb.ren(w)
def ren(w):
    """base form of a noun or adjective"""
    w,_=clit(w)
    if w in EXTRA: r=EXTRA[w]
    elif w in TB and not(w in LOCS or neg(w) in LOCS or w in NUM) and not BADREN.search(TB[w][0]): r=TB[w][0]
    else:
        c=STEM.get(stem(w)) or {}
        if len(c)==1: r=next(iter(c))
        else:
            r=form(w)
            if not r: raise Miss(f'word «{w}»'+(': '+' / '.join(c) if c else ''))
    m=re.fullmatch('(“.+”) এমন নয়',r)                              # two negatives: “X নয়” নয় এমন
    if m: return m[1]+' নয় এমন'
    r=re.sub(N('(ও নয় \\S+ও নয়)-(?=অধিপতি|চিত্তসমঙ্গী)'),r'\1 এমন ',r)
    return r+' এমন' if re.search(N('ও নয় \\S+ও নয়$'),r) else r            # nevasekkhanāsekkho : X-ও নয় Y-ও নয় এমন
GEND=re.compile(r'(gāmiyā|assa|ānaṃ|ussa|ūnaṃ|unaṃ|issa|īnaṃ|āya|(?:samāpatt|diṭṭh|pīt|uppatt|pavatt)iyā|dhātuyā|(?:^dvi|^ti|^catu|^pañca|^cha|^satta|^aṭṭha|^nava)(?:n|ṇ)?(?:n|ṇ)aṃ|^tiṇṇannaṃ|arahato)$')
ANSTEM=re.compile(r'^(vedanaṃ|(?:na)*hīnaṃ|mānaṃ|ghānaṃ|yānaṃ|ṭhānaṃ|nibbānaṃ|vodānaṃ|paṭibhānaṃ|\w*jhānaṃ|\w*paṭṭhānaṃ|\w*samuṭṭhānaṃ|vuṭṭhānaṃ|(?:\w*ā)?dānaṃ|padhānaṃ)$')      # a neuter in -ānaṃ: not a genitive
def case(w):
    w,_=clit(w)
    if w in('kaṭattā','bahiddhā','nabahiddhā','nanabahiddhā') or re.fullmatch('(?:na|no|nano|nana)?upādā',w): return None                              # kaṭattā rūpānaṃ: any case
    if w in('sekkhāya','tassa','imesaṃ','imassa','tesaṃ'): return 'G'
    if ANSTEM.search(w): return 'D'
    if GEND.search(w) and w not in('ekaṃ','sabbaṃ'): return 'G'
    if w.endswith('ena'): return 'I'
    return 'D'

# ---------------------------------------------------------------- adjectives of more than one word
class A:
    """an adjective already in Bengali"""
    def __init__(s,b,c,ca=False): s.b,s.c,s.ca=b,c,ca
def body(b): return b[:-4].rstrip() if b.endswith(' এমন') else b
W=r'[^\s]+'
FEEL={'sukhāya vedanāya':'সুখ বেদনা','dukkhāya vedanāya':'দুঃখ বেদনা','adukkhamasukhāya vedanāya':'অদুঃখ-অসুখ বেদনা'}
for _k,_b in list(FEEL.items()): FEEL['na'+_k]='–'+_b
def one(w):
    b=ren(w); return b
NNEG={'nanadassanena':'দর্শন দ্বারা পরিত্যাজ্য','nanabhāvanāya':'ভাবনা দ্বারা পরিত্যাজ্য'}
def merge(ws):
    """join the words of a many-word category name into one A"""
    ws=[y for w in ws for y in ([A('হেতু নয় এমন',case(w)),w[6:]] if isinstance(w,str) and re.match('nahetu(?:sahetuk|ahetuk)',w) else [w])]      # nahetusahetukassa : not a cause, with a cause
    out=[]; i=0; n=len(ws)
    while i<n:
        if isinstance(ws[i],A): out.append(ws[i]); i+=1; continue
        two=' '.join(x if isinstance(x,str) else '' for x in ws[i:i+2]); rest=ws[i+2] if i+2<n and isinstance(ws[i+2],str) else ''
        if two in FEEL and re.match(r'sampayutt|vippayutt',rest):
            x,ca=clit(rest); b=FEEL[two]
            if b[0]=='–':                                         # nasukhāya vedanāya sampayutta
                out.append(A(gen(b[1:])+' সঙ্গে সম্প্রযুক্ত নয় এমন' if x.startswith('samp') else b[1:]+' থেকে বিপ্রযুক্ত নয় এমন',case(x),ca)); i+=3; continue
            if x.endswith('cittasamaṅgissa'): out.append(A(gen(b)+' সঙ্গে সম্প্রযুক্ত-চিত্তসমঙ্গী','G',ca)); out[-1].noun=True
            elif x.endswith('ādhipati'): out.append(A(gen(b)+' সঙ্গে সম্প্রযুক্ত অধিপতি','D',ca)); out[-1].noun=True
            else: out.append(A((gen(b)+' সঙ্গে সম্প্রযুক্ত') if x.startswith('samp') else b+' থেকে বিপ্রযুক্ত',case(x),ca))
            i+=3; continue
        nx=ws[i+1] if i+1<n and isinstance(ws[i+1],str) else ''
        if ws[i] in('dassanena','bhāvanāya') and nx.endswith('cittasamaṅgissa'):
            x,ca=clit(nx); out.append(A(('দর্শন' if ws[i][0]=='d' else 'ভাবনা')+' দ্বারা পরিত্যাজ্য'+('-হেতুক' if 'hetuk' in x else '')+' চিত্তযুক্ত ব্যক্তি','G',ca)); out[-1].noun=True; i+=2; continue
        if ws[i]=='nevadassanena' and nx=='nabhāvanāya' and rest.endswith('cittasamaṅgissa'):
            x,ca=clit(rest); out.append(A('দর্শন দ্বারাও ভাবনা দ্বারাও পরিত্যাজ্য'+('-হেতুক' if 'hetuk' in x else '')+' নয় এমন চিত্তযুক্ত ব্যক্তি','G',ca)); out[-1].noun=True; i+=3; continue
        h=(lambda x:'-হেতুক' if 'hetuk' in x else '')
        if ws[i] in('dassanena','bhāvanāya','nadassanena','nabhāvanāya') and nx.startswith('pahātabb'):
            x,ca=clit(nx); b=('দর্শন' if 'dass' in ws[i] else 'ভাবনা')+' দ্বারা পরিত্যাজ্য'+h(x)+(' নয় এমন' if ws[i][0]=='n' else '')
            out.append(A(b,case(x),ca)); i+=2; continue
        if ws[i] in NNEG and nx.startswith('pahātabb'):
            x,ca=clit(nx); out.append(A('“'+NNEG[ws[i]]+h(x)+' নয়” নয় এমন',case(x),ca)); i+=2; continue
        if ws[i]=='nanevadassanena' and nx=='nabhāvanāya' and rest.startswith('pahātabb'):
            x,ca=clit(rest); out.append(A('“দর্শন দ্বারাও ভাবনা দ্বারাও পরিত্যাজ্য'+h(x)+' নয়” নয় এমন',case(x),ca)); i+=3; continue
        if ws[i] in('kenaci','nakenaci') and nx.startswith('naviññeyy'):
            x,ca=clit(nx); b='কোনো একটির দ্বারা জ্ঞাতব্য নয় এমন' if ws[i]=='kenaci' else '“কোনো একটির দ্বারা জ্ঞাতব্য নয়” নয় এমন'
            out.append(A(b,case(x),ca)); i+=2; continue
        if ws[i]=='nevadassanena' and nx=='nabhāvanāya' and rest.startswith('pahātabb'):
            x,ca=clit(rest); out.append(A('দর্শন দ্বারাও ভাবনা দ্বারাও পরিত্যাজ্য'+h(x)+' নয় এমন',case(x),ca)); i+=3; continue
        if ws[i] in('kenaci','nakenaci','nanakenaci') and nx.startswith('viññeyy'):
            x,ca=clit(nx); b='কোনো একটির দ্বারা জ্ঞাতব্য'
            b={'k':b,'n':b+' নয় এমন'}[ws[i][0]] if ws[i]!='nanakenaci' else '“'+b+' নয়” নয় এমন'
            out.append(A(b,case(x),ca)); i+=2; continue
        x,ce=clit(ws[i])
        j=i+1
        if ws[i].endswith('ñceva') or nx=='ceva':
            j=i+1 if ws[i].endswith('ñceva') else i+2
            r=ws[j:]
            if r[:2] in(['na','ca'],['no','ca']):                   # X ceva na ca Y
                y,ca=clit(r[2]); b=f'{one(x)} কিন্তু {one(y)} নয় এমন'; out.append(A(b,case(x),ca)); out[-1].pair=True; i=j+3; continue
            y,ca=clit(r[0]); k=j+1
            if not ca and r[1:2]==['ca']: k+=1
            p,q=one(x),one(y)
            if p.endswith(' নয় এমন') and q.endswith(' নয় এমন'): b=f'{body(p)} এবং {q}'
            elif q.endswith(' নয় এমন'): b=f'{p} কিন্তু {q}'
            elif p.endswith(' নয় এমন'): b=f'{body(p)} এবং {q}ও এমন'
            else: b=f'{p} এবং {q}ও এমন'
            out.append(A(b,case(x))); out[-1].pair=True; i=k; continue
        out.append(ws[i]); i+=1
    return out

# ---------------------------------------------------------------- noun phrases
HEAD=re.compile(r'^(dhamm|khandh|rūp|mahābhūt|vatth|cittasamuṭṭhān(?=x)|citt(?!asam|acet)|jhān|magg|hetu$|hetū|hetuṃ$|hetussa$|kāy|āhār|indriy|cetan|dhātu|ñāṇ|kamm|vedan|pañh|sukh(?!as)|dukkh|vācā)')
RUPA=re.compile(r'(rūpaṃ|rūpānaṃ|rūpe)$')
ALT=[{'বিপাক-অব্যাকৃত','ক্রিয়া-অব্যাকৃত'},{'সন্দেহসহগত','ঔদ্ধত্যসহগত'},{'অকুশল','অব্যাকৃত'},{'কুশল','অব্যাকৃত'},{'অহেতুক-বিপাক-অব্যাকৃত','ক্রিয়া-অব্যাকৃত'}]
ALT=[{N(x) for x in s} for s in ALT]
MID='\ue1ff'                                                    # the number goes here: after «… দ্বারা পরিত্যাজ্য», «… নয় এমন», before one-word adjectives
def setnum(x,nn,noun):
    x=x.replace(MID,(' ' if x[0]!=MID and (nn or not x.endswith(MID)) else '')+nn) if MID in x else nn+x
    x=x.rstrip()
    if noun and noun!=N('ধর্ম') and x.endswith(N('-ধর্ম')): x=x[:-len(N('-ধর্ম'))]
    return x
def adjs(a,dh):
    """adjectives of one noun, in Bengali order: what it is not, then what it is"""
    out=[]; i=0
    a=list(a)
    for x in ALT:
        for i in range(len(a)-1):
            if a[i]!=a[i+1] and {a[i],a[i+1]}==x: a[i:i+2]=[a[i]+' বা '+a[i+1]]; break
    if N('দৌর্মনস্যসহগত') in a and N('সন্দেহসহগত বা ঔদ্ধত্যসহগত') in a: a.remove(N('সন্দেহসহগত বা ঔদ্ধত্যসহগত')); a[a.index(N('দৌর্মনস্যসহগত'))]=N('দৌর্মনস্যসহগত, সন্দেহসহগত বা ঔদ্ধত্যসহগত')
    no=[x for x in a if x.endswith(' এমন')]; yes=[x for x in a if not x.endswith(' এমন')]
    many=[x for x in yes if re.search(N(' দ্বারা | দ্বারাও | সঙ্গে | থেকে |এমন$|^(?:চার|পাঁচ|দুই|তিন) '),x) and not re.search(N(' বা '),x) or N(' ও ') in x and len(yes)==1]; yes=[x for x in yes if x not in many]
    s=[]
    if no:
        ps=[y for x in no for y in (body(x).split(' এবং ') if body(x).endswith('নয়') and 'কিন্তু' not in x else [body(x)])] if len(no)>1 else [body(no[0])]
        s.append((', '.join(ps[:-1])+' এবং '+ps[-1] if len(ps)>1 else ps[0])+' এমন')
    if s and not many:                                              # পরবর্তী পরবর্তী চিত্ত নয় এমন স্কন্ধ
        lead=[x for x in yes if x in(N('পূর্ববর্তী'),N('পরবর্তী'),N('পূর্ববর্তী পূর্ববর্তী'),N('পরবর্তী পরবর্তী'))]; yes=[x for x in yes if x not in lead]; s=lead+s
    if s and many: s=[' '.join(many)+N(' কিন্তু ')+s[0]]; many=[]      # sukhāya vedanāya sampayuttaṃ nahetuṃ : … সম্প্রযুক্ত এবং হেতু নয় এমন
    return ' '.join(s+many)+(MID if s+many else '')+' '.join(yes)
def joined(xs):
    return xs[0] if len(xs)==1 else ', '.join(xs[:-1])+(' এবং ' if ' ও ' in xs[-1] or xs[0]==N('বস্তু') and N(' নয় এমন ') in xs[-1] else ' ও ')+xs[-1]
def isadj(w):
    """can w stand before another word as its adjective?"""
    if isinstance(w,A): return not getattr(w,'noun',False)
    return False
ADJ=re.compile(r'^(?:na(?:na|no)?|no)?(?:nānākkhaṇik|vippayuttak|kusal|akusal|abyākat|vipākābyākat|kiriyābyākat|vipāk(?:o|ā|aṃ|ānaṃ|assa|e|ehi|esu)$|bahiddhā$|(?:na|no|nano|nana)?upādā$|sahajāt(?:ā|o|aṃ|e|assa|ānaṃ)$|idaṃsaccābhinives|nahetū$|nahetūnaṃ$|nahetūhi$|cittasamuṭṭhān|kaṭattā$|āhārasamuṭṭhān|utusamuṭṭhān|bāhir|sampayuttak|taṃsampayuttak|taṃsamuṭṭhān|hetusampayuttak|chandasampayuttak|vīriyasampayuttak|cittasampayuttak|vīmaṃsasampayuttak|jhānasampayuttak|maggasampayuttak'
 r'|ahetuk|sahetuk|hetu$|hetuṃ$|hetussa$|arūp(?:ino|īnaṃ)|rūp(?:ino|īnaṃ)|purim|pacchim|purejāt|pacchājāt|imass|imes|sabb|cittacetasik|\w*sahagat|\w*upādāniy|\w*saṃkilesik|\w*savicār|\w*vicāramatt|\w+aavicār|\w*āsav(?=x)|sāsav|noāsav|nanoāsav|niyat(?!am)|aniyat|\w*sappaṭigh|\w*appaṭigh|saraṇ|araṇ|\w*sauttar|\w*anuttar|nasaraṇ|naaraṇ'
 r'|paṭham|dutiy|tatiy|catutth|kāyik|dibb|anuppann|uppann|duṭṭh|pariyiṭṭhim|pahīn|vikkhambhit|samudāciṇṇ|micchattaniyat|samanantaraniruddh|samanantaravigat|paṭuppann|\w*vipākadhammadhamm|\w*cittasaṃsaṭṭh|pisuṇāya|pharusāya|kabaḷīkār|avases|sekkhāya)')
ADJS=set(N(open('0-INBOX/temp/pipeline/pi-7-bn/work/adjstems.txt',encoding='utf-8').read()).split())   # every group name that stands before dhamma
def inA(x):
    if re.fullmatch('(āsav|kiles|saññojan|nīvaraṇ|ganth|citt|parāmās|upādān|ogh|yog)(o|ā|aṃ|e|assa|ānaṃ|āni)',x): return False
    for e in ENDS:
        if x.endswith(e):
            y=x[:-len(e)]
            if y in ADJS or y[-2:]=='ak' and y[:-2] in ADJS: return True
    return False
def isA(x): return bool(ADJ.match(x)) or inA(x) or bool(re.fullmatch('diṭṭhigata(?:vippa|sampa)yutt(?:o|ā|aṃ|e|assa|ānaṃ|ak\\w+)|ubhayaṃ',x)) or bool(re.fullmatch('(?:na(?:na|no|a)?)?a?rūp(?:ī|iṃ|issa|ino|īnaṃ|īsu)',x))
def np(ws,each='D'):
    """words of one case -> Bengali without an ending"""
    ws=merge(ws); groups=[]; cur=[]; num=None; coord=[]; parts=[]; haspair=False
    def close(noun,ca):
        nonlocal cur,num,coord
        if noun==N('ধর্ম') and cur and len(coord)==2 and coord[1]==[coord[0][0]+N(' নয় এমন')]: coord=[c+cur for c in coord]; cur=[]      # nīvaraṇañca nonīvaraṇañca akusalaṃ dhammaṃ
        g=[adjs(c,noun) for c in coord+([cur] if cur or not coord else [])]
        nn=(num+' ' if num else '')
        if noun is None:
            parts.extend(setnum(x,nn,None) for x in g)
        else:
            for x in g:
                x=setnum(x,nn,noun) if x else nn.rstrip()
                parts.append(x if x.endswith(N('-ধর্ম')) and noun==N('ধর্ম') else (x+' ' if x else '')+noun)
        cur=[]; num=None; coord=[]
    i=0
    while i<len(ws):
        w=ws[i]
        if w in('ca','vā'):
            if cur: coord.append(cur); cur=[]
            i+=1; continue
        if isinstance(w,A):
            if getattr(w,'noun',False): cur2=w.b; close(cur2,w.ca)
            else:
                if haspair and getattr(w,'pair',False) and cur: coord.append(cur); cur=[]      # hetu ceva sahetuko ca | sahetuko ceva na ca hetu ca : two states
                haspair=getattr(w,'pair',False); cur.append(w.b)
                if w.ca and N('জ্ঞাতব্য') in w.b and any(isinstance(y,str) and y.startswith('khandh') for y in ws[i+1:]): i+=1; continue      # kenaci viññeyyā ca kenaci naviññeyyā ca tayo khandhā : the same three
                if w.ca and getattr(w,'pair',False) and i+2<len(ws) and isinstance(ws[i+1],str) and clit(ws[i+1])[1] and isA(clit(ws[i+1])[0]): i+=1; continue      # hetuñceva sahetukañca kusalañca | sahetukañceva na ca hetuṃ kusalañca
                if w.ca: coord.append(cur); cur=[]; haspair=False
                if getattr(w,'pair',False) and cur and i+2<len(ws) and isinstance(ws[i+1],str) and not clit(ws[i+1])[1] and isA(ws[i+1]) and getattr(ws[i+2],'pair',False): coord.append(cur); cur=[]; haspair=False      # kusalaṃ sāsavañceva no ca āsavañca | abyākataṃ sāsavañceva …
            i+=1; continue
        x,ca=clit(w)
        if x in NUM: num=NUM[x]; i+=1; continue
        nxt=ws[i+1] if i+1<len(ws) else None
        more=any(y not in('ca','vā') for y in ws[i+1:])
        noun=x in('hetu','hetuṃ','hetussa') and nxt!='adhipati' and not dh_ahead(ws[i:]) or ca and x.startswith('kusalākusal')
        if isA(x) and more and not noun and (ca or nxt=='ca') and not dh_ahead(ws[i+1:]):
            j=i+1 if ca else i+2; y,yca=clit(ws[j]) if j<len(ws) and isinstance(ws[j],str) else ('',False)
            if y and isA(y) and (yca or ws[j+1:j+2]==['ca']) and any(z!='ca' for z in ws[j+1:]):      # sappaṭighañca appaṭighañca rūpaṃ : two adjectives of one noun
                L=[ren(x),ren(y)]; i=j+1 if yca else j+2
                while i<len(ws) and isinstance(ws[i],str) and isA(clit(ws[i])[0]) and (clit(ws[i])[1] or ws[i+1:i+2]==['ca']) and any(z!='ca' for z in ws[i+1:]):
                    L.append(ren(ws[i])); i+=1 if clit(ws[i])[1] else 2
                last=[L.pop()] if len(L)>2 and L[-1] in(N('চিত্তসমুত্থান'),N('কৃতকর্মজাত')) else []      # sanidassanañca anidassanañca cittasamuṭṭhānañca rūpaṃ : one matter
                cur+=[', '.join(L[:-1])+' ও '+L[-1]]+last; continue
        catn=bool(re.fullmatch('(?:āsav|kiles|saññojan|nīvaraṇ|ganth|citt|parāmās|upādān|ogh|yog)(?:o|ā|aṃ|assa)|hetū',x)) and (ca or nxt=='ca') and more and dh_ca(ws[i+1:],x)      # cittañca nocittañca dhammaṃ : both are dhamma
        if not ca and re.fullmatch('(?:āsav|kiles|saññojan|nīvaraṇ|ganth|citt|parāmās|upādān|ogh|yog)(?:o|aṃ|assa)',x) and isinstance(nxt,str) and (clit(nxt)[1] or ws[i+2:i+3]==['ca']) and isA(clit(nxt)[0]) and dh_ca(ws[i+1:],x): catn=True      # citto kusalo ca nocitto kusalo ca dhammā
        if not ca and isinstance(nxt,str) and re.fullmatch('(?:āsav|kiles|saññojan|nīvaraṇ|ganth|parāmās|upādān|ogh|yog)(?:ā|e|ānaṃ|aṃ|assa)',x) and re.fullmatch('hetū|hetūnaṃ|khandhā|khandhe|khandhānaṃ',nxt) or nxt=='maggaṅgāni' and x in('parāmāsāni','upādānāni') or isinstance(nxt,str) and nxt.startswith('kāyaganth') and x.startswith('sīlabbataparāmās'): catn=True      # ganthā hetū : the causes that are ties
        if (isA(x) or catn or dh_near(ws[i+1:],x)) and more and not noun:
            if ca and not dh_ahead(ws[i+1:]) and any(not isA(clit(y)[0]) if isinstance(y,str) else getattr(y,'noun',False) for y in ws[i+1:] if y!='ca'):                         # cittasamuṭṭhānañca rūpaṃ : "and", not two names of one noun
                cur.append(ren(x)); i+=1; continue
            cur.append(ren(x))
            if ca: coord.append(cur); cur=[]
            elif nxt=='ca' and not dh_ahead(ws[i+2:]) and any(not isA(clit(y)[0]) if isinstance(y,str) else getattr(y,'noun',False) for y in ws[i+2:] if y!='ca'): i+=2; continue
            i+=1; continue
        if isA(x) and coord and not more:                          # micchattaniyatassa ca aniyatassa ca : two names, no noun
            cur.append(ren(x)); i+=1; continue
        r=ren(x)
        if 'dhammadhamm' in x and r.endswith(' এমন'): cur.append(r); close(N('ধর্ম'),ca)
        else: close(r,ca)
        i+=1
        if i<len(ws) and ws[i]=='ca': i+=1
    if cur or coord: close(N('ধর্ম') if any(isinstance(w,str) and re.match('(?:na)?neva\\w+dhammadhamm',w) for w in ws) else None,False)
    if num and not parts: return CNT[num]
    if num and len(parts)==1 and isinstance(ws[-1],str) and ws[-1] in NUM: return parts[0]+' '+CNT[num]
    if num: raise Miss('number left over: '+' '.join(map(str,ws)))
    return joined([END[each](x) for x in parts[:-1]]+parts[-1:])
DHEND={'dhammo':'o','dhammaṃ':'ṃ','dhammassa':'ssa','dhammā':'ā','dhammānaṃ':'ānaṃ','dhamme':'e'}
def dh_near(r,x=''):
    """nothing but adjectives up to the noun dhamma, with x in the same case and number: x is an adjective too"""
    for w in r:
        if isinstance(w,A):
            if getattr(w,'noun',False): return False
            continue
        if w.startswith('dhamm'):
            e=DHEND.get(clit(w)[0]); return bool(e and (x.endswith(e) or e=='o' and x.endswith(('ī','ū','u'))) and not(e=='ṃ' and x.endswith('ānaṃ') and not ANSTEM.search(x)))
        if w=='ca' or clit(w)[1]: return False
        if isA(w) or not HEAD.match(w): continue
        return False
    return False
def dh_ca(r,x):
    for w in r:
        if w=='ca' or isinstance(w,A): continue
        y=clit(w)[0]
        if y.startswith('dhamm') and x=='hetū': return y=='dhammā'
        if y.startswith('dhamm'): return bool({'o':'o','ā':'ā','ṃ':'ṃ','a':'a'}.get(x[-1])==y[-1] or x[-1] in 'oā' and y in('dhammo','dhammā'))
        if not isA(y) and not re.match('(?:no|na|nano|nana)?(?:āsav|kiles|saññojan|nīvaraṇ|ganth|citt|parāmās|upādān|ogh|yog)',y): return False
    return False
def dh_ahead(r):
    """is the next noun dhamma (then «kusalañca abyākatañca dhammaṃ» names two states)?"""
    for w in r:
        if isinstance(w,A): return True if not getattr(w,'noun',False) else False
        if w.startswith('dhamm') or 'dhammadhamm' in w: return True
        x,_=clit(w)
        if w=='ca' or isA(x) or re.fullmatch('(āsav|kiles|saññojan|nīvaraṇ|ganth|citt|parāmās|upādān|ogh|yog)(o|aṃ|assa)',x): continue
        return False
    return False

# ---------------------------------------------------------------- the governing words
REL={'paṭicca':('G','উপর নির্ভর করে'),'nissāya':('K','আশ্রয় করে'),'paccayā':('G','প্রত্যয়ে'),'ārabbha':('K','ভিত্তি করে'),'upanissāya':('K','প্রবলভাবে আশ্রয় করে'),'upanissaya':('K','প্রবলভাবে আশ্রয় করে'),
 'garuṃ_katvā':('K','গুরুত্ব দিয়ে'),'nissāyapi':('K','আশ্রয় করেও')}
for e in('o','ā','aṃ'):
    REL['sahajāt'+e]=('G','সহজাত হয়ে'); REL['saṃsaṭṭh'+e]=('G','সঙ্গে সংশ্লিষ্ট হয়ে'); REL['sampayutt'+e]=('G','সঙ্গে সম্প্রযুক্ত হয়ে')
VERB={k:TB[k][0] for k in 'uppajjati uppajjanti paccavekkhati paccavekkhanti assādeti abhinandati jānāti jānanti deti samādiyati karoti uppādeti uppādenti samāpajjati samāpajjanti jappeti gaṇhāti ātāpeti paritāpeti paccanubhoti hanati ādiyati bhaṇati palapati chindati harati gacchati bhindati passati suṇāti suṇanti vipassati vipassanti datvā samādiyitvā hantvā ādiyitvā bhaṇitvā bhinditvā uppādetvā'.split()}
VERB.update({N(k):N(v) for k,v in {'niṭṭhitaṃ':'সমাপ্ত','niṭṭhitā':'সমাপ্ত','assādenti':'আস্বাদন করে','abhinandanti':'আনন্দ পায়','patthayamāno':'প্রার্থনা করতে করতে','patthayamānā':'প্রার্থনা করতে করতে','niṭṭhito':'সমাপ্ত','vippassati':'বিদর্শন দ্বারা দেখে','passanti':'দেখে','palapitvā':'প্রলাপ বকে','chinditvā':'কেটে','haritvā':'হরণ করে','karitvā':'করে','katvā':'করে','gantvā':'গমন করে','vattanti':'প্রবর্তিত হয়',
 'uppajjeyya':'উৎপন্ন হতে পারে কি','uppajjeyyuṃ':'উৎপন্ন হতে পারে কি'}.items()})
VERB['uppādetvā']=N('ঘটিয়ে')
WHO={'arahā':'অর্হৎ','sekkhā':'শৈক্ষ্যরা','puthujjanā':'পৃথগ্জনেরা','ariyā':'আর্যরা','paro':'অন্য ব্যক্তি'}
ADV={N(k):N(v) for k,v in {'dhammānulome':'ধর্ম-অনুলোমে','dhammapaccanīye':'ধর্ম-প্রতিলোমে','dhammānulomapaccanīye':'ধর্ম-অনুলোম-প্রতিলোমে','dhammapaccanīyānulome':'ধর্ম-প্রতিলোম-অনুলোমে','parabhaṇḍe':'অন্যের দ্রব্যে','sakabhaṇḍe':'নিজের দ্রব্যে','parapariggahe':'অন্যের সম্পত্তিতে','sakapariggahe':'নিজের সম্পত্তিতে','gaṇitakena':'গণনা দিয়ে','rūpaṃyeva':'কেবল রূপ','mūlapadesuyeva':'কেবল মূল পদে','ariyānaṃ':'আর্যদের','niddesavāre':'নির্দেশ পর্বে','aniccato':'অনিত্য','dukkhato':'দুঃখ','anattato':'অনাত্মা হিসেবে','paṭisandhikkhaṇe':'প্রতিসন্ধিক্ষণে','ahetukapaṭisandhikkhaṇe':'অহেতুক প্রতিসন্ধিক্ষণে','okkantikkhaṇe':'অবক্রান্তিক্ষণে','arūpe':'অরূপে',
 'pubbe':'পূর্বে','musā':'মিথ্যা','aññamaññaṃ':'পরস্পর','asaññasattānaṃ':'অসংজ্ঞসত্ত্বদের'}.items()}
IDIOM=[(k.split(),N(v)) for k,v in [('dutiye jhāne','দ্বিতীয় ধ্যানে'),('sahajātādhipati kātabbā','সহজাত-অধিপতি করতে হবে'),('dvepi kātabbā','দুটিই করতে হবে'),('tasseva','তারই'),
 ('jīvitā voropeti','প্রাণনাশ করে'),('jīvitā voropetvā','প্রাণনাশ করে'),('paripanthe tiṭṭhati','পথে ওত পেতে দাঁড়িয়ে থাকে'),('paripanthe ṭhatvā','পথে ওত পেতে দাঁড়িয়ে থেকে'),
 ('nirodhā vuṭṭhahantassa','নিরোধ থেকে উত্থিত হওয়ার সময়'),('duṭṭhena cittena tathāgatassa lohitaṃ uppādeti','দুষ্ট চিত্তে তথাগতের রক্তপাত ঘটায়'),('duṭṭhena cittena tathāgatassa lohitaṃ uppādetvā','দুষ্ট চিত্তে তথাগতের রক্তপাত ঘটিয়ে'),
 ('tassa paṭighātatthāya','তার প্রতিকারের জন্য'),('dibbena cakkhunā','দিব্যচক্ষু দ্বারা'),('dibbāya sotadhātuyā saddaṃ','দিব্য শ্রোত্রধাতু দ্বারা শব্দ'),('cetopariyañāṇena','চিত্ত-পর্যায়-জ্ঞান দ্বারা'),
 ('jhāne parihīne vippaṭisārissa','ধ্যান পরিহীন হলে অনুতপ্ত ব্যক্তির'),('kiñci kāle','কোনো কোনো সময়'),('kesañci','কোনো কোনোটির'),('sekkhā vā puthujjanā vā','শৈক্ষ্য বা পৃথগ্জনেরা'),('paradāraṃ gacchati','পরস্ত্রীগমন করে'),('phalasamāpattiṃ samāpajjati','ফল-সমাপত্তিতে সমাপন্ন হয়'),('samāpattiṃ samāpajjanti','সমাপত্তিতে সমাপন্ন হয়'),('ime sahetukā kātabbā','এগুলো সহেতুক করতে হবে'),
 ('kusalākusale niruddhe','কুশল-অকুশল নিরুদ্ধ হলে'),('kusale niruddhe','কুশল নিরুদ্ধ হলে'),('akusale niruddhe','অকুশল নিরুদ্ধ হলে'),('vipāko tadārammaṇatā','বিপাক তদালম্বনতা হিসেবে'),('attānaṃ ātāpeti paritāpeti pariyiṭṭhimūlakaṃ dukkhaṃ','নিজেকে তপ্ত ও পরিতপ্ত করে, অন্বেষণমূলক দুঃখ'),('attānaṃ ātāpeti paritāpeti','নিজেকে তপ্ত ও পরিতপ্ত করে'),('attānaṃ','নিজেকে'),
 ('adinnaṃ ādiyati','অদত্ত গ্রহণ করে'),('adinnaṃ ādiyitvā','অদত্ত গ্রহণ করে'),('musā bhaṇati','মিথ্যা কথা বলে'),('musā bhaṇitvā','মিথ্যা কথা বলে'),('pisuṇaṃ bhaṇati','পিশুন কথা বলে'),('pisuṇaṃ bhaṇitvā','পিশুন কথা বলে'),
 ('pharusaṃ bhaṇati','কর্কশ কথা বলে'),('pharusaṃ bhaṇitvā','কর্কশ কথা বলে'),('samphaṃ palapati','বৃথা প্রলাপ বকে'),('samphaṃ palapitvā','বৃথা প্রলাপ বকে'),('nillopaṃ harati','লুট করে'),('nillopaṃ haritvā','লুট করে'),
 ('uppannaṃ samāpajjati','উৎপন্ন সমাপত্তিতে সমাপন্ন হয়'),('uppannaṃ samāpajjanti','উৎপন্ন সমাপত্তিতে সমাপন্ন হয়'),('sekkhānaṃ','শৈক্ষ্যের'),('arahato','অর্হতের'),
 ('dānaṃ datvā sīlaṃ samādiyitvā uposathakammaṃ katvā','দান দিয়ে, শীল গ্রহণ করে ও উপোসথকর্ম করে')]]
VOR={'jīvitā voropeti','jīvitā voropetvā'}
def end(b,c,k):
    """Bengali phrase + ending; the ending comes after a closing quotation mark's word"""
    return END[c](b)
def thing(ws,c,own=False):
    """noun phrase + ending c. After «নয় এমন» without a noun, «ধর্ম» is not added: Miss"""
    b=np(ws,'G' if own else 'D')
    if c!='D' and b.endswith('এমন'): raise Miss('no noun: '+' '.join(map(str,ws)))
    return END[c](b)
def pieces_by_case(ws):
    """cut a run of words where its case changes"""
    out=[]; cur=[]; cc=None; k=0
    ms=ws
    i=0
    while i<len(ms):
        w=ms[i]
        if w in('ca','vā','ceva','na','no') or case(w) is None or (w in('ekaṃ','nava','cha','satta','pañca')): cur.append(w); i+=1; continue
        # many-word names keep the case of their last word
        two=' '.join(ms[i:i+2])
        if two in FEEL and i+2<len(ms) and re.match('sampayutt|vippayutt',ms[i+2]):
            c=case(ms[i+2]); grp=ms[i:i+3]; i+=3
        elif w in('dassanena','bhāvanāya','nadassanena','nabhāvanāya','nanadassanena','nanabhāvanāya','kenaci','nakenaci','nanakenaci') and i+1<len(ms): c=case(ms[i+1]); grp=ms[i:i+2]; i+=2
        elif w in('nevadassanena','nanevadassanena') and i+2<len(ms): c=case(ms[i+2]); grp=ms[i:i+3]; i+=3
        else: c=case(w); grp=[w]; i+=1
        if cc and c!=cc and any(isinstance(x,str) and x not in('ca','vā') for x in cur):
            lead=[]
            while cur and cur[-1] in NUM or (cur and case(cur[-1]) is None): lead.insert(0,cur.pop())
            if cur: out.append((cur,cc))
            cur=lead
        cc=c; cur+=grp
    if cur: out.append((cur,cc or 'D'))
    return out
def held(buf,c):
    """the words held back, the last run with ending c (None: its own case)"""
    ps=pieces_by_case(buf); out=[]
    for i,(ws,k) in enumerate(ps):
        last=i==len(ps)-1
        e=c if last and c and k=='D' else k
        if c=='K' and k=='D' and i==len(ps)-2 and ps[-1][1]=='I': e='K'     # khandhe … cittena garuṃ katvā
        out.append(thing(ws,e,k=='G'))
    return out

# ---------------------------------------------------------------- one piece between two marks
def piece(p,look=None):
    """p: Pāli without punctuation; look: ending wanted by a later piece of the same list"""
    ws=p.split(' ')
    if len(ws)==1:
        n=count(ws[0])
        if n: return n
    # counts: hetuyā nava ; hetupaccayā ārammaṇe tīṇi
    m=re.fullmatch(r'((?:\w+paccayā )*)(\w+) (\w+)',p)
    if m and loc(m[2]) and count(m[3]):
        return (', '.join(cond(x) for x in m[1].split())+' ' if m[1] else '')+loc(m[2])+' '+count(m[3])
    m=re.fullmatch(r'(?:(khandhā|cittasamuṭṭhānaṃ rūpaṃ|kaṭattārūpaṃ|vatthu|vitakko|vicāro|moho|khandhā ca \w+ ca) )?((?:vatthu|khandhe|vitakka|vicāra|moha)\S*(?: ca \w+ñca)?) ((?:na)?vippayuttapaccayā|purejātapaccayā)',p)
    if m:                                                         # khandhā vatthuṃ vippayuttapaccayā : because of the dissociation condition of the base
        o=np(m[2].split(' '),'G'); return (np(m[1].split(' '))+' ' if m[1] else '')+gen(o)+' '+cond(m[3])
    if ws[0].endswith('vāre') and len(ws)>1 and not loc(ws[1]) and not cond(ws[1]) and not count(ws[1]): return ren(ws[0])+' '+piece(' '.join(ws[1:]))
    ls=[w for w in ws if w!='ca']; h=0                              # ārammaṇe adhipatiyā … avigate (sabbattha) dasa
    while h<len(ls) and loc(ls[h]): h+=1
    if h>1 or h and 'ca' in ws:
        import heads7; z=ls[h:]; L=heads7.lst([loc(w) for w in ls[:h]])
        if not z: return L
        if len(z)==1 and count(z[0]): return L+' '+count(z[0])
        if len(z)==2 and z[0] in('sabbattha','sabbe') and count(z[1]): return L+N(' সর্বত্র ' if z[0]=='sabbattha' else ', সবগুলোতে ')+count(z[1])
    k0=0
    while k0<len(ws) and cond(ws[k0]): k0+=1
    if k0 and len(ws)-k0>3 and all(loc(x) or count(x) for x in ws[k0:]): return ', '.join(cond(x) for x in ws[:k0])+' '+piece(' '.join(ws[k0:]))
    gs=[]; g=[]                                                   # adhipatiyā tīṇi anantare tīṇi : a comma is missing in the Pāli
    for x in ws:
        if count(x): gs.append((g,x)); g=[]
        elif loc(x): g.append(x)
        else: break
    else:
        if len(gs)>1 and not g and all(a for a,_ in gs[1:]):
            import heads7; return ', '.join((heads7.lst([loc(x) for x in a])+' ' if a else '')+count(n) for a,n in gs)
    if ws[0]=='saṃsaṭṭhavāre' and len(ws)>1: return N('সংশ্লিষ্ট পর্বে ')+piece(' '.join(ws[1:]))
    if len(ws)>2 and all(loc(x) for x in ws[:-1]) and count(ws[-1]):       # naāhāre naindriye najhāne ekaṃ
        import heads7; return heads7.lst([loc(x) for x in ws[:-1]])+' '+count(ws[-1])
    if all(cond(x) for x in ws): return ', '.join(cond(x) for x in ws)
    p=re.sub(r'\bkhandhā arūpino\b','arūpino khandhā',p.replace('garuṃ katvā','garuṃ_katvā')); ws=p.split(' ')
    out=[]; buf=[]; i=0
    def flush(c=None):
        nonlocal buf
        if buf: out.extend(held(buf,c)); buf=[]
    while i<len(ws):
        w=ws[i]; hit=None
        for ks,b in IDIOM:
            if ws[i:i+len(ks)]==ks: hit=(ks,b); break
        if hit:
            flush('G' if ' '.join(hit[0]) in VOR else None); out.append(hit[1]); i+=len(hit[0]); continue
        if w in('ārabbha','garuṃ_katvā','nissāya','upanissāya','paṭicca') and not buf and not i:
            out.append(REL[w][1]); i+=1; continue
        if w=='garuṃ': flush('K'); out.append(N('গুরুত্ব')); i+=1; continue
        if w.endswith('yeva') and count(w): flush(); out.append(count(w)); i+=1; continue
        if w=='sahajātaṃ' and buf and case(buf[-1])=='G': flush(); out.append(N('সহজাত')); i+=1; continue      # … dhammassa sahajātaṃ, purejātaṃ : names of conditions
        if ws[i:]==['nevadassanena','nabhāvanāya']: flush(); out.append(N('দর্শন দ্বারাও ভাবনা দ্বারাও')); break
        if ws[i:] in(['bhāvanāya'],['dassanena']): flush(); out.append(N({'b':'ভাবনা দ্বারা','d':'দর্শন দ্বারা'}[w[0]])); break
        if w in REL and buf and not(w.startswith(('sahajāt','saṃsaṭṭh','sampayutt')) and buf[-1] in('vedanāya',)) :
            c,b=REL[w]
            if w=='upanissaya' and case(buf[-1])=='G': c,b=None,CB['upanissaya'].replace('-প্রত্যয়','')     # upanissaya…pe… = upanissayapaccayena
            flush(c); out.append(b); i+=1; continue
        if w=='na' and i+1<len(ws) and cond(ws[i+1]) and ws[i+2:i+3]==['paccayo']:
            flush(); out.append(cond(ws[i+1])+' প্রত্যয় নয়'); i+=3; continue
        if cond(w):
            cs=[]
            while i<len(ws) and cond(ws[i]): cs.append(cond(ws[i])); i+=1
            if ws[i:i+1]==['paccayo']: flush(); out+=[', '.join(cs),'প্রত্যয়']; i+=1; continue
            flush(); out.append(', '.join(cs)); continue
        if w in('uppajjati','uppajjanti','uppajjeyya','uppajjeyyuṃ'):
            cs=[]; i+=1
            while i<len(ws) and cond(ws[i]): cs.append(cond(ws[i])); i+=1
            if cs: out.append(', '.join(cs))
            flush(); out.append(VERB[w]+(',' if i<len(ws) and w in('uppajjati','uppajjanti') and ws[i] not in('ca','vā','na') and not VERB.get(ws[i]) else '')); continue
        if w in('vuṭṭhahitvā',): flush('D'); out[-1]+=' থেকে'; out.append('উত্থিত হয়ে'); i+=1; continue
        if w in VERB:
            flush(); out.append(VERB[w]+(',' if re.search('n?ti$',w) and ws[i+1:i+2] and ws[i+1] not in('vā','ca') else '')); i+=1; continue
        if w in WHO: flush(); out.append(N(WHO[w])); i+=1; continue
        if w in ADV:
            flush('K' if w=='aniccato' else None); b=ADV[w]
            if w=='aniccato': b='অনিত্য, দুঃখ ও অনাত্মা হিসেবে' if ws[i:i+3]==['aniccato','dukkhato','anattato'] else 'অনিত্য হিসেবে'; i+=3 if ws[i:i+3]==['aniccato','dukkhato','anattato'] else 1
            else: i+=1
            out.append(b); continue
        buf.append(w); i+=1
    flush(look)
    return ' '.join(out)
def only_direct(p):
    """a piece that is nothing but a noun phrase in the accusative form"""
    ws=p.split(' ')
    if re.search(r'(?:samuṭṭhān|kaṭattā)\S* (?:ca )?rūpaṃ$|kaṭattārūpaṃ$',p) or any(w.endswith('o') and w!='no' for w in ws): return False
    if 'vedanāya sampayuttaṃ' in p or 'vedanāya sampayutte' in p: ws=[w for w in ws if not w.startswith('sampayutt')]
    if any(w in REL or w in VERB or w in WHO or w in ADV or cond(w) or loc(w) and len(ws)==2 or count(w) and len(ws)==1 for w in ws): return False
    return all(case(w) in('D',None) or w in('ca','sukhāya','vedanāya','adukkhamasukhāya','dukkhāya','dassanena','bhāvanāya','nevadassanena','nabhāvanāya') for w in ws)

# ---------------------------------------------------------------- lines
TOK=re.compile(r'(?P<par>\([^()]*\))|(?P<pe> ?…[Pp]e…)|(?P<dots> ?…)|(?P<stop>\.)|(?P<semi>;)|(?P<comma>,)|(?P<dash>–)|(?P<var>[\ue000-\ue0ff])|(?P<text>[^().…;,–\ue000-\ue0ff]+)')
VARLAB='পাঠভেদ'
def variant(s):
    """{x (syā.)} -> [পাঠভেদ (syā.): x]"""
    m=re.fullmatch(r'\{(.+?) \(([^()]+)\)\}',s)
    if not m: return f'[{VARLAB}: {s[1:-1]}]'                        # no siglum, or a remark after it: the whole in Roman
    return f'[{VARLAB} ({m[2]}): {m[1]}]'
COMBO=re.compile(r'((?:\w+-)*\w+(?:nti|īti))( .+)?')
def combo(s):
    """hetu-sahajāta-…-avigatanti satta -> হেতু, সহজাত, … ও অবিগতে সাতটি"""
    m=COMBO.fullmatch(s)
    if not m or '-' not in m[1] and not re.match('|'.join(CONDS),m[1]): return None
    import heads7
    x=re.sub('(nti|īti)$',lambda k:'i' if k[1]=='īti' else '',m[1])
    x=x.replace('vipākaṃ-','vipāka-').replace('sahajātaṃ-','sahajāta-').replace('vippayuttaṃ-','vippayutta-')
    ps=[]
    for y in x.split('-'):
        while y:
            for a,b in SPL:
                if y.startswith(a) : ps.append(b); y=y[len(a):]; break
            else: raise Miss('combination: '+y+' in '+s)
    return heads7.lst(ps[:-1]+[ins(ps[-1])])+((' '+piece(m[2][1:])) if m[2] else '')
SPL=[(k,N(v)) for k,v in [('hetādhipati','হেতু, অধিপতি'),('ārammaṇādhipati','আলম্বন, অধিপতি'),('āhārādhipati','আহার, অধিপতি'),('indriyādhipati','ইন্দ্রিয়, অধিপতি'),('maggādhipati','মার্গ, অধিপতি'),('ārammaṇūpanissaya','আলম্বন, প্রবল-আশ্রয়')]]
SPL+=[('vippayuttādhipati',N('বিপ্রযুক্ত, অধিপতি')),('avigatādhipati',N('অবিগত, অধিপতি'))]
_c=sorted(CONDS,key=len,reverse=True)
SPL+=[(p+c,N(q)+CB[c].replace(N('-প্রত্যয়'),'')) for p,q in(('na','না-'),('no','না-')) for c in _c]+[(c,CB[c].replace(N('-প্রত্যয়'),'')) for c in _c]
def cs(y):
    o=[]
    while y:
        for a,b in SPL:
            if y.startswith(a): o.append(b); y=y[len(a):]; break
        else: raise Miss('combination: '+y)
    return o
def fin(s):
    import heads7
    x=s.split()[0]; r=heads7.head(x)
    if not r:                                                     # hetuduka-kusalattikaṃ : the first group's name, then the second's
        for m in re.finditer(r'(?:duka|ttika|tika|gocchaka)(?=\w)',x):
            a,b=x[:m.end()],x[m.end():]
            na=heads7.head(a+'ṃ') or (TB.get(a) or [None])[0]; nb=heads7.head(b)
            if na and nb: r=na+'-'+nb; break
    if not r: raise Miss('finished: '+x)
    return r+N(' সমাপ্ত')
REM={}; WHOLE={}; HEADS={}                                       # filled by lines7.py
STRAY=[('nana hetuss','nanahetuss'),('sāsavañceva no ca āsavānaṃ','sāsavānañceva no ca āsavānaṃ'),('Na nahetu','Nanahetu'),('…pe… kamma nava','…pe… kamme nava'),('…pe… avigata nava','…pe… avigate nava'),('paññāya nabhāvanāya pahātabbassa, rāgassa','paññāya, nabhāvanāya pahātabbassa rāgassa'),('Avigata āhāra-','Avigata-āhāra-'),(' no parāmāso ',' noparāmāso '),('citañca','cittañca'),('cittasahabhuṃ eka khandh','cittasahabhuṃ ekaṃ khandh'),(' (saṃkhittaṃ, yathā nikkhittapadāni vitthāretabbāni. (',' (saṃkhittaṃ, yathā nikkhittapadāni vitthāretabbāni.) ('),(' =19 ',' '),('51anantar','anantar'),('53asañña','asañña')]
def low(s): return s[:1].lower()+s[1:]
def paren(s):
    x=s[1:-1].strip()
    if re.fullmatch(r'\d+',x): return '('+x.translate(DIG)+')'
    if x in REM: return '('+REM[x]+')'
    if low(x) in REM: return '('+REM[low(x)]+')'
    import rem7
    try: return '('+rem7.rem(x)+')'
    except Miss as e: raise Miss(f'remark «{x}» {e}')
FIX=[(re.compile(N(a)),b) for a,b in [(r'(nevadassanena nabhāvanāya pahātabbassa)(?=…pe…)','\\1 dhammassa'),(r'\blokuttarasa\b','lokuttarassa'),(r'cittasamuṭṭhānānañca rūpaṃ','cittasamuṭṭhānañca rūpaṃ'),(r'vodānassa\. Maggassa','vodānassa, maggassa'),(r'(patthanaṃ) (?=kāyikaṃ sukhaṃ…)','\\1, '),(r'(upādārūpānaṃ) (?=cakkhāyatanaṃ)','\\1, '),(r'no ca (nīvaraṇ|upādān|kiles)ādhipati','no ca \\1ā adhipati'),(r'\b(nadassanena|nabhāvanāya) (pahātabb(?:ahetuk)?)ādhipati','\\1 \\2o adhipati'),
 (r'\b([Uu]pādā) dhammañca (noupādā dhammañca) dhammaṃ','\\1 ca noupādā ca dhammaṃ'),(r'(?i)\b(bāhir\w+|āhārasamuṭṭhān\w+) (?=āhārasamuṭṭhān|utusamuṭṭhān)','\\1, '),(r'(?i)\b(utusamuṭṭhān\w+) (?=asaññasatt)','\\1, '),
 (r'\b(nīvaraṇo) ca (?=nīvaraṇiyo ca akusalo dhammo)','\\1 ceva '),(r'\bnahetudhammo\b','nahetu dhammo'),(r'(anāgataṃsañāṇassa), (?=parikammaṃ anāgataṃsañāṇassa)','\\1 '),(r'(nasukhasahagatassa upapatticittassa) (?=sukhasahagataṃ bhavaṅga)','\\1, '),(r'(kāyindriyaṃ kāyaviññāṇassa) (?=rūpajīvitindriyaṃ)','\\1, '),(r'\bavitakka vicāramatt','avitakkavicāramatt'),(r'\bvicākānaṃ','vipākānaṃ'),(r'(paccayo) (?=sukhasahagataṃ bhavaṅgaṃ)','\\1. '),(r'\bkāyikaṃ… sukhaṃ','kāyikaṃ sukhaṃ'),(r'(ca nevadassanena nabhāvanāya pahātabbahetukañca dhammaṃ) (?=bhāvanāya pahātabbahetuko dhammo uppajjati hetupaccayā)','\\1 saṃsaṭṭho '),(r'(\wpaccay)a(?=…)','\\1ā'),(r'Sekkhā phalasamāpattiyā kāyikassa','Sekkhā phalasamāpatti kāyikassa'),(r'\badhipati paccayena','adhipatipaccayena'),(r',\.','.'),(r'(tayo khandhā), (?=tayo khandhe ca vitakkañca vatthuñca)','\\1; '),(r'\buppajanti','uppajjanti'),(r'(?<=vatthu, )vatthuṃ khandhā(?=;)','vatthuṃ paṭicca khandhā'),(r'(avitakkavicāramattā khandhā) (mahābhūte paṭicca)','\\1, \\2'),
 (r'ajjhattaṃ (?=(?:cakkhu|kāya)viññāṇassa)','ajjhattassa '),(r'(pahātabbahetukaṃ dhammaṃ) (?=nevadassanena nabhāvanāya pahātabbahetuko dhammo uppajjati vippayuttapaccayā)','\\1 paccayā '),(r'(dve khandhā) (?=nakusalaṃ dhammaṃ paṭicca)','\\1. '),
 (r'(rūpāvacarādhipati) vipākaṃ, (?=rūpāvacaraṃ ekaṃ)','\\1, vipākaṃ '),(r'\b([ĀāA]rammaṇādhipati|[Ss]ahajātādhipati|[Pp]akatūpanissayo) (?=(?:nahetu adhipati|nīvaraṇasampayutte|parittaṃ))','\\1, '),(r'\b([Pp]urejātaṃ) (?=sekkhā)','\\1. '),
 (r'maggāhetuk','maggahetuk'),(r'cittasamuṭṭhānañca rūpānaṃ','cittasamuṭṭhānānañca rūpānaṃ'),(r'(?<!\.)\.\.(?= [a-zāīū])','…'),(r'(?<= )dhammañca dhammaṃ paccayā','dhammañca paccayā'),(r'(ūlaṃ kātabbaṃ)\.\)','\\1)'),(r'\bna-ārammaṇe','naārammaṇe'),(r'\bsattaṃ\b(?=,)','satta'),(r'\bnaṃindriye','naindriye'),(r'\bno (avigate|vigate|natthiyā|atthiyā)\b','no\\1'),(r'\btīṇimeva','tīṇiyeva'),(r'\(saṃkhittaṃ\. \(2\)','(saṃkhittaṃ.) (2)'),(r'\bna (\w+?e|\w+yā)(?= (?:ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava|dasa|ekādasa|terasa|pannarasa|\w+rasa|[a-zāīū]+vīsa)\b)','na\\1'),(r'\bNo upādā','Noupādā'),(r'\bnanoasaññojan','nanosaññojan'),(r'(avigatanti dve) (hetu-adhipati)','\\1. \\2'),(r'(ekaṃ(?:…pe…)?|tīṇi) (nissaye|nasamanantare)\b','\\1, \\2'),(r'\bsotudhātuyā','sotadhātuyā'),(r'\bsappayuttak','sampayuttak'),(r'\bpaṭisandhikhaṇe','paṭisandhikkhaṇe'),(r'\btayokhandhā','tayo khandhā'),(r'\bpakatūnissayo','pakatūpanissayo'),
 (r'\basaṅkiliṭṭhasaṃkilisikassa','asaṃkiliṭṭhasaṃkilesikassa'),(r'\bsattārasa','sattarasa'),(r'(ācayagām)īnāp','\\1ināp'),(r'\bpaccuppano','paccuppanno'),(r'\bkaṭatārūpaṃ','kaṭattārūpaṃ'),(r'\bādhipatiyā','adhipatiyā'),
 (r'\bparāmāsampayutt','parāmāsasampayutt'),(r'\bcitaṃ','cittaṃ'),(r'\basakkho','asekkho'),(r'\bāmammaṇe','ārammaṇe'),(r'\bnaanupannassa','naanuppannassa'),(r'(?i)\bnaapaccayaṃ','naappaccayaṃ'),(r'nanevaācayagāmiṃ nāpacayagāmiṃ','nanevācayagāmināpacayagāmiṃ'),
 (r'dhamma-dhammo','dhammadhammo'),(r'naaññamañña-paccayā','naaññamaññapaccayā'),(r'…pe\. …','…pe… '),(r'\bvippassanti','vipassanti'),(r'\bvippassati','vipassati'),(r'(avigate) eka(?= \(|$)','\\1 ekaṃ'),(r'\bNadhipati','Naadhipati'),(r'sāsavoca\b','sāsavo ca'),
 (r'\bnoupādādhipati','noupādā adhipati'),(r'naupādādhammaṃ','naupādā dhammaṃ'),(r'\bna (\w+paccayā)\b(?! paccayo)','na\\1'),(r'\bna (adhipatiyā|ārammaṇe)\b','na\\1'),(r'(\w) -(?=\w)','\\1-'),
 (r'\bnano ca (\w+?)(ñca)\b','nano\\1\\2'),(r'\bnano ca (\w+)( ca)?\b','nano\\1 ca'),(r'\bnano āsavo','nanoāsavo'),(r'\bnana ca (\w+?)(ñca)\b','nana\\1\\2'),(r'\bnana ca (\w+)( ca)?\b','nana\\1 ca'),(r'\bna (nahetu)','na\\1'),(r'nanahetu dhammo ca\b','nanahetu ca dhammo'),
 (r'\bceva sahetukādhipati','ceva sahetuko ca adhipati'),(r'\(([^()]*)\. \((\d+)\)$','(\\1.) (\\2)'),(r'\bsaṅghabhedakakamm','saṅghabhedakamm')]]
DAJ=N(r'(?:(?:[^\s,।;–…()]*(?:নিদর্শন|প্রতিঘ)(?: ও [^\s,।;–…()]*(?:নিদর্শন|প্রতিঘ))?|চিত্তসহভূ) )?')
DER=re.compile(N('(')+DAJ+N(r'(?:চিত্তসমুত্থান রূপ(?:ের)?(?:(?:,| ও) কৃতকর্মজাত রূপ(?:ের)?)?|কৃতকর্মজাত রূপ(?:ের)?))(?:,| ও) মহাভূত-হতে-উৎপন্ন রূপ(?:ের)?(?!ও)'))
SLIST=re.compile(N('(?<![^ ])(চক্ষু|শ্রোত্র|ঘ্রাণ|জিহ্বা|কায়|রূপ|শব্দ|গন্ধ|রস|স্পর্শযোগ্য|বস্তু|স্ত্রী-ইন্দ্রিয়|পুরুষ-ইন্দ্রিয়|জীবিত-ইন্দ্রিয়|আপধাতু)(?=…|,)'))
def objects(r):
    """cakkhuṃ…pe… kāyaṃ, sadde…pe… aniccato : every name in the list gets the ending"""
    def f(m):
        s=m[0]; k=max([x.end() for x in re.finditer(N('(?:করে|জানে|পায়|হয়|দেখে|শোনে|চিত্তে)[,…]?(?= )|\\)'),s)]+[0])
        return s[:k]+SLIST.sub(N('\\1কে'),s[k:])
    return re.sub(N('[^।;–]*?অনিত্য'),f,r)
def derived(r):
    """upādārūpaṃ says what the matter named before it is (aṭṭhakathā: upādārūpasaṅkhātaṃ kaṭattārūpaṃ); it is not one more kind"""
    r=DER.sub(lambda m:N('মহাভূত-হতে-উৎপন্ন ')+re.sub(N('(রূপ(?:ের)?), (?=কৃতকর্মজাত)'),N(r'\1 ও '),m[1]),r)
    return r.replace(N('মহাভূত-হতে-উৎপন্ন মহাভূত-হতে-উৎপন্ন'),N('মহাভূত-হতে-উৎপন্ন'))
def line(l):
    for a,b in STRAY: l=l.replace(a,b)
    for a,b in FIX: l=a.sub(b,l)
    l=l.replace('vipākassa ca, kiriyassa ca','vipākassa ca kiriyassa ca'); l=re.sub(r'(vipākābyākat\w+), (kiriyābyākat)',r'\1 \2',l)
    l=l.replace('pubbenivāsānussatiñāṇassa yathākammūpagañāṇassa','pubbenivāsānussatiñāṇassa, yathākammūpagañāṇassa')
    vs=[]
    def hide(m): vs.append(variant(m[0])); return chr(0xe000+len(vs)-1)
    l=re.sub(r'\{[^{}]*\}',hide,l)
    if l in WHOLE: r=WHOLE[l]
    else: r=run(l)
    for i,v in enumerate(vs): r=r.replace(chr(0xe000+i),v)
    for a,b in POST: r=r.replace(a,b)
    r=re.sub(N('চক্ষু…পে… (?=বস্তু[^।;…–]*(?:গুরুত্ব দিয়ে আস্বাদন|অনিত্য))'),N('চক্ষুকে…পে… '),r)
    r=r.replace(N('এমন চিত্তসমঙ্গী'),N('এমন চিত্তযুক্ত ব্যক্তি'))
    r=derived(r)
    r=objects(r)
    r=r.replace(N('দ্বারাওে'),N('দ্বারাও'))
    return N(r)
POST=[(N(a),N(b)) for a,b in [('এই কারণে','এই উপায়ে'),('গোত্রভূর, বিতর্কের, পবিত্রতার, বিতর্কের, সবিতর্ক-সবিচার মার্গের, বিতর্কের, সবিতর্ক-সবিচার ফলের, বিতর্কের, মন ফেরানোর ও বিতর্কের','গোত্রভূর ও বিতর্কের, পবিত্রতার ও বিতর্কের, সবিতর্ক-সবিচার মার্গের ও বিতর্কের, সবিতর্ক-সবিচার ফলের ও বিতর্কের, মন ফেরানোর ও বিতর্কের'),
 ('গোত্রভূর, বিতর্কের, পবিত্রতার, বিতর্কের, সবিতর্ক-সবিচার মার্গের, বিতর্কের, সবিতর্ক-সবিচার ফলের ও বিতর্কের','গোত্রভূর ও বিতর্কের, পবিত্রতার ও বিতর্কের, সবিতর্ক-সবিচার মার্গের ও বিতর্কের, সবিতর্ক-সবিচার ফলের ও বিতর্কের'),
 ('দুই স্কন্ধ ও বিচার প্রতিসন্ধিক্ষণে','দুই স্কন্ধ ও বিচার, প্রতিসন্ধিক্ষণে')]]
UPA=re.compile('(?:\\w+ )*(?:saddhaṃ|sīlaṃ|sutaṃ|cāgaṃ|paññaṃ|rāgaṃ|dosaṃ|mohaṃ|mānaṃ|diṭṭhiṃ|patthanaṃ|sukhaṃ|dukkhaṃ|utuṃ|bhojanaṃ)$')
def run(l):
    toks=[(m.lastgroup,m[0]) for m in TOK.finditer(l)]
    if ''.join(t for _,t in toks)!=l: raise Miss('marks: '+l[:80])
    # sentences are rejoined afterwards; siyā turns the whole sentence into a question
    out=''; q=False; k=0; gov=None
    while k<len(toks):
        g,t=toks[k]
        if g=='text':
            s=t.strip()
            if not s: out+=t; k+=1; continue
            lead=' ' if t.startswith(' ') else ''; tail=' ' if t.endswith(' ') else ''
            s=low(s); also=bool(k and toks[k-1][0] in('pe','dots','comma') and re.fullmatch(r'\w+(?:ssa|yā) ca (?:\w+paccayena paccayo)|moho ca \w+(?: sukhassa)?|cittasamuṭṭhānānañca rūpānaṃ \w+paccayena paccayo',s))
            if also and toks[k-1][0]=='comma': out=out[:-1]
            if s.startswith('siyā '): q=True; s=s[5:]
            if s in WHOLE: b=WHOLE[s]
            elif COMBO.fullmatch(s) and combo(s): b=combo(s)
            elif re.fullmatch(r'nahetupaccayā (?:\w+-)+\w+paccayā \w+ \w+',s) or re.fullmatch(r'\w+paccayā \w+paccayā (?:\w+-)+\w+paccayā.*',s):
                import heads7
                b=' '.join(heads7.lst([y for z in w[:-7].split('-') for y in cs(z)])+N('-প্রত্যয়ে') if '-' in w else w for w in s.split(' ')); u=s.split(' '); k0=[n for n,w in enumerate(u) if '-' in w][0]
                b=', '.join(cond(w) for w in u[:k0])+', '+b.split(' ',k0)[k0].split(N('-প্রত্যয়ে'))[0]+N('-প্রত্যয়ে')+((' '+piece(' '.join(u[k0+1:]))) if u[k0+1:] else '')
            elif re.fullmatch(r'\S+ niṭṭhitaṃ',s) and s.split()[0] not in TB: b=fin(s)
            else:
                if re.fullmatch(r'\w+paccayoti',s): s=s[:-2]
                look=None
                core=re.sub('^(?:.* )?(?:ariyā|sekkhā|paro|arahā|puthujjanā vā|vuṭṭhahitvā|arūpe|paṭisandhikkhaṇe|ahetukapaṭisandhikkhaṇe|asaññasattānaṃ|(?:na)?(?:dassanena|bhāvanāya) pahātabb\\w+(?= (?:rāgaṃ|dosaṃ|mohaṃ|diṭṭhiṃ|patthanaṃ))) ','',s) if not any(w in REL or w in VERB for w in s.split(' ')) else s
                if only_direct(core):                                    # dosaṃ… mohaṃ… patthanaṃ upanissāya : the same ending for each
                    j=k+1
                    while j+1<len(toks) and (toks[j][0] in('pe','dots') or toks[j][0]=='comma' and UPA.match(core)) and toks[j+1][0]=='text' and toks[j+1][1].strip() and only_direct(low(toks[j+1][1].strip())): j+=2
                    if j+1<len(toks) and (toks[j][0] in('pe','dots') or toks[j][0]=='comma' and UPA.match(core)) and toks[j+1][0]=='text':
                        ws=low(toks[j+1][1].strip()).replace('garuṃ katvā','garuṃ_katvā').split(' ')
                        for n,w in enumerate(ws):
                            if w in REL:
                                if not n or only_direct(' '.join(ws[:n])): look=REL[w][0]
                                break
                            if w=='aniccato' and (not n or only_direct(' '.join(ws[:n]))): look='K'
                            if w in VERB or w in WHO or w in ADV: break
                if re.fullmatch('dve khandhe(?: ca)?(?: \\w+ñca)?|(?:\\w+ )?khandhe ca \\w+ñca',s) and k+1<len(toks) and toks[k+1][0]=='pe': look=gov      # dve khandhe…pe… : governed by the paṭicca / paccayā before it
                for w in s.split(' '):
                    if w in('paṭicca','paccayā','nissāya') or w[:8] in('saṃsaṭṭh','sampayut','sahajāto','sahajāta','sahajātā') and w in REL: gov=REL[w][0]
                if re.fullmatch('(?:ekaṃ )?(?:bāhiraṃ|āhārasamuṭṭhānaṃ|utusamuṭṭhānaṃ)|kāya|dānaṃ|uposathakammaṃ|vipassanaṃ|jhānā|maggā|phalā',core) or core=='sīlaṃ' and any(q=='text' and v.strip()=='uposathakammaṃ' for q,v in toks[k+1:k+6]): look=None
                if k+1<len(toks) and toks[k+1][0]=='pe' and gov and not look and 'paccayena paccayo' not in l and only_direct(core) and re.search(r'(?:khandhaṃ|khandhe|mahābhūtaṃ|mahābhūte|vatthuṃ|\bcittaṃ|dhammaṃ)$',core): look=gov
                b=piece(s,look)
                if k+1<len(toks) and toks[k+1][0]=='pe':
                    if re.fullmatch('(?:(?:ariyā|sekkhā) )?(?:jhānā|maggā|phalā)',s): b+=N(' থেকে')                  # jhānā [vuṭṭhahitvā]
                    if re.fullmatch(r'\w+ ca',s) and s!='na ca': b+=N(' ও')
                    if s.endswith('kāyikassa'): b=b[:-2] if b.endswith(N('ের')) else b
                if k+2<len(toks) and toks[k+1][0]=='comma' and toks[k+2][0]=='text' and ' ca' not in ' '+s and len(s.split())>1 and all(case(w)=='G' for w in s.split()) and case(low(toks[k+2][1].strip()).split(' ')[0])=='G': b=N(', ').join(b.rsplit(N(' ও '),1))
            out+=lead+('ও ' if also else '')+b+tail
        elif g=='stop': out+='?' if q else '।'; q=False
        elif g=='pe': out+=t.replace('…pe…','…পে…').replace('…Pe…','…পে…')
        elif g=='par': out+=paren(t)
        else: out+=t
        k+=1
    return out
IDR=re.compile(r' (\^[\w-]+)\s*$')
def head(h):
    m=re.fullmatch(r'(#+) (.+)',h); x=m[2]
    if x in HEADS: return m[1]+' '+HEADS[x]
    import heads7
    r=heads7.head(x)
    if not r: raise Miss(f'heading «{x}»')
    return m[1]+' '+r
def text(s,miss=None):
    out=[]
    for l in N(s).replace('\r','').split('\n'):
        if not l.strip(): out.append(''); continue
        m=IDR.search(l); b=l[:m.start()] if m else l; i=' '+m[1] if m else ''
        try:
            try: r=head(b) if b.startswith('#') else line(b)
            except (IndexError,TypeError,KeyError) as e: raise Miss('not understood: '+repr(e))
        except Miss as e:
            if miss is None: raise Miss(f'{e} ||| {l[:200]}')
            miss.append((i.strip(),str(e),b[:160])); r='⟦'+b+'⟧'
        out.append(r+i)
    return '\n'.join(out)
