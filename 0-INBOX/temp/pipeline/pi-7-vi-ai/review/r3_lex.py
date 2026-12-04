import sys, re
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r3_lib import *
from r3_clauses import mark, VC, PC
from collections import Counter

CN = [('hetu', 'gốc rễ', 'hetu'), ('ārammaṇa', 'đối tượng', None), ('adhipati', 'chủ đạo', None), ('samanantara', 'kế cận liền ngay', None),
      ('anantara', 'kế cận', None), ('sahajāta', 'cùng sinh', None), ('aññamañña', 'lẫn nhau', None), ('upanissaya', 'nương tựa mạnh mẽ', None),
      ('nissaya', 'nương tựa', None), ('purejāta', 'sinh trước', None), ('pacchājāta', 'sinh sau', None), ('āsevana', 'thực hành', None),
      ('kamma', 'nghiệp', None), ('vipāka', 'quả của nghiệp', None), ('āhāra', 'dưỡng chất', None), ('indriya', 'năng lực', None),
      ('jhāna', 'tầng thiền', None), ('magga', 'con đường', None), ('sampayutta', 'gắn liền', None), ('vippayutta', 'không gắn liền', None),
      ('atthi', 'hiện diện', None), ('natthi', 'vắng mặt', None), ('avigata', 'chưa mất đi', None), ('vigata', 'đã mất đi', None)]
LOC = {'hetuyā': 'hetu', 'adhipatiyā': 'adhipati', 'atthiyā': 'atthi', 'natthiyā': 'natthi', 'avigate': 'avigata', 'vigate': 'vigata'}
for p, v, _ in CN:
    if p.endswith('a') and p not in ('avigata', 'vigata'):
        LOC[p[:-1] + 'e'] = p
NUM = {'ekaṃ': 'một', 'eko': 'một', 'ekassa': 'một', 'dve': 'hai', 'dvinnaṃ': 'hai', 'tīṇi': 'ba', 'tayo': 'ba', 'tiṇṇannaṃ': 'ba', 'cattāri': 'bốn',
       'pañca': 'năm', 'cha': 'sáu', 'satta': 'bảy', 'aṭṭha': 'tám', 'nava': 'chín', 'dasa': 'mười', 'ekādasa': 'mười một', 'dvādasa': 'mười hai',
       'terasa': 'mười ba', 'cuddasa': 'mười bốn', 'pannarasa': 'mười lăm', 'soḷasa': 'mười sáu', 'sattarasa': 'mười bảy', 'sattārasa': 'mười bảy',
       'ekavīsa': 'hai mươi mốt', 'bāvīsa': 'hai mươi hai', 'tevīsa': 'hai mươi ba', 'pañcavīsa': 'hai mươi lăm', 'sattavīsa': 'hai mươi bảy',
       'aṭṭhavīsa': 'hai mươi tám', 'ekūnatiṃsa': 'hai mươi chín', 'tiṃsa': 'ba mươi', 'tettiṃsa': 'ba mươi ba', 'catuttiṃsa': 'ba mươi bốn',
       'pañcatiṃsa': 'ba mươi lăm', 'sattatiṃsa': 'ba mươi bảy'}
W = [  # pali regex, vi regex, tag
 (r'paṭicca', r'[Tt]ùy thuộc vào', 'PATICCA'), (r'saṃsaṭṭh(?:o|ā)', r'[Hh]òa lẫn với', 'SAMS'),
 (r'uppajjan?ti', r'sinh khởi', 'UPP'),
 (r'khandh\w+', r'khối', 'KH'), (r'cittasamuṭṭhān\w+', r'vật chất do tâm sinh ra', 'CITTR'),
 (r'kaṭattā(?:rūp\w+| ca rūpa\w*| ca rūpānaṃ)', r'vật chất do nghiệp đã tạo sinh ra', 'KATR'),
 (r'upādārūp\w+', r'vật chất phái sinh', 'UPADR'), (r'mahābhūt\w+', r'yếu tố cơ bản', 'MB'),
 (r'paṭisandhikkhaṇe', r'khoảnh khắc kết nối tái sinh', 'PTS'), (r'ahetuk\w+', r'không có gốc rễ', 'AHET'),
 (r'bāhiraṃ', r'thuộc phần bên ngoài', 'BAH'), (r'āhārasamuṭṭhān\w+', r'do dưỡng chất sinh ra', 'AHS'), (r'utusamuṭṭhān\w*', r'do thời tiết sinh ra', 'UTUS'),
 (r'asaññasatt\w+', r'chúng sinh Vô Tưởng', 'ASAN'),
 (r'vicikicchāsahagat\w+', r'có sự hoài nghi đi kèm', 'VICS'), (r'uddhaccasahagat\w+', r'có sự xao động đi kèm', 'UDDS'),
 (r'vicikiccha\w*|vicikicchā|vicikicchaṃ', r'sự hoài nghi', 'VIC'), (r'uddhacca\w*', r'sự xao động', 'UDD'),
 (r'moh\w+', r'sự si mê', 'MOHA'), (r'cetanā', r'chủ ý', 'CETANA'), (r'vatthupurejātaṃ', r'sinh trước theo chỗ dựa', 'VPJ'),
 (r'ārammaṇapurejātaṃ', r'sinh trước theo đối tượng', 'APJ'), (r'ārammaṇūpanissay\w+', r'nương tựa mạnh mẽ theo đối tượng', 'AUP'),
 (r'anantarūpanissay\w+', r'nương tựa mạnh mẽ theo sự kế cận', 'ANUP'), (r'pakatūpanissay\w+', r'nương tựa mạnh mẽ tự nhiên', 'PKUP'),
 (r'ārammaṇādhipati', r'chủ đạo theo đối tượng', 'AADH'), (r'sahajātādhipati', r'chủ đạo cùng sinh', 'SADH'),
 (r'vatth(?:u|uṃ|ussa|uñca)', r'chỗ dựa', 'VATTHU'),
 (r'vitakk(?:o|aṃ|assa|añca)', r'sự hướng tâm', 'VITK'), (r'vicār(?:o|aṃ|assa|añca)', r'sự duy trì tâm', 'VICR'),
 (r'arūpe', r'ở cõi không hình sắc', 'ARUPE'), (r'sampayuttak\w+', r'gắn liền', 'SAMPK'),
 (r'rūpajīvitindriy\w+', r'năng lực sống thuộc vật chất', 'RJI'), (r'nānākkhaṇikā', r'ở các khoảnh khắc khác nhau', 'NANK'),
 (r'(?:pe|…)', r'…', 'ELL'),
 (r'paccayo', r'làm điều kiện', 'PACCAYO'), (r'paccayā(?= )', r'lấy', 'PACCAYA'),
]
TOK = re.compile(r'')


