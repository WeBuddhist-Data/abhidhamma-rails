"""Read-only: compare Marathi pi-3 main note (and subtitle note) at git HEAD vs the working copy.
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/mr-upload/pi-3-check/diff_main.py > out"""
import re, subprocess, sys, pathlib, collections
R = pathlib.Path(__file__).resolve().parents[5]
D = '3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma'
MAIN = f'{D}/pi-3-marathi-plain.md'
SUB = f'{D}/pi-3-marathi-plain-subtitle.md'
ID = re.compile(r' \^([A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)\s*$')
lf = lambda b: b.decode('utf-8').replace('\r\n', '\n')


def head(p):
    return lf(subprocess.run(['git', 'show', f'HEAD:{p}'], capture_output=True, cwd=R).stdout)


def now(p):
    return lf((R / p).read_bytes())


def split(t):
    fm, _, body = t[4:].partition('\n---\n')
    return fm, body


def fmdict(fm):
    d = {}
    for l in fm.split('\n'):
        m = re.match(r'([A-Za-z_]+):\s?(.*)$', l)
        if m:
            d[m.group(1)] = m.group(2)
    return d


def blocks(body):
    """{id: text} for every paragraph ending in a block id (transclusion lines removed); notes {label: text}."""
    out, notes = collections.OrderedDict(), {}
    for p in body.split('\n\n'):
        lines = [l for l in p.strip('\n').split('\n') if not l.startswith('![[')]
        nl = [l for l in lines if re.match(r'\[\^[a-z]+\d+\]:', l)]
        for l in nl:
            m = re.match(r'\[\^([a-z]+\d+)\]:\s*(.*)$', l)
            notes[m.group(1)] = m.group(2)
        q = '\n'.join(l for l in lines if l not in nl)
        m = ID.search(q)
        if m:
            out[m.group(1)] = q
    return out, notes


strip_marks = lambda s: re.sub(r' ?↩️', '', re.sub(r'\[\^[a-z]+\d+\]', '', s))
strip_notes = lambda s: re.sub(r'\[\^[a-z]+\d+\]', '', s)

if __name__ == '__main__':
    h, n = head(MAIN), now(MAIN)
    hf, hb = split(h); nf, nb = split(n)
    hd, nd = fmdict(hf), fmdict(nf)
    print('== frontmatter fields changed (main)')
    for k in sorted(set(hd) | set(nd)):
        if hd.get(k) != nd.get(k):
            print(f'  {k}: HEAD={hd.get(k)!r}\n      NOW ={nd.get(k)!r}')
    HB, HN = blocks(hb); NB, NN = blocks(nb)
    print('blocks HEAD', len(HB), 'NOW', len(NB), 'same ids/order', list(HB) == list(NB))
    print('notes HEAD', sorted(HN, key=lambda x: (x[0], int(x[1:]))), '\nnotes NOW', len(NN),
          collections.Counter(k[0] for k in NN))
    for k in ('↩️', '[^f', '[^d'):
        print(f'count {k!r}: HEAD {hb.count(k)} NOW {nb.count(k)}')
    head_ids = [i for i in NB if NB[i].startswith('#')]
    changed = [i for i in NB if HB.get(i) != NB[i]]
    words = [i for i in changed if strip_marks(HB.get(i, '')) != strip_marks(NB[i])]
    only_marks = [i for i in changed if i not in words]
    only_notes = [i for i in only_marks if strip_notes(HB.get(i, '')) == strip_notes(NB[i])]
    moved_mk = [i for i in only_marks if i not in only_notes]
    print('changed blocks', len(changed), '| wording changed', len(words), '(headings', sum(i in head_ids for i in words),
          ') | only markers/notes', len(only_marks), '(only note refs', len(only_notes), ', ↩️ moved', len(moved_mk), ')')
    mk_moved_in_words = sum(1 for i in words if HB[i].count('↩️') != NB[i].count('↩️') or
                            [len(x) for x in strip_notes(HB[i]).split('↩️')] != [len(x) for x in strip_notes(NB[i]).split('↩️')])
    print('wording-changed blocks whose ↩️ count changed:', sum(HB[i].count('↩️') != NB[i].count('↩️') for i in words))
    print('blocks with [^f] now:', sum('[^f' in NB[i] for i in NB), '| with [^d] now:', [i for i in NB if '[^d' in NB[i]])
    print('blocks with [^d] at HEAD:', [i for i in HB if '[^d' in HB[i]])
    print('== HEAD notes'); [print(' ', k, v) for k, v in HN.items()]
    print('== NOW durchens'); [print(' ', k, v) for k, v in NN.items() if k.startswith('d')]
    # term swaps: frequent old -> new words
    old_terms = ['तत्त्व', 'घटना', 'समूह', 'इंद्रिय-क्षेत्र', 'बाहेर', 'क्षमता', 'जागृत', 'अनिश्चित', 'संघर्षरहित', 'सजगते']
    for w in old_terms:
        print(f'  term {w}: HEAD {hb.count(w)} NOW {nb.count(w)}')
    new_terms = ['धातू', 'धम्म', 'स्कन्ध', 'आयतन', 'असमाविष्ट', 'इन्द्रिय', 'अव्याकृत', 'अरण', 'स्मृतिप्रस्थान']
    for w in new_terms:
        print(f'  term {w}: HEAD {hb.count(w)} NOW {nb.count(w)}')
    print('== sample changed blocks')
    for i in ['T-1', '3-0', '3-5', '3-6', '3-100', '3-300', '3-518']:
        if i in NB and HB.get(i) != NB[i]:
            print(f'--- ^{i}\n HEAD: {HB.get(i)[:400]}\n NOW : {NB[i][:400]}')
    print('== only-↩️-moved examples', moved_mk[:10])
    for i in moved_mk[:2]:
        print(f'--- ^{i}\n HEAD: {HB[i][:500]}\n NOW : {NB[i][:500]}')
    print('== unchanged blocks', [i for i in NB if HB.get(i) == NB[i]])
