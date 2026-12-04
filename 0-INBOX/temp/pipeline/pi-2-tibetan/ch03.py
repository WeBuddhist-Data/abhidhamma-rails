"""Chapter 3, Dhatuvibhanga."""
from lex import SYN, table, reader

HEADS = {"2-3-0": "ཁམས་རྣམ་པར་དབྱེ་བ།", "2-3-1-0": "མདོ་སྡེའི་རབ་དབྱེ།", "2-3-2-0": "ཆོས་མངོན་པའི་རབ་དབྱེ།",
         "2-3-3-0": "དྲི་བ་དྲིས་པ།", "2-3-3-1-0": "གསུམ་ཚན།", "2-3-3-2-0": "གཉིས་ཚན།"}
X = table("""
cha dhātuyo|ཁམས་དྲུག་ནི
aparāpi cha dhātuyo|ཡང་ཁམས་དྲུག་གཞན་ནི
imā cha dhātuyo|འདི་དག་ནི་ཁམས་དྲུག་གོ
aṭṭhārasa dhātuyo|ཁམས་བཅོ་བརྒྱད་ནི
iti imāni tīṇi chakkāni tadekajjhaṃ abhisaññūhitvā abhisaṅkhipitvā aṭṭhārasa dhātuyo honti|དེ་ལྟར་དྲུག་ཚན་གསུམ་པོ་འདི་དག་གཅིག་ཏུ་བསྡུས་ཤིང་མདོར་བསྡུས་ན་ཁམས་བཅོ་བརྒྱད་དུ་འགྱུར་རོ
dhātuvibhaṅgo niṭṭhito|ཁམས་རྣམ་པར་དབྱེ་བ་རྫོགས་སོ
seyyathidaṃ|འདི་ལྟ་སྟེ
yaṃ vā|ཡང་ན
yaṃ vā panaññampi atthi|ཡང་ན་གཞན་གང་ཡོད་པ
panaññampi atthi|གཞན་ཡང་གང་ཡོད་པ
iti vā|ཞེས་བྱ་བའམ
bhummāni vā udakāni antalikkhāni vā|ས་སྟེང་གི་ཆུའམ་བར་སྣང་གི་ཆུའམ
etthāvacarā ettha pariyāpannā khandhadhātuāyatanā rūpā vedanā saññā saṅkhārā viññāṇaṃ|འདིར་སྤྱོད་པ། འདིར་གཏོགས་པའི་ཕུང་པོ་དང་ཁམས་དང་སྐྱེ་མཆེད། གཟུགས། ཚོར་བ། འདུ་ཤེས། འདུ་བྱེད། རྣམ་པར་ཤེས་པ
heṭṭhato avīcinirayaṃ pariyantaṃ karitvā uparito paranimmitavasavattī deve anto karitvā yaṃ etasmiṃ antare|འོག་ནས་མནར་མེད་པའི་དམྱལ་བ་མཐར་བྱས་ཤིང་སྟེང་ནས་གཞན་འཕྲུལ་དབང་བྱེད་ཀྱི་ལྷ་རྣམས་ཚུན་ཆད་བྱས་པའི་བར་འདི་ན་གང་ཡོད་པ
ayaṃ vuccati kāmadhātu|འདི་ནི་འདོད་པའི་ཁམས་ཞེས་བྱའོ
dasasu vā|ཡང་ན་བཅུ་པོ་དག་ཏུ
āghātavatthūsu cittassa āghāto paṭighāto paṭighaṃ paṭivirodho kopo pakopo sampakopo doso padoso sampadoso cittassa byāpatti manopadoso|མནར་སེམས་ཀྱི་གཞི་དག་ལ་སེམས་ཀྱི་མནར་སེམས། རྒོལ་བ། ཁོང་ཁྲོ། འགལ་བ། ཁྲོ་བ། རབ་ཏུ་ཁྲོ་བ། ཀུན་ཏུ་ཁྲོ་བ། ཞེ་སྡང་། རབ་ཏུ་སྡང་བ། ཀུན་ཏུ་སྡང་བ། སེམས་ཀྱི་གནོད་པ། ཡིད་ཀྱི་སྡང་བ
idhekacco pāṇinā vā leḍḍunā vā daṇḍena vā satthena vā rajjuyā vā aññataraññatarena satte viheṭheti|འདི་ན་ལ་ལས་ལག་པའམ། བོང་བའམ། དབྱུག་པའམ། མཚོན་ཆའམ། ཐག་པའམ། དེ་མིན་གང་ཡང་རུང་བས་སེམས་ཅན་རྣམས་ལ་འཚེ་བར་བྱེད
yā evarūpā heṭhanā viheṭhanā hiṃsanā vihiṃsanā rosanā virosanā parūpaghāto|འདི་ལྟ་བུའི་འཚེ་བ། རྣམ་པར་འཚེ་བ། གནོད་པ། རྣམ་པར་གནོད་པ། ཁྲོ་བར་བྱེད་པ། རྣམ་པར་ཁྲོ་བར་བྱེད་པ། གཞན་ལ་གནོད་པ་གང་ཡིན་པ
sabbepi kusalā dhammā|དགེ་བའི་ཆོས་ཐམས་ཅད་ཀྱང
yā sattesu metti mettāyanā mettāyitattaṃ mettācetovimutti|སེམས་ཅན་རྣམས་ལ་བྱམས་པ། བྱམས་པར་བྱེད་པ། བྱམས་པར་གྱུར་པ་ཉིད། བྱམས་པའི་སེམས་ཀྱི་རྣམ་པར་གྲོལ་བ་གང་ཡིན་པ
yā sattesu karuṇā karuṇāyanā karuṇāyitattaṃ karuṇācetovimutti|སེམས་ཅན་རྣམས་ལ་སྙིང་རྗེ། སྙིང་རྗེ་བྱེད་པ། སྙིང་རྗེ་བར་གྱུར་པ་ཉིད། སྙིང་རྗེའི་སེམས་ཀྱི་རྣམ་པར་གྲོལ་བ་གང་ཡིན་པ
yaṃ cakkhu catunnaṃ mahābhūtānaṃ upādāya pasādo|མིག་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་དང་བ
yaṃ rūpaṃ catunnaṃ mahābhūtānaṃ upādāya vaṇṇanibhā|གཟུགས་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་མདོག་མདངས
yaṃ sotaṃ catunnaṃ mahābhūtānaṃ upādāya pasādo|རྣ་བ་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་དང་བ
yaṃ ghānaṃ catunnaṃ mahābhūtānaṃ upādāya pasādo|སྣ་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་དང་བ
yā jivhā catunnaṃ mahābhūtānaṃ upādāya pasādo|ལྕེ་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་དང་བ
yo kāyo catunnaṃ mahābhūtānaṃ upādāya pasādo|ལུས་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པའི་དང་བ
cakkhuñca paṭicca rūpe ca|མིག་དང་གཟུགས་རྣམས་ལ་བརྟེན་ནས
sotañca paṭicca sadde ca|རྣ་བ་དང་སྒྲ་རྣམས་ལ་བརྟེན་ནས
ghānañca paṭicca gandhe ca|སྣ་དང་དྲི་རྣམས་ལ་བརྟེན་ནས
jivhañca paṭicca rase ca|ལྕེ་དང་རོ་རྣམས་ལ་བརྟེན་ནས
kāyañca paṭicca phoṭṭhabbe ca|ལུས་དང་རེག་བྱ་རྣམས་ལ་བརྟེན་ནས
atthi ahetu|རྒྱུ་མེད་པ་ཡང་ཡོད
""")

