"""Vietnamese pi-4: the variant notes in the text become durchens (user, 2026-12-04; brief vi-standard-terms/variants-brief.md;
model pi-3-en/move_variants.py; code of pi-3-vi-ai/variants/move_variants_vi.py, pi-1 approved 2026-12-05).

Reads AI_translation/vietnamese/pi-4-vietnamese-plain.md as merged from the chapter files (inline notes «[khác chính tả (Sī.): …]»,
«[dị bản (…): …]» and the omission remark «[phần trong ( ) không có trong bản chép tay Tích Lan. …]»); it refuses a file that
already has [^d) and variants.tsv here (one row per Pāli durchen: the Pāli root's number K, the Vietnamese lemma, the other
reading in Vietnamese, same in Vietnamese yes / no). Writes
  AI_translation/vietnamese/pi-4-vietnamese-plain.md        every note as a durchen [^dK], K = the Pāli root's number, definitions
                                                            at the end «<lemma> ༼<editions>༽ <other reading>»
  3-TRANSFORMATIONS/…/pi-4-vietnamese-plain.md              the track copy: the book file with the root-text transclusions (as
                                                            pi-3-4/add_transclusions.py), the ↩️ markers, and only the notes whose
                                                            other reading reads differently in Vietnamese (same_in_vi = no),
                                                            renumbered 1…n in reading order (a build step, never a hand edit)
pi-4 has no subtitle copy in the track folder; none is made.
The 92 notes line up 1…92 with the Pāli root's durchens (no ADD). d71 is the omission «(…) ༼sī.༽ ( )»: the text's remark
«[phần trong ( ) không có trong bản chép tay Tích Lan. Trong kinh Kandaraka của Trung Bộ Kinh cũng như vậy]» becomes its
durchen (the Kandaraka mention is the reference ma. ni. 2.9 of d72, as in the Pāli root).
Three brackets have no siglum and stay inline, as in the Pāli root (INLINE): the spellings «[khác chính tả: pisuṇāvāco]» (^4-136)
and «[khác chính tả: pakkavaṇṇī]» (^4-159), and the reference «[xem Trung Bộ Kinh 2, …]» (^4-182; for the footnote step).
Witnesses: «Chú giải» in the text = aṭṭhakathā, kept as in the Pāli root's note; «mọi bản» = sabbattha. Book references at the end
of a note stay inside the definition in parentheses (as pi-2); old titles get the new ones («Phân tích các hiện tượng» → «Bộ Phân Tích»).
↩️: the chapter files have none. They come from the track copy as it was before this step (old-track-pi-4-vietnamese-plain.md,
kept here; also in the scratchpad vr4), segment by segment (place(), as pi-1 … pi-3); each segment keeps the Pāli's number. A ↩️
that stood inside a note goes right after the note (after punctuation glued to it), or after the words MOVE gives, where the
Pāli's cut is.
The chapter files (AI_translation/vietnamese/pi-4-vietnamese-plain-rails_split_chapters/) keep the inline notes, as the English
ones do: after a new merge from them, run this again.
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/pi-4-vi-ai/variants/move_variants_vi.py [--write] [--out <dir>]
without --write a dry run: nothing in the vault is written; --out <dir> writes the two results there for a look."""
import csv, difflib, pathlib, re, sys, tempfile, time
H = pathlib.Path(__file__).resolve().parent; R = H.parents[4]
WRITE = '--write' in sys.argv
OUT = pathlib.Path(sys.argv[sys.argv.index('--out') + 1]) if '--out' in sys.argv else None
D = '3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma/'
A, N, S = 'AI_translation/vietnamese/pi-4-vietnamese-plain.md', D + 'pi-4-vietnamese-plain.md', D + 'pi-4-vietnamese-plain-subtitle.md'
ROOT = '1-SOURCES/Text/pi-4.md'
OLD = H / 'old-track-pi-4-vietnamese-plain.md'
M = ' ↩️'
ED = {'sī.': 'bản Tích Lan', 'syā.': 'bản Thái Lan', 'ka.': 'bản Campuchia', 'kaṃ.': 'bản Campuchia', 'pī.': 'bản PTS',
      'bahūsu': 'nhiều bản', 'sabbattha': 'tất cả các bản', '?': 'đề nghị của người biên tập', 'aṭṭhakathā': 'aṭṭhakathā'}
