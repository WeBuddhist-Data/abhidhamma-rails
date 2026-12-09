"""Russian pi-4: the variant notes in the text become durchens (user, 2026-12-05; prompt AI_translation/variants-to-durchens-prompt.md;
model pi-1-vi-ai/variants/move_variants_vi.py).

Reads AI_translation/russian/pi-4-russian-plain.md (inline notes «[вариант написания (Syā.): …]» / «[вариант чтения (…): …]»), the
track copy (the same text with the root-text transclusions and the ↩️ markers) and variants.tsv here (one row per note: the Pāli
root's durchen number K, the Russian lemma, the other reading in Russian, same in Russian yes / no). It refuses a file that already
has [^d. Writes
  AI_translation/russian/pi-4-russian-plain.md          every note as a durchen [^dK], K = the Pāli root's number, definitions at the
                                                        end «<lemma> ༼<editions>༽ <other reading>»
  3-TRANSFORMATIONS/…/pi-4-russian-plain.md             the track copy: transclusions, frontmatter and ↩️ kept; only the notes whose
                                                        other reading reads differently in Russian (same_in_ru = no), renumbered 1…n
                                                        in reading order (a build step, never a hand edit)
  3-TRANSFORMATIONS/…/pi-4-russian-plain-subtitle.md    one block per ↩️ piece (pi-2-subtitle-markers/make_subtitle_copy.py), its
                                                        frontmatter (library ids) kept
No heading has a note; there is no subtitle copy of pi-4. d71 is «[( ) нет в сингальской рукописи; …]». The source reference or
remark of a note goes in parentheses after the last reading (variants.tsv). In the track copy a reading the same as the text is left
out of a kept durchen (d68's Thai one), as English does.
The Pāli's own brackets with no siglum, [pisuṇāvāco] (^4-136) and [pakkavaṇṇī] (^4-159), «[вариант написания: …]» in Russian: inline
in AI_translation, out of the track copy (as English pi-4). The reference in ^4-182 stays inline in both, as in the Pāli.
Kept / dropped: checked against English and Hindi pi-4 (user, 2026-12-05).
↩️: 33 stood inside a note: such a ↩️ goes right after the note (after punctuation glued to it), or after the words MOVE gives,
where the Pāli's cut is.
The chapter files (AI_translation/russian/pi-4-russian-plain-rails_split_chapters/) keep the inline notes: after a new merge from
them, run this again (on a track copy that has the notes inline again).
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/pi-4-ru-variants/move_variants_ru.py [--write] [--out <dir>] [--cuts]
without --write a dry run: nothing in the vault is written; --out <dir> writes the three results there for a look;
--cuts prints the moved ↩️ next to the Pāli line."""
import csv, pathlib, re, sys, tempfile
H = pathlib.Path(__file__).resolve().parent; R = H.parents[3]
sys.path.insert(0, str(H.parent / 'pi-2-subtitle-markers'))
from make_subtitle_copy import body as subtitle_body  # noqa: E402
WRITE = '--write' in sys.argv
OUT = pathlib.Path(sys.argv[sys.argv.index('--out') + 1]) if '--out' in sys.argv else None
D = '3-TRANSFORMATIONS/Translations/ru-Contemporary-Russian-Abhidhamma/'
A, N, S = 'AI_translation/russian/pi-4-russian-plain.md', D + 'pi-4-russian-plain.md', D + 'pi-4-russian-plain-subtitle.md'
ROOT, ROOT_SUB = '1-SOURCES/Text/pi-4.md', '1-SOURCES/Text/pi-4-subtitle.md'
M = ' ↩️'
ED = {'sī.': 'шри-ланкийское издание', 'syā.': 'тайское издание', 'ka.': 'камбоджийское издание', 'kaṃ.': 'камбоджийское издание',
      'pī.': 'издание PTS', 'bahūsu': 'многие издания', 'sabbattha': 'все издания', '?': 'предложение редактора',
      'aṭṭhakathā': 'комментарий'}   # the commentary: the translator's word, as English «commentary»
RSIG = {'Sī.': 'sī.', 'Syā.': 'syā.', 'Ka.': 'ka.', 'Kaṃ.': 'ka.', 'Pī.': 'pī.', 'во многих изданиях': 'bahūsu',
        'во всех изданиях': 'sabbattha', '?': '?', 'комментарий': 'aṭṭhakathā'}