# the four great elements and space
EL = [("pathavīdhātu", "སའི་ཁམས"), ("āpodhātu", "ཆུའི་ཁམས"), ("tejodhātu", "མེའི་ཁམས"), ("vāyodhātu", "རླུང་གི་ཁམས"),
      ("ākāsadhātu", "ནམ་མཁའི་ཁམས")]
for p, b in EL:
    X[p] = b
    X["tattha katamā " + p] = f"དེ་ལ་{b}་གང་ཞེ་ན"
    X[p + "dvayaṃ"] = f"{b}་ནི་གཉིས་ཏེ"
    X["ajjhattikā " + p] = f"ནང་གི་{b}"
    X["bāhirā " + p] = f"ཕྱི་རོལ་གྱི་{b}"
    X[f"tattha katamā ajjhattikā {p}"] = f"དེ་ལ་ནང་གི་{b}་གང་ཞེ་ན"
    X[f"tattha katamā bāhirā {p}"] = f"དེ་ལ་ཕྱི་རོལ་གྱི་{b}་གང་ཞེ་ན"
    X[f"yā ca ajjhattikā {p} yā ca bāhirā {p}"] = f"ནང་གི་{b}་གང་ཡིན་པ་དང་། ཕྱི་རོལ་གྱི་{b}་གང་ཡིན་པ"
X["viññāṇadhātu"] = "རྣམ་པར་ཤེས་པའི་ཁམས"
X["tattha katamā viññāṇadhātu"] = "དེ་ལ་རྣམ་པར་ཤེས་པའི་ཁམས་གང་ཞེ་ན"

