"""Bengali pi-7: headings, remarks in brackets and one-off sentences, each with its exact Pāli. Loaded into bn7."""
import bn7
from bn7 import N,REM,WHOLE,HEADS
def add(d,s):
    for l in N(s).strip().split('\n'):
        a,b=l.split(' = ',1); d[a.strip()]=b.strip()
add(HEADS,'''
Abhidhammapiṭake = অভিধর্ম পিটকে
Paṭṭhānapāḷi = পট্ঠানপালি
(Paṭhamo bhāgo) = (প্রথম ভাগ)
Dhammānulome = ধর্ম-অনুলোমে
Tikapaṭṭhānaṃ = ত্রিক-পট্ঠান
(1) Paccayuddeso = (১) প্রত্যয়-উদ্দেশ
(2) Paccayaniddeso = (২) প্রত্যয়-নির্দেশ
Pucchāvāro = জিজ্ঞাসা পর্ব
*Paccayānulomaṃ* = *প্রত্যয়-অনুলোম*
*Ekamūlakaṃ* = *একমূলক*
*(1.) Kusalapadaṃ* = *(১.) কুশল-পদ*
*(2) Akusalapadaṃ* = *(২) অকুশল-পদ*
*(3) Abyākatapadaṃ* = *(৩) অব্যাকৃত-পদ*
*(4) Kusalābyākatapadaṃ* = *(৪) কুশল-অব্যাকৃত-পদ*
*(5) Akusalābyākatapadaṃ* = *(৫) অকুশল-অব্যাকৃত-পদ*
*(6) Kusalākusalapadaṃ* = *(৬) কুশল-অকুশল-পদ*
*(7) Kusalākusalābyākatapadaṃ* = *(৭) কুশল-অকুশল-অব্যাকৃত-পদ*
Pañhāvāro = প্রশ্ন পর্ব
Hetu-ārammaṇapaccayā = হেতু ও আলম্বন প্রত্যয়
Paccanīyuddhāro = প্রতিলোম-উদ্ধার
Anuttarapadaṃ = অনুত্তর-পদ
Hetu-anantarapaccayā = হেতু ও অনন্তর প্রত্যয়
''')
add(REM,'''
saṃkhittaṃ. = সংক্ষিপ্ত।
saṃkhittaṃ = সংক্ষিপ্ত
cakkaṃ = চক্র
cakkaṃ bandhitabbaṃ = চক্র গাঁথতে হবে
cakkaṃ bandhitabbaṃ. = চক্র গাঁথতে হবে।
cakkaṃ kātabbaṃ. = চক্র করতে হবে।
sabbattha vitthāro = সর্বত্র বিস্তার
sabbattha vitthāro. = সর্বত্র বিস্তার।
sabbattha nava. = সর্বত্র নয়টি।
yathā hetupaccayo vitthārito, evaṃ ārammaṇapaccayopi vitthāretabbo vācanāmaggena. = হেতু-প্রত্যয় যেভাবে বিস্তার করা হয়েছে, আলম্বন-প্রত্যয়ও পাঠের পদ্ধতিতে সেভাবে বিস্তার করতে হবে।
yathā hetupaccayo vitthārito, evaṃ avigatapaccayopi vitthāretabbo vācanāmaggena. = হেতু-প্রত্যয় যেভাবে বিস্তার করা হয়েছে, অবিগত-প্রত্যয়ও পাঠের পদ্ধতিতে সেভাবে বিস্তার করতে হবে।
upanissayapaccayaṃ ārammaṇapaccayasadisaṃ. = প্রবল-আশ্রয়-প্রত্যয় আলম্বন-প্রত্যয়ের সদৃশ।
napurejātamūlake yathā suddhikaṃ arūpaṃ, tathā arūpā kātabbā = না-পূর্বজাতমূলকে শুদ্ধ অরূপ যেমন, অরূপগুলো তেমন করতে হবে
paṭhamaudāharaṇe pavatte paṭisandhikkhaṇe satta pañhā kātabbā = প্রথম উদাহরণে প্রবাহে ও প্রতিসন্ধিক্ষণে সাতটি প্রশ্ন করতে হবে
evaṃ paṭisandhikkhaṇe cattāro = এভাবে প্রতিসন্ধিক্ষণে চারটি
avasesesu dvīsu ghaṭanesu pavatti paṭisandhi vitthāretabbā. = অবশিষ্ট দুটি সমাবেশে প্রবাহ ও প্রতিসন্ধি বিস্তার করতে হবে।
hetupaccayaṃ anumajjantena paccayavāro vitthāretabbo. Yathā paṭiccagaṇanā evaṃ gaṇetabbā. Adhipatiyā sattatiṃsa, purejāte ca āsevane ca ekavīsa, ayaṃ ettha viseso. = হেতু-প্রত্যয় ধাপে ধাপে দেখে প্রত্যয় পর্ব বিস্তার করতে হবে। নির্ভরতা পর্বের গণনা যেমন, তেমন গণনা করতে হবে। অধিপতিতে সাঁইত্রিশটি, পূর্বজাতে ও অনুশীলনে একুশটি, এটাই এখানে পার্থক্য।
tāniyeva ca gamanāni niyāmetabbāni. = আর সেই পদ্ধতিগুলোই নির্দিষ্ট করতে হবে।
mūlaṃ kātabbaṃ = গোড়ার অংশ বসাতে হবে
mūlaṃ pucchitabbaṃ = গোড়ার অংশ জিজ্ঞাসা করতে হবে
dve mūlāni pucchitabbāni = দুটি গোড়ার অংশ জিজ্ঞাসা করতে হবে
imesaṃ dvinnampi pañhānaṃ mūlāni pucchitabbāni = এই দুটি প্রশ্নেরই গোড়ার অংশ জিজ্ঞাসা করতে হবে
sahetuko ceva na ca hetumūlake iminākārena vitthāretabbā avasesā dve pañhā. = সহেতুক কিন্তু হেতু নয়, এই মূলকে অবশিষ্ট দুটি প্রশ্ন এই প্রকারে বিস্তার করতে হবে।
heṭṭhā tīsu sahajātādhipati, avitakke ekaṃ, sahajātādhipati = আগের তিনটিতে সহজাত-অধিপতি, অবিতর্কে একটি, সহজাত-অধিপতি
yathā kusalattike pañhāvāraṃ, evaṃ vitthāretabbaṃ. = কুশল-ত্রিকে প্রশ্ন পর্ব যেমন, তেমন বিস্তার করতে হবে।
yathā kusalattike pañhāvāraṃ evaṃ vitthāretabbaṃ. = কুশল-ত্রিকে প্রশ্ন পর্ব যেমন, তেমন বিস্তার করতে হবে।
nahetu nanahetu ovattā, tīṇi mūlāni, ekavīsati pañhā kātabbā. = হেতু নয় ও “হেতু নয়” নয়, এই দুটি উলটো করা; তিনটি মূল, একুশটি প্রশ্ন করতে হবে।
''')
add(WHOLE,'''
Namo tassa bhagavato arahato sammāsambuddhassa = সেই ভগবান অর্হৎ সম্যকসম্বুদ্ধকে নমস্কার।
paccayaniddeso = প্রত্যয়-নির্দেশ
hetupaccayavāro = হেতু-প্রত্যয় পর্ব
ekamūlakaṃ = একমূলক
hetupaccayo = হেতু-প্রত্যয়
gaṇanā hetumūlakā = গণনা হেতুমূলক
paccanīyānulomaṃ = প্রতিলোম-অনুলোম
paṭiccavāro = নির্ভরতা পর্ব
cūḷantaradukaṃ niṭṭhitaṃ = ক্ষুদ্র অন্তর দ্বিক সমাপ্ত
dhammapaccanīyānulome dukadukapaṭṭhānaṃ niṭṭhitaṃ = ধর্ম-প্রতিলোম-অনুলোমে দ্বিক-দ্বিক-পট্ঠান সমাপ্ত
paccanīyānulomapaṭṭhānaṃ niṭṭhitaṃ = প্রতিলোম-অনুলোম-পট্ঠান সমাপ্ত
paṭṭhānapakaraṇaṃ niṭṭhitaṃ = পট্ঠান প্রকরণ সমাপ্ত
anulomadukatikapaṭṭhānato paṭṭhāya yāva pariyosānā tiṃsamattehi bhāṇavārehi paṭṭhānaṃ = অনুলোম দ্বিক-ত্রিক-পট্ঠান থেকে শুরু করে শেষ পর্যন্ত, প্রায় ত্রিশটি পাঠ-পর্বে পট্ঠান
yaṃ yaṃ dhammaṃ ārabbha ye ye dhammā uppajjanti cittacetasikā dhammā = যে যে ধর্মকে ভিত্তি করে যে যে ধর্ম অর্থাৎ চিত্ত-চৈতসিক ধর্ম উৎপন্ন হয়
yaṃ yaṃ dhammaṃ garuṃ katvā ye ye dhammā uppajjanti cittacetasikā dhammā = যে যে ধর্মকে গুরুত্ব দিয়ে যে যে ধর্ম অর্থাৎ চিত্ত-চৈতসিক ধর্ম উৎপন্ন হয়
yesaṃ yesaṃ dhammānaṃ anantarā ye ye dhammā uppajjanti cittacetasikā dhammā = যে যে ধর্মের ঠিক পরে যে যে ধর্ম অর্থাৎ চিত্ত-চৈতসিক ধর্ম উৎপন্ন হয়
yesaṃ yesaṃ dhammānaṃ samanantarā ye ye dhammā uppajjanti cittacetasikā dhammā = যে যে ধর্মের অব্যবহিত পরে যে যে ধর্ম অর্থাৎ চিত্ত-চৈতসিক ধর্ম উৎপন্ন হয়
te te dhammā tesaṃ tesaṃ dhammānaṃ ārammaṇapaccayena paccayo = সেই সেই ধর্ম সেই সেই ধর্মের আলম্বন-প্রত্যয়ে প্রত্যয়
te te dhammā tesaṃ tesaṃ dhammānaṃ adhipatipaccayena paccayo = সেই সেই ধর্ম সেই সেই ধর্মের অধিপতি-প্রত্যয়ে প্রত্যয়
te te dhammā tesaṃ tesaṃ dhammānaṃ anantarapaccayena paccayo = সেই সেই ধর্ম সেই সেই ধর্মের অনন্তর-প্রত্যয়ে প্রত্যয়
te te dhammā tesaṃ tesaṃ dhammānaṃ samanantarapaccayena paccayo = সেই সেই ধর্ম সেই সেই ধর্মের সমনন্তর-প্রত্যয়ে প্রত্যয়
yaṃ rūpaṃ nissāya manodhātu ca manoviññāṇadhātu ca vattanti = যে রূপকে আশ্রয় করে মনোধাতু ও মনোবিজ্ঞানধাতু প্রবর্তিত হয়
taṃ rūpaṃ manodhātuyā ca manoviññāṇadhātuyā ca taṃsampayuttakānañca dhammānaṃ nissayapaccayena paccayo = সেই রূপ মনোধাতুর, মনোবিজ্ঞানধাতুর ও তার সঙ্গে সম্প্রযুক্ত ধর্মের আশ্রয়-প্রত্যয়ে প্রত্যয়
taṃ rūpaṃ manodhātuyā ca manoviññāṇadhātuyā ca taṃsampayuttakānañca dhammānaṃ atthipaccayena paccayo = সেই রূপ মনোধাতুর, মনোবিজ্ঞানধাতুর ও তার সঙ্গে সম্প্রযুক্ত ধর্মের উপস্থিতি-প্রত্যয়ে প্রত্যয়
taṃ rūpaṃ manodhātuyā ca manoviññāṇadhātuyā ca taṃsampayuttakānañca dhammānaṃ avigatapaccayena paccayo = সেই রূপ মনোধাতুর, মনোবিজ্ঞানধাতুর ও তার সঙ্গে সম্প্রযুক্ত ধর্মের অবিগত-প্রত্যয়ে প্রত্যয়
taṃ rūpaṃ manodhātuyā taṃsampayuttakānañca dhammānaṃ purejātapaccayena paccayo = সেই রূপ মনোধাতুর ও তার সঙ্গে সম্প্রযুক্ত ধর্মের পূর্বজাত-প্রত্যয়ে প্রত্যয়
utubhojanampi upanissayapaccayena paccayo = ঋতু ও ভোজনও প্রবল-আশ্রয়-প্রত্যয়ে প্রত্যয়
puggalopi upanissayapaccayena paccayo = ব্যক্তিও প্রবল-আশ্রয়-প্রত্যয়ে প্রত্যয়
senāsanampi upanissayapaccayena paccayo = শয়নাসনও প্রবল-আশ্রয়-প্রত্যয়ে প্রত্যয়
yaṃ vatthuṃ āmasantassa micchattaniyatā khandhā uppajjanti = যে বস্তু স্পর্শ করার সময় মিথ্যাত্বনিয়ত স্কন্ধ উৎপন্ন হয়
taṃ vatthu micchattaniyatānaṃ khandhānaṃ ārammaṇapaccayena paccayo = সেই বস্তু মিথ্যাত্বনিয়ত স্কন্ধের আলম্বন-প্রত্যয়ে প্রত্যয়
''')
add(REM,'''
Ka = ক
Kha = খ
Ga = গ
Gha = ঘ
Yathā anulome ekekassa padassa ekamūlakaṃ, dumūlakaṃ, timūlakaṃ, catumūlakaṃ, yāva tevīsatimūlakaṃ evaṃ paccanīyepi vitthāretabbaṃ. = অনুলোমে এক একটি পদের একমূলক, দ্বিমূলক, ত্রিমূলক, চতুর্মূলক, ত্রয়োবিংশতিমূলক পর্যন্ত যেমন, তেমন প্রতিলোমেও বিস্তার করতে হবে।
Paṭiccattaṃ nāma sahajātattaṃ, sahajātattaṃ nāma paṭiccattaṃ. = নির্ভরতা মানে সহজাত হওয়া, সহজাত হওয়া মানে নির্ভরতা।
Paccayattaṃ nāma nissayattaṃ, nissayattaṃ nāma paccayattaṃ. = প্রত্যয় হওয়া মানে আশ্রয় হওয়া, আশ্রয় হওয়া মানে প্রত্যয় হওয়া।
Saṃsaṭṭhattaṃ nāma sampayuttattaṃ, sampayuttattaṃ nāma saṃsaṭṭhattaṃ. = সংশ্লিষ্ট হওয়া মানে সম্প্রযুক্ত হওয়া, সম্প্রযুক্ত হওয়া মানে সংশ্লিষ্ট হওয়া।
Sabbāni padāni vitthāretabbāni, imāni alikhitesu padesu tīṇi pañhā. Napurejātamūlake nahetuyā ṭhitena āsevane ca magge ca eko pañho kātabbo, avasesāni nahetupaccayasadisāni. Napacchājātapaccayā paripuṇṇaṃ naadhipatipaccayasadisaṃ. = সব পদ বিস্তার করতে হবে, না লেখা এই পদগুলোতে তিনটি প্রশ্ন। না-পূর্বজাতমূলকে না-হেতুতে স্থিত থেকে অনুশীলনে ও মার্গে একটি প্রশ্ন করতে হবে, অবশিষ্টগুলো না-হেতু-প্রত্যয়ের সদৃশ। না-পশ্চাৎজাত-প্রত্যয়ে পরিপূর্ণ, না-অধিপতি-প্রত্যয়ের সদৃশ।
saddhāpañcamakesu "mānaṃ jappeti, diṭṭhiṃ gaṇhātī"ti kātabbaṃ, avasesesu na kātabbaṃ = শ্রদ্ধা প্রভৃতি পাঁচটিতে “মান পোষণ করে, দৃষ্টি গ্রহণ করে” এভাবে করতে হবে, অবশিষ্টগুলোতে করতে হবে না
Yathā kusalattikassa paccanīyagaṇanā gaṇitā, evaṃ idampi asammuyhantena sabbaṃ mūlakaṃ gaṇetabbaṃ . = কুশল-ত্রিকের প্রতিলোম-গণনা যেভাবে গণনা করা হয়েছে, সেভাবে এটিও বিভ্রান্ত না হয়ে সব মূলক গণনা করতে হবে।
paṭisandhi kātabbā . = প্রতিসন্ধি করতে হবে।
Naāsevanamūlake avitakkavicāramattaṃ vipākena saha gacchantena napurejātasadisaṃ kātabbaṃ, avitakkavicāramattañca avitakkavicāramattagacchantena vipāko dassetabbo. = না-অনুশীলনমূলকে অবিতর্ক-বিচারমাত্রকে বিপাকের সঙ্গে নেওয়ার সময় না-পূর্বজাতের সদৃশ করতে হবে, আর অবিতর্ক-বিচারমাত্রকে অবিতর্ক-বিচারমাত্রের সঙ্গে নেওয়ার সময় বিপাক দেখাতে হবে।
Paṭisandhikkhaṇe pañca pañhā kātabbā. Yattha avitakkavicāramattaṃ āgacchati tattha vipākaṃ kātabbaṃ. Naadhipatimūlake sattatiṃsa pañhā kātabbā. = প্রতিসন্ধিক্ষণে পাঁচটি প্রশ্ন করতে হবে। যেখানে অবিতর্ক-বিচারমাত্র আসে, সেখানে বিপাক করতে হবে। না-অধিপতিমূলকে সাঁইত্রিশটি প্রশ্ন করতে হবে।
Navipāke sattatiṃsa pañhā kātabbā. Naāhāra-naindriya-najhāna-namagga-nasampayuttanavippayutta-nonatthi-novigatapaccayā vitthāretabbā. = না-বিপাকে সাঁইত্রিশটি প্রশ্ন করতে হবে। না-আহার, না-ইন্দ্রিয়, না-ধ্যান, না-মার্গ, না-সম্প্রযুক্ত, না-বিপ্রযুক্ত, না-অনুপস্থিতি ও না-বিগত প্রত্যয় বিস্তার করতে হবে।
Ghaṭanā kusalattikasadisāyeva. Pañhāvāragaṇanaṃ evaṃ asammohantena gaṇetabbaṃ. = সমাবেশ কুশল-ত্রিকেরই সদৃশ। প্রশ্ন পর্বের গণনা এভাবে বিভ্রান্ত না হয়ে গণনা করতে হবে।
naadhipatipaṭisandhikkhaṇe paripuṇṇaṃ = না-অধিপতিতে প্রতিসন্ধিক্ষণে পরিপূর্ণ
saṃkhittaṃ. Tisso pañhā, dassanena nayena vibhajitabbā, "uddhacca"nti niyāmetabbaṃ = সংক্ষিপ্ত। তিনটি প্রশ্ন, দর্শনের পদ্ধতিতে ভাগ করতে হবে, “ঔদ্ধত্য” বলে নির্দিষ্ট করতে হবে
Idhāpi "sahajātaṃ, purejātaṃ" yaṃ missakapañhā atthi, pāḷiyaṃ kātabbaṃ = এখানেও “সহজাত, পূর্বজাত” যে মিশ্র প্রশ্ন আছে, তা মূল পাঠে করতে হবে
idhāpi "sahajātaṃ, purejātaṃ" yaṃ missakapañhā atthi = এখানেও “সহজাত, পূর্বজাত” যে মিশ্র প্রশ্ন আছে
Idhāpi sahajātaṃ, purejātaṃ atthi. Ye te pañhā na likhitā, te pāḷiyaṃ gaṇentānaṃ byañjanena na samenti. Te pāḷiyaṃ na likhitā gaṇanā pākaṭā honti. Yadi saṃsayo uppajjati, anulome atthipaccaye pekkhitabbaṃ. = এখানেও সহজাত, পূর্বজাত আছে। যে প্রশ্নগুলো লেখা হয়নি, মূল পাঠে গণনাকারীদের কাছে সেগুলো শব্দে মেলে না। মূল পাঠে লেখা হয়নি এমন সেই গণনাগুলো স্পষ্ট। যদি সংশয় উৎপন্ন হয়, অনুলোমে উপস্থিতি-প্রত্যয়ে দেখতে হবে।
sekkhaghaṭanesu tīṇi = শৈক্ষ্য সমাবেশে তিনটি
naārammaṇe gahite pakatārammaṇampi upanissayārammaṇampi dvepi chijjanti = না-আলম্বন নেওয়া হলে স্বাভাবিক আলম্বন ও প্রবল-আশ্রয়-আলম্বন, দুটিই বাদ পড়ে
Iminā kāraṇena anidassanaappaṭighamūlake satta pañhā vibhajitabbā, niṭṭhānapadā natthi. = এই কারণে অনিদর্শন-অপ্রতিঘমূলকে সাতটি প্রশ্ন ভাগ করতে হবে, সমাপ্তির পদ নেই।
Sahajātavāropi paccayavāropi nissayavāropi paṭiccavārasadisāyeva pañhā. Mahābhūtesu niṭṭhitesu "vatthuṃ paccayā"ti kātabbā. Pañcāyatanāni anulomepi paccanīyepi yathā labbhanti tathā kātabbā. Saṃsaṭṭhavāropi sampayuttavāropi paripuṇṇo. Rūpaṃ natthi, arūpameva. = সহজাত পর্ব, প্রত্যয় পর্ব ও আশ্রয় পর্বেও প্রশ্ন নির্ভরতা পর্বেরই সদৃশ। মহাভূত শেষ হলে “বস্তুর প্রত্যয়ে” করতে হবে। পাঁচ আয়তন অনুলোমে ও প্রতিলোমেও যেভাবে পাওয়া যায়, সেভাবে করতে হবে। সংশ্লিষ্ট পর্ব ও সম্প্রযুক্ত পর্বও পরিপূর্ণ। রূপ নেই, কেবল অরূপ।
tattha tattha ṭhitena imaṃ kātabbaṃ dutiyagamanasadisaṃ = সেখানে সেখানে স্থিত থেকে এটি দ্বিতীয় পদ্ধতির সদৃশ করতে হবে
yāva vatthu nahetū khandhā, ca tāva kātabbaṃ = বস্তু ও হেতু নয় এমন স্কন্ধ পর্যন্ত করতে হবে
paṭiccavārasadisaṃ. Vipākavibhaṅge nava pañhā = নির্ভরতা পর্বের সদৃশ। বিপাক-বিভঙ্গে নয়টি প্রশ্ন
Sabbaṃ yāva asaññasattā tāva kātabbaṃ. = অসংজ্ঞসত্ত্ব পর্যন্ত সব করতে হবে।
evaṃ sabbaṃ sappaccayagaṇanāhi saddhiṃ kātabbaṃ = এভাবে সব প্রত্যয়-গণনাসহ করতে হবে
naanantarapadādī paccanīyasadisā = না-অনন্তর ইত্যাদি পদ প্রতিলোমের সদৃশ
nasamanantarapadādī paccanīyasadisā = না-সমনন্তর ইত্যাদি পদ প্রতিলোমের সদৃশ
yāva āsaññasattā = অসংজ্ঞসত্ত্ব পর্যন্ত
Pañhāvāre hetupaccayepi ārammaṇapaccayepi lokuttaraṃ na kātabbaṃ, sekhā gotrabhuṃ paccavekkhanti, vodānaṃ paccavekkhantīti kātabbā. Adhipatipaccayampi sabbaṃ jānitvā kātabbaṃ. = প্রশ্ন পর্বে হেতু-প্রত্যয়ে ও আলম্বন-প্রত্যয়েও লোকোত্তর করতে হবে না, “শৈক্ষ্যরা গোত্রভূ প্রত্যবেক্ষণ করে, পবিত্রতা প্রত্যবেক্ষণ করে” এভাবে করতে হবে। অধিপতি-প্রত্যয়ও সব জেনে করতে হবে।
yattha yattha vatthu labbhati, tattha tattha ninnetabbaṃ = যেখানে যেখানে বস্তু পাওয়া যায়, সেখানে সেখানে নির্ণয় করতে হবে
napurejāte vibhajantena arūpaṃ paṭhamaṃ kātabbaṃ, rūpaṃ yattha labbhati pacchā kātabbaṃ, paṭighañca arūpe natthi = না-পূর্বজাত ভাগ করার সময় অরূপ আগে করতে হবে, রূপ যেখানে পাওয়া যায় পরে করতে হবে, আর অরূপে প্রতিঘ নেই
Ārabbha kātabbā. Imasmiṃ duke lokuttaraṃ natthi, ganthadukasadisaṃ, ninnānākaraṇaṃ. "Ganthaniya"nti niyāmetabbaṃ, magge nava pañhā kātabbā. = ভিত্তি করে করতে হবে। এই দ্বিকে লোকোত্তর নেই, গ্রন্থি-দ্বিকের সদৃশ, পার্থক্যহীন। “গ্রন্থিনীয়” বলে নির্দিষ্ট করতে হবে, মার্গে নয়টি প্রশ্ন করতে হবে।
Evaṃ itarepi tīṇi ārabbha kātabbāni. Imaṃ dukaṃ parāmāsadukasadisaṃ. Lokuttaraṃ yahiṃ na labbhati tahiṃ na kātabbaṃ. = এভাবে অন্য তিনটিও ভিত্তি করে করতে হবে। এই দ্বিক পরামাস-দ্বিকের সদৃশ। লোকোত্তর যেখানে পাওয়া যায় না, সেখানে করতে হবে না।
paṭiccasadisā, pañhāghaṭanā natthi = নির্ভরতা পর্বের সদৃশ, প্রশ্ন-সমাবেশ নেই
Evaṃ navapi pañhā kātabbā. "Ahetuka"nti niyāmetabbaṃ. Yathā anulome labbhati evaṃ kātabbaṃ. Tīṇi moho yathā cittasamuṭṭhānaduke evameva kātabbā. = এভাবে নয়টি প্রশ্নই করতে হবে। “অহেতুক” বলে নির্দিষ্ট করতে হবে। অনুলোমে যেভাবে পাওয়া যায়, সেভাবে করতে হবে। তিনটিতে মোহ চিত্তসমুত্থান-দ্বিকে যেমন, তেমনই করতে হবে।
cittasahabhūdukasadisā, ninnānākaraṇaṃ. Tīṇipi pacchājātā. Dve. Ekamūlānaṃ ekā ghaṭanā = চিত্তসহভূ-দ্বিকের সদৃশ, পার্থক্যহীন। তিনটিই পশ্চাৎজাত। দুটি। একমূলকের একটি সমাবেশ
tīṇipi pūretvā kātabbā, cittassāti kātabbā, sampayuttakānañcāti kātabbā = তিনটিই পূরণ করে করতে হবে, “চিত্তের” করতে হবে, “ও সম্প্রযুক্তদের” করতে হবে
saṃkhittaṃ. Yathā nikkhittapadāni vibhajitabbāni paripuṇṇāni = সংক্ষিপ্ত। পদগুলো যেভাবে স্থাপিত, সেভাবে ভাগ করতে হবে, পরিপূর্ণ
saṃkhittaṃ, yathā nikkhittapadāni vitthāretabbāni = সংক্ষিপ্ত, পদগুলো যেভাবে স্থাপিত, সেভাবে বিস্তার করতে হবে
saṃkhittaṃ, yathā nikkhittapadāni vibhajitabbāni = সংক্ষিপ্ত, পদগুলো যেভাবে স্থাপিত, সেভাবে ভাগ করতে হবে
Sahajātavāro paṭiccavārasadiso vibhajantena diṭṭhupādānaṃ "sahajātaṃ kāmupādāna"nti kātabbaṃ. = সহজাত পর্ব নির্ভরতা পর্বের সদৃশ, ভাগ করার সময় দৃষ্টি-উপাদানকে “সহজাত কাম-উপাদান” করতে হবে।
tīṇi ghaṭanupanissayepi tīṇi = তিনটি, সমাবেশে, প্রবল-আশ্রয়েও তিনটি
evaṃ navapi kātabbā, ekekassa mūle tīṇi tīṇi pañhā = এভাবে নয়টিই করতে হবে, এক একটির মূলে তিনটি তিনটি প্রশ্ন
itare dve kilesadukasadisā, ghaṭanārammaṇāpi kilesadukasadisā = অন্য দুটি ক্লেশ-দ্বিকের সদৃশ, সমাবেশের আলম্বনও ক্লেশ-দ্বিকের সদৃশ
Itare dve anantarā kilesadukasadisā, ninnānākaraṇā. Ghaṭanānantarampi sabbe paccayā kilesadukasadisā, ninnānākaraṇā. Upanissaye lokuttaraṃ natthi, idaṃ dukaṃ kilesadukasadisaṃ, ninnānākaraṇaṃ. = অন্য দুটি অনন্তর ক্লেশ-দ্বিকের সদৃশ, পার্থক্যহীন। সমাবেশের অনন্তরও, সব প্রত্যয় ক্লেশ-দ্বিকের সদৃশ, পার্থক্যহীন। প্রবল-আশ্রয়ে লোকোত্তর নেই, এই দ্বিক ক্লেশ-দ্বিকের সদৃশ, পার্থক্যহীন।
Paccayavārapaccanīye nahetupaccaye uddhaccasahagate tīṇi, moho uddharitabbo. Sabbepi vārā dassanadukasadisā, uddhaccapaccanīyampi nānaṃ. = প্রত্যয় পর্বের প্রতিলোমে না-হেতু-প্রত্যয়ে ঔদ্ধত্যসহগতে তিনটি, মোহ তুলে ধরতে হবে। সব পর্বও দর্শন-দ্বিকের সদৃশ, ঔদ্ধত্যের প্রতিলোমও পার্থক্য।
ghaṭanārammaṇā tīṇipi kātabbā = সমাবেশের আলম্বন তিনটিই করতে হবে
Anantarapaccaye nabhāvanāya pahātabbahetukakāraṇā vicikicchāsahagato moho na kātabbo, uddhaccasahagato moho kātabbo. = অনন্তর-প্রত্যয়ে, “ভাবনা দ্বারা পরিত্যাজ্য-হেতুক নয়” হওয়ার কারণে সন্দেহসহগত মোহ করতে হবে না, ঔদ্ধত্যসহগত মোহ করতে হবে।
ghaṭanūpanissayāpi tīṇipi kātabbā = সমাবেশের প্রবল-আশ্রয় তিনটিই করতে হবে
Parantena sakabhaṇḍachandarāgopi kātabbo. = শেষে নিজের জিনিসের প্রতি ছন্দ-রাগও করতে হবে।
Parantena "sakabhaṇḍachandarāgo"ti kātabbaṃ. = শেষে “নিজের জিনিসের প্রতি ছন্দ-রাগ” করতে হবে।
Saṃkhittaṃ. Hetupaccayasadisaṃ. "Ahetuka"nti niyāmetabbaṃ. = সংক্ষিপ্ত। হেতু-প্রত্যয়ের সদৃশ। “অহেতুক” বলে নির্দিষ্ট করতে হবে।
Nava pañhā kātabbā. "Ahetukā"ti niyāmetabbā tīṇiyeva. Moho uddharitabbo, yathā paṭiccavāre hetupaccayasadisāyeva pañhā pañcaviññāṇā atirekā moho vitakkaṃ. = নয়টি প্রশ্ন করতে হবে। কেবল তিনটি “অহেতুক” বলে নির্দিষ্ট করতে হবে। মোহ তুলে ধরতে হবে, নির্ভরতা পর্বে যেমন, প্রশ্ন হেতু-প্রত্যয়েরই সদৃশ, পঞ্চবিজ্ঞান, মোহ ও বিতর্ক অতিরিক্ত।
heṭṭhā likhitaṃ lekhaṃ iminā kāraṇena daṭṭhabbaṃ = আগে লিখিত লেখা এই কারণে দেখতে হবে
dutiyavāre likhitapadā sabbe kātabbā = দ্বিতীয় পর্বে লিখিত সব পদ করতে হবে
Paccanīyavibhaṅgagaṇanāpi savitakkadukasadisā. Yadipi na sameti imaṃ anulomaṃ paccavekkhitvā gaṇetabbaṃ, itare dve gaṇanā gaṇetabbā. = প্রতিলোম-বিভঙ্গের গণনাও সবিতর্ক-দ্বিকের সদৃশ। যদি না মেলে, এই অনুলোম ভালোভাবে দেখে গণনা করতে হবে, অন্য দুটি গণনা গণনা করতে হবে।
Evaṃ itare dve gaṇanāpi sahajātavāropi paṭiccavārasadisā. Paccayavāre pavattipi paṭisandhipi vitthāretabbā, yathā sappītikadukapaccayavārapaccanīyepi pavatte vatthu ca vitthāretabbaṃ, yathā sappītikaduke ekoyeva moho, evaṃ itare dve gaṇanāpi nissayavāropi saṃsaṭṭhavāropi sampayuttavāropi yathā sappītikadukaṃ, evaṃ kātabbaṃ. = এভাবে অন্য দুটি গণনা ও সহজাত পর্বও নির্ভরতা পর্বের সদৃশ। প্রত্যয় পর্বে প্রবাহ ও প্রতিসন্ধিও বিস্তার করতে হবে, সপ্রীতিক-দ্বিকের প্রত্যয় পর্বের প্রতিলোমেও যেমন, প্রবাহে বস্তুও বিস্তার করতে হবে, সপ্রীতিক-দ্বিকে যেমন কেবল একটি মোহ, তেমন অন্য দুটি গণনা, আশ্রয় পর্ব, সংশ্লিষ্ট পর্ব ও সম্প্রযুক্ত পর্বও সপ্রীতিক-দ্বিক যেমন, তেমন করতে হবে।
Evaṃ paccanīyavibhaṅgopi gaṇanāpi sappītikadukasadisaṃ kātabbaṃ, yadipi vimati atthi anulomaṃ passitvā gaṇetabbaṃ. = এভাবে প্রতিলোম-বিভঙ্গ ও গণনাও সপ্রীতিক-দ্বিকের সদৃশ করতে হবে, যদি সংশয় থাকে, অনুলোম দেখে গণনা করতে হবে।
yathā savitakkadukasadisaṃ paccayavāre nānākaraṇaṃ. "Upekkha"nti navapi pañhā kātabbā, paṭisandhipavattipi vatthupi. = যেমন সবিতর্ক-দ্বিকের সদৃশ, প্রত্যয় পর্বে পার্থক্য। “উপেক্ষা” বলে নয়টি প্রশ্নই করতে হবে, প্রতিসন্ধি, প্রবাহ ও বস্তুও।
Yathā sappītikadukaṃ evaṃ ārammaṇampi adhipatipi vitthāretabbā, "upekkhā"ti nānaṃ. = সপ্রীতিক-দ্বিক যেমন, তেমন আলম্বন ও অধিপতিও বিস্তার করতে হবে, “উপেক্ষা” এটাই পার্থক্য।
suddhake arūpamissake ca "vipāka"nti niyāmetabbaṃ, rūpamissake natthi. Saṃkhittaṃ = শুদ্ধে ও অরূপ-মিশ্রে “বিপাক” বলে নির্দিষ্ট করতে হবে, রূপ-মিশ্রে নেই। সংক্ষিপ্ত
suddhike arūpe ca missake ca "vipāka"nti niyāmetabbaṃ = শুদ্ধ অরূপে ও মিশ্রে “বিপাক” বলে নির্দিষ্ট করতে হবে
tadārammaṇāyeva labbhanti = কেবল তদালম্বন পাওয়া যায়
Yathā cūḷantaraduke lokiyadukagamanaṃ, evaṃ imampi ñātabbaṃ. Sahajātavāropi…pe… pañhāvāropi vitthāretabbā. = ক্ষুদ্র অন্তর দ্বিকে লৌকিক-দ্বিকের পদ্ধতি যেমন, তেমন এটিও জানতে হবে। সহজাত পর্বও…পে… প্রশ্ন পর্বও বিস্তার করতে হবে।
ādimhi tīṇi, sahajātādhipati, majjhimesu tīsu majjhimānulomikāyeva pañhā, sahajātādhipati, = শুরুতে তিনটি, সহজাত-অধিপতি, মাঝের তিনটিতে কেবল মাঝের অনুলোমের প্রশ্ন, সহজাত-অধিপতি,
Saṃkhittaṃ. Yathā mahantaraduke cetasikadukakusalasadisaṃ, tattakā eva pañhā. Sahajātavārampi…pe… pañhāvārampi vitthāretabbaṃ. = সংক্ষিপ্ত। যেমন মহা অন্তর দ্বিকে চৈতসিক-দ্বিক-কুশলের সদৃশ, প্রশ্ন ততগুলোই। সহজাত পর্বও…পে… প্রশ্ন পর্বও বিস্তার করতে হবে।
ajjhattiko bāhirassa gamanakāle sahajātādhipati, majjhe tīsupi sahajātādhipati = অভ্যন্তরীণ থেকে বাহ্যিকে যাওয়ার সময় সহজাত-অধিপতি, মাঝের তিনটিতেই সহজাত-অধিপতি
sappītikadukasadisaṃ, upekkhāti nānāupekkhā abyākate. Paccanīye nahetuyā nava, najhāne cha = সপ্রীতিক-দ্বিকের সদৃশ, “উপেক্ষা” বলতে অব্যাকৃতে নানা উপেক্ষা। প্রতিলোমে না-হেতুতে নয়টি, না-ধ্যানে ছয়টি
saṃkhittaṃ. Yathā kāmāvacaradukaabyākatasadisaṃ, ettakāyeva pañhā heṭṭhuparikaṃ parivattanti. Sahajātavārampi…pe… pañhāvārampi sabbattha vitthāretabbaṃ = সংক্ষিপ্ত। যেমন কামাবচর-দ্বিক-অব্যাকৃতের সদৃশ, কেবল এতগুলো প্রশ্ন নিচে-উপরে পালটায়। সহজাত পর্বও…পে… প্রশ্ন পর্বও সর্বত্র বিস্তার করতে হবে
Yathā saṃkiliṭṭhattikahetudukaṃ, evaṃ vitthāretabbaṃ. = সংক্লিষ্ট-ত্রিক-হেতু-দ্বিক যেমন, তেমন বিস্তার করতে হবে।
oghagocchakayogagocchakesu āmasanaṃ āsavagocchake āmasanasadisaṃ = ওঘ-গুচ্ছ ও যোগ-গুচ্ছে পদের উল্লেখ আসব-গুচ্ছের পদের উল্লেখের সদৃশ
Paccanīyadukamattāni na vattabbaṃ dhammaṃ pūretuṃ nava nava pañhāni karotu. = কেবল প্রতিলোমের দ্বিকগুলো; “বলা যায় না” এমন ধর্ম পূরণ করতে নয়টি নয়টি প্রশ্ন করা হোক।
saṃkhittaṃ, nanocittapadaṃ na labbhati = সংক্ষিপ্ত, “‘চিত্ত নয়’ নয়” পদ পাওয়া যায় না
Nanocittapadaṃ na labbhati. = “‘চিত্ত নয়’ নয়” পদ পাওয়া যায় না।
Tīṇi veditakaṃ kātabbaṃ. = বেদনা-সংক্রান্ত তিনটি করতে হবে।
Nahetunaanidassanasappaṭighamūlepi tīṇiyeva. = “হেতু নয় ও অনিদর্শন-সপ্রতিঘ নয়” মূলেও কেবল তিনটি।
Nasahetukanaanidassanasappaṭighamūlepi tīṇiyeva. = “সহেতুক নয় ও অনিদর্শন-সপ্রতিঘ নয়” মূলেও কেবল তিনটি।
Nahetusampayuttaṃ nasanidassanasappaṭighaṃ sahetukadukasadisaṃ. Tīṇi pañhā. Hetusahetukaduke ca hetuhetusampayuttaduke ca pañhā no labbhati. = “হেতু-সম্প্রযুক্ত নয় ও সনিদর্শন-সপ্রতিঘ নয়” সহেতুক-দ্বিকের সদৃশ। তিনটি প্রশ্ন। হেতু-সহেতুক-দ্বিকে ও হেতু-হেতু-সম্প্রযুক্ত-দ্বিকে প্রশ্ন পাওয়া যায় না।
Naappaccayanaanidassanaappaṭighamūlepi ekameva. = “অপ্রত্যয় নয় ও অনিদর্শন-অপ্রতিঘ নয়” মূলেও কেবল একটি।
Naāsavasampayuttanaanidassanasappaṭighamūle tīṇiyeva. = “আসব-সম্প্রযুক্ত নয় ও অনিদর্শন-সপ্রতিঘ নয়” মূলে কেবল তিনটি।
Āsavavippayuttanasāsavanaanidassanasappaṭighamūlepi purimanayeneva tīṇi pañhā. = “আসব-বিপ্রযুক্ত, সাসব নয় ও অনিদর্শন-সপ্রতিঘ নয়” মূলেও আগের পদ্ধতিতেই তিনটি প্রশ্ন।
Akusalāneva tīṇi. = কেবল অকুশল তিনটি।
Naanidassanasappaṭighanaabyākatamūlāni sattameva, dukamūlāni sattameva, sabbaṃ ekavīsatimeva. = “অনিদর্শন-সপ্রতিঘ নয় ও অব্যাকৃত নয়” মূলের কেবল সাতটি, দ্বিকমূলের কেবল সাতটি, সব মিলে কেবল একুশটি।
''')
add(REM,'''
"arūpe"ti niyāmetabbaṃ "paṭisandhikkhaṇe"ti ca = “অরূপে” এবং “প্রতিসন্ধিক্ষণে” বলে নির্দিষ্ট করতে হবে
paṭiccavārapaccanīye navippayuttasadisaṃ, ninnānaṃ. Ekādasa = নির্ভরতা পর্বের প্রতিলোমে না-বিপ্রযুক্তের সদৃশ, কোনো পার্থক্য নেই। এগারোটি
paṭiccavārapaccanīye vippayuttasadisaṃ = নির্ভরতা পর্বের প্রতিলোমে বিপ্রযুক্তের সদৃশ
saṃkhittaṃ. Paccayavāre nissayavārasadisaṃ. Visuṃ ghaṭanā natthi = সংক্ষিপ্ত। প্রত্যয় পর্বে আশ্রয় পর্বের সদৃশ। আলাদা সমাবেশ নেই
paṭisandhipi kaṭattāpi natthi, pañcavokāreyeva kātabbā = প্রতিসন্ধি ও কৃতকর্মজাত কোনোটিই নেই, কেবল পঞ্চবোকারে করতে হবে
paccayavārasadisā, pañhāghaṭanā natthi = প্রত্যয় পর্বের সদৃশ, প্রশ্নের সমাবেশ নেই
paṭiccasadisā, pañhāghaṭanā natthi = নির্ভরতা পর্বের সদৃশ, প্রশ্নের সমাবেশ নেই
saṃkhittaṃ, yathā nikkhittapadāni vitthāretabbāni. = সংক্ষিপ্ত, রাখা পদগুলো যেমন, তেমন বিস্তার করতে হবে।
Saṃkhittaṃ. Yathā dassanena pahātabbahetukadukaṃ evaṃ bhāvanāya pahātabbahetukapaccayāpi paccanīyāpi vibhāgopi gaṇanāpi ninnānākaraṇā. = সংক্ষিপ্ত। দর্শন দ্বারা পরিত্যাজ্য-হেতুক-দ্বিক যেমন, ভাবনা দ্বারা পরিত্যাজ্য-হেতুকের প্রত্যয়, প্রতিলোম, বিভাগ ও গণনাও তেমন, কোনো পার্থক্য নেই।
Imāni paccayāni sappītikakaraṇena vibhajitabbāni. = এই প্রত্যয়গুলো সপ্রীতিকের পদ্ধতিতে বিভক্ত করতে হবে।
arūpadukasadisā kātabbā, āmasanā nānāpadāyeva = অরূপ-দ্বিকের সদৃশ করতে হবে, কেবল উল্লেখ করা পদগুলো ভিন্ন
dassanena pahātabbamūlakaṃ ekaṃ, nadassane dve, ārammaṇādhipati, sahajātādhipati, ekārammaṇādhipati = দর্শন দ্বারা পরিত্যাজ্যমূলক একটি, না-দর্শনে দুটি, আলম্বন-অধিপতি, সহজাত-অধিপতি, একটি আলম্বন-অধিপতি
Abyākatavāre sabbattha paccayavasena gaṇetabbaṃ. = অব্যাকৃত পর্বে সর্বত্র প্রত্যয় অনুসারে গুনতে হবে।
evaṃ pañcapi pañhā kātabbā, tīṇiyeva moho. Saṃkhittaṃ = এভাবে পাঁচটি প্রশ্নই করতে হবে, কেবল তিনটিতে মোহ। সংক্ষিপ্ত
''')
for _a,_b in(('avipākaṃ','বিপাকহীন'),('savipākaṃ','বিপাকসহ')):
    for _n in '12345':
        for _s in(' – ','-','–',' –','– ',' - '): REM[N(_a+_s+_n)]=N(_b+' – ')+_n.translate(bn7.DIG)
