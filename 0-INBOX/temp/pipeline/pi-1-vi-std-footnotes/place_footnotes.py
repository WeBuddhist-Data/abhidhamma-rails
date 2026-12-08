# Vietnamese pi-1: place the approved standard-term footnotes (2026-12-07).
#   The list is build_list.py's (footnotes-vi.tsv), minus «tinh tấn» (vīriya), as approved: 124 notes.
#   Each note goes right after the term's first use in running text (after a durchen marker that follows it),
#   labels [^f1]… in reading order, definitions before the durchen definitions with a blank line between.
#   Files: AI_translation (68 durchens), the track copy (7), the subtitle copy (rebuilt from the track copy).
# usage: python -I -X utf8 -B place_footnotes.py [--write]      (dry run: writes to ./out/)
import re, sys, csv
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / '0-INBOX/temp/pipeline/pi-2-subtitle-markers'))
import build_list as B
from vi_text import running_lines, headings, nfc
import make_subtitle_copy as M

WRITE = '--write' in sys.argv
OUT = HERE / 'out'
TRACK = REPO / '3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma/pi-1-vietnamese-plain.md'
SUB = TRACK.with_name('pi-1-vietnamese-plain-subtitle.md')
AI = REPO / 'AI_translation/vietnamese/pi-1-vietnamese-plain.md'
DROP = {'vīriya'}                                   # «tinh tấn»: left without a note (user, 2026-12-07)
BID = re.compile(r'\s\^([0-9A-Za-z-]+)\s*$')
SKIP = re.compile(r'\[\^d\d+\]|↩️')
norm = lambda s: re.sub(r'\s+', ' ', s)


def hits():
    """(track line no, end offset in the stripped line, row) for each kept row, as build_list.main finds them."""
    lines = running_lines(str(TRACK))
    htexts = {re.sub(r'\s\^[0-9A-Za-z-]+\s*$', '', re.sub(r'^#+\s*', '', h)).strip().lower() for _, h in headings(str(TRACK))}
    is_title = lambda t: t.rstrip('.').strip().lower() in htexts
    order = {}
    for pos, bid, ln, t in lines:
        order.setdefault(bid, pos)
    tsv = {(r['pali'], r['term_vi']): r for r in csv.DictReader(open(HERE / 'footnotes-vi.tsv', encoding='utf-8'), delimiter='\t')}
    out = []
    for r in B.R:
        if r['pali'] in DROP:
            continue
        rx = re.compile(r'(?<![\w-])' + r['rx'] + r'(?![\w-])' if not r['rx'].startswith('(?') else r['rx'], re.I)
        excl = re.compile(r['excl'], re.I) if r['excl'] else None
        start = order[r['start']] if r['start'] else -1
        hit = None
        for pos, bid, ln, t in lines:
            if pos < start or (is_title(t) and not r['title']):
                continue
            for m in rx.finditer(t):
                if excl:
                    a0 = max(0, m.start() - 20)
                    win = t[a0:m.end() + 20]
                    if any(a0 + e.start() < m.end() and a0 + e.end() > m.start() for e in excl.finditer(win)):
                        continue
                hit = (pos, m.end(), bid, ln, t, m)
                break
            if hit:
                break
        assert hit, r['term']
        pos, end, bid, ln, t, m = hit
        tr = tsv[(r['pali'], r['term'])]
        assert tr['first_block'] == bid and '«' + m.group(0) + '»' in tr['first_line_excerpt'], (r['term'], bid)
        out.append((pos, end, bid, ln, t, r))
    out.sort(key=lambda x: (x[0], x[1]))
    return out


def raw_map(raw):
    """indices in the raw line of each character of its stripped text (vi_text.running_lines' view)"""
    s = raw
    m = BID.search(s)
    body = s[:m.start()] if m else s
    keep, i = [], 0
    while i < len(body):
        k = SKIP.match(body, i)
        if k:
            i = k.end(); continue
        keep.append(i); i += 1
    txt = ''.join(body[j] for j in keep)
    lead = len(txt) - len(txt.lstrip())
    keep = keep[lead:lead + len(txt.strip())]
    assert ''.join(body[j] for j in keep) == txt.strip()
    return keep


