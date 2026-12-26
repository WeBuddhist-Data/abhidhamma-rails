"""Pali-Bengali termbase of pi-7: each word-list key is split into stems, each stem has one Bengali word.
Senses: the short English senses of our own English pi-7 termbase. Run from the repo root."""
import re,unicodedata,sys
from functools import lru_cache
N=lambda s:unicodedata.normalize('NFC',s)
W='0-INBOX/temp/pipeline/pi-7-bn/'
# ---------- the 24 conditions: name, place form
CO={'hetu':('হেতু','হেতুতে','hetuyā'),'ārammaṇa':('আলম্বন','আলম্বনে','ārammaṇe'),'adhipati':('অধিপতি','অধিপতিতে','adhipatiyā'),
'anantara':('অনন্তর','অনন্তরে','anantare'),'samanantara':('সমনন্তর','সমনন্তরে','samanantare'),'sahajāta':('সহজাত','সহজাতে','sahajāte'),
'aññamañña':('পারস্পরিক','পারস্পরিকে','aññamaññe'),'nissaya':('আশ্রয়','আশ্রয়ে','nissaye'),'upanissaya':('প্রবল-আশ্রয়','প্রবল-আশ্রয়ে','upanissaye'),
'purejāta':('পূর্বজাত','পূর্বজাতে','purejāte'),'pacchājāta':('পশ্চাৎজাত','পশ্চাৎজাতে','pacchājāte'),'āsevana':('অনুশীলন','অনুশীলনে','āsevane'),
'kamma':('কর্ম','কর্মে','kamme'),'vipāka':('বিপাক','বিপাকে','vipāke'),'āhāra':('আহার','আহারে','āhāre'),'indriya':('ইন্দ্রিয়','ইন্দ্রিয়ে','indriye'),
'jhāna':('ধ্যান','ধ্যানে','jhāne'),'magga':('মার্গ','মার্গে','magge'),'sampayutta':('সম্প্রযুক্ত','সম্প্রযুক্তে','sampayutte'),
'vippayutta':('বিপ্রযুক্ত','বিপ্রযুক্তে','vippayutte'),'atthi':('উপস্থিতি','উপস্থিতিতে','atthiyā'),'natthi':('অনুপস্থিতি','অনুপস্থিতিতে','natthiyā'),
'vigata':('বিগত','বিগতে','vigate'),'avigata':('অবিগত','অবিগতে','avigate')}
CP='|'.join(sorted(CO,key=len,reverse=True)); LOC={v[2]:v[1] for v in CO.values()}
# ---------- adjectives and nouns: stem without its final vowel
S={}
def add(s):
    for p in s.replace('\n',';').split(';'):
        if '=' in p:
            k,v=p.split('=',1)
            for x in k.split(','): S[N(x.strip())]=N(v.strip())
