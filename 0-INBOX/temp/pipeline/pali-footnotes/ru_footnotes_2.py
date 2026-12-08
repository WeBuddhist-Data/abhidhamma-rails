# Russian pi-2: the Pāli root's footnotes, followed in the translation (from vi_footnotes.py).
#   AI_translation/russian/pi-N-russian-plain.md  gets every note (durchen labels = the Pāli's K).
#   The track copy gets the same change for the notes it keeps: a tail footnote goes with its durchen,
#   an inline remark/citation goes where the track still has it; what the track dropped stays dropped.
#   The subtitle copies are rebuilt from the track copies (make_subtitle_copy.py), frontmatter kept.
# usage: python -I -X utf8 -B ru_footnotes_2.py [--write]      (dry run: writes to ./ru2-out/)
import re, sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / '0-INBOX/temp/pipeline/pi-2-subtitle-markers'))
import make_subtitle_copy as M
WRITE = '--write' in sys.argv
OUT = Path(__file__).parent / 'ru2-out'
TRACK = REPO / '3-TRANSFORMATIONS/Translations/ru-Contemporary-Russian-Abhidhamma'
def tidy(s):
    """footnote text from a translated tail: first letter capital; a full stop unless it ends in a number"""
    s = s.strip()
    s = s[0].upper() + s[1:]
    return s if s[-1] in '.?!0123456789' else s + '.'

# Russian pi-2 (2026-12-08): notes that are not a plain "(tail)" at the end of the Russian durchen.
SPECIAL = {
    (2, 96): ('Страх перед волнами, страх перед крокодилами ༼предложение редактора༽ Страх перед волнами, страх перед крокодилами',
              'kumbha + īra + a = bhaya'),
}
REMOVED = {   # durchens that become a footnote only (no edition reading left), as in the Pāli (f22: «(saddanībhi)» as written)
    (2, 99): 'выздоровел от болезни (Saddanībhi); следует смотреть подкомментарий к Ангуттара-никае, 6.16.',
}
INLINE = {    # (old, new with {F}, footnote text, kept in the track copy)
    2: [('ни невоспринимающий» [этого чтения нет в матрице, но в разъяснении оно встречается во всех рукописях].',
         'ни невоспринимающий»{F}.', 'Этого чтения нет в матрице, но в разъяснении оно встречается во всех рукописях.', True),
        ('( ) [(что такое здесь жажда существования)] Страсть', '( ){F} Страсть', '(что такое здесь жажда существования)', True)],
}
HEADING = {}

def pali_notes(n):
    """Pāli footnotes in reading order: ('tail', K) / ('alone', None)"""
    t = (REPO / f'1-SOURCES/Text/pi-{n}.md').read_text(encoding='utf-8')
    if '[^f1]:' not in t:
        return []
    body = t[:t.index('[^f1]:')]
    return [('tail', int(m.group(1))) if m.group(1) else ('alone', None)
            for m in re.finditer(r'(?:\[\^d(\d+)\])?\[\^f\d+\]', body)]

def split(t):
    m = re.search(r'^\[\^[df]\d+\]: ', t, re.M)
    return t[:m.start()].rstrip('\n'), t[m.start():]

def convert(n, text, label_of, track=False):
    """label_of: Pāli K -> this file's durchen label (None if the file dropped it)."""
    body, defs = split(text)
    ddefs = {int(m.group(1)): m.group(2) for m in re.finditer(r'^\[\^d(\d+)\]: (.*)$', defs, re.M)}
    fdefs = {int(m.group(1)): m.group(2) for m in re.finditer(r'^\[\^f(\d+)\]: (.*)$', defs, re.M)}
    temp, done, dropped = {}, [], []
    # existing footnotes (translator's notes) keep their text, get renumbered
    for k, txt in fdefs.items():
        tag = f'\x00{len(temp)}\x00'; temp[tag] = txt
        assert body.count(f'[^f{k}]') == 1; body = body.replace(f'[^f{k}]', tag)
    removed = set()
    for kind, K in pali_notes(n):
        if kind != 'tail':
            continue
        lab = label_of.get(K)
        if lab is None:
            dropped.append(f'd{K} (its durchen is not in this file)'); continue
        d = ddefs[lab]
        if (n, K) in SPECIAL:
            new, foot = SPECIAL[(n, K)]
        else:
            m = re.match(r'^(.*\S) \(([^()]*(?:\([^()]*\)[^()]*)*)\)$', d)
            assert m, (n, K, d)
            new, foot = m.group(1), tidy(m.group(2))
        ddefs[lab] = new
        tag = f'\x00{len(temp)}\x00'; temp[tag] = foot
        mk = f'[^d{lab}]'; assert body.count(mk) == 1, (n, K, mk)
        body = body.replace(mk, mk + tag); done.append(f'd{K}: {foot}')
    for (bn, K), foot in REMOVED.items():
        if bn != n: continue
        lab = label_of.get(K)
        if lab is None:
            dropped.append(f'd{K} -> footnote (not in this file: same in Russian)'); continue
        tag = f'\x00{len(temp)}\x00'; temp[tag] = foot
        mk = f'[^d{lab}]'; assert body.count(mk) == 1; body = body.replace(mk, tag)
        del ddefs[lab]; removed.add(lab); done.append(f'd{K} removed -> {foot}')
    for old, new, foot, keep in INLINE.get(n, []):
        c = body.count(old)
        if c == 0:
            dropped.append(f'inline «{foot}» (not in this file)'); continue
        assert c == 1, old
        if track and not keep:      # reads the same in Russian: the note goes, no footnote in the track
            body = body.replace(old, new.replace('{F}', ''))
            dropped.append(f'inline «{foot}» removed (same in Russian)'); continue
        tag = f'\x00{len(temp)}\x00'; temp[tag] = foot
        body = body.replace(old, new.replace('{F}', tag)); done.append(f'inline: {foot}')
    if n in HEADING and HEADING[n][0] in body:
        body = body.replace(*HEADING[n]); done.append('heading bracket removed')
    # number footnotes in reading order; durchens renumbered only in the track (labels already 1..n there)
    order = sorted(temp, key=body.index)
    for i, tag in enumerate(order, 1):
        body = body.replace(tag, f'[^f{i}]')
    assert '\x00' not in body
    flines = [f'[^f{i}]: {temp[tag]}' for i, tag in enumerate(order, 1)]
    dlines = [f'[^d{k}]: {ddefs[k]}' for k in sorted(ddefs)]
    out = body + '\n\n' + ('\n'.join(flines) + '\n\n' if flines else '') + '\n'.join(dlines) + '\n'
    return out, done, dropped

