import sys, re
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6')
import blk
N, o = blk.load('now'); P, _ = blk.load('pi')
CH = [  # name, pali regex, marathi regex
 ('kehici+samp', r'(?<!na )(?<!Na )kehici sampayutt', r'काहींशी सम्प्रयुक्त'),
 ('kehici+vipp', r'(?<!na )(?<!Na )kehici vippayutt', r'काहींपासून विप्रयुक्त'),
 ('kehici+any', r'(?<![Nn]a )kehici', r'काहीं(शी|पासून)'),
 ('na kehici/kāhici', r'[Nn]a (kehici|kāhici)', r'कोणत्याही|कोणताही|कोणतेही|कोणतीही'),
 ('natthi', r'[Nn]atthi', r'कशाशीही नाही'),
 ('khandhasaṅgahena', r'khandhasaṅgahena', r'स्कन्धांच्या संग्रहाने'),
 ('āyatanasaṅgahena', r'āyatanasaṅgahena', r'आयतनांच्या संग्रहाने'),
 ('dhātusaṅgahena', r'dhātusaṅg\w*ena', r'धातूंच्या संग्रहाने'),
 ('pe', r'\bpe\b|…pe…', r'…पे०…|पे०'),
 ('sampayog', r'[Ss]ampayog', r'सम्प्रयोग'),
 ('vippayog', r'[Vv]ippayog', r'विप्रयोग'),
]
tot = {}
for name, pr, mr in CH:
    a = b = 0; bad = []
    for r in o:
        x = len(re.findall(pr, P[r][1])); y = len(re.findall(mr, N[r][1]))
        a += x; b += y
        if x != y: bad.append(f'{r}({x}/{y})')
    print(name, a, b, 'blocks differing:', len(bad), ' '.join(bad[:25]))
