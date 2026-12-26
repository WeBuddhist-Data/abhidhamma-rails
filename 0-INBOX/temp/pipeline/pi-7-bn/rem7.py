"""Bengali pi-7: the editor's remarks, clause by clause. rem(text) -> Bengali, or raises Miss. Exact remarks stay in lines7 (REM)."""
import re
import bn7
from bn7 import N,TB,CB,Miss,gen,ins,count,clit,low,VOWEL
import heads7
def D(s): return {N(a.strip()):N(b.strip()) for a,b in (l.split(' = ',1) for l in s.strip().split('\n') if l.strip())}
W=D('''
evaṃ = এভাবে
yathā = যেমন
ettha = এখানে
idha = এখানে
iha = এখানে
idhāpi = এখানেও
sabbattha = সর্বত্র
tathā = তেমন
ca = ও
natthi = নেই
atthi = আছে
labbhanti = পাওয়া যায়
labbhati = পাওয়া যায়
labhati = পাওয়া যায়
vattati = চলে
vaṭṭati = চলে
pana = কিন্তু
honti = হয়
chijjanti = বাদ পড়ে
mūlaṃ = গোড়ার অংশ
mūlā = গোড়ার অংশ
mūlāni = গোড়ার অংশ
pucchitabbaṃ = জিজ্ঞাসা করতে হবে
pucchitabbā = জিজ্ঞাসা করতে হবে
kattabbaṃ = করতে হবে
gaṇatabbaṃ = গণনা করতে হবে
gaṇitabbāni = গণনা করতে হবে
naṇitaṃ = গণনা করা হয়েছে
vitthāratabbaṃ = বিস্তার করতে হবে
vitthārebbaṃ = বিস্তার করতে হবে
gahetabbā = নিতে হবে
ṭhapetabbo = রাখতে হবে
chaḍḍetabbaṃ = ছেড়ে দিতে হবে
pekkhitabbaṃ = দেখতে হবে
daṭṭhabbaṃ = দেখতে হবে
parivattetabbaṃ = পালটাতে হবে
ñātabbaṃ = জানতে হবে
dassito = দেখানো হয়েছে
vitthāritaṃ = বিস্তার করা হয়েছে
vitthārito = বিস্তার করা হয়েছে
vitthāritā = বিস্তার করা হয়েছে
vibhattaṃ = ভাগ করা হয়েছে
vibhattā = ভাগ করা হয়েছে
samuddiṭṭhaṃ = ভালোভাবে দেখানো হয়েছে
katā = করা হয়েছে
parivattanti = পালটায়
saṅkhitaṃ = সংক্ষিপ্ত
sadisaṃ = সদৃশ
sadiso = সদৃশ
sadisā = সদৃশ
ekasadisaṃ = একই রকম
ninnānaṃ = পার্থক্যহীন
nānattaṃ = পার্থক্য
nānaṃ = পার্থক্য
vitthārena = বিস্তারিতভাবে
avasesaṃ = অবশিষ্ট
idaṃ = এই
idampi = এটিও
imaṃ = এই
imāni = এই
ime = এই
imesaṃ = এই
imāsu = এই
imepi = এই
imampi = এই
imasmiṃ = এই
imesampi = এই
eso = এটাই
etena = এই
iminā = এই
etenupāyena = এই উপায়ে
upāyena = উপায়ে
kāraṇena = কারণে
itare = অন্য
itarepi = অন্য
sabbe = সব
sabbā = সব
sabbo = সব
sabbaṃ = সব
sabbāni = সব
sabbesaṃ = সব
sabbesampi = সব
sabbepi = সব
dve = দুটি
dveyeva = কেবল দুটি
tīṇeva = কেবল তিনটি
tīṇiyeva = কেবল তিনটি
ekaṃyeva = কেবল একটি
ekameva = কেবল একটি
sattameva = কেবল সাতটি
ekavīsatimeva = কেবল একুশটি
ekavīsa = একুশটি
ekavīsati = একুশটি
ekaṃ = একটি
eko = একটি
tisso = তিনটি
cattāro = চারটি
tiṇṇannaṃ = তিনটির
tiṇṇaṃ = তিনটির
dvīsu = দুটিতে
tīsu = তিনটিতে
chasu = ছয়টিতে
pañha = প্রশ্ন
pañho = প্রশ্ন
pañhāyeva = কেবল প্রশ্ন
pañhāsu = প্রশ্নে
padesu = পদে
padaṃ = পদ
padā = পদ
padānaṃ = পদের
padassa = পদের
mūlapade = মূল পদে
paccayāni = প্রত্যয়
paccayā = প্রত্যয়
paccayaṃ = প্রত্যয়
sabbapaccayā = সব প্রত্যয়
catuvīsatipaccayā = চব্বিশটি প্রত্যয়
tevīsatipaccayā = তেইশটি প্রত্যয়
vārā = পর্ব
paripuṇṇāni = পরিপূর্ণ
sampuṇṇā = সম্পূর্ণ
kātūna = করে
ñatvā = জেনে
ṭhapetvā = বাদ দিয়ে
chaḍḍetvā = ছেড়ে
upadhāretvā = বিবেচনা করে
pūretvā = পূরণ করে
pūritvā = পূরণ করে
gaṇentena = গণনা করার সময়
anumajjantena = ধাপে ধাপে দেখে
paṭisandhi = প্রতিসন্ধি
paṭisandhikaṃ = প্রতিসন্ধিযুক্ত
paṭisandhikāni = প্রতিসন্ধিযুক্ত
paṭisandhiyaṃ = প্রতিসন্ধিতে
paṭisandhiyā = প্রতিসন্ধিতে
paṭisandhikkhaṇepi = প্রতিসন্ধিক্ষণেও
pavattiyeva = কেবল প্রবাহ
pavattimeva = কেবল প্রবাহ
pavatte = প্রবাহে
pavattipaṭisandhiyo = প্রবাহ ও প্রতিসন্ধি
mahābhūtā = মহাভূত
mahābhūte = মহাভূত
mahābhūtaṃ = মহাভূত
khandhā = স্কন্ধ
yāvāsevanā = অনুশীলন পর্যন্ত
nahetū = হেতু নয় এমন
nahetumhi = না-হেতুতে
missake = মিশ্রে
arūpamissake = অরূপ-মিশ্রে
rūpamissake = রূপ-মিশ্রে
suddhake = শুদ্ধে
suddhike = শুদ্ধে
atirekaṃ = অতিরিক্ত
atirekā = অতিরিক্ত
arūpeyeva = কেবল অরূপে
arūpāyeva = কেবল অরূপ
arūpaṃyeva = কেবল অরূপ
arūpameva = কেবল অরূপ
arūpapañhameva = কেবল অরূপ-প্রশ্ন
arūpapañhāyeva = কেবল অরূপ-প্রশ্ন
antimadukaṃ = শেষ দ্বিক
paṭhamagamanaṃ = প্রথম পদ্ধতি
paṭhamagamanaṃyeva = কেবল প্রথম পদ্ধতি
dutiyagamanaṃ = দ্বিতীয় পদ্ধতি
gamanaṃ = পদ্ধতি
taṃyeva = সেই
paṭhamo = প্রথমটি
paṭhame = প্রথমটিতে
dutiyaṃ = দ্বিতীয়
dutiye = দ্বিতীয়টিতে
paṭhamaghaṭane = প্রথম সমাবেশে
paṭhamaghaṭanāyaṃ = প্রথম সমাবেশে
dutiyaghaṭane = দ্বিতীয় সমাবেশে
paṭhamaghaṭanānayena = প্রথম সমাবেশের পদ্ধতিতে
paṭhamapañhā = প্রথম প্রশ্ন
gaṇitakena = গণনা দিয়ে
nayena = পদ্ধতিতে
nayavasena = পদ্ধতি অনুসারে
purimanayeneva = আগের পদ্ধতিতেই
ārammaṇanayena = আলম্বনের পদ্ধতিতে
ācayagāminayena = আচয়গামীর পদ্ধতিতে
kusalanayaṃ = কুশলের পদ্ধতি
pītinayaṃ = প্রীতির পদ্ধতি
paṭiccanaye = নির্ভরতার পদ্ধতিতে
pākatikā = যথারীতি
pakatikāyeva = যথারীতিই
ettakāyeva = কেবল এতগুলো
tattakā = ততগুলোই
tattakāva = ততগুলোই
ekekassa = এক একটির
ekekaṃ = এক একটি
ante = শেষে
agge = শেষে
heṭṭhā = আগে
vuṭṭhānaṃ = ব্যুত্থান
āvajjanā = মন ফেরানো
pavatti = প্রবাহ
sabbaṭṭhāne = সব জায়গায়
utusamuṭṭhānaṃ = ঋতুসমুত্থান
cittasamuṭṭhānameva = কেবল চিত্তসমুত্থান
itaresu = অন্যগুলোতে
imesu = এগুলোতে
imamhi = এই
majjhime = মাঝে
ekūnavīsati = উনিশটি
ete = এগুলো
pavesetvā = যোগ করে
nadassane = “দর্শন নয়” পদে
cittasamuṭṭhānarūpeneva = কেবল চিত্তসমুত্থান-রূপ দিয়ে
uppādī = উৎপত্তিশীল
āvajjanaṃ = মন ফেরানো
ekamūlakaṃ = একমূলক
channaṃ = ছয়টির
catūsu = চারটিতে
sattasu = সাতটিতে
navasu = নয়টিতে
tayo = তিনটি
paccavekkhitvā = ভালোভাবে দেখে
pūretukāmena = পূরণ করতে ইচ্ছুক ব্যক্তিকে
natthivigatapaccayaṃ = অনুপস্থিতি ও বিগত প্রত্যয়
tividharūpasaṅgahena = তিন প্রকার রূপ-সংগ্রহ দিয়ে
avasesāni = অবশিষ্টগুলো
paṭisandhipavatti = প্রতিসন্ধি ও প্রবাহ
assādanā = আস্বাদন
vatthuṃ = বস্তু
paccanīyādīni = প্রতিলোম ইত্যাদি
paccanīyagaṇanā = প্রতিলোম-গণনা
paccanīyānulomagaṇanā = প্রতিলোম-অনুলোম-গণনা
paccanīyavibhaṅgagaṇanāpi = প্রতিলোম-বিভঙ্গের গণনাও
paccanīyavibhaṅgo = প্রতিলোম-বিভঙ্গ
paccanīyavibhaṅge = প্রতিলোম-বিভঙ্গে
paccanīyavāro = প্রতিলোম পর্ব
paccayagaṇanā = প্রত্যয়-গণনা
paṭiccagaṇanā = নির্ভরতা পর্বের গণনা
paṭiccavāragaṇanā = নির্ভরতা পর্বের গণনা
anulomapadā = অনুলোম-পদ
anulomapadāni = অনুলোম-পদ
anulomamātikā = অনুলোম-মাতিকা
gaṇanavāro = গণনা পর্ব
gaṇanāhi = গণনার
saddhiṃ = সঙ্গে
saha = সঙ্গে
sahajātavārādi = সহজাত পর্ব ইত্যাদি
paṭiccavārādīsu = নির্ভরতা পর্ব ইত্যাদিতে
aññamaññanissayapaccayā = পারস্পরিক ও আশ্রয় প্রত্যয়
natthi-vigataṃ = অনুপস্থিতি ও বিগত
nādhipati = না-অধিপতি
mātikā = মাতিকা
nānākkhaṇikā = ভিন্ন-ক্ষণিক
pañcāyatanañca = পাঁচ আয়তন ও
vatthuñca = বস্তু
dukamūlakaṃ = দ্বিকমূলক
dukamūle = দ্বিকমূলে
dukamūlāni = দ্বিকমূলগুলো
kusalattikameva = কেবল কুশল-ত্রিক
bhāvanā = ভাবনা
vimati = সংশয়
nīvaraṇā = নীবরণ
sabbamūlakaṃ = সর্বমূলক
majjhe = মাঝে
gocchakaṃ = গুচ্ছ
gocchakā = গুচ্ছ
nahetupañhā = না-হেতু প্রশ্ন
ghaṭane = সমাবেশে
jhāne = ধ্যানে
dukaṃ = দ্বিক
duke = দ্বিকে
dukattayaṃ = দ্বিক তিনটি
dukatike = দ্বিক-ত্রিকে
nakammeneva = কেবল না-কর্মে
vibhajanā = বিভাজন
vibhāgo = বিভাগ
garukārammaṇāyeva = কেবল গুরুত্ব-দেওয়া আলম্বন
''')
ITEM=re.compile(r'(pi|ñca)$')
def cap(b): return b
def sd(w):
    """X-sadisaṃ -> X-এর সদৃশ"""
    m=re.fullmatch(r'(.+?)sadis(aṃ|o|ā|āni)',w)
    if not m or not m[1]: return None
    x=m[1]
    b=None
    if w in TB: return TB[w][0]
    m2=re.fullmatch(r'(.+duka)(kusala|akusala|abyākata)',x)
    if m2: b=heads7.cat(m2[1]); b=b and b+'-'+N({'kusala':'কুশল','akusala':'অকুশল','abyākata':'অব্যাকৃত'}[m2[2]])
    if not b and x.endswith('paccaya'): c=heads7.conds(x[:-7]); b=c and c[0]+N('-প্রত্যয়')
    if not b:
        c=heads7.conds(x); b=c and c[0]
    if not b and x.endswith('vāra'): b=TB.get(x+'o',TB.get(x+'ṃ',[None]))[0] if x!='paṭiccavāra' else N('নির্ভরতা পর্ব')
    if not b: b=XS.get(x)
    if not b and re.search('(tika|duka|gocchaka)$',x): b=heads7.cat(x)
    if not b:
        for y in(x+'ṃ',x[:-1]+'o',x+'o'):
            try: b=bn7.ren(y); break
            except Miss: pass
    return b and gen(b)+N(' সদৃশ')
