"""Fill inv-pi-4-<hi|mr>.tsv (lemma, other, same, reason, footnote), row by row in reading order (2026-12-08).
other None = the same as the lemma in every ༼…༽ group. ^4-107: the translation puts d37 before d36 (word order), so
rows 36 and 37 take each other's Pāli keys (as Burmese).
Kept in the track (same = no): Pāli d2, d13, d15, d24, d27, d30, d68, d69, d71, d73, d92 (the same as English and
Russian). lobsangshakya's approved split (2026-12-06) kept d13, d15, d27, d30, d35, d57, d68, d69, d72, d73, d76, d80,
d81, d87, d89: see the reason of each row that differs.
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/pi-4-hi-mr-variants/fill.py"""
import csv
import re
from pathlib import Path

H = Path(__file__).resolve().parent
SAME = "spelling or grammar only; reads the same"
EN = "kept, as English and Russian"
LOB = "lobsangshakya kept it (approved split 2026-12-06); dropped here as English, Russian and Burmese: "
ADD = "kept as English and Russian; the inline note called it spelling only: "

# per row: (lemma, other, same, reason, footnote) ; footnote "" when the row has no f key
HI = [
    ("एकाकी बुद्ध", None, "yes", SAME, ""),
    ("अर्हत्-पद के फल के साक्षात्कार", "अर्हत्-पद", "no", ADD + "arahattāya «for arahantship» for «for realizing the fruit of arahantship»", ""),
    ("बराबरी की होड़ करने वाला", None, "yes", SAME, ""),
    ("गोद जैसी प्रज्ञा वाला", None, "yes", SAME, ""),
    ("आदर करके", None, "yes", SAME, ""),
    ("पूरा पालन करता है", None, "yes", SAME, ""),
    ("थोड़े दोषों वाला", None, "yes", SAME, "अंगुत्तर निकाय 4.135"),
    ("विस्तार से समझाने पर जानने वाला", None, "yes", SAME, "अंगुत्तर निकाय 4.133"),
    ("बैलों जैसे", None, "yes", SAME, ""),
    ("शीतल", None, "yes", SAME, ""),
    ("उस पार पहुँचा हुआ", None, "yes", SAME, ""),
    ("दोष करता है", None, "yes", SAME, ""),
    ("बलों", "फलों", "no", EN + "; phalesu «fruits» for balesu «powers»", ""),
    ("फिर न आने वाला", None, "yes", SAME, "अंगुत्तर निकाय 4.171"),
    ("लौटने वाला", "स्रोतापन्न और सकृदागामी", "no", EN + "; sotāpannasakadāgāmī for āgāmī", ""),
    ("छूकर", None, "yes", SAME, ""),
    ("प्रज्ञावान", None, "yes", SAME, ""),
    ("सम्बोधि की ओर अग्रसर", None, "yes", SAME, ""),
    ("मृत्यु", None, "yes", SAME, ""),
    ("द्वेष करना, द्वेष से भरा होना", None, "yes", SAME, ""),
    ("मन में जमाए रखना", None, "yes", SAME, "विस्तृत विश्लेषण 891"),
    ("नीचा दिखाने के भाव से भरा होना", None, "yes", SAME, ""),
    ("जलन, जलना", None, "yes", SAME, "विस्तृत विश्लेषण 893"),
    ("कुटिलता, कुटिल व्यवहार", "कठोरता, कठोर व्यवहार", "no", ADD + "kakkhaḷatā kakkhaḷiyaṃ «hardness» for kakkaratā kakkariyaṃ «scheming»",
     "“विस्तृत विश्लेषण” के “छोटे विषयों का विश्लेषण” में दो-दो प्रकारों की व्याख्या में भी इसी प्रकार है।"),
    ("न समेटना, गहराई में न उतरना", None, "yes", SAME, ""),
    ("अच्छे और बुरे ढंग से किए गए", None, "yes", SAME, ""),
    ("सम्यक मार्ग पर पहुँचे हुए", "एकजुट", "no", EN + "; samaggatā «united» for sammaggatā «gone rightly»", ""),
    ("उलटी पकड़", None, "yes", SAME, "इस शब्द के सही रूप पर विचार करना चाहिए।"),
    ("एकाकी बुद्ध", None, "yes", SAME, ""),
    ("संतुष्ट करने वाले भी", "संतुष्ट करने वाले भी, ऐसे व्यक्ति को “संतुष्ट” कहा जाता है", "no", EN + "; the Sinhala edition adds a sentence", ""),
    ("ठीक ऐसे ही", None, "yes", SAME, ""),
    ("आओ भले", None, "yes", SAME, "मज्झिम निकाय 1.440; अंगुत्तर निकाय 3.28"),
    ("अकड़ जाता है", None, "yes", SAME, "अंगुत्तर निकाय 3.25"),
    ("ठीकरे", None, "yes", SAME, "ठीकरे से (अट्ठकथा) अंगुत्तर निकाय 3.25"),
    ("रिसने लगता है", None, "yes", LOB + "assavati «flows» for āsavaṃ deti «oozes», the same in Hindi", ""),
    ("धम्म सुनने के लिए", None, "yes", SAME + " (Pāli d37, before d36 in Hindi word order)", ""),
    ("जाता है", None, "yes", SAME + " (Pāli d36: gantā / gato / gantvā)", ""),
    ("उलटा", None, "yes", SAME, "अंगुत्तर निकाय 3.30"),
    ("तिल, चावल", None, "yes", SAME, "अंगुत्तर निकाय 3.30"),
    ("धरती", None, "yes", SAME, ""),
    ("मेल बनाए ही रखता है", None, "yes", SAME + " (-meva / ceva; Burmese keeps d41 to d43, English and Russian drop them)", "अंगुत्तर निकाय 3.133"),
    ("जुड़ा ही रहता है", None, "yes", SAME, "अंगुत्तर निकाय 3.133"),
    ("प्रसन्नता से ही पेश आता है", None, "yes", SAME, "अंगुत्तर निकाय 3.133"),
    ("जिन लोगों से वह", None, "yes", SAME, "अंगुत्तर निकाय 3.100"),
    ("स्वीकार करता है", None, "yes", SAME, "पर यह रूपसिद्धि की टीका से मेल खाता है।"),
    ("चलती रहेगी", None, "yes", SAME, "अंगुत्तर निकाय 3.26"),
    ("सिखाता है", None, "yes", SAME, ""),
    ("", None, "yes", "the Pāli's own bracket supplies pisuṇāvāco, which the Hindi already says", "चुगली करने वाला"),
    ("कठोर बातें बोलने वाला", None, "yes", SAME, "दीघ निकाय 3.115"),
    ("मिथ्या दृष्टि", None, "yes", SAME, ""),
    ("सम्यक दृष्टि", None, "yes", SAME, ""),
    ("सटीक उत्तर देने वाला", None, "yes", SAME, "अंगुत्तर निकाय 4.132"),
    ("", None, "yes", "the Pāli's own bracket supplies pakkavaṇṇī, which the Hindi already says", "कच्चा पर पका दिखने वाला"),
    ("पका पर कच्चा दिखने वाला", None, "yes", SAME, "अंगुत्तर निकाय 4.105"),
    ("अंग सिकोड़ना", None, "yes", SAME, ""),
    ("बैल", None, "yes", SAME, ""),
    ("अपनी गायों के प्रति उग्र", None, "yes", SAME, "अंगुत्तर निकाय 4.108"),
    ("विषैले साँप", None, "yes", SAME, ""),
    ("क्रोध नहीं", None, "yes", LOB + "neva kho / naheva kho, emphasis only", "अंगुत्तर निकाय 4.110"),
    ("दूसरों द्वारा रचे गए भोगों पर अधिकार रखने वाले देवताओं", None, "yes", SAME, ""),
    ("बाँस का काम करने वाले के कुल में", None, "yes", SAME, ""),
    ("दरिद्र", None, "yes", SAME, "अंगुत्तर निकाय देखें।"),
    ("यश-वर्णन", None, "yes", SAME, ""),
    ("हाथ चाटकर खाने वाला होता है", None, "yes", SAME, ""),
    ("टोकरी के मुँह से", None, "yes", SAME, "मज्झिम निकाय 2.7"),
    ("दो दिन में एक बार", None, "yes", SAME, ""),
    ("उल्लू के पंख", None, "yes", SAME, ""),
    ("शाम सहित दिन में तीन बार", None, "yes", SAME, "मज्झिम निकाय 2.7"),
    ("राज्याभिषिक्त", None, "yes", SAME, ""),
    ("सभा-भवन", "विश्राम-भवन ; यज्ञशाला", "no", EN + "; Thai santāgāraṃ «rest-house», Sinhala yaññāgāraṃ «sacrificial hall»", ""),
    ("खुरदरा मृगचर्म", "खुरों सहित मृगचर्म", "no", EN + "; khurājinaṃ «hide with the hooves»", ""),
    ("पीठ खुजलाते हुए", None, "yes", SAME, ""),
    ("(यज्ञ के लिए इतने घोड़े मारे जाएँ)", "( )", "no", ADD + "the clause is missing in the Sinhala copy (the note's remark on the Kandaraka Sutta is not in the Pāli durchen)", ""),
    ("बिछाने के लिए इतनी कुश घास काटी जाए”", None, "yes", LOB + "parihiṃsa- / barihisa- read as a spelling variant (English and Russian flag it); ⚑ two people could decide this differently", "मज्झिम निकाय 2.9"),
    ("उससे दूर रहकर जीने वाला", "उसका आचरण न करने वाला", "no", EN + "; anācārī «not engaging in it» for ārācārī «living apart»", ""),
    ("रिश्वत, ठगी, छल और कुटिल चालों", None, "yes", SAME, ""),
    ("", None, "", "a reference: kept in the track copy as English", "देखें: मज्झिम निकाय 2, कन्दरक सुत्त; और अंगुत्तर निकाय 1, अत्तन्तप सुत्त।"),
    ("स्त्यान और मिद्ध", None, "yes", SAME, ""),
    ("धम्म समझकर धम्म के अनुरूप आचरण", None, "yes", LOB + "the main text negates the whole phrase (na atthamaññāya dhammamaññāya … hoti), the Thai and Cambodian readings negate each part: the same meaning", ""),
    ("दोष से उत्पन्न", None, "yes", SAME, "अंगुत्तर निकाय 5.142"),
    ("यह", None, "yes", SAME, "अंगुत्तर निकाय 5.141"),
    ("टिकता नहीं", None, "yes", SAME, "अंगुत्तर निकाय 5.141"),
    ("युद्ध का शोर सुनकर ही", None, "yes", LOB + "ussādana- / ussāraṇa- «uproar», the same in Hindi (शोर / कोलाहल)", "अंगुत्तर निकाय 5.141"),
    ("पवित्र जीवन को बनाए नहीं रख पाता", None, "yes", LOB + "santānetuṃ / sandhāretuṃ «keep up / sustain», the same in Hindi", "अंगुत्तर निकाय 5.75"),
    ("प्रकट करके", None, "yes", SAME, ""),
    ("स्वयं", None, "yes", SAME, ""),
    ("", None, "yes", "a reading from the commentary that reads the same (laughs / smiles); dropped from the track as English", "मुस्कुराती है (अट्ठकथा) अंगुत्तर निकाय 5.75"),
    ("कम इच्छाओं", None, "yes", SAME, "अंगुत्तर निकाय 5.181"),
    ("बस इतने की ही ज़रूरत के भाव", None, "yes", SAME, ""),
    ("प्रमुख", None, "yes", LOB + "mokkho can also mean «chief» (from mukha), the same as pāmokkho; ⚑ lobsangshakya read it as «free»", ""),
    ("मक्खन", None, "yes", SAME, ""),
    ("दुःख का अंत करता है", None, "yes", LOB + "dukkhassantaṃ karoti / dukkhassantakaro hoti, the same in Hindi", "आगे भी इसी प्रकार।"),
    ("अच्छी", None, "yes", SAME, "तीनों स्थानों पर भी इसी प्रकार।"),
    ("वीर्य", None, "yes", SAME, ""),
    ("अर्हत्-पद के फल के साक्षात्कार", "अर्हत्-पद", "no", ADD + "arahattāya for arahattaphalasacchikiriyāya (as d2)", "अंगुत्तर निकाय 8.59"),
]