VSIG = {'Sī.': 'sī.', 'Syā.': 'syā.', 'Ka.': 'ka.', 'Kaṃ.': 'kaṃ.', 'Pī.': 'pī.', 'nhiều ấn bản': 'bahūsu', 'mọi bản': 'sabbattha', '?': '?',
        'Chú giải': 'aṭṭhakathā'}
# a Pāli durchen the Vietnamese has no note for: K: the words its marker follows (they end with the row's vi_lemma); none in pi-4
ADD = {}
# brackets that are not variants (no siglum) and stay inline, as in the Pāli root
INLINE = {'4-136': '[khác chính tả: pisuṇāvāco]', '4-159': '[khác chính tả: pakkavaṇṇī]',
          '4-182': '[xem Trung Bộ Kinh 2, kinh Kandaraka; và Tăng Chi Bộ Kinh 1, kinh Attantapa]'}
# a ↩️ that stood inside note K: put it right after these words of the segment (where the Pāli's cut is), not after the note
MOVE = {23: 'sự đố kỵ,', 27: 'không có chúng sinh hóa sinh,', 34: 'chảy mủ[^d35] nhiều hơn nữa,', 38: 'không đọng lại;',
        41: 'Ở đời này, có người dù bị nói lời gay gắt, dù bị nói lời thô ác, dù bị nói lời không dễ ưa,', 43: 'không tồn tại lâu dài;',
        53: 'khi co tay chân[^d53], khi duỗi tay chân,', 55: 'đàn bò của mình[^d55] nhưng không hung dữ với đàn bò khác,',
        61: 'lời tán dương của người khác, lời ca ngợi của người khác,', 65: 'mặc chăn bằng lông đuôi thú,',
        69: 'ở phía đông của một người,', 75: 'tâm khỏi sân độc và sân dữ dội;', 81: 'duy trì[^d81] phạm hạnh,',
        83: 'dung mạo tuyệt vời”,',
        89: 'bậc Độc Giác. ↩️\nTrong số đó, người nào không tự mình giác ngộ các đế trong những điều chưa từng được nghe trước đây,'}
# d19, d20, d71, d77: right after the note (d20, d77 as the Pāli; d19 «hoặc khi gần mạng chung» is one phrase; d71 next to the
# omission, as the Pāli's cut before it)
# a cut that stands elsewhere than the Pāli's: segment: (the words the cut follows now, the words to put it after); applied before
# MOVE. ^4-182: the cut after «sân dữ dội;» goes to «tâm khỏi tham ác;» (Pāli abhijjhāya cittaṃ parisodheti; ↩️), so d75's cut
# can take its place (Pāli byāpādapadosā cittaṃ parisodheti; ↩️ thinamiddhaṃ)
FIX = {'4-182': ('tâm khỏi sân độc và sân dữ dội;', 'tâm khỏi tham ác;')}
rd = lambda p: pathlib.Path(p).read_bytes().decode('utf-8').replace('\r\n', '\n')
sp = lambda t: re.match(r'---\n(.*?\n)---\n(.*)\Z', t, re.S).groups()
ID = re.compile(r' \^([0-9A-Za-z-]+)$')
OMIT = r' \[phần trong \( \) không có trong bản chép tay Tích Lan\.[^\[\]]*\]'
NOTE = re.compile(r' \[(?:khác chính tả|dị bản) [^\[\]]*\]| \[\([^\[\]]*\) \(\?\)\]|' + OMIT)
MARK = re.compile(r'\[\^d(\d+)\]')
GLUED = re.compile(r'[.,;:?!…”’)»]*')


def pid(p):
    if p.startswith('![['):
        return None
    m = ID.search(p.rstrip('\n').split('\n')[-1])
    return m[1] if m else None


def save(path, data, tries=8):
    """write bytes (LF as given); retry a few times if Windows holds the file (editor, indexer)"""
    for i in range(tries):
        try:
            pathlib.Path(path).write_bytes(data); return
        except PermissionError:
            if i == tries - 1: raise
            time.sleep(0.5 * (i + 1))


# ---------------------------------------------------------------- inputs
book = rd(R / A)
if '[^d' in book:
    raise SystemExit(f'{A} already has durchens: merge it again from the chapter files first')
