import re, os, sys
R = r'D:\Work\OpenPecha\abhidhamma-rails'
P = os.path.join(R, r'AI_translation\pali\pi-7_split_chapters')
V = os.path.join(R, r'AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters')
CH = ['3-05-ganthagocchaka.md', '3-06-oghayogagocchaka.md', '3-07-nivaranagocchaka.md', '3-08-paramasagocchaka.md', '3-10-upadanagocchaka.md']
IDR = re.compile(r'\s*\^([0-9a-z-]+)\s*$')

def lines(path):
    return [l for l in open(path, encoding='utf-8').read().split('\n')]

def pairs(ch):
    """list of (id, n_in_seg, pali, viet)"""
    a = [l for l in lines(os.path.join(P, ch)) if l.strip()]
    b = [l for l in lines(os.path.join(V, ch)) if l.strip()]
    # strip frontmatter
    def fm(x):
        if x and x[0] == '---':
            i = x.index('---', 1)
            return x[i + 1:]
        return x
    a, b = fm(a), fm(b)
    assert len(a) == len(b), (ch, len(a), len(b))
    out = []
    buf = []
    for x, y in zip(a, b):
        mx, my = IDR.search(x), IDR.search(y)
        assert bool(mx) == bool(my), (ch, x, y)
        if mx:
            assert mx.group(1) == my.group(1), (ch, x, y)
            buf.append((IDR.sub('', x), IDR.sub('', y)))
            for k, (p, v) in enumerate(buf):
                out.append((mx.group(1), k, p, v))
            buf = []
        else:
            buf.append((x, y))
    return out
