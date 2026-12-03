import sys, re, glob, os, collections
S = '/private/tmp/claude-501/-Users-lobsangtseten-Desktop-Abhidhamma-rails-abhidhamma-rails/dc1a3a3b-932a-40b3-bfd2-a095ac02e53f/scratchpad'
rows = [l.rstrip('\n').split('\t') for l in open('../../brackets.tsv', encoding='utf-8')][1:]
allb = collections.Counter()
for f in sorted(glob.glob(f'{S}/now/*.md'), key=lambda x: (len(os.path.basename(x).split('-')[0]), os.path.basename(x))):
    lines = [l for l in open(f, encoding='utf-8') if not re.match(r'^\[\^\d+\]:', l) and not l.startswith('#')]
    body = re.sub(r'\[लेखनभेद[^\]]*\]|\[पाठभेद[^\]]*\]', '', ''.join(lines))
    probs = []
    for b in re.findall(r'\(([^)]*)\)', body): allb[b] += 1
    for r in rows:
        pali, pcs, mr = r[0], r[1], r[3]
        stem = mr.rstrip('ाीूेै')[:max(2, len(mr)-1)] if len(mr) > 3 else mr
        n_br = len(re.findall(r'\(' + re.escape(pcs) + r'\)', body))
        m = re.search(r'(?<![ऀ-ॿ])(अ)?' + re.escape(stem), body) if pali not in ('asekkha','asaṅgaha','asaṅgahita') else re.search(r'(?<![ऀ-ॿ])' + re.escape(stem), body)
        if not m and n_br == 0: continue
        first_has = bool(m) and re.match(r'[ऀ-ॿ-]*\s*(\([^)]*\)\s*)?\(' + re.escape(pcs) + r'\)', body[m.start():m.start()+120]) is not None
        if n_br != 1 or not first_has:
            le = body.find('\n', m.start()) if m else -1
            idm = re.search(r'\^([0-9A-Za-z-]+)\s*$', body[m.start():le]) if m else None
            probs.append(f'{mr}({pcs}): n_br={n_br} first@{idm.group(1) if idm else "?"} first_has={first_has} «{body[m.start():m.start()+40].strip() if m else ""}»')
    print('##', os.path.basename(f)); [print('   ', p) for p in probs]
known = set(r[1] for r in rows)
print('BRACKETS NOT IN TABLE:', [(b, n) for b, n in allb.items() if b not in known][:60])