# a ↩️ that stood inside note K: put it right after these words of the segment (where the Pāli's cut is), not after the note
MOVE = {24: 'изворотливость, увёртливость,', 34: 'assavanoti],', 38: 'стекает и не задерживается;',   # d38: «перевёрнут, | вода…»
        39: 'по рассеянности рассыпал бы их,', 41: 'даже когда ему говорят неприятно,', 43: 'и недолго сохраняется;',
        44: 'красива, так и этот человек подобен ей.',   # d44: «Тем, от кого он | принимает» split the sentence
        48: 'болтает попусту,', 57: 'Но гнев у него остаётся надолго.', 60: 'где жизнь полна затруднений,',   # d60: «в бедной | семье»
        55: ['но не к чужому стаду,', 'ни к своему стаду, ни к чужому.'],   # ^4-162: two cuts inside the note («a. ↩️ ni. ↩️ 4.108»)
        63: ['не принимает через палку,', 'не принимает от женщины, живущей с мужчиной,'],   # ^4-174: the same («ma. ↩️ ni. ↩️ 2.7»)
        71: 'убито столько-то баранов,', 75: 'от недоброжелательности и злобы;', 78: 'принимает»,',   # d78: «а этот | принимает»
        83: 'прекрасной внешностью»,', 84: 'подшучивает над ним.', 85: 'idamaṭṭhitaṃyeva].', 88: 'считается среди них первой;',   # d83: «но сам | видит»
        89: 'в учениях, прежде не слышанных,', 90: 'совесть в отношении благих явлений,'}   # d90: «хороша | совесть»
# segment: [(the words a cut follows now, the words to put it after)]
FIX = {}
EXTRA = [' [вариант написания: pisuṇāvāco]', ' [вариант написания: pakkavaṇṇī]']   # out of the track copy only
rd = lambda p: pathlib.Path(p).read_bytes().decode('utf-8').replace('\r\n', '\n')
sp = lambda t: re.match(r'---\n(.*?\n)---\n(.*)\Z', t, re.S).groups()
ID = re.compile(r' \^([0-9A-Za-z-]+)$')
NOTE = re.compile(r' \[(?:вариант(?:ы)? (?:написания|чтения)(?!: (?:pisuṇāvāco|pakkavaṇṇī)\])[^\[\]]*|\( \) нет в сингальской рукописи[^\[\]]*)\]')
MARK = re.compile(r'\[\^d(\d+)\]')
GLUED = re.compile(r'[.,;:?!…”’)»]*')


def pid(p):
    if p.startswith('![['):
        return None
    m = ID.search(p.rstrip('\n').split('\n')[-1].replace(M, ''))
    return m[1] if m else None


# ---------------------------------------------------------------- inputs
book, tbook = rd(R / A), rd(R / N)
for f, t in ((A, book), (N, tbook)):
    if '[^d' in t:
        raise SystemExit(f'{f} already has durchens: merge it again from the chapter files first')
fm, body = sp(book); tfm, tbody = sp(tbook)
rows = list(csv.DictReader(open(H / 'variants.tsv', encoding='utf-8', newline=''), delimiter='\t'))
notes = {int(r['K']): r for r in rows if r['K']}
heads = [r for r in rows if not r['K']]
pali = rd(R / ROOT); pfm, pbody = sp(pali)
pdef = {int(n): d for n, d in re.findall(r'(?m)^\[\^d(\d+)\]: (.*)$', pali)}
pparas = {pid(p): p for p in pbody.split('\n\n') if pid(p)}
pnotes = {k: [int(n) for n in MARK.findall(p)] for k, p in pparas.items()}
assert sorted(notes) == sorted(pdef) == [int(n) for n in MARK.findall(re.sub(r'(?m)^\[\^d\d+\]: .*$', '', pbody))], 'notes not 1…K in reading order'
for k, r in notes.items():
    d = pdef[k]; pairs = re.findall(r'༼(.*?)༽ ([^༼]*)', d)
    assert d.split(' ༼')[0] == r['pali_lemma'] and r['sigla'] == ' ; '.join(g for g, _ in pairs) \
        and r['pali_variant'] == ' ; '.join(v.strip() for _, v in pairs), (k, d)
    assert k in pnotes[r['block']], (k, r['block'])
    assert len(r['ru_other'].split(' ; ')) == len(pairs), k
    assert r['same_in_ru'] in ('yes', 'no') and not re.search('[—–]', r['ru_other'] + r['ru_lemma']), k
