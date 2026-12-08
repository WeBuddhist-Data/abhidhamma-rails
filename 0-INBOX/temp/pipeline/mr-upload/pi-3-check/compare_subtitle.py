"""Read-only: rebuild the Marathi pi-3 subtitle body in memory from the main note (make_subtitle_copy.body) and
compare it with the subtitle note's body; also at git HEAD as a baseline. Writes nothing in the vault
(temp files of body() go to this folder and are removed).
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/mr-upload/pi-3-check/compare_subtitle.py"""
import re, sys, pathlib, tempfile
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
sys.path.insert(0, str(H.parents[1] / 'pi-2-subtitle-markers'))
tempfile.tempdir = str(H)
from make_subtitle_copy import body as subtitle_body, pieces  # noqa: E402
from diff_main import head, now, split, fmdict, MAIN, SUB  # noqa: E402
ROOT_SUB = '1-SOURCES/Text/pi-3-subtitle.md'
sq = lambda s: re.sub(r'\n{2,}', '\n\n', s.strip('\n'))


def rebuilt(main_text):
    with tempfile.TemporaryDirectory(dir=str(H)) as d:
        p = pathlib.Path(d) / 'main-lf.md'
        p.write_bytes(main_text.encode('utf-8'))
        return subtitle_body(p, ROOT_SUB)


def compare(label, main_text, sub_text):
    mine = rebuilt(main_text)
    theirs = split(sub_text)[1]
    print(f'== {label}: exact {mine.strip(chr(10)) == theirs.strip(chr(10))} | same after blank-line squeeze {sq(mine) == sq(theirs)}')
    pm, pt = pieces(mine), pieces(theirs)
    print(f'   pieces rebuilt {len(pm)} file {len(pt)} | ids same {[a for a, _ in pm] == [a for a, _ in pt]}')
    dm, dt = dict(pm), dict(pt)
    diff = [i for i in dm if dm.get(i) != dt.get(i)] + [i for i in dt if i not in dm]
    print(f'   pieces differing: {len(diff)}')
    for i in diff[:8]:
        print(f'   --- {i}\n     from main : {dm.get(i, "<missing>")[:300]}\n     subtitle  : {dt.get(i, "<missing>")[:300]}')
    if sq(mine) != sq(theirs):  # non-piece differences (headings, transclusions, notes)
        a, b = sq(mine).split('\n'), sq(theirs).split('\n')
        nd = [(k, x, y) for k, (x, y) in enumerate(zip(a, b)) if x != y]
        print(f'   lines {len(a)} vs {len(b)}; differing line positions {len(nd)}')
        for k, x, y in nd[:5]:
            print(f'     line {k}: main->{x[:200]!r}\n             sub ->{y[:200]!r}')
    return diff


def fm_compare(label, main_text, sub_text):
    m, s = fmdict(split(main_text)[0]), fmdict(split(sub_text)[0])
    print(f'== frontmatter {label}: fields differing')
    for k in sorted(set(m) | set(s)):
        if m.get(k) != s.get(k):
            print(f'   {k}: main={str(m.get(k))[:160]!r} | sub={str(s.get(k))[:160]!r}')


if __name__ == '__main__':
    compare('HEAD baseline (HEAD main -> HEAD subtitle)', head(MAIN), head(SUB))
    compare('CURRENT (current main -> current subtitle)', now(MAIN), now(SUB))
    fm_compare('HEAD', head(MAIN), head(SUB))
    fm_compare('CURRENT', now(MAIN), now(SUB))
    print('== subtitle frontmatter HEAD -> NOW changes')
    a, b = fmdict(split(head(SUB))[0]), fmdict(split(now(SUB))[0])
    for k in sorted(set(a) | set(b)):
        if a.get(k) != b.get(k):
            print(f'   {k}: HEAD={str(a.get(k))[:120]!r} NOW={str(b.get(k))[:120]!r}')
    print('rev same as main:', b.get('revised') == fmdict(split(now(MAIN))[0]).get('revised'))
    print('subtitle markers: ↩️ in sub now', now(SUB).count('↩️'), '| [^f refs/defs', now(SUB).count('[^f'), '| [^d', now(SUB).count('[^d'))
    print('subtitle CRLF now', b'\r\n' in (pathlib.Path(H.parents[4]) / SUB).read_bytes()[:4096])