def place(path, targets):
    """targets: [(line text, block id, index of the line in its block, end offset, label, row)] -> new text"""
    text = path.read_text(encoding='utf-8').replace('\r\n', '\n')
    lines = text.split('\n')
    run = running_lines(str(path))
    byblock = {}
    for pos, bid, ln, t in run:
        byblock.setdefault(bid, []).append((ln, t))
    ins = {}                                         # raw line index -> [(raw offset, marker)]
    for t, bid, k, end, lab, r in targets:
        ln, t2 = byblock[bid][k]
        # AI_translation has no ↩️, so the stripped lines differ only by the spaces around the marks
        assert norm(t2) == norm(t), (path.name, bid, k)
        raw = lines[ln - 1]
        assert nfc(raw) == raw
        km = raw_map(raw)
        nm = [j for j in range(len(t2)) if not (t2[j].isspace() and j and t2[j - 1].isspace())]
        assert ''.join(t2[j] if not t2[j].isspace() else ' ' for j in nm) == norm(t2)
        last = nm[len(norm(t[:end])) - 1]            # the term's last letter, in this file's line
        at = km[last] + 1                            # right after it
        d = re.match(r'(?:\[\^d\d+\])+', raw[at:])     # a durchen marker on the term stays with it
        if d:
            at += d.end()
        ins.setdefault(ln - 1, []).append((at, f'[^f{lab}]'))
    for li, items in ins.items():
        raw = lines[li]
        for at, mk in sorted(items, key=lambda x: -x[0]):   # notes at one spot keep their order
            raw = raw[:at] + mk + raw[at:]
        lines[li] = raw
    new = '\n'.join(lines)
    i = re.search(r'^\[\^d\d+\]: ', new, re.M).start()
    body, defs = new[:i].rstrip('\n'), new[i:]
    assert '[^f' not in defs
    flines = '\n'.join(f'[^f{lab}]: {nfc(r["fn"])}' for _, _, _, _, lab, r in targets)
    return body + '\n\n' + flines + '\n\n' + defs


def main():
    hs = hits()
    run = running_lines(str(TRACK))
    idx = {}
    for pos, bid, ln, t in run:
        idx[ln] = sum(1 for p2, b2, l2, _ in run if b2 == bid and l2 < ln)
    targets = [(t, bid, idx[ln], end, i, r) for i, (pos, end, bid, ln, t, r) in enumerate(hs, 1)]
    assert len(set((t, bid, idx_, end) for t, bid, idx_, end, _, _ in targets)) == len(targets), 'two notes at one spot'
    OUT.mkdir(exist_ok=True)
    dest = (lambda p: p) if WRITE else (lambda p: OUT / p.name)
    ai_new = place(AI, targets)
    tr_new = place(TRACK, targets)
    (AI if WRITE else OUT / ('ai-' + AI.name)).write_text(ai_new, encoding='utf-8', newline='\n')
    dest(TRACK).write_text(tr_new, encoding='utf-8', newline='\n')
    fm, _, ob = SUB.read_text(encoding='utf-8').replace('\r\n', '\n').partition('\n---\n')
    lead = ob[:len(ob) - len(ob.lstrip('\n'))]
    dest(SUB).write_text(fm + '\n---\n' + lead + M.body(dest(TRACK), '1-SOURCES/Text/pi-1-subtitle.md'),
                         encoding='utf-8', newline='\n')
    with open(HERE / 'placed.tsv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['label', 'pali', 'term_vi', 'block', 'line'])
        for t, bid, k, end, lab, r in targets:
            w.writerow([f'f{lab}', r['pali'], r['term'], bid, t[max(0, end - 40):end] + f'[^f{lab}]' + t[end:end + 30]])
    print(len(targets), 'notes placed;', 'written' if WRITE else f'dry run: results in {OUT}')


if __name__ == '__main__':
    main()
