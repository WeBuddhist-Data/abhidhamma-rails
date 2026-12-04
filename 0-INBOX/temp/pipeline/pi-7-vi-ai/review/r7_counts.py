import sys
sys.path.insert(0, 'D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-7-vi-ai/review')
from r7_lib import *
C = {'hetu': 'gốc rễ', 'ārammaṇ': 'đối tượng', 'adhipati': 'chủ đạo', 'anantar': 'kế cận', 'samanantar': 'kế cận liền ngay',
     'sahajāt': 'cùng sinh', 'aññamaññ': 'lẫn nhau', 'nissay': 'nương tựa', 'upanissay': 'nương tựa mạnh mẽ', 'purejāt': 'sinh trước',
     'pacchājāt': 'sinh sau', 'āsevan': 'thực hành', 'kamm': 'nghiệp', 'vipāk': 'quả của nghiệp', 'āhār': 'dưỡng chất', 'indriy': 'năng lực',
     'jhān': 'tầng thiền', 'magg': 'con đường', 'sampayutt': 'gắn liền', 'vippayutt': 'không gắn liền', 'atthi': 'hiện diện',
     'natthi': 'vắng mặt', 'vigat': 'đã mất đi', 'avigat': 'chưa mất đi'}
N = {'ekaṃ': 'một', 'dve': 'hai', 'tīṇi': 'ba', 'cattāri': 'bốn', 'pañca': 'năm', 'cha': 'sáu', 'satta': 'bảy', 'aṭṭha': 'tám', 'nava': 'chín'}


def pc(tok):
    t = tok.lower()
    neg = ''
    for suf in ('yā', 'e', ''):
        if suf and t.endswith(suf):
            b = t[:-len(suf)]
            if b in C:
                return C[b]
            if b.startswith('na') and b[2:] in C:
                return '-' + C[b[2:]]
            if b.startswith('no') and b[2:] in C:
                return '-' + C[b[2:]]
    return None


P = pairs()
cnt = bad = 0
done = set()
for k, (i, p, v) in enumerate(P):
    if p.startswith('#'):
        continue
    if not re.match(r'^(\w+paccayā (na|no)?\s?\w+(e|yā) |(Na ?|No ?)?\w+(uyā|yā|e) (ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava))', p):
        continue
    ptoks = []
    s = re.sub(r'\([^)]*\)', ' ', p).replace('na aññ', 'naaññ')
    s = re.sub('…pe…|…', ' … ', s)
    for t in re.findall(r'[\w]+|…', s):
        if t == '…':
            ptoks.append('…'); continue
        c = pc(t)
        if c:
            ptoks.append(c); continue
        m = re.match(r'(na|no)?(\w+)paccayā$', t.lower())
        if m:
            b = m.group(2)
            b = re.sub('a$', '', b) if b not in C else b
            if b in C:
                ptoks.append(('-' if m.group(1) else '') + C[b]); continue
        if t in N:
            ptoks.append(N[t]); continue
        ptoks.append('?' + t)
    vs = re.sub(r'\([^)]*\)', ' ', v)
    vtoks = []
    for mm in re.finditer(r'(không do điều kiện|do điều kiện|điều kiện) ([^…,.]*?)(?= có (?:một|hai|ba|bốn|năm|sáu|bảy|tám|chín)|…|,|\.|$)|có (một|hai|ba|bốn|năm|sáu|bảy|tám|chín)|(…)', vs, re.I):
        if mm.group(1):
            vtoks.append(('-' if mm.group(1).lower().startswith('không') else '') + mm.group(2).strip())
        elif mm.group(3):
            vtoks.append(mm.group(3))
        else:
            vtoks.append('…')
    cnt += 1
    done.add(k)
    if ptoks != vtoks:
        bad += 1
        print(nat(i), p, '\n  >', v, '\n  ', [x for x in zip(ptoks, vtoks) if x[0] != x[1]][:5])
print(cnt, bad)
