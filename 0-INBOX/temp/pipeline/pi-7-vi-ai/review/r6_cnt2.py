import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r6_lib import *
B = dict(hetu='gốc rễ', ārammaṇa='đối tượng', adhipati='chủ đạo', anantara='kế cận', samanantara='kế cận liền ngay', sahajāta='cùng sinh', aññamañña='lẫn nhau', nissaya='nương tựa', upanissaya='nương tựa mạnh mẽ', purejāta='sinh trước', pacchājāta='sinh sau', āsevana='thực hành', kamma='nghiệp', vipāka='quả của nghiệp', āhāra='dưỡng chất', indriya='năng lực', jhāna='tầng thiền', magga='con đường', sampayutta='gắn liền', vippayutta='không gắn liền', atthi='hiện diện', natthi='vắng mặt', vigata='đã mất đi', avigata='chưa mất đi')
NUM = {'ekaṃ': 'một', 'dve': 'hai', 'tīṇi': 'ba', 'cattāri': 'bốn', 'pañca': 'năm', 'cha': 'sáu', 'satta': 'bảy', 'aṭṭha': 'tám', 'nava': 'chín'}
L = {}
for b, v in B.items():
    for suf in (['yā'] if b.endswith('i') or b.endswith('u') else []):
        L[b + suf] = v
    if b.endswith('a'): L[b[:-1] + 'e'] = v
def look(w):
    w = w.lower()
    if w in L: return 'điều kiện ' + L[w]
    for n in ('na', 'no'):
        if w.startswith(n) and w[2:] in L: return 'không do điều kiện ' + L[w[2:]]
bad = tot = 0
unk = set()
for ch in CH:
    for i, k, p, v in pairs(ch):
        if p.startswith('#'): continue
        pl = []
        for m in re.finditer(r'(?:^|(?<=[\s(…]))([A-Za-zāīūṃṅñṭḍṇḷ]+)(?:…)? (ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava)(?=[ ,.;…)]|$)', p):
            w = look(m.group(1))
            if w: pl.append((w, NUM[m.group(2)]))
            else: unk.add(m.group(0).strip())
        vl = [(a.strip(), b) for a, b in re.findall(r'[Tt]rường hợp ([^,.;…(]+?) có (một|hai|ba|bốn|năm|sáu|bảy|tám|chín)(?=[ ,.;…)]|$)', v)]
        tot += len(pl)
        if pl != vl:
            bad += 1
            print(i, k)
            for x, y in zip(pl + [None] * 9, vl):
                if x != y: print('    ', x, y); break
            if len(pl) != len(vl): print('    len', len(pl), len(vl), p[:200], '|', v[:260])
print('count statements', tot, 'bad lines', bad)
print(sorted(unk))
# condition sequence in all -paccay- words
def pc(p):
    out = []
    for m in re.finditer(r'\b([A-Za-zāīūṃṅñṭḍṇḷ]+?)paccay(ā|ena|aṃ)\b', p):
        w = m.group(1).lower()
        for pre, t in (('', 'do điều kiện '), ('na', 'không do điều kiện '), ('no', 'không do điều kiện ')):
            if w.startswith(pre) and w[len(pre):] in B:
                out.append((t if m.group(2) != 'ena' else 'bằng điều kiện ') + B[w[len(pre):]])
                break
        else: out.append('?' + m.group(0))
    return out
names = sorted(B.values(), key=len, reverse=True)
VR = re.compile(r'(không do|do|bằng) điều kiện (' + '|'.join(names) + r')', re.I)
b2 = t2 = 0
for ch in CH:
    for i, k, p, v in pairs(ch):
        if p.startswith('#'): continue
        a = pc(p)
        vv = re.sub(r'[Tt]rường hợp không do điều kiện[^,.;…(]*', '', v)
        b = [m.group(1).lower() + ' điều kiện ' + m.group(2).lower() for m in VR.finditer(vv)]
        t2 += len(a)
        if a != b:
            b2 += 1
            print('C', i, k, a, b)
print('cond', t2, 'bad', b2)
