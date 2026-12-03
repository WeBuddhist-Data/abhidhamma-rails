import sys, re, glob, os
S = '/private/tmp/claude-501/-Users-lobsangtseten-Desktop-Abhidhamma-rails-abhidhamma-rails/dc1a3a3b-932a-40b3-bfd2-a095ac02e53f/scratchpad'
for f in sorted(glob.glob(f'{S}/now/*.md'), key=lambda x: (len(os.path.basename(x).split('-')[0]), os.path.basename(x))):
    txt = open(f, encoding='utf-8').read()
    defs = dict(re.findall(r'^\[\^(\d+)\]:\s*(.*)$', txt, re.M))
    body = re.sub(r'^\[\^\d+\]:.*$', '', txt, flags=re.M)
    refs = []
    for m in re.finditer(r'(\S{0,40})\[\^(\d+)\]', body):
        line_end = body.find('\n', m.end()); line = body[m.end():line_end]
        idm = re.search(r'\^([0-9A-Za-z-]+)\s*$', line)
        refs.append((m.group(2), m.group(1), idm.group(1) if idm else '?'))
    nums = [int(x[0]) for x in refs]
    print('##', os.path.basename(f), 'markers', len(refs), 'defs', len(defs), 'order_ok', nums == sorted(nums) and len(set(nums)) == len(nums), 'undefined', [n for n,_,_ in refs if n not in defs], 'unused', [d for d in defs if d not in [x[0] for x in refs]])
    for n, w, r in refs:
        print('  ', n, r, w[-30:], '=>', defs.get(n, '')[:40])