fm, body = sp(book)
rows = list(csv.DictReader(open(H / 'variants.tsv', encoding='utf-8', newline=''), delimiter='\t'))
notes = {int(r['K']): r for r in rows}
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
    assert len(r['vi_other'].split(' ; ')) == len(pairs), k
    assert all(s.strip() in ED for g, _ in pairs for s in g.split('|')), (k, d)
    assert r['same_in_vi'] in ('yes', 'no') and not re.search('[—–]', r['vi_other'] + r['vi_lemma']), k
paras = body.split('\n\n')
ids = [pid(p) for p in paras if pid(p)]
assert ids == list(pparas), 'the segments differ from the Pāli root'
pi = {pid(p): p for p in paras if pid(p)}
assert all(pi[k].count(b) == 1 for k, b in INLINE.items()), 'the inline brackets moved'


def vsig(inner):
    """[(sigla list, start of the Pāli reading)] of a Vietnamese note «[khác chính tả (Sī., Syā.): x; dị bản (?): y; xem …]»;
    the omission note «[(…) (?)]» gives [(['?'], '(')], the Sri Lankan omission remark [(['sī.'], '(')]; a reading ends at «;», «]»
    or «, (» (two witnesses in one part: «(Ka.): kathalāya, (Chú giải): kathalena»)"""
    if re.fullmatch(r' \[\(.*\) \(\?\)\]', inner):
        return [(['?'], '(')]
    if re.fullmatch(OMIT, inner):
        return [(['sī.'], '(')]
    return [([VSIG[s.strip()] for s in g.split(',')], re.split(r'[\s,;]', v.strip())[0])
            for g, v in re.findall(r'\(([^()]*)\): ([^;\]]*?)(?=;|\]|, \()', inner)]


def mine_of(k):
    return [(notes[n], n) for n in pnotes[k] if n not in ADD]


def convert(p, k, mine, shifts=None):
    """Paragraph p of segment k with its notes [(row, K)] → the notes as [^dK] markers; then the ADD markers."""
    ms = list(NOTE.finditer(p)); assert len(ms) == len(mine), (k, len(ms), len(mine))
    for m, (r, n) in reversed(list(zip(ms, mine))):
        got = vsig(m.group(0))
        want = [([s.strip() for s in g.split('|')], v.strip()) for g, v in re.findall(r'༼(.*?)༽ ([^༼]*)', pdef[n])]
        assert [g for g, _ in got] == [g for g, _ in want] and all(w.startswith(v) or v == '(' for (_, v), (_, w) in zip(got, want)), (k, n, got, want)
        before, after = p[:m.start()], p[m.end():]
        lem = r['vi_lemma']; i = before.rfind(lem); assert i >= 0, (k, n, lem); j = i + len(lem)
        gap = before[j:]; assert len(gap) <= 20 and '[' not in gap and M not in gap, (k, n, gap)
        if gap and shifts is not None: shifts.append((n, k, gap))
        p = before[:j] + f'[^d{n}]' + gap + after
    for n in pnotes[k]:
        if n in ADD:
            assert p.count(ADD[n]) == 1 and ADD[n].endswith(notes[n]['vi_lemma']), (k, n)
            i = p.index(ADD[n]) + len(ADD[n]); p = p[:i] + f'[^d{n}]' + p[i:]
    return p


# ---------------------------------------------------------------- AI_translation: every note a durchen
shifts = []
conv = [convert(p, pid(p), mine_of(pid(p)), shifts) if pid(p) and (NOTE.search(p) or set(pnotes[pid(p)]) & set(ADD)) else p for p in paras]
assert all(not NOTE.search(p) for p in paras if not pid(p))


def definition(r, num):
    eds = [' | '.join(ED[s.strip()] for s in g.split('|')) for g in r['sigla'].split(' ; ')]
    return f'[^d{num}]: {r["vi_lemma"]} ' + ' '.join(f'༼{e}༽ {v}' for e, v in zip(eds, r['vi_other'].split(' ; ')))


cbody = '\n\n'.join(conv)
ai = cbody.rstrip('\n') + '\n\n' + '\n'.join(definition(notes[n], n) for n in sorted(notes)) + '\n'


# ---------------------------------------------------------------- the track copy: ↩️ from the old track copy


PU = re.compile(r'[,;:.?!…–“”"()\n]')


def clauses(s):
    """[(start, end)] of the stretches of s, each ending right after a punctuation mark or a line break."""
    cuts = [m.end() for m in PU.finditer(s)]
    return list(zip([0] + cuts, cuts + [len(s)]))


