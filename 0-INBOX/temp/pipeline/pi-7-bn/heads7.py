"""Bengali pi-7: headings, put together from the locked termbase. head(text) -> Bengali or None"""
import re
from bn7 import N,TB,CB,CONDS,DIG
def tb(k): return TB[k][0] if k in TB else None
CN={c:v.replace('-প্রত্যয়','').replace(N('-প্রত্যয়'),'') for c,v in CB.items()}
def cn(c):
    if c in CN: return CN[c]
    if c[:2] in('na','no') and c[2:] in CN: return N('না-')+CN[c[2:]]
SPLIT={'natthivigatāvigata':'natthi-vigata-avigata','natthi-vigatāvigata':'natthi-vigata-avigata','pacchājātāsevana':'pacchājāta-āsevana','vipākāhāra':'vipāka-āhāra','hetuārammaṇa':'hetu-ārammaṇa','nahetunaārammaṇa':'nahetu-naārammaṇa','hetusahajāta':'hetu-sahajāta','aññamaññanissaya':'aññamañña-nissaya'}
def conds(s):
    r=[cn(x) for x in SPLIT.get(s,s).split('-')]
    return r if all(r) else None
def lst(xs): return xs[0] if len(xs)==1 else ', '.join(xs[:-1])+N(' ও ')+xs[-1]
T={N(k):N(v) for k,v in (l.split(' = ') for l in '''
gaṇanā hetumūlakā = গণনা হেতুমূলক
dumūlakādi = দ্বিমূলক ইত্যাদি
hetumūlakaṃ = হেতুমূলক
nahetumūlakaṃ = না-হেতুমূলক
ārammaṇamūlakādi = আলম্বনমূলক ইত্যাদি
tikādi = ত্রিক ইত্যাদি
chakkādi = ছক্ক ইত্যাদি
naadhipatyādi = না-অধিপতি ইত্যাদি
paccayānulomādi = প্রত্যয়-অনুলোম ইত্যাদি
paccayavārādi = প্রত্যয় পর্ব ইত্যাদি
vārasattakaṃ = সাতটি পর্ব
nissaya-saṃsaṭṭha-sampayuttavāro = আশ্রয়, সংশ্লিষ্ট ও সম্প্রযুক্ত পর্ব
nissaya-saṃsaṭṭhavāro = আশ্রয় ও সংশ্লিষ্ট পর্ব
sahajāta-paccaya-nissaya-saṃsaṭṭha-sampayuttavāro = সহজাত, প্রত্যয়, আশ্রয়, সংশ্লিষ্ট ও সম্প্রযুক্ত পর্ব
dhammānulome = ধর্ম-অনুলোমে
nahetupadapaccayacatukkaṃ = হেতু-নয়-পদের প্রত্যয়-চতুষ্ক
mahaggatādipadāni = মহদ্গত ইত্যাদি পদ
tatiyapadaṃ = তৃতীয় পদ
sahajātādisabhāgaṃ = সহজাত ইত্যাদির সমজাতীয়
hetusāmaññaghaṭanā = হেতু-সাধারণ সমাবেশ
sahajātasāmaññaghaṭanā = সহজাত-সাধারণ সমাবেশ
sahajāta-sāmaññaghaṭanā = সহজাত-সাধারণ সমাবেশ
maggasāmaññaghaṭanā = মার্গ-সাধারণ সমাবেশ
jhānasāmaññaghaṭanā = ধ্যান-সাধারণ সমাবেশ
sāmaññaghaṭanā = সাধারণ সমাবেশ
sahajātachandādhipatighaṭanā = সহজাত ছন্দ-অধিপতি সমাবেশ
sahajāta-chandādhipatighaṭanā = সহজাত ছন্দ-অধিপতি সমাবেশ
saindriya-maggaghaṭanā = ইন্দ্রিয় ও মার্গসহ সমাবেশ
saindriyamaggaghaṭanā = ইন্দ্রিয় ও মার্গসহ সমাবেশ
sādhipati-indriyaghaṭanā = অধিপতি ও ইন্দ্রিয়সহ সমাবেশ
sādhipati-indriya-maggaghaṭanā = অধিপতি, ইন্দ্রিয় ও মার্গসহ সমাবেশ
sajhāna-maggaghaṭanā = ধ্যান ও মার্গসহ সমাবেশ
sādhipati-āhāraghaṭanā = অধিপতি ও আহারসহ সমাবেশ
sādhipati-maggaghaṭanā = অধিপতি ও মার্গসহ সমাবেশ
sahetu-maggaghaṭanā = হেতু ও মার্গসহ সমাবেশ
saindriya-jhānaghaṭanā = ইন্দ্রিয় ও ধ্যানসহ সমাবেশ
sahetu-indriyaghaṭanā = হেতু ও ইন্দ্রিয়সহ সমাবেশ
sahetādhipati-indriyaghaṭanā = হেতু-অধিপতি ও ইন্দ্রিয়সহ সমাবেশ
sahetādhipati-maggaghaṭanā = হেতু-অধিপতি ও মার্গসহ সমাবেশ
sahetu-adhipati-maggaghaṭanā = হেতু, অধিপতি ও মার্গসহ সমাবেশ
samaggaghaṭanā = মার্গসহ সমাবেশ
sakammaghaṭanā = কর্মসহ সমাবেশ
sāhāraghaṭanā = আহারসহ সমাবেশ
hetughaṭanā = হেতু সমাবেশ
sāsevanaṃ = অনুশীলনসহ
savipākaṃ = বিপাকসহ
saupanissayaṃ = প্রবল-আশ্রয়সহ
sakammaṃ = কর্মসহ
sāhāraṃ = আহারসহ
saindriyaṃ = ইন্দ্রিয়সহ
dutiyo bhāgo = দ্বিতীয় ভাগ
tatiyo bhāgo = তৃতীয় ভাগ
catuttho bhāgo = চতুর্থ ভাগ
pañcamo bhāgo = পঞ্চম ভাগ
dukaṃ = দ্বিক
paṭiccavāro = নির্ভরতা পর্ব
sahajātavāro = সহজাত পর্ব
sabhāgaṃ = সমজাতীয়
dukapaṭṭhānaṃ = দ্বিক-পট্ঠান
'''.strip().split('\n'))}
# a triad or a dyad whose heading is not in the termbase: its name
NAME={N(k):N(v) for k,v in (l.split(' = ') for l in '''
dassanenapahātabbat = দর্শন-দ্বারা-পরিত্যাজ্য
dassanenapahātabbahetukat = দর্শন-দ্বারা-পরিত্যাজ্য-হেতুক
dassanahetut = দর্শন-হেতু
micchattat = মিথ্যাত্ব
sanidassanasappaṭighat = সনিদর্শন-সপ্রতিঘ
citta = চিত্ত
dassanenapahātabba = দর্শন-দ্বারা-পরিত্যাজ্য
bhāvanāyapahātabba = ভাবনা-দ্বারা-পরিত্যাজ্য
nīvaraṇasampayutta = নীবরণ-সম্প্রযুক্ত
parāmāsa = পরামাস
saṃkilesasaṃkilesika = সংক্লেশ-সংক্লেশিক
dassanahetukat = দর্শন-হেতুক
ajjhatta = অভ্যন্তরীণ
'''.strip().split('\n'))}
def name(x):
    """x: a name without its ending, 'kusalat' (tika) or 'hetu' (duka)"""
    if x in NAME: return NAME[x]
    for suf in('tikaṃ','tika','tike'):
        v=tb(x+suf) if x.endswith('t') else None
        if v and v.endswith(N('-ত্রিক')): return v[:-len(N('-ত্রিক'))]
    for suf in('dukaṃ','duka','duke'):
        v=tb(x+suf)
        if v and v.endswith(N('-দ্বিক')): return v[:-len(N('-দ্বিক'))]
    for suf in('o','aṃ','ā'):                                      # sahetuk-ādi, vedan-ādi : the plain word
        v=tb(x+suf)
        if v and not v.endswith(N('এমন')): return v
