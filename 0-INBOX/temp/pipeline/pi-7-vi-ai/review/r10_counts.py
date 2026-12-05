"""Check count sentences; print those failing."""
import sys, re, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r10_show import load
import r10_frames as F
NUM = {'ekaṃ': 'một', 'dve': 'hai', 'tīṇi': 'ba', 'cattāri': 'bốn', 'pañca': 'năm', 'cha': 'sáu', 'satta': 'bảy', 'aṭṭha': 'tám', 'nava': 'chín', 'dasa': 'mười', 'ekādasa': 'mười một', 'bārasa': 'mười hai', 'terasa': 'mười ba', 'cuddasa': 'mười bốn', 'pannarasa': 'mười lăm', 'soḷasa': 'mười sáu', 'sattarasa': 'mười bảy', 'aṭṭhārasa': 'mười tám', 'ekūnavīsa': 'mười chín', 'ekavīsa': 'hai mươi mốt', 'ekavīsaṃ': 'hai mươi mốt', 'vīsa': 'hai mươi', 'bāvīsa': 'hai mươi hai', 'tevīsa': 'hai mươi ba', 'pañcavīsa': 'hai mươi lăm', 'pañcatiṃsa': 'ba mươi lăm', 'sattavīsa': 'hai mươi bảy', 'aṭṭhavīsa': 'hai mươi tám'}
C = {'hetuyā': 'gốc rễ', 'ārammaṇe': 'đối tượng', 'adhipatiyā': 'chủ đạo', 'anantare': 'kế cận', 'samanantare': 'kế cận liền ngay', 'sahajāte': 'cùng sinh', 'aññamaññe': 'lẫn nhau', 'nissaye': 'nương tựa', 'upanissaye': 'nương tựa mạnh mẽ', 'purejāte': 'sinh trước', 'pacchājāte': 'sinh sau', 'āsevane': 'lặp lại', 'kamme': 'nghiệp', 'vipāke': 'quả của nghiệp', 'āhāre': 'dưỡng chất', 'indriye': 'năng lực', 'jhāne': 'tầng thiền', 'magge': 'con đường', 'sampayutte': 'gắn liền', 'vippayutte': 'không gắn liền', 'atthiyā': 'hiện diện', 'natthiyā': 'vắng mặt', 'vigate': 'đã mất đi', 'avigate': 'chưa mất đi'}


def cond_vi(w):
    w = w.lower().strip()
    if w in C:
        return 'điều kiện ' + C[w]
    if w.startswith('na') and w[2:] in C:
        return 'không do điều kiện ' + C[w[2:]]
    if w.startswith('no') and w[2:] in C:
        return 'không do điều kiện ' + C[w[2:]]
    return None


def main():
    ok = 0
    seen = collections.Counter()
    for c in (sys.argv[1].split(',') if len(sys.argv) > 1 else F.CH):
        f, rows = load(c)
        for i, (p, v) in enumerate(rows):
            ps, vs = F.sents(p), F.sents(v)
            if len(ps) != len(vs):
                continue
            for a, b in zip(ps, vs):
                a0 = re.split(r'[.…(]', a)[0].strip()
                toks = [t.strip() for t in a0.split(',')]
                exp = []
                good = True
                for t in toks:
                    m = re.match(r'^(\S+) (\S+)$', t)
                    if not m or not cond_vi(m[1]) or m[2] not in NUM:
                        good = False; break
                    exp.append('trường hợp %s có %s' % (cond_vi(m[1]), NUM[m[2]]))
                if not good:
                    continue
                # remainder must be notes
                bb = b.lower()
                e = ', '.join(exp)
                if not bb.startswith(e):
                    print('%s#%d' % (c, i)); print('  ', a); print('  ', b); print('  EXP', e)
                else:
                    ok += 1
                    seen[(a[len(a0):], b[len(e):])] += 1
    print('ok', ok)
    for k, n in seen.items():
        print(n, k)


if __name__ == '__main__':
    main()