for body, desc, tail_in, tail_out in [
        ("kakkhaḷaṃ", "kakkhaḷaṃ kharigataṃ kakkhaḷattaṃ kakkhaḷabhāvo", "སྲ་བ། རྩུབ་པར་གྱུར་པ། སྲ་བ་ཉིད། སྲ་བའི་ངོ་བོ", ""),
        ("āpo", "āpo āpogataṃ sineho sinehagataṃ bandhanattaṃ rūpassa", "ཆུ། ཆུར་གྱུར་པ། གཤེར། གཤེར་བར་གྱུར་པ། གཟུགས་ཀྱི་སྡུད་པ་ཉིད", ""),
        ("tejo", "tejo tejogataṃ usmā usmāgataṃ usumaṃ usumagataṃ", "མེ། མེར་གྱུར་པ། དྲོད། དྲོད་དུ་གྱུར་པ། ཚ་བ། ཚ་བར་གྱུར་པ", ""),
        ("vāyo", "vāyo vāyogataṃ thambhitattaṃ rūpassa", "རླུང་། རླུང་དུ་གྱུར་པ། གཟུགས་ཀྱི་བརྟན་པ་ཉིད", ""),
        ("ākāso", "ākāso ākāsagataṃ aghaṃ aghagataṃ vivaro vivaragataṃ", "ནམ་མཁའ། ནམ་མཁར་གྱུར་པ། ཐོགས་མེད། ཐོགས་མེད་དུ་གྱུར་པ། བར་སྟོང་། བར་སྟོང་དུ་གྱུར་པ", "")]:
    inner = "ནང་སོ་སོ་རང་གི་"
    if body == "ākāso":
        X[f"yaṃ ajjhattaṃ paccattaṃ {desc} asamphuṭṭhaṃ maṃsalohitehi ajjhattaṃ upādinnaṃ"] = f"{inner}{tail_in}། ཤ་ཁྲག་གིས་མ་རེག་པ། ནང་གི་ཉེ་བར་བླངས་པ་གང་ཡིན་པ"
        X[f"ajjhattaṃ paccattaṃ {desc} asamphuṭṭhaṃ maṃsalohitehi ajjhattaṃ upādinnaṃ"] = f"{inner}{tail_in}། ཤ་ཁྲག་གིས་མ་རེག་པ། ནང་གི་ཉེ་བར་བླངས་པ"
        X["yaṃ bāhiraṃ ākāso ākāsagataṃ aghaṃ aghagataṃ vivaro"] = "ཕྱི་རོལ་གྱི་ནམ་མཁའ། ནམ་མཁར་གྱུར་པ། ཐོགས་མེད། ཐོགས་མེད་དུ་གྱུར་པ། བར་སྟོང"
        X["vivaragataṃ asamphuṭṭhaṃ catūhi mahābhūtehi bahiddhā anupādinnaṃ"] = "བར་སྟོང་དུ་གྱུར་པ། འབྱུང་བ་ཆེན་པོ་བཞིས་མ་རེག་པ། ཕྱི་རོལ་གྱི་ཉེ་བར་མ་བླངས་པ་གང་ཡིན་པ"
        continue
    X[f"yaṃ ajjhattaṃ paccattaṃ {desc} ajjhattaṃ upādinnaṃ"] = f"{inner}{tail_in}། ནང་གི་ཉེ་བར་བླངས་པ་གང་ཡིན་པ"
    X[f"ajjhattaṃ paccattaṃ {desc} ajjhattaṃ upādinnaṃ"] = f"{inner}{tail_in}། ནང་གི་ཉེ་བར་བླངས་པ"
    X[f"yaṃ vā panaññampi atthi ajjhattaṃ paccattaṃ {desc} ajjhattaṃ upādinnaṃ"] = f"ཡང་ན་{inner}{tail_in}། ནང་གི་ཉེ་བར་བླངས་པ་གཞན་གང་ཡོད་པ"
    X[f"panaññampi atthi ajjhattaṃ paccattaṃ {desc} ajjhattaṃ upādinnaṃ"] = f"གཞན་ཡང་{inner}{tail_in}། ནང་གི་ཉེ་བར་བླངས་པ་གང་ཡོད་པ"
    words = desc.split()
    if body == "āpo":
        X["yaṃ vā panaññampi atthi ajjhattaṃ paccattaṃ āpo āpogataṃ"] = f"ཡང་ན་{inner}ཆུ། ཆུར་གྱུར་པ"
        X["sineho sinehagataṃ bandhanattaṃ rūpassa ajjhattaṃ upādinnaṃ"] = "གཤེར། གཤེར་བར་གྱུར་པ། གཟུགས་ཀྱི་སྡུད་པ་ཉིད། ནང་གི་ཉེ་བར་བླངས་པ་གཞན་གང་ཡོད་པ"
    out = f"{tail_in}། ཕྱི་རོལ་གྱི་ཉེ་བར་མ་བླངས་པ"
    X[f"yaṃ bāhiraṃ {desc} bahiddhā anupādinnaṃ"] = f"ཕྱི་རོལ་གྱི་{out}་གང་ཡིན་པ"
    X[f"yaṃ vā panaññampi atthi bāhiraṃ {desc} bahiddhā anupādinnaṃ"] = f"ཡང་ན་ཕྱི་རོལ་གྱི་{out}་གཞན་གང་ཡོད་པ"
    X[f"panaññampi atthi bāhiraṃ {desc} bahiddhā anupādinnaṃ"] = f"གཞན་ཡང་ཕྱི་རོལ་གྱི་{out}་གང་ཡོད་པ"

