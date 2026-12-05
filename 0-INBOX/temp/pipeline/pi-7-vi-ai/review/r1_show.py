# usage: r1_show.py <chapter> <from> <to> [pi|vi|both]   (line numbers of non-empty lines)
import sys, re, os
R = r'D:\Work\OpenPecha\abhidhamma-rails'
P = os.path.join(R, 'AI_translation', 'pali', 'pi-7_split_chapters')
V = os.path.join(R, 'AI_translation', 'vietnamese', 'pi-7-vietnamese-plain-rails_split_chapters')


def load(d, ch):
    with open(os.path.join(d, ch + '.md'), encoding='utf-8') as f:
        return [l.rstrip('\n') for l in f if l.strip()]


if __name__ == '__main__':
    ch = sys.argv[1]
    p, v = load(P, ch), load(V, ch)
    if len(sys.argv) == 2:
        print(ch, len(p), len(v), sum(map(len, p)), sum(map(len, v)))
        bad = 0
        for i, (a, b) in enumerate(zip(p, v)):
            x = re.search(r'\^(\S+)$', a); y = re.search(r'\^(\S+)$', b)
            if (x and x.group(1)) != (y and y.group(1)):
                bad += 1
                print('ID', i, a[-30:], b[-30:])
        print('bad ids', bad)
    else:
        a, b = int(sys.argv[2]), int(sys.argv[3])
        mode = sys.argv[4] if len(sys.argv) > 4 else 'both'
        for i in range(a, min(b, len(p))):
            if mode in ('pi', 'both'):
                print(i, 'P', p[i])
            if mode in ('vi', 'both'):
                print(i, 'V', re.sub(r'\s*\^\S+$', '', v[i]))
