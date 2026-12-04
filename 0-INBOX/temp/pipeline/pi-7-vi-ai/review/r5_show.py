import sys, re, os
R = r"D:\Work\OpenPecha\abhidhamma-rails"
P = R + r"\AI_translation\pali\pi-7_split_chapters"
V = R + r"\AI_translation\vietnamese\pi-7-vietnamese-plain-rails_split_chapters"
CH = ["3-01-hetugocchaka.md", "3-02-culantaraduka.md", "3-03-asavagocchaka.md", "3-04-sannojanagocchaka.md"]


def load(ch):
    a = [l.rstrip("\n") for l in open(os.path.join(P, ch), encoding="utf-8") if l.strip()]
    b = [l.rstrip("\n") for l in open(os.path.join(V, ch), encoding="utf-8") if l.strip()]
    return a, b


BID = re.compile(r"\s*\^([0-9A-Za-z-]+)\s*$")


def segs(lines):
    """group lines by trailing block id: list of (id, [lines])"""
    out, cur = [], []
    for l in lines:
        m = BID.search(l)
        cur.append(l)
        if m:
            out.append((m.group(1), cur))
            cur = []
    if cur:
        out.append((None, cur))
    return out


if __name__ == "__main__":
    for ch in CH:
        a, b = load(ch)
        sa, sb = segs(a), segs(b)
        print(ch, len(a), len(b), len(sa), len(sb), [x[0] for x in sa] == [x[0] for x in sb],
              sum(map(len, a)), sum(map(len, b)), sa[0][0], sa[-1][0], len([1 for l in a if l.startswith("#")]), len(set(a)))