XS=D('''
paṭicca = নির্ভরতা পর্ব
paccaya = প্রত্যয় পর্ব
paṭhamagamana = প্রথম পদ্ধতি
dutiyagamana = দ্বিতীয় পদ্ধতি
purimagamana = আগের পদ্ধতি
anulomasahajāta = অনুলোম সহজাত
anulomapaṭicca = অনুলোম নির্ভরতা পর্ব
anuloma = অনুলোম
anantarapaccaya = অনন্তর-প্রত্যয়
dassanaduka = দর্শন-দ্বিক
dutiyaupanissaya = দ্বিতীয় প্রবল-আশ্রয়
sahajātapaccayavāra = সহজাত-প্রত্যয়ের পর্ব
kusalattikapañha = কুশল-ত্রিকের প্রশ্ন
āmasana = পদের উল্লেখ
micchatta = মিথ্যাত্ব
kusalasavitakka = কুশল সবিতর্ক
pavatti = প্রবাহ
paccanīya = প্রতিলোম
paṭhamaduka = প্রথম দ্বিক
arūpaduka = অরূপ-দ্বিক
lokiyalokuttaraduka = লৌকিক-লোকোত্তর-দ্বিক
lokiyalokuttaradukakusala = লৌকিক-লোকোত্তর-দ্বিক-কুশল
lokiyalokuttaragamana = লৌকিক-লোকোত্তরের পদ্ধতি
saṃkiliṭṭhasaṃkilesikattika = সংক্লিষ্ট-সংক্লেশিক-ত্রিক
hetu = হেতু
kenaciviññeyya = কোনো একটির দ্বারা জ্ঞাতব্য
pahātabbahetukaduka = পরিত্যাজ্য-হেতুক-দ্বিক
pahātabbaduka = পরিত্যাজ্য-দ্বিক
apariyāpanna = অন্তর্ভুক্ত নয় এমনটি
cittasampayuttaduka = চিত্ত-সম্প্রযুক্ত-দ্বিক
āsavagocchakakusalattika = আসব-গুচ্ছ-কুশল-ত্রিক
uppannattikaatthi = উৎপন্ন-ত্রিকের উপস্থিতি

viññeyyakusala = জ্ঞাতব্য কুশল
''')
VARS={'paṭicca':'নির্ভরতা','sahajāta':'সহজাত','paccaya':'প্রত্যয়','nissaya':'আশ্রয়','saṃsaṭṭha':'সংশ্লিষ্ট','sampayutta':'সম্প্রযুক্ত','pañhā':'প্রশ্ন'}
VARS={N(k):N(v) for k,v in VARS.items()}
def base(w):
    """one word without an enclitic"""
    if w in W: return W[w]
    c=count(w)
    if c: return c
    m=re.fullmatch(r'(paṭicca|sahajāta|paccaya|nissaya|saṃsaṭṭha|sampayutta|pañhā)vār(o|aṃ|e|assa|ā|aṃ)',w)
    if m:
        b=VARS[m[1]]+N(' পর্ব'); return {'e':b+'ে','assa':b+'ের'}.get(m[2],b)
    s=sd(w)
    if s: return s
    m=re.fullmatch(r'(.+?)paccay(o|aṃ|ā|e|amhi)',w)
    if m and heads7.conds(m[1]): return heads7.lst(heads7.conds(m[1]))+N('-প্রত্যয়')+('ে' if m[2] in('ā','e','amhi') else '')
    l=bn7.loc(w)
    if l: return l
    c=heads7.conds(w) or (heads7.conds(w[:-1]) if w.endswith('ṃ') else None)
    if c: return c[0]
    m=re.fullmatch(r'(.+?)mūl(?:ak)?(aṃ|ā|e|āni|assa)',w)
    if m:
        x=m[1]; c=heads7.conds(x); b=c[0] if c else None
        if not b:
            for y in(x[:-1]+'o',x+'ṃ',x[:-1]+'ā'):
                try: b=bn7.ren(y); break
                except Miss: pass
        if b:
            if b.endswith(N(' এমন')): b='“'+b[:-len(N(' এমন'))]+'”'+N(' মূল') 
            else: b=b+N('মূলক')
            return b+('ে' if m[2]=='e' else 'ের' if m[2]=='assa' else '')
    if re.search(r'(tik|duk|gocchak)(aṃ|e|ā|āni|assa|o)$',w):
        x=re.sub(r'(aṃ|e|ā|āni|assa|o)$','aṃ',w); b=heads7.cat(x)
        if b: return b+('ে' if w.endswith('e') else 'ের' if w.endswith('assa') else '')
    if w in TB:
        b=TB[w][0]
        if bn7.BADREN.search(b): return b
        if b.endswith(N(' এমন')): return b if not w.endswith('e') else '“'+b[:-len(N(' এমন'))]+N('” পদে')
        if w.endswith(('assa','ānaṃ')) and w not in('pañhānaṃ',): return gen(b)
        if w=='pañhānaṃ': return gen(b)
        if w.endswith('e') and not b.endswith(('ে','তে')) and w not in('kate',): return ins(b)
        return b
    b=bn7.ren(w)
    if b.endswith(N(' এমন')): return b if not w.endswith('e') else '“'+b[:-len(N(' এমন'))]+N('” পদে')
    if w.endswith('assa'): return gen(b)
    if w.endswith('e'): return ins(b)
    return b