paras = body.split('\n\n')
ids = [pid(p) for p in paras if pid(p)]
assert ids == list(pparas), 'the segments differ from the Pāli root'
LEAD = tbody[:len(tbody) - len(tbody.lstrip('\n'))]; tparas = tbody.strip('\n').split('\n\n')
assert '\n\n'.join(p.replace(M, '') for p in tparas if not p.startswith('![[')).strip('\n') == body.strip('\n'), \
    'the track copy without transclusions and ↩️ is not the book file'


def rsig(inner):
    """the sigla lists of a Russian note, «(Sī., Syā.): x» or «x (Pī.)»: every bracket made only of sigla (the readings carry
    remarks in many shapes, so only the sigla are compared)"""
    if 'нет в сингальской рукописи' in inner: return [['sī.']]   # d71
    gs = [[s.strip() for s in g.split(',')] for g in re.findall(r'\(([^()]*)\)', inner.replace(M, ''))]
    return [[RSIG[s] for s in g] for g in gs if all(s in RSIG for s in g)]


def mine_of(k):
    out = [(notes[n], n) for n in pnotes.get(k, [])]
    for r in heads:
        if r['block'] == k: out.append((r, None))
    return out


def convert(p, k, shifts=None, heads_out=None):
    """Paragraph p of segment k with its notes → the notes as [^dK] markers; a heading note goes."""
    mine = mine_of(k); ms = list(NOTE.finditer(p)); assert len(ms) == len(mine), (k, len(ms), len(mine))
    for m, (r, n) in reversed(list(zip(ms, mine))):
        got = rsig(m.group(0))
        want = [[s.replace('kaṃ.', 'ka.') for s in g.split(' | ')] for g in r['sigla'].split(' ; ')]
        assert got == want, (k, n, got, want)
        assert M not in m.group(0), (k, n)
        before, after = p[:m.start()], p[m.end():]
        if n is None:                               # the heading note
            assert p.startswith('#'); p = before + after
            if heads_out is not None: heads_out.append(k)
            continue
        lem = r['ru_lemma']   # in the track copy a ↩️ may stand inside the lemma, at a space
        hit = list(re.finditer(re.escape(lem).replace(r'\ ', r'(?: ↩️)?\ '), before)); assert hit, (k, n, lem); j = hit[-1].end()
        gap = before[j:]; assert len(gap) <= 20 and '[' not in gap and M not in gap, (k, n, gap)
        if gap and shifts is not None: shifts.append((n, k, gap))
        p = before[:j] + f'[^d{n}]' + gap + after
    return p


def out_of_notes(p, k):
    """A ↩️ inside a note goes right after the note (after glued punctuation), or after the MOVE words (a note with two ↩️ needs
    MOVE words for each). Returns (p, [K moved])."""
    moved = []
    for m, (r, n) in reversed(list(zip(NOTE.finditer(p), mine_of(k)))):
        c = m.group(0).count(M)
        if not c: continue
        assert n is not None, (k, n)
        e = m.end() + len(GLUED.match(p, m.end()).group(0)); assert p[e:e + 1] in (' ', '\n'), (k, n, p[e:e + 5])
        if n in MOVE:
            words = [MOVE[n]] if isinstance(MOVE[n], str) else MOVE[n]; assert len(words) == c, (k, n, c)
            p = p[:m.start()] + m.group(0).replace(M, '') + p[m.end():]
            for w in words:   # the occurrence nearest the note (a list may come twice in a segment)
                hits = [x.end() for x in re.finditer(re.escape(w), p)]; assert hits, (k, n, w)
                i = min(hits, key=lambda x: abs(x - m.start())); assert p[i] in ' \n' and not p.startswith(M, i), (k, n, w)
                p = p[:i] + M + p[i:]
        else:
            assert c == 1, (k, n, c)
            p = p[:m.start()] + m.group(0).replace(M, '') + p[m.end():e] + M + p[e:]
        moved += [n] * c
    return p, moved


# ---------------------------------------------------------------- AI_translation: every note a durchen
shifts, heads_done = [], []
conv = [convert(p, pid(p), shifts, heads_done) if pid(p) and NOTE.search(p) else p for p in paras]
assert all(not NOTE.search(p) for p in paras if not pid(p))


def definition(r, num, copy=False):
    """copy: the track copy's, without a reading that is the same as the text"""
    eds = [' | '.join(ED[s] for s in g.split(' | ')) for g in r['sigla'].split(' ; ')]
    grp = [(e, v) for e, v in zip(eds, r['ru_other'].split(' ; ')) if not (copy and v == r['ru_lemma'])]; assert grp, r['K']
    return f'[^d{num}]: {r["ru_lemma"]} ' + ' '.join(f'༼{e}༽ {v}' for e, v in grp)


