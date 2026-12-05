import re, sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r8_show import pi, vi
from r8_uniq import ID, strip, split
import r8_frames as F
from r8_rest import iscount
print('== tails of framed')
d = collections.OrderedDict()
for k, (i, p, v) in enumerate(F.pairs):
    if k not in F.used: continue
    if '(' in re.sub(r'\(\d+\)', '', p): d.setdefault((p, v), ID[i])
for (p, v), i in d.items(): print(i, '\n P', p[-150:], '\n V', v[-200:])
print('== notes in count lines / words not in count vocabulary')
d = collections.OrderedDict()
for i in range(len(pi)):
    a, b = strip(pi[i]), strip(vi[i])
    if a.startswith('#') or not iscount(a): continue
    x = re.findall(r'\([^()]*[^\d()][^()]*\)', a); y = re.findall(r'\([^()]*[^\d()][^()]*\)', b)
    for p, v in zip(x, y): d.setdefault((p, v), []).append(ID[i])
    if len(x) != len(y): print('LEN', ID[i], x, y)
    # leftover sentences in count lines
    for p, v in zip(split(a), split(b)):
        if not re.search(r'\b(ekaṃ|dve|tīṇi|cattāri|pañca|cha|nava|satta|aṭṭha)\b', p): d.setdefault((p, v), []).append(ID[i])
for (p, v), i in d.items(): print(i[0], 'x%d' % len(i), p, '|', v)
print('== ambiguity')
rx = re.compile(r'khối (?:không )?có (sự hướng tâm|sự hân hoan|hạnh phúc đi kèm|sự bình thản đi kèm)(,| và) (sự hướng tâm|sự hân hoan|sự dễ chịu|sự bình thản)')
c = collections.Counter(); ids = collections.OrderedDict()
for i, v in enumerate(vi):
    for m in rx.finditer(v): c[m.group()] += 1; ids[ID[i]] = 1
print(c); print(' '.join(ids))
