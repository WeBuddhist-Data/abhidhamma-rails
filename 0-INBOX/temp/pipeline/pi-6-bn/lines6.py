"""Lines of pi-6 that occur once or twice and have their own wording (key: Pāli without label and ID, first letter in lower case)."""
import bn6,re
N=bn6.N
bn6.LINES.update({
 'mūlaṃ hetu nidānañca, sambhavo pabhavena ca;':'মূল, হেতু ও নিদান, সম্ভব ও প্রভব;',
 'samuṭṭhānāhārārammaṇā, paccayo samudayena cāti.':'সমুত্থান, আহার, আলম্বন, প্রত্যয় ও সমুদয়।',
 'samuṭṭhānāhārārammaṇā\ue001, paccayo samudayena cāti.':'সমুত্থান, আহার, আলম্বন\ue001, প্রত্যয় ও সমুদয়।',
 'ye keci kusalā dhammā, sabbe te kusalahetū…pe… kusalanidānā…pe… kusalasambhavā…pe… kusalappabhavā…pe… kusalasamuṭṭhānā…pe… kusalāhārā…pe… kusalārammaṇā…pe… kusalapaccayā…pe… kusalasamudayā…pe….':
  'যেসব ধর্ম কুশল, সেসবের সবই কি কুশল-হেতু…পে… কুশল-নিদান…পে… কুশল-সম্ভব…পে… কুশল-প্রভব…পে… কুশল-সমুত্থান…পে… কুশল-আহার…পে… কুশল-আলম্বন…পে… কুশল-প্রত্যয়…পে… কুশল-সমুদয়…পে…?',
 'ye keci kusalā dhammā, sabbe te kusalahetūti…?':'যেসব ধর্ম কুশল, সেসবের সবই কি কুশল-হেতু…?',
 'tayo eva kusalahetū, avasesā kusalā dhammā na kusalahetū…pe… kusalanidānā… kusalasambhavā… kusalappabhavā… kusalasamuṭṭhānā… kusalāhārā… kusalārammaṇā… kusalapaccayā… kusalasamudayā….':
  'কুশল-হেতু মাত্র তিনটি, অবশিষ্ট কুশল ধর্ম কুশল-হেতু নয়…পে… কুশল-নিদান… কুশল-সম্ভব… কুশল-প্রভব… কুশল-সমুত্থান… কুশল-আহার… কুশল-আলম্বন… কুশল-প্রত্যয়… কুশল-সমুদয়…।',
 'ye keci akusalā dhammā… ye keci abyākatā dhammā… ye keci nāmā dhammā, sabbe te nāmahetū ti… nāmanidānā… nāmasambhavā… nāmappabhavā… nāmasamuṭṭhānā… nāmāhārā… nāmārammaṇā… nāmapaccayā… nāmasamudayā….':
  'যেসব ধর্ম অকুশল… যেসব ধর্ম অব্যাকৃত… যেসব ধর্ম নাম, সেসবের সবই কি নাম-হেতু… নাম-নিদান… নাম-সম্ভব… নাম-প্রভব… নাম-সমুত্থান… নাম-আহার… নাম-আলম্বন… নাম-প্রত্যয়… নাম-সমুদয়…?',
 'tayo saṅkhārā – kāyasaṅkhāro, vacīsaṅkhāro, cittasaṅkhāroti. Assāsapassāsā kāyasaṅkhāro, vitakkavicārā vacīsaṅkhāro, saññā ca vedanā ca cittasaṅkhāro. Ṭhapetvā vitakkavicāre sabbepi cittasampayuttakā dhammā cittasaṅkhāro.':
  'তিন সংস্কার – কায়সংস্কার, বাক্-সংস্কার, চিত্ত-সংস্কার। শ্বাস-প্রশ্বাস কায়সংস্কার, বিতর্ক ও বিচার বাক্-সংস্কার, সংজ্ঞা ও বেদনা চিত্ত-সংস্কার। বিতর্ক ও বিচার বাদে চিত্ত-সম্প্রযুক্ত সব ধর্মই চিত্ত-সংস্কার।',
 '(vitthāretabbaṃ)':'(বিস্তার করতে হবে)',
 '(cakkaṃ bandhitabbaṃ)':'(চক্র গাঁথতে হবে)',
 '(etena upāyena yāva saraṇaaraṇā uddharitabbā.)':'(এই উপায়ে দ্বন্দ্বযুক্ত-দ্বন্দ্বহীন পর্যন্ত তুলে ধরতে হবে।)',
 'atītaṃ cittaṃ.':'অতীত চিত্ত।',
 'uppādakkhaṇe anāgataṃ cittaṃ.':'উৎপত্তিক্ষণের ও অনাগত চিত্ত।',
 'bhaṅgakkhaṇe cittaṃ bhaṅgakkhaṇaṃ avītikkantaṃ no ca uppādakkhaṇaṃ avītikkantaṃ, uppādakkhaṇe anāgatañca cittaṃ bhaṅgakkhaṇañca avītikkantaṃ uppādakkhaṇañca avītikkantaṃ.':
  'ভঙ্গক্ষণের চিত্ত ভঙ্গক্ষণ পেরিয়ে যায়নি, কিন্তু উৎপত্তিক্ষণ পেরিয়ে গেছে; উৎপত্তিক্ষণের ও অনাগত চিত্ত ভঙ্গক্ষণও পেরিয়ে যায়নি, উৎপত্তিক্ষণও পেরিয়ে যায়নি।',
 'bhaṅgakkhaṇe cittaṃ uppādakkhaṇaṃ vītakkantaṃ bhaṅgakkhaṇaṃ avītikkantaṃ, atītaṃ cittaṃ uppādakkhaṇañca vītikkantaṃ bhaṅgakkhaṇañca vītikkantaṃ.':
  'ভঙ্গক্ষণের চিত্ত উৎপত্তিক্ষণ পেরিয়ে গেছে, ভঙ্গক্ষণ পেরিয়ে যায়নি; অতীত চিত্ত উৎপত্তিক্ষণও পেরিয়ে গেছে, ভঙ্গক্ষণও পেরিয়ে গেছে।',
})
Q={'sarāgaṃ':'সরাগ','vītarāgaṃ':'বীতরাগ','sadosaṃ':'সদ্বেষ','vītadosaṃ':'বীতদ্বেষ','samohaṃ':'সমোহ','vītamohaṃ':'বীতমোহ','saṃkhittaṃ':'সংক্ষিপ্ত','vikkhittaṃ':'বিক্ষিপ্ত','mahaggataṃ':'মহদ্গত','amahaggataṃ':'অমহদ্গত',
 'sauttaraṃ':'সউত্তর','anuttaraṃ':'অনুত্তর','samāhitaṃ':'সমাহিত','asamāhitaṃ':'অসমাহিত','vimuttaṃ':'বিমুক্ত','avimuttaṃ':'অবিমুক্ত','kusalaṃ':'কুশল','akusalaṃ':'অকুশল','abyākataṃ':'অব্যাকৃত','sukhāya vedanāya sampayuttaṃ':'সুখ বেদনায় সম্প্রযুক্ত'}
