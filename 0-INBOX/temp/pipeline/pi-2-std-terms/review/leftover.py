"""Reviewer: plain words left in std entries whose Pāli key has the term (independent of the draft's own check)."""
import re, sys
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-std-terms/review')
from tb import FILES, load

R = [  # pali regex (on lowercased key), HI plain regex, MR plain regex
    (r'(?<!a)kusal', r'हितकर', r'हितकारक'),
    (r'akusal', r'हानिकर', r'हानिकारक'),
    (r'abyākat', r'अनिर्धारित', r'अनिर्धारित'),
    (r'khandh(?!ar)', r'समूह', r'समूह'),
    (r'vedan', r'अनुभूति', r'अनुभूती'),
    (r'saññ(?!āṇ)', r'पहचान', r'ओळख'),
    (r'saṅkhār', r'रचना', r'रचना'),
    (r'viññāṇ', r'चेतना', r'चेतना'),
    (r'phass', r'संपर्क', r'संपर्क'),
    (r'cetan', r'इराद', r'इराद|हेतुपूर्वक'),
    (r'vitakk', r'आरंभिक', r'आरंभिक'),
    (r'pīti', r'उल्लास', r'उल्हास'),
    (r'upekkh', r'समभाव', r'समभाव'),
    (r'samādhi', r'एकाग्रता', r'एकाग्रता'),
    (r'sati(?!ṃ?\b.*\bsati\b)|satiṃ|sati$', r'सजगता', r'सजगता'),
    (r'vīriy', r'उत्साह', r'उत्साह'),
    (r'indriy', r'क्षमता', r'क्षमता'),
    (r'manasikār', r'मनोयोग', r'मनोयोग'),
    (r'sampajañ', r'स्पष्ट समझ', r'स्पष्ट जाणीव'),
    (r'ottapp', r'डर', r'भीती'),
    (r'abhijjh', r'लालच', r'हव्यास'),
    (r'byāpād', r'दुर्भावना', r'दुर्भावना'),
    (r'mudit[āa]', r'दूसरों के सुख', r'इतरांच्या सुख'),
    (r'samath', r'शांति', r'शांती'),
    (r'vipassan', r'अंतर्दृष्टि', r'अंतर्दृष्टी'),
    (r'vipāk', r'कर्म-फल|कम्म-फल', r'परिणाम'),
    (r'ārammaṇ', r'विषय', r'विषय'),
    (r'āsav', r'मैल', r'मळ'),
    (r'saṃyojan', r'बंधन', r'बंधन'),
    (r'ganth', r'गाँठ', r'गाठ'),
    (r'ogh', r'बाढ़', r'पूर'),
    (r'\byog|yog[āaoe]', r'जकड़न', r'जोखड'),
    (r'nīvaraṇ', r'बाधा', r'अडथळा'),
    (r'upādān', r'आसक्ति', r'धरून'),
    (r'parāmās', r'धारणा', r'धारणा'),
    (r'avijj', r'अज्ञान', r'अज्ञान'),
    (r'vicikicch', r'संशय', r'संशय'),
    (r'uddhacc', r'बेचैनी', r'अस्वस्थता'),
    (r'kukkucc', r'पछतावा', r'पश्चात्ताप'),
    (r'th[iī]n', r'आलस्य', r'आळस'),
    (r'middh', r'तंद्रा', r'सुस्ती'),
    (r'macchar', r'कंजूस', r'कंजूस|कंजुष'),
    (r'paṭigh', r'चिढ़', r'तिटकारा'),
    (r'āyatan', r'क्षेत्र', r'क्षेत्र'),
    (r'dhātu', r'तत्व|तत्त्व', r'तत्व|तत्त्व'),
    (r'paṭicc', r'परस्पर', r'परस्पर'),
    (r'puthujjan', r'साधारण', r'सामान्य'),
    (r'bojjh', r'जागृति', r'जागृती'),
    (r'passaddh', r'प्रशांति', r'प्रशांती'),
    (r'micch', r'ग़लत|गलत', r'चुकीच'),
    (r'satipaṭṭhān', r'सजगता', r'सजगते'),
    (r'padhān', r'प्रयत्न|प्रयास', r'प्रयत्न'),
    (r'iddhi', r'सिद्धि', r'सिद्धी'),
    (r'anupass(?!ati)', r'अवलोकन', r'निरीक्षण'),
    (r'appamaññ', r'असीम', r'अमर्याद'),
    (r'vimutti', r'मुक्ति', r'मुक्ती'),
    (r'vimokkh', r'मुक्ति', r'मुक्ती'),
    (r'samāpatt|samāpann', r'ध्यान-अवस्था', r'ध्यान-प्राप्ती'),
    (r'anusay', r'सुप्त', r'सुप्त'),
    (r'(?<!sam)māna(?!n)|mānā|māno|mānaṃ', r'अहंकार', r'अहंकार'),
    (r'vipariyās|vipallās', r'उलट', r'उलट'),
    (r'(?<!a)vihiṃs', r'(?<!वि)हिंसा', r'(?<!वि)हिंसा'),
    (r'nekkhamm', r'त्याग', r'त्याग'),
    (r'sikkhāpad', r'प्रशिक्षण', r'प्रशिक्षण'),
    (r'paṭisambhid', r'विश्लेषणात्मक', r'विश्लेषणात्मक'),
    (r'samuday', r'उत्पत्ति', r'उत्पत्ती'),
    (r'nirodh', r'\bअंत\b|अंत$|लोप', r'\bअंत\b|अंत$|लोप'),
    (r'dhamm', r'परिघटना|मन के विषय|शिक्षा', r'घटना|मनाच्या विषय|शिकवण'),
    (r'kāmāvacar', r'लोक से', r'लोकाशी'),
    (r'rūpāvacar', r'सूक्ष्म', r'सूक्ष्म'),
    (r'arūpāvacar', r'अभौतिक लोक', r'अभौतिक लोक'),
    (r'(?<!vi)bhav(?!issati|ati|anti|eyy|itv|āmi)', r'अस्तित्व', r'अस्तित्व'),
    (r'sakkāy', r'स्थायी आत्मा', r'स्वत्व'),
    (r'paccavekkh', r'पुनः विचार', r'पुन्हा तपास'),
    (r'lokuttar', r'पलीकड', r'पलीकड'),
    (r'jhān', r'ध्यान-अवस्था', r'ध्यान-प्राप्ती'),
    (r'cittass|citt[aāe]', r'\bमन\b|^मन', r'\bमन\b|^मन'),
]

for lang in ('hi', 'mr'):
    plain, std, p1 = FILES[lang]
    S = load(std)
    for i, k, s, l in S:
        if not k:
            continue
        kl = k.lower()
        for pr, hr, mr in R:
            if re.search(pr, kl):
                pat = hr if lang == 'hi' else mr
                for g, r in s:
                    if re.search(pat, r):
                        print(f'{lang}\t{i}\t{pr}\t{k}\t{g[:60]}\t{r}')
