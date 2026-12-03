"""Phrases for the form-sphere, formless and three-plane chapters (1-1-2 to 1-1-4).

A clause is cut into the longest known phrases, which keep the Pali order.
Terms for the paths and kasinas follow the earlier bo- draft.
"""

P = {}
for row in """
yasmiṃ samaye rūpūpapattiyā maggaṃ bhāveti|དུས་གང་གི་ཚེ་གཟུགས་ཁམས་སུ་སྐྱེ་བའི་ལམ་བསྒོམ་པར་བྱེད་དེ
yasmiṃ samaye arūpūpapattiyā maggaṃ bhāveti|དུས་གང་གི་ཚེ་གཟུགས་མེད་ཁམས་སུ་སྐྱེ་བའི་ལམ་བསྒོམ་པར་བྱེད་དེ
yasmiṃ samaye kāmāvacaraṃ kusalaṃ cittaṃ uppannaṃ hoti|དུས་གང་གི་ཚེ་འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའི་སེམས་སྐྱེས་པར་གྱུར་པ
vivicceva kāmehi|འདོད་པ་རྣམས་ལས་དབེན་པ་ཉིད
vivicca akusalehi|མི་དགེ་བ་ལས་དབེན་ཏེ
vivicca akusalehi dhammehi|མི་དགེ་བའི་ཆོས་རྣམས་ལས་དབེན་ཏེ
dhammehi|ཆོས་རྣམས་ལས
savitakkaṃ|རྟོག་པ་དང་བཅས་པ
savicāraṃ|དཔྱོད་པ་དང་བཅས་པ
vivekajaṃ|དབེན་པ་ལས་སྐྱེས་པ
pītisukhaṃ|དགའ་བ་དང་བདེ་བ་ཅན
avitakkaṃ|རྟོག་པ་མེད་པ
avicāraṃ|དཔྱོད་པ་མེད་པ
vicāramattaṃ|དཔྱོད་པ་ཙམ
samādhijaṃ|ཏིང་ངེ་འཛིན་ལས་སྐྱེས་པ
vitakkavicārānaṃ vūpasamā|རྟོག་པ་དང་དཔྱོད་པ་ཉེ་བར་ཞི་བས
ajjhattaṃ sampasādanaṃ|ནང་རབ་ཏུ་དང་བ
cetaso ekodibhāvaṃ|སེམས་རྩེ་གཅིག་ཏུ་གྱུར་པ
cetaso|སེམས་ཀྱི
ekodibhāvaṃ|རྩེ་གཅིག་ཏུ་གྱུར་པ
pītiyā ca virāgā|དགའ་བའི་འདོད་ཆགས་དང་ཡང་བྲལ་བས
upekkhako ca viharati|བཏང་སྙོམས་སུ་ཡང་གནས་ཤིང
upekkhako ca|བཏང་སྙོམས་པ་ཡང་ཡིན་ལ
viharati|གནས་པ
sato ca sampajāno|དྲན་པ་དང་ཤེས་བཞིན་དང་ལྡན་པ
sukhañca kāyena paṭisaṃvedeti|བདེ་བ་ཡང་ལུས་ཀྱིས་མྱོང་བར་བྱེད་པ
yaṃ taṃ ariyā ācikkhanti|འཕགས་པ་རྣམས་ཀྱིས་གང་བརྗོད་པ
upekkhako satimā sukhavihārī"ti|བཏང་སྙོམས་པ་དྲན་པ་དང་ལྡན་པ་བདེ་བར་གནས་པ་ཞེས་པ
sukhassa ca pahānā|བདེ་བ་ཡང་སྤངས་པས
dukkhassa ca pahānā|སྡུག་བསྔལ་ཡང་སྤངས་པས
pubbeva somanassadomanassānaṃ atthaṅgamā|སྔར་ཉིད་དུ་ཡིད་བདེ་བ་དང་ཡིད་མི་བདེ་བ་རྣམས་ནུབ་པས
pubbeva somanassadomanassānaṃ|སྔར་ཉིད་དུ་ཡིད་བདེ་བ་དང་ཡིད་མི་བདེ་བ་རྣམས
atthaṅgamā|ནུབ་པས
adukkhamasukhaṃ|སྡུག་བསྔལ་ཡང་མེད་བདེ་བ་ཡང་མེད་པ
upekkhāsatipārisuddhiṃ|བཏང་སྙོམས་དང་དྲན་པ་ཡོངས་སུ་དག་པ
paṭhamaṃ jhānaṃ|བསམ་གཏན་དང་པོ
dutiyaṃ jhānaṃ|བསམ་གཏན་གཉིས་པ
tatiyaṃ jhānaṃ|བསམ་གཏན་གསུམ་པ
catutthaṃ jhānaṃ|བསམ་གཏན་བཞི་པ
pañcamaṃ jhānaṃ|བསམ་གཏན་ལྔ་པ
upasampajja viharati|ལ་སྙོམས་པར་ཞུགས་ཏེ་གནས་པ
tivaṅgikaṃ jhānaṃ hoti|ཡན་ལག་གསུམ་པའི་བསམ་གཏན་ཡོད
duvaṅgikaṃ jhānaṃ hoti|ཡན་ལག་གཉིས་པའི་བསམ་གཏན་ཡོད
manindriyaṃ hoti|ཡིད་ཀྱི་དབང་པོ་ཡོད
upekkhindriyaṃ hoti|བཏང་སྙོམས་ཀྱི་དབང་པོ་ཡོད
tasmiṃ samaye phasso hoti|དེའི་ཚེ་རེག་པ་ཡོད
dukkhapaṭipadaṃ|ལམ་དཀའ་བ
sukhapaṭipadaṃ|ལམ་བདེ་བ
dandhābhiññaṃ|མངོན་པར་ཤེས་པ་འགོར་བ
khippābhiññaṃ|མངོན་པར་ཤེས་པ་མྱུར་བ
parittaṃ|ཆུང་ངུ
appamāṇaṃ|ཚད་མེད་པ
parittārammaṇaṃ|དམིགས་པ་ཆུང་ངུ
appamāṇārammaṇaṃ|དམིགས་པ་ཚད་མེད་པ
pathavīkasiṇaṃ|ས་དཀྱིལ
āpokasiṇaṃ|ཆུ་དཀྱིལ
tejokasiṇaṃ|མེ་དཀྱིལ
vāyokasiṇaṃ|རླུང་དཀྱིལ
nīlakasiṇaṃ|སྔོན་པོའི་དཀྱིལ
pītakasiṇaṃ|སེར་པོའི་དཀྱིལ
lohitakasiṇaṃ|དམར་པོའི་དཀྱིལ
odātakasiṇaṃ|དཀར་པོའི་དཀྱིལ
catukkanayo|བཞི་ཚན་གྱི་ཚུལ་ལོ
pañcakanayo|ལྔ་ཚན་གྱི་ཚུལ་ལོ
catasso paṭipadā|ལམ་བཞིའོ
cattāri ārammaṇāni|དམིགས་པ་བཞིའོ
dve ārammaṇāni|དམིགས་པ་གཉིས་སོ
soḷasakkhattukaṃ|ལན་བཅུ་དྲུག་པའོ
aṭṭhakasiṇaṃ soḷasakkhattukaṃ|དཀྱིལ་འཁོར་བརྒྱད་ལན་བཅུ་དྲུག་པའོ
aṭṭhakkhattukaṃ|ལན་བརྒྱད་པའོ
idampi aṭṭhakkhattukaṃ|འདི་ཡང་ལན་བརྒྱད་པའོ
aparampi aṭṭhakkhattukaṃ|གཞན་ཡང་ལན་བརྒྱད་པའོ
imānipi abhibhāyatanāni soḷasakkhattukāni|ཟིལ་གྱིས་གནོན་པའི་སྐྱེ་མཆེད་འདི་དག་ཀྱང་ལན་བཅུ་དྲུག་པའོ
imānipi tīṇi vimokkhāni soḷasakkhattukāni|རྣམ་པར་ཐར་པ་གསུམ་པོ་འདི་དག་ཀྱང་ལན་བཅུ་དྲུག་པའོ
cattāri brahmavihārajhānāni soḷasakkhattukāni|ཚངས་པའི་གནས་པའི་བསམ་གཏན་བཞི་ལན་བཅུ་དྲུག་པའོ
asubhajhānaṃ soḷasakkhattukaṃ|མི་སྡུག་པའི་བསམ་གཏན་ལན་བཅུ་དྲུག་པའོ
cattāri arūpajhānāni soḷasakkhattukāni|གཟུགས་མེད་པའི་བསམ་གཏན་བཞི་ལན་བཅུ་དྲུག་པའོ
rūpāvacarakusalaṃ|གཟུགས་ན་སྤྱོད་པའི་དགེ་བའོ
arūpāvacarakusalaṃ|གཟུགས་མེད་པ་ན་སྤྱོད་པའི་དགེ་བའོ
kāmāvacarakusalaṃ|འདོད་པ་ན་སྤྱོད་པའི་དགེ་བའོ
ajjhattaṃ arūpasaññī|ནང་གཟུགས་མེད་པའི་འདུ་ཤེས་དང་ལྡན་པས
bahiddhā rūpāni passati|ཕྱི་རོལ་གྱི་གཟུགས་རྣམས་མཐོང་བ
bahiddhā rūpāni|ཕྱི་རོལ་གྱི་གཟུགས་རྣམས
bahiddhā|ཕྱི་རོལ་གྱི
rūpāni passati|གཟུགས་རྣམས་མཐོང་བ
passati|མཐོང་བ
parittāni|ཆུང་ངུ་རྣམས
appamāṇāni|ཚད་མེད་པ་རྣམས
suvaṇṇadubbaṇṇāni|ཁ་དོག་བཟང་བ་དང་ངན་པ་རྣམས
tāni abhibhuyya jānāmi passāmīti|དེ་དག་ཟིལ་གྱིས་མནན་ནས་ཤེས་སོ་མཐོང་ངོ་སྙམ་པའི་འདུ་ཤེས་དང་ལྡན་པས
nīlāni nīlavaṇṇāni nīlanidassanāni nīlanibhāsāni|སྔོན་པོ། ཁ་དོག་སྔོན་པོ། སྔོན་པོར་སྣང་བ། སྔོན་པོའི་འོད་ཅན
pītāni pītavaṇṇāni|སེར་པོ། ཁ་དོག་སེར་པོ
pītanidassanāni pītanibhāsāni|སེར་པོར་སྣང་བ། སེར་པོའི་འོད་ཅན
lohitakāni lohitakavaṇṇāni lohitakanidassanāni lohitakanibhāsāni|དམར་པོ། ཁ་དོག་དམར་པོ། དམར་པོར་སྣང་བ། དམར་པོའི་འོད་ཅན
odātāni odātavaṇṇāni odātanidassanāni odātanibhāsāni|དཀར་པོ། ཁ་དོག་དཀར་པོ། དཀར་པོར་སྣང་བ། དཀར་པོའི་འོད་ཅན
rūpī rūpāni passati|གཟུགས་ཅན་གྱིས་གཟུགས་རྣམས་མཐོང་བ
subhanti|སྡུག་པ་སྙམ་དུ་མོས་པ
mettāsahagataṃ|བྱམས་པ་དང་ལྷན་ཅིག་པ
karuṇāsahagataṃ|སྙིང་རྗེ་དང་ལྷན་ཅིག་པ
muditāsahagataṃ|དགའ་བ་དང་ལྷན་ཅིག་པ
upekkhāsahagataṃ|བཏང་སྙོམས་དང་ལྷན་ཅིག་པ
somanassasahagataṃ|ཡིད་བདེ་བ་དང་ལྷན་ཅིག་པ
ñāṇasampayuttaṃ|ཡེ་ཤེས་དང་ལྡན་པ
ñāṇavippayuttaṃ|ཡེ་ཤེས་དང་མི་ལྡན་པ
sasaṅkhārena|འདུ་བྱེད་དང་བཅས་པ
uddhumātakasaññāsahagataṃ|རོ་བམ་པའི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
vinīlakasaññāsahagataṃ|རོ་རྣམ་པར་བསྔོས་པའི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
vipubbakasaññāsahagataṃ|རོ་རྣམ་པར་རྣགས་པའི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
vicchiddakasaññāsahagataṃ|རོ་རྣམ་པར་གས་པའི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
vikkhāyitakasaññāsahagataṃ|རོ་རྣམ་པར་ཟོས་པའི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
vikkhittakasaññāsahagataṃ|རོ་རྣམ་པར་འཐོར་བའི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
hatavikkhittakasaññāsahagataṃ|རོ་བཅོམ་ཞིང་རྣམ་པར་འཐོར་བའི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
lohitakasaññāsahagataṃ|རོ་དམར་པོའི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
puḷavakasaññāsahagataṃ|རོ་འབུས་གང་བའི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
aṭṭhikasaññāsahagataṃ|རུས་གོང་གི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
sabbaso|རྣམ་པ་ཐམས་ཅད་དུ
rūpasaññānaṃ samatikkamā|གཟུགས་ཀྱི་འདུ་ཤེས་རྣམས་ལས་འདས་པས
paṭighasaññānaṃ atthaṅgamā|ཐོགས་པའི་འདུ་ཤེས་རྣམས་ནུབ་པས
nānattasaññānaṃ amanasikārā|ཐ་དད་པའི་འདུ་ཤེས་རྣམས་ཡིད་ལ་མི་བྱེད་པས
ākāsānañcāyatanasaññāsahagataṃ|ནམ་མཁའ་མཐའ་ཡས་སྐྱེ་མཆེད་ཀྱི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
viññāṇañcāyatanasaññāsahagataṃ|རྣམ་ཤེས་མཐའ་ཡས་སྐྱེ་མཆེད་ཀྱི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
ākiñcaññāyatanasaññāsahagataṃ|ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད་ཀྱི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
nevasaññānāsaññāyatanasaññāsahagataṃ|འདུ་ཤེས་མེད་འདུ་ཤེས་མེད་མིན་སྐྱེ་མཆེད་ཀྱི་འདུ་ཤེས་དང་ལྷན་ཅིག་པ
ākāsānañcāyatanaṃ samatikkamma|ནམ་མཁའ་མཐའ་ཡས་སྐྱེ་མཆེད་ལས་འདས་ནས
viññāṇañcāyatanaṃ samatikkamma|རྣམ་ཤེས་མཐའ་ཡས་སྐྱེ་མཆེད་ལས་འདས་ནས
ākiñcaññāyatanaṃ samatikkamma|ཅི་ཡང་མེད་པའི་སྐྱེ་མཆེད་ལས་འདས་ནས
hīnaṃ|དམན་པ
majjhimaṃ|འབྲིང་པོ
paṇītaṃ|གྱ་ནོམ་པ
chandādhipateyyaṃ|འདུན་པའི་བདག་པོ་ཅན
vīriyādhipateyyaṃ|བརྩོན་འགྲུས་ཀྱི་བདག་པོ་ཅན
cittādhipateyyaṃ|སེམས་ཀྱི་བདག་པོ་ཅན
vīmaṃsādhipateyyaṃ|དཔྱོད་པའི་བདག་པོ་ཅན
"upekkhako satimā sukhavihārī"ti|བཏང་སྙོམས་པ་དྲན་པ་དང་ལྡན་པ་བདེ་བར་གནས་པ་ཞེས་པ
""".strip().split("\n"):
    k, v = row.split("|")
    P[k] = v