add(WHOLE,'''
cha anulomamhi nayā sugambhīrāti = অনুলোমে ছয়টি পদ্ধতি অতি গভীর
cha paccanīyamhi nayā sugambhīrāti = প্রতিলোমে ছয়টি পদ্ধতি অতি গভীর
cha anulomapaccanīyamhi nayā sugambhīrāti = অনুলোম-প্রতিলোমে ছয়টি পদ্ধতি অতি গভীর
cha paccanīyānulomamhi nayā sugambhīrāti = প্রতিলোম-অনুলোমে ছয়টি পদ্ধতি অতি গভীর
niddesavāre tevīsatipaccayā = নির্দেশ পর্বে তেইশটি প্রত্যয়
kusalattike cha gocchakaṃ niṭṭhitaṃ = কুশল-ত্রিকে ছয় গুচ্ছ সমাপ্ত
nakenaci viññeyyaṃ naanidassanasappaṭighassa purimasadisaṃ navapañhaṃ kātabbaṃ = “কোনো একটির দ্বারা জ্ঞাতব্য নয় ও অনিদর্শন-সপ্রতিঘ নয়”-এর নয়টি প্রশ্ন আগেরটির সদৃশ করতে হবে
nakenaci viññeyyaṃ naanidassanaappaṭighamūlassa navapañhameva = “কোনো একটির দ্বারা জ্ঞাতব্য নয় ও অনিদর্শন-অপ্রতিঘ নয়” মূলের কেবল নয়টি প্রশ্ন
abyākato sanidassano dhammo nakusalassa nasanidassanassa = অব্যাকৃত সনিদর্শন ধর্ম কুশল নয় এবং সনিদর্শন নয় এমন ধর্মের
''')
add(REM,'''
Sahajātapaccaye paṭiccavāre sahajātavārasadisā nava pañhā. Aññamaññapaccaye paṭiccavāre aññamaññasadisaṃ tīṇi. Nissayapaccaye paccayavāre nissayavārasadisaṃ. Cattāripi hi visuṃ ghaṭanā natthi. Terasa pañhā. = সহজাত-প্রত্যয়ে নির্ভরতা পর্বের সহজাত পর্বের সদৃশ নয়টি প্রশ্ন। পারস্পরিক-প্রত্যয়ে নির্ভরতা পর্বের পারস্পরিকের সদৃশ তিনটি। আশ্রয়-প্রত্যয়ে প্রত্যয় পর্বের আশ্রয় পর্বের সদৃশ। কারণ চারটিরই আলাদা সমাবেশ নেই। তেরোটি প্রশ্ন।
iminā kāraṇena vibhajitabbā ekavīsāpi = এই কারণে একুশটিই বিভক্ত করতে হবে
''')
add(REM,'''
yathā nahetumūlakaṃ \ue000. Saṃkhittaṃ = না-হেতুমূলক যেমন \ue000। সংক্ষিপ্ত
''')
add(WHOLE,'''
Dvikkhattuṃ kāmacchandena, catukkhattuṃ paṭighena ca; = কামচ্ছন্দের সঙ্গে দুইবার, প্রতিঘের সঙ্গে চারবার;
Uddhaccaṃ vicikicchā ca, ubhopete sakiṃ sakiṃ; = ঔদ্ধত্য ও সন্দেহ, এ দুটি একবার করে;
Nīvaraṇānaṃ nīvaraṇehi, aṭṭhavidhaṃ payojanaṃ. = নীবরণের সঙ্গে নীবরণের যোগ আট প্রকার।
anulomapaṭṭhānaṃ niṭṭhitaṃ = অনুলোম-পট্ঠান সমাপ্ত
paccanīyapaṭṭhānaṃ niṭṭhitaṃ = প্রতিলোম-পট্ঠান সমাপ্ত
anulomapaccanīyapaṭṭhānaṃ niṭṭhitaṃ = অনুলোম-প্রতিলোম-পট্ঠান সমাপ্ত
diṭṭhiṃ paṭicca diṭṭhi na uppajjati = দৃষ্টির উপর নির্ভর করে দৃষ্টি উৎপন্ন হয় না
napurejāte sattatiṃsa paṭiccavārapaccanīyasadisaṃ = না-পূর্বজাতে সাঁইত্রিশটি, নির্ভরতা পর্বের প্রতিলোমের সদৃশ
yaṃ vatthuṃ parāmasantassa micchattaniyatā khandhā uppajjanti = যে বস্তুকে ভুলভাবে আঁকড়ে ধরার সময় মিথ্যাত্বনিয়ত স্কন্ধ উৎপন্ন হয়
taṃ vatthu micchattaniyatānaṃ khandhānaṃ ārammaṇapaccayena paccayo = সেই বস্তু মিথ্যাত্বনিয়ত স্কন্ধের আলম্বন-প্রত্যয়ে প্রত্যয়
cetopariyañāṇena sahetukā ceva na ca hetucittasamaṅgissa cittaṃ jānāti = চিত্ত-পর্যায়-জ্ঞান দ্বারা সহেতুক কিন্তু হেতু নয় এমন চিত্তযুক্ত ব্যক্তির চিত্ত জানে
cetopariyañāṇena nocittasamaṅgissa cittaṃ jānāti = চিত্ত-পর্যায়-জ্ঞান দ্বারা চিত্ত নয় এমন ধর্মের সমঙ্গীর চিত্ত জানে
''')
add(WHOLE,'''
lokiye ekaṃ = লৌকিকে একটি
lokuttare tīṇi = লোকোত্তরে তিনটি
cittavippayutte tīṇi = চিত্ত-বিপ্রযুক্তে তিনটি
''')
WHOLE['naāsevanepi sadisaṃ']=N(bn7.loc('naāsevane')+'ও সদৃশ')
add(WHOLE,'''
yattha avitakkavicāramattopi āgacchati = যেখানে অবিতর্ক-বিচারমাত্রও আসে
tattha vipākā kātabbā = সেখানে বিপাক করতে হবে
''')
add(WHOLE,'''
paṭṭhānapāḷi paṭhamo bhāgo niṭṭhito = পট্ঠানপালির প্রথম ভাগ সমাপ্ত
anuppannaṃ vaṇṇasampadaṃ patthayamāno dānaṃ deti = অনুৎপন্ন বর্ণ-সম্পদ প্রার্থনা করতে করতে দান দেয়
kusalaṃ appaṭighañca abyākataṃ appaṭighañca tīṇi = কুশল অপ্রতিঘ ও অব্যাকৃত অপ্রতিঘ তিনটি
akusalaṃ appaṭighañca abyākataṃ appaṭighañca tīṇi = অকুশল অপ্রতিঘ ও অব্যাকৃত অপ্রতিঘ তিনটি
mahābhūte paccayā cittasamuṭṭhānaṃ rūpaṃ kaṭattārūpaṃ upādārūpaṃ khandhe vippayuttapaccayā = মহাভূতের প্রত্যয়ে চিত্তসমুত্থান রূপ, কৃতকর্মজাত রূপ ও মহাভূত-হতে-উৎপন্ন রূপ, স্কন্ধের বিপ্রযুক্ত-প্রত্যয়ে
''')
add(WHOLE,'''
dutiyassa jhānassa parikammaṃ dutiye jhāne vicārassa anantarapaccayena paccayo = দ্বিতীয় ধ্যানের পরিকর্ম দ্বিতীয় ধ্যানে বিচারের অনন্তর-প্রত্যয়ে প্রত্যয়
adukkhamasukhāya vedanāya = অদুঃখ-অসুখ বেদনার
''')
add(WHOLE,'''
nahetuyā tettiṃsa pañhā = না-হেতুতে তেত্রিশটি প্রশ্ন
hetuyā cha pañhā = হেতুতে ছয়টি প্রশ্ন
sattasu ṭhānesu satta mohā uddharitabbā mūlapadesuyeva = সাতটি স্থানে সাতটি মোহ তুলে ধরতে হবে, কেবল মূল পদগুলোতে
naārammaṇe satta cittasamuṭṭhānā uddharitabbā = না-আলম্বনে সাতটি চিত্তসমুত্থান তুলে ধরতে হবে
savitakkasavicāramūlakā satta pañhā naadhipatiyā kātabbā = সবিতর্ক-সবিচারমূলক সাতটি প্রশ্ন না-অধিপতিতে করতে হবে
nasamanantarampi naaññamaññampi naupanissayampi satta pañhā rūpaṃyeva = না-সমনন্তরেও, না-পারস্পরিকেও, না-প্রবল-আশ্রয়েও সাতটি প্রশ্ন, কেবল রূপ
cūḷantaraduke lokiyadukasadisaṃ = ক্ষুদ্র অন্তর দ্বিকে লৌকিক-দ্বিকের সদৃশ
vatthupurejātaṃ saṃkhittaṃ = বস্তু-পূর্বজাত সংক্ষিপ্ত
nibbānaṃ garuṃ = নির্বাণকে গুরুত্ব
maggaṃ garuṃ = মার্গকে গুরুত্ব
phalaṃ garuṃ = ফলকে গুরুত্ব
''')
add(WHOLE,'''
tikañca paṭṭhānavaraṃ dukuttamaṃ = শ্রেষ্ঠ ত্রিক-পট্ঠান ও উত্তম দ্বিক-পট্ঠান
dukaṃ tikañceva tikaṃ dukañca = দ্বিক-ত্রিক পট্ঠান এবং ত্রিক-দ্বিক পট্ঠান
tikaṃ tikañceva dukaṃ dukañca = ত্রিক-ত্রিক পট্ঠান এবং দ্বিক-দ্বিক পট্ঠান
naanantarampi \ue000 nasamanantarampi naaññamaññampi naupanissayampi satta pañhā rūpaṃyeva = না-অনন্তরেও \ue000, না-সমনন্তরেও, না-পারস্পরিকেও, না-প্রবল-আশ্রয়েও সাতটি প্রশ্ন, কেবল রূপ
''')
add(REM,'''
natthipi vigatampi anantarasadisaṃ = অনুপস্থিতিও বিগতও অনন্তরের সদৃশ
Āsevanamūlake vuṭṭhānassapi āvajjanāyapi pahātabbaṃ, sattarasa pañhā paripuṇṇā, anantarasadisā = অনুশীলনমূলকে “ব্যুত্থানের” ও “মন ফেরানোর” বাদ দিতে হবে, সতেরোটি প্রশ্ন পরিপূর্ণ, অনন্তরের সদৃশ
ime sahetukā kātabbā = এগুলো সহেতুক করতে হবে
cittasamuṭṭhānampi kaṭattārūpampi upādārūpampi natthi = চিত্তসমুত্থান রূপও, কৃতকর্মজাত রূপও, মহাভূত-হতে-উৎপন্ন রূপও নেই
ekā pañhā sabbe mahābhūtā kātabbā = একটি প্রশ্ন, সব মহাভূত করতে হবে
imāni tīṇi mūlāni ekasadisāni = এই তিনটি মূল একই রকম
Navipākaṃ namaggaṃ navippayuttaṃ nakammapaccayasadisaṃ. = না-বিপাক, না-মার্গ ও না-বিপ্রযুক্ত না-কর্ম-প্রত্যয়ের সদৃশ।
Nissayapaccayā yathā sahajātamūlakaṃ. Upanissayapaccayā yathā ārammaṇamūlakaṃ. = আশ্রয়-প্রত্যয়ে সহজাতমূলকের মতো। প্রবল-আশ্রয়-প্রত্যয়ে আলম্বনমূলকের মতো।
Nissayapaccayā yathā sahajātapaccayā. = আশ্রয়-প্রত্যয়ে সহজাত-প্রত্যয়ের মতো।
Navipākamūlake idaṃ nānākaraṇaṃ, avasesāni yathā nahetumūlakaṃ. = না-বিপাকমূলকে এটাই পার্থক্য, অবশিষ্টগুলো না-হেতুমূলকের মতো।
Saṃkhittaṃ. Yathā anulomaṃ sahajātasadisaṃ. = সংক্ষিপ্ত। অনুলোমে যেমন, তেমন সহজাতের সদৃশ।
''')
add(REM,'''
Idhāpi ārammaṇapaccayā upanissayapaccayā atthi, pāḷiyaṃ natthi. Gaṇentena upadhāretvā gaṇetabbaṃ. = এখানেও আলম্বন-প্রত্যয় ও প্রবল-আশ্রয়-প্রত্যয় আছে, মূল পাঠে নেই। গণনা করার সময় বিবেচনা করে গণনা করতে হবে।
Anantarapaccayā samanantarapaccayā yathā ārammaṇapaccayā, evaṃ vitthāretabbā. = আলম্বন-প্রত্যয়ে যেমন, তেমন অনন্তর-প্রত্যয়ে ও সমনন্তর-প্রত্যয়ে বিস্তার করতে হবে।
''')
add(REM,'''
Paṭisandhipi imesaṃ tiṇṇannaṃ kātabbā. = এই তিনটির ক্ষেত্রে প্রতিসন্ধিও করতে হবে।
''')
POSTL=[('আচয়গামী শীল…পে… প্রজ্ঞা। রাগকে','আচয়গামী শীলকে…পে… প্রজ্ঞাকে। রাগকে'),('বিভ্রান্ত না হয়ে এটাই পাঠের পদ্ধতি','বিভ্রান্ত না হয়ে পাঠ করার এটাই পদ্ধতি'),('সহজাত-অধিপতিও এই তিনটির করতে হবে','সহজাত-অধিপতিও এই তিনটির ক্ষেত্রে করতে হবে'),('অনুপস্থিতি-প্রত্যয়ে বিগত-প্রত্যয়ে আলম্বন-প্রত্যয়ের সদৃশ','অনুপস্থিতি-প্রত্যয়ে ও বিগত-প্রত্যয়ে আলম্বন-প্রত্যয়ের সদৃশ')]
bn7.POST+=[(N(a),N(b)) for a,b in POSTL]
add(REM,'''
ime satta paccayā sattarasa pañhā hetusadisā = এই সাতটি প্রত্যয়, সতেরোটি প্রশ্ন, হেতুর সদৃশ
mahābhūtānaṃ khandhānañca pacchā pañcāyatanāni ca vatthu ca kātabbā = মহাভূত ও স্কন্ধের পরে পাঁচ আয়তন ও বস্তু করতে হবে
vitthāretabbaṃ yāva. Nahetū khandhā = হেতু নয় এমন স্কন্ধ পর্যন্ত বিস্তার করতে হবে
nahetumūlakaṃ tīṇipi ekasadisaṃ = “হেতু নয়” মূলক তিনটিই একই রকম
evaṃ indriyapaccayā vitthāretabbā. Nava = এভাবে ইন্দ্রিয়-প্রত্যয় বিস্তার করতে হবে। নয়টি
ārabbhayeva kātabbā = কেবল “ভিত্তি করে” বলে করতে হবে
āvajjanāpi vuṭṭhānampi natthi, sabbattha purimā purimā kātabbā = মন ফেরানোও নেই, ব্যুত্থানও নেই, সর্বত্র “পূর্ববর্তী পূর্ববর্তী” বলে করতে হবে
purejātaṃ ārammaṇasadisaṃ kusalākusalassa vibhajitabbaṃ = পূর্বজাত আলম্বনের সদৃশ, কুশল ও অকুশল অনুসারে ভাগ করতে হবে
ime dve pūretukāmena kātabbā, purimagamanasadisaṃ = যে পূরণ করতে চায়, তাকে এই দুটি করতে হবে, আগের পদ্ধতির সদৃশ
Evaṃ dve pañhā pavattipaṭisandhi kātabbā. Saṃkhittaṃ. = এভাবে দুটি প্রশ্ন প্রবাহে ও প্রতিসন্ধিতে করতে হবে। সংক্ষিপ্ত।
''')
POST2=[('চিত্তসমুত্থানের রূপ','চিত্তসমুত্থান রূপ'),('পূর্ববর্তী “পূর্ববর্তী” বলে','“পূর্ববর্তী পূর্ববর্তী” বলে'),('কেবল তিনটি মোহ','কেবল তিনটিতে মোহ'),('ভিত্তি করে করতে হবে','“ভিত্তি করে” বলে করতে হবে'),
 ('ত্রিকে বিপ্রযুক্ত-প্রত্যয়ের সদৃশ','ত্রিকের বিপ্রযুক্ত-প্রত্যয়ের সদৃশ'),('ত্রিকে আশ্রয়-প্রত্যয়ের সদৃশ','ত্রিকের আশ্রয়-প্রত্যয়ের সদৃশ'),('ত্রিকে প্রত্যয় পর্বের সদৃশ','ত্রিকের প্রত্যয় পর্বের সদৃশ'),
 ('রূপ-আয়তন চক্ষু-বিজ্ঞানের…পে… “স্পর্শযোগ্য-আয়তন কায়-বিজ্ঞানের” এটি নেই','“রূপ-আয়তন চক্ষু-বিজ্ঞানের…পে… স্পর্শযোগ্য-আয়তন কায়-বিজ্ঞানের” এটি নেই'),
 ('প্রতিসন্ধি কবলীকৃত আহার দুটিতেই','প্রতিসন্ধি ও কবলীকৃত আহার দুটিতেই'),('প্রতিলোম ইত্যাদি গণনা ও সম্প্রযুক্ত পর্বেও সব','প্রতিলোম ইত্যাদি, গণনাও, সম্প্রযুক্ত পর্বেও সব'),('সহজাত ভিন্ন-ক্ষণিক এই উপায়ে','সহজাত ও ভিন্ন-ক্ষণিক, এই উপায়ে'),
 ('গ্রন্থি ও গ্রন্থি নয় এমন হেতু','গ্রন্থি হেতু ও গ্রন্থি নয় এমন হেতু'),('লোভ-সহগত','লোভসহগত'),('কামচ্ছন্দের সঙ্গে দুইবার','কাম-ছন্দের সঙ্গে দুইবার'),('thīnamiddhanīvaraṇaṃ] ঔদ্ধত্য','thīnamiddhanīvaraṇaṃ], ঔদ্ধত্য'),
 ('ভবাসব (চক্র গাঁথতে','ভবাসবের উপর নির্ভর করে (চক্র গাঁথতে'),('আলম্বনের সদৃশ অধিপতি-প্রত্যয়ে, পূর্বজাতও','অধিপতি-প্রত্যয় আলম্বনের সদৃশ, পূর্বজাতও'),('তিন প্রবল-আশ্রয়, পরামাস ও সম্প্রযুক্ত','তিনটি প্রবল-আশ্রয়; পরামাস ও সম্প্রযুক্ত'),('তিন প্রবল-আশ্রয় পরামাস ও সম্প্রযুক্ত','তিনটি প্রবল-আশ্রয়; পরামাস ও সম্প্রযুক্ত'),
 ('পার্থক্যহীন, এটাই পার্থক্য','পার্থক্যহীন, শুধু এই পার্থক্য'),('আলম্বন-অধিপতি সহজাত-অধিপতি করতে','আলম্বন-অধিপতি ও সহজাত-অধিপতি করতে'),('প্রবাহ ও প্রতিসন্ধি করতে হবে বিভ্রান্ত','প্রবাহে ও প্রতিসন্ধিতে করতে হবে বিভ্রান্ত'),('সব প্রশ্ন প্রবাহ ও প্রতিসন্ধি করতে হবে','সব প্রশ্ন প্রবাহে ও প্রতিসন্ধিতে করতে হবে'),
 ('নয়টি প্রশ্ন পঞ্চবিজ্ঞানও, আলম্বন-প্রত্যয়ে','নয়টি প্রশ্ন, পঞ্চবিজ্ঞানও আলম্বন-প্রত্যয়ে'),('বিপাক অতীত-আলম্বন একটি স্কন্ধ','বিপাক অতীত-আলম্বন এক স্কন্ধ'),('অসংজ্ঞসত্ত্বদের একটি…','অসংজ্ঞসত্ত্বদের এক…')]
