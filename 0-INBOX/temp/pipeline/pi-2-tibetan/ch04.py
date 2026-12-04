"""Chapter 4, Saccavibhanga."""
from lex import SYN, table, reader

HEADS = {"2-4-1-1-0": "སྡུག་བསྔལ་གྱི་བདེན་པ།", "2-4-1-2-0": "ཀུན་འབྱུང་གི་བདེན་པ།",
         "2-4-1-3-0": "འགོག་པའི་བདེན་པ།", "2-4-1-4-0": "ལམ་གྱི་བདེན་པ།"}
X = table("""
cattāri ariyasaccāni|འཕགས་པའི་བདེན་པ་བཞི་ནི
cattāri saccāni|བདེན་པ་བཞི་ནི
dukkhaṃ ariyasaccaṃ|སྡུག་བསྔལ་འཕགས་པའི་བདེན་པ
dukkhasamudayaṃ ariyasaccaṃ|སྡུག་བསྔལ་ཀུན་འབྱུང་འཕགས་པའི་བདེན་པ
dukkhanirodhaṃ ariyasaccaṃ|སྡུག་བསྔལ་འགོག་པ་འཕགས་པའི་བདེན་པ
dukkhanirodhagāminī paṭipadā ariyasaccaṃ|སྡུག་བསྔལ་འགོག་པར་འགྲོ་བའི་ལམ་འཕགས་པའི་བདེན་པ
tattha katamaṃ dukkhaṃ ariyasaccaṃ|དེ་ལ་སྡུག་བསྔལ་འཕགས་པའི་བདེན་པ་གང་ཞེ་ན
tattha katamaṃ dukkhasamudayaṃ ariyasaccaṃ|དེ་ལ་སྡུག་བསྔལ་ཀུན་འབྱུང་འཕགས་པའི་བདེན་པ་གང་ཞེ་ན
tattha katamaṃ dukkhanirodhaṃ ariyasaccaṃ|དེ་ལ་སྡུག་བསྔལ་འགོག་པ་འཕགས་པའི་བདེན་པ་གང་ཞེ་ན
tattha katamaṃ dukkhanirodhagāminī paṭipadā ariyasaccaṃ|དེ་ལ་སྡུག་བསྔལ་འགོག་པར་འགྲོ་བའི་ལམ་འཕགས་པའི་བདེན་པ་གང་ཞེ་ན
jātipi dukkhā|སྐྱེ་བ་ཡང་སྡུག་བསྔལ་བ
jarāpi dukkhā|རྒ་བ་ཡང་སྡུག་བསྔལ་བ
maraṇampi dukkhaṃ|འཆི་བ་ཡང་སྡུག་བསྔལ་བ
sokaparidevadukkhadomanassupāyāsāpi dukkhā|མྱ་ངན་དང་སྨྲེ་སྔགས་འདོན་པ་དང་སྡུག་བསྔལ་དང་ཡིད་མི་བདེ་བ་དང་འཁྲུགས་པ་རྣམས་ཀྱང་སྡུག་བསྔལ་བ
appiyehi sampayogo dukkho|མི་སྡུག་པ་དང་ཕྲད་པ་སྡུག་བསྔལ་བ
piyehi vippayogo dukkho|སྡུག་པ་དང་བྲལ་བ་སྡུག་བསྔལ་བ
yaṃ picchaṃ na labhati tampi dukkhaṃ|འདོད་ཅིང་བཙལ་བས་མི་རྙེད་པ་དེ་ཡང་སྡུག་བསྔལ་བ
saṃkhittena pañcupādānakkhandhā dukkhā|མདོར་བསྡུ་ན་ཉེ་བར་ལེན་པའི་ཕུང་པོ་ལྔ་སྡུག་བསྔལ་བའོ
tattha katamā jāti|དེ་ལ་སྐྱེ་བ་གང་ཞེ་ན
yā tesaṃ tesaṃ sattānaṃ tamhi tamhi sattanikāye jāti sañjāti okkanti|སེམས་ཅན་དེ་དང་དེ་དག་གི་སེམས་ཅན་གྱི་རིས་དེ་དང་དེར་སྐྱེ་བ། ཡང་དག་པར་སྐྱེ་བ། འཇུག་པ
abhinibbatti khandhānaṃ pātubhāvo āyatanānaṃ paṭilābho|མངོན་པར་འགྲུབ་པ། ཕུང་པོ་རྣམས་འབྱུང་བ། སྐྱེ་མཆེད་རྣམས་ཐོབ་པ
jāti|སྐྱེ་བ
tattha katamā jarā|དེ་ལ་རྒ་བ་གང་ཞེ་ན
yā tesaṃ tesaṃ sattānaṃ tamhi tamhi sattanikāye jarā jīraṇatā|སེམས་ཅན་དེ་དང་དེ་དག་གི་སེམས་ཅན་གྱི་རིས་དེ་དང་དེར་རྒ་བ། རྒུད་པ་ཉིད
jarā|རྒ་བ
tattha katamaṃ maraṇaṃ|དེ་ལ་འཆི་བ་གང་ཞེ་ན
yā tesaṃ tesaṃ sattānaṃ tamhā tamhā sattanikāyā cuti cavanatā bhedo antaradhānaṃ maccu|སེམས་ཅན་དེ་དང་དེ་དག་སེམས་ཅན་གྱི་རིས་དེ་དང་དེ་ནས་འཆི་འཕོ་བ། འཕོ་བ་ཉིད། འཇིག་པ། མི་སྣང་བར་འགྱུར་བ། འཆི་བདག
maraṇaṃ kālakiriyā khandhānaṃ bhedo kaḷevarassa nikkhepo jīvitindriyassupacchedo|འཆི་བ། དུས་བྱེད་པ། ཕུང་པོ་རྣམས་འཇིག་པ། ལུས་དོར་བ། སྲོག་གི་དབང་པོ་ཆད་པ
maraṇaṃ|འཆི་བ
tattha katamo soko|དེ་ལ་མྱ་ངན་གང་ཞེ་ན
tattha katamo paridevo|དེ་ལ་སྨྲེ་སྔགས་འདོན་པ་གང་ཞེ་ན
tattha katamaṃ dukkhaṃ|དེ་ལ་སྡུག་བསྔལ་གང་ཞེ་ན
tattha katamaṃ domanassaṃ|དེ་ལ་ཡིད་མི་བདེ་བ་གང་ཞེ་ན
tattha katamo upāyāso|དེ་ལ་འཁྲུགས་པ་གང་ཞེ་ན
soko|མྱ་ངན
paridevo|སྨྲེ་སྔགས་འདོན་པ
domanassaṃ|ཡིད་མི་བདེ་བ
upāyāso|འཁྲུགས་པ
yaṃ kāyikaṃ asātaṃ kāyikaṃ dukkhaṃ kāyasamphassajaṃ asātaṃ|ལུས་ཀྱི་མི་སིམ་པ། ལུས་ཀྱི་སྡུག་བསྔལ། ལུས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་པ
dukkhaṃ vedayitaṃ kāyasamphassajā asātā dukkhā vedanā|སྡུག་བསྔལ་བའི་མྱོང་བ། ལུས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི་ཚོར་བ་གང་ཡིན་པ
yaṃ cetasikaṃ asātaṃ cetasikaṃ dukkhaṃ cetosamphassajaṃ|སེམས་ཀྱི་མི་སིམ་པ། སེམས་ཀྱི་སྡུག་བསྔལ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི
asātaṃ dukkhaṃ vedayitaṃ cetosamphassajā asātā dukkhā vedanā|མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི་མྱོང་བ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི་ཚོར་བ་གང་ཡིན་པ
tattha katamo appiyehi sampayogo dukkho|དེ་ལ་མི་སྡུག་པ་དང་ཕྲད་པ་སྡུག་བསྔལ་བ་གང་ཞེ་ན
tattha katamo piyehi vippayogo dukkho|དེ་ལ་སྡུག་པ་དང་བྲལ་བ་སྡུག་བསྔལ་བ་གང་ཞེ་ན
idha yassa te honti aniṭṭhā akantā amanāpā rūpā saddā gandhā rasā phoṭṭhabbā|འདི་ན་གང་ལ་མི་འདོད་པ། མི་སྡུག་པ། ཡིད་དུ་མི་འོང་བའི་གཟུགས་དང་སྒྲ་དང་དྲི་དང་རོ་དང་རེག་བྱ་དེ་དག་ཡོད་པའམ
ye vā panassa te honti anatthakāmā ahitakāmā aphāsukakāmā ayogakkhemakāmā|ཡང་ན་དེ་ལ་གནོད་པ་འདོད་པ། མི་ཕན་པ་འདོད་པ། མི་བདེ་བ་འདོད་པ། གྲུབ་པ་དང་བདེ་བ་མི་འདོད་པ་དེ་དག་ཡོད་པ
yā tehi saṅgati samāgamo samodhānaṃ missībhāvo|དེ་དག་དང་འཕྲད་པ། འདུ་བ། འཛོམས་པ། འདྲེས་པ་གང་ཡིན་པ
idha yassa te honti iṭṭhā kantā manāpā rūpā saddā gandhā rasā phoṭṭhabbā|འདི་ན་གང་ལ་འདོད་པ། སྡུག་པ། ཡིད་དུ་འོང་བའི་གཟུགས་དང་སྒྲ་དང་དྲི་དང་རོ་དང་རེག་བྱ་དེ་དག་ཡོད་པའམ
ye vā panassa te honti atthakāmā hitakāmā phāsukakāmā yogakkhemakāmā mātā vā pitā vā bhātā vā bhaginī vā mittā vā amaccā vā ñātī vā sālohitā vā|ཡང་ན་དེ་ལ་དོན་འདོད་པ། ཕན་པ་འདོད་པ། བདེ་བ་འདོད་པ། གྲུབ་པ་དང་བདེ་བ་འདོད་པའི་མའམ། ཕའམ། སྤུན་ནམ། སྲིང་མོའམ། གྲོགས་པོའམ། བློན་པོའམ། གཉེན་ནམ། ཁྲག་གཅིག་པ་དེ་དག་ཡོད་པ
yā tehi asaṅgati asamāgamo asamodhānaṃ amissībhāvo|དེ་དག་དང་མི་འཕྲད་པ། མི་འདུ་བ། མི་འཛོམས་པ། མི་འདྲེས་པ་གང་ཡིན་པ
tattha katamaṃ yampicchaṃ na labhati tampi dukkhaṃ|དེ་ལ་འདོད་ཅིང་བཙལ་བས་མི་རྙེད་པ་དེ་ཡང་སྡུག་བསྔལ་བ་གང་ཞེ་ན
yampicchaṃ na labhati tampi dukkhaṃ|འདོད་ཅིང་བཙལ་བས་མི་རྙེད་པ་དེ་ཡང་སྡུག་བསྔལ་བ
aho vata|ཀྱེ་མ
mayaṃ na jātidhammā assāma|བདག་ཅག་སྐྱེ་བའི་ཆོས་ཅན་དུ་མ་གྱུར་ན་ཅི་མ་རུང་
na ca|དང་མི
vata|ཀྱེ་མ
no jāti āgaccheyyā|བདག་ཅག་ལ་སྐྱེ་བ་མི་འོང་ན་སྙམ་པ
ti! na kho panetaṃ icchāya pattabbaṃ|ཞེས་སོ། འོན་ཀྱང་དེ་ནི་འདོད་པས་ཐོབ་པར་བྱ་བ་མ་ཡིན
nti! na kho panetaṃ icchāya pattabbaṃ|ཞེས་སོ། འོན་ཀྱང་དེ་ནི་འདོད་པས་ཐོབ་པར་བྱ་བ་མ་ཡིན
idampi|འདི་ཡང་
mayaṃ na sokaparidevadukkhadomanassupāyāsadhammā assāma|བདག་ཅག་མྱ་ངན་དང་སྨྲེ་སྔགས་འདོན་པ་དང་སྡུག་བསྔལ་དང་ཡིད་མི་བདེ་བ་དང་འཁྲུགས་པའི་ཆོས་ཅན་དུ་མ་གྱུར་ན་ཅི་མ་རུང་
no sokaparidevadukkhadomanassupāyāsā āgaccheyyu|བདག་ཅག་ལ་མྱ་ངན་དང་སྨྲེ་སྔགས་འདོན་པ་དང་སྡུག་བསྔལ་དང་ཡིད་མི་བདེ་བ་དང་འཁྲུགས་པ་མི་འོང་ན་སྙམ་པ
jātidhammānaṃ sattānaṃ evaṃ icchā uppajjati|སྐྱེ་བའི་ཆོས་ཅན་གྱི་སེམས་ཅན་རྣམས་ལ་འདི་ལྟར་འདོད་པ་སྐྱེ་སྟེ
jātidhammānaṃ sattānaṃ|སྐྱེ་བའི་ཆོས་ཅན་གྱི་སེམས་ཅན་རྣམས
jarādhammānaṃ sattānaṃ|རྒ་བའི་ཆོས་ཅན་གྱི་སེམས་ཅན་རྣམས
byādhidhammānaṃ sattānaṃ|ན་བའི་ཆོས་ཅན་གྱི་སེམས་ཅན་རྣམས
maraṇadhammānaṃ sattānaṃ|འཆི་བའི་ཆོས་ཅན་གྱི་སེམས་ཅན་རྣམས
sokaparidevadukkhadomanassupāyāsadhammānaṃ sattānaṃ evaṃ icchā uppajjati|མྱ་ངན་དང་སྨྲེ་སྔགས་འདོན་པ་དང་སྡུག་བསྔལ་དང་ཡིད་མི་བདེ་བ་དང་འཁྲུགས་པའི་ཆོས་ཅན་གྱི་སེམས་ཅན་རྣམས་ལ་འདི་ལྟར་འདོད་པ་སྐྱེ་སྟེ
tattha katame saṃkhittena pañcupādānakkhandhā dukkhā|དེ་ལ་མདོར་བསྡུ་ན་ཉེ་བར་ལེན་པའི་ཕུང་པོ་ལྔ་སྡུག་བསྔལ་བ་གང་ཞེ་ན
rūpupādānakkhandho|ཉེ་བར་ལེན་པའི་གཟུགས་ཀྱི་ཕུང་པོ
vedanupādānakkhandho|ཉེ་བར་ལེན་པའི་ཚོར་བའི་ཕུང་པོ
saññupādānakkhandho|ཉེ་བར་ལེན་པའི་འདུ་ཤེས་ཀྱི་ཕུང་པོ
saṅkhārupādānakkhandho|ཉེ་བར་ལེན་པའི་འདུ་བྱེད་ཀྱི་ཕུང་པོ
viññāṇupādānakkhandho|ཉེ་བར་ལེན་པའི་རྣམ་པར་ཤེས་པའི་ཕུང་པོ
ime vuccanti|འདི་དག་ནི་དེ་ཞེས་བྱའོ
yāyaṃ taṇhā ponobhavikā nandirāgasahagatā tatratatrābhinandinī|ཡང་སྲིད་འབྱུང་བར་བྱེད་པ། དགའ་བའི་འདོད་ཆགས་དང་ལྡན་པ། དེ་དང་དེར་མངོན་པར་དགའ་བའི་སྲེད་པ་གང་ཡིན་པ
sā kho panesā taṇhā kattha uppajjamānā uppajjati|སྲེད་པ་དེ་སྐྱེ་བ་ན་གང་དུ་སྐྱེ
kattha nivisamānā nivisati|གནས་པ་ན་གང་དུ་གནས་ཤེ་ན
yaṃ loke piyarūpaṃ sātarūpaṃ|འཇིག་རྟེན་ན་སྡུག་པའི་རང་བཞིན་དང་ཡིད་དུ་འོང་བའི་རང་བཞིན་གང་ཡིན་པ
etthesā taṇhā uppajjamānā uppajjati|སྲེད་པ་དེ་སྐྱེ་བ་ན་འདིར་སྐྱེ
ettha nivisamānā nivisati|གནས་པ་ན་འདིར་གནས་སོ
kiñca loke piyarūpaṃ sātarūpaṃ|འཇིག་རྟེན་ན་སྡུག་པའི་རང་བཞིན་དང་ཡིད་དུ་འོང་བའི་རང་བཞིན་གང་ཞེ་ན
yo tassāyeva taṇhāya asesavirāganirodho cāgo paṭinissaggo mutti anālayo|སྲེད་པ་དེ་ཉིད་མ་ལུས་པར་འདོད་ཆགས་དང་བྲལ་ཞིང་འགོག་པ། གཏོང་བ། སྤོང་བ། གྲོལ་བ། ཀུན་གཞི་མེད་པ་གང་ཡིན་པ
sā kho panesā taṇhā kattha pahīyamānā pahīyati|སྲེད་པ་དེ་སྤོང་བ་ན་གང་དུ་སྤོང་
kattha nirujjhamānā nirujjhati|འགག་པ་ན་གང་དུ་འགག་ཅེ་ན
etthesā taṇhā pahīyamānā pahīyati|སྲེད་པ་དེ་སྤོང་བ་ན་འདིར་སྤོང་
ettha nirujjhamānā nirujjhati|འགག་པ་ན་འདིར་འགག་གོ
ayameva ariyo aṭṭhaṅgiko maggo|འཕགས་པའི་ལམ་ཡན་ལག་བརྒྱད་པ་འདི་ཉིད་དོ
tattha katamā sammādiṭṭhi|དེ་ལ་ཡང་དག་པའི་ལྟ་བ་གང་ཞེ་ན
tattha katamo sammāsaṅkappo|དེ་ལ་ཡང་དག་པའི་རྟོག་པ་གང་ཞེ་ན
tattha katamā sammāvācā|དེ་ལ་ཡང་དག་པའི་ངག་གང་ཞེ་ན
tattha katamo sammākammanto|དེ་ལ་ཡང་དག་པའི་ལས་ཀྱི་མཐའ་གང་ཞེ་ན
tattha katamo sammāājīvo|དེ་ལ་ཡང་དག་པའི་འཚོ་བ་གང་ཞེ་ན
tattha katamo sammāvāyāmo|དེ་ལ་ཡང་དག་པའི་རྩོལ་བ་གང་ཞེ་ན
tattha katamā sammāsati|དེ་ལ་ཡང་དག་པའི་དྲན་པ་གང་ཞེ་ན
tattha katamo sammāsamādhi|དེ་ལ་ཡང་དག་པའི་ཏིང་ངེ་འཛིན་གང་ཞེ་ན
nekkhammasaṅkappo|ངེས་པར་འབྱུང་བའི་རྟོག་པ
abyāpādasaṅkappo|གནོད་སེམས་མེད་པའི་རྟོག་པ
avihiṃsāsaṅkappo|རྣམ་པར་མི་འཚེ་བའི་རྟོག་པ
musāvādā veramaṇī|བརྫུན་དུ་སྨྲ་བ་སྤོང་བ
pisuṇāya vācāya veramaṇī|ཕྲ་མའི་ཚིག་སྤོང་བ
pharusāya vācāya veramaṇī|ཚིག་རྩུབ་པོ་སྤོང་བ
samphappalāpā veramaṇī|ངག་འཁྱལ་སྤོང་བ
pāṇātipātā veramaṇī|སྲོག་གཅོད་པ་སྤོང་བ
adinnādānā veramaṇī|མ་བྱིན་པར་ལེན་པ་སྤོང་བ
kāmesumicchācārā veramaṇī|འདོད་པས་ལོག་པར་གཡེམ་པ་སྤོང་བ
idha ariyasāvako micchāājīvaṃ pahāya sammāājīvena jīvikaṃ kappeti|འདི་ན་འཕགས་པའི་ཉན་ཐོས་ལོག་པའི་འཚོ་བ་སྤངས་ནས་ཡང་དག་པའི་འཚོ་བས་འཚོ་བ་སྐྱེལ་བར་བྱེད་པའོ
idha bhikkhu anuppannānaṃ pāpakānaṃ akusalānaṃ dhammānaṃ anuppādāya chandaṃ janeti|འདི་ན་དགེ་སློང་མ་སྐྱེས་པའི་སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་མི་སྐྱེད་པའི་ཕྱིར་འདུན་པ་སྐྱེད
vāyamati|འབད
vīriyaṃ ārabhati|བརྩོན་འགྲུས་རྩོམ
cittaṃ paggaṇhāti|སེམས་རབ་ཏུ་འཛིན
padahati|རབ་ཏུ་སྤོང
uppannānaṃ pāpakānaṃ akusalānaṃ dhammānaṃ pahānāya chandaṃ janeti|སྐྱེས་པའི་སྡིག་པ་མི་དགེ་བའི་ཆོས་རྣམས་སྤང་བའི་ཕྱིར་འདུན་པ་སྐྱེད
anuppannānaṃ kusalānaṃ dhammānaṃ uppādāya chandaṃ janeti|མ་སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་བསྐྱེད་པའི་ཕྱིར་འདུན་པ་སྐྱེད
uppannānaṃ kusalānaṃ dhammānaṃ ṭhitiyā asammosāya bhiyyobhāvāya vepullāya bhāvanāya pāripūriyā chandaṃ janeti|སྐྱེས་པའི་དགེ་བའི་ཆོས་རྣམས་གནས་པ་དང་མི་བརྗེད་པ་དང་འཕེལ་བ་དང་རྒྱས་པ་དང་བསྒོམ་པ་དང་ཡོངས་སུ་རྫོགས་པའི་ཕྱིར་འདུན་པ་སྐྱེད
idha bhikkhu kāye kāyānupassī viharati ātāpī sampajāno satimā|འདི་ན་དགེ་སློང་ལུས་ལ་ལུས་ཀྱི་རྗེས་སུ་ལྟ་ཞིང་བརྩོན་པ་དང་ཤེས་བཞིན་དང་དྲན་པ་དང་ལྡན་པར་གནས
vineyya loke abhijjhādomanassaṃ|འཇིག་རྟེན་གྱི་བརྣབ་སེམས་དང་ཡིད་མི་བདེ་བ་བཏུལ་ཏེ
vedanāsu|ཚོར་བ་རྣམས་ལ
dhammesu dhammānupassī viharati ātāpī sampajāno satimā|ཆོས་རྣམས་ལ་ཆོས་ཀྱི་རྗེས་སུ་ལྟ་ཞིང་བརྩོན་པ་དང་ཤེས་བཞིན་དང་དྲན་པ་དང་ལྡན་པར་གནས
idha bhikkhu vivicceva kāmehi|འདི་ན་དགེ་སློང་འདོད་པ་རྣམས་ལས་དབེན་པ་ཁོ་ན
upekkhako satimā sukhavihārī|བཏང་སྙོམས་པ་དང་དྲན་པ་དང་ལྡན་པ་བདེ་བར་གནས་པ
dukkhasamudayo|སྡུག་བསྔལ་ཀུན་འབྱུང་
dukkhanirodho|སྡུག་བསྔལ་འགོག་པ
dukkhanirodhagāminī paṭipadā|སྡུག་བསྔལ་འགོག་པར་འགྲོ་བའི་ལམ
tattha katamo dukkhasamudayo|དེ་ལ་སྡུག་བསྔལ་ཀུན་འབྱུང་གང་ཞེ་ན
tattha katamo dukkhanirodho|དེ་ལ་སྡུག་བསྔལ་འགོག་པ་གང་ཞེ་ན
tattha katamā dukkhanirodhagāminī paṭipadā|དེ་ལ་སྡུག་བསྔལ་འགོག་པར་འགྲོ་བའི་ལམ་གང་ཞེ་ན
taṇhā|སྲེད་པ
avasesā ca kilesā|ཉོན་མོངས་པ་ལྷག་མ་རྣམས་དང་
avasesā ca akusalā dhammā|མི་དགེ་བའི་ཆོས་ལྷག་མ་རྣམས་དང་
tīṇi ca kusalamūlāni sāsavāni|ཟག་པ་དང་བཅས་པའི་དགེ་བའི་རྩ་བ་གསུམ་དང་
avasesā ca sāsavā kusalā dhammā|ཟག་པ་དང་བཅས་པའི་དགེ་བའི་ཆོས་ལྷག་མ་རྣམས་དང་
sāsavā ca kusalākusalānaṃ dhammānaṃ vipākā|དགེ་བ་དང་མི་དགེ་བའི་ཆོས་རྣམས་ཀྱི་རྣམ་སྨིན་ཟག་པ་དང་བཅས་པ་རྣམས་དང་
sāsavā kusalākusalānaṃ dhammānaṃ vipākā|དགེ་བ་དང་མི་དགེ་བའི་ཆོས་རྣམས་ཀྱི་རྣམ་སྨིན་ཟག་པ་དང་བཅས་པ
taṇhāya pahānaṃ|སྲེད་པ་སྤངས་པ
idha bhikkhu yasmiṃ samaye lokuttaraṃ jhānaṃ bhāveti niyyānikaṃ apacayagāmiṃ diṭṭhigatānaṃ pahānāya paṭhamāya bhūmiyā pattiyā|འདི་ན་དགེ་སློང་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་ངེས་པར་འབྱུང་བར་བྱེད་པ། འགྲིབ་པར་འགྲོ་བ། ལྟ་བར་གྱུར་པ་རྣམས་སྤང་བ་དང་ས་དང་པོ་ཐོབ་པའི་ཕྱིར་སྒོམ་པ
idha bhikkhu yasmiṃ samaye lokuttaraṃ jhānaṃ bhāveti|འདི་ན་དགེ་སློང་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་སྒོམ་པ
idha bhikkhu yasmiṃ samaye lokuttaraṃ jhānaṃ|འདི་ན་དགེ་སློང་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན
bhāveti niyyānikaṃ apacayagāmiṃ diṭṭhigatānaṃ pahānāya paṭhamāya bhūmiyā pattiyā vivicceva kāmehi|ངེས་པར་འབྱུང་བར་བྱེད་པ། འགྲིབ་པར་འགྲོ་བ། ལྟ་བར་གྱུར་པ་རྣམས་སྤང་བ་དང་ས་དང་པོ་ཐོབ་པའི་ཕྱིར་སྒོམ་ཞིང་འདོད་པ་རྣམས་ལས་དབེན་པ་ཁོ་ན
niyyānikaṃ apacayagāmiṃ diṭṭhigatānaṃ pahānāya paṭhamāya bhūmiyā pattiyā vivicceva kāmehi|ངེས་པར་འབྱུང་བར་བྱེད་པ། འགྲིབ་པར་འགྲོ་བ། ལྟ་བར་གྱུར་པ་རྣམས་སྤང་བ་དང་ས་དང་པོ་ཐོབ་པའི་ཕྱིར་འདོད་པ་རྣམས་ལས་དབེན་པ་ཁོ་ན
idha bhikkhu yasmiṃ samaye lokuttaraṃ jhānaṃ bhāveti niyyānikaṃ apacayagāmiṃ diṭṭhigatānaṃ pahānāya paṭhamāya|འདི་ན་དགེ་སློང་གང་གི་ཚེ་འཇིག་རྟེན་ལས་འདས་པའི་བསམ་གཏན་ངེས་པར་འབྱུང་བར་བྱེད་པ། འགྲིབ་པར་འགྲོ་བ། ལྟ་བར་གྱུར་པ་རྣམས་སྤང་བ་དང་ས་དང་པོ
bhūmiyā pattiyā vivicceva kāmehi|ཐོབ་པའི་ཕྱིར་སྒོམ་ཞིང་འདོད་པ་རྣམས་ལས་དབེན་པ་ཁོ་ན
tasmiṃ samaye aṭṭhaṅgiko maggo hoti sammādiṭṭhi|དེའི་ཚེ་ལམ་ཡན་ལག་བརྒྱད་པ་ཡོད་དེ། ཡང་དག་པའི་ལྟ་བ
tasmiṃ samaye aṭṭhaṅgiko maggo hoti|དེའི་ཚེ་ལམ་ཡན་ལག་བརྒྱད་པ་ཡོད
tasmiṃ samaye pañcaṅgiko maggo hoti|དེའི་ཚེ་ལམ་ཡན་ལག་ལྔ་པ་ཡོད
yo takko vitakko|རྟོག་གེ་དང་རྣམ་པར་རྟོག་པ་གང་ཡིན་པ
yā sati anussati|དྲན་པ་དང་རྗེས་སུ་དྲན་པ་གང་ཡིན་པ
yā cittassa ṭhiti saṇṭhiti|སེམས་ཀྱི་གནས་པ་དང་ཡང་དག་པར་གནས་པ་གང་ཡིན་པ
yā cittassa ṭhiti|སེམས་ཀྱི་གནས་པ་གང་ཡིན་པ
avasesā dhammā dukkhanirodhagāminiyā paṭipadāya sampayuttā|ཆོས་ལྷག་མ་རྣམས་ནི་སྡུག་བསྔལ་འགོག་པར་འགྲོ་བའི་ལམ་དང་མཚུངས་པར་ལྡན་པའོ
taṇhā ca avasesā ca kilesā|སྲེད་པ་དང་ཉོན་མོངས་པ་ལྷག་མ་རྣམས
taṇhāya ca|སྲེད་པ་དང་
taṇhā ca|སྲེད་པ་དང་
avasesānañca kilesānaṃ pahānaṃ|ཉོན་མོངས་པ་ལྷག་མ་རྣམས་སྤངས་པ
avasesānañca kilesānaṃ|ཉོན་མོངས་པ་ལྷག་མ་རྣམས་དང་
avasesānañca akusalānaṃ dhammānaṃ pahānaṃ|མི་དགེ་བའི་ཆོས་ལྷག་མ་རྣམས་སྤངས་པ
avasesānañca akusalānaṃ dhammānaṃ|མི་དགེ་བའི་ཆོས་ལྷག་མ་རྣམས་དང་
tiṇṇañca kusalamūlānaṃ sāsavānaṃ pahānaṃ|ཟག་པ་དང་བཅས་པའི་དགེ་བའི་རྩ་བ་གསུམ་སྤངས་པ
tiṇṇañca kusalamūlānaṃ sāsavānaṃ|ཟག་པ་དང་བཅས་པའི་དགེ་བའི་རྩ་བ་གསུམ་དང་
avasesānañca sāsavānaṃ kusalānaṃ dhammānaṃ pahānaṃ|ཟག་པ་དང་བཅས་པའི་དགེ་བའི་ཆོས་ལྷག་མ་རྣམས་སྤངས་པ
maggasaccaṃ na maggārammaṇaṃ maggahetukaṃ|ལམ་གྱི་བདེན་པ་ནི་ལམ་ལ་དམིགས་པ་མ་ཡིན་ལམ་གྱི་རྒྱུ་ཅན་ཡིན
""")