MR = [
    ("एकट्याने जागृत झालेले बुद्ध", None, "yes", SAME, ""),
    ("अर्हतपदाचे फळ प्रत्यक्ष अनुभवण्याच्या", "अर्हतपदाच्या", "no", ADD + "arahattāya «for arahantship» for «for realizing the fruit of arahantship»", ""),
    ("बरोबरीची चढाओढ करणारा", None, "yes", SAME, ""),
    ("मांडीसारखी प्रज्ञा असलेली", None, "yes", SAME, ""),
    ("मान देऊन", None, "yes", SAME, ""),
    ("पूर्णपणे पाळते", None, "yes", SAME, ""),
    ("थोडे दोष असलेला", None, "yes", SAME, "अंगुत्तर निकाय 4.135"),
    ("विस्ताराने सांगितल्यावर जाणणारा", None, "yes", SAME, "अंगुत्तर निकाय 4.133"),
    ("बैलांसारख्या", None, "yes", SAME, ""),
    ("शीतल", None, "yes", SAME, ""),
    ("पैलतीराला पोहोचलेला", None, "yes", SAME, ""),
    ("नियमभंग करते", None, "yes", SAME, ""),
    ("सामर्थ्यांवर", "फळांवर", "no", EN + "; phalesu «fruits» for balesu «powers»", ""),
    ("परत न येणारी", None, "yes", SAME, "अंगुत्तर निकाय 4.171"),
    ("परत येणारी", "स्रोतापन्न आणि एकदा परतणारी", "no", EN + "; sotāpannasakadāgāmī for āgāmī", ""),
    ("स्पर्श करून", None, "yes", SAME, ""),
    ("प्रज्ञावान", None, "yes", SAME, ""),
    ("पूर्ण जागृतीकडे जाणारी", None, "yes", SAME, ""),
    ("मृत्यूच्या जवळ आल्यावर", None, "yes", SAME, ""),
    ("द्वेष करणे, द्वेषाने भरलेपण", None, "yes", SAME, ""),
    ("मनात रुजवून ठेवणे", None, "yes", SAME, "विश्लेषण 891"),
    ("गुण कमी लेखण्याची कृती, गुण कमी लेखण्याचा भाव", None, "yes", SAME, ""),
    ("असूया, असूया करणे", None, "yes", SAME, "विश्लेषण 893"),
    ("कुटिलपणा, कुटिल वागणूक", "कठोरपणा, कठोर वागणूक", "no", ADD + "kakkhaḷatā kakkhaḷiyaṃ «hardness» for kakkaratā kakkariyaṃ «scheming»",
     "“विश्लेषण” ग्रंथाच्या लहान विषयांच्या विभागातील दोन-दोन प्रकारांच्या स्पष्टीकरणातही असेच आहे."),
    ("नीट न पकडणे, खोलात न शिरणे", None, "yes", SAME, ""),
    ("चांगल्या आणि वाईट रीतीने केलेल्या", None, "yes", SAME, ""),
    ("सम्यक मार्गाने गेलेले", "एकजूट असलेले", "no", EN + "; samaggatā «united» for sammaggatā «gone rightly»", ""),
    ("उलटी पकड", None, "yes", SAME, "या शब्दाचे योग्य रूप विचारात घ्यावे."),
    ("एकट्याने जागृत झालेले बुद्ध", None, "yes", SAME, ""),
    ("तृप्त करणारेही असतात", "तृप्त करणारेही असतात, या व्यक्तीला “तृप्त” म्हणतात", "no", EN + "; the Sinhala edition adds a sentence", ""),
    ("त्याचप्रमाणे", None, "yes", SAME, ""),
    ("ये रे", None, "yes", SAME, "मज्झिम निकाय 1.440; अंगुत्तर निकाय 3.28"),
    ("हटून बसते", None, "yes", SAME, "अंगुत्तर निकाय 3.25"),
    ("खापरीने", None, "yes", SAME, "खापरीने (अट्ठकथा) अंगुत्तर निकाय 3.25"),
    ("पू वाहतो", None, "yes", LOB + "assavati «flows» for āsavaṃ deti «oozes», the same in Marathi", ""),
    ("धम्म ऐकण्यासाठी", None, "yes", SAME + " (Pāli d37, before d36 in Marathi word order)", ""),
    ("जाणारी", None, "yes", SAME + " (Pāli d36: gantā / gato / gantvā)", ""),
    ("पालथा घातलेल्या घड्यावर", None, "yes", SAME, "अंगुत्तर निकाय 3.30"),
    ("तीळ, तांदूळ", None, "yes", SAME, "अंगुत्तर निकाय 3.30"),
    ("जमिनीवरची", None, "yes", SAME, ""),
    ("मिळूनमिसळूनच राहते", None, "yes", SAME + " (-meva / ceva; Burmese keeps d41 to d43, English and Russian drop them)", "अंगुत्तर निकाय 3.133"),
    ("जुळवून घेतेच", None, "yes", SAME, "अंगुत्तर निकाय 3.133"),
    ("प्रसन्नतेनेच वागते", None, "yes", SAME, "अंगुत्तर निकाय 3.133"),
    ("ज्यांच्याकडून तो", None, "yes", SAME, "अंगुत्तर निकाय 3.100"),
    ("स्वीकारतो", None, "yes", SAME, "पण हे “रूपसिद्धी”च्या टीकेशी जुळते."),
    ("पुढे चालू राहील", None, "yes", SAME, "अंगुत्तर निकाय 3.26"),
    ("मांडतो", None, "yes", SAME, ""),
    ("", None, "yes", "the Pāli's own bracket supplies pisuṇāvāco, which the Marathi already says", "चहाडी करणारा"),
    ("कठोर बोलते", None, "yes", SAME, "दीघ निकाय 3.115"),
    ("मिथ्या दृष्टीची", None, "yes", SAME, ""),
    ("सम्यक दृष्टीची", None, "yes", SAME, ""),
    ("मुद्देसूद उत्तर देतो", None, "yes", SAME, "अंगुत्तर निकाय 4.132"),
    ("", None, "yes", "the Pāli's own bracket supplies pakkavaṇṇī, which the Marathi already says", "कच्चा पण पिकलेला दिसणारा"),
    ("पिकलेला पण कच्चा दिसणारा", None, "yes", SAME, "अंगुत्तर निकाय 4.105"),
    ("अवयव आखडणे", None, "yes", SAME, ""),
    ("बैल", None, "yes", SAME, ""),
    ("आपल्या कळपासाठी उग्र", None, "yes", SAME, "अंगुत्तर निकाय 4.108"),
    ("विषारी साप", None, "yes", SAME, ""),
    ("रागावत नाही", None, "yes", LOB + "neva kho / naheva kho, emphasis only", "अंगुत्तर निकाय 4.110"),
    ("दुसऱ्यांनी निर्माण केलेल्या भोगांवर सत्ता गाजवणाऱ्या देवांपासून", None, "yes", SAME, ""),
    ("बांबूकाम करणाऱ्यांच्या कुळात", None, "yes", SAME, ""),
    ("दरिद्री", None, "yes", SAME, "पाहा: अंगुत्तर निकाय."),
    ("दुसऱ्यांनी केलेल्या गौरवामुळे", None, "yes", SAME, ""),
    ("हात चाटून खाणारी असते", None, "yes", SAME, ""),
    ("टोपलीच्या तोंडातून", None, "yes", SAME, "मज्झिम निकाय 2.7"),
    ("दोन दिवसांनी", None, "yes", SAME, ""),
    ("घुबडाच्या पिसांचे वस्त्रही", None, "yes", SAME, ""),
    ("संध्याकाळसह दिवसातून तीन वेळा", None, "yes", SAME, "मज्झिम निकाय 2.7"),
    ("राज्याभिषेक झालेला", None, "yes", SAME, ""),
    ("सभागृह", "विश्रामगृह ; यज्ञशाळा", "no", EN + "; Thai santāgāraṃ «rest-house», Sinhala yaññāgāraṃ «sacrificial hall»", ""),
    ("खरखरीत हरणाचे कातडे", "खुरांसह हरणाचे कातडे", "no", EN + "; khurājinaṃ «hide with the hooves»", ""),
    ("पाठ खाजवत", None, "yes", SAME, ""),
    ("(यज्ञासाठी इतके घोडे मारले जावेत)", "( )", "no", ADD + "the clause is missing in the Sinhala copy (the note's remark on the Kandaraka Sutta is not in the Pāli durchen)", ""),
    ("अंथरण्यासाठी इतके दर्भ कापले जावेत”", None, "yes", LOB + "parihiṃsa- / barihisa- read as a spelling variant (English and Russian flag it); ⚑ two people could decide this differently", "मज्झिम निकाय 2.9"),
    ("त्यापासून दूर राहून जगणारा", "त्याचे आचरण न करणारा", "no", EN + "; anācārī «not engaging in it» for ārācārī «living apart»", ""),
    ("लाचखोरी, ठकवणूक, लबाडी आणि कुटिल डावपेच", None, "yes", SAME, ""),
    ("", None, "", "a reference: kept in the track copy as English", "पाहा: मज्झिम निकाय 2, कन्दरक सुत्त; आणि अंगुत्तर निकाय 1, अत्तन्तप सुत्त."),
    ("स्त्यान आणि मिद्ध", None, "yes", SAME, ""),
    ("धम्म जाणून ती धम्माला अनुसरून आचरण करणारी नसते", None, "yes", LOB + "the main text negates the whole phrase (na atthamaññāya dhammamaññāya … hoti), the Thai and Cambodian readings negate each part: the same meaning", ""),
    ("नियमभंगातून जन्मलेले", None, "yes", SAME, "अंगुत्तर निकाय 5.142"),
    ("ही", None, "yes", SAME, "अंगुत्तर निकाय 5.141"),
    ("धीर धरत नाही", None, "yes", SAME, "अंगुत्तर निकाय 5.141"),
    ("रणकल्लोळ", None, "yes", LOB + "ussādana- / ussāraṇa- «uproar», the same in Marathi (रणकल्लोळ / गोंगाट)", "अंगुत्तर निकाय 5.141"),
    ("पवित्र जीवन टिकवून ठेवू शकत नाही", None, "yes", LOB + "santānetuṃ / sandhāretuṃ «keep up / sustain», the same in Marathi", "अंगुत्तर निकाय 5.75"),
    ("उघड करून", None, "yes", SAME, ""),
    ("स्वतः", None, "yes", SAME, ""),
    ("", None, "yes", "a reading from the commentary that reads the same (laughs / smiles); dropped from the track as English", "स्मित करते (अट्ठकथा) अंगुत्तर निकाय 5.75"),
    ("अल्प इच्छेमुळे", None, "yes", SAME, "अंगुत्तर निकाय 5.181"),
    ("याच गोष्टीची गरज असल्यामुळे", None, "yes", SAME, ""),
    ("प्रमुख", None, "yes", LOB + "mokkho can also mean «chief» (from mukha), the same as pāmokkho; ⚑ lobsangshakya read it as «free»", ""),
    ("लोणी", None, "yes", SAME, ""),
    ("दुःखाचा अंत करते", None, "yes", LOB + "dukkhassantaṃ karoti / dukkhassantakaro hoti, the same in Marathi", "पुढेही अशाच प्रकारे."),
    ("चांगली", None, "yes", SAME, "तिन्ही ठिकाणी असेच."),
    ("वीर्य", None, "yes", SAME, ""),
    ("अर्हतपदाचे फळ प्रत्यक्ष अनुभवण्याच्या", "अर्हतपदाच्या", "no", ADD + "arahattāya for arahattaphalasacchikiriyāya (as d2)", "अंगुत्तर निकाय 8.59"),
]

