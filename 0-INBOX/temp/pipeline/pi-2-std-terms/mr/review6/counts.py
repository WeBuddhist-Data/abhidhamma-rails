# review6: whole-text counts. …पे०… vs Pāli …pe…; «काही बाबतींत» vs siyā; loans; धर्म/कर्म; leftovers.
import sys, re, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from blk import load
N, order = load('now'); P, _ = load('pali'); B, _ = load('bak')
pe_bad = []; siya_bad = []; tot = collections.Counter()
for r, c in order:
    for i, ln in enumerate(N[r]):
        p = P[r][i] if i < len(P.get(r, [])) else ''
        a, b = ln.count('पे०'), len(re.findall(r'…pe…|\.\.\.pe\.\.\.|…pa…', p))
        tot['pe_mr'] += a; tot['pe_pi'] += b
        if a != b: pe_bad.append(f'^{r}.{i} {a}/{b}')
        s1, s2 = ln.count('काही बाबतींत'), len(re.findall(r'(?<![a-zāīū])siyā', p.lower()))
        tot['siya_mr'] += s1; tot['siya_pi'] += s2
        if s1 != s2: siya_bad.append(f'^{r}.{i} {s1}/{s2}')
print(dict(tot)); print('pe mismatch', len(pe_bad), pe_bad[:15]); print('siyā mismatch', len(siya_bad), siya_bad[:15])
PATS = {'nuqta': '[क़ख़ग़ज़ड़ढ़फ़]', 'धर्म': r'(?<![ऀ-ॿ])धर्म', 'कर्म': r'(?<![ऀ-ॿ])कर्म(?!ान्त)', 'कधी': r'(?<![ऀ-ॿ])कधी(?![ऀ-ॿ])',
        'सुरू': 'सुरू', 'बदल': r'(?<![ऀ-ॿ])बदल', 'आजार': 'आजार', 'बरोबर': 'बरोबर', 'हजार': 'हजार', 'चुकीच': 'चुकीच', 'मिथ्या': 'मिथ्या',
        'डोळा': r'डोळ', 'कान': r'(?<![ऀ-ॿ])कान(?![ऀ-ॿ]*त)', 'नाक': r'(?<![ऀ-ॿ])नाक', 'जीभ': r'(?<![ऀ-ॿ])जीभ|जिभे',
        'ओळख': 'ओळख', 'अनुभूती': 'अनुभूती', 'तत्त्व': 'तत्त्व', 'इंद्रिय': 'इंद्रिय', 'क्षमता': 'क्षमता', 'घटना': r'घटन[ाे]', 'मानसिक रचना': 'मानसिक रचन',
        'सजगता': 'सजगत', 'इच्छा': r'(?<![ऀ-ॿ])इच्छ', 'अहंकार': 'अहंकार', 'एकाग्रता': 'एकाग्रत', 'एकाग्र': r'एकाग्र(?!त)', 'शिकवण': 'शिकवण',
        'मनाच्या सहचर': 'सहचर', 'काया': r'(?<![ऀ-ॿ])काय[ाे]', 'शरीर': 'शरीर', 'काम(work?)': r'(?<![ऀ-ॿ])काम(?:ासाठी|ाला |ात |ाचे |ाच्या आयतन|े करणे|ं करणे| करणे| करत)',
        'अनुभव': 'अनुभव', 'विपर्यास': 'विपर्यास', 'कर्मान्त': 'कर्मान्त', 'सम्यक कम्म': 'सम्यक कम्म', 'विलाप': 'विलाप', 'परिदेव': 'परिदेव', 'प्रधान': 'प्रधान'}
for k, pat in PATS.items():
    hits = [(r, m) for r, c in order for ln in N[r] for m in re.finditer(pat, ln)]
    bh = sum(1 for r, c in order if r in B for ln in B[r] for m in re.finditer(pat, ln))
    refs = sorted({r for r, m in hits})
    print(f'{k}\tnow {len(hits)}\tbak {bh}\t' + ' '.join('^' + x for x in refs[:12]))
