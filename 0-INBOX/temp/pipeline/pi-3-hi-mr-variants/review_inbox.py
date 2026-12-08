"""Read-only checks of lobsangshakya's pi-3 Hindi/Marathi inbox output (pi-{N}-std-terms/plain-out) against the Pāli root."""
import re, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[4]
N = sys.argv[1] if len(sys.argv) > 1 else '3'
P = R / (sys.argv[2] if len(sys.argv) > 2 else f'0-INBOX/temp/pipeline/pi-{N}-std-terms/plain-out')
rd = lambda p: p.read_bytes().decode('utf-8').replace('\r\n', '\n')
ID = re.compile(r' \^([0-9A-Za-z-]+)$')
def blocks(t):
    m0 = re.match(r'---\n.*?\n---\n(.*)\Z', t, re.S); body = m0.group(1) if m0 else t
    out, cur = [], []
    for l in body.split('\n'):
        if l.startswith('![[') or re.match(r'\[\^[df]\d+\]:', l): continue
        cur.append(l); m = ID.search(l)
        if m: out.append((m.group(1), '\n'.join(c for c in cur if c.strip()))); cur = []
    return out
pali = blocks(rd(R / f'1-SOURCES/Text/pi-{N}.md'))
pid = [b for b, _ in pali]; ptxt = dict(pali)
for L, D in (('hindi', 'hi-Contemporary-Hindi-Abhidhamma'), ('marathi', 'mr-Contemporary-Marathi-Abhidhamma')):
    ai = rd(P / f'AI_translation/{L}/pi-{N}-{L}-plain.md'); tr = rd(P / f'3-TRANSFORMATIONS/Translations/{D}/pi-{N}-{L}-plain.md')
    for name, t in (('AI', ai), ('track', tr)):
        b = blocks(t); ids = [x for x, _ in b]
        print(f'{L} {name}: blocks {len(ids)} (Pāli {len(pid)}) same ids in order: {ids == pid}', end=' | ')
        body = t.split('\n---\n', 1)[1]
        print('dashes', len(re.findall('[—–]', body)), end=' | ')
        pe = [x for x, s in b if s.count('पे०') != ptxt.get(x, '').count('…pe…')]
        print('…पे०… count differs', pe[:5], end=' | ')
        cuts = [x for x, s in b if s.count('↩️') != ptxt.get(x, '').count('↩️')]
        print('↩️ count differs', cuts[:5])
        txt = '\n'.join(s for _, s in b)
        br = [m for m in re.findall(r'\[[^\]^]*\]|\([^)]*\)', txt) if not re.match(r'\[(पाठभेद|वर्तनी-भेद|लेखनभेद)', m)]
        print('   brackets/parens other than notes:', len(br), br[:8])
        marks = re.findall(r'\[\^f(\d+)\]', txt); defs = re.findall(r'^\[\^f(\d+)\]:', t, re.M)
        print('   footnotes: markers', len(marks), 'defs', len(defs), 'in order once each', marks == [str(i) for i in range(1, len(marks) + 1)] == defs,
              '| in a heading', [x for x, s in b if s.startswith('#') and '[^' in s])
        dm = re.findall(r'\[\^d(\d+)\]', txt)
        print('   durchen markers', dm, re.findall(r'^\[\^d\d+\]:.*', t, re.M)[:5])
    # chapters
    ch = sorted((P / f'AI_translation/{L}/pi-{N}-{L}-plain-rails_split_chapters').glob('*.md'), key=lambda p: (p.name != 'preamble.md', int(p.name.split('-')[0]) if p.name[0].isdigit() else 0))
    cb = [x for c in ch for x in blocks(rd(c))]
    print(f'{L} chapters: blocks {len(cb)} same text as the book file: {cb == blocks(ai)}')
    # AI vs track text (track without durchens, AI without inline notes)
    a = {x: re.sub(r' ?\[(पाठभेद|वर्तनी-भेद|लेखनभेद)[^\]]*\]', '', s) for x, s in blocks(ai)}
    tb = {x: re.sub(r'\[\^d\d+\]', '', s) for x, s in blocks(tr)}
    print(f'{L}: AI = track apart from the notes:', [x for x in a if a[x] != tb.get(x)][:8])