HEADS = {
    "1-1-2-0": "གཟུགས་ན་སྤྱོད་པའི་དགེ་བ།",
    "1-1-2-1-0": "བཞི་ཚན་གྱི་ཚུལ།",
    "1-1-2-2-0": "ལྔ་ཚན་གྱི་ཚུལ།",
    "1-1-2-3-0": "ལམ་བཞི།",
    "1-1-2-4-0": "དམིགས་པ་བཞི།",
    "1-1-2-5-0": "ལན་བཅུ་དྲུག་པ།",
    "1-1-2-6-0": "དཀྱིལ་འཁོར་བརྒྱད་ལན་བཅུ་དྲུག་པ།",
    "1-1-2-7-0": "ཟིལ་གྱིས་གནོན་པའི་སྐྱེ་མཆེད་ཆུང་ངུ།",
    "1-1-2-8-0": "ལམ་བཞི།",
    "1-1-2-9-0": "དམིགས་པ་གཉིས།",
    "1-1-2-10-0": "ལན་བརྒྱད་པ།",
    "1-1-2-11-0": "འདི་ཡང་ལན་བརྒྱད་པ།",
    "1-1-2-12-0": "ཚད་མེད་པ།",
    "1-1-2-13-0": "ལམ་བཞི།",
    "1-1-2-14-0": "དམིགས་པ་གཉིས།",
    "1-1-2-15-0": "གཞན་ཡང་ལན་བརྒྱད་པ།",
    "1-1-2-16-0": "འདི་ཡང་ལན་བརྒྱད་པ།",
    "1-1-2-17-0": "རྣམ་པར་ཐར་པ་གསུམ་ལན་བཅུ་དྲུག་པ།",
    "1-1-2-18-0": "ཚངས་པའི་གནས་པའི་བསམ་གཏན་བཞི་ལན་བཅུ་དྲུག་པ།",
    "1-1-2-19-0": "མི་སྡུག་པའི་བསམ་གཏན་ལན་བཅུ་དྲུག་པ།",
    "1-1-3-0": "གཟུགས་མེད་པ་ན་སྤྱོད་པའི་དགེ་བ།",
    "1-1-3-1-0": "གཟུགས་མེད་པའི་བསམ་གཏན་བཞི་ལན་བཅུ་དྲུག་པ།",
    "1-1-4-0": "ས་གསུམ་པའི་དགེ་བ།",
    "1-1-4-1-0": "འདོད་པ་ན་སྤྱོད་པའི་དགེ་བ།",
    "1-1-4-2-0": "གཟུགས་ན་སྤྱོད་པའི་དགེ་བ།",
    "1-1-4-3-0": "གཟུགས་མེད་པ་ན་སྤྱོད་པའི་དགེ་བ།",
}


def phrased(clause_text):
    """Join the longest known phrases of a clause, or None if any part is unknown."""
    parts = clause_text.lower().split()
    out, i = [], 0
    while i < len(parts):
        for j in range(len(parts), i, -1):
            key = " ".join(parts[i:j])
            if key in P:
                # "upasampajja viharati" attaches to the jhana named just before it
                if key == "upasampajja viharati":
                    if out and out[-1].startswith("བསམ་གཏན་"):
                        out[-1] += "་" + P[key]
                    else:
                        out.append("སྙོམས་པར་ཞུགས་ཏེ་གནས་པ")
                else:
                    out.append(P[key])
                i = j
                break
        else:
            return None
    return out