def place(old_m, new):
    """The ↩️ of old_m (the old segment) put into new. The standard terms changed many words between the commas, so a
    word-by-word or letter-by-letter match drifts in the long lists («có X, có Y, …»); the punctuation did not change.
    So the segments are cut into stretches after each punctuation mark, the stretches are matched in order (difflib on
    their words), and a cut that stood at the end of stretch i of the old text goes to the end of its matching stretch
    ('same': the stretch unchanged; 'term': changed, matched one to one; 'align': paired inside a changed run).
    A cut inside a stretch (rare) goes after the matching word there ('in'; 'in-term' after the new words of a changed
    run of words it ended; else 'in-prop').
    It is then put at the nearest word end ('+snap') and kept in order. Returns (new with ↩️, [how per cut])."""
    old = old_m.replace(M, '')
    pos, acc = [], 0
    for part in old_m.split(M)[:-1]:
        acc += len(part); pos.append(acc)
    if not pos:
        return new, []
    idx = [m.start() for m in re.finditer(r'\[\^d\d+\]|.', new, re.S) if not new.startswith('[^d', m.start())]
    plain = ''.join(new[i] for i in idx)
    oc, nc = clauses(old), clauses(plain)
    key = lambda s, c: ' '.join(s[c[0]:c[1]].split())
    ops = difflib.SequenceMatcher(None, [key(old, c) for c in oc], [key(plain, c) for c in nc], autojunk=False).get_opcodes()

    def match(i):
        tag, i1, i2, j1, j2 = next(o for o in ops if o[1] <= i < o[2])
        if tag == 'equal': return j1 + i - i1, 'same'
        if i2 - i1 == j2 - j1: return j1 + i - i1, 'term'
        # a changed run with more or fewer stretches: pair them in order by their shared words (a small alignment),
        # an old stretch left without a partner goes with the partner of the one before
        if j2 == j1: return max(j1 - 1, 0), 'prop'
        A = [key(old, c).split() for c in oc[i1:i2]]; B = [key(plain, c).split() for c in nc[j1:j2]]
        sim = lambda a, b: difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() + 0.01
        T = [[0.0] * (len(B) + 1) for _ in range(len(A) + 1)]
        for x in range(1, len(A) + 1):
            for y in range(1, len(B) + 1):
                T[x][y] = max(T[x - 1][y], T[x][y - 1], T[x - 1][y - 1] + sim(A[x - 1], B[y - 1]))
        pair, x, y = {}, len(A), len(B)
        while x and y:
            if T[x][y] == T[x - 1][y - 1] + sim(A[x - 1], B[y - 1]): pair[x - 1] = y - 1; x -= 1; y -= 1
            elif T[x][y] == T[x - 1][y]: x -= 1
            else: y -= 1
        x = i - i1
        while x >= 0 and x not in pair: x -= 1
        return j1 + (pair[x] if x >= 0 else 0), 'align'
    words = lambda s: list(re.finditer(r'[^ \n]+', s))
    ends = [m.end() for m in words(new)][:-1]           # word ends, never after the last word (« ^id»)
    out, how = [], []
    for p in pos:
        i = next(i for i, (a, b) in enumerate(oc) if a < p <= b)
        j, h = match(i)
        if p == oc[i][1]:
            g = nc[j][1]
        else:                                           # inside a stretch: after the matching word (difflib on words)
            ow, nw = words(old[oc[i][0]:oc[i][1]]), words(plain[nc[j][0]:nc[j][1]])
            w = len(words(old[oc[i][0]:p])) - 1
            tag, i1, i2, j1, j2 = next(o for o in difflib.SequenceMatcher(None, [x[0] for x in ow], [x[0] for x in nw],
                                                                            autojunk=False).get_opcodes() if o[1] <= w < o[2])
            if tag == 'equal': n, h = j1 + w - i1, 'in'
            elif w == i2 - 1: n, h = j2 - 1, 'in-term'     # the cut ended a changed stretch of words: after its new words
            else: n, h = j1 - 1 + round((w - i1 + 1) * (j2 - j1) / (i2 - i1)), 'in-prop'
            g = nc[j][0] + nw[max(0, min(n, len(nw) - 1))].end()
        while g > 0 and plain[g - 1] in ' \n': g -= 1
        q = idx[g - 1] + 1
        while new.startswith('[^d', q): q = new.index(']', q) + 1
        if q not in ends:
            q = min(ends, key=lambda e: (abs(e - q), new[e - 1] != old[p - 1])); h += '+snap'
        if out and q <= out[-1]:
            q = min(e for e in ends if e > out[-1]); h += '+order'
        out.append(q); how.append(h)
    assert out == sorted(set(out)) and all(new[q] in ' \n' for q in out)
    s = new
    for q in reversed(out):
        s = s[:q] + M + s[q:]
    return s, how


