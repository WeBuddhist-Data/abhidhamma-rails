"""print (console only) aligned segments by block id: pali, ours, reference"""
import os, sys, re
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r10_show import P, V
REF = r'D:\Work\OpenPecha\abhidhamma-rails\1-SOURCES\Translations\Vietnamese\vi-7-tinh_su.md'


def blocks(text):
    out = {}; buf = []
    for l in text.split('\n'):
        if not l.strip():
            continue
        m = re.search(r' ?\^(\S+)\s*$', l)
        if m:
            buf.append(l[:m.start()].strip()); out[m[1]] = buf; buf = []
        else:
            buf.append(l.strip())
    return out


def ours(d, pref):
    out = {}
    for f in sorted(os.listdir(d)):
        if f.startswith(pref):
            out.update(blocks(open(os.path.join(d, f), encoding='utf-8').read()))
    return out


if __name__ == '__main__':
    ref = blocks(open(REF, encoding='utf-8').read())
    pref = sys.argv[1]
    pa, vi = ours(P, pref), ours(V, pref)
    mode = sys.argv[2]
    if mode == 'ids':
        for k in sys.argv[3].split(','):
            print('==', k)
            print(' P', ' / '.join(pa.get(k, ['-'])))
            print(' V', ' / '.join(vi.get(k, ['-'])))
            print(' R', ' / '.join(ref.get(k, ['-'])))
    if mode == 'missing':
        print([k for k in pa if k not in ref][:80], len(pa))
    if mode == 'nums':
        N = {'ekaṃ': '1', 'dve': '2', 'tīṇi': '3', 'cattāri': '4', 'pañca': '5', 'cha': '6', 'satta': '7', 'aṭṭha': '8', 'nava': '9', 'dasa': '10', 'ekādasa': '11', 'dvādasa': '12', 'terasa': '13', 'cuddasa': '14', 'soḷasa': '16', 'sattarasa': '17', 'ekavīsa': '21', 'tevīsa': '23', 'pañcavīsa': '25', 'sattatiṃsa': '37', 'tettiṃsa': '33', 'tiṃsa': '30', 'aṭṭhavīsa': '28', 'pañcatiṃsa': '35'}
        bad = 0; tot = 0
        for k in pa:
            if k not in ref or k.endswith('-0'):
                continue
            t = ' '.join(pa[k])
            pn = [N[w] for w in re.findall(r'[^\W\d]+', t) if w in N]
            rn = re.findall(r'\d+', ' '.join(ref[k]))
            if not pn:
                continue
            tot += 1
            rn2 = [x for x in rn]
            if [x for x in pn] != rn2:
                bad += 1
                if bad <= int(sys.argv[3]):
                    print(k, pn, rn2)
        print('tot', tot, 'bad', bad)
