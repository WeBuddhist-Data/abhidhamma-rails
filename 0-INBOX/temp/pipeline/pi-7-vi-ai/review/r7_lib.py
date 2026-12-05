import re, sys, unicodedata
R = 'D:/Work/OpenPecha/abhidhamma-rails/'
PA = R + 'AI_translation/pali/pi-7_split_chapters/'
VI = R + 'AI_translation/vietnamese/pi-7-vietnamese-plain-rails_split_chapters/'
CH = '3-09-mahantaraduka.md'
IDRE = re.compile(r'\s*\^(\d[\w-]*)\s*$')


def lines(p):
    t = open(p, encoding='utf-8', newline='').read()
    return [l for l in t.split('\n') if l.strip()]


def pairs(ch=CH):
    a, b = lines(PA + ch), lines(VI + ch)
    assert len(a) == len(b), (len(a), len(b))
    # assign ids: id of the next line holding one
    ids = [None] * len(a)
    cur = None
    for i in range(len(a) - 1, -1, -1):
        m = IDRE.search(a[i])
        if m:
            cur = m.group(1)
        ids[i] = cur
    out = []
    for i in range(len(a)):
        ma, mb = IDRE.search(a[i]), IDRE.search(b[i])
        ia = ma.group(1) if ma else None
        ib = mb.group(1) if mb else None
        if ia != ib:
            print('IDDIFF', i, ia, ib)
        out.append((ids[i], IDRE.sub('', a[i]).strip(), IDRE.sub('', b[i]).strip()))
    return out


def nat(i):
    return i.replace('7-', '', 1) if i else i