# craving in the world
SIX = [("cakkhu", "མིག"), ("sota", "རྣ་བ"), ("ghāna", "སྣ"), ("jivhā", "ལྕེ"), ("kāya", "ལུས"), ("mano", "ཡིད")]
OBJ = [("rūpa", "གཟུགས"), ("sadda", "སྒྲ"), ("gandha", "དྲི"), ("rasa", "རོ"), ("phoṭṭhabba", "རེག་བྱ"), ("dhamma", "ཆོས")]
items = {}
for (p, b), nom in zip(SIX, ["cakkhuṃ", "sotaṃ", "ghānaṃ", "jivhā", "kāyo", "mano"]):
    g = {"མིག": "མིག་གི", "རྣ་བ": "རྣ་བའི", "སྣ": "སྣའི", "ལྕེ": "ལྕེའི", "ལུས": "ལུས་ཀྱི", "ཡིད": "ཡིད་ཀྱི"}[b]
    items[nom] = b
    items[p + "viññāṇaṃ"] = g + "་རྣམ་པར་ཤེས་པ"
    items[p + "samphasso"] = g + "་འདུས་ཏེ་རེག་པ"
    items[p + "samphassajā vedanā"] = g + "་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་ཚོར་བ"
for (p, b), nom in zip(OBJ, ["rūpā", "saddā", "gandhā", "rasā", "phoṭṭhabbā", "dhammā"]):
    g = {"གཟུགས": "གཟུགས་ཀྱི", "སྒྲ": "སྒྲའི", "དྲི": "དྲིའི", "རོ": "རོའི", "རེག་བྱ": "རེག་བྱའི", "ཆོས": "ཆོས་ཀྱི"}[b]
    items[nom] = b + "་རྣམས"
    for suf, word in [("saññā", "འདུ་ཤེས"), ("sañcetanā", "སེམས་པ"), ("taṇhā", "སྲེད་པ"), ("vitakko", "རྣམ་པར་རྟོག་པ"), ("vicāro", "དཔྱོད་པ")]:
        items[p + suf] = f"{g}་{word}"