def word(w):
    """(Bengali, has 'pi')"""
    if w.startswith('"') or w.endswith('"'): raise Miss('quote '+w)
    if w in W: return W[w],False
    for a,z in(('mpi','ṃ'),('pi','')):
        if w.endswith(a) and len(w)>4:
            try: return base(w[:-len(a)]+z),True
            except Miss: pass
            if a=='pi':
                try: return base(w[:-2]),True
                except Miss: pass
    m=re.fullmatch(r'(.+?)(nti|ti)',w)
    if m:
        try: return '“'+base(m[1]+('ṃ' if m[2]=='nti' else ''))+N('” বলে'),False
        except Miss: pass
    m=re.fullmatch(r'(.+?)(yeva|meva|eva|va)',w)
    if m:
        if 'sadis' in m[1]:
            try: return re.sub(N('র সদৃশ$'),N('রই সদৃশ'),base(m[1]+('ṃ' if m[2]=='meva' else ''))),False
            except Miss: pass
        for z in((m[1]+'ṃ',) if m[2]=='meva' else (m[1],m[1]+'a',m[1]+'ṃ')):
            try: return N('কেবল ')+base(z),False
            except Miss: pass
    m=re.fullmatch(r'(.+?)ñca',w)
    if m:
        try: return base(m[1]+'ṃ')+N(' ও'),False
        except Miss: pass
    return base(w),False