ai = '\n\n'.join(conv).rstrip('\n') + '\n\n' + '\n'.join(definition(notes[n], n) for n in sorted(notes)) + '\n'
aifile = f'---\n{fm}---\n{ai}'

# ---------------------------------------------------------------- the track copy: the same conversion, ↩️ out of the notes
inside, tconv = [], []
for p in tparas:
    k = pid(p)
    if k and NOTE.search(p):
        before = p.count(M); p, moved = out_of_notes(p, k); inside += [(n, k) for n in moved]
        assert p.count(M) == before, k
        p = convert(p, k)
    for x, y in FIX.get(k, []):
        before = p.count(M); assert p.count(x + M) == 1, (k, x); c = p.index(x + M) + len(x); p = p[:c] + p[c + len(M):]
        assert p.count(y) == 1, (k, y); i = p.index(y) + len(y); assert p[i] in ' \n' and not p.startswith(M, i), (k, y)
        p = p[:i] + M + p[i:]; assert p.count(M) == before, k
    tconv.append(p)
keep = [n for n in sorted(notes) if notes[n]['same_in_ru'] == 'no']
new = {n: i + 1 for i, n in enumerate(keep)}
ttext = MARK.sub(lambda m: f'[^d{new[int(m[1])]}]' if int(m[1]) in new else '', '\n\n'.join(tconv))
for x in EXTRA: assert ttext.count(x) == 1, x; ttext = ttext.replace(x, '')
track = f'---\n{tfm}---\n' + LEAD + ttext.rstrip('\n') + '\n\n' + '\n'.join(definition(notes[n], new[n], True) for n in keep) + '\n'

# ---------------------------------------------------------------- checks
print('notes in the book file:', len(NOTE.findall(body)), '| Pāli durchens:', len(pdef), '| heading notes taken out:', heads_done)
print('marker after the lemma, not where the bracket stood:', [(f'd{n}', f'^{k}', g) for n, k, g in shifts])
print('↩️ that stood inside a note:', len(inside), [f'd{n} ^{k}' + (' MOVE' if n in MOVE else '') for n, k in sorted(inside)])
for name, t, want in (('AI_translation', aifile, sorted(notes)), ('track', track, list(range(1, len(keep) + 1)))):
    tb, defs = sp(t)[1].split('\n\n[^d1]: ')[0], re.findall(r'(?m)^\[\^d(\d+)\]: ', t)
    used = [int(n) for n in MARK.findall(tb)]
    left = [l for l in tb.split('\n') if not l.startswith('![[') and re.search(r'\[(?!\^d\d+\])|\b(?:Sī|Syā|Ka)\.|изданиях', l)]
    print(f'{name}: durchens {len(used)} | definitions {len(defs)} | each once, in reading order:',
          used == want == [int(d) for d in defs], '| brackets or sigla left:', len(left), left[:2])
strip = lambda t: re.sub(r'\[\^d\d+\]', '', sp(t)[1].split('\n\n[^d1]: ')[0])
plain = NOTE.sub('', body)
print('AI_translation: text as before without the notes:', strip(aifile).strip('\n') == plain.strip('\n'))
tplain = '\n\n'.join(p for p in strip(track).strip('\n').split('\n\n') if not p.startswith('![[')).replace(M, '')
tbook_plain = plain
for x in EXTRA: tbook_plain = tbook_plain.replace(x, '')
print('track: text as the book file without the notes, transclusions, ↩️ and the two brackets with no siglum:', tplain == tbook_plain.strip('\n'))
oldb = {pid(p): p for p in tparas if pid(p)}
tb = {pid(p): p for p in strip(track).split('\n\n') if pid(p)}
lines = lambda p: [l.count('↩️') for l in p.split('\n')]
pe = lambda p: p.lower().count('…pe…') + p.count('…')
print('track: segments', len(tb), list(tb) == list(oldb) and [k for k in tb if not tb[k].startswith('#')] == [k for k in pparas if not pparas[k].startswith('#')],
      '| transclusions', sum(p.startswith('![[') for p in track.split('\n\n')), 'before', sum(p.startswith('![[') for p in tparas),
      '| ↩️', track.count('↩️'), 'before', tbook.count('↩️'), 'Pāli', pbody.count('↩️'),
      '| ↩️ per segment as before', all(tb[k].count('↩️') == oldb[k].count('↩️') for k in tb),
      '| lines per segment as before', all(len(tb[k].split('\n')) == len(oldb[k].split('\n')) for k in tb),
      '| … as before (outside the notes)', all(pe(tb[k]) == pe(NOTE.sub('', oldb[k])) for k in tb),
      '| segments whose ↩️ per line differ from the Pāli: now', len([k for k in tb if k in pparas and lines(tb[k]) != lines(pparas[k])]),
      'before', len([k for k in oldb if k in pparas and lines(oldb[k]) != lines(pparas[k])]))