for k,v in CO.items(): S[k[:-1]]=v[0]
add('''kusal=কুশল; akusal=অকুশল; abyākat=অব্যাকৃত; byākat=অব্যাকৃত; kusalākusal=কুশল-অকুশল; vipākābyākat=বিপাক-অব্যাকৃত; kiriyābyākat=ক্রিয়া-অব্যাকৃত; kiriy=ক্রিয়া
sukh=সুখ; dukkh=দুঃখ; adukkhamasukh=অদুঃখ-অসুখ; vedan=বেদনা
vipākadhammadhamm=বিপাকধর্মী-ধর্ম; nevavipākanavipākadhammadhamm=বিপাকও নয় বিপাকধর্মীও নয়
upādinn=গৃহীত; anupādinn=অগৃহীত; upādinnupādāniy=গৃহীত-উপাদানীয়; anupādinnupādāniy=অগৃহীত-উপাদানীয়; anupādinnaanupādāniy=অগৃহীত-অনুপাদানীয়
saṃkiliṭṭhasaṃkilesik=সংক্লিষ্ট-সংক্লেশিক; asaṃkiliṭṭhasaṃkilesik=অসংক্লিষ্ট-সংক্লেশিক; asaṃkiliṭṭhaasaṃkilesik=অসংক্লিষ্ট-অসংক্লেশিক; saṃkiliṭṭh=সংক্লিষ্ট; asaṃkiliṭṭh=অসংক্লিষ্ট; saṃkilesik=সংক্লেশিক; asaṃkilesik=অসংক্লেশিক
savitakkasavicār=সবিতর্ক-সবিচার; avitakkavicāramatt=অবিতর্ক-বিচারমাত্র; avitakkaavicār=অবিতর্ক-অবিচার; savitakk=সবিতর্ক; avitakk=অবিতর্ক; savicār=সবিচার; avicār=অবিচার; vitakk=বিতর্ক; vicār=বিচার
pītisahagat=প্রীতিসহগত; sukhasahagat=সুখসহগত; upekkhāsahagat=উপেক্ষাসহগত; vicikicchāsahagat=সন্দেহসহগত; uddhaccasahagat=ঔদ্ধত্যসহগত; domanassasahagat=দৌর্মনস্যসহগত; dukkhasahagat=দুঃখসহগত; sahagat=সহগত
pīt=প্রীতি; upekkh=উপেক্ষা; sappītik=সপ্রীতিক; appītik=অপ্রীতিক; vicikicch=সন্দেহ; uddhacc=ঔদ্ধত্য; domanass=দৌর্মনস্য
pahātabb=পরিত্যাজ্য; pahātabbahetuk=পরিত্যাজ্য-হেতুক; dassan=দর্শন; bhāvan=ভাবনা; dassanenapahātabb=দর্শন দ্বারা পরিত্যাজ্য; bhāvanāyapahātabb=ভাবনা দ্বারা পরিত্যাজ্য; nevadassanenanabhāvanāyapahātabb=দর্শন দ্বারাও নয় ভাবনা দ্বারাও নয় পরিত্যাজ্য
ācayagām=আচয়গামী; apacayagām=অপচয়গামী; nevācayagāmināpacayagām=আচয়গামীও নয় অপচয়গামীও নয়; sekkh=শৈক্ষ্য; asekkh=অশৈক্ষ্য; nevasekkhanāsekkh=শৈক্ষ্যও নয় অশৈক্ষ্যও নয়
paritt=সামান্য; mahaggat=মহদ্গত; appamāṇ=অপ্রমাণ; hīn=হীন; majjhim=মধ্যম; paṇīt=প্রণীত
micchatt=মিথ্যাত্ব; micchattaniyat=মিথ্যাত্বনিয়ত; sammattaniyat=সম্যকত্বনিয়ত; niyat=নিয়ত; aniyat=অনিয়ত
uppann=উৎপন্ন; anuppann=অনুৎপন্ন; uppād=উৎপত্তিশীল; atīt=অতীত; anāgat=অনাগত; paccuppann=বর্তমান
ajjhatt=অভ্যন্তরীণ; bahiddh=বাহ্যিক; ajjhattik=অভ্যন্তরীণ; bāhir=বাহ্যিক
sanidassanasappaṭigh=সনিদর্শন-সপ্রতিঘ; anidassanasappaṭigh=অনিদর্শন-সপ্রতিঘ; anidassanaappaṭigh=অনিদর্শন-অপ্রতিঘ; sanidassan=সনিদর্শন; anidassan=অনিদর্শন; sappaṭigh=সপ্রতিঘ; appaṭigh=অপ্রতিঘ
sahetuk=সহেতুক; ahetuk=অহেতুক; hetuk=হেতুক; sappaccay=সপ্রত্যয়; appaccay=অপ্রত্যয়; saṅkhat=সংস্কৃত; asaṅkhat=অসংস্কৃত; rūp=রূপ; arūp=অরূপ; rūpin=রূপী; arūpin=অরূপী
lokiy=লৌকিক; lokuttar=লোকোত্তর; viññeyy=জ্ঞাতব্য; kenaciviññeyy=কোনো কিছুর দ্বারা জ্ঞাতব্য
āsav=আসব; sāsav=সাসব; anāsav=অনাসব; saññojan=সংযোজন; saññojaniy=সংযোজনীয়; gantha=গ্রন্থি; ganth=গ্রন্থি; ganthaniy=গ্রন্থিনীয়; agantaniy,aganthaniy=অগ্রন্থিনীয়; ogh=ওঘ; yog=যোগ
nīvaraṇ=নীবরণ; nīvaraṇiy=নীবরণীয়; parāmās=পরামাস; parāmaṭṭh=পরামৃষ্ট; aparāmaṭṭh=অপরামৃষ্ট; sārammaṇ=সালম্বন; anārammaṇ=অনালম্বন
citt=চিত্ত; cetasik=চৈতসিক; acetasik=অচৈতসিক; cittacetasik=চিত্ত-চৈতসিক; cittasaṃsaṭṭh=চিত্ত-সংশ্লিষ্ট; cittavisaṃsaṭṭh=চিত্ত-বিসংশ্লিষ্ট; cittasamuṭṭhān=চিত্তসমুত্থান; cittasahabh=চিত্তসহভূ; cittānuparivatt=চিত্তানুপরিবর্তী
cittasaṃsaṭṭhasamuṭṭhān=চিত্ত-সংশ্লিষ্ট-সমুত্থান; cittasaṃsaṭṭhasamuṭṭhānasahabh=চিত্ত-সংশ্লিষ্ট-সমুত্থান-সহভূ; cittasaṃsaṭṭhasamuṭṭhānānuparivatt=চিত্ত-সংশ্লিষ্ট-সমুত্থান-অনুপরিবর্তী
upādā=মহাভূত-হতে-উৎপন্ন; upādārūp=মহাভূত-হতে-উৎপন্ন রূপ; upādān=উপাদান; upādāniy=উপাদানীয়; kiles=ক্লেশ; kāmāvacar=কামাবচর; rūpāvacar=রূপাবচর; arūpāvacar=অরূপাবচর
pariyāpann=অন্তর্ভুক্ত; apariyāpann=অন্তর্ভুক্ত নয় এমন; niyyānik=নিয্যানিক; aniyyānik=অনিয্যানিক; sauttar=সউত্তর; anuttar=অনুত্তর; saraṇ=দ্বন্দ্বযুক্ত; araṇ=দ্বন্দ্বহীন
rāg=রাগ; dos=দ্বেষ; moh=মোহ; lobh=লোভ; alobh=অলোভ; ados=অদ্বেষ; amoh=অমোহ; mān=মান; diṭṭh=দৃষ্টি; paṭigh=প্রতিঘ; thin=স্ত্যান; thinamiddh=স্ত্যানমিদ্ধ; avijj=অবিদ্যা; bhav=ভব; kām=কাম; kāmarāg=কামরাগ; kāmacchand=কাম-ছন্দ
ahirik=নির্লজ্জতা; anottapp=নির্ভয়তা; byāpād=ব্যাপাদ; abhijjh=অভিধ্যা; sīlabbataparāmās=শীলব্রত-পরামাস; idaṃsaccābhinives=এটাই-সত্য-অভিনিবেশ; kāyaganth=কায়-গ্রন্থি; diṭṭhigat=দৃষ্টিগত; diṭṭhigatavippayutt=দৃষ্টিগত-বিপ্রযুক্ত; diṭṭhigatavippayuttalobhasahagat=দৃষ্টিগত-বিপ্রযুক্ত লোভসহগত; diṭṭhupādān=দৃষ্টি-উপাদান; kāmupādān=কাম-উপাদান; diṭṭhāsav=দৃষ্টি-আসব; bhavāsav=ভব-আসব; avijjāsav=অবিদ্যা-আসব
cakkh=চক্ষু; sot=শ্রোত্র; ghān=ঘ্রাণ; jivh=জিহ্বা; kāy=কায়; man=মন; sadd=শব্দ; gandh=গন্ধ; ras=রস; phoṭṭhabb=স্পর্শযোগ্য; āyatan=আয়তন; viññāṇ=বিজ্ঞান; dhātu=ধাতু; dhāt=ধাতু; vaṇṇ=বর্ণ; sampad=সম্পদ
cakkhuviññāṇ=চক্ষু-বিজ্ঞান; kāyaviññāṇ=কায়-বিজ্ঞান; pañcaviññāṇ=পঞ্চবিজ্ঞান; catuviññāṇ=চার বিজ্ঞান; manoviññāṇadhāt=মনোবিজ্ঞানধাতু; manodhāt=মনোধাতু; vipākamanoviññāṇadhāt=বিপাক-মনোবিজ্ঞানধাতু; kiriyamanoviññāṇadhāt=ক্রিয়া-মনোবিজ্ঞানধাতু; vipākamanodhāt=বিপাক-মনোধাতু
ākāsānañcāyatan=আকাশ-অনন্ত-আয়তন; viññāṇañcāyatan=বিজ্ঞান-অনন্ত-আয়তন; nevasaññānāsaññāyatan=নৈবসংজ্ঞা-নাসংজ্ঞা-আয়তন; pañcāyatan=পাঁচ আয়তন
khandh=স্কন্ধ; mahābhūt=মহাভূত; rūpajīvitindriy=রূপজীবিত-ইন্দ্রিয়; āpodhāt=আপধাতু; kaṭattārūp=কৃতকর্মজাত রূপ; utusamuṭṭhān=ঋতুসমুত্থান; āhārasamuṭṭhān=আহারসমুত্থান; utu=ঋতু; ut=ঋতু; vatth=বস্তু; kabaḷīkār=কবলীকৃত
samāpatt=সমাপত্তি; phalasamāpatt=ফল-সমাপত্তি; kiriyasamāpatt=ক্রিয়া-সমাপত্তি; kusalasamāpatt=কুশল-সমাপত্তি; gotrabh=গোত্রভূ; bhavaṅg=ভবাঙ্গ; cuticitt=চ্যুতি-চিত্ত; paṭisandhicitt=প্রতিসন্ধি-চিত্ত; paṭisandh=প্রতিসন্ধি; vodān=পবিত্রতা; vuṭṭhān=ব্যুত্থান; āvajjan=মন ফেরানো; tadārammaṇat=তদালম্বনতা
iddhividhañāṇ=ঋদ্ধিবিধি-জ্ঞান; cetopariyañāṇ=চিত্ত-পর্যায়-জ্ঞান; pubbenivāsānussatiñāṇ=পূর্বনিবাস-অনুস্মৃতি-জ্ঞান; yathākammūpagañāṇ=যথাকর্মগত-জ্ঞান; anāgataṃsañāṇ=অনাগত-জ্ঞান; abhiññ=অভিজ্ঞা; dibb=দিব্য; dibbasotadhāt=দিব্য শ্রোত্রধাতু
paṭhamajjhānapaccavekkhaṇ=প্রথম ধ্যানের প্রত্যবেক্ষণ; maggapaccavekkhaṇ=মার্গের প্রত্যবেক্ষণ; jhānaṅg=ধ্যানাঙ্গ; maggaṅg=মার্গাঙ্গ; phal=ফল
atthappaṭisambhid,atthapaṭisambhid=অর্থ-প্রতিসম্ভিদা; dhammappaṭisambhid=ধর্ম-প্রতিসম্ভিদা; niruttippaṭisambhid=নিরুক্তি-প্রতিসম্ভিদা; paṭibhānappaṭisambhid,paṭibhānapaṭisambhid=প্রতিভান-প্রতিসম্ভিদা; ṭhānāṭhānakosall=স্থান-অস্থানে দক্ষতা
aniccānupassan=অনিত্য-অনুদর্শন; vipassan=বিদর্শন; patthan=প্রার্থনা; cāg=ত্যাগ; sut=শ্রুত; niyatamicchādiṭṭh=নিয়ত মিথ্যাদৃষ্টি; uposathakamm=উপোসথকর্ম; uposath=উপোসথ
mātughātikamm=মাতৃহত্যার কর্ম; pitughātikamm=পিতৃহত্যার কর্ম; arahantaghātikamm=অর্হৎ-হত্যার কর্ম; ruhiruppādakamm=রুধিরপাতের কর্ম; saṅghabhedakamm=সঙ্ঘভেদের কর্ম; saṅgh=সঙ্ঘ; tathāgat=তথাগত
adinnādān=অদত্ত গ্রহণ; kāmesumicchācār=কামে মিথ্যাচার; musāvād=মিথ্যা কথা; samphappalāp=বৃথা প্রলাপ; pisuṇavāc=পিশুন কথা; pharusavāc=কর্কশ কথা; adinn=অদত্ত; paradār=পরস্ত্রী; gāmaghāt=গ্রাম ধ্বংস; nigamaghāt=নিগম ধ্বংস; ekāgārik=একটি ঘরে ডাকাতি; sakabhaṇḍ=নিজের জিনিস
paṭhamagaman=প্রথম পদ্ধতি; dutiyagaman=দ্বিতীয় পদ্ধতি; lokiyalokuttaragaman=লৌকিক-লোকোত্তরের পদ্ধতি; gaman=পদ্ধতি; mātik=মাতিকা; pañh=প্রশ্ন; missakapañh=মিশ্র প্রশ্ন; gaṇan=গণনা; bhāg=ভাগ; mahābhūtesu=মহাভূত
nānākkhaṇik=ভিন্ন-ক্ষণিক; anantarūpanissay=অনন্তর-প্রবল-আশ্রয়; ārammaṇūpanissay=আলম্বন-প্রবল-আশ্রয়; ārammaṇaupanissay=আলম্বন-প্রবল-আশ্রয়; pakatūpanissay=স্বাভাবিক প্রবল-আশ্রয়; vatthupurejāt=বস্তু-পূর্বজাত; ārammaṇapurejāt=আলম্বন-পূর্বজাত; hetādhipati=হেতু-অধিপতি; hetādhipat=হেতু-অধিপতি
adhipat=অধিপতি; garukārammaṇ=গুরুত্ব-দেওয়া আলম্বন; tividharūpasaṅgah=তিন প্রকার রূপ-সংগ্রহ; taṃsampayuttak=তার সঙ্গে সম্প্রযুক্ত; sampayuttak=সম্প্রযুক্ত; dhamm=ধর্ম; hetus=হেতু; nīvaraṇ=নীবরণ; purim=পূর্ববর্তী; pacchim=পরবর্তী; sadd=শব্দ; missagat=মিশ্র; missak=মিশ্র; suddhak=শুদ্ধ; suddhik=শুদ্ধ; sampayutta=সম্প্রযুক্ত; arūpamissak=অরূপ-মিশ্র
hetusahajātapaccayād=হেতু-সহজাত-প্রত্যয় ইত্যাদি; phoṭṭhabb=স্পর্শযোগ্য; samuṭṭhān=সমুত্থান''')
S['adhipati']='অধিপতি'
add('viññāṇadhāt=বিজ্ঞানধাতু; cakkhuviññāṇadhāt=চক্ষু-বিজ্ঞানধাতু; sotaviññāṇadhāt=শ্রোত্র-বিজ্ঞানধাতু; ghānaviññāṇadhāt=ঘ্রাণ-বিজ্ঞানধাতু; jivhāviññāṇadhāt=জিহ্বা-বিজ্ঞানধাতু; kāyaviññāṇadhāt=কায়-বিজ্ঞানধাতু; sotadhāt=শ্রোত্রধাতু; bhavāsav=ভবাসব; kāyaganth=কায়গ্রন্থি')
for s in ('vedan','diṭṭh'): pass
# ---------- samaṅgī, adhipati compounds, eye-consciousness + sahagata etc. come out by joining
SPC={'samaṅg':'সমঙ্গী'}
S['samaṅg']='সমঙ্গী'
# ---------- the parts, methods and sets
VA={'paṭicca':'নির্ভরতা','sahajāta':'সহজাত','paccaya':'প্রত্যয়','nissaya':'আশ্রয়','saṃsaṭṭha':'সংশ্লিষ্ট','sampayutta':'সম্প্রযুক্ত','pañhā':'প্রশ্ন','vibhaṅga':'বিভঙ্গ','saṅkhyā':'সংখ্যা','pucchā':'জিজ্ঞাসা','dutiya':'দ্বিতীয়','anulomapaṭicca':'অনুলোম নির্ভরতা','anulomapaccaya':'অনুলোম প্রত্যয়'}
NUMK=dict(eka='এক',du='দ্বি',ti='ত্রি',catu='চতুর্',pañca='পঞ্চ',sabba='সর্ব',tevīsati='ত্রয়োবিংশতি')
SETS=dict(kusala='কুশল',vedanā='বেদনা',vipāka='বিপাক',upādinna='গৃহীত',saṃkiliṭṭha='সংক্লিষ্ট',vitakka='বিতর্ক',pīti='প্রীতি',dassana='দর্শন',dassanenapahātabba='দর্শন-দ্বারা-পরিত্যাজ্য',dassanenapahātabbahetuka='দর্শন-দ্বারা-পরিত্যাজ্য-হেতুক',dassanahetu='দর্শন-হেতু',ācayagāmi='আচয়গামী',sekkha='শৈক্ষ্য',paritta='সামান্য',parittārammaṇa='সামান্য-আলম্বন',hīna='হীন',micchatta='মিথ্যাত্ব',micchattaniyata='মিথ্যাত্বনিয়ত',maggārammaṇa='মার্গ-আলম্বন',uppanna='উৎপন্ন',atīta='অতীত',atītārammaṇa='অতীত-আলম্বন',ajjhatta='অভ্যন্তরীণ',ajjhattārammaṇa='অভ্যন্তরীণ-আলম্বন',sanidassana='সনিদর্শন')
X={}
def ex(s):
    for p in s.replace('\n',';').split(';'):
        if '=' in p:
            k,v=p.split('=',1)
            for x in k.split(','): X[N(x.strip())]=N(v.strip())