# feeling elements
for kind, mode, sat, bo_k, bo_s in [("sātaṃ", "kāyikaṃ", "sukhaṃ", "སིམ་པ", "བདེ་བ"), ]:
    pass
FE = [("sukhadhātu", "བདེ་བའི་ཁམས"), ("dukkhadhātu", "སྡུག་བསྔལ་གྱི་ཁམས"), ("somanassadhātu", "ཡིད་བདེ་བའི་ཁམས"),
      ("domanassadhātu", "ཡིད་མི་བདེ་བའི་ཁམས"), ("upekkhādhātu", "བཏང་སྙོམས་ཀྱི་ཁམས"), ("avijjādhātu", "མ་རིག་པའི་ཁམས"),
      ("kāmadhātu", "འདོད་པའི་ཁམས"), ("byāpādadhātu", "གནོད་སེམས་ཀྱི་ཁམས"), ("vihiṃsādhātu", "རྣམ་པར་འཚེ་བའི་ཁམས"),
      ("nekkhammadhātu", "ངེས་འབྱུང་གི་ཁམས"), ("abyāpādadhātu", "གནོད་སེམས་མེད་པའི་ཁམས"), ("avihiṃsādhātu", "རྣམ་པར་མི་འཚེ་བའི་ཁམས")]
SEN = [("cakkhu", "མིག་གི"), ("sota", "རྣ་བའི"), ("ghāna", "སྣའི"), ("jivhā", "ལྕེའི"), ("kāya", "ལུས་ཀྱི"), ("mano", "ཡིད་ཀྱི")]
for p, b in SEN:
    FE.append((p + "dhātu", b + "་ཁམས"))
    FE.append((p + "viññāṇadhātu", b + "་རྣམ་པར་ཤེས་པའི་ཁམས"))
for p, b in [("rūpa", "གཟུགས་ཀྱི"), ("sadda", "སྒྲའི"), ("gandha", "དྲིའི"), ("rasa", "རོའི"), ("phoṭṭhabba", "རེག་བྱའི"), ("dhamma", "ཆོས་ཀྱི")]:
    FE.append((p + "dhātu", b + "་ཁམས"))
for p, b in FE:
    X[p] = b
    X["tattha katamā " + p] = f"དེ་ལ་{b}་གང་ཞེ་ན"

for mode, feel, samp, bm, bs in [("kāyikaṃ", "sukha", "kāyasamphassaj", "ལུས་ཀྱི", "ལུས་ཀྱི"), ("cetasikaṃ", "sukha", "cetosamphassaj", "སེམས་ཀྱི", "སེམས་ཀྱི")]:
    pass
X.update(table("""
yaṃ kāyikaṃ sātaṃ kāyikaṃ sukhaṃ kāyasamphassajaṃ sātaṃ sukhaṃ vedayitaṃ kāyasamphassajā sātā sukhā vedanā|ལུས་ཀྱི་སིམ་པ། ལུས་ཀྱི་བདེ་བ། ལུས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སིམ་ཞིང་བདེ་བའི་མྱོང་བ། ལུས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སིམ་ཞིང་བདེ་བའི་ཚོར་བ་གང་ཡིན་པ
yaṃ kāyikaṃ asātaṃ kāyikaṃ dukkhaṃ kāyasamphassajaṃ asātaṃ dukkhaṃ|ལུས་ཀྱི་མི་སིམ་པ། ལུས་ཀྱི་སྡུག་བསྔལ། ལུས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི
vedayitaṃ kāyasamphassajā asātā dukkhā vedanā|མྱོང་བ། ལུས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི་ཚོར་བ་གང་ཡིན་པ
yaṃ cetasikaṃ sātaṃ cetasikaṃ sukhaṃ cetosamphassajaṃ sātaṃ sukhaṃ vedayitaṃ cetosamphassajā sātā sukhā vedanā|སེམས་ཀྱི་སིམ་པ། སེམས་ཀྱི་བདེ་བ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སིམ་ཞིང་བདེ་བའི་མྱོང་བ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སིམ་ཞིང་བདེ་བའི་ཚོར་བ་གང་ཡིན་པ
yaṃ cetasikaṃ asātaṃ cetasikaṃ dukkhaṃ cetosamphassajaṃ asātaṃ dukkhaṃ|སེམས་ཀྱི་མི་སིམ་པ། སེམས་ཀྱི་སྡུག་བསྔལ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི
vedayitaṃ cetosamphassajā asātā dukkhā vedanā|མྱོང་བ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་མི་སིམ་ཞིང་སྡུག་བསྔལ་བའི་ཚོར་བ་གང་ཡིན་པ
yaṃ cetasikaṃ neva sātaṃ nāsātaṃ cetosamphassajaṃ adukkhamasukhaṃ vedayitaṃ cetosamphassajā adukkhamasukhā vedanā|སེམས་ཀྱི་སིམ་པ་ཡང་མ་ཡིན་མི་སིམ་པ་ཡང་མ་ཡིན་པ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སྡུག་བསྔལ་ཡང་མིན་བདེ་བ་ཡང་མིན་པའི་མྱོང་བ། སེམས་ཀྱི་འདུས་ཏེ་རེག་པ་ལས་སྐྱེས་པའི་སྡུག་བསྔལ་ཡང་མིན་བདེ་བ་ཡང་མིན་པའི་ཚོར་བ་གང་ཡིན་པ
"""))

