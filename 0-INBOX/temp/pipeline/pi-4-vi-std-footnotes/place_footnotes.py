# Vietnamese pi-4: place the approved standard-term footnotes (2026-12-07; 123 of the 125 rows of footnotes-vi.tsv: «Chánh Đẳng Chánh Giác (Độc Giác)»
#   and «Ca-thi» dropped, «thu thúc môn quyền» added, as approved by the user).
#   Each note goes right after the term's first use in running text (after any durchen marker or existing footnote
#   marker that follows it). The notes already in the file (variant / editor's notes: 40 in AI_translation, 3 in
#   the track copy) keep their text and are numbered together with the new ones, [^f1]… in reading order.
#   Footnote definitions before the durchen definitions, with a blank line between.
#   Files: AI_translation (91 durchens), the track copy (11), the subtitle copy (rebuilt from the track copy).
# usage: python -I -X utf8 -B place_footnotes.py [--write]      (dry run: writes to ./out/)
import re, sys, csv
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / '0-INBOX/temp/pipeline/pi-2-subtitle-markers'))
import build_list as B
from vi_text import running_lines, nfc
import make_subtitle_copy as M

WRITE = '--write' in sys.argv
OUT = HERE / 'out'
TRACK = REPO / '3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma/pi-4-vietnamese-plain.md'
SUB = TRACK.with_name('pi-4-vietnamese-plain-subtitle.md')
AI = REPO / 'AI_translation/vietnamese/pi-4-vietnamese-plain.md'
BID = re.compile(r'\s\^([0-9A-Za-z-]+)\s*$')
SKIP = re.compile(r'\[\^d\d+\]|↩️|\x00o\d+\x00')
AFTER = re.compile(r'(?:\[\^d\d+\]|\x00o\d+\x00)+')
TAG = re.compile(r'\x00([on])(\d+)\x00')
DROP = {'Chánh Đẳng Chánh Giác (Độc Giác)', 'Ca-thi (vải xứ Ca-thi)'}     # user, 2026-12-07: well known / a place name
norm = lambda s: re.sub(r'\s+', ' ', s)


def hits():
    lines, is_title, order = B.setup()
    tsv = {(r['pali'], r['term_vi']): r for r in csv.DictReader(open(HERE / 'footnotes-vi.tsv', encoding='utf-8'), delimiter='\t')}
    out = []
    for r in B.R:
        if r['term'] in DROP:
            continue
        h = B.find(lines, is_title, order, r)
        assert h, r['term']
        pos, off, bid, ln, t, m = h
        tr = tsv[(r['pali'], r['term'])]
        assert tr['first_block'] == bid and '«' + m.group(0) + '»' in tr['first_line_excerpt'], (r['term'], bid)
        out.append((pos, m.end(), bid, ln, t, r))
    assert len(tsv) == 125 and len(out) == 123
    out.sort(key=lambda x: (x[0], x[1]))
    return out


def raw_map(body):
    keep, i = [], 0
    while i < len(body):
        k = SKIP.match(body, i)
        if k:
            i = k.end(); continue
        keep.append(i); i += 1
    txt = ''.join(body[j] for j in keep)
    lead = len(txt) - len(txt.lstrip())
    return keep[lead:lead + len(txt.strip())]


def place(path, targets):
    text = path.read_text(encoding='utf-8').replace('\r\n', '\n')
    i = re.search(r'^\[\^[df]\d+\]: ', text, re.M).start()
    body, defs = text[:i].rstrip('\n'), text[i:]
    old = {int(k): v for k, v in re.findall(r'^\[\^f(\d+)\]: (.*)$', defs, re.M)}
    dpart = defs[re.search(r'^\[\^d\d+\]: ', defs, re.M).start():]
    for k in old:
        assert body.count(f'[^f{k}]') == 1
        body = body.replace(f'[^f{k}]', f'\x00o{k}\x00')
    assert '[^f' not in body
    run = running_lines(str(path))
    byblock = {}
    for pos, bid, ln, t in run:
        byblock.setdefault(bid, []).append((ln, t))
    lines = body.split('\n')
    ins = {}
    for t, bid, k, end, lab, r in targets:
        ln, t2 = byblock[bid][k]
        assert norm(t2) == norm(t), (path.name, bid, k)
        raw = lines[ln - 1]
        assert nfc(raw) == raw
        m = BID.search(raw)
        km = raw_map(raw[:m.start()] if m else raw)
        nm = [j for j in range(len(t2)) if not (t2[j].isspace() and j and t2[j - 1].isspace())]
        last = nm[len(norm(t[:end])) - 1]
        at = km[last] + 1
        a = AFTER.match(raw, at)          # a durchen marker or an existing note on the term stays with it
        if a:
            at = a.end()
        ins.setdefault(ln - 1, []).append((at, lab, f'\x00n{lab}\x00'))
    for li, items in ins.items():
        raw = lines[li]
        for at, lab, mk in sorted(items, key=lambda x: (-x[0], -x[1])):
            raw = raw[:at] + mk + raw[at:]
        lines[li] = raw
    body = '\n'.join(lines)
    texts = {('o', k): v for k, v in old.items()}
    texts.update({('n', lab): nfc(r['fn']) for _, _, _, _, lab, r in targets})
    order = [(m.group(1), int(m.group(2))) for m in TAG.finditer(body)]
    assert sorted(order) == sorted(texts)
    num = {key: i for i, key in enumerate(order, 1)}
    body = TAG.sub(lambda m: f'[^f{num[(m.group(1), int(m.group(2)))]}]', body)
    flines = '\n'.join(f'[^f{i}]: {texts[key]}' for i, key in enumerate(order, 1))
    newold = {k: num[('o', k)] for k in old}
    return body + '\n\n' + flines + '\n\n' + dpart, newold


def main():
    hs = hits()
    run = running_lines(str(TRACK))
    seen, idx = {}, {}
    for pos, bid, ln, t in run:
        idx[ln] = seen.get(bid, 0); seen[bid] = idx[ln] + 1
    targets = [(t, bid, idx[ln], end, i, r) for i, (pos, end, bid, ln, t, r) in enumerate(hs, 1)]
    assert len({(bid, k, end) for t, bid, k, end, _, _ in targets}) == len(targets), 'two notes at one spot'
    OUT.mkdir(exist_ok=True)
    dest = (lambda p: p) if WRITE else (lambda p: OUT / p.name)
    ai_new, ai_old = place(AI, targets)
    tr_new, tr_old = place(TRACK, targets)
    (AI if WRITE else OUT / ('ai-' + AI.name)).write_text(ai_new, encoding='utf-8', newline='\n')
    dest(TRACK).write_text(tr_new, encoding='utf-8', newline='\n')
    fm, _, ob = SUB.read_text(encoding='utf-8').replace('\r\n', '\n').partition('\n---\n')
    lead = ob[:len(ob) - len(ob.lstrip('\n'))]
    dest(SUB).write_text(fm + '\n---\n' + lead + M.body(dest(TRACK), '1-SOURCES/Text/pi-4-subtitle.md'),
                         encoding='utf-8', newline='\n')
    print(len(targets), 'term notes placed; existing notes renumbered: AI', ai_old, '; track', tr_old)
    print('written' if WRITE else f'dry run: results in {OUT}')


if __name__ == '__main__':
    main()
