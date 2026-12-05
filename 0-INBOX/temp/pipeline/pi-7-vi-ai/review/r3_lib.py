import re, os
R = r'D:\Work\OpenPecha\abhidhamma-rails'
P = R + r'\AI_translation\pali\pi-7_split_chapters'
V = R + r'\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters'
CH = ['2-01-vitakkattika.md', '2-03-dassanenapahatabbattika.md',
      '2-04-dassanenapahatabbahetukattika.md', '2-05-acayagamittika.md']
BID = re.compile(r'\s*\^([0-9A-Za-z-]+)\s*$')


def load(path):
    out = []
    for l in open(path, encoding='utf-8'):
        l = l.rstrip('\n')
        if not l.strip():
            continue
        m = BID.search(l)
        out.append((m.group(1) if m else None, l[:m.start()] if m else l))
    return out


def pair(ch):
    a = load(os.path.join(P, ch))
    b = load(os.path.join(V, ch))
    return a, b