NUMW={'duk':'দ্বিক','tik':'ত্রিক','gocchak':'গুচ্ছ'}
PLAIN={N(k):N(v) for k,v in {'cūḷantaraduk':'ক্ষুদ্র অন্তর দ্বিক','mahantaraduk':'মহা অন্তর দ্বিক','piṭṭhiduk':'সমাপনী দ্বিক','oghayogagocchak':'ওঘ-গুচ্ছ ও যোগ-গুচ্ছ','chagocchak':'ছয় গুচ্ছ','chagocchakaduk':'ছয় গুচ্ছের দ্বিক','dvigocchak':'দুই গুচ্ছ','oghādiduk':'ওঘ ইত্যাদি দ্বিক'}.items()}
def adi(x):
    """'vedanā' + ādi -> stem of the first name: vedanāditt.. """
    c=[x,x+'a',x+'ā',x+'i',x+'ī',x+'u']
    if x.endswith('hetv'): c.insert(0,'hetu')
    for y in c:
        for z in(y+'t',y):
            r=name(z)
            if r: return r
def cat(s):
    """one group name: kusalattikaṃ, hetuduka, āsavagocchakaṃ, saññojanādidukāni, atītattikadvayaṃ, sappaccayadukādi"""
    v=tb(s)
    if v and not s.endswith('ika'): return v
    m=re.fullmatch(r'(.+?)(?:aṃ|āni|a|ā|e|assa)(dvayaṃ|dvaya)?',s)
    if s.endswith('dvaya') or s.endswith('dvayaṃ'):
        r=cat(re.sub('dvayaṃ?$','ṃ',s)); return r and r+N(' দুটি')
    if s.endswith('kādi'):
        r=cat(s[:-4]+'kaṃ'); return r and r+N(' ইত্যাদি')
    if not m: return None
    b=m[1]
    if b in PLAIN: return PLAIN[b]
    m=re.fullmatch(r'(.+?)ādi(cha)?(duk|tik|ttik|gocchak)',b)
    if m:
        r=adi(m[1]); return r and r+N(' ইত্যাদি ')+(N('ছয় ') if m[2] else '')+N(NUMW[m[3].replace('tt','t')])
    m=re.fullmatch(r'(.+?)(duk|tik|gocchak)',b)
    if m:
        r=name(m[1]) or (name(m[1]+'t') if m[2]=='tik' else None); return r and r+'-'+N(NUMW[m[2]])