ex('''kāyikassa,kāyikaṃ=কায়িক; nibbānaṃ,nibbānassa=নির্বাণ; pacchājātāsevanapaccayā=পশ্চাৎজাত- ও অনুশীলন-প্রত্যয়ে; vipākamanodhātuyā=বিপাক-মনোধাতু; vipākamanoviññāṇadhātuyā=বিপাক-মনোবিজ্ঞানধাতু; kiriyamanoviññāṇadhātuyā=ক্রিয়া-মনোবিজ্ঞানধাতু; natthivigatāvigatapaccayā=অনুপস্থিতি-, বিগত- ও অবিগত-প্রত্যয়ে; vigatāvigatapaccayā=বিগত- ও অবিগত-প্রত্যয়ে; vipākāhārapaccayā=বিপাক- ও আহার-প্রত্যয়ে; natthivigatapaccayaṃ=অনুপস্থিতি- ও বিগত-প্রত্যয়; saññojanādidukāni,saññojanādiduka=সংযোজন ইত্যাদি দ্বিক; sahetukādidukāni=সহেতুক ইত্যাদি দ্বিক; paccayaṃ=প্রত্যয়; lokuttarasa=লোকোত্তর; paṭhamadukasadisaṃ=প্রথম দ্বিকের সদৃশ
paṭicca=নির্ভর করে; naapariyāpannaṃ=“অন্তর্ভুক্ত নয়” এমন নয়; nahetuahetukapadaṃ=হেতু-নয়-অহেতুক-পদ; arūpicittasamaṅgissa=অরূপী-চিত্ত-সমঙ্গী; naanantarampi=না-অনন্তর; nadassane=দর্শন দ্বারা নয়; dassane=দর্শন; cakkhunā=চক্ষু দ্বারা; arūpe=অরূপে; dibbacakkhu=দিব্যচক্ষু; anantarā=ঠিক পরে; samanantarā=অব্যবহিত পরে; dukkhato=দুঃখ হিসেবে; vattabbaṃ=বলা উচিত; uddharitabbo,uddharitabbā=তুলে ধরতে হবে; nirodhā=নিরোধ থেকে; asaññasattā=অসংজ্ঞসত্ত্ব; katvā=করে; gacchati=গমন করে; samphaṃ=বৃথা কথা; lohitaṃ=রক্ত; ceva=এবং; byañjanena=শব্দে; pharusaṃ=কর্কশ; tiṭṭhati=দাঁড়িয়ে থাকে; asammohantena,asammuyhantena=বিভ্রান্ত না হয়ে; paripanthe=পথে ওত পেতে; niruddhe=নিরুদ্ধ হলে; duṭṭhena=দুষ্ট; vācāya=কথা; tasseva=তারই
abhidhammapiṭake=অভিধর্ম পিটকে; paṭṭhānapāḷi=পট্ঠানপালি; tikapaṭṭhānaṃ=ত্রিক-পট্ঠান; dukapaṭṭhānaṃ=দ্বিক-পট্ঠান; dukatikapaṭṭhānaṃ=দ্বিক-ত্রিক-পট্ঠান; tikadukapaṭṭhānaṃ=ত্রিক-দ্বিক-পট্ঠান; tikatikapaṭṭhānaṃ=ত্রিক-ত্রিক-পট্ঠান; dukadukapaṭṭhānaṃ=দ্বিক-দ্বিক-পট্ঠান; anulomadukatikapaṭṭhānato=অনুলোম দ্বিক-ত্রিক-পট্ঠান থেকে; paṭṭhānavaraṃ=শ্রেষ্ঠ পট্ঠান; dukuttamaṃ=উত্তম দ্বিক; tikañca,tikañceva=ত্রিক
dhammānulome=ধর্ম-অনুলোমে; dhammapaccanīye=ধর্ম-প্রতিলোমে; dhammānulomapaccanīye=ধর্ম-অনুলোম-প্রতিলোমে; dhammapaccanīyānulome=ধর্ম-প্রতিলোম-অনুলোমে
paccayuddeso=প্রত্যয়-উদ্দেশ; paccayaniddeso=প্রত্যয়-নির্দেশ; paccayacatukkaṃ=প্রত্যয়-চতুষ্ক; paccayānulomaṃ=প্রত্যয়-অনুলোম; paccayapaccanīyaṃ=প্রত্যয়-প্রতিলোম; paccayānulomapaccanīyaṃ=প্রত্যয়-অনুলোম-প্রতিলোম; paccayapaccanīyānulomaṃ=প্রত্যয়-প্রতিলোম-অনুলোম
anulomaṃ,anulomampi,anulomañca=অনুলোম; anulomassa=অনুলোম; anulome=অনুলোমে; paccanīyaṃ,paccanīyampi=প্রতিলোম; paccanīye,paccanīyepi=প্রতিলোমে; anulomapaccanīyaṃ,anulomapaccanīyampi=অনুলোম-প্রতিলোম; anulomapaccanīyepi=অনুলোম-প্রতিলোমে; paccanīyānulomaṃ,paccanīyānulomampi=প্রতিলোম-অনুলোম; paccanīyuddhāro=প্রতিলোম-উদ্ধার; anulomamātikā=অনুলোম-মাতিকা; anulomagaṇanā=অনুলোম-গণনা; paccanīyagaṇanā=প্রতিলোম-গণনা; anulomapaccanīyagaṇanā=অনুলোম-প্রতিলোম-গণনা; paccanīyānulomagaṇanā=প্রতিলোম-অনুলোম-গণনা; anulomapaccayavāraṃ=অনুলোম প্রত্যয়-পর্ব; anulomapaṭiccavāro=অনুলোম নির্ভরতা পর্ব; paccanīyadukamattāni=কেবল প্রতিলোম দ্বিক
suddhaṃ=শুদ্ধ; dukaṃ=দ্বিক; tikaṃ=ত্রিক; catukkaṃ=চতুষ্ক; pañcakaṃ=পঞ্চক; chakkaṃ=ছক্ক; sattakaṃ=সপ্তক; aṭṭhakaṃ=অষ্টক; navakaṃ=নবক; dasakaṃ=দশক; ekādasakaṃ=একাদশক; dvādasakaṃ=দ্বাদশক; terasakaṃ=ত্রয়োদশক; cuddasakaṃ=চতুর্দশক; pannarasakaṃ=পঞ্চদশক; soḷasakaṃ=ষোড়শক; sattarasakaṃ=সপ্তদশক; aṭṭhārasakaṃ=অষ্টাদশক; vīsakaṃ=বিংশক; ekavīsakaṃ=একবিংশক; bāvīsakaṃ=দ্বাবিংশক; tevīsakaṃ=ত্রয়োবিংশক; catuvīsakaṃ=চতুর্বিংশক
ekaṃ,ekā=একটি; dve=দুটি; tīṇi=তিনটি; cattāri=চারটি; pañca=পাঁচটি; cha=ছয়টি; satta=সাতটি; aṭṭha=আটটি; nava=নয়টি; dasa=দশটি; ekādasa=এগারোটি; dvādasa=বারোটি; terasa=তেরোটি; cuddasa=চৌদ্দটি; pannarasa=পনেরোটি; soḷasa=ষোলোটি; sattarasa=সতেরোটি; aṭṭhārasa=আঠারোটি; ekūnavīsa,ekūnavīsati=উনিশটি; vīsa,vīsati=বিশটি; ekavīsa=একুশটি; bāvīsa,dvāvīsa=বাইশটি; tevīsa,tevīsati=তেইশটি; catuvīsa=চব্বিশটি; pañcavīsa=পঁচিশটি; chabbīsa,chabbīsati=ছাব্বিশটি; sattavīsa=সাতাশটি; aṭṭhavīsa=আটাশটি; ekūnatiṃsa=ঊনত্রিশটি; tiṃsa=ত্রিশটি; ekatiṃsa=একত্রিশটি; tettiṃsa=তেত্রিশটি; catuttiṃsa=চৌত্রিশটি; pañcatiṃsa=পঁয়ত্রিশটি; sattatiṃsa=সাঁইত্রিশটি; aṭṭhacattālīsa=আটচল্লিশটি; ekūnapaññāsa=ঊনপঞ্চাশটি; tevīsatipaccayā=তেইশ প্রত্যয়; vīsatipaccayā=বিশ প্রত্যয়; sattapi=সাতটিও; dvepi=দুটিও; cattāripi=চারটিও; tiṇṇampi=তিনটিরও; dvinnampi=দুটিরও; pañcapi=পাঁচটিও; tīsuyeva=কেবল তিনটিতে; sattasu=সাতটিতে; ekāyeva,ekoyeva=কেবল একটি; ekekampi=এক একটিও; dvikkhattuṃ=দুবার; catukkhattuṃ=চারবার; pañcannaṃ=পাঁচ; ubhopete=এই দুটিও
paṭhamaṃ=প্রথম; paṭhamassa,paṭhamasseva=প্রথম; dutiyassa=দ্বিতীয়; tatiyassa,tatiyaṃ=তৃতীয়; catutthassa,catutthaṃ=চতুর্থ
paṭisandhikkhaṇe=প্রতিসন্ধিক্ষণে; ahetukapaṭisandhikkhaṇe=অহেতুক প্রতিসন্ধিক্ষণে; okkantikkhaṇe=অবক্রান্তিক্ষণে; pavattipaṭisandhi,pavattipaṭisandhiyā=প্রবাহ ও প্রতিসন্ধি; pavatteyeva=কেবল জীবনকালে; paṭisandhiyāpi=প্রতিসন্ধিতেও; kaṭattā=কৃতকর্মজাত
gaṇetabbaṃ,gaṇetabbā,gaṇetabbo,gaṇetabbāni,gaṇetabbāti=গণনা করতে হবে; gaṇitaṃ,gaṇitā,gaṇite=গণনা করা হয়েছে; vitthāro=বিস্তার; vitthāretabbaṃ,vitthāretabbā,vitthāretabbo,vitthāretabbāni=বিস্তার করতে হবে; vitthārito,vitthāritā=বিস্তার করা হয়েছে; kātabbaṃ,kātabbā,kātabbo,kātabbāni=করতে হবে; vibhajitabbaṃ,vibhajitabbā,vibhajitabbo,vibhajitabbāni=ভাগ করতে হবে; vibhajantena=ভাগ করার সময়; vibhajitvā=ভাগ করে; niyāmetabbaṃ,niyāmetabbā,niyāmetabbāni=নির্দিষ্ট করতে হবে; dassetabbo,dassetabbaṃ,dassetabbāni=দেখাতে হবে; dassitanayena=দেখানো পদ্ধতিতে; dīpetabbo,dīpetabbā=দেখাতে হবে; uddharitabbaṃ=তুলে ধরতে হবে; niddisitabbaṃ=নির্দেশ করতে হবে; vajjetabbā=বাদ দিতে হবে; parivattetabbā=পালটাতে হবে; ninnetabbaṃ=নির্ণয় করতে হবে; pūretukāmena=পূরণ করতে ইচ্ছুক; likhitā=লেখা হয়েছে; saṃkhittā=সংক্ষিপ্ত
sajjhāyantena=আবৃত্তি করার সময়; sajjhāyamaggena,vācanāmaggena=পাঠের পদ্ধতিতে; sajjhāyamaggo=পাঠের পদ্ধতি; anumajjantena=ধাপে ধাপে দেখে; gacchantena=সঙ্গে চললে; jānitvā=জেনে; pavesetvā=ঢুকিয়ে; samenti=মেলে; gahite=গৃহীত হলে; ṭhitena=স্থিত থেকে; paccayavasena=প্রত্যয় অনুসারে; iminākāreneva=এই উপায়েই; purimanayena=আগের পদ্ধতিতে; sādhukaṃ=ভালোভাবে; niṭṭhitesu=সমাপ্ত হলে; pākatikā=যথারীতি; ekasadisā,ekasadisāni=একই রকম; ninnānākaraṇaṃ,ninnānākaraṇā,ninnānā=পার্থক্যহীন; paripuṇṇā,paripuṇṇo=পরিপূর্ণ; gambhīrā=গভীর; sukhumatarā=আরও সূক্ষ্ম; ovattā=উলটো করা; pāḷiyaṃ=মূল পাঠে; mātikāpadāni=মাতিকার পদ; pariyosānapadā=শেষের পদ; missagataṃ=মিশ্র; suddhake=শুদ্ধ
imassa=এই; imamhi=এতে; itare=অন্য; ete=এগুলো; ante=শেষে; agge=শেষে; ādimhi=শুরুতে; sabbaṭṭhāne=সব জায়গায়; sabbatthameva=সর্বত্রই; avasesesu=অবশিষ্টগুলোতে; avasesāni=অবশিষ্ট; paṭhamaudāharaṇe=প্রথম উদাহরণে; dutiyavāre=দ্বিতীয় পর্বে; dutiyavārasadisaṃ=দ্বিতীয় পর্বের সদৃশ; ekapañhameva=কেবল একটি প্রশ্ন; pañhesu=প্রশ্নগুলোতে; ghaṭanā=সমাবেশ; ghaṭane=সমাবেশে; ghaṭanādhipatipi=সমাবেশের অধিপতিও; cittasamuṭṭhānarūpameva=কেবল চিত্তসমুত্থান রূপ; arūpaṃyeva=কেবল অরূপ; saddhāpañcamakesu=শ্রদ্ধাসহ পাঁচটিতে; nakammeneva=কেবল না-কর্মে; vipākanti=বিপাক; dosassa=দ্বেষ; cakkā=চক্র; nti=এই; vicākānaṃ=বিপাক; pahātabbabhājanakāraṇe=পরিত্যাজ্য ভাগ করার কারণে; vicikicchāsahagatamohaṭṭhāne=সন্দেহসহগত মোহের স্থানে; hetvādidukāni=হেতু ইত্যাদি দ্বিক; āgacchati=আসে; vuṭṭhānassapi=ব্যুত্থান; kāyaviññāṇassāti=কায়-বিজ্ঞান; vatthupi=বস্তুও; navippayuttaṃ=না-বিপ্রযুক্ত; sampayuttakānaṃ=সম্প্রযুক্ত; vipākānaṃ=বিপাক; āmasanaṃ,āmasanā=স্পর্শ-পদ; paṭiccavāropi=নির্ভরতা পর্বও
uppajjeyyuṃ=উৎপন্ন হতে পারে; uppajanti=উৎপন্ন হয়; paccavekkhanti=প্রত্যবেক্ষণ করে; paccavekkhitvā=প্রত্যবেক্ষণ করে; gaṇhāti=গ্রহণ করে; uppādeti,uppādenti=উৎপাদন করে; uppādetvā=উৎপন্ন করে; samādiyati=গ্রহণ করে; passati=দেখে; vipassanti=দেখে; assādenti=আস্বাদন করে; assādanā=আস্বাদন; abhinandanti=আনন্দ পায়; bhindati=বিভক্ত করে; bhinditvā=বিভক্ত করে; chindati=কাটে; harati=হরণ করে; palapati=প্রলাপ বকে; ādiyati=গ্রহণ করে; ādiyitvā=গ্রহণ করে; ātāpeti=তপ্ত করে; paritāpeti=পরিতপ্ত করে; upanissāya=প্রবলভাবে আশ্রয় করে; pariyiṭṭhimūlakaṃ=অন্বেষণমূলক; paṭighātatthāya=প্রতিকারের জন্য; patthayamāno=প্রার্থনা করতে করতে; pahīne=প্রহীন; vikkhambhite=চেপে রাখা; samudāciṇṇe=আচরিত; suciṇṇāni=সুসম্পন্ন কাজ; vippaṭisārissa=অনুতপ্ত ব্যক্তি; anattato=অনাত্মা হিসেবে; kenaci=কোনো কিছুর দ্বারা; nadassanena=দর্শন দ্বারা নয়; nabhāvanāya=ভাবনা দ্বারা নয়; nevadassanena=দর্শন দ্বারাও নয়; nanakenaci=“কোনো কিছুর দ্বারা নয়” এমন নয়; nasukhāya=সুখ নয় এমন; nadukkhāya=দুঃখ নয় এমন; rūpīdukaṃ,rūpīduka=রূপী-দ্বিক; upādādukaṃ,upādāduka=মহাভূত-হতে-উৎপন্ন-দ্বিক; nanoupādā=“মহাভূত-হতে-উৎপন্ন নয়” এমন নয়
cūḷantaradukaṃ,cūḷantaraduke,cūḷantaraduka,cūḷantaradukāni=ক্ষুদ্র অন্তর দ্বিক; mahantaradukaṃ,mahantaraduke,mahantaraduka,mahantaradukāni=মহা অন্তর দ্বিক; mahantaradukādi=মহা অন্তর দ্বিক ইত্যাদি; piṭṭhidukaṃ,piṭṭhiduka,piṭṭhidukāni=সমাপনী দ্বিক; atītattikadvayaṃ=অতীত-ত্রিক দুটি; ajjhattattikadvayaṃ=অভ্যন্তরীণ-ত্রিক দুটি; ajjhattattiko=অভ্যন্তরীণ-ত্রিক; kusalattikasanidassanattikaṃ=কুশল-ত্রিক ও সনিদর্শন-ত্রিক
okkantikkhaṇe=অবক্রান্তিক্ষণে; oghayogagocchakaṃ=ওঘ-গুচ্ছ ও যোগ-গুচ্ছ; pañcamūlakādikā=পঞ্চমূলক ইত্যাদি; sahajātaṃ=সহজাত; aññamaññaṃ=পরস্পর; missakapañhā=মিশ্র প্রশ্ন; saññojanādichagocchakāni=সংযোজন ইত্যাদি ছয় গুচ্ছ; asaṅkhataṃ=অসংস্কৃত; abhijjhākāyagantho=অভিধ্যা-কায়-গ্রন্থি
bhāgo=ভাগ; hetūnañca=হেতু; hetuñca=হেতু; upādā=মহাভূত-হতে-উৎপন্ন; vatthu=বস্তু; vatthuñca=বস্তু; bāhiro,bāhire=বাহ্যিক; saraṇaṃ=দ্বন্দ্বযুক্ত; pavattipaṭisandhi=প্রবাহ ও প্রতিসন্ধি; parikammaṃ,parikammañca=পরিকর্ম; paro=অন্য ব্যক্তি; kabaḷīkāro=কবলীকৃত; attānaṃ=নিজেকে; paṇītaṃ=প্রণীত; upapatticittassa=পুনর্জন্ম-চিত্ত; nillopaṃ=লুট; rūpāvacaraṃ=রূপাবচর; arūpāvacaraṃ=অরূপাবচর; kāmāvacaraṃ=কামাবচর; kāmāvacare=কামাবচর''')
ENDS=sorted('aṃ o ā e assa ena āni ānaṃ esu ehi āya āyaṃ iṃ ī i issa inaṃ īnaṃ īni ino uṃ ū u ussa ūnaṃ uno ussā iyā iyaṃ iyo ato asmiṃ amhi a una inā ūsu īsu iyo unā'.split(),key=len)
ENC=['ñceva','ceva','ñca','ñc','mpi','meva','yeva','pi','ca','nti','ti','ṃyeva','']
def enc(k):
    yield k
    if k.endswith('ñca'): yield k[:-3]+'ṃ'
    if k.endswith('ñceva'): yield k[:-5]+'ṃ'
    if k.endswith('mpi'): yield k[:-3]+'ṃ'
    if k.endswith('nti'): yield k[:-3]+'ṃ'; yield k[:-3]
    for e in ('ca','pi','ti'):
        if k.endswith(e) and len(k)>len(e)+3: yield k[:-len(e)]
