import sys
sys.path.insert(0, 'D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-7-vi-ai/review')
from r7_lib import *
P = pairs()
a, b = int(sys.argv[1]), int(sys.argv[2])
VA = [('khoảnh khắc kết nối tái sinh', 'KTS'), ('làm điều kiện bằng điều kiện', 'LĐKB'), ('vật chất do nghiệp đã tạo sinh ra', 'VTN'),
      ('vật chất do tâm sinh ra', 'VTT'), ('các yếu tố cơ bản', 'cYTCB'), ('yếu tố cơ bản', 'YTCB'), ('tùy thuộc vào', 'TT'), ('mà có', '⇒'), ('làm điều kiện', 'lđk'),
      ('không phải vừa hòa lẫn với tâm vừa do tâm sinh ra', 'kVHLDT'), ('vừa hòa lẫn với tâm vừa do tâm sinh ra', 'VHLDT'),
      ('yếu tố đồng hành với tâm', 'YTĐH'), ('không phải là', 'kpl'), ('thuộc phần bên trong', 'trong'), ('thuộc phần bên ngoài', 'ngoài'),
      ('cùng tồn tại với tâm', 'CTT'), ('nghiệp tạo ra', 'NTR'), ('có sự hoài nghi đi kèm hay có sự xao động đi kèm', 'HN/XĐ'), ('sinh khởi', 'SK'),
      ('mà sự tham đắm SK', 'm TĐ SK'), ('hiện tượng', 'HT'), ('đi kèm', 'đk')]
PA_ = [('paṭisandhikkhaṇe', 'PS'), ('cittasamuṭṭhānaṃ rūpaṃ', 'CSR'), ('cittasamuṭṭhānañca rūpaṃ', 'CSRñca'), ('kaṭattārūpaṃ', 'KR'), ('mahābhūte', 'mbe'), ('mahābhūtaṃ', 'mbṃ'),
       ('paccayena paccayo', '-pp'), ('paṭicca', 'p.'), ('paccayā', 'pcy'), ('khandhaṃ', 'khṃ'), ('khandhe', 'khe'), ('khandhā', 'khā'), ('khandhānaṃ', 'khnaṃ'),
       ('vicikicchāsahagat', 'vicS'), ('uddhaccasahagat', 'uddS'), ('…pe…', '…'), ('cittasamuṭṭhānānaṃ rūpānaṃ', 'CSRnaṃ')]
H1 = re.compile(r'^(.*?dhammaṃ) (paṭicca|paccayā|nissāya|saṃsaṭṭho|sampayutto|sahajāto) (.*?)(?: dhammo| dhammā) (?:uppajjati|uppajjanti) (\w+paccayā)')
V1 = re.compile(r'^(Tùy thuộc vào|Lấy|Hòa lẫn với) (hiện tượng.*?) sinh khởi (không do|do) điều kiện (.*?)(?= –|…|\.| \(|;|,|$)')
H2 = re.compile(r'^(.*?dhamm(?:o|ā)) (\S.*?dhammassa) (\w+)paccayena paccayo')
V2 = re.compile(r'^(Hiện tượng.*?) làm điều kiện bằng điều kiện (.*?) cho (hiện tượng.*?)(?= –|…|\.|,| \(|;|$)')
seen = set()
H = 'heads' in sys.argv
for k, (i, p, v) in enumerate(P):
    if p in seen:
        continue
    seen.add(p)
    if not (a <= k < b):
        continue
    if p.startswith('#'):
        if H:
            print(nat(i), p.strip('#'), '>', v.strip('#'))
        continue
    if H:
        continue
    if re.match(r'^(\w+paccayā (na|no)?\s?\w+(e|yā) |(Na ?|No ?)?\w+(uyā|yā|e) (ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava))', p) and '(' not in p:
        continue
    m, n = H1.match(p), V1.match(v)
    if m and n:
        p, v = m.group(2)[0] + m.group(4)[:-7] + '|' + p[m.end():], '|' + v[n.end():]
        p = re.sub('^(.*?)\|', lambda x: x.group(0) + m.group(1).replace('dhammaṃ', '').strip()[:28] + '>' + m.group(3)[:28] + '|', p)
    else:
        m, n = H2.match(p), V2.match(v)
        if m and n:
            p, v = 'P ' + m.group(3) + '|' + m.group(1)[:24] + '>' + m.group(2)[:24] + '|' + p[m.end():], '|' + v[n.end():]
    if p.split('|')[-1].strip() in ('', '.', '(1)', '(2)', '(3)') and '|' in p:
        continue
    for x, y in VA:
        v = v.replace(x, y)
    for x, y in PA_:
        p = p.replace(x, y)
    print(f'{nat(i)[3:]} {p}\n > {v}')