ab = {pid(p): p for p in sp(aifile)[1].split('\n\n') if pid(p)}
print('AI_translation: durchens per segment as the Pāli:', all([int(n) for n in MARK.findall(ab[k])] == pnotes[k] for k in pnotes))
print('frontmatter kept:', sp(aifile)[0] == fm and sp(track)[0] == tfm)
if '--cuts' in sys.argv:
    for n, k in sorted(inside):
        # the Russian around the moved cut, and the Pāli around its durchen
        tl = next(l for l in track.split('\n\n') if pid(l) == k)
        lem = notes[n]['ru_lemma']; t2 = MARK.sub('', tl); a = t2.find(lem)
        pl = pparas[k]; b = pl.index(f'[^d{n}]')
        print(f'\nd{n} ^{k}\n  RU …{t2[max(0, a - 40):a + len(lem) + 60]}…\n  PI …{pl[max(0, b - 80):b + 60]}…')

# ---------------------------------------------------------------- write; the subtitle copy
HAS_SUB = (R / S).exists()
with tempfile.TemporaryDirectory() as tmp:
    where = R if WRITE else (OUT or pathlib.Path(tmp))
    dst = (lambda f: R / f) if WRITE else (lambda f: where / (f.split('/')[0] + '-' + pathlib.Path(f).name))
    if not WRITE: where.mkdir(parents=True, exist_ok=True)
    dst(A).write_bytes(aifile.encode('utf-8')); dst(N).write_bytes(track.encode('utf-8'))
    if not HAS_SUB:
        print('no subtitle copy'); print('written' if WRITE else f'dry run{": " + str(where) if OUT else ""}')
        raise SystemExit(0)
    sfm, sold = sp(rd(R / S))
    sub = f'---\n{sfm}---\n\n' + subtitle_body(dst(N), ROOT_SUB)
    dst(S).write_bytes(sub.encode('utf-8'))
    b, o, p = ({pid(x): x for x in sp(t)[1].split('\n\n') if pid(x)} for t in (sub, f'---\n{sfm}---\n{sold}', rd(R / ROOT_SUB)))
    print('subtitle copy: blocks', len(b), 'before', len(o), '| = the Pāli subtitle copy', list(b) == list(p), '| = before', list(b) == list(o),
          '| text changed', sum(b[k] != o[k] for k in b if k in o), '| durchens', len(MARK.findall(sub.split('\n\n[^d1]: ')[0])),
          'definitions', len(re.findall(r'(?m)^\[\^d\d+\]: ', sub)))
    # the live copy has the notes with a ↩️ cut in two («…[вариант написания (Syā.): ^1-1g» / «cittappassaddhi], …»): the blocks
    # are joined without their ids, so such a note is whole again before it is taken out
    BID = re.compile(r' \^([0-9A-Za-z-]+)\s*$')

    def sb(t):
        o = {}
        for x in re.sub(r'(?m)^\[\^d\d+\]: .*$', '', t).split('\n\n'):
            m = BID.search(x.strip())
            if m: k = re.sub(r'[a-z]+$', '', m[1]); o[k] = o.get(k, '') + ' ' + BID.sub('', x.strip())
        return {k: re.sub(r'\s+', ' ', NOTE.sub('', MARK.sub('', v))).strip() for k, v in o.items()}
    print('subtitle copy: text per segment as before (blocks joined) without notes and durchens:', sb(sp(sub)[1]) == sb(sold),
          '| frontmatter kept:', sp(sub)[0] == sfm)
    print('written' if WRITE else f'dry run{": " + str(where) if OUT else ""}')
print('\n'.join(definition(notes[n], n) for n in sorted(notes)[:10]), '\n\n' + '\n'.join(l for l in track.split('\n') if l.startswith('[^d')))