for k, v in items.items():
    X[k + " loke piyarūpaṃ sātarūpaṃ"] = f"{v}་ནི་འཇིག་རྟེན་ན་སྡུག་པའི་རང་བཞིན་དང་ཡིད་དུ་འོང་བའི་རང་བཞིན་ཡིན"
    X[k + " loke"] = f"{v}་ནི་འཇིག་རྟེན་ན"

LEX = dict(SYN)
LEX.update(table("""
khaṇḍiccaṃ|སོ་འགྲུལ་བ
pāliccaṃ|སྐྲ་དཀར་བ
valittacatā|གཉེར་མ་འབྱུང་བ
āyuno saṃhāni|ཚེ་འགྲིབ་པ
indriyānaṃ paripāko|དབང་པོ་རྣམས་རྒས་པ
ñātibyasanena vā phuṭṭhassa|གཉེན་གྱི་རྒུད་པས་རེག་པའམ
bhogabyasanena vā phuṭṭhassa|ལོངས་སྤྱོད་ཀྱི་རྒུད་པས་རེག་པའམ
rogabyasanena vā phuṭṭhassa|ནད་ཀྱི་རྒུད་པས་རེག་པའམ
sīlabyasanena vā phuṭṭhassa|ཚུལ་ཁྲིམས་ཀྱི་རྒུད་པས་རེག་པའམ
diṭṭhibyasanena vā phuṭṭhassa|ལྟ་བའི་རྒུད་པས་རེག་པའམ
phuṭṭhassa|རེག་པའི
ñātibyasanena vā|གཉེན་གྱི་རྒུད་པའམ
bhogabyasanena vā|ལོངས་སྤྱོད་ཀྱི་རྒུད་པའམ
rogabyasanena vā|ནད་ཀྱི་རྒུད་པའམ
sīlabyasanena vā|ཚུལ་ཁྲིམས་ཀྱི་རྒུད་པའམ
diṭṭhibyasanena vā|ལྟ་བའི་རྒུད་པའམ
aññataraññatarena byasanena samannāgatassa|རྒུད་པ་གང་ཡང་རུང་བ་དང་ལྡན་པ
samannāgatassa|ལྡན་པ
aññataraññatarena byasanena|རྒུད་པ་གང་ཡང་རུང་བ
aññataraññatarena dukkhadhammena phuṭṭhassa|སྡུག་བསྔལ་གྱི་ཆོས་གང་ཡང་རུང་བས་རེག་པའི
socanā|མྱ་ངན་བྱེད་པ
socitattaṃ|མྱ་ངན་དུ་གྱུར་པ་ཉིད
antosoko|ནང་གི་མྱ་ངན
antoparisoko|ནང་གི་ཡོངས་སུ་གདུང་བ
cetaso parijjhāyanā|སེམས་ཡོངས་སུ་སྲེག་པ
sokasallaṃ|མྱ་ངན་གྱི་ཟུག་རྔུ
ādevo|སྐད་འབོད་པ
paridevo|སྨྲེ་སྔགས་འདོན་པ
ādevanā|སྐད་འབོད་བྱེད་པ
paridevanā|སྨྲེ་སྔགས་འདོན་པར་བྱེད་པ
ādevitattaṃ|སྐད་འབོད་དུ་གྱུར་པ་ཉིད
paridevitattaṃ|སྨྲེ་སྔགས་འདོན་པར་གྱུར་པ་ཉིད
vācā|ཚིག
palāpo|ཅོལ་ཆུང་
vippalāpo|རྣམ་པར་འཆལ་གཏམ
lālappo|འོ་དོད་འབོད་པ
lālappanā|འོ་དོད་འབོད་པར་བྱེད་པ
lālappitattaṃ|འོ་དོད་འབོད་པར་གྱུར་པ་ཉིད
āyāso|ངལ་བ
upāyāso|འཁྲུགས་པ
āyāsitattaṃ|ངལ་བར་གྱུར་པ་ཉིད
upāyāsitattaṃ|འཁྲུགས་པར་གྱུར་པ་ཉིད
domanassaṃ|ཡིད་མི་བདེ་བ
yā catūhi vacīduccaritehi|ངག་གི་ཉེས་སྤྱོད་བཞི་ལས
yā tīhi kāyaduccaritehi|ལུས་ཀྱི་ཉེས་སྤྱོད་གསུམ་ལས
yā micchā ājīvā|ལོག་པའི་འཚོ་བ་ལས
ārati|ལྡོག་པ
virati|རྣམ་པར་སྤོང་བ
paṭivirati|སོ་སོར་སྤོང་བ
veramaṇī|སྤང་བ
akiriyā|མི་བྱེད་པ
akaraṇaṃ|མི་བྱ་བ
anajjhāpatti|ཉེས་པར་མི་ལྟུང་བ
velāanatikkamo|མཚམས་ལས་མི་འདའ་བ
setughāto|རྒྱུའི་ཟམ་པ་བཤིག་པ
sammāvācā|ཡང་དག་པའི་ངག
sammākammanto|ཡང་དག་པའི་ལས་ཀྱི་མཐའ
sammāājīvo|ཡང་དག་པའི་འཚོ་བ
maggaṅgaṃ|ལམ་གྱི་ཡན་ལག
maggapariyāpannaṃ|ལམ་དུ་གཏོགས་པ
"""))
_read = reader(LEX)


def translate(s):
    return _read(s)

X["soko socanā socitattaṃ antosoko antoparisoko cetaso parijjhāyanā domanassaṃ sokasallaṃ"] = "མྱ་ངན། མྱ་ངན་བྱེད་པ། མྱ་ངན་དུ་གྱུར་པ་ཉིད། ནང་གི་མྱ་ངན། ནང་གི་ཡོངས་སུ་གདུང་བ། སེམས་ཡོངས་སུ་སྲེག་པ། ཡིད་མི་བདེ་བ། མྱ་ངན་གྱི་ཟུག་རྔུ"