for k,v in Q.items():
    if k in bn6.TB and bn6.TB[k][0][1]!=N(v): print('Q differs',k,v,bn6.TB[k])
def f_list(s):
    if not re.fullmatch(r'(yassa [\w ]+ cittaṃ uppajjati ?(…pe… |… ?))+\?',s): return
    return N(re.sub(r'yassa ([\w ]+?) cittaṃ uppajjati ?(…pe…|…)',lambda m:f'যার {Q[m[1]]} চিত্ত উৎপন্ন হয়'+('…পে…' if 'pe' in m[2] else '…'),s))
bn6.FRAMES.insert(0,f_list)
bn6.VARLAB.update({'[viriyindiyaṃ (sī. syā.)]':'বানানভেদ'})
# ------------------------------------------------------------------ whole book: the editor's notes in round brackets (key: lower case, no brackets, no full stop)
PL='ব্যক্তি-ও-স্থান-অংশ'
NT={
 'yassakampi yassayatthakampi sadisaṃ':f'ব্যক্তি-অংশ এবং {PL}ও সদৃশ',
 'yassakampi yassayatthakampi sadisaṃ vitthāretabbaṃ':f'ব্যক্তি-অংশ এবং {PL}ও একইভাবে বিস্তার করতে হবে',
 'yassayatthakampi sadisaṃ vitthāretabbaṃ':f'{PL}ও একইভাবে বিস্তার করতে হবে',
 'yassa yatthakampi sadisaṃ vitthāretabbaṃ':f'{PL}ও একইভাবে বিস্তার করতে হবে',
 'yassa yatthakampi yassakasadisaṃ':f'{PL}ও ব্যক্তি-অংশের সদৃশ',
 'yathā uppādavāre paccuppannātītaṃ vibhattaṃ tathā idha vibhajitabbaṃ':'উৎপত্তি পর্বে বর্তমান ও অতীত যেভাবে ভাগ করা হয়েছে, এখানেও সেভাবে ভাগ করতে হবে',
 'ekekapadamūlakaṃ cakkaṃ bandhitabbaṃ asammohantena':'বিভ্রান্ত না হয়ে একেকটি পদকে মূল ধরে চক্র গাঁথতে হবে',
 'cakkaṃ bandhantena sabbattha āmantāti kātabbaṃ':'চক্র গাঁথার সময় সর্বত্র “হ্যাঁ” করতে হবে',
 'yattha ghānāyatanaṃ uppajjati tattha manāyatanaṃ dhammāyatanañca ekasadisaṃ, nānaṃ natthi, upari pana vārasaṅkhepo\ue001 tīti jānitabbaṃ':
  'যেখানে ঘ্রাণ-আয়তন উৎপন্ন হয়, সেখানে মন-আয়তন ও ধর্ম-আয়তন একই রকম, পার্থক্য নেই; তবে জানতে হবে যে, পরে পর্ব-সংক্ষেপ\ue001 আছে',
 'saṃkhittaṃ yassakasadisaṃ\ue001':'সংক্ষিপ্ত, ব্যক্তি-অংশের সদৃশ\ue001',
 'yatthakaṃ paccuppannepi atītepi anāgatepi paccuppannātītepi paccuppannānāgatepi atītānāgatepi sabbattha sadisaṃ, uppajjati uppajjitthāti nāmaṃ atirekaṃ kātabbaṃ':
  'স্থান-অংশ বর্তমানে, অতীতে, অনাগতে, বর্তমান ও অতীতে, বর্তমান ও অনাগতে এবং অতীত ও অনাগতে, সর্বত্র সদৃশ; শুধু “উৎপন্ন হয়”, “উৎপন্ন হয়েছিল” কথাগুলো অতিরিক্ত যোগ করতে হবে',
 'tassa manāyatanañca dhammāyatanañca sadisaṃ, ime dve sadisāyeva honti':'তার মন-আয়তন ও ধর্ম-আয়তন সদৃশ, এই দুটি সদৃশই হয়',
 'uppādepi nirodhepi uppādanirodhepi yatthakaṃ sabbattha sadisaṃ':'উৎপত্তিতে, নিরোধে এবং উৎপত্তি-নিরোধে, স্থান-অংশ সর্বত্র সদৃশ',
 'uppādavārepi nirodhavārepi uppādanirodhavārepi atītā pucchā anulomampi paccanīkampi\ue001 sadisaṃ':'উৎপত্তি পর্বে, নিরোধ পর্বে এবং উৎপত্তি-নিরোধ পর্বে অতীত প্রশ্ন অনুলোমেও, প্রতিলোমেও\ue001 সদৃশ',
 'yathā uppādavāre yassa yatthake anāgatā pucchā vitthāritā, evaṃ nirodhepi vitthāretabbā':f'উৎপত্তি পর্বে {PL}ে অনাগত প্রশ্ন যেভাবে বিস্তার করা হয়েছে, নিরোধেও সেভাবে বিস্তার করতে হবে',
 'yathā paccuppannātītepi tividhaṃ vitthāritaṃ evaṃ idampi vitthāretabbaṃ':'বর্তমান ও অতীতে যেভাবে তিন প্রকারে বিস্তার করা হয়েছে, এটিও সেভাবে বিস্তার করতে হবে',
 'yatthakaṃ noti na kātabbaṃ, yatthakaṃ itaresaṃ yatthakānaṃ sadisaṃ kātabbaṃ, yatthakaṃ tīsupi vāresu sadisaṃ':'স্থান-অংশে “না” করা চলবে না, স্থান-অংশ অন্য স্থান-অংশগুলোর সদৃশ করতে হবে, স্থান-অংশ তিন পর্বেই সদৃশ',
 'atītā pucchā uppādepi nirodhepi uppādanirodhepi anulomampi paccanīkampi sadisaṃ':'অতীত প্রশ্ন উৎপত্তিতে, নিরোধে এবং উৎপত্তি-নিরোধে, অনুলোমেও, প্রতিলোমেও সদৃশ',
 'yathā uppādavāre paccuppannātītā pucchā vibhattā evaṃ uppādanirodhepi paccuppannātītā pucchā anulomampi paccanīkampi vibhajitabbā\ue001':'উৎপত্তি পর্বে বর্তমান ও অতীত প্রশ্ন যেভাবে ভাগ করা হয়েছে, উৎপত্তি-নিরোধেও বর্তমান ও অতীত প্রশ্ন অনুলোমেও, প্রতিলোমেও সেভাবে ভাগ করতে হবে\ue001',
 'yathā nirodhavāre atītānāgatā\ue001 pucchā yassakampi yatthakampi yassayatthakampi anulomampi paccanīkampi vibhattaṃ, evaṃ uppādanirodhepi atītānāgatā pucchā vibhajitabbā':
  f'নিরোধ পর্বে অতীত ও অনাগত\ue001 প্রশ্ন ব্যক্তি-অংশে, স্থান-অংশে এবং {PL}ে, অনুলোমেও, প্রতিলোমেও যেভাবে ভাগ করা হয়েছে, উৎপত্তি-নিরোধেও অতীত ও অনাগত প্রশ্ন সেভাবে ভাগ করতে হবে',
 'yathā nirodhavāre atītānāgatā\ue001 pucchā anulomampi paccanīkampi vibhattā evaṃ uppādanirodhavārepi asammohantena vibhajitabbaṃ':'নিরোধ পর্বে অতীত ও অনাগত\ue001 প্রশ্ন অনুলোমেও, প্রতিলোমেও যেভাবে ভাগ করা হয়েছে, উৎপত্তি-নিরোধ পর্বেও বিভ্রান্ত না হয়ে সেভাবে ভাগ করতে হবে',
 'yathā nirodhavāre atītānāgatā pucchā anulomampi paccanīkampi evaṃ uppādanirodhavārepi atītānāgatā pucchā anulomampi paccanīkampi vibhajitabbaṃ asammohantena nirodhavārena sadisaṃ, natthi nānākaraṇaṃ':
  'নিরোধ পর্বে অতীত ও অনাগত প্রশ্ন অনুলোমেও, প্রতিলোমেও যেমন, উৎপত্তি-নিরোধ পর্বেও অতীত ও অনাগত প্রশ্ন অনুলোমেও, প্রতিলোমেও বিভ্রান্ত না হয়ে নিরোধ পর্বের সদৃশ করে ভাগ করতে হবে, পার্থক্য নেই',
 'yathā āyatanayamake cakkaṃ bandhitaṃ evamidha cakkaṃ bandhitabbaṃ':'আয়তন-যমকে যেভাবে চক্র গাঁথা হয়েছে, এখানেও সেভাবে চক্র গাঁথতে হবে',
 'jivhāpi ghānadhātusadisā':'জিহ্বাও ঘ্রাণধাতুর সদৃশ','saddo ghānasadiso':'শব্দ ঘ্রাণের সদৃশ','phoṭṭhabbo ghānasadiso':'স্পর্শযোগ্য ঘ্রাণের সদৃশ',
 'yathā āyatanayamake paṇṇatti evaṃ dhātuyamakepi paṇṇatti. cakkaṃ bandhitabbaṃ':'আয়তন-যমকে প্রজ্ঞপ্তি যেমন, ধাতু-যমকেও প্রজ্ঞপ্তি তেমন। চক্র গাঁথতে হবে',
 'cakkaṃ bandhitabbaṃ, sabbe āmantā ubhatopi sesepi':'চক্র গাঁথতে হবে, উভয় দিকে এবং বাকিগুলোতেও সব উত্তর “হ্যাঁ”',
 'yathā āyatanayamakassa paṇṇatti evaṃ dhātuyamakassa paṇṇatti vitthāretabbā':'আয়তন-যমকের প্রজ্ঞপ্তি যেভাবে, ধাতু-যমকের প্রজ্ঞপ্তিও সেভাবে বিস্তার করতে হবে',
 'yathā āyatanayamakaṃ vibhattaṃ evaṃ dhātuyamakampi vibhajitabbaṃ, sadisaṃ kātabbaṃ':'আয়তন-যমক যেভাবে ভাগ করা হয়েছে, ধাতু-যমকও সেভাবে ভাগ করতে হবে, সদৃশ করতে হবে',
 'dhātuyamakaṃ paripuṇṇaṃ peyyālena':'সংক্ষেপিত পুনরাবৃত্তিসহ ধাতু-যমক পরিপূর্ণ',
 'saṃkhittaṃ':'সংক্ষিপ্ত','sadisaṃ':'সদৃশ',
 'yatthakampi sabbattha sadisaṃ. tantinānākaraṇaṃ heṭṭhā yatthakasadisaṃ':'স্থান-অংশও সর্বত্র সদৃশ। পাঠের পার্থক্য আগের স্থান-অংশের সদৃশ',
 'yatthakā sadisā sabbe':'স্থান-অংশ সবই সদৃশ',
 'yatthakampi yassayatthakasadisaṃ kātabbaṃ':f'স্থান-অংশও {PL}ের সদৃশ করতে হবে',
 'yatthakaṃ uppādepi nirodhepi uppādanirodhepi sadisaṃ, natthi nānākaraṇaṃ':'স্থান-অংশ উৎপত্তিতে, নিরোধে এবং উৎপত্তি-নিরোধে সদৃশ, পার্থক্য নেই',
 'yassakampi\ue001 yassayatthakampi sadisaṃ, yassayatthakepi nirodhasamāpannānanti cetaṃ na kātabbaṃ':f'ব্যক্তি-অংশ\ue001 এবং {PL}ও সদৃশ, তবে {PL}ে “নিরোধ-সমাপন্নদের” কথাটি যোগ করা চলবে না',
 'yathā uppādavāre atītā pucchā anulomampi paccanīkampi vibhattā evaṃ nirodhepi vibhajitabbā, natthi nānākaraṇaṃ':'উৎপত্তি পর্বে অতীত প্রশ্ন অনুলোমেও, প্রতিলোমেও যেভাবে ভাগ করা হয়েছে, নিরোধেও সেভাবে ভাগ করতে হবে, পার্থক্য নেই',
 'yatthakaṃ uppādavārepi nirodhavārepi uppādanirodhavārepi sadisaṃ natthi nānākaraṇaṃ':'স্থান-অংশ উৎপত্তি পর্বে, নিরোধ পর্বে এবং উৎপত্তি-নিরোধ পর্বে সদৃশ, পার্থক্য নেই',
 'yassakampi yassayatthakampi sadisaṃ, yassayatthakepi nirodhasamāpannānanti na kātabbaṃ':f'ব্যক্তি-অংশ এবং {PL}ও সদৃশ, তবে {PL}ে “নিরোধ-সমাপন্নদের” যোগ করা চলবে না',
 'atītā pucchā yathā uppādavāre vibhattā evaṃ uppādanirodhavārepi anulomampi paccanīkampi vibhajitabbaṃ':'অতীত প্রশ্ন উৎপত্তি পর্বে যেভাবে ভাগ করা হয়েছে, উৎপত্তি-নিরোধ পর্বেও অনুলোমেও, প্রতিলোমেও সেভাবে ভাগ করতে হবে',
 'yassakampi yassayatthakampi sadisaṃ, samudayasaccaṃ maggasaccaṃ nānākaraṇaṃ, aggamaggassa bhaṅgakkhaṇe, arahantānaṃ asaññasattānaṃ tesaṃ tattha maggasaccañca na nirujjhissati samudayasaccañca nuppajjissati':
  f'ব্যক্তি-অংশ এবং {PL}ও সদৃশ; সমুদয়সত্যে ও মার্গসত্যে পার্থক্য আছে: সর্বোচ্চ মার্গের ভঙ্গক্ষণে যারা আছে, তাদের এবং অর্হৎদের ও অসংজ্ঞসত্ত্বদের সেখানে মার্গসত্যও নিরুদ্ধ হবে না, সমুদয়সত্যও উৎপন্ন হবে না',
 'paccuppannaatītā\ue001 pucchā uppādavārepi uppādanirodhavārepi yassakampi yatthakampi yassayatthakampi anulomampi paccanīkampi sadisaṃ, asammohantena vibhajitabbā':
  f'বর্তমান ও অতীত\ue001 প্রশ্ন উৎপত্তি পর্বে এবং উৎপত্তি-নিরোধ পর্বে, ব্যক্তি-অংশে, স্থান-অংশে এবং {PL}ে, অনুলোমেও, প্রতিলোমেও সদৃশ, বিভ্রান্ত না হয়ে ভাগ করতে হবে',
 'yassakampi yassayatthakampi sadisaṃ vitthāretabbaṃ, yassayatthake nirodhasamāpannānanti na labbhati':f'ব্যক্তি-অংশ এবং {PL}ও একইভাবে বিস্তার করতে হবে, {PL}ে “নিরোধ-সমাপন্নদের” পাওয়া যায় না',
 'yassakampi yassayatthakampi sadisaṃ vitthāretabbaṃ, yassayatthake nirodhasamāpannānanti na kātabbaṃ':f'ব্যক্তি-অংশ এবং {PL}ও একইভাবে বিস্তার করতে হবে, {PL}ে “নিরোধ-সমাপন্নদের” যোগ করা চলবে না',
 'yassakampi yassayatthakampi sadisaṃ, yassayatthake nirodhasamāpannānanti na labbhati':f'ব্যক্তি-অংশ এবং {PL}ও সদৃশ, {PL}ে “নিরোধ-সমাপন্নদের” পাওয়া যায় না',
 'yatthakampi sabbattha ekasadisaṃ':'স্থান-অংশও সর্বত্র একই রকম',
 'yathā uppādavāre atītā pucchā yassakampi yassayatthakampi anulomampi paccanīkampi vibhattaṃ evaṃ nirodhavārepi vibhajitabbaṃ, natthi nānākaraṇaṃ':
  f'উৎপত্তি পর্বে অতীত প্রশ্ন ব্যক্তি-অংশে এবং {PL}ে, অনুলোমেও, প্রতিলোমেও যেভাবে ভাগ করা হয়েছে, নিরোধ পর্বেও সেভাবে ভাগ করতে হবে, পার্থক্য নেই',
 'itaresaṃ yatthakānaṃ sadisaṃ':'অন্য স্থান-অংশগুলোর সদৃশ',
 'atītā pucchā uppādavārepi nirodhavārepi uppādanirodhavārepi sadisaṃ vitthāretabbā':'অতীত প্রশ্ন উৎপত্তি পর্বে, নিরোধ পর্বে এবং উৎপত্তি-নিরোধ পর্বে একইভাবে বিস্তার করতে হবে',
 'yathā uppādavāre paccuppannātītā pucchā anulomampi paccanīkampi vibhattā evaṃ uppādavāranirodhavārepi paccuppannātītā pucchā anulomampi paccanīkampi vibhajitabbā':
  'উৎপত্তি পর্বে বর্তমান ও অতীত প্রশ্ন অনুলোমেও, প্রতিলোমেও যেভাবে ভাগ করা হয়েছে, উৎপত্তি পর্ব ও নিরোধ পর্বেও বর্তমান ও অতীত প্রশ্ন অনুলোমেও, প্রতিলোমেও সেভাবে ভাগ করতে হবে',
 'yathā khandhayamake pariññāvāraṃ vibhattaṃ evaṃ saṅkhārayamakepi pariññāvāraṃ vibhajitabbaṃ':'স্কন্ধ-যমকে পরিজ্ঞা পর্ব যেভাবে ভাগ করা হয়েছে, সংস্কার-যমকেও পরিজ্ঞা পর্ব সেভাবে ভাগ করতে হবে',
 'yassa cittake sakabhāvena niddiṭṭhe, yaṃ cittake ca yassa yaṃ cittake ca ekattena niddiṭṭhe':'“যার চিত্ত” অংশ নিজস্ব রূপে নির্দেশিত, “যে চিত্ত” অংশ ও “যার যে চিত্ত” অংশ একরূপে নির্দেশিত',
 'mūlayamakaṃ cittayamakaṃ dhammayamakanti tīṇi yamakāni yāva saraṇaaraṇā gacchanti':'মূল-যমক, চিত্ত-যমক ও ধর্ম-যমক, এই তিন যমক দ্বন্দ্বযুক্ত-দ্বন্দ্বহীন পর্যন্ত যায়',
}
bn6.NOTES.update(NT)
bn6.LINES.update({
 'yassa cakkhāyatanaṃ uppajjissati (tassa manāyatanañca dhammāyatanañca sadisaṃ, ime dve sadisāyeva honti).':'যার চক্ষু-আয়তন উৎপন্ন হবে (তার মন-আয়তন ও ধর্ম-আয়তন সদৃশ, এই দুটি সদৃশই হয়)।',
 'yassa yattha cakkhāyatanaṃ nirujjhati tassa tattha sotāyatanaṃ nirujjhatīti…pe… ghānāyatanaṃ… rūpāyatanaṃ… manāyatanaṃ… dhammāyatanaṃ nirujjhatīti?':'যার যেখানে চক্ষু-আয়তন নিরুদ্ধ হয়, তার কি সেখানে শ্রোত্র-আয়তন নিরুদ্ধ হয়…পে… ঘ্রাণ-আয়তন… রূপ-আয়তন… মন-আয়তন… ধর্ম-আয়তন নিরুদ্ধ হয়?',
 'mūlavārauddeso.':'মূল-পর্বের উদ্দেশ।','mūlavāraniddeso.':'মূল-পর্বের নির্দেশ।',
 'mūlāni yāni ekato uppajjanti akusalamūlāni ekamūlakāni ceva aññamaññamūlakāni ca.':'যেসব অকুশলমূল একসঙ্গে উৎপন্ন হয়, সেসব সমমূলকও, পরস্পরমূলকও।',
 'avasesā akusalamūlasahajātā dhammā akusalamūlena ekamūlakā na ca aññamaññamūlakā.':'অবশিষ্ট যেসব ধর্ম অকুশলমূলের সহজাত, সেসব অকুশলমূলের সঙ্গে সমমূলক, কিন্তু পরস্পরমূলক নয়।',
 'āmantā.…Pe… ghānaṃ… jivhā… kāyo… rūpaṃ… saddo… gandho… raso… phoṭṭhabbo… mano… dhammo āyatananti?':'হ্যাঁ।…পে… ঘ্রাণ… জিহ্বা… কায়… রূপ… শব্দ… গন্ধ… রস… স্পর্শযোগ্য… মন… ধর্ম কি আয়তন?',
 'na cakkhāyatanaṃ…pe….':'চক্ষু-আয়তন নয়…পে…।','na dhammāyatanaṃ.':'ধর্ম-আয়তন নয়।','na dhammāyatanaṃ…pe….':'ধর্ম-আয়তন নয়…পে…।',
 'na jivhā… (saṃkhittaṃ\ue001, ubhato āmantā).':'জিহ্বা নয়… (সংক্ষিপ্ত\ue001, উভয় দিকে “হ্যাঁ”)।',
 'na sotaviññāṇaṃ…pe… na ghānaviññāṇaṃ… na jivhāviññāṇaṃ… na kāyaviññāṇaṃ….':'শ্রোত্র-বিজ্ঞান নয়…পে… ঘ্রাণ-বিজ্ঞান নয়… জিহ্বা-বিজ্ঞান নয়… কায়-বিজ্ঞান নয়…।',
 'paccanīkaṃ':'প্রতিলোম','niddeso':'নির্দেশ','paccanīkapuggalokāsā':'প্রতিলোম ব্যক্তি ও স্থান','anulomapuggalokāsā':'অনুলোম ব্যক্তি ও স্থান','abhidhammapiṭake':'অভিধর্ম পিটকে',
 '4 (ṅa) paccanīkaokāso':'৪ (ঙ) প্রতিলোম স্থান','4 (Ṅa) paccanīkaokāso':'৪ (ঙ) প্রতিলোম স্থান','9':'৯','(14) Atikkantakālavāro':'(১৪) অতিক্রান্ত-কাল পর্ব',
 'bhaṅgakkhaṇe cittaṃ uppādakkhaṇaṃ vītikkantaṃ bhaṅgakkhaṇaṃ avītikkantaṃ, atītaṃ cittaṃ uppādakkhaṇañca vītikkantaṃ bhaṅgakkhaṇañca vītikkantaṃ.':bn6.LINES['bhaṅgakkhaṇe cittaṃ uppādakkhaṇaṃ vītakkantaṃ bhaṅgakkhaṇaṃ avītikkantaṃ, atītaṃ cittaṃ uppādakkhaṇañca vītikkantaṃ bhaṅgakkhaṇañca vītikkantaṃ.'],
 'yassa sarāgaṃ cittaṃ uppajjati na nirujjhati tassa sarāgaṃ cittaṃ nirujjhissati na uppajjissatīti?':'যার সরাগ চিত্ত উৎপন্ন হয় কিন্তু নিরুদ্ধ হয় না, তার কি সরাগ চিত্ত নিরুদ্ধ হবে কিন্তু উৎপন্ন হবে না?',
 'yassa kusalaṃ cittaṃ uppajjati na nirujjhati tassa kusalaṃ cittaṃ nirujjhissati na uppajjissatīti?':'যার কুশল চিত্ত উৎপন্ন হয় কিন্তু নিরুদ্ধ হয় না, তার কি কুশল চিত্ত নিরুদ্ধ হবে কিন্তু উৎপন্ন হবে না?',
 'sarāgapacchimacittassa uppādakkhaṇe tesaṃ sarāgaṃ cittaṃ uppajjati na nirujjhati, nirujjhissati na uppajjissati.':'সরাগ অন্তিম চিত্তের উৎপত্তিক্ষণে যারা আছে, তাদের সরাগ চিত্ত উৎপন্ন হয় কিন্তু নিরুদ্ধ হয় না, আর নিরুদ্ধ হবে কিন্তু উৎপন্ন হবে না।',
 'pacchimakusalacittassa uppādakkhaṇe tesaṃ kusalaṃ cittaṃ uppajjati na nirujjhati, nirujjhissati na uppajjissati.':'অন্তিম কুশল চিত্তের উৎপত্তিক্ষণে যারা আছে, তাদের কুশল চিত্ত উৎপন্ন হয় কিন্তু নিরুদ্ধ হয় না, আর নিরুদ্ধ হবে কিন্তু উৎপন্ন হবে না।',
 'itaresaṃ sarāgacittassa uppādakkhaṇe tesaṃ…pe….':'সরাগ চিত্তের উৎপত্তিক্ষণে অন্য যারা আছে, তাদের…পে…।',
 'itaresaṃ kusalacittassa uppādakkhaṇe tesaṃ…pe….':'কুশল চিত্তের উৎপত্তিক্ষণে অন্য যারা আছে, তাদের…পে…।',
})
bn6.LINES.update({
 'yassa yattha cakkhāyatanaṃ na nirujjhati tassa tattha sotāyatanaṃ na nirujjhatīti…pe… (yassa yatthakampi yassakasadisaṃ).':'যার যেখানে চক্ষু-আয়তন নিরুদ্ধ হয় না, তার কি সেখানে শ্রোত্র-আয়তন নিরুদ্ধ হয় না…পে… ('+NT['yassa yatthakampi yassakasadisaṃ']+')।',
 'dutiyajjhāne tatiyajjhāne tattha…pe… (itaresaṃ yatthakānaṃ sadisaṃ).':'দ্বিতীয় ধ্যানে ও তৃতীয় ধ্যানে…পে… ('+NT['itaresaṃ yatthakānaṃ sadisaṃ']+')।',
})
bn6.LINES.update({
 'yassa akusalaṃ cittaṃ uppajjati na nirujjhati…pe…. Yassa abyākataṃ cittaṃ uppajjati na nirujjhati…pe….':'যার অকুশল চিত্ত উৎপন্ন হয় কিন্তু নিরুদ্ধ হয় না…পে…। যার অব্যাকৃত চিত্ত উৎপন্ন হয় কিন্তু নিরুদ্ধ হয় না…পে…।',
})