@lru_cache(None)
def seg(s):
    """split a stem string into known stems; returns tuple or None, fewest pieces"""
    if s in S: return (S[s],)
    best=None
    for i in range(2,len(s)-1):
        a=s[:i]
        if a in S:
            for r in ((set() if s[i]=='a' else {s[i:]}) | ({s[i+1:]} if s[i] in 'aāiīuū' else set()) | ({'ā'+s[i+1:]} if s[i]=='ā' else set()) | ({'a'+s[i+1:]} if s[i]=='ā' else set())):
                b=seg(r) if r else None
                if b and (best is None or len(b)+1<len(best)): best=(S[a],)+b
    return best
def stem(k):
    m=re.fullmatch(r'(a?)rūp(ī|iṃ|ino|inaṃ|īnaṃ|issa|īsu|i|iñca|issā)',k)
    if m: return ('অ' if m[1] else '')+'রূপী'
    if k in S: return S[k]
    for e in ENDS:
        if k.endswith(e) and len(k)>len(e)+1:
            g=seg(k[:-len(e)])
            if g: return '-'.join(g)
    return None
NAY=lambda v:f'{v} নয় এমন'
def core(k):
    if k in X: return X[k]
    m=re.fullmatch(rf'(na|no)?({CP})paccay(.*)',k)
    if m:
        n='না-' if m[1] else ''; c=n+CO[m[2]][0]+'-প্রত্যয়'
        if m[3] in ('ā','ena'): return c+'ে' if False else c[:-1*len('প্রত্যয়')]+'প্রত্যয়ে'
        if m[3]=='e': return c[:-len('প্রত্যয়')]+'প্রত্যয়ে'
        if m[3]=='ādi': return c+' ইত্যাদি'
        if m[3]=='asadisaṃ': return c[:-len('প্রত্যয়')]+'প্রত্যয়ের সদৃশ'
        if m[3] in ('o','aṃ','a','ampi','assa','oti',''): return c
    m=re.fullmatch(rf'(na|no)?({"|".join(sorted(LOC,key=len,reverse=True))})',k)
    if m: return ('না-' if m[1] else '')+LOC[m[2]]
    m=re.fullmatch(rf'(na|no)?({CP})',k)
    if m: return ('না-' if m[1] else '')+CO[m[2]][0]
    m=re.fullmatch(rf'(na|no)?({CP})(duka|mūlaka)ṃ',k)
    if m and k not in ('hetudukaṃ',): return ('না-' if m[1] else '')+CO[m[2]][0]+('-দ্বিক' if m[3]=='duka' else 'মূলক')
    m=re.fullmatch(r'(\w+?)vār(o|aṃ|e|assa|ampi|epi|opi|ā|āpi|ādi|asadis(ā|aṃ|o|āni))',k)
    if m and m[1] in VA:
        v=VA[m[1]]+' পর্ব'; t=m[2]
        return v+('ের সদৃশ' if 'sadis' in t else 'ে' if t in('e','epi') else ' ইত্যাদি' if t=='ādi' else '')
    m=re.fullmatch(r'(\w+?)mūl(ak)?(aṃ|ā|āni|e|ādi)',k)
    if m and m[1] in NUMK: return NUMK[m[1]]+'মূলক'
    m=re.fullmatch(r'(\w+?)ttik(aṃ|a|e|assa|āni)',k)
    if m and m[1] in SETS: return SETS[m[1]]+'-ত্রিক'
    m=re.fullmatch(r'(\w+?)gocchak(aṃ|a|e|āni|ādi)',k)
    if m:
        b=m[1]
        if b.endswith('ādi'): return stem(b[:-3]+'aṃ')+' ইত্যাদি গুচ্ছ'
        v=X.get(b) or stem(b)
        return v+'-গুচ্ছ' if v else None
    m=re.fullmatch(r'(\w+?)duk(aṃ|a|e|epi|assa|āni|amūlā|ādi)?((abyākata|kusala|akusala)?sadis(aṃ|ā))?',k)
    if m and (m[2] or m[3]) and not k.startswith('dukkh'):
        b=m[1]; tail=''
        if b.endswith('ād') : b=b
        if re.search(r'ādi$',b): v=pair(b[:-3]); tail=' ইত্যাদি'
        else: v=pair(b)
        if v:
            r=v+tail+('-দ্বিক' if not tail else ' দ্বিক')
            if m[3]:
                return r+{'abyākata':'-অব্যাকৃত','kusala':'-কুশল','akusala':'-অকুশল',None:''}[m[4]]+'ের সদৃশ'
            if m[2]=='ādi': return r+' ইত্যাদি'
            if m[2]=='amūlā': return r+'মূলক'
            return r
    m=re.fullmatch(r'(\w+?)ghaṭanā',k)
    if m:
        G={'hetusāmañña':'হেতু-সাধারণ','sahajātasāmañña':'সহজাত-সাধারণ','sāmañña':'সাধারণ','saindriya':'ইন্দ্রিয়সহ','sajhāna':'ধ্যানসহ','pakiṇṇaka':'প্রকীর্ণ','kammapakiṇṇaka':'কর্ম-প্রকীর্ণ','cittādhipati':'চিত্ত-অধিপতি','vīriyādhipati':'বীর্য-অধিপতি','vīmaṃsādhipati':'মীমাংসা-অধিপতি'}
        b=m[1]
        if b in G: return G[b]+' সমাবেশ'
        q=re.fullmatch(rf'({CP})(missaka)?',b)
        if q: return CO[q[1]][0]+('-মিশ্র' if q[2] else '')+' সমাবেশ'
    if k in('sajhāna','saindriya','sādhipati'): return {'sajhāna':'ধ্যানসহ','saindriya':'ইন্দ্রিয়সহ','sādhipati':'অধিপতিসহ'}[k]
    if k=='sahetādhipati': return 'হেতু ও অধিপতিসহ'
    m=re.fullmatch(r'(\w+?)pad(aṃ|āni)',k)
    if m:
        b=m[1]
        if b.startswith('na') and stem(b[2:]+'ṃ' if b[-1]!='i' else b[2:]): return stem(b[2:]+('ṃ' if b[-1]!='i' else ''))+'-নয়-পদ'
        if 'nahetu' in b and b!='nahetu': return b.replace('nahetu','') and (stem(b.replace('nahetu','')+'ṃ')+'-হেতু-নয়-পদ')
        v=PAIR.get(b) or stem(b+'ṃ') or stem(b)
        if v: return v+(' পদ' if v.endswith('নয়') else '-পদ')
    m=re.fullmatch(r'(\w+?)mūl(aṃ|e)',k)
    if m and stem(m[1]+'ṃ'): return stem(m[1]+'ṃ')+'মূল'
    m=re.fullmatch(r'(\w+?)mūlak(aṃ|ā|e)',k)
    if m and (stem(m[1]+'ṃ')): return stem(m[1]+'ṃ')+'মূলক'
    m=re.fullmatch(r'(\w+?)sadis(aṃ|ā|o)',k)
    if m:
        v=stem(m[1]+'ṃ') or stem(m[1]) 
        if v: return GEN(v)+' সদৃশ'
    v=stem(k)
    if v: return v
    m=re.fullmatch(r'na(no|na)(\w+)',k)          # not [not X]
    if m:
        v=stem(m[2])
        if v: return f'“{v} নয়” এমন নয়'
    if k.startswith('naneva'):
        v=stem(k[2:])
        if v: return f'“{v}” এমন নয়'
    m=re.fullmatch(r'(na|no)(\w+)',k)
    if m:
        v=stem(m[2])
        q=re.fullmatch(r'(\w+?)(ādhipati|cittasamaṅgissa)',m[2])
        if q and (stem(q[1]+'aṃ') or stem(q[1]+'ṃ')): return NAY(stem(q[1]+'aṃ') or stem(q[1]+'ṃ'))+(' অধিপতি' if q[2]=='ādhipati' else ' চিত্ত-সমঙ্গী')
        if v: return NAY(v)
    return None
