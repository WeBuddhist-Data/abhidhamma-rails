import sys, re
R = r'D:\Work\OpenPecha\abhidhamma-rails'
CH = '4-01-kilesagocchaka.md'
def load(p):
    out = []
    for l in open(p, encoding='utf-8'):
        l = l.rstrip('\n').strip()
        if l:
            out.append(l)
    return out
pi = load(R + r'\AI_translation\pali\pi-7_split_chapters' + '\\' + CH)
vi = load(R + r'\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters' + '\\' + CH)
if __name__ == '__main__':
    print(len(pi), len(vi))
    a, b = int(sys.argv[1]), int(sys.argv[2])
    for i in range(a, min(b, len(pi))):
        print(i, 'P', pi[i])
        print('   V', vi[i])
