"""«In this context,» -> «Of these,» / «Therein,» as in pi-1 (user, 2026-12-03 "Therein and of these sounds good", 2026-12-05 for pi-2).
«Of these,» = the thing asked about is an item of a list given just before, under the same heading; «Therein,» = there is no such list.
plan() -> [(segment id, number in the segment, word, asked, the list line or '')]. usage: tattha.py  (prints the plan by section)"""
import re, sys, collections, pathlib
R = pathlib.Path(__file__).resolve().parents[4]
F = R / '3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/pi-2-english-plain.md'
W = re.compile(r'([Ii])n this context,')
ID = re.compile(r'\s\^([0-9A-Za-z-]+)\s*$')
clean = lambda s: re.sub(r'\[\^\w+\]', '', s.replace(' ↩️', ''))


def norm(s):
    s = re.sub(r'["“”?.:;]', '', s).strip().lower(); p = None
    while p != s: p = s; s = re.sub(r'^(\(\w+\.? ?\w*\)|and|or|namely|the|an|a|there is|there are|some is|some are) ', '', s).strip()
    return s


def lines():
    """(heading path, segment id, text) for every line; a segment's id is on its last line."""
    out, buf, heads = [], [], {}
    for l in F.read_text('utf-8').replace('\r\n', '\n').split('---\n', 2)[2].split('\n'):
        if l.startswith('#'):
            n = len(l) - len(l.lstrip('#')); heads = {k: v for k, v in heads.items() if k < n}; heads[n] = re.sub(r'\s\^\S+\s*$', '', l.lstrip('# ')); continue
        if not l.strip() or l.startswith('![[') or re.match(r'\[\^\w+\]:', l): continue
        m = ID.search(l); buf.append(clean(ID.sub('', l)))
        if m: out += [(tuple(heads[k] for k in sorted(heads) if k > 2), m[1], x) for x in buf]; buf = []
    return out


def items(t):
    """The items of every list in a piece of text (3 or more by commas, or 2 by «and»), as plain phrases."""
    got = {}
    for s in re.split(r'(?<=[.?!])\s+|\s[–]\s|: ', t):
        if re.match(r'(Whatever|"|With ignorance|When one is spoken|In bodily|One is a monk|Equanimity, mindfulness, clear|sorrow, sorrowing|Covetousness, ill will, and wrong)', s): continue
        ps = [norm(re.sub(r' (is|are) (suffering|called .*)$', '', x.strip())) for x in re.split(r'[,;] ', s)]
        if len(ps) == 1 and ' and ' in s: ps = [norm(x) for x in s.split(' and ', 1)]
        if len(ps) > 1:
            if ' and ' in ps[-1] and len(ps) > 2 and not re.match('and', ps[-1]): ps += [norm(x) for x in ps[-1].split(' and ')]
            for p in ps: got.setdefault(p, s)
    return got


ADJ = 'past future present internal external gross subtle inferior superior far near'.split()


def plan():
    out, seen, head, cnt = [], {}, None, collections.Counter()
    for h, i, t in lines():
        if h[:2] != head: seen, head = {}, h[:2]                        # a list counts for its whole method (####)
        pos = 0
        for m in W.finditer(t):
            for k, v in items(t[pos:m.start()]).items(): seen[k] = v
            pos = m.end()
            q = re.match(r'\s+(?:what|who) (?:is|are) ([^?]*)\?', t[m.end():]); a = norm(q[1]) if q else ''
            cnt[i] += 1
            k = next((x for x in (a, re.sub(r'^suffering of ', '', a), a.split(' ')[0] if a.split(' ')[0] in ADJ else '') if x and x in seen), None)
            out.append((h, i, cnt[i], 'Of these,' if k else 'Therein,', q[1] if q else t[m.end():m.end() + 60], seen.get(k, '')))
        for k, v in items(t[pos:]).items(): seen[k] = v
    return [(h, i, n, rule(h, i, w), a, s) for h, i, n, w, a, s in out]


def rule(h, i, w):
    """Sections where the pattern above is right for some of a list's items only: the whole list gets the same word."""
    c, m = h[0], h[1] if len(h) > 1 else ''
    if 'Aggregates' in c or 'Truths' in c or 'Faculties' in c or 'Training' in c or 'Heart of' in c or ('Boundless' in c and 'Abhidhamma' in m): return 'Of these,'
    if 'Spiritual Power' in c and i < '2-457': return 'Therein,'
    if 'Minor' in c and 'Ones' in m or i in ('2-U9', '2-U15', '2-U19', '2-931', '2-U20', '2-U29'): return 'Therein,'
    return w


if __name__ == '__main__':
    P = plan(); print(len(P), collections.Counter(x[3] for x in P)); g = collections.OrderedDict()
    for h, i, n, w, a, s in P: g.setdefault((h[0][12:50], h[1][:50] if len(h) > 1 else ''), {}).setdefault(w, []).append((i, a))
    for k, v in g.items(): print(k[0], '|', k[1], '||', ' || '.join(f"{w} {len(x)}: " + ', '.join(f'{i[2:]} {a[:34]}' for i, a in x[:4]) for w, x in v.items()))
