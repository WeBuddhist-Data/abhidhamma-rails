import sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from r4_lib import *
from collections import Counter

COND = [('samanantara', 'kế cận liền ngay'), ('anantara', 'kế cận'), ('upanissaya', 'nương tựa mạnh mẽ'),
        ('nissaya', 'nương tựa'), ('purejāta', 'sinh trước'), ('pacchājāta', 'sinh sau'),
        ('sahajāta', 'cùng sinh'), ('aññamañña', 'lẫn nhau'), ('ārammaṇa', 'đối tượng'),
        ('adhipati', 'chủ đạo'), ('āsevana', 'thực hành'), ('kamma', 'nghiệp'), ('vipāka', 'quả của nghiệp'),
        ('āhāra', 'dưỡng chất'), ('indriya', 'năng lực'), ('jhāna', 'tầng thiền'), ('magga', 'con đường'),
        ('vippayutta', 'không gắn liền'), ('sampayutta', 'gắn liền'), ('avigata', 'chưa mất đi'),
        ('vigata', 'đã mất đi'), ('natthi', 'vắng mặt'), ('atthi', 'hiện diện'), ('hetu', 'gốc rễ')]
LOC = {'hetuyā': 'hetu', 'ārammaṇe': 'ārammaṇa', 'adhipatiyā': 'adhipati', 'anantare': 'anantara',
       'samanantare': 'samanantara', 'sahajāte': 'sahajāta', 'aññamaññe': 'aññamañña', 'nissaye': 'nissaya',
       'upanissaye': 'upanissaya', 'purejāte': 'purejāta', 'pacchājāte': 'pacchājāta', 'āsevane': 'āsevana',
       'kamme': 'kamma', 'vipāke': 'vipāka', 'āhāre': 'āhāra', 'indriye': 'indriya', 'jhāne': 'jhāna',
       'magge': 'magga', 'sampayutte': 'sampayutta', 'vippayutte': 'vippayutta', 'atthiyā': 'atthi',
       'natthiyā': 'natthi', 'vigate': 'vigata', 'avigate': 'avigata'}
CAT = {
 '2-06': [('nevasekkhanāsekkh', 'không thuộc về người còn đang tu học cũng không thuộc về người đã hoàn tất tu học'),
          ('asekkh', 'thuộc về người đã hoàn tất tu học'), ('sekkh', 'thuộc về người còn đang tu học')],
 '2-07': [('appamāṇ', 'không thể đo lường'), ('mahaggat', 'rộng lớn'), ('paritt', 'hạn hẹp')],
 '2-08': [('appamāṇārammaṇ', 'có đối tượng không thể đo lường'), ('mahaggatārammaṇ', 'có đối tượng rộng lớn'), ('parittārammaṇ', 'có đối tượng hạn hẹp'),
          ('appamāṇ', 'không thể đo lường'), ('mahaggat', 'rộng lớn'), ('paritt', 'hạn hẹp')],
 '2-09': [('hīn', 'thấp kém'), ('majjhim', 'trung bình'), ('paṇīt', 'ưu việt')],
 '2-10': [('micchattaniyat', 'cố định theo hướng sai lầm'), ('sammattaniyat', 'cố định theo hướng đúng đắn'), ('aniyat', 'không cố định')],
 '2-11': [('maggārammaṇ', 'lấy con đường làm đối tượng'), ('maggahetuk', 'lấy con đường làm gốc rễ'), ('maggādhipat', 'lấy con đường làm yếu tố chủ đạo')],
 '2-12': [('anuppann', 'chưa sinh khởi'), ('uppann', 'đã sinh khởi'), ('uppādī', 'sẽ sinh khởi'), ('uppādi', 'sẽ sinh khởi')],
 '2-13': [('atīt', 'thuộc quá khứ'), ('anāgat', 'thuộc tương lai'), ('paccuppann', 'thuộc hiện tại')],
 '2-14': [('atītārammaṇ', 'có đối tượng thuộc quá khứ'), ('anāgatārammaṇ', 'có đối tượng thuộc tương lai'), ('paccuppannārammaṇ', 'có đối tượng thuộc hiện tại'),
          ('atīt', 'thuộc quá khứ'), ('anāgat', 'thuộc tương lai'), ('paccuppann', 'thuộc hiện tại')],
 '2-15': [('ajjhattabahiddhā', 'ở nơi bản thân và bên ngoài bản thân'), ('ajjhatt', 'ở nơi bản thân'), ('bahiddhā', 'ở bên ngoài bản thân')],
 '2-16': [('ajjhattārammaṇ', 'có đối tượng ở nơi bản thân'), ('bahiddhārammaṇ', 'có đối tượng ở bên ngoài bản thân'),
          ('ajjhatt', 'ở nơi bản thân'), ('bahiddhā', 'ở bên ngoài bản thân')],
 '2-17': [('anidassanaappaṭigh', 'không thấy được và không có tính va chạm'), ('anidassanasappaṭigh', 'không thấy được nhưng có tính va chạm'),
          ('sanidassanasappaṭigh', 'thấy được và có tính va chạm')]}
