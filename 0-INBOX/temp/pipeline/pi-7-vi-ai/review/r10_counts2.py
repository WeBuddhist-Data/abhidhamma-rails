"""count sentences v2: transliterate token by token; print mismatch; list matched keys."""
import sys, re, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r10_show import load
import r10_frames as F
import r10_counts as K
K.C['āsevane'] = 'thực hành'
K.NUM['dvādasa'] = 'mười hai'
NOTE = {'(saṃkhittaṃ)': '(đã được tóm lược)', '(saṃkhittaṃ.)': '(đã được tóm lược.)', '(Saṃkhittaṃ.)': '(Đã được tóm lược.)', '(sabbattha vitthāro)': '(ở mọi chỗ đều được trình bày chi tiết)', '(sabbattha vitthāro.)': '(ở mọi chỗ đều được trình bày chi tiết.)'}


def conv(a):
    # returns expected vi or None
    s = a
    s = s.replace('…pe….', '…').replace('…pe…', '… ')
    for k, w in NOTE.items():
        s = s.replace(k, w)
    found = [0]

    def sub(m):
        cv = K.cond_vi(m[1])
        if not cv or m[2] not in K.NUM:
            return m[0]
        found[0] += 1
        cap = m[1][0].isupper()
        return ('Trường hợp ' if cap else 'trường hợp ') + cv + ' có ' + K.NUM[m[2]]
    s = re.sub(r'([^\W\d]+) ([^\W\d]+)', sub, s)
    return (re.sub(r'\s+', ' ', s).strip(), found[0])


if __name__ == '__main__':
    ok = 0; matched = set()
    for c in (sys.argv[1].split(',') if len(sys.argv) > 1 else F.CH):
        f, rows = load(c)
        for i, (p, v) in enumerate(rows):
            ps, vs = F.sents(p), F.sents(v)
            if len(ps) != len(vs):
                continue
            for a, b in zip(ps, vs):
                e, n = conv(a)
                if n == 0:
                    continue
                bb = b.replace('… ', '… ')
                bb = re.sub(r'\s+', ' ', bb).strip()
                if e == bb:
                    ok += 1
                else:
                    # common prefix cut
                    k = 0
                    while k < min(len(e), len(bb)) and e[k] == bb[k]:
                        k += 1
                    k = max(0, k - 25)
                    print('%s#%d' % (c, i), '| P', a if len(a) < 130 else '~' + a[-110:]); print('    V', bb[k:]); print('    E', e[k:])
    print('ok', ok)
