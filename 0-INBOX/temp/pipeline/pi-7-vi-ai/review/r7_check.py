import sys
sys.path.insert(0, 'D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-7-vi-ai/review')
from r7_lib import *
P = pairs()
COND = [('samanantara', 'kế cận liền ngay'), ('anantara', 'kế cận'), ('ārammaṇa', 'đối tượng'), ('adhipati', 'chủ đạo'),
        ('sahajāta', 'cùng sinh'), ('aññamañña', 'lẫn nhau'), ('upanissaya', 'nương tựa mạnh mẽ'), ('nissaya', 'nương tựa'),
        ('purejāta', 'sinh trước'), ('pacchājāta', 'sinh sau'), ('āsevana', 'lặp lại'), ('kamma', 'nghiệp'), ('vipāka', 'quả của nghiệp'),
        ('āhāra', 'dưỡng chất'), ('indriya', 'năng lực'), ('jhāna', 'tầng thiền'), ('magga', 'con đường'),
        ('sampayutta', 'gắn liền'), ('vippayutta', 'không gắn liền'), ('atthi', 'hiện diện'), ('natthi', 'vắng mặt'),
        ('avigata', 'chưa mất đi'), ('vigata', 'đã mất đi'), ('hetu', 'gốc rễ')]


def cnt(s, sub):
    return len(re.findall(sub, s))


issues = {}


def rep(kind, i, p, v):
    issues.setdefault(kind, []).append((i, p, v))


for i, p, v in P:
    if p.startswith('#') != v.startswith('#'):
        rep('head', i, p, v)
    if cnt(p, '–') != cnt(v, '–'):
        rep('dash', i, p, v)
    if cnt(p, '…pe…|…') != cnt(v, '…'):
        rep('ellipsis', i, p, v)
    if '….' in v or '— ' in v or '  ' in v:
        rep('typo', i, p, v)
    if re.search(r'\s[.,;:?!]', v):
        rep('space', i, p, v)
    if re.findall(r'\d+', p) != re.findall(r'\d+', v):
        rep('digits', i, p, v)
    if cnt(p, r'\?') != cnt(v, r'\?'):
        rep('q', i, p, v)
    if unicodedata.normalize('NFC', v) != v:
        rep('nfc', i, p, v)
    # negated conditions
    # instr: naXpaccayā
    n1 = cnt(p.lower(), r'\bna\w+paccayā\b')
    pos = cnt(p.lower(), r'\b(?!na(?!tthi))\w+paccayā\b')
    nv = cnt(v, 'không do điều kiện')
    pv = cnt(re.sub('không do điều kiện', '', v), 'do điều kiện')
    if not p.startswith('#') and (n1 != nv or pos != pv):
        rep('cond-instr', i, f'[{n1},{pos} vs {nv},{pv}] ' + p, v)
    # capital / clause numbers
for k, l in issues.items():
    print('==', k, len(l))
    for i, p, v in l[:int(sys.argv[1])]:
        print(nat(i), p[:400], '\n   >', v[:500])