NUM = {'ekaṃ': 1, 'eka': 1, 'dve': 2, 'tīṇi': 3, 'cattāri': 4, 'pañca': 5, 'cha': 6, 'satta': 7, 'aṭṭha': 8, 'nava': 9, 'dasa': 10,
       'ekādasa': 11, 'dvādasa': 12, 'terasa': 13, 'cuddasa': 14, 'pannarasa': 15, 'soḷasa': 16, 'sattarasa': 17, 'aṭṭhārasa': 18,
       'ekavīsa': 21, 'vīsa': 20, 'ekavīsati': 21, 'pañcavīsa': 25, 'sattavīsa': 27}
VN = ['không', 'một', 'hai', 'ba', 'bốn', 'năm', 'sáu', 'bảy', 'tám', 'chín', 'mười', 'mười một', 'mười hai', 'mười ba', 'mười bốn', 'mười lăm', 'mười sáu', 'mười bảy',
      'mười tám', 'mười chín', 'hai mươi', 'hai mươi mốt', 'hai mươi hai', 'hai mươi ba', 'hai mươi bốn', 'hai mươi lăm', 'hai mươi sáu', 'hai mươi bảy']
VNM = {w: i for i, w in enumerate(VN)}


def condseq_p(s):
    out = []
    t = s.lower()
    stems = '|'.join(a for a, _ in COND)
    locs = '|'.join(sorted(LOC, key=len, reverse=True))
    rx = re.compile(r'(?<![\wāīūṃṅñṭḍṇḷ])(na|no)?(?:(' + stems + r')(paccay[\wāīūṃ]*)|(' + locs + r')(?![\wāīūṃṅñṭḍṇḷ])|(' + stems + r')(?=-))')
    for m in rx.finditer(t):
        if m.group(2):
            if m.group(2) == 'natthi' or True:
                out.append(('NEG ' if m.group(1) else '') + m.group(2))
        elif m.group(4):
            out.append(('NEG ' if m.group(1) else '') + LOC[m.group(4)])
        elif m.group(5):
            out.append(('NEG ' if m.group(1) else '') + m.group(5))
    return out


def condseq_v(s):
    t = s.lower()
    names = sorted(COND, key=lambda x: -len(x[1]))
    d = {b: a for a, b in COND}
    rx = re.compile(r'(không do )?điều kiện (' + '|'.join(b for a, b in names) + r')')
    out = []
    for m in rx.finditer(t):
        out.append(('NEG ' if m.group(1) else '') + d[m.group(2)])
    return out


def catseq_p(c, s):
    t = re.sub(r'\{[^}]*\}', '', s.lower())
    cats = CAT[c]
    rx = re.compile(r'(?<![\wāīūṃṅñṭḍṇḷ])(' + '|'.join(a for a, _ in cats) + ')')
    return [m.group(1) for m in rx.finditer(t)]


def catseq_v(c, s):
    t = s.lower()
    if c == '2-06':
        t = t.replace('không thuộc về người còn đang tu học cũng không thuộc về người đã hoàn tất tu học', '@')
    cats = sorted(CAT[c], key=lambda x: -len(x[1]))
    d = {b: a for a, b in cats}
    d['@'] = 'nevasekkhanāsekkh'
    rx = re.compile('(@|' + '|'.join(b for a, b in cats) + ')')
    return [d[m.group(1)] for m in rx.finditer(t)]


def main():
    sel = sys.argv[1] if len(sys.argv) > 1 else 'all'
    tot = 0
    for ch in CH:
        c = ch[:4]
        for (i, p), (j, v) in zip(segs(PA, ch), segs(VI, ch)):
            for x, y in zip(p, v):
                tot += 1
                prob = []
                if x.count('–') != y.count('–'):
                    prob.append('dash')
                ne = len(re.findall(r'…\s*pe\s*…|…', x)); nv = y.count('…')
                if ne != nv:
                    prob.append(f'ell {ne}/{nv}')
                a, b = condseq_p(x), condseq_v(y)
                if Counter(a) != Counter(b):
                    prob.append(f'COND -{dict(Counter(a) - Counter(b))} +{dict(Counter(b) - Counter(a))}')
                elif a != b:
                    prob.append('CONDORDER')
                a, b = catseq_p(c, x), catseq_v(c, y)
                if Counter(a) != Counter(b):
                    prob.append(f'CAT -{dict(Counter(a) - Counter(b))} +{dict(Counter(b) - Counter(a))}')
                elif a != b:
                    prob.append('CATORDER')
                pn = re.findall(r'\((\d[\d–-]*)\)', x); vn = re.findall(r'\((\d[\d–-]*)\)', y)
                if pn != vn:
                    prob.append(f'DIG {pn} {vn}')
                if not x.startswith('#'):
                    e = y.rstrip()[-1]
                    if e not in '.?)…:,]':
                        prob.append('END ' + e)
                if re.search(r' [.,;:?!…]|  |\.\.|,,|«', y):
                    prob.append('TYPO')
                if prob and (sel == 'all' or any(sel in q for q in prob)):
                    print(i, ' | '.join(prob))
    print(tot)


if __name__ == '__main__':
    main()