def joinpi(xs):
    """A, B ও Cও"""
    if len(xs)>1: xs=[y for x in xs for y in x.split(N(' ও '))]
    return xs[0]+'ও' if len(xs)==1 else ', '.join(xs[:-1])+' ও '+xs[-1]+'ও'
VERB=re.compile(N(r'(হবে|হয়েছে|যায়|আছে|নেই|চলে|হয়)$'))
PH=D('''
imāni padāni = এই পদগুলো
avasesāni padāni = অবশিষ্ট পদগুলো
imesu padesu = এই পদগুলোতে
imesu dvīsu = এই দুটিতে
imesu catūsupi = এই চারটিতেই
itare dvepi gaṇanā = অন্য দুটি গণনাও
itare dvepi = অন্য দুটিও
itarepi pañhā = অন্য প্রশ্নগুলোও
avasesesu dvīsu = অবশিষ্ট দুটিতে
channampi imesaṃ = এই ছয়টিরই
imaṃ nānākaraṇaṃ = এটাই পার্থক্য
āmasanaṃ nānākaraṇaṃ = পদের উল্লেখে পার্থক্য
āmasanaṃ nānaṃ = পদের উল্লেখে পার্থক্য
paṭhamaṃ gaṇitakena = প্রথমটি গণনা দিয়ে
dutiyaṃ gaṇitakena = দ্বিতীয়টি গণনা দিয়ে
tatiyaṃ gaṇitakena = তৃতীয়টি গণনা দিয়ে
dve pañhāyeva = কেবল দুটি প্রশ্ন
tīsu padesu = তিনটি পদে
tīsuyeva padesu = কেবল তিনটি পদে
imāsu tīsupi pañhāsu = এই তিনটি প্রশ্নেই
saha gaṇanāhi = গণনাসহ
imampi dukaṃ = এই দ্বিকও
itarepi dve gaṇanā = অন্য দুটি গণনাও
itarepi tīṇi pañhā = অন্য তিনটি প্রশ্নও
itarepi dve pañhā = অন্য দুটি প্রশ্নও
itarepi tīṇi = অন্য তিনটিও
itarepi dve = অন্য দুটিও
imepi dve = এই দুটিও
avasesāpi dve gaṇanā = অবশিষ্ট দুটি গণনাও
ekampi vuṭṭhānaṃ = একটি ব্যুত্থানও
ekekampi cakkaṃ = এক একটি চক্রও
ekekassa padassa = এক একটি পদের
dvinnampi mūlā = দুটিরই গোড়ার অংশ
tiṇṇampi = তিনটিরই
idaṃ nānākaraṇaṃ = এটাই পার্থক্য
idaṃ nānattaṃ = এটাই পার্থক্য
imaṃ nānaṃ = এটাই পার্থক্য
idaṃ nānaṃ = এটাই পার্থক্য
idaṃ vitthāretabbaṃ = এটি বিস্তার করতে হবে
idaṃ kātabbaṃ = এটি করতে হবে
paṭhamaṃ kātabbaṃ = প্রথমে করতে হবে
imassa sadisāyeva = এরই সদৃশ
nakamme gaṇite = না-কর্ম গণনা করা হলে
na jhāne = না-ধ্যানে
dukkhāya vedanāya sampayuttapaṭisandhi = দুঃখ বেদনার সঙ্গে সম্প্রযুক্ত প্রতিসন্ধি
''')
SX=D('''
evaṃ itarepi dve gaṇanā ca nissayavāro ca kātabbo = এভাবে অন্য দুটি গণনা ও আশ্রয় পর্বও করতে হবে
yathā yathā labbhati taṃ taṃ kātabbaṃ = যেখানে যেভাবে পাওয়া যায়, সেখানে সেভাবে করতে হবে
ekaṃ, paripuṇṇaṃ, sekkhañca, nevasekkhanāsekkhañca, ghaṭanā paripuṇṇā, dvepi kātabbā = একটি, পরিপূর্ণ, শৈক্ষ্য এবং “শৈক্ষ্যও নয় অশৈক্ষ্যও নয়”, সমাবেশ পরিপূর্ণ, দুটিই করতে হবে
yāva vatthu nahetū ca khandhā tāva kātabbaṃ = বস্তু ও হেতু নয় এমন স্কন্ধ পর্যন্ত করতে হবে
pucchitabbaṃ mūlaṃ = গোড়ার অংশ জিজ্ঞাসা করতে হবে
paripuṇṇaṃ, ajjhattikā mahābhūtā ca āhārasamuṭṭhānañca = পরিপূর্ণ, অভ্যন্তরীণ মহাভূত ও আহারসমুত্থান
ekekaṃ paccayaṃ mūlakaṃ kātūna sajjhāyantena gaṇetabbāti = এক একটি প্রত্যয়কে মূলক করে আবৃত্তি করার সময় গণনা করতে হবে
kusalattikassa gaṇanato upādinnattike gaṇanā gambhīrā sukhumatarā ca, evaṃ kātūna asammohantena gaṇetabbaṃ = কুশল-ত্রিকের গণনার চেয়ে গৃহীত-ত্রিকে গণনা গভীর ও আরও সূক্ষ্ম, এভাবে করে বিভ্রান্ত না হয়ে গণনা করতে হবে
dassane ekaṃ, nadassane dve = দর্শনে একটি, “দর্শন নয়” পদে দুটি
phoṭṭhabbāyatanaṃ kāyaviññāṇassāti idaṃ natthi = “স্পর্শযোগ্য-আয়তন কায়-বিজ্ঞানের” এটি নেই
sahetuko ceva na ca hetumūlakaṃ tīṇipi ekasadisā = “সহেতুক কিন্তু হেতু নয়” মূলক তিনটিই একই রকম
yāva asaññasattā moho natthi = অসংজ্ঞসত্ত্ব পর্যন্ত, মোহ নেই
yāva asaññasattā mahābhūtā = অসংজ্ঞসত্ত্বের মহাভূত পর্যন্ত
yāva āvajjanā sabbaṃ kātabbaṃ = মন ফেরানো পর্যন্ত সব করতে হবে
evaṃ imampi dukaṃ vitthāretabbaṃ, ninnānākaraṇaṃ ṭhapetvā lokuttaraṃ = এভাবে এই দ্বিকও বিস্তার করতে হবে, লোকোত্তর বাদ দিয়ে, পার্থক্যহীন
idha purimā purimāti natthi = এখানে “পূর্ববর্তী পূর্ববর্তী” নেই
purimā purimā bahiddhāti nānākaraṇaṃ, taṃyeva gamanaṃ = “পূর্ববর্তী পূর্ববর্তী বাহ্যিক”, এটাই পার্থক্য, পদ্ধতি একই
evaṃ paccanīyādīni gaṇanāpi sampayuttavārepi sabbe kātabbā = এভাবে প্রতিলোম ইত্যাদি গণনা ও সম্প্রযুক্ত পর্বেও সব করতে হবে
evaṃ pavattipaṭisandhi satta pañhā vibhajitabbā, rūpajīvitindriyañca ante ante = এভাবে প্রবাহ ও প্রতিসন্ধি সাতটি প্রশ্ন ভাগ করতে হবে, আর শেষে শেষে রূপজীবিত-ইন্দ্রিয়
āmasanaṃ nānākaraṇaṃ upādānadukasadisaṃ nava pañhā = পদের উল্লেখে পার্থক্য, উপাদান-দ্বিকের সদৃশ, নয়টি প্রশ্ন
nabhāvanāya pahātabbabhājanakāraṇe nānākkhaṇikā labbhati = “ভাবনা দ্বারা পরিত্যাজ্য নয়” ভাগ করার কারণে ভিন্ন-ক্ষণিক পাওয়া যায়
yāva asaññasattāpi = অসংজ্ঞসত্ত্ব পর্যন্তও
ārammaṇepi adhipatiyāpi sappītikadukasadisā, sukhanti nānākaraṇaṃ = আলম্বনে ও অধিপতিতেও সপ্রীতিক-দ্বিকের সদৃশ, “সুখ” এটাই পার্থক্য
yathā savitakkadukaṃ sampayuttavāro evaṃ kātabbo = সবিতর্ক-দ্বিক যেমন, তেমন সম্প্রযুক্ত পর্ব করতে হবে
itare dve anantarūpanissayo pakatūpanissayoyeva = অন্য দুটি কেবল অনন্তর-প্রবল-আশ্রয় ও স্বাভাবিক প্রবল-আশ্রয়
saṃkhittaṃ, anuloma paccanīyaṃ = সংক্ষিপ্ত, অনুলোম-প্রতিলোম
kenaci viññeyyaṃ akusalampi kenaci viññeyyaṃ abyākatampi kenaci viññeyyakusalasadisaṃ vitthāretabbaṃ = কোনো একটির দ্বারা জ্ঞাতব্য অকুশল ও কোনো একটির দ্বারা জ্ঞাতব্য অব্যাকৃতও কোনো একটির দ্বারা জ্ঞাতব্য কুশলের সদৃশভাবে বিস্তার করতে হবে
akusalaṃ dhammaṃ paṭicca = অকুশল ধর্মের উপর নির্ভর করে
abyākataṃ dhammaṃ paṭicca = অব্যাকৃত ধর্মের উপর নির্ভর করে
etena upāyena kusalākusaladukaṃ kusalattikameva ettha vaṭṭati = এই উপায়ে কুশল-অকুশল-দ্বিক, অর্থাৎ কেবল কুশল-ত্রিক, এখানে চলে
yāva pañhāvārepi ekaṃ = প্রশ্ন পর্ব পর্যন্তও একটি
pañhāvāre na sadisaṃ = প্রশ্ন পর্বে সদৃশ নয়
etena upāyena kenaci naviññeyye ekūnavīsati pañhā kātabbā = এই উপায়ে “কোনো একটির দ্বারা জ্ঞাতব্য নয়” পদে উনিশটি প্রশ্ন করতে হবে
dukkhāya vedanāya sampayuttaabyākatamūlaṃ adukkhamasukhāya vedanāya sampayuttaabyākatamūlampi kātabbaṃ = দুঃখ বেদনার সঙ্গে সম্প্রযুক্ত অব্যাকৃতমূলক ও অদুঃখ-অসুখ বেদনার সঙ্গে সম্প্রযুক্ত অব্যাকৃতমূলকও করতে হবে
ajjhattattiko na labbhati paṭiccavārādīsu = নির্ভরতা পর্ব ইত্যাদিতে অভ্যন্তরীণ-ত্রিক পাওয়া যায় না
nasaṅkhataṃ nasappaccayasadisaṃ = “সংস্কৃত নয়” পদ “সপ্রত্যয় নয়” পদের সদৃশ
nasāsavaṃ naanidassanasappaṭighamūlassa purimanayena tīṇi pañhā = “সাসব নয় ও অনিদর্শন-সপ্রতিঘ নয়” মূলের আগের পদ্ধতিতে তিনটি প্রশ্ন
naāsavañceva naanāsavaṃ naanidassanasappaṭighamūlepi purimanayena tīṇiyeva = “আসব নয় ও অনাসব নয়, অনিদর্শন-সপ্রতিঘ নয়” মূলেও আগের পদ্ধতিতে কেবল তিনটি
cattāri gaṇitakena dve dve pañhā kātabbā = চারটি, গণনা দিয়ে দুটি দুটি প্রশ্ন করতে হবে
naakusalaṃ naabyākataṃ natthi = “অকুশল নয় ও অব্যাকৃত নয়” নেই
apariyāpannasadisaṃ cha pañhā = “অন্তর্ভুক্ত নয়” পদের সদৃশ ছয়টি প্রশ্ন
nocittasahabhū mūlaṃyeva labbhati, cittasamuṭṭhānadukasadisā = “চিত্তসহভূ নয়” পদের কেবল গোড়ার অংশ পাওয়া যায়, চিত্তসমুত্থান-দ্বিকের সদৃশ
nakāmāvacaraṃ paṭiccavārasadisaṃ ninnānaṃ, idha sabbe mahābhūtā kātabbā = “কামাবচর নয়” পদ নির্ভরতা পর্বের সদৃশ, পার্থক্যহীন, এখানে সব মহাভূত করতে হবে
sahajātapaccayavārasadisaṃ ninnānākaraṇaṃ, paṭhamagamanasadisaṃyeva = সহজাত প্রত্যয় পর্বের সদৃশ, পার্থক্যহীন, প্রথম পদ্ধতিরই সদৃশ
yathā paṭiccavāre hetupaccaye evaṃ vitthāretabbā dasa pañhā = নির্ভরতা পর্বে হেতু-প্রত্যয়ে যেমন, তেমন দশটি প্রশ্ন বিস্তার করতে হবে
āvajjanāpi vuṭṭhānampi evaṃ samuddiṭṭhaṃ saṃkhittaṃ = মন ফেরানো ও ব্যুত্থানও এভাবে ভালোভাবে দেখানো হয়েছে, সংক্ষিপ্ত
''')
PHK={tuple(k.split(' ')):v for k,v in PH.items()}
NUMPI=re.compile(N(r'টিই (প্রশ্ন|প্রত্যয়|গণনা|পর্ব|পদ্ধতি|গুচ্ছ|প্রবল-আশ্রয়|পদ)(?![-\w])'))
def tidy(r):
    r=NUMPI.sub(lambda m:N('টি ')+m[1]+N('ই'),r)
    r=re.sub(N(r'(হবে|যায়) (?!না)(?=\S)'),r'\1, ',r)
    r=re.sub(N(r'(সদৃশ|পার্থক্যহীন) (পার্থক্যহীন|পদের উল্লেখে)'),r'\1, \2',r)
    return r
