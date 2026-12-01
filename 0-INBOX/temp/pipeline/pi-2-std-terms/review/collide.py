"""Reviewer: standard words used in entries whose Pāli key lacks the expected stem (collision candidates)."""
import re, sys
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-std-terms/review')
from tb import FILES, load

W = [  # word regex (rendering), pali stems allowed (regex on lowercased key)
    (r'(?<!वि)(?<!अ)वेदना', r'vedan|vedi|vedayi'),
    (r'अनुभव', r'vedayi|anubhav|paṭisaṃved'),
    (r'(?<![ा-ौ])विज्ञान', r'viññāṇ|viññeyy|vijān|viññā'),
    (r'(?<!सं)(?<!मानसिक )चेतना(?! से रहित)', r'cetan|cetay'),
    (r'संचेतना', r'sañcetan'),
    (r'स्कन्ध', r'khandh'),
    (r'पुंज', r'khandh|rāsi|puñj'),
    (r'आयतन', r'āyatan|ayatan'),
    (r'धातु|धातू', r'dhātu'),
    (r'हेतु|हेतू', r'hetu|hetū'),
    (r'प्रत्यय', r'paccay'),
    (r'चित्त', r'citt|ceto|cetas'),
    (r'प्रज्ञा', r'paññ'),
    (r'(?<!वि)(?<!प्र)(?<!सं)ज्ञान', r'ñāṇ|ñāṇ|jān|ñāt|vijj|ñeyy'),
    (r'विद्या', r'vijj'),
    (r'निरोध', r'nirodh|nirujjh'),
    (r'निर्वाण', r'nibbān|nibbut'),
    (r'समुदय', r'samuday'),
    (r'उत्पत्ति|उत्पत्ती', r'uppād|uppatt|samuday|pabhav|nibbatt|abhinibbatt|jāti|sañjāti|okkant|pātubhāv|upapatt|samudāgam'),
    (r'तृष्णा', r'taṇh'),
    (r'(?<!अनु)राग', r'rāg'),
    (r'लोभ', r'lobh|lubbh'),
    (r'स्मृति|स्मृती', r'sati|sato|sarat|anussat|saraṇ'),
    (r'समाधि|समाधी', r'samādh'),
    (r'एकाग्रता', r'ekagg'),
    (r'स्पर्श', r'phass|phus'),
    (r'स्प्रष्टव्य', r'phoṭṭhabb'),
    (r'संस्कार', r'saṅkhār|saṅkhar'),
    (r'संज्ञा', r'saññ'),
    (r'विपाक', r'vipāk|vipacc'),
    (r'आलम्बन', r'ārammaṇ|ārabbh'),
    (r'कम्म', r'kamm'),
    (r'धम्म', r'dhamm'),
    (r'उपादान', r'upādān|upādiy'),
    (r'मान\b|मान$|मान[ाी]|अतिमान', r'māna|māno|mānā|mānaṃ|mānas|mānāti'),
    (r'अनुशय', r'anusay|anuset'),
    (r'समापत्ति|समापत्ती', r'samāpatt|samāpann|samāpaj'),
    (r'विमुक्ति|विमुक्ती', r'vimutt'),
    (r'विमोक्ष', r'vimokkh'),
    (r'अनुपश्यना', r'anupass'),
    (r'अप्रमाण', r'appamaññ'),
    (r'ऋद्धि|ऋद्धी', r'iddhi'),
    (r'प्रधान', r'padhān|ādhipat|adhipat'),
    (r'वीर्य', r'vīriy'),
    (r'शील', r'sīl'),
    (r'इन्द्रिय', r'indriy|kām'),
    (r'भव', r'bhav'),
    (r'अविद्या', r'avijj'),
    (r'क्लेश', r'kiles|saṃkilis|saṅkiles'),
]

lang = sys.argv[1]
plain, std, p1 = FILES[lang]
for i, k, s, l in load(std):
    if not k:
        continue
    kl = k.lower()
    for wr, pr in W:
        if re.search(pr, kl):
            continue
        for g, r in s:
            if re.search(wr, r):
                print(f'{i}\t{wr[:22]}\t{k}\t{g[:55]}\t{r}')
