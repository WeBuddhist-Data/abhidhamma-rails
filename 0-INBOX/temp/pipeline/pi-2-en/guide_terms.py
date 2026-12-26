"""Read only: wording in the guides (sections 1, 5, 8 and the title) that is tied to the verses but is not in the new verses of the day.
Q = in quote marks; T = the English next to a Pāli word; H = the word of the day. Also writes every guide's text to guides/ for reading."""
import re, sys, pathlib, io, contextlib
sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True; A = sys.argv[1:]; sys.argv = ['x']
with contextlib.redirect_stdout(io.StringIO()): import daily_readings as Z
W = lambda s: ' ' + ' '.join(re.sub(r"[^a-zāīūṃṅñṭḍṇḷ' ]+", ' ', re.sub(r'[*_]', '', s).lower().replace('’', "'")).split()) + ' '
def guide(d):
    t = (Z.DAYS / f'day-{d:03d}.md').read_text('utf-8'); b = t.split('---\n', 2)[2]
    p = {i: re.search(rf'(?m)^## {i}\. ', b).start() for i in (1, 2, 4, 5, 6, 8)}
    ns = re.findall(r'(?m)^\*\*v\. (\w+)\.\*\*', b[p[4]:p[5]])
    r = Z.order[Z.order.index('2-' + ns[0]):Z.order.index('2-' + ns[-1]) + 1]
    return b[:p[2]] + b[p[5]:p[6]] + b[p[8]:], r
def rows(d):
    g, r = guide(d); V = W(' '.join(' '.join(Z.new[x]) for x in r)); o = []
    for q in re.findall(r'[“"]([^”"\n]{2,300})[”"]', g):
        if W(q) not in V: o.append(('Q', q))
    for m in re.finditer(r'(?m)^### (.*?) — (.*)$', g): o.append(('H' if W(m[2]) not in V else 'h', m[1] + ' = ' + m[2]))
    for m in re.finditer(r'([\w\' -]{3,45}?) \(\*([^*]+)\*\)', g): 
        if not any(W(' '.join(m[1].split()[-k:])) in V for k in (2, 1)): o.append(('T', m[1].strip() + ' (' + m[2] + ')'))
    for m in re.finditer(r'\*([^*\n]{3,40})\*,? (?:\(([^)\n]{3,60})\)|means ([^.—;,\n]{3,60})|is ([^.—;,\n]{3,40}))', g):
        x = m[2] or m[3] or m[4]
        if W(re.sub(r'^(an?|the) ', '', x)) not in V: o.append(('T', m[1] + ' = ' + x))
    return o
if __name__ == '__main__':
    n = 0
    for d in range(78, 174):
        o = rows(d); n += sum(k != 'h' for k, _ in o); print(d, ' | '.join(f'{k}: {x}' for k, x in o))
    print(n)
