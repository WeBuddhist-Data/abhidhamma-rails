import os, re, sys
ROOT = r'D:\Work\OpenPecha\abhidhamma-rails'
PA = os.path.join(ROOT, 'AI_translation', 'pali', 'pi-7_split_chapters')
VI = os.path.join(ROOT, 'AI_translation', 'vietnamese', 'pi-7-vietnamese-plain-rails_split_chapters')
CH = ['2-06-sekkhattika', '2-07-parittattika', '2-08-parittarammanattika', '2-09-hinattika',
      '2-10-micchattaniyatattika', '2-11-maggarammanattika', '2-12-uppannattika', '2-13-atitattika',
      '2-14-atitarammanattika', '2-15-ajjhattattika', '2-16-ajjhattarammanattika',
      '2-17-sanidassanasappatighattika']


def lines(d, ch):
    with open(os.path.join(d, ch + '.md'), encoding='utf-8') as f:
        return [l.rstrip('\n') for l in f if l.strip()]


def segs(d, ch):
    out = []
    cur = []
    for l in lines(d, ch):
        m = re.search(r'\s*(\^[0-9A-Za-z-]+)\s*$', l)
        if m:
            cur.append(l[:m.start()])
            out.append((m.group(1), cur))
            cur = []
        else:
            cur.append(l)
    if cur:
        out.append(('END', cur))
    return out
