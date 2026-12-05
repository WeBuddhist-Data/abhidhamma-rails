import sys, re, os
B = r'D:\Work\OpenPecha\abhidhamma-rails\AI_translation'
P = os.path.join(B, 'pali', 'pi-7_split_chapters')
V = os.path.join(B, 'vietnamese', 'pi-7-vietnamese-plain-rails_split_chapters')


def load(d, ch):
    out = []
    for l in open(os.path.join(d, ch), encoding='utf-8'):
        l = l.rstrip('\n')
        if l.strip():
            m = re.search(r'\s\^(\S+)\s*$', l)
            out.append((m.group(1) if m else '', l[:m.start()] if m else l))
    return out


if __name__ == '__main__':
    ch, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    p, v = load(P, ch), load(V, ch)
    if len(sys.argv) > 4:
        print(len(p), len(v))
    for i in range(a, min(b, len(p))):
        print(f'{i}|{p[i][0]}{"" if p[i][0]==v[i][0] else " !! "+v[i][0]}\nP {p[i][1]}\nV {v[i][1]}')
