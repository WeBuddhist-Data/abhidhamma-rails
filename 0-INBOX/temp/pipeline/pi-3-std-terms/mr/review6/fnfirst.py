import sys, re, glob, os
S = '/private/tmp/claude-501/-Users-lobsangtseten-Desktop-Abhidhamma-rails-abhidhamma-rails/dc1a3a3b-932a-40b3-bfd2-a095ac02e53f/scratchpad'
TERMS = {'saṅgaha': r'(?<!\S)(अ)?(संग्रह|संगृहीत)', 'paccaya': r'(?<!\S)प्रत्यय', 'abyākata': r'अव्याकृत', 'hetu': r'(?<!\S)हेतू',
         'sekkha': r'(?<!\S)(अ)?शैक्ष', 'lokiya': r'लौकिक', 'gantha': r'ग्रन्थ', 'yoga': r'(?<!\S)योग', 'parāmāsa': r'परामर्श', 'kāma': r'(?<!\S)काम(?!ावचर)'}
for f in sorted(glob.glob(f'{S}/now/*.md'), key=lambda x: (len(os.path.basename(x).split('-')[0]), os.path.basename(x))):
    lines = [l for l in open(f, encoding='utf-8') if not re.match(r'^\[\^\d+\]:', l) and not l.startswith('#')]
    body = ''.join(lines)
    out = []
    for name, rx in TERMS.items():
        m = re.search(rx, body)
        if not m: continue
        after = body[m.end():m.end()+60]
        has = re.match(r'\S*?(\s*\([^)]*\))?\[\^\d+\]', after) is not None
        le = body.find('\n', m.start()); idm = re.search(r'\^([0-9A-Za-z-]+)\s*$', body[m.start():le])
        anyfn = re.search(rx + r'\S*?(\s*\([^)]*\))?\[\^\d+\]', body)
        out.append(f"{name}:{idm.group(1) if idm else '?'}:{'FN' if has else ('fn-later' if anyfn else 'NOFN')}:{body[m.start():m.start()+25].strip()}")
    print('##', os.path.basename(f)); print('   ' + '\n   '.join(out))