PAIR={'nahetusahetuka':'হেতু-নয়-সহেতুক','cittasahabhū':'চিত্তসহভূ','cittānuparivatti':'চিত্তানুপরিবর্তী','cittasaṃsaṭṭhasamuṭṭhānasahabhū':'চিত্ত-সংশ্লিষ্ট-সমুত্থান-সহভূ','cittasaṃsaṭṭhasamuṭṭhānānuparivatti':'চিত্ত-সংশ্লিষ্ট-সমুত্থান-অনুপরিবর্তী','rūpī':'রূপী','dassanenapahātabba':'দর্শন-দ্বারা-পরিত্যাজ্য','bhāvanāyapahātabba':'ভাবনা-দ্বারা-পরিত্যাজ্য','dassanenapahātabbahetuka':'দর্শন-দ্বারা-পরিত্যাজ্য-হেতুক','bhāvanāyapahātabbahetuka':'ভাবনা-দ্বারা-পরিত্যাজ্য-হেতুক','kenaciviññeyya':'কোনো-কিছুর-দ্বারা-জ্ঞাতব্য','hetusahetuka':'হেতু-সহেতুক','hetu':'হেতু'}
GEN=lambda v:v+('র' if re.search('[\u0985-\u0994\u09be-\u09cc]$',v) else 'ের')
def pair(b):
    if b in PAIR: return PAIR[b]
    return stem(b+'ṃ')