def out_of_notes(p, k):
    """A ↩️ inside a note of the old segment goes right after the note (after glued punctuation).
    Returns (p, [(K, the cut's index among the segment's cuts)])."""
    moved = []
    for m, (r, n) in reversed(list(zip(NOTE.finditer(p), mine_of(k)))):
        if M not in m.group(0): continue
        assert m.group(0).count(M) == 1, (k, n)
        e = m.end() + len(GLUED.match(p, m.end()).group(0)); assert p[e:e + 1] in (' ', '\n'), (k, n, p[e:e + 5])
        p = p[:m.start()] + m.group(0).replace(M, '') + p[m.end():e] + M + p[e:]; moved.append(n)
    out = []
    for m, (r, n) in zip(NOTE.finditer(p), mine_of(k)):
        if n in moved:
            e = m.end() + len(GLUED.match(p, m.end()).group(0)); assert p.startswith(M, e), (k, n)
            out.append((n, p[:e].count(M)))
    return p, out


old = rd(OLD); ofm, obody = sp(old)
oparas = [p for p in obody.strip('\n').split('\n\n')]
otrans = [p for p in oparas if p.startswith('![[')]
oseg = {pid(p): p for p in oparas if pid(p) and not p.startswith('#')}
assert set(oseg) <= set(ids)
assert all(len(NOTE.findall(oseg[k])) == len(mine_of(k)) for k in oseg), 'the old track copy has other notes'
# self-test: the old book (the old track copy without transclusions and ↩️) gives back the old track copy
selftest = all(place(p, p.replace(M, ''))[0] == p for p in oseg.values())

hows, inside = {}, []
marked = []
for p in conv:
    k = pid(p)
    if k and not p.startswith('#') and M in oseg[k]:
        o, moved = out_of_notes(oseg[k], k); inside += [(n, k) for n, _ in moved]
        q, how = place(NOTE.sub('', o), p)
        for h in how: hows[h] = hows.get(h, 0) + 1
        if k in FIX:                                    # before MOVE: it keeps the cuts' order, so MOVE's c stays
            x, y = FIX[k]; c = q.index(x + M) + len(x); n = q[:c].count(M)
            q = q[:c] + q[c + len(M):]; assert q.count(y) == 1, k; i = q.index(y) + len(y)
            assert q[:i].count(M) == n and q[i] in ' \n', k; q = q[:i] + M + q[i:]
        for n, c in moved:
            if n in MOVE:                               # take cut c out, put it after the MOVE words; the order stays
                cuts = [m.start() for m in re.finditer(re.escape(M), q)]
                q = q[:cuts[c]] + q[cuts[c] + len(M):]
                assert q.count(MOVE[n]) == 1, (k, n); i = q.index(MOVE[n]) + len(MOVE[n])
                assert q[:i].count(M) == c and q[i] in ' \n', (k, n, q[:i].count(M), c)
                q = q[:i] + M + q[i:]
        assert q.replace(M, '') == p and q.count(M) == oseg[k].count(M), k
        p = q
    marked.append(p)
tout = []
for p in '\n\n'.join(marked).strip('\n').split('\n\n'):
    if pid(p) and not p.startswith('#'): tout.append(f'![[{ROOT}#^{pid(p)}]]')
    tout.append(p)
assert [p for p in tout if p.startswith('![[')] == otrans, 'transclusions differ from the old track copy'
keep = [n for n in sorted(notes) if notes[n]['same_in_vi'] == 'no']
new = {n: i + 1 for i, n in enumerate(keep)}
ttext = MARK.sub(lambda m: f'[^d{new[int(m[1])]}]' if int(m[1]) in new else '', '\n\n'.join(tout))
track = f'---\n{fm}---\n\n' + ttext + '\n\n' + '\n'.join(definition(notes[n], new[n]) for n in keep) + '\n'
aifile = f'---\n{fm}---\n{ai}'