def head1(x):
    x=x[:1].lower()+x[1:]
    if x in T: return T[x]
    m=re.fullmatch(r'\((.+)\)',x)
    if m: r=head1(m[1]); return r and '('+r+')'
    m=re.fullmatch(r'(.+) \((.+)\)',x)
    if m:
        a=head1(m[1]); b=m[2].translate(DIG) if m[2].isdigit() else T.get(m[2]); return a and b and f'{a} ({b})'
    m=re.fullmatch(r'(.+?) – ?(.+)',x)
    if m: a,b=head1(m[1]),head1(m[2]); return a and b and f'{a} – {b}'
    if x.endswith('.'): r=head1(x[:-1]); return r and r+N('।')
    m=re.fullmatch(r'(.+?)paccay(o|ā|ādi)',x)
    if m:
        a=m[1]; ad=False
        if a.endswith('ādi') and not conds(a): a=a[:-3]; a=next((a+z for z in('','a','i','ā') if conds(a+z)),a); ad=True
        elif a.endswith('iādi'): a=a[:-3]; ad=True
        c=conds(a)
        if not c: return None
        t=N(' ইত্যাদি') if m[2]=='ādi' else ''
        if ad: return lst(c)+N(' ইত্যাদি প্রত্যয়')
        return (c[0]+N('-প্রত্যয়') if len(c)==1 else lst(c)+N(' প্রত্যয়'))+t
    m=re.fullmatch(r'(.+?)(ādi)?(duk|tik)(aṃ|āni|ādi)',x)
    if m:
        a=m[1]
        c=conds(a) if not m[2] else next((conds(a+z) for z in('a','i','','ā') if conds(a+z)),None)
        if m[2] and a+'ādi'=='hetuādi': c=conds('hetu')
        if c and not tb(x):
            w=N(NUMW[m[3]])
            r=lst(c)+N(' ইত্যাদি ')+w if m[2] else c[0]+'-'+w if len(c)==1 else lst(c)+' '+w
            return r+(N(' ইত্যাদি') if m[4]=='ādi' else '')
    m=re.fullmatch(r'(.+)sabhāgaṃ',x)
    if m and conds(m[1]):
        from bn7 import gen
        return gen(conds(m[1])[0])+N(' সমজাতীয়')
    if tb(x): return tb(x)
    m=re.fullmatch(r'(.+)ghaṭanā',x)
    if m and conds(m[1]): return lst(conds(m[1]))+N(' সমাবেশ')
    m=re.fullmatch(r'(dhamm\w+) (\w+)',x)
    if m and tb(m[1]) and (tb(m[2]) or T.get(m[2])): return tb(m[1])+' '+(tb(m[2]) or T[m[2]])
    m=re.fullmatch(r'(.+)padaṃ',x)
    if m:
        for z in(m[1]+'o',m[1]+'aṃ',m[1]+'ā',m[1]):
            if z in TB:
                r=tb(z); return (r[:-len(N(' এমন'))]+N(' পদ')) if r.endswith(N('এমন')) else r+N('-পদ')
        if m[1] in PADA: return PADA[m[1]]
        from bn7 import ren
        r=ren(m[1]+'o' if m[1][-1]!='i' else m[1]+'ṃ') if m[1][-1]!='a' else ren(m[1][:-1]+'o')
        return (r[:-len(N(' এমন'))]+N(' পদ')) if r.endswith(N('এমন')) else r+(N(' পদ') if ' ' in r else N('-পদ'))
    ps=x.split('-')
    r=[cat(p) for p in ps]
    if all(r): return r[0] if len(r)==1 else r[0]+(N(' ও ') if any(' ' in y for y in r) else '-')+r[1] if len(r)==2 else None
