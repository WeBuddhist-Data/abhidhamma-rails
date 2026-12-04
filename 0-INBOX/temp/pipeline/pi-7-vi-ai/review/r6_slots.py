import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r6_lib import *
from collections import Counter, defaultdict
T = r'(?:hetu|ārammaṇa|adhipati|anantara|samanantara|sahajāta|aññamañña|nissaya|upanissaya|purejāta|pacchājāta|āsevana|kamma|vipāka|āhāra|indriya|jhāna|magga|sampayutta|vippayutta|atthi|natthi|vigata|avigata)'
P1 = re.compile(r"([^.–;()]+?) dhamm(?:aṃ|e) (paṭicca|sahajātā?|sahajātaṃ|paccayā|nissāya|saṃsaṭṭho|saṃsaṭṭhā|sampayutto|sampayuttā) (.+?) (?:dhammo uppajjati|dhammā uppajjanti)")
P2 = re.compile(r"([^.–;()]+?) (?:dhammo|dhammā) ([^.–;()]+?) (dhammassa|dhammānaṃ) ([a-zāīūṃṅñṭḍṇḷ]+paccay(?:ena|ā))")
P3 = re.compile(r"([^.–;()]+?) dhammo ([^.–;()]+?) (dhammassa|dhammānaṃ) ([a-z]+paccayena)")
V1 = [('paṭicca', re.compile(r'[Tt]ùy thuộc vào (hiện tượng .+?) mà (?:có )?((?:các |những )?hiện tượng .+?) khởi lên')),]
V2 = re.compile(r'((?:Hiện tượng|Các hiện tượng|Những hiện tượng) .+?) làm điều kiện bằng (?:các )?điều kiện .+? cho ((?:các |những )?hiện tượng [^.;–…?]+)')
def nrm(s):
    s = re.sub(r'^.*(?:\)|…|pe) ', '', s.strip())
    return s.strip().lower()
def end(s):
    # normalise case endings of each category word
    s = re.sub(r'(assa|aṃ|ānaṃ|e|o|ā)(?= |$)', '', s)
    s = re.sub(r'ñca\b', ' ca', s)
    return s
d = defaultdict(Counter); ids = defaultdict(list)
nolook = []
tot = 0
for ch in CH:
    for i, k, p, v in pairs(ch):
        if p.startswith('#'): continue
        hp = p.split('–')[0]; hv = v.split('–')[0]
        m = P1.search(hp)
        if m:
            x, f, y = nrm(m.group(1)), m.group(2), nrm(m.group(3))
            tot += 1
            mv = None
            for rx in (r'ùy thuộc vào (.+?) mà (.+?) sinh khởi', r'ùng sinh với (.+?) mà (.+?) sinh khởi', r'ấy (.+?) làm điều kiện mà (.+?) sinh khởi', r'ương tựa vào (.+?) mà (.+?) sinh khởi', r'òa lẫn với (.+?) mà (.+?) sinh khởi', r'ắn liền với (.+?) mà (.+?) sinh khởi',r'ùy thuộc vào (.+?)(?: mà có|, có| mà) (.+?) khởi lên', r'ùng sinh với (.+?)(?: mà có|, có| mà) (.+?) khởi lên', r'ấy (.+?) làm điều kiện(?: mà có|, có| mà) (.+?) khởi lên', r'ương tựa vào (.+?)(?: mà có|, có| mà) (.+?) khởi lên', r'òa lẫn với (.+?)(?: mà có|, có| mà) (.+?) khởi lên', r'ắn liền với (.+?)(?: mà có|, có| mà) (.+?) khởi lên', r'^()(.+?) khởi lên'):
                mv = re.search(rx, hv)
                if mv: break
            if not mv: nolook.append((i, k, hp, hv)); continue
            for a, b in ((x, mv.group(1)), (y, mv.group(2))):
                b = b.strip().lower()
                d[end(a)][b] += 1; ids[(end(a), b)].append(i)
            continue
        m = P2.search(hp)
        if m:
            tot += 1
            x, y = nrm(m.group(1)), nrm(m.group(2))
            mv = re.search(r'^(?:\S+ )??((?:Các h|H|h)iện tượng .+?) làm điều kiện(?: bằng (?:các )?điều kiện .+?)? cho ((?:các )?hiện tượng .+?)(?:\.|,? bằng điều|…|$)', hv)
            if not mv: nolook.append((i, k, hp, hv)); continue
            for a, b in ((x, mv.group(1)), (y, mv.group(2))):
                b = b.strip().lower()
                d[end(a)][b] += 1; ids[(end(a), b)].append(i)
            continue
        if '–' in p: nolook.append((i, k, hp, hv))
print('heads', tot)
for a in sorted(d):
    print(a)
    for b, c in d[a].most_common(): print('     x%d %s %s' % (c, b, ids[(a, b)][:2]))
print('NOLOOK', len(nolook))
for x in nolook: print(x[0], x[1], x[2][:140], '|', x[3][:160])
