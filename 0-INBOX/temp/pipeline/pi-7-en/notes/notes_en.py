"""English pi-7 (user, 2026-12-04: "process just like pi-1 English, like we did for variant and footnotes"): the inline notes become
durchens [^dN] and footnotes [^fN]. Reads the merged file and the track copy, writes drafts here; --write puts them in place.
  merged file (AI_translation): all 22 durchens with the Pāli's numbers; a spelling variant reads the same as the text; the 5 {…} remarks stay inline, as in the Pāli
  track copy (3-TRANSFORMATIONS): only the variants that change the meaning, the 3 count remarks as durchens, the 2 long remarks as footnotes
usage (from the repo root): python -X utf8 notes_en.py [--write]"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent; R = H.parents[4]
A = R / 'AI_translation/english/pi-7-english-plain.md'
T = R / '3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/pi-7-english-plain.md'
PALI = (R / '1-SOURCES/Text/pi-7.md').read_text('utf-8').replace('\r', '')
EDITION = {'sī.': 'Sri Lankan edition', 'syā.': 'Thai edition', 'ka.': 'Cambodian edition', 'sabbattha': 'all editions', '?': "editor's suggestion"}
# number: the words of the text before the marker, and the other reading where the meaning differs
LEM = {1: 'a root condition', 2: 'sometimes', 3: 'edible', 4: 'in the formless world', 5: 'the abandoned defilements', 6: 'the suppressed defilements',
       7: 'from a different moment', 8: 'the series based on not-root', 9: 'chatters idly', 10: 'from a different moment', 11: 'should be counted',
       12: 'Wholesome and unwholesome action is a strong-support condition for a result', 13: 'should be worked out', 14: 'For not-proximity',
       15: 'from a different moment', 16: 'leading to accumulation', 17: 'neither learner nor adept', 18: 'that same jhāna', 19: 'that same base',
       20: 'The base of infinite space', 21: 'sloth and torpor', 22: 'sloth'}
DIFF = {9: 'speaks harshly, chatters idly', 11: 'should be taken',
        12: 'What is wholesome and unwholesome is a strong-support condition for the result of action',
        18: 'the first jhāna', 19: 'the base of neither perception nor non-perception', 20: 'The functional state of the base of infinite space'}
EXTRA = {16: 'and so too below', 19: 'to be checked in the other triads', 20: 'and so too in three places below'}
COUNT = '[variant: hetuyā aṭṭha?]'                       # {hetuyā aṭṭha?}: "eight for root?"
F1 = '"States" here translates the Pāli word *dhamma*.'
F1AT = 'for the states associated with roots and the material form produced by them.'
CUTS = [('Dependent on a state that is not wholesome and not one that is clung to and subject to clinging[^f2]', 'Dependent on a state that is not wholesome ↩️ and not one that is clung to and subject to clinging[^f2]'),
        ('both a state that is not mundane and a state that is not supramundane arise through the root condition.) ↩️[^f3] (3)',
         'both a state that is not mundane ↩️ and a state that is not supramundane arise through the root condition.)[^f3] (3)')]
NOTE = re.compile(r' \[variant(?: note)?: ([^\]]*)\]')
rd = lambda f: f.read_bytes().decode('utf-8').replace('\r\n', '\n')
pdefs = re.findall(r'(?m)^\[\^d(\d+)\]: (.*)$', PALI)
assert [int(n) for n, _ in pdefs] == list(LEM)


def ddef(n):
    """the Pāli's durchen with English words: the same editions, in the same order"""
    reads = re.findall(r'༼([^༽]*)༽ ([^༼]*)', pdefs[n - 1][1]); v = DIFF.get(n, LEM[n])
    return f'{LEM[n]} ' + ' '.join('༼' + ' | '.join(EDITION[x.strip().lower()] for x in s.split(' | ')) + '༽ ' + v for s, _ in reads) + (f' ({EXTRA[n]})' if n in EXTRA else '')


def build(text, track):
    text = text.rstrip('\n'); assert '[^' not in text
    assert text.count(F1AT) == 1
    # durchen 11 belongs to "should be counted", earlier in its sentence
    a = 'too should be counted without confusion'; assert text.count(a) == 1 and text.count(' [variant: gahetabbaṃ (Syā.)]') == 1
    text = text.replace(' [variant: gahetabbaṃ (Syā.)]', '').replace(a, 'too should be counted [variant: gahetabbaṃ (Syā.)] without confusion')
    n, d, f, dd, ff = 0, 0, 1, [], [F1]

    def one(m):
        nonlocal n, d, f
        raw = m[0].strip()
        if raw == COUNT:
            if not track: return m[0]
            d += 1; w = re.search(r'(\w+ for root)$', text[:m.start()].replace(' ↩️', ''))[1]
            dd.append(f"{w} ༼editor's suggestion༽ eight for root"); return f'[^d{d}]'
        if raw.startswith('[variant note'):
            if not track: return m[0]
            f += 1; s = m[1]; ff.append(f"Editor's note in the Pāli: {s}" + ('' if s.endswith('?') else '.')); return f'[^f{f}]'
        n += 1
        first = re.match(r"[^\s,(]+", m[1])[0].lower()                     # the note must be the Pāli's note number n
        assert first in pdefs[n - 1][1].lower(), (n, raw, pdefs[n - 1])
        if track and n not in DIFF: return ''
        d += 1; dd.append(ddef(n)); return f'[^d{d}]'
    out = NOTE.sub(one, text); assert n == 22
    ff = [x.replace(' ↩️', '') for x in ff]
    if track:                                             # the Pāli's pieces hold the two {…} remarks: cut inside the sentence instead
        for x, y in CUTS:
            assert out.count(x) == 1, x
            out = out.replace(x, y)
    out = out.replace(F1AT, F1AT.replace('the states', 'the states[^f1]'))
    return (out + '\n\n' + '\n'.join(f'[^f{i + 1}]: {x}' for i, x in enumerate(ff)) + '\n\n' + '\n'.join(f'[^d{i + 1}]: {x}' for i, x in enumerate(dd)) + '\n')


if __name__ == '__main__':
    bare = lambda t: re.sub(r'\[\^[df]\d+\]', '', re.sub(r'(?m)^\[\^[df]\d+\]: .*\n?', '', NOTE.sub('', t.replace(' ↩️', '')))).rstrip()
    for name, src, track in (('merged', A, False), ('track', T, True)):
        old = rd(src); new = build(old, track); s = new.replace(' ↩️', '')
        (H / f'draft-{name}.md').write_bytes(new.encode('utf-8'))
        defs = re.findall(r'(?m)^\[\^d(\d+)\]: (.*?) ༼', new); refs = re.findall(r'\[\^d(\d+)\](?!:)', new)
        print(name, '| durchens', len(defs), 'in order', refs == [x for x, _ in defs] == [str(i + 1) for i in range(len(defs))],
              '| words before the marker differ:', [x for x, l in defs if not s[:s.index(f'[^d{x}]')].replace('\n', ' ').endswith(l)],
              '| footnotes', re.findall(r'\[\^f(\d+)\](?!:)', new), '| text otherwise the same:', bare(old) == bare(new), '| markers', old.count('↩️') == new.count('↩️'), '| notes left inline:', len(NOTE.findall(new)))
        if '--write' in sys.argv:
            assert rd(src) == old; src.write_bytes(new.encode('utf-8')); print('   written', src.name)