# applied thought: sensual desire, ill will, cruelty and their opposites
for p, b in [("kāma", "འདོད་པ"), ("byāpāda", "གནོད་སེམས"), ("vihiṃsā", "རྣམ་པར་འཚེ་བ"), ("nekkhamma", "ངེས་འབྱུང"),
             ("abyāpāda", "གནོད་སེམས་མེད་པ"), ("avihiṃsā", "རྣམ་པར་མི་འཚེ་བ")]:
    X[p + "paṭisaṃyutto takko vitakko"] = f"{b}་དང་ལྡན་པའི་རྟོག་གེ། རྣམ་པར་རྟོག་པ"
    X[p + "paṭisaṃyutto takko vitakko saṅkappo appanā byappanā cetaso abhiniropanā micchāsaṅkappo"] = f"{b}་དང་ལྡན་པའི་རྟོག་གེ། རྣམ་པར་རྟོག་པ། ཀུན་ཏུ་རྟོག་པ། གཏོད་པ། རབ་ཏུ་གཏོད་པ། སེམས་མངོན་པར་འགོད་པ། ལོག་པའི་རྟོག་པ"
    X[p + "paṭisaṃyutto takko vitakko saṅkappo appanā byappanā cetaso abhiniropanā sammāsaṅkappo"] = f"{b}་དང་ལྡན་པའི་རྟོག་གེ། རྣམ་པར་རྟོག་པ། ཀུན་ཏུ་རྟོག་པ། གཏོད་པ། རབ་ཏུ་གཏོད་པ། སེམས་མངོན་པར་འགོད་པ། ཡང་དག་པའི་རྟོག་པ"
X["micchāsaṅkappo"] = "ལོག་པའི་རྟོག་པ"
X["sammāsaṅkappo"] = "ཡང་དག་པའི་རྟོག་པ"

# the arising of consciousness
MIND = "སེམས་དང་ཡིད་དང་ཡིད་ཀྱི་རང་བཞིན་དང་སྙིང་དང་དཀར་བ། ཡིད། ཡིད་ཀྱི་སྐྱེ་མཆེད། ཡིད་ཀྱི་དབང་པོ། རྣམ་པར་ཤེས་པ། རྣམ་པར་ཤེས་པའི་ཕུང་པོ"
M1 = "uppajjati cittaṃ mano mānasaṃ"
M2 = "hadayaṃ paṇḍaraṃ mano manāyatanaṃ manindriyaṃ viññāṇaṃ viññāṇakkhandho"
for p, b in SEN[:5] + [("mano", "ཡིད་ཀྱི")]:
    k = b + "་རྣམ་པར་ཤེས་པའི་ཁམས" if p != "mano" else "ཡིད་ཀྱི་ཁམས"
    tail = "tajjā" + (p + "viññāṇadhātu" if p != "mano" else "manodhātu")
    X[f"{M1} {M2} {tail}"] = f"སེམས་སྐྱེ་སྟེ། {MIND}། དེ་དང་འཚམ་པའི་{k}"
    X[f"{M2} {tail}"] = f"སྙིང་དང་དཀར་བ། ཡིད། ཡིད་ཀྱི་སྐྱེ་མཆེད། ཡིད་ཀྱི་དབང་པོ། རྣམ་པར་ཤེས་པ། རྣམ་པར་ཤེས་པའི་ཕུང་པོ། དེ་དང་འཚམ་པའི་{k}"