for lg, data in (("hi", HI), ("mr", MR)):
    p = H / f"inv-pi-4-{lg}.tsv"
    rows = list(csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))
    assert len(rows) == len(data) == 95, (lg, len(rows), len(data))
    # ^4-107: the translation's word order puts d37 first
    a, b = rows[35], rows[36]
    assert a["block"] == b["block"] == "4-107" and a["pali_keys"] == "d36" and b["pali_keys"] == "d37", (a["pali_keys"], b["pali_keys"])
    for col in ("pali_keys", "pali_old_bracket", "pali_defs", "pali_before"):
        a[col], b[col] = b[col], a[col]
    for r, (lem, oth, same, reason, fn) in zip(rows, data):
        keys = r["pali_keys"].split()
        d = [k for k in keys if k[0] == "d"]
        f = [k for k in keys if k[0] == "f"]
        assert bool(fn) == bool(f), (lg, r["block"], keys, fn)
        assert bool(lem) == bool(d), (lg, r["block"], keys, lem)
        n = len(re.findall("༼", r["pali_defs"].split(" || ")[0])) if d else 0
        r["lemma"] = lem
        r["other"] = " ; ".join([lem] * n) if (d and oth is None) else (oth or "")
        if d:
            assert len(r["other"].split(" ; ")) == n, (lg, r["block"], r["other"], n)
        r["same"] = same
        r["reason"] = reason
        r["footnote"] = fn
        assert not re.search("[—–]", lem + r["other"] + fn)
    with open(p, "w", encoding="utf-8", newline="") as fh:
        fh.write("\t".join(rows[0].keys()) + "\n")
        for r in rows:
            fh.write("\t".join(v.replace("\t", " ") for v in r.values()) + "\n")
    kept = [r["pali_keys"].split()[0] for r in rows if r["same"] == "no"]
    print(lg, "rows", len(rows), "kept", kept)
