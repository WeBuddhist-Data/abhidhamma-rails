"""Read only: phrases the guides put in quote marks that are in the old English of the day's range but not in the new."""
import re, sys, pathlib
sys.argv = ['x']; sys.path.insert(0, str(pathlib.Path(__file__).parent))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import daily_readings as Z
old = {**Z.segments(Z.T / 'pi-2-english-plain-zeroshot.md')}; cur = {}
try: cur = Z.segments(Z.T / 'en-vibhanga-ai.md')
except Exception as e: print('en-vibhanga-ai not read', str(e)[:80])
N = lambda s: re.sub(r'[^a-zāīūṃṅñṭḍṇḷ ]+', ' ', re.sub(r'[*_]', '', s).lower()).split()
k = lambda s: ' ' + ' '.join(N(s)) + ' '
c = 0
for d in range(78, 174):
    t = (Z.DAYS / f'day-{d:03d}.md').read_text('utf-8'); b = t.split('---\n', 2)[2]
    p4, p5, p6 = (re.search(rf'(?m)^## {i}\. ', b).start() for i in (4, 5, 6)); ns = re.findall(r'(?m)^\*\*v\. (\w+)\.\*\*', b[p4:p5])
    r = Z.order[Z.order.index(f'2-{ns[0]}'):Z.order.index(f'2-{ns[-1]}') + 1]
    O = k(' '.join(' '.join((cur if d < 96 else old).get(x, old.get(x, []))) for x in r)); W = k(' '.join(' '.join(Z.new[x]) for x in r))
    g = b[:p4] + b[p5:p6] + b[re.search(r'(?m)^## 8\. ', b).start():]
    for q in re.findall(r'[“"]([^”"\n]{3,300})[”"]', g):
        if len(N(q)) >= 3 and k(q) in O and k(q) not in W: c += 1; print(d, repr(q[:200]))
print(c, 'quotes')
