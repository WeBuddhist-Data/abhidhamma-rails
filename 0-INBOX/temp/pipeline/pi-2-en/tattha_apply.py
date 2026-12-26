"""Writes the words of tattha.py into every pi-2 English file. Each place is checked: the words after it must be the same in every file.
usage: tattha_apply.py [--write]"""
import collections, glob, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.dont_write_bytecode = True
import tattha as T
TR = T.F.parent; A = T.R / 'AI_translation/english'
P = T.plan(); words = [p[3] for p in P]; after = lambda t, e: re.sub(r'[^a-zāīūṃṅñṭḍṇḷ]', '', re.sub(r'\[\^\w+\]|\^2-\w+|!\[\[[^\]]*\]\]|\[variant[^\]]*\]', '', t[e:e + 700]).lower())[:24]
main = T.F.read_text('utf-8'); ref = [after(main, m.end()) for m in T.W.finditer(main)]; body = len(P)
words.append('Of these,')                                             # variant 8: a question of the list in 2-916, the only one in the notes
chapters = sorted((A / 'pi-2-english-plain-rails_split_chapters').glob('*.md'), key=lambda f: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', f.name)])
todo = {'main': [T.F], 'subtitle': [TR / 'pi-2-english-plain-subtitle.md'], 'merged': [A / 'pi-2-english-plain.md'], 'chapters': chapters}
for name, fs in todo.items():
    n, c, bad, out = 0, collections.Counter(), 0, []
    for f in fs:
        t = f.read_bytes().decode('utf-8'); spots = list(T.W.finditer(t)); r, pos = '', 0
        for m in spots:
            k = after(t, m.end())
            if t[m.start() - 2:m.start()] == '[(' and (n >= len(ref) or k[:16] != ref[n][:16]):                      # chapters: the variant reading stands in the text
                c['in a variant'] += 1; r += t[pos:m.start()] + 'Of these,'; pos = m.end(); continue
            if n >= len(ref) or k[:16] != ref[n][:16]:
                bad += 1
                if bad < 4: print('   differs', f.name, n, k, ref[n] if n < len(ref) else '-')
            w = words[min(n, len(words) - 1)]; w = w.lower() if m[1] == 'i' else w; c[w] += 1; r += t[pos:m.start()] + w; pos = m.end(); n += 1
        out.append((f, r + t[pos:]))
    print(name, len(fs), 'files', n, 'places', dict(c), 'not the same place:', bad)
    if '--write' in sys.argv:
        assert not bad and n in (len(ref), body), name
        for f, t in out:
            x = f.with_suffix('.tmp'); x.write_bytes(t.encode('utf-8')); os.replace(x, f)