X["tajjāmanoviññāṇadhātu"] = "དེ་དང་འཚམ་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས"
X["mānasaṃ hadayaṃ paṇḍaraṃ mano manāyatanaṃ manindriyaṃ viññāṇaṃ viññāṇakkhandho tajjāmanodhātu"] = "ཡིད་ཀྱི་རང་བཞིན། སྙིང་། དཀར་བ། ཡིད། ཡིད་ཀྱི་སྐྱེ་མཆེད། ཡིད་ཀྱི་དབང་པོ། རྣམ་པར་ཤེས་པ། རྣམ་པར་ཤེས་པའི་ཕུང་པོ། དེ་དང་འཚམ་པའི་ཡིད་ཀྱི་ཁམས་སྐྱེའོ"
X["hadayaṃ paṇḍaraṃ mano manāyatanaṃ manindriyaṃ viññāṇaṃ viññāṇakkhandho tajjāmanodhātu sabbadhammesu vā pana paṭhamasamannāhāro"] = "སྙིང་། དཀར་བ། ཡིད། ཡིད་ཀྱི་སྐྱེ་མཆེད། ཡིད་ཀྱི་དབང་པོ། རྣམ་པར་ཤེས་པ། རྣམ་པར་ཤེས་པའི་ཕུང་པོ། དེ་དང་འཚམ་པའི་ཡིད་ཀྱི་ཁམས་སོ། ཡང་ན་ཆོས་ཐམས་ཅད་ལ་དང་པོར་ཡིད་ལ་འཛིན་པ་ན"
X[f"{M1} {M2}"] = f"སེམས་སྐྱེ་སྟེ། {MIND}"
X["uppajjati cittaṃ mano mānasaṃ"] = "སེམས་སྐྱེ་སྟེ། སེམས་དང་ཡིད་དང་ཡིད་ཀྱི་རང་བཞིན"
X["cakkhuviññāṇadhātuyā uppajjitvā niruddhasamanantarā uppajjati cittaṃ mano"] = "མིག་གི་རྣམ་པར་ཤེས་པའི་ཁམས་སྐྱེས་ཏེ་འགགས་མ་ཐག་ཏུ་སེམས་སྐྱེ་སྟེ། སེམས་དང་ཡིད"
for p, b in SEN[:5]:
    X[p + "viññāṇadhātuyā"] = b + "་རྣམ་པར་ཤེས་པའི་ཁམས"
    X[p + "viññāṇadhātuyā uppajjitvā niruddhasamanantarā uppajjati manodhātu"] = f"{b}་རྣམ་པར་ཤེས་པའི་ཁམས་སྐྱེས་ཏེ་འགགས་མ་ཐག་ཏུ་ཡིད་ཀྱི་ཁམས་སྐྱེའོ"
    X[p + "viññāṇadhātuyā uppajjitvā niruddhasamanantarā uppajjati cittaṃ mano mānasaṃ"] = f"{b}་རྣམ་པར་ཤེས་པའི་ཁམས་སྐྱེས་ཏེ་འགགས་མ་ཐག་ཏུ་སེམས་སྐྱེ་སྟེ། སེམས་དང་ཡིད་དང་ཡིད་ཀྱི་རང་བཞིན"
X["manodhātuyā uppajjitvā niruddhasamanantarā uppajjati cittaṃ mano mānasaṃ"] = "ཡིད་ཀྱི་ཁམས་སྐྱེས་ཏེ་འགགས་མ་ཐག་ཏུ་སེམས་སྐྱེ་སྟེ། སེམས་དང་ཡིད་དང་ཡིད་ཀྱི་རང་བཞིན"
X["manodhātuyāpi uppajjitvā niruddhasamanantarā uppajjati cittaṃ mano mānasaṃ"] = "ཡིད་ཀྱི་ཁམས་ཀྱང་སྐྱེས་ཏེ་འགགས་མ་ཐག་ཏུ་སེམས་སྐྱེ་སྟེ། སེམས་དང་ཡིད་དང་ཡིད་ཀྱི་རང་བཞིན"
X["tajjāmanoviññāṇadhātu manañca paṭicca dhamme ca uppajjati cittaṃ mano mānasaṃ hadayaṃ paṇḍaraṃ mano manāyatanaṃ manindriyaṃ"] = "དེ་དང་འཚམ་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས་སོ། ཡིད་དང་ཆོས་རྣམས་ལ་བརྟེན་ནས་སེམས་སྐྱེ་སྟེ། སེམས་དང་ཡིད་དང་ཡིད་ཀྱི་རང་བཞིན། སྙིང་། དཀར་བ། ཡིད། ཡིད་ཀྱི་སྐྱེ་མཆེད། ཡིད་ཀྱི་དབང་པོ"
X["viññāṇaṃ viññāṇakkhandho tajjāmanoviññāṇadhātu"] = "རྣམ་པར་ཤེས་པ། རྣམ་པར་ཤེས་པའི་ཕུང་པོ། དེ་དང་འཚམ་པའི་ཡིད་ཀྱི་རྣམ་པར་ཤེས་པའི་ཁམས"

