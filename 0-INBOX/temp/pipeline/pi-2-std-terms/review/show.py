"""Reviewer helper: show entries whose key matches a regex: plain HI, std HI, std MR, pi-1 HI/MR approved."""
import re, sys
sys.path.insert(0, '/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-std-terms/review')
from tb import FILES, load


def kmap(path):
    d = {}
    for i, k, s, line in load(path):
        if k is not None:
            d.setdefault(k, (i, s))
    return d


def main():
    pat = re.compile(sys.argv[1])
    field = sys.argv[2] if len(sys.argv) > 2 else 'key'  # key | hi | mr | gloss
    show_plain = '-p' in sys.argv
    show_p1 = '-1' in sys.argv
    hp, hs, h1 = FILES['hi']; mp, ms, m1 = FILES['mr']
    HP, HS, MS, MP = kmap(hp), kmap(hs), kmap(ms), kmap(mp)
    H1, M1 = kmap(h1), kmap(m1)
    for k, (i, s) in HS.items():
        ms_ = MS.get(k, (None, []))[1]
        if field == 'key':
            hit = pat.search(k)
        elif field == 'hi':
            hit = any(pat.search(r) for g, r in s)
        elif field == 'mr':
            hit = any(pat.search(r) for g, r in ms_)
        else:
            hit = any(pat.search(g) for g, r in s)
        if not hit:
            continue
        print(f'[{i}] {k}')
        for n, (g, r) in enumerate(s):
            mr = ms_[n][1] if n < len(ms_) else '??'
            line = f'   {g[:70]} || HI {r} || MR {mr}'
            if show_plain:
                hp_ = HP.get(k, (0, []))[1]
                mp_ = MP.get(k, (0, []))[1]
                line += f' || pHI {hp_[n][1] if n < len(hp_) else "??"} || pMR {mp_[n][1] if n < len(mp_) else "??"}'
            print(line)
        if show_p1 and (k in H1 or k in M1):
            print(f'   pi-1 HI: {" | ".join(r for g, r in H1.get(k, (0, []))[1])} || pi-1 MR: {" | ".join(r for g, r in M1.get(k, (0, []))[1])}')


main()
