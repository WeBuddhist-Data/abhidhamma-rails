"""Syllable and syllable-bigram counts of the Vietnamese corpus (1-SOURCES/Translations/Vietnamese/vi-*-tinh_su.md),
for align_vi.py: two syllables that often stand together form one word, so a cut between them is penalised.
Computed in memory each run (a few seconds); nothing is written. Markers ' ↩️' are ignored, so the counts do not
change when the corpus is marked.
usage: import vi_bigrams; c1, c2 = vi_bigrams.counts()      (c2 keys are "a b", kept when seen 3 times or more)"""
import re, collections, glob
from pathlib import Path

REPO = Path(__file__).resolve().parents[5]
CORPUS = '1-SOURCES/Translations/Vietnamese/vi-*-tinh_su.md'
_P = re.compile(r'^[\W_]+|[\W_]+$')


def counts(repo=REPO):
    c1 = collections.Counter(); c2 = collections.Counter()
    for f in sorted(glob.glob(str(Path(repo) / CORPUS))):
        for l in open(f, encoding='utf-8'):
            if l.startswith(('---', '![[', '#')):
                continue
            prev = None
            for t in l.replace(' ↩️', '').split():
                w = _P.sub('', t).lower()
                if not w or t.startswith('^'):
                    prev = None; continue
                c1[w] += 1
                if prev:
                    c2[(prev, w)] += 1
                prev = w if not re.search(r'[\W_]$', t) else None
    if not c1:
        raise SystemExit(f'vi_bigrams: no corpus found at {Path(repo) / CORPUS}')
    return dict(c1), {a + ' ' + b: v for (a, b), v in c2.items() if v >= 3}
