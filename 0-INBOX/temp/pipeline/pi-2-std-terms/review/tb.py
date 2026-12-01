"""Reviewer helper: parse termbases and list changed senses (plain -> std)."""
import re, sys, os

ROOT = '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails'
D = ROOT + '/0-INBOX/temp/pipeline/pi-2-std-terms'
P1 = ROOT + '/0-INBOX/temp/pipeline/pi-1-std-terms'
FILES = {
    'hi': (ROOT + '/AI_translation/hindi/pi-2-pali-hindi-termbase-plain.md', D + '/pi-2-pali-hindi-termbase-std.md',
           P1 + '/pi-1-pali-hindi-termbase-std.md'),
    'mr': (ROOT + '/AI_translation/marathi/pi-2-pali-marathi-termbase-plain.md', D + '/pi-2-pali-marathi-termbase-std.md',
           P1 + '/pi-1-pali-marathi-termbase-std.md'),
}


def parse_line(line):
    m = re.match(r'^(.*?): \{(.*)\}\s*$', line)
    if not m:
        return None, []
    key, body = m.group(1), m.group(2)
    senses = []
    for part in body.split('; '):
        if ': ' in part:
            g, r = part.rsplit(': ', 1)
        else:
            g, r = part, ''
        senses.append((g, r))
    return key, senses


def load(path):
    out = []
    with open(path, encoding='utf-8') as f:
        for i, line in enumerate(f, 1):
            line = line.rstrip('\n')
            k, s = parse_line(line)
            out.append((i, k, s, line))
    return out


def changed(lang):
    plain, std, _ = FILES[lang]
    P = load(plain); S = load(std)
    res = []
    for (i, k1, s1, l1), (j, k2, s2, l2) in zip(P, S):
        if l1 != l2:
            res.append((i, k2, s1, s2))
    return res


if __name__ == '__main__':
    lang = sys.argv[1]
    for i, k, s1, s2 in changed(lang):
        pr = ' | '.join(r for g, r in s1)
        sr = ' | '.join(r for g, r in s2)
        print(f'{i}\t{k}\t{pr}\t=>\t{sr}')