def ren(k):
    for c in enc(k):
        r=core(c)
        if r: return r.replace('চিত্ত-সমঙ্গী','চিত্তসমঙ্গী')
    return None
if __name__=='__main__':
    E={}
    for l in open('AI_translation/english/pi-7-pali-english-termbase-plain.md',encoding='utf-8-sig'):
        m=re.match(r'(.+?): \{(.*)\}\s*$',N(l.rstrip()))
        if m: E[m[1]]=m[2]
    K={}
    for l in open(W+'work/keys.tsv',encoding='utf-8'):
        p=N(l.rstrip('\n')).split('\t'); k=p[0].lower()
        if k in K: K[k][0]+=int(p[1]); K[k][2]=K[k][2] or (p[3] if len(p)>3 else '')
        else: K[k]=[int(p[1]),p[2],p[3] if len(p)>3 else '']
    TWO={'natthi':['অনুপস্থিতি','নেই'],'atthi':['উপস্থিতি','আছে']}
    order=sorted(K,key=lambda k:-K[k][0]); miss=[]; out=[]; src=[]; ch=[]
    X2={'atthi':1,'natthi':1}
    for k in order:
        c,b,o=K[k]; r=ren(k); ol=[N(x) for x in dict.fromkeys(re.findall(r': ([^:;{}]+?)(?=;|$)',o.split(' || ')[0][2:]))] if o else []
        if not r and ol: r='/'.join(ol)
        if not r: miss.append(k); continue
        e=E.get(k) or {'hetusahetukadukādi':'the pair root-cause / with root-cause, and those after it: x','nti':'end of a quoted word: x'}[k]
        senses=[re.match(r'(.*): [^:]*$',x.strip())[1] for x in re.split(r'; (?=[^;:]+: )',e)]
        rr=TWO.get(k)
        if k=='natthi': pr=[('name of the relation of no longer being there','অনুপস্থিতি'),('negative verb, something does not exist or occur','নেই')]
        elif k=='atthi': pr=[('name of the relation of still being there','উপস্থিতি'),('verb, something exists or occurs','আছে')]
        elif k=='ekaṃ': pr=[('count of answers','একটি'),('one, with a noun','এক')]
        elif k in('dve','satta','dvepi') and False: pr=[]
        else: pr=[('; '.join([]) or senses[0] if len(senses)==1 else ' / '.join(senses).replace(';',','),r)]
        out.append(f"{k}: {{{'; '.join(f'{a}: {b2}' for a,b2 in pr)}}}")
        s0='OURS' if r in ol else 'CHANGED' if ol else 'NEW'
        if s0=='CHANGED': ch.append(f'{k}{c} {"/".join(ol)} -> {r}')
        src.append(f'{k}\t{c}\t{b}\t{r}\t{s0}\t{"/".join(ol)}')
    print(len(out),'missing',miss)
    open('AI_translation/bengali/pi-7-pali-bengali-termbase-plain.md','w',encoding='utf-8',newline='').write('\r\n'.join(map(N,out))+'\r\n')
    open(W+'termbase-sources.tsv','w',encoding='utf-8').write('\n'.join(src)+'\n')
    from collections import Counter
    print(Counter(x.split('\t')[4] for x in src),sum(int(x.split('\t')[1]) for x in src if '\tOURS\t' in x),sum(int(x.split('\t')[1]) for x in src))
    print('\n'.join(ch))
    if len(sys.argv)>1:
        a=[l.split('\t') for l in src]; g={}
        for x in a:
            if x[4]!='OURS' and x[0] not in X: g.setdefault(x[3],[]).append(x[0])
        print(len(g)); print(' ~ '.join(f'{v[0]}={k}' for k,v in g.items() if not re.search('প্রত্যয়|না-',k)))
