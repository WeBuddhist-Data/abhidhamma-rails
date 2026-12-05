"""Extract frame slots and tabulate pali slot -> vi slot."""
import os, sys, re, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r10_show import load
CH = ['4-15', '4-16', '4-17', '4-18', '4-19', '4-20', '4-21', '5-01', '5-02']
if len(sys.argv) > 2:
    CH = sys.argv[2].split(',')
PX = re.compile(r'^(?P<a>.+?) (?P<ad>dhammaṃ|dhamme|dhammā) (?P<rel>paṭicca|sahajāto|sahajātā|paccayā|nissāya|saṃsaṭṭho|saṃsaṭṭhā|sampayutto|sampayuttā) (?P<b>.+?) (?P<bd>dhammo|dhammā) (?P<vb>uppajjati|uppajjanti) (?P<c>[^\s.…]+)(?P<rest>.*)$')
PP = re.compile(r'^(?P<a>.+?) (?P<ad>dhammo|dhammā) (?P<b>.+?) (?P<bd>dhammassa|dhammānaṃ) (?P<c>\S+paccayena) paccayo(?P<rest>.*)$')
VX = re.compile(r'^(?P<rel>Tùy thuộc vào|Cùng sinh với|Lấy|Nương tựa vào|Hòa lẫn với|Gắn liền với) (?P<a>.+?) (?P<m>làm điều kiện mà|mà) (?P<b>.+?) sinh khởi (?P<c>(?:không )?do điều kiện [^.…(]+?)(?P<rest>[.…(].*|)$')
VP = re.compile(r'^(?P<a>.+?) làm điều kiện bằng (?P<c>điều kiện .+?) cho (?P<b>hiện tượng .+?|các hiện tượng .+?)(?P<rest>[.(…–].*|)$')


def sents(l):
    l = re.sub(r' \^\S+$', '', l)
    # split after '.' / '?' / '…' (with optional digits note) when followed by space + capital
    l = re.sub(r'([.?])((?: \((?:\d+|[^()]*)\))*) (?=[^\W\d_a-z(–])', lambda m: m.group(1) + m.group(2) + '\x00', l)
    parts = []
    for x in l.split('\x00'):
        parts.append(x)
    return parts


if __name__ == '__main__':
    mode = sys.argv[1]
    cat = collections.defaultdict(lambda: collections.defaultdict(list))
    cond = collections.defaultdict(lambda: collections.defaultdict(list))
    unm = collections.OrderedDict()
    cnt = collections.Counter()
    for c in CH:
        f, rows = load(c)
        for i, (p, v) in enumerate(rows):
            loc = '%s#%d' % (c, i)
            ps, vs = sents(p), sents(v)
            if len(ps) != len(vs):
                cnt['sentdiff'] += 1
                if mode == 'sentdiff':
                    print(loc, len(ps), len(vs)); print('  ', p); print('  ', v)
                continue
            for a, b in zip(ps, vs):
                cnt['sent'] += 1
                m, n = PX.match(a), VX.match(b)
                if m and n:
                    cnt['px'] += 1
                    cat[(m['a'])][n['a']].append(loc)
                    cat[(m['b'])][n['b']].append(loc)
                    cat['REL ' + m['rel']][n['rel'] + ' / ' + n['m']].append(loc)
                    cat['DH ' + m['ad']+'|'+m['vb']]['x'].append(loc)
                    cond[m['c']][n['c'].strip()].append(loc)
                    cat['REST ' + m['rest']][n['rest']].append(loc)
                    continue
                m, n = PP.match(a), VP.match(b)
                if m and n:
                    cnt['pp'] += 1
                    cat[m['a']][n['a']].append(loc)
                    cat[m['b']][n['b']].append(loc)
                    cond[m['c']][n['c'].strip()].append(loc)
                    cat['REST ' + m['rest']][n['rest']].append(loc)
                    continue
                unm.setdefault((a, b), []).append(loc)
    if mode == 'cat':
        for k in cat:
            if k.startswith('REST'):
                continue
            print(k)
            for w, l in cat[k].items():
                print('     ', len(l), w, l[:3])
    if mode == 'rest':
        for k in cat:
            if k.startswith('REST'):
                print(k)
                for w, l in cat[k].items():
                    print('     ', len(l), w, l[:3])
    if mode == 'cond':
        for k in sorted(cond):
            print(k)
            for w, l in cond[k].items():
                print('     ', len(l), w, l[:3])
    if mode == 'unm':
        for (a, b), l in unm.items():
            print(l[0], 'x%d' % len(l)); print('  ', a); print('  ', b)
    print(dict(cnt), 'uniq unmatched', len(unm))
