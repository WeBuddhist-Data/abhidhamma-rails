# review6: distinctions. Lines where the Marathi term occurs but the line's Pāli lacks the matching Pāli stem (and the
# reverse, for a few). usage: dist.py
import sys, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from blk import load
N, order = load('now'); P, _ = load('pali')
T = [('एकाग्रता', r'एकाग्रत', r'ekaggat'), ('समाधी', r'समाध|समाहित', r'samādh|samāhit|samādah'),
     ('स्प्रष्टव्य', r'स्प्रष्टव्य', r'phoṭṭhabb'), ('स्पर्श', r'स्पर्श', r'phass|phusa|phuṭṭh'),
     ('विज्ञान', r'विज्ञान', r'viññāṇ|viññāy|viññey|viññāt'), ('चेतना', r'(?<![ऀ-ॿ])चेतन', r'cetan|sañcetan'),
     ('मूळ', r'(?<![ऀ-ॿ])मूळ|(?<![ऀ-ॿ])मुळ', r'mūl'), ('हेतू', r'हेतू', r'hetu|hetū|hetuk'),
     ('चित्त', r'चित्त', r'citt|ceto|cetas|cetaso|mānas'), ('पुंज', r'पुंज', r'khandh'), ('अनुभव', r'अनुभव(?!त|ल|ून|णे|ायच|ण्या|ते|तो|तात|ले|ली)', r'vedayit|vedit'),
     ('काया', r'(?<![ऀ-ॿ])काय[ाेां]', r'kāy'), ('शरीर', r'शरीर', r'kāy|sarīr|kalevar|attabhāv'), ('मान', r'(?<![ऀ-ॿ])मान(?![ऀ-ॿ])|(?<![ऀ-ॿ])माना', r'māna|mān')]
for name, mr, pi in T:
    bad = []; tot = 0
    for r, c in order:
        if r.endswith('-0'): continue
        for i, ln in enumerate(N[r]):
            if re.search(mr, ln):
                tot += 1
                p = (P[r][i] if i < len(P.get(r, [])) else ' '.join(P.get(r, []))).lower()
                if not re.search(pi, p): bad.append(f'^{r}.{i}')
    print(f'{name}\tlines {tot}\tno Pāli stem {len(bad)}\t' + ' '.join(bad[:25]))