def clause(s): return tidy(clause0(s))
def clause0(s):
    s=s.strip(' ')
    if not s: return ''
    ws=s.split(' ')
    if 'yāva' in ws[1:]:
        k=ws.index('yāva'); return clause(' '.join(ws[:k]))+N(', ')+clause(' '.join(ws[k:]))
    # yāva N … (tāva) V : up to N
    if ws[0]=='yāva' and len(ws)>1:
        r=ws[1:]; v=[]
        if 'tāva' in r: k=r.index('tāva'); r,v=r[:k],r[k+1:]
        else:
            while r and re.search(r'tabb',r[-1]): v.insert(0,r.pop())
        a=seq(r); 
        return a+N(' পর্যন্ত')+(' '+seq(v) if v else '')
    return seq(ws)
def seq(ws):
    out=[]; pend=[]; cas=[]; loc=None
    def flush():
        nonlocal pend,loc,cas
        if pend: out.append(joinpi(pend)); pend=[]; loc=None
        if cas: out.append(', '.join(cas[:-1])+N(' ও ')+cas[-1] if len(cas)>1 else cas[0]+N('ও')); cas=[]
    i=0
    while i<len(ws):
        w=ws[i]
        for n in(4,3,2,1):
            if tuple(ws[i:i+n]) in PHK: break
        else: n=0
        if n: flush(); out.append(PHK[tuple(ws[i:i+n])]); i+=n; continue
        if w=='na' and i+1<len(ws):
            flush(); b,_=word(ws[i+1]); out.append(b+N(' না')); i+=2; continue
        if w in('dassanena','bhāvanāya') and ws[i+1:i+2] and ws[i+1].startswith('pahātabb'):
            x=ws[i+1]; b,_=word(x); flush(); out.append((N('দর্শন') if w[0]=='d' else N('ভাবনা'))+N(' দ্বারা ')+b); i+=2; continue
        if w=='dassanena' and ws[i+1:i+2] and ws[i+1].startswith('sadis'):
            flush(); out.append(N('দর্শনের সদৃশ')); i+=2; continue
        if w=='iminā' and ws[i+1:i+2] and ws[i+1].startswith('sadis'): flush(); out.append(N('এর সদৃশ')); i+=2; continue
        if w.endswith('ñca') and len(w)>5 and w not in W:
            if pend: flush()
            cas.append(base(w[:-3]+'ṃ')); i+=1; continue
        if ws[i+1:i+2]==['ca']:
            if pend: flush()
            cas.append(word(w)[0]); i+=2; continue
        b,p=word(w)
        if p and re.search(N('ট(ি|িতে|ির)$'),b): flush(); out.append(b+N('ই'))
        elif p:
            l=w.endswith(('epi','supi','iyāpi'))
            if cas or(pend and l!=loc): flush()
            pend.append(b); loc=l
        else: flush(); out.append(b)
        i+=1
    flush()
    r=' '.join(out)
    r=re.sub(N(r'সদৃশ (?=(?:বিস্তার|ভাগ|গণনা|করতে|এভাবে বিস্তার))'),N('সদৃশভাবে '),r)
    return r
