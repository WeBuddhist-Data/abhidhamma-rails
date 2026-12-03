import sys, re
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6')
import blk
N, o = blk.load('now'); P, _ = blk.load('pi')
def strip(t): return re.sub(r'\[[^\]]*\]', '', t)
CH = [
 ('citta', r'[Cc]itt', r'चित्त'),
 ('mano', r'[Mm]ano|[Mm]ana(?!si)|[Mm]anin|[Mm]and', r'(?<!\S)मन'),
 ('viññāṇa', r'[Vv]iññāṇ', r'विज्ञान'),
 ('cetanā', r'[Cc]etan', r'चेतना'),
 ('cetasika', r'[Cc]etasik', r'चेतसिक'),
 ('phassa', r'[Pp]hass', r'स्पर्श'),
 ('phoṭṭhabba', r'[Pp]hoṭṭhabb', r'स्प्रष्टव्य'),
 ('hetu', r'[Hh]etu|[Hh]etū', r'हेतू|हेतु'),
 ('mūla', r'[Mm]ūl', r'मूळ|मूल'),
 ('paccaya', r'[Pp]accay', r'प्रत्यय'),
 ('āyatana', r'[āĀ]yatan|yatan', r'आयतन'),
 ('dhātu', r'[Dd]hātu|[Dd]hātū', r'धातू|धातु'),
 ('khandha', r'[Kk]handh', r'स्कन्ध'),
 ('saṅgah', r'saṅgah|Saṅgah', r'संग्रह|संगृहीत'),
 ('sampayutt', r'[Ss]ampayutt|[Vv]ippayutt|yutt', r'सम्प्रयुक्त|विप्रयुक्त'),
 ('ārammaṇa', r'[Āā]ramm?aṇ|ārammaṇ', r'आलम्बन'),
 ('vedanā', r'[Vv]edan', r'वेदन'),
 ('saññā', r'[Ss]aññ|saññ', r'संज्ञ'),
 ('saṅkhāra', r'[Ss]aṅkhār|saṅkhār', r'संस्कार'),
 ('indriya', r'indriy|ndriy', r'इन्द्रिय|रिन्द्रिय|तेन्द्रिय'),
 ('bhava', r'[Bb]hav', r'भव'),
]
for name, pr, mr in CH:
    a = b = 0; bad = []
    for r in o:
        x = len(re.findall(pr, strip(P[r][1]))); y = len(re.findall(mr, strip(N[r][1])))
        a += x; b += y
        if x != y: bad.append(f'{r}({x}/{y})')
    print(name, a, b, 'diff blocks', len(bad), ' '.join(bad[:14]))
