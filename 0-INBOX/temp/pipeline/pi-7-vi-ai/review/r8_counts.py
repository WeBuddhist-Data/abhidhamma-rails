import re, sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r8_show import pi, vi
from r8_uniq import ID, strip
NUM = {'ekaṃ': 'một', 'dve': 'hai', 'tīṇi': 'ba', 'cattāri': 'bốn', 'pañca': 'năm', 'cha': 'sáu', 'satta': 'bảy', 'aṭṭha': 'tám', 'nava': 'chín', 'sattarasa': 'mười bảy', 'soḷasa': 'mười sáu', 'terasa': 'mười ba', 'ekādasa': 'mười một', 'dasa': 'mười', 'dvādasa': 'mười hai'}
C = {'hetu': 'gốc rễ', 'ārammaṇa': 'đối tượng', 'adhipati': 'chủ đạo', 'anantara': 'kế cận', 'samanantara': 'kế cận liền ngay', 'sahajāta': 'cùng sinh', 'aññamañña': 'lẫn nhau', 'nissaya': 'nương tựa', 'upanissaya': 'nương tựa mạnh mẽ', 'purejāta': 'sinh trước', 'pacchājāta': 'sinh sau', 'āsevana': 'thực hành', 'kamma': 'nghiệp', 'vipāka': 'quả của nghiệp', 'āhāra': 'dưỡng chất', 'indriya': 'năng lực', 'jhāna': 'tầng thiền', 'magga': 'con đường', 'sampayutta': 'gắn liền', 'vippayutta': 'không gắn liền', 'atthi': 'hiện diện', 'natthi': 'vắng mặt', 'vigata': 'đã mất đi', 'avigata': 'chưa mất đi', 'āhāra': 'dưỡng chất'}
def conds_p(s):
    out = []
    for w in re.findall(r'[\wāīūṃñṅṇṭḍḷ]+', s):
        w0 = w.lower();
        # locative stems
        st = re.sub(r'(paccayā|paccayena|mūlakaṃ)$', '', w0)
        st = re.sub(r'(iyā|uyā|e)$', lambda m: {'iyā': 'i', 'uyā': 'u', 'e': 'a'}[m.group()], st) if st == w0 else st
        neg = False
        if st in C: out.append((neg, C[st])); continue
        for pre in ('na', 'no'):
            if st.startswith(pre) and st[2:] in C: out.append((True, C[st[2:]])); break
        else:
            if w0 in NUM: out.append(NUM[w0])
    return out
VC = sorted(set(C.values()), key=len, reverse=True)
VN = sorted(set(NUM.values()), key=len, reverse=True)
RX = re.compile(r'(không do |Không do |do |Do |Trường hợp |trường hợp )?điều kiện (' + '|'.join(VC) + r')|(?:có|là) (' + '|'.join(VN) + r')(?!\w)')
def conds_v(s):
    out = []
    for m in RX.finditer(s):
        if m.group(2): out.append(((m.group(1) or '').lower().startswith('không'), m.group(2)))
        else: out.append(m.group(3))
    return out
n = ok = 0
CL = re.compile(r'\b(' + '|'.join(NUM) + r')\b')
for i, (a, b) in enumerate(zip(pi, vi)):
    a, b = strip(a), strip(b)
    if a.startswith('#'): continue
    if not CL.search(a): continue
    toks = re.sub(r'…pe…|\([^)]*\)|\{[^}]*\}', ' ', a).split()
    short = len(toks) < 400 and re.search(r'\b\w+(e|iyā) (ekaṃ|dve|tīṇi|cattāri|pañca|cha|nava)', a) and ('khandh' not in a or len(re.findall('khandh', a)) < 1) and 'dhamm' not in a
    if not short: continue
    n += 1
    x = conds_p(re.sub(r'\([^)]*\)|\{[^}]*\}', '', a)); y = conds_v(re.sub(r'\([^)]*\)|\[[^\]]*\]', '', b))
    if x == y: ok += 1
    else: print(ID[i], '\n P', a, '\n V', b, '\n ', [z for z in x if z not in y][:8], [z for z in y if z not in x][:8], len(x), len(y))
print(n, ok)