HOW=re.compile(N(r' ((?:গণনা|বিস্তার|ভাগ) করা|দেখানো) হয়েছে$'))
def sentence(s):
    """without its full stop"""
    if s in SX: return SX[s]
    s=s.replace('saṃsaṭṭhavāro sampayuttavāropi','saṃsaṭṭhavāropi sampayuttavāropi') if 'nissayavāropi saṃsaṭṭhavāro ' in s else s
    m=re.fullmatch(r'(?:(.+?),? )?[Yy]athā (.+?),? (evaṃ|tathā) (.+)',s)
    if m:
        a=clause(m[2]); pre=(rem1(m[1])+', ') if m[1] else ''
        rest=rem1(m[4]) if m[4] else ''
        if VERB.search(a): return pre+HOW.sub(N(r' যেভাবে \1 হয়েছে'),a)+N(', সেভাবে ')+rest
        return pre+a+N(' যেমন, তেমন ')+rest
    m=re.fullmatch(r'(.+?),? yathā (.+)',s)
    if m: return rem1(m[1])+N(', যেমন ')+re.sub(N('(?<!,) পার্থক্যহীন$'),N(', পার্থক্যহীন'),rem1(m[2]))
    return rem1(s)
def rem1(s):
    out=[]
    for x in re.split(r'(, |; )',low(s)):
        out.append(x if x in(', ','; ') else clause(x))
    return ''.join(out)
def rem(x):
    x=N(x)
    if '\ue000' in x:
        m=re.fullmatch(r'([^\ue000]+?)( ?\ue000)(\.?)',x)
        if not m: raise Miss('variant inside a remark: '+x)
        return rem(m[1])+m[2]+(N('।') if m[3] else '')
    x=x.replace(' .','.'); r=[]
    for part in re.split(r'( ?…[Pp]e…\.? ?|… ?|\. |\.$)',low(x)):
        if part=='' or part is None: continue
        if part.startswith('.'): r.append(N('।')+part[1:]); continue
        if '…' in part: r.append(part.replace('…pe…','…পে…').replace('…Pe…','…পে…').replace('.',N('।'))); continue
        tail=' ' if part.endswith(' ') else ''
        r.append(sentence(low(part.strip()))+tail)
    return ''.join(r)
if __name__=='__main__': pass