PADA={N(k):N(v) for k,v in {'hetu':'হেতু-পদ','nevavipākanavipākadhamma':'বিপাকও নয় বিপাকধর্মীও নয় পদ','nakāmāvacara':'কামাবচর নয় পদ','dukkhāyavedanāyasampayutta':'দুঃখ বেদনার সঙ্গে সম্প্রযুক্ত পদ','sukhāyavedanāyasampayutta':'সুখ বেদনার সঙ্গে সম্প্রযুক্ত পদ','adukkhamasukhāyavedanāyasampayutta':'অদুঃখ-অসুখ বেদনার সঙ্গে সম্প্রযুক্ত পদ','adukkhamasukhavedanāyasampayutta':'অদুঃখ-অসুখ বেদনার সঙ্গে সম্প্রযুক্ত পদ'}.items()}
def head(x):
    m=re.fullmatch(r'(\*?)((?:\(?\d[\d., ()-]*)?)(.+?)(\*?)',x)
    r=head1(m[3])
    return r and m[1]+m[2].translate(DIG)+r+m[4]
if __name__=='__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8'); sys.path[:0]=['0-INBOX/temp/pipeline/pi-7-bn']; import lines7,bn7
    seen=set()
    for l in open('0-INBOX/temp/pipeline/pi-7-bn/work/m-head.tsv',encoding='utf-8'):
        x=l.rstrip('\n').split('\t')[1]; c=re.sub(r'^\*?\(?[\d., -]+\)?\.? ?|\*','',x)
        if c in seen: continue
        seen.add(c); r=head(x)
        if r and tb(c[:1].lower()+c[1:]): continue
        print(('OK ' if r else 'NO ')+c+(' = '+r if r else ''))