# word lists
LEX = dict(SYN)
LEX.update(table("""
kesā|སྐྲ
lomā|སྤུ
nakhā|སེན་མོ
dantā|སོ
taco|པགས་པ
maṃsaṃ|ཤ
nhāru|རྒྱུས་པ
aṭṭhi|རུས་པ
aṭṭhimiñjaṃ|རྐང་
vakkaṃ|མཁལ་མ
hadayaṃ|སྙིང་
yakanaṃ|མཆིན་པ
kilomakaṃ|གློ་སྐྲན་སྐྱི་མོ
pihakaṃ|མཆེར་པ
papphāsaṃ|གློ་བ
antaṃ|རྒྱུ་མ
antaguṇaṃ|རྒྱུ་ཕྲན
udariyaṃ|ཕོ་བའི་ཟས
karīsaṃ|ཕྱི་ས
ayo|ལྕགས
lohaṃ|ཟངས
tipu|གཤའ་དཀར
sīsaṃ|ཞ་ཉེ
sajjhaṃ|དངུལ
muttā|མུ་ཏིག
maṇi|ནོར་བུ
veḷuriyo|བཻ་ཌཱུརྱ
saṅkho|དུང་
silā|རྡོ་ལེབ
pavāḷaṃ|བྱུ་རུ
rajataṃ|དངུལ་དཀར
jātarūpaṃ|གསེར
lohitaṅko|པདྨ་རཱ་ག
masāragallaṃ|སྤུག
tiṇaṃ|རྩྭ
kaṭṭhaṃ|ཤིང་
sakkharā|གསེག་མ
kaṭhalaṃ|རྫ་དུམ
bhūmi|ས་གཞི
pāsāṇo|རྡོ་བ
pabbato|རི
pittaṃ|མཁྲིས་པ
semhaṃ|བད་ཀན
pubbo|རྣག
lohitaṃ|ཁྲག
sedo|རྔུལ
medo|ཚིལ
assu|མཆི་མ
vasā|ཞག
kheḷo|མཆིལ་མ
siṅghāṇikā|སྣབས
lasikā|ཚིགས་ཆུ
muttaṃ|གཅིན
pattaraso|ལོ་མའི་ཁུ་བ
puppharaso|མེ་ཏོག་གི་ཁུ་བ
phalaraso|འབྲས་བུའི་ཁུ་བ
khīraṃ|འོ་མ
dadhi|ཞོ
sappi|མར་ཞུན
navanītaṃ|མར་གསར
telaṃ|ཏིལ་མར
madhu|སྦྲང་རྩི
phāṇitaṃ|བུ་རམ་ཁུ་བ
yena ca santappati|གང་གིས་དྲོ་བར་བྱེད་པ
yena ca jīrīyati|གང་གིས་རྒ་བར་བྱེད་པ
yena ca pariḍayhati|གང་གིས་ཡོངས་སུ་ཚིག་པར་བྱེད་པ
yena ca asitapītakhāyitasāyitaṃ sammā pariṇāmaṃ gacchati|གང་གིས་ཟོས་པ་དང་འཐུངས་པ་དང་བཅའ་བ་དང་མྱངས་པ་ལེགས་པར་འཇུ་བར་འགྱུར་བ
kaṭṭhaggi|ཤིང་གི་མེ
palālaggi|སོག་མའི་མེ
tiṇaggi|རྩྭའི་མེ
gomayaggi|ལྕི་བའི་མེ
thusaggi|ཕུབ་མའི་མེ
saṅkāraggi|གད་སྙིགས་ཀྱི་མེ
indaggi|དབང་པོའི་མེ
aggisantāpo|མེའི་ཚ་བ
sūriyasantāpo|ཉི་མའི་ཚ་བ
kaṭṭhasannicayasantāpo|ཤིང་ཕུང་གི་ཚ་བ
tiṇasannicayasantāpo|རྩྭ་ཕུང་གི་ཚ་བ
dhaññasannicayasantāpo|འབྲུ་ཕུང་གི་ཚ་བ
bhaṇḍasannicayasantāpo|དངོས་པོའི་ཕུང་པོའི་ཚ་བ
uddhaṅgamā vātā|གྱེན་དུ་རྒྱུ་བའི་རླུང་
adhogamā vātā|ཐུར་དུ་རྒྱུ་བའི་རླུང་
kucchisayā vātā|ལྟོ་བར་གནས་པའི་རླུང་
koṭṭhāsayā vātā|ནང་ཁྲོལ་དུ་གནས་པའི་རླུང་
aṅgamaṅgānusārino vātā|ཡན་ལག་དང་ཉིང་ལག་ཏུ་རྒྱུ་བའི་རླུང་
satthakavātā|མཚོན་ལྟར་གཅོད་པའི་རླུང་
khurakavātā|སྤུ་གྲི་ལྟར་གཅོད་པའི་རླུང་
uppalakavātā|ཨུཏྤལ་ལྟར་གཅོད་པའི་རླུང་
assāso|དབུགས་རྔུབ་པ
passāso|དབུགས་འབྱུང་བ
puratthimā vātā|ཤར་རླུང་
pacchimā vātā|ནུབ་རླུང་
uttarā vātā|བྱང་རླུང་
dakkhiṇā vātā|ལྷོ་རླུང་
sarajā vātā|རྡུལ་དང་བཅས་པའི་རླུང་
arajā vātā|རྡུལ་མེད་པའི་རླུང་
sītā vātā|རླུང་གྲང་མོ
uṇhā vātā|རླུང་དྲོན་མོ
parittā|རླུང་ཆུང་ངུ
parittā vātā|རླུང་ཆུང་ངུ
vātā adhimattā vātā|རླུང་ཆེན་པོ
adhimattā vātā|རླུང་ཆེན་པོ
kāḷavātā|རླུང་ནག
verambhavātā|བེ་རམ་བྷའི་རླུང་
pakkhavātā|གཤོག་པའི་རླུང་
supaṇṇavātā|མཁའ་ལྡིང་གི་རླུང་
tālavaṇṭavātā|ཏཱ་ལའི་ལོ་མའི་གཡབ་རླུང་
vidhūpanavātā|རླུང་གཡབ་ཀྱི་རླུང་
kaṇṇacchiddaṃ|རྣ་བའི་བུ་ག
nāsacchiddaṃ|སྣའི་བུ་ག
mukhadvāraṃ|ཁའི་སྒོ
yena ca asitapītakhāyitasāyitaṃ ajjhoharati|གང་གིས་ཟོས་པ་དང་འཐུངས་པ་དང་བཅའ་བ་དང་མྱངས་པ་མིད་པ
yattha ca asitapītakhāyitasāyitaṃ santiṭṭhati|གང་དུ་ཟོས་པ་དང་འཐུངས་པ་དང་བཅའ་བ་དང་མྱངས་པ་གནས་པ
yena ca asitapītakhāyitasāyitaṃ adhobhāgaṃ nikkhamati|གང་ནས་ཟོས་པ་དང་འཐུངས་པ་དང་བཅའ་བ་དང་མྱངས་པ་འོག་ཏུ་འབྱུང་བ
yaṃ aññāṇaṃ|མི་ཤེས་པ་གང་
asaṅgāhaṇā|ཡང་དག་པར་མི་འཛིན་པ
apariyogāhaṇā|གཏིང་དཔོགས་པར་མི་བྱེད་པ
avijjānusayo|མ་རིག་པའི་བག་ལ་ཉལ
avijjāpariyuṭṭhānaṃ|མ་རིག་པའི་ཀུན་ནས་ལྡང་བ
avijjālaṅgī|མ་རིག་པའི་སྒོ་གཏན
moho akusalamūlaṃ|གཏི་མུག་མི་དགེ་བའི་རྩ་བ
virodho|འཁོན་པ
caṇḍikkaṃ|གཏུམ་པ
asuropo|ཚིག་རྩུབ
anattamanatā cittassa|སེམས་མི་དགའ་བ
cittassa byāpatti|སེམས་ཀྱི་གནོད་པ
cittassa|སེམས་ཀྱི
cetaso abhiniropanā|སེམས་མངོན་པར་འགོད་པ
"""))
_read = reader(LEX)


