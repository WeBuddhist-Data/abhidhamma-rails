"""show aligned lines: r10_show.py <chapter prefix> start end ; or <prefix> re <regex>"""
import os, sys, re
B = r'D:\Work\OpenPecha\abhidhamma-rails\AI_translation'
P = os.path.join(B, 'pali', 'pi-7_split_chapters')
V = os.path.join(B, 'vietnamese', 'pi-7-vietnamese-plain-rails_split_chapters')


def load(pref):
    f = [x for x in sorted(os.listdir(P)) if x.startswith(pref)][0]
    p = [l.strip() for l in open(os.path.join(P, f), encoding='utf-8') if l.strip()]
    v = [l.strip() for l in open(os.path.join(V, f), encoding='utf-8') if l.strip()]
    return f, list(zip(p, v))


if __name__ == '__main__':
    f, rows = load(sys.argv[1])
    if sys.argv[2] == 're':
        rx = re.compile(sys.argv[3])
        n = 0
        for i, (a, b) in enumerate(rows):
            if rx.search(a) or rx.search(b):
                print(i, a); print('   ', re.sub(r' \^\S+$', '', b)); n += 1
        print('n =', n)
    else:
        s, e = int(sys.argv[2]), int(sys.argv[3])
        for i, (a, b) in enumerate(rows[s:e], s):
            print(a); print('   ', re.sub(r' \^\S+$', '', b))
