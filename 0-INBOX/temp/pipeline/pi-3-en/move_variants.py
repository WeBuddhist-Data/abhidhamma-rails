"""English pi-3 (user, 2026-12-04): the variants in the text become durchens, as in pi-1, 2 and 7.
Start: the copy in 3-TRANSFORMATIONS (its …pe… are right). Writes
  AI_translation/english/pi-3-english-plain.md          all 11 variants, translated, with the Pāli's numbers and ↩️
  3-TRANSFORMATIONS/…/pi-3-english-plain.md             only the variants that are not just another spelling
  3-TRANSFORMATIONS/…/pi-3-english-plain-subtitle.md    one block per ↩️ piece
The chapter files in AI_translation still have the brackets: run this again after a rebuild from them.
The first run reads the old copy from git (commit BASE), so it can be run again. usage (repo root): python -X utf8 -B move_variants.py [--write]"""
import pathlib, re, subprocess, sys
H = pathlib.Path(__file__).resolve().parent; R = H.parents[3]
sys.path.insert(0, str(H.parent / 'pi-2-subtitle-markers'))
from make_subtitle_copy import body as subtitle_body
BASE = '8f54574d'
WRITE = '--write' in sys.argv
D = '3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/'
N, S, A = D + 'pi-3-english-plain.md', D + 'pi-3-english-plain-subtitle.md', 'AI_translation/english/pi-3-english-plain.md'
git = lambda f: subprocess.run(['git', 'show', f'{BASE}:{f}'], capture_output=True, cwd=R, check=True).stdout.decode('utf-8').replace('\r\n', '\n')
rd = lambda f: (R / f).read_bytes().decode('utf-8').replace('\r\n', '\n')
sp = lambda t: re.match(r'---\n(.*?\n)---\n(.*)\Z', t, re.S).groups()
ID = re.compile(r'\s\^([0-9A-Za-z-]+)\s*$')
ED = {'sī.': 'Sri Lankan edition', 'syā.': 'Thai edition', 'ka.': 'Cambodian edition', 'pī.': 'Pali Text Society edition', 'bahūsu': 'many editions', '?': "editor's suggestion"}
# number: (words in the text, the other readings). The same words = only another spelling, dropped from the copies.
NOTES = {
 1: ('becoming through action', ['becoming through action with clinging as condition']),
 2: ('States with a limited object', ['States with a limited object']),
 3: ('states that are not roots and are without roots', ['states that are not roots and are without roots (likewise in the question section on pairs in the Vibhaṅga)']),
 4: ('again', ['again']),
 5: ('from becoming through action', ['from becoming through action with clinging as condition']),
 6: ('the shorter intermediate section', ['the shorter intermediate section']),
 7: ('thirty kinds', ['thirty kinds']),
 8: ('states that are not roots but have roots', ['states that are not roots but have roots'] * 2),
 9: ('two: this is their range', ['twenty-two']),
 10: ('those states', ['states that are not roots but have roots']),
 11: ('states without an object', ['states not grasped-at']),
}
KEEP = [1, 5, 9, 10, 11]
# the ↩️ in these segments: each cut stands right after these words, as in the Pāli
CUTS = {
 '3-66': ['included in one aggregate,'],
 '3-112': ['without roots[^d3]:', 'eighteen elements.'],
 '3-178': ['excluded in terms of elements:', 'those states excluded?', 'seventeen elements.', 'the visible with impact,'],
 '3-182': ['joy faculty…', 'mindfulness faculty…', 'the knowledge faculty…', 'six sense bases as condition…', 'from clinging with craving as condition…', 'included in terms of elements…pe…'],
 '3-190': ['subject to defilement…', 'in terms of aggregates,', 'those states included?', 'one element.', 'fourteen beyond.'],
 '3-192': ['joy faculty…', 'mindfulness faculty…', 'the knowledge faculty…', 'six sense bases as condition…', 'with lamentation…', 'a right effort…', 'factors of awakening…', 'with attention….',
           'with taints…', 'with states that are defilements…', 'also associated with defilements', 'included in terms of elements;', 'included in terms of elements:', 'those states included?', 'dependent origination;'],
 '3-227': ['associated with defilements…', 'but not defilements…@2', 'to be abandoned by seeing…', 'whose roots are to be abandoned by seeing…', 'with applied thinking…', 'accompanied by rapture…', 'not of the sense sphere…',
           'not included within the planes…', 'unsurpassable states…', 'excluded in terms of elements;', 'excluded in terms of elements:', 'those states excluded?', 'mentality and material form;', 'what accompanies;'],
}


def blocks(body):
    o, b = {}, []
    for l in body.split('\n'):
        if not l.strip() or l.startswith(('![[', '#')) or re.match(r'\[\^\w+\]:', l): assert not b or not l.strip(); continue
        b.append(l); m = ID.search(l)
        if m: assert m[1] not in o; o[m[1]] = b; b = []
    assert not b
    return o


