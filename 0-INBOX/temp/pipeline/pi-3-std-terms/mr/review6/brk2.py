import sys, re, collections
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6')
import blk
N, o = blk.load('now'); P, _ = blk.load('pi')
R = [('saṅgaha', r'(?<![a-zā])saṅgah(?!it)|Saṅgah(?!it)', 'सङ्गह'), ('asaṅgaha', r'asaṅgah(?!it)', 'असङ्गह'),
     ('saṅgahita', r'(?<![a-zā])saṅgahit|Saṅgahit', 'सङ्गहित'), ('asaṅgahita', r'asaṅgahit', 'असङ्गहित'),
     ('sampayutt', r'[Ss]ampayutt', 'सम्पयुत्त'), ('vippayutt', r'[Vv]ippayutt', 'विप्पयुत्त'),
     ('sampayoga', r'[Ss]ampayog', 'सम्पयोग'), ('vippayoga', r'[Vv]ippayog', 'विप्पयोग'),
     ('sacca', r'[Ss]acc', 'सच्च'), ('paṭiccasamuppāda', r'[Pp]aṭiccasamupp', 'पटिच्चसमुप्पाद'),
     ('saḷāyatana', r'[Ss]aḷāyatan', 'सळायतन'), ('cakkhu', r'[Cc]akkhu(?!ndriy)', 'चक्खु'), ('micchā', r'[Mm]icchā', 'मिच्छा'), ('sammā', r'[Ss]ammā', 'सम्मा')]
ch = collections.OrderedDict()
for r in o: ch.setdefault(N[r][0], []).append(r)
for f, rs in ch.items():
    out = []
    for name, prx, br in R:
        pal = [r for r in rs if not r.endswith('-0') and re.search(prx, re.sub(r'\[[^\]]*\]', '', P[r][1]))]
        brs = [r for r in rs if '(' + br + ')' in N[r][1]]
        if (pal and len(brs) != 1) or (brs and not pal) or (pal and brs and brs[0] != pal[0]):
            out.append(f'{name}: pali_first={pal[0] if pal else None} n_pali={len(pal)} bracket_at={brs}')
    if out: print('##', f); [print('   ', x) for x in out]