# ---------------------------------------------------------------- checks
print('notes in the book file:', len(NOTE.findall(body)), '| Pāli durchens:', len(pdef), '| added from the Pāli (no Vietnamese note):',
      [f'd{n}' for n in ADD], '| inline brackets kept (not variants):', list(INLINE))
print('marker after the lemma, not where the bracket stood:', [(f'd{n}', f'^{k}', g) for n, k, g in shifts])
print('self-test (old track: ↩️ transfer onto itself):', selftest)
print('↩️ placement:', dict(sorted(hows.items())))
print('↩️ that stood inside a note:', len(inside), [f'd{n} ^{k}' + (' MOVE' if n in MOVE else '') for n, k in sorted(inside)])
for name, t, want in (('AI_translation', aifile, sorted(notes)), ('track', track, list(range(1, len(keep) + 1)))):
    tb, defs = sp(t)[1].split('\n\n[^d1]: ')[0], re.findall(r'(?m)^\[\^d(\d+)\]: ', t)
    used = [int(n) for n in MARK.findall(tb)]
    left = [l for l in tb.split('\n') if not l.startswith('![[') and re.search(r'\[(?!\^d\d+\])|\b(?:Sī|Syā|Ka|Kaṃ)\.', l)]
    known = [l for l in left if any(b in l for b in INLINE.values()) and len(re.findall(r'\[(?!\^d\d+\])', l)) == 1]
    print(f'{name}: durchens {len(used)} | definitions {len(defs)} | each once, in reading order:',
          used == want == [int(d) for d in defs], '| brackets or sigla left:', len(left), '(the inline remark and parallel text:',
          len(known), ')', [l[:80] for l in left if l not in known][:2])
strip = lambda t: re.sub(r'\[\^d\d+\]', '', sp(t)[1].split('\n\n[^d1]: ')[0])
plain = NOTE.sub('', body)
print('AI_translation: text as before without the notes:', strip(aifile) == plain.rstrip('\n'))
tplain = '\n\n'.join(p for p in strip(track).strip('\n').split('\n\n') if not p.startswith('![[')).replace(M, '')
print('track: text as the book file without the notes, transclusions and ↩️:', tplain == plain.strip('\n'))
tb = {pid(p): p for p in strip(track).split('\n\n') if pid(p)}
lines = lambda p: [l.count('↩️') for l in p.split('\n')]
print('track: segments', len(tb), list(tb) == list(pparas), '| ↩️', track.count('↩️'), 'Pāli', pbody.count('↩️'), 'old', old.count('↩️'),
      '| segments with another number than the Pāli', [k for k in tb if tb[k].count('↩️') != pparas[k].count('↩️')],
      '| segments with other lines than the Pāli', [k for k in tb if len(tb[k].split('\n')) != len(pparas[k].split('\n'))],
      '| segments whose ↩️ per line differ from the Pāli', len([k for k in tb if lines(tb[k]) != lines(pparas[k])]))
ab = {pid(p): p for p in sp(aifile)[1].split('\n\n') if pid(p)}
print('AI_translation: durchens per segment as the Pāli:', all([int(n) for n in MARK.findall(ab[k])] == pnotes[k] for k in pnotes))
print('frontmatter: the book file\'s, line 1 ---:', track.split('\n', 1)[0] == '---' and aifile.split('\n', 1)[0] == '---',
      '| CR:', '\r' in track + aifile)

# ---------------------------------------------------------------- write (pi-4 has no subtitle copy in the track: none is made)
print('subtitle copy in the track folder:', (R / S).exists(), '(none made)')
with tempfile.TemporaryDirectory() as tmp:
    where = R if WRITE else (OUT or pathlib.Path(tmp))
    dst = (lambda f: R / f) if WRITE else (lambda f: where / (f.split('/')[0] + '-' + pathlib.Path(f).name))
    if not WRITE: where.mkdir(parents=True, exist_ok=True)
    save(dst(A), aifile.encode('utf-8')); save(dst(N), track.encode('utf-8'))
    print('written' if WRITE else f'dry run{": " + str(where) if OUT else ""}')
print('\n'.join(definition(notes[n], n) for n in sorted(notes)[:10]), '\n\n' + '\n'.join(l for l in track.split('\n') if l.startswith('[^d')))