def translate(s):
    return _read(s)

X["pattaraso puppharaso phalaraso khīraṃ dadhi sappi navanītaṃ telaṃ madhu phāṇitaṃ bhummāni vā udakāni antalikkhāni vā"] = "ལོ་མའི་ཁུ་བ། མེ་ཏོག་གི་ཁུ་བ། འབྲས་བུའི་ཁུ་བ། འོ་མ། ཞོ། མར་ཞུན། མར་གསར། ཏིལ་མར། སྦྲང་རྩི། བུ་རམ་ཁུ་བ། ས་སྟེང་གི་ཆུའམ་བར་སྣང་གི་ཆུའམ"
X["kucchisayā vātā koṭṭhāsayā vātā aṅgamaṅgānusārino vātā satthakavātā khurakavātā uppalakavātā assāso passāso iti vā"] = "ལྟོ་བར་གནས་པའི་རླུང་། ནང་ཁྲོལ་དུ་གནས་པའི་རླུང་། ཡན་ལག་དང་ཉིང་ལག་ཏུ་རྒྱུ་བའི་རླུང་། མཚོན་ལྟར་གཅོད་པའི་རླུང་། སྤུ་གྲི་ལྟར་གཅོད་པའི་རླུང་། ཨུཏྤལ་ལྟར་གཅོད་པའི་རླུང་། དབུགས་རྔུབ་པ། དབུགས་འབྱུང་བ་ཞེས་བྱ་བའམ"
for p, n in [("yo saddo", "སྒྲ"), ("yo gandho", "དྲི"), ("yo raso", "རོ")]:
    X[f"{p} catunnaṃ mahābhūtānaṃ upādāya anidassano sappaṭigho"] = f"{n}་གང་འབྱུང་བ་ཆེན་པོ་བཞི་རྒྱུར་བྱས་པ། བསྟན་དུ་མེད་ཅིང་ཐོགས་པ་དང་བཅས་པ"