def track_labels(n, ai_text, tr_text):
    """Pāli K -> track label, by the durchen's text (the track keeps the AI definitions as they are)."""
    # the track may keep only some readings of a note: match the lemma and require every kept reading,
    # walking both files in reading order
    ai = {int(m.group(1)): m.group(2) for m in re.finditer(r'^\[\^d(\d+)\]: (.*)$', ai_text, re.M)}
    tr = {int(m.group(1)): m.group(2) for m in re.finditer(r'^\[\^d(\d+)\]: (.*)$', tr_text, re.M)}
    ai_order = [int(k) for k in re.findall(r'\[\^d(\d+)\](?!:)', split(ai_text)[0])]
    tr_order = [int(k) for k in re.findall(r'\[\^d(\d+)\](?!:)', split(tr_text)[0])]
    parts = lambda d: [p.strip() for p in re.split(r'༼[^༽]*༽', d)]
    sig = lambda d: re.findall(r'༼[^༽]*༽ [^༼]*', d)
    out, i = {}, 0
    for lab in tr_order:
        while True:
            assert i < len(ai_order), (n, lab, tr[lab])
            K = ai_order[i]; i += 1
            if parts(ai[K])[0] == parts(tr[lab])[0] and all(s.strip() in ai[K] for s in sig(tr[lab])):
                out[K] = lab; break
    return out

report = []
for n in (2,):
    aip = REPO / f'AI_translation/russian/pi-{n}-russian-plain.md'
    trp = TRACK / f'pi-{n}-russian-plain.md'
    ai, tr = aip.read_text(encoding='utf-8'), trp.read_text(encoding='utf-8')
    ai_k = {int(k): int(k) for k in re.findall(r'^\[\^d(\d+)\]:', ai, re.M)}
    tl = track_labels(n, ai, tr)
    ai_new, ai_done, _ = convert(n, ai, ai_k)
    tr_new, tr_done, tr_drop = convert(n, tr, tl, track=True)
    report.append(f'## pi-{n}\nAI_translation: {len(ai_done)} changes\n  ' + '\n  '.join(ai_done)
                  + f'\ntrack: {len(tr_done)} changes\n  ' + '\n  '.join(tr_done)
                  + f'\ntrack drops: {len(tr_drop)}\n  ' + '\n  '.join(tr_drop))
    subp = TRACK / f'pi-{n}-russian-plain-subtitle.md'
    dest = (lambda p: p) if WRITE else (lambda p: OUT / p.name)
    OUT.mkdir(exist_ok=True)
    (aip if WRITE else OUT / ('ai-' + aip.name)).write_text(ai_new, encoding='utf-8', newline='\n')
    dest(trp).write_text(tr_new, encoding='utf-8', newline='\n')
    if subp.exists():
        fm, _, ob = subp.read_text(encoding='utf-8').replace('\r\n', '\n').partition('\n---\n')
        lead = ob[:len(ob) - len(ob.lstrip('\n'))]          # keep the blank line(s) after the frontmatter
        src = dest(trp)
        dest(subp).write_text(fm + '\n---\n' + lead + M.body(src, f'1-SOURCES/Text/pi-{n}-subtitle.md'),
                              encoding='utf-8', newline='\n')
print('\n'.join(report))
print('written' if WRITE else f'dry run: results in {OUT}')