pali = sp(rd('1-SOURCES/Text/pi-3.md'))[1]; pb = blocks(pali)
pdef = {int(n): d for n, d in re.findall(r'(?m)^\[\^d(\d+)\]: (.*)$', pali)}
where = {int(m): k for k, v in pb.items() for m in re.findall(r'\[\^d(\d+)\]', '\n'.join(v))}
assert list(where) == list(pdef) == list(NOTES)
fm, text = sp(git(N))
BR = re.compile(r' \[(?!\^)[^\[\]]*\]')
tb = blocks(text); assert list(tb) == list(pb)
for n, k in where.items():
    old = '\n'.join(tb[k]); assert len(BR.findall(old)) == 1, (k, BR.findall(old))
    new = BR.sub(f'[^d{n}]', old); assert new.split(f'[^d{n}]')[0].endswith(NOTES[n][0]), (n, new.split(f'[^d{n}]')[0][-60:])
    if k in CUTS:
        new = new.replace(' ↩️', ''); pos = 0
        for c in CUTS[k]:
            c, _, rep = c.partition('@')
            for _ in range(int(rep or 1)): i = new.find(c, pos); assert i >= 0, (k, c); pos = i + len(c)
            new = new[:pos] + ' ↩️' + new[pos:]; pos += 4
    assert text.count(old) == 1; text = text.replace(old, new)
assert not BR.findall('\n'.join(l for l in text.split('\n') if not l.startswith('!'))), 'a bracket is left'


def definition(n, num):
    lem, var = NOTES[n]; eds = re.findall(r'༼(.*?)༽', pdef[n]); assert len(eds) == len(var), n
    return f'[^d{num}]: {lem} ' + ' '.join(f'༼{" | ".join(ED[e.strip()] for e in g.split("|"))}༽ {v}' for g, v in zip(eds, var))


text = text.rstrip('\n') + '\n'
full = text + '\n' + '\n'.join(definition(n, n) for n in NOTES) + '\n'
new = {n: i + 1 for i, n in enumerate(KEEP)}
copy = re.sub(r'\[\^d(\d+)\]', lambda m: f'[^d{new[int(m[1])]}]' if int(m[1]) in new else '', text) + '\n' + '\n'.join(definition(n, new[n]) for n in KEEP) + '\n'
ai_fm, ai_old = sp(git(A)); ai = re.sub(r'!\[\[.*?\]\]\n\n?', '', full)

# checks
bare = lambda t: re.sub(r'\s+', '', re.sub(r'\[\^d\d+\]', '', re.sub(r'(?m)^\[\^d\d+\]: .*$', '', re.sub(r'!\[\[.*?\]\]', '', t))).replace('↩️', '').replace('…pe…', '…'))
print('AI_translation: text as before, without the brackets:', bare(ai) == re.sub(r'\s+', '', BR.sub('', ai_old)).replace('…pe…', '…'))
print('copy: text as before, without the brackets:', bare(copy) == bare(BR.sub('', sp(git(N))[1].replace(' ↩️', ''))))
for name, t in (('AI_translation', ai), ('copy', copy)):
    b = blocks(t); ar = lambda v: [l.count('↩️') for l in v]
    print(name, '| segments', len(b), list(b) == list(pb), '| lines as the Pāli', all(len(b[k]) == len(pb[k]) for k in b), '| …pe… as the Pāli', [k for k in b if '\n'.join(b[k]).count('…pe…') != '\n'.join(pb[k]).count('…pe…')],
          '| ↩️', t.count('↩️'), pali.count('↩️'), 'segments where the number differs', [k for k in b if sum(ar(b[k])) != sum(ar(pb[k]))], '| lines', len([k for k in b if ar(b[k]) != ar(pb[k])]), [k for k in where.values() if ar(b[k]) != ar(pb[k])])
print('durchens per segment as the Pāli:', all(re.findall(r'\[\^d\d+\]', '\n'.join(blocks(ai)[k])) == re.findall(r'\[\^d\d+\]', '\n'.join(pb[k])) for k in pb))
if WRITE:
    (R / A).write_bytes(f'---\n{ai_fm}---\n{ai}'.encode('utf-8')); (R / N).write_bytes(f'---\n{fm}---\n{copy}'.encode('utf-8'))
    sfm, sold = sp(git(S)); sb = '\n' + subtitle_body(R / N, '1-SOURCES/Text/pi-3-subtitle.md'); (R / S).write_bytes(f'---\n{sfm}---\n{sb}'.encode('utf-8'))
    b, o, p = blocks(sb), blocks(sold), blocks(sp(rd('1-SOURCES/Text/pi-3-subtitle.md'))[1])
    print('subtitle copy: segments', len(b), '= the Pāli', list(b) == list(p), '= before', list(b) == list(o), '| changed', sum(b[k] != o[k] for k in b), '| more lines than before', [k for k in b if len(b[k]) > len(o[k])], 'fewer', [k for k in b if len(b[k]) < len(o[k])])
    print('written')
print('\n'.join(l for l in full.split('\n') if l.startswith('[^d')), '\n\n' + '\n'.join(l for l in copy.split('\n') if l.startswith('[^d')))