def ptoks(s):
    s = s.replace('…pe…', '…')
    c = Counter()
    s2 = ' ' + s.lower() + ' '
    # categories removed beforehand
    s2 = re.sub('‹(.)›\\w*', ' ', s2)
    # conditions
    for p, v, _ in CN:
        pat = r'(?<!\w)(na|no)?' + p + r'paccay(?:ā|ena|o|aṃ)\b'
        def f(m):
            c[('-' if m.group(1) else '') + 'C:' + p] += 1
            return ' paccayo ' if m.group(0).endswith('ena') and False else ' '
        s2 = re.sub(pat, f, s2)
    for p in sorted(LOC, key=len, reverse=True):
        def f(m, p=p):
            c[('-' if m.group(1) else '') + 'C:' + LOC[p]] += 1
            return ' '
        s2 = re.sub(r'(?<!\w)(na|no)?' + p + r'\b', f, s2)
    for p, v, t in W:
        if t == 'ELL':
            n = s2.count('…')
        elif t == 'PACCAYA':
            n = len(re.findall(r'(?<!\w)paccayā(?!\w)', s2))
        else:
            n = len(re.findall(r'(?<!\w)' + p + r'(?!\w)', s2))
            s2 = re.sub(r'(?<!\w)' + p + r'(?!\w)', ' ', s2)
        if n:
            c[t] += n
    for p, v in NUM.items():
        n = len(re.findall(r'(?<!\w)' + p + r'(?!\w)', s2))
        if n:
            c['N:' + v] += n
    return c, s2


def vtoks(s):
    c = Counter()
    s2 = re.sub('‹(.)›', ' ', s)
    s2 = re.sub(r'(?<=\s)(Khoảnh khắc|Trường hợp|Phần)', lambda m: m.group(0).lower(), ' ' + s2)
    for t in ('VICS', 'UDDS'):
        pass
    # specific long first
    order = [w for w in W if w[2] in ('VPJ', 'APJ', 'AUP', 'ANUP', 'PKUP', 'AADH', 'SADH', 'RJI', 'CITTR', 'KATR', 'UPADR', 'BAH', 'AHS', 'UTUS', 'PTS', 'VICS', 'UDDS')]
    for p, v, t in order:
        n = len(re.findall('(?i)' + v, s2))
        s2 = re.sub('(?i)' + v, ' ', s2)
        if n:
            c[t] += n
    # conditions: "(không do) điều kiện X"
    for p, v, _ in sorted(CN, key=lambda x: -len(x[1])):
        def f(m, p=p):
            c[('-' if m.group(1) else '') + 'C:' + p] += 1
            return ' '
        s2 = re.sub(r'(?i)(không do )?điều kiện ' + v + r'(?!\w)', f, s2)
    for p, v, t in W:
        if any(t == o[2] for o in order):
            continue
        n = len(re.findall('(?i)(?<!\\w)' + v if t != 'ELL' else v, s2))
        if t != 'ELL':
            s2 = re.sub('(?i)(?<!\\w)' + v, ' ', s2)
        if n:
            c[t] += n
    for v in sorted(set(NUM.values()), key=lambda x: -len(x)):
        n = len(re.findall(r'(?i)(?<!\w)' + v + r'(?!\w)', s2))
        s2 = re.sub(r'(?i)(?<!\w)' + v + r'(?!\w)', ' ', s2)
        if n:
            c['N:' + v] += n
    return c, s2


if __name__ == '__main__':
    for n in map(int, sys.argv[1:]):
        a, b = pair(CH[n])
        sig = {}
        for k, (x, y) in enumerate(zip(a, b)):
            if x[1].startswith('#'):
                continue
            pc, pr = ptoks(mark(x[1], PC[n], True))
            vc, vr = vtoks(mark(y[1], VC[n], False))
            d = {t: (pc[t], vc[t]) for t in set(pc) | set(vc) if pc[t] != vc[t]}
            d.pop('PACCAYO', None); d.pop('UPP', None); d.pop('PACCAYA', None)
            if d:
                sig.setdefault(str(sorted(d.items())), []).append(k)
        print('=== ', n, sum(len(v) for v in sig.values()))
        for s, ks in sig.items():
            print(s, ks[:12], len(ks))
