"""Test of generic risk flags for marked translations (subtitle-markers review, 2026-12-10).

Question: without anything text- or language-specific (no anchors), which units should an AI read? Each signal is
computed per unit (a translation unit with its root pieces, both marked, same piece count):
  merged   the unit covers 2+ root segments (non-1:1: always read)
  drift    at some cut, the share of the unit before the cut differs from the root's share by more than DRIFT
           (columns; a piece much longer/shorter than its root piece, relative to the rest of the unit)
  weak     a translation cut after a plain word (no punctuation, not a line end) where the root cut is after punctuation
  dangling a piece ends with a short line of its own, or the next piece starts with one (≤ SHORT of the piece):
           a question, label or heading cut off from what it belongs to
  weak only counts for a translation that punctuates at least half as much as its root (not Thai or Khmer)
Ground truth for the test: Thai th-2 cuts right after a question line «…เป็นไฉน» where the root piece does not end
with its question (the question split from its answer).
usage: python -I -X utf8 risk_test.py"""
import sys, re, glob, unicodedata, collections
sys.path.insert(0, '4-SYSTEM/Skills/subtitle-markers/scripts')
import align_check as A
M = A.M
DRIFT, SHORT = float(sys.argv[1]) if len(sys.argv) > 1 else .15, float(sys.argv[2]) if len(sys.argv) > 2 else .25
FN = re.compile(r'\[\^[^\]]+\]')


def col(s):
    return sum(1 for c in FN.sub('', s) if not c.isspace() and not unicodedata.category(c).startswith('M'))


def punct_end(s):
    s = FN.sub('', s).rstrip()
    return bool(s) and unicodedata.category(s[-1]).startswith('P')


def signals(P, T):
    """P, T: lists of pieces (root, translation), same length. Returns the set of signals."""
    out = set()
    wp, wt = [col(x) for x in P], [col(x) for x in T]
    sp, st = sum(wp) or 1, sum(wt) or 1
    cp = [sum(wp[:k + 1]) / sp for k in range(len(P) - 1)]
    ct = [sum(wt[:k + 1]) / st for k in range(len(T) - 1)]
    if any(abs(a - b) > DRIFT for a, b in zip(cp, ct)):
        out.add('drift')
    # weak: only for a translation that punctuates about as much as its root
    pt, pr = sum(punct_count(x) for x in T), sum(punct_count(x) for x in P)
    for k in range(len(T) - 1):
        t_good = punct_end(T[k]) or T[k + 1].startswith('\n')
        if pt >= .5 * pr and punct_end(P[k]) and not t_good:
            out.add('weak')
        # dangling: a piece ends with a short line of its own (a question, label or heading that belongs with
        # what follows), or the next piece starts with a short line that ends what came before
        last = T[k].rstrip('\n').split('\n')[-1] if '\n' in T[k].strip('\n') else None
        first = T[k + 1].lstrip('\n').split('\n')[0] if '\n' in T[k + 1].strip('\n') else None
        if (last is not None and col(last) <= SHORT * wt[k]) or (first is not None and col(first) <= SHORT * wt[k + 1]):
            out.add('dangling')
    return out


def punct_count(s):
    return sum(1 for c in FN.sub('', s) if unicodedata.category(c).startswith('P'))


def units_with_pieces(path, n):
    t = open(path, encoding='utf-8').read()
    root = A.root_pieces(open(f'1-SOURCES/Text/pi-{n}.md', encoding='utf-8').read())
    for ids, p in A.units(t):
        if M not in p:
            continue
        ptext = (M + ' ').join(root[i] for i in ids if i in root)
        body = A.ID.sub('', p)
        P = [x.strip() for x in ptext.split(M)]
        T = re.split(re.escape(M) + r' ?', body)       # keep line breaks inside the translation pieces
        if len(P) != len(T):
            continue
        yield A.ID.search(p).group(1), ids, P, T


def run(path, n, truth=None):
    flags, total = collections.Counter(), 0
    any_flag, caught = set(), collections.Counter()
    for uid, ids, P, T in units_with_pieces(path, n):
        total += 1
        s = signals(P, T)
        if len(ids) > 1:
            s.add('merged')
        for x in s:
            flags[x] += 1
        if s:
            any_flag.add(uid)
        if truth is not None and uid in truth:
            for x in s:
                caught[x] += 1
            caught['any'] += bool(s)
    return total, flags, any_flag, caught


def thai_truth(n):
    """Units with a Thai cut right after a question line where the root piece does not end with '?'."""
    out = set()
    for uid, ids, P, T in units_with_pieces(glob.glob(f'1-SOURCES/Translations/Thai/th-{n}-thai_tipitaka.md')[0], n):
        for k in range(len(T) - 1):
            if re.search(r'เป็นไฉน\s*$', T[k]) and not re.search(r'\?["’”]?(ti)?$', FN.sub('', P[k])):
                out.add(uid)
    return out


if __name__ == '__main__':
    print(f'DRIFT {DRIFT}  SHORT {SHORT}')
    truth = thai_truth(2)
    total, flags, flagged, caught = run(glob.glob('1-SOURCES/Translations/Thai/th-2-thai_tipitaka.md')[0], 2, truth)
    print(f'th-2: {len(truth)} units with a question cut off from its answer (ground truth)')
    print(f'  caught by any signal: {caught["any"]}/{len(truth)}; by each: ' +
          ', '.join(f'{k} {caught[k]}' for k in ('drift', 'weak', 'dangling', 'merged')))
    print(f'  units flagged in all: {len(flagged)}/{total} ({len(flagged) / total:.0%}); by each: ' +
          ', '.join(f'{k} {flags[k]}' for k in ('drift', 'weak', 'dangling', 'merged')))
    T_ = '3-TRANSFORMATIONS/Translations/'
    for n, f in ((2, T_ + 'en-Contemporary-English-Abhidhamma/pi-2-english-plain.md'),
                 (2, T_ + 'ru-Contemporary-Russian-Abhidhamma/pi-2-russian-plain.md'),
                 (2, T_ + 'hi-Contemporary-Hindi-Abhidhamma/pi-2-hindi-plain.md'),
                 (1, T_ + 'en-Contemporary-English-Abhidhamma/pi-1-english-plain.md'),
                 (4, '1-SOURCES/Translations/Vietnamese/vi-4-tinh_su.md'),
                 (7, '1-SOURCES/Translations/Khmer/km-7-buddhist_institute.md')):
        total, flags, flagged, _ = run(f, n)
        print(f'{f.split("/")[-1]:32} flagged {len(flagged)}/{total} ({len(flagged) / max(1, total):.0%}): ' +
              ', '.join(f'{k} {flags[k]}' for k in ('drift', 'weak', 'dangling', 'merged')))
