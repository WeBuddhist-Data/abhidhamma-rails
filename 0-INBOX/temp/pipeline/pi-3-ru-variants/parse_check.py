"""read-only parser view of the Russian pi-3 track and subtitle copies (the parser's own functions, as pi-2-std-terms/fn_convert.py;
nothing written in 4-SYSTEM): each durchen's span = its lemma, segments as in the copy before the durchens (before/)."""
import contextlib, io, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent; R = H.parents[3]
sys.path.insert(0, str(R / '4-SYSTEM/scripts/parser-root-text')); sys.dont_write_bytecode = True
import durchen  # noqa: E402
import parser as P  # noqa: E402
T = R / '3-TRANSFORMATIONS/Translations/ru-Contemporary-Russian-Abhidhamma'


def parse(path):
    fm, body = P._read_source(pathlib.Path(path))
    body, notes, problems = durchen.split_definitions(body)
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        content, segs, heads, yig, durch, fns = P._build_content_and_segmentation(P._extract_blocks(body, warn=False), 'verse', notes)
    return content, segs, durch, fns, problems, [l for l in err.getvalue().splitlines() if l.strip()]


for name, new, old in (('track', T / 'pi-3-russian-plain.md', H / 'before/track-pi-3-russian-plain.md'),
                       ('subtitle', T / 'pi-3-russian-plain-subtitle.md', H / 'before/track-pi-3-russian-plain-subtitle.md')):
    c, s, d, f, pr, w = parse(new); oc, os_, od, of, opr, ow = parse(old)
    if name == 'track': print('a durchen as the parser gives it:', d[0])
    span = lambda x: (x.get('span') or x)
    txt = lambda x: x.get('text') or x.get('note') or x.get('content') or ''
    bad = [(txt(x)[:60], c[span(x)['start']:span(x)['end']]) for x in d if not txt(x).startswith(c[span(x)['start']:span(x)['end']] + ' ༼')]
    print(f'{name}: segments {len(s)} before {len(os_)} | durchens {len(d)} | span not the lemma: {bad} | footnotes {len(f)} | problems {pr} | warnings {w[:3]}',
          '| left in the content:', re.findall(r'↩|\[\^|\[вариант|!\[\[|\s\^\d', c)[:5], '| content length', len(c), 'before', len(oc))