bn7.POST+=[(N(a),N(b)) for a,b in POST2]
POST3='''
নয় প্রশ্ন ( = নয়টি প্রশ্ন (
দৃষ্টি ও স্ত্যান [পাঠভেদ (sī. syā.): thīnaṃ] ঔদ্ধত্য = দৃষ্টি, স্ত্যান [পাঠভেদ (sī. syā.): thīnaṃ], ঔদ্ধত্য
নয়টি প্রশ্নই অরূপে দুটি = নয়টি প্রশ্নই, অরূপে দুটি
ছয়টি কর্ম চারটি সহজাত ও ভিন্ন-ক্ষণিকও = ছয়টি কর্ম, চারটি সহজাতও, ভিন্ন-ক্ষণিকও
চারটি সহজাত ভিন্ন-ক্ষণিক করতে = চারটি সহজাত ও ভিন্ন-ক্ষণিক করতে
প্রতিলোমও অন্য দুটি গণনাও = প্রতিলোম ও অন্য দুটি গণনাও
প্রতিলোম-বিভঙ্গও অন্য তিনটি = প্রতিলোম-বিভঙ্গ ও অন্য তিনটি
তিনটি তিনটি = তিনটি করে
দুটিই অধিপতি = দুই অধিপতিই
দুটি অধিপতি তিনটিই করতে হবে, অন্য দুটিও তিনটি করতে = দুই অধিপতির তিনটি প্রশ্নই করতে হবে, অন্য দুটিরও তিনটি করতে
ঔদ্ধত্যের প্রতিলোমও পার্থক্য = ঔদ্ধত্যের প্রতিলোমেও পার্থক্য আছে
এই একটি কবলীকৃত = এই একটিও কবলীকৃত
মহাভূত ছয়টিতেই প্রশ্নগুলোতে করতে = ছয়টি প্রশ্নেই মহাভূত করতে
এই ছয়টিরই পঞ্চবিজ্ঞানমূলক করতে = এই ছয়টিরই পঞ্চবিজ্ঞানমূলক প্রশ্ন করতে
সহজাত-অধিপতিও এই তিনটির ক্ষেত্রে করতে = সহজাত-অধিপতি এই তিনটির ক্ষেত্রেও করতে
তিনটিরই একই রকম = তিনটিই একই রকম
সব মহাভূত কেবল তিনটিতে = সব মহাভূত, কেবল তিনটিতে
যেমন সবিতর্ক-দ্বিকের সদৃশ, প্রত্যয় পর্বে পার্থক্য। = প্রত্যয় পর্বে পার্থক্য সবিতর্ক-দ্বিকের সদৃশ।
পার্থক্যহীন কেবল সর্বত্র নয়টি = পার্থক্যহীন, সর্বত্রই নয়টি
রাখা পদগুলো যেমন, তেমন বিস্তার = পদগুলো যেভাবে স্থাপিত, সেভাবে বিস্তার
(সব চক্র করতে হবে) = (পুরো চক্রটি করতে হবে)
ভাগ করার সময় দৃষ্টি-উপাদানকে “সহজাত কাম-উপাদান” করতে = ভাগ করার সময় “দৃষ্টি-উপাদানের সহজাত কাম-উপাদান” করতে
অবশিষ্ট দুটিই আলম্বন-অধিপতি সহজাত-অধিপতিও = অবশিষ্ট দুটিই, আলম্বন-অধিপতি ও সহজাত-অধিপতিও,
দ্বিতীয়টিতে আলম্বন-অধিপতি সহজাত-অধিপতি = দ্বিতীয়টিতে আলম্বন-অধিপতি ও সহজাত-অধিপতি
দর্শন-দ্বিকের সদৃশ ভাবনা পার্থক্যহীন = ভাবনা দর্শন-দ্বিকের সদৃশ, পার্থক্যহীন
তেমন পার্থক্যহীন = তেমন, পার্থক্যহীন
নয়টি প্রশ্ন পরিপূর্ণ প্রীতি পার্থক্যহীন = নয়টি প্রশ্ন পরিপূর্ণ, প্রীতি পার্থক্যহীন
সর্বত্র প্রবাহ ও প্রতিসন্ধি নয়টি প্রশ্নই = সর্বত্র প্রবাহ ও প্রতিসন্ধি, নয়টি প্রশ্নই
কেবল প্রবাহ প্রতিসন্ধি নেই = কেবল প্রবাহ, প্রতিসন্ধি নেই
(এখানে আছে সব জায়গায় = (এখানে উপস্থিতি-প্রত্যয়ে সব জায়গায়
“ও সম্প্রযুক্তদের” করতে = “ও সম্প্রযুক্ত স্কন্ধের” করতে
(ভিত্তি করে দর্শন দ্বারা পরিত্যাজ্য-হেতুক-দ্বিকের = (“ভিত্তি করে” অংশ দর্শন দ্বারা পরিত্যাজ্য-হেতুক-দ্বিকের
“চিত্তসহভূ নয়” পদের কেবল গোড়ার অংশ পাওয়া = কেবল “চিত্তসহভূ নয়” পদের গোড়ার অংশই পাওয়া
মহাভূত-হতে-উৎপন্ন নয় এমন স্কন্ধ, রূপজীবিত-ইন্দ্রিয়, মহাভূত = মহাভূত-হতে-উৎপন্ন নয় এমন স্কন্ধ ও রূপজীবিত-ইন্দ্রিয়, মহাভূত
স্কন্ধ ও চিত্ত চিত্তসহভূ ও = স্কন্ধ ও চিত্ত, চিত্তসহভূ ও
স্পর্শ-পদে পার্থক্য = পদের উল্লেখে পার্থক্য
স্পর্শ-পদ পার্থক্যহীন = পদের উল্লেখ পার্থক্যহীন
কেবল স্পর্শ-পদগুলো ভিন্ন = কেবল উল্লেখ করা পদগুলো ভিন্ন
স্পর্শ-পদ আসব-গুচ্ছের স্পর্শ-পদের = পদের উল্লেখ আসব-গুচ্ছের পদের উল্লেখের
স্পর্শ-পদ সংযোজন-গুচ্ছের স্পর্শ-পদের = পদের উল্লেখ সংযোজন-গুচ্ছের পদের উল্লেখের
দিব্যে…পে… = দিব্যচক্ষু দ্বারা…পে…
পূর্বজাত-প্রত্যয় পশ্চাৎজাত-প্রত্যয়ও নেই = পূর্বজাত-প্রত্যয় ও পশ্চাৎজাত-প্রত্যয়ও নেই
তিনটি, সমাবেশে, প্রবল-আশ্রয়েও = তিনটি, সমাবেশের প্রবল-আশ্রয়েও
প্রত্যবেক্ষণ করে, বিজ্ঞান-অনন্ত-আয়তন…পে… আকিঞ্চন = প্রত্যবেক্ষণ করে, বিজ্ঞান-অনন্ত-আয়তনকে…পে… আকিঞ্চন
সুখসহগতের … শ্রদ্ধার = সুখসহগত … শ্রদ্ধার
ঋদ্ধিবিধি-জ্ঞানের ও চিত্ত-পর্যায়-জ্ঞানের, পূর্বনিবাস = ঋদ্ধিবিধি-জ্ঞানের, চিত্ত-পর্যায়-জ্ঞানের, পূর্বনিবাস
শেষে নিজের জিনিসের = পরের অংশে নিজের জিনিসের
শেষে “নিজের জিনিসের = পরের অংশে “নিজের জিনিসের
'''.strip('\n').split('\n')
bn7.POST+=[(N(l.split(' = ')[0]),N(l.split(' = ')[1])) for l in POST3]
POST4='''
(যেমন নির্ভরতা পর্বের সদৃশ = (নির্ভরতা পর্বের সদৃশ
(যেমন চিত্ত-সংশ্লিষ্ট-সমুত্থান-দ্বিকের সদৃশ = (চিত্ত-সংশ্লিষ্ট-সমুত্থান-দ্বিকের সদৃশ
(যেমন সপ্রীতিকে না-হেতু-প্রত্যয়ের সদৃশ = (সপ্রীতিকে না-হেতু-প্রত্যয়ের সদৃশ
যেমন ক্ষুদ্র অন্তর দ্বিকে লৌকিক-দ্বিকের সদৃশ = ক্ষুদ্র অন্তর দ্বিকের লৌকিক-দ্বিকের সদৃশ
(যেমন চিত্ত-সম্প্রযুক্ত-দ্বিক অব্যাকৃতের সদৃশ = (চিত্ত-সম্প্রযুক্ত-দ্বিক-অব্যাকৃতের সদৃশ
যেমন মহা অন্তর দ্বিকে চৈতসিক-দ্বিক-কুশলের = মহা অন্তর দ্বিকের চৈতসিক-দ্বিক-কুশলের
যেমন কামাবচর-দ্বিক-অব্যাকৃতের সদৃশ = কামাবচর-দ্বিক-অব্যাকৃতের সদৃশ
মূলক একটি, না-দর্শনে দুটি = মূলক একটি, “দর্শন নয়” পদে দুটি
পর্বের সদৃশভাবে এভাবে বিস্তার = পর্বের সদৃশ, এভাবে বিস্তার
এক কুশল-অকুশল স্কন্ধের = এক কুশল বা অকুশল স্কন্ধের
বিপাক-অব্যাকৃত ক্রিয়া-অব্যাকৃত…পে… = বিপাক-অব্যাকৃত বা ক্রিয়া-অব্যাকৃত…পে…
“অরূপী নয়” পদে একটি = “অরূপাবচর নয়” পদে একটি
(সংক্ষিপ্ত সপ্রত্যয়ের = (সংক্ষিপ্ত, সপ্রত্যয়ের
ইন্দ্রিয়ে ধ্যানে ছয়টি = ইন্দ্রিয়ে ও ধ্যানে ছয়টি
কেবল তিনটি প্রত্যয় অনুসারে = কেবল তিনটি, প্রত্যয় অনুসারে
কেবল একটি প্রত্যয় অনুসারে = কেবল একটি, প্রত্যয় অনুসারে
পর্বেও একটি সপ্রত্যয়-কুশলের = পর্বেও একটি, সপ্রত্যয়-কুশলের
(যেমন সহজাত পর্বও… সম্প্রযুক্ত পর্বও এভাবে বিস্তার = (সহজাত পর্বও… সম্প্রযুক্ত পর্বও এভাবে বিস্তার
উৎপন্ন হয় – সন্দেহ-নীবরণ ও ঔদ্ধত্য-নীবরণের উপর = উৎপন্ন হয় – সন্দেহ-নীবরণ বা ঔদ্ধত্য-নীবরণের উপর
উৎপন্ন হয়, নয় প্রশ্ন = উৎপন্ন হয়, নয়টি প্রশ্ন
স্পর্শ-পদ সংযোজন-গুচ্ছে স্পর্শ-পদের = পদের উল্লেখ সংযোজন-গুচ্ছে পদের উল্লেখের
না-অনন্তর [পাঠভেদ (ka.): naanantarepi] না-সমনন্তরেও = না-অনন্তরেও [পাঠভেদ (ka.): naanantarepi], না-সমনন্তরেও
গৃহীত-উপাদানীয় নয় এমন কুশল নয় এমন [ = গৃহীত-উপাদানীয় নয় এবং কুশল নয় এমন [
শৈক্ষ্যও নয় অশৈক্ষ্যও নয় এমন [পাঠভেদ (syā. ka.): nevasekhānāsekho (sī.), nevasekkhānāsekkho] হেতু-প্রত্যয়ে ধর্ম = হেতু-প্রত্যয়ে শৈক্ষ্যও নয় অশৈক্ষ্যও নয় এমন [পাঠভেদ (syā. ka.): nevasekhānāsekho (sī.), nevasekkhānāsekkho] ধর্ম
কুশল-ত্রিক ও সনিদর্শন-ত্রিক সমাপ্ত = কুশল-ত্রিক-সনিদর্শন-ত্রিক সমাপ্ত
দ্বন্দ্বহীন ধর্ম…পে… হেতু-প্রত্যয়ে। = দ্বন্দ্বহীন ধর্মের…পে… হেতু-প্রত্যয়ে।
(চিত্তসমুত্থানমূলক চিত্তসমুত্থান নয় এমন কবলীকৃত আহার করতে হবে। = (চিত্তসমুত্থানমূলকে চিত্তসমুত্থান নয় এমন ধর্মের কবলীকৃত আহার করতে হবে।
চিত্তসমুত্থান নয় এমন চিত্তসমুত্থানের কবলীকৃত আহার সমাবেশে মাঝে = চিত্তসমুত্থান নয় এমন ধর্ম চিত্তসমুত্থান ধর্মের, কবলীকৃত আহার, সমাবেশের মাঝে
'''.strip('\n').split('\n')
bn7.POST+=[(N(l.split(' = ')[0]),N(l.split(' = ')[1])) for l in POST4]
POST5='''
হেতুতে তেরোটি। নয় অচৈতসিক। = হেতুতে তেরোটি। অচৈতসিক নয়টি।
গণনা দিয়ে তিন প্রশ্ন = গণনা দিয়ে তিনটি প্রশ্ন
অকুশলমূলকে দুটি, দ্বিকমূলে = অকুশলমূলে দুটি, দ্বিকমূলে
চিত্তসমুত্থান-রূপ দিয়ে = চিত্তসমুত্থান রূপ দিয়ে
এবং আসব-সম্প্রযুক্তও এবং হেতু নয় এমন = এবং আসব-সম্প্রযুক্তও কিন্তু হেতু নয় এমন
'''.strip('\n').split('\n')
bn7.POST+=[(N(l.split(' = ')[0]),N(l.split(' = ')[1])) for l in POST5]
