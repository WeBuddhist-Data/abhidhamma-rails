"""The parser's view of a Vietnamese copy with durchens (read only; imports 4-SYSTEM/scripts/parser-root-text the way
pi-2-std-terms/fn_convert.py does, writes nothing there, no bytecode). Run it on a scratch copy.
Checks: as many durchens as definitions and markers, each span's text equal to its lemma (the text before ༼), no parser
warning, and the same file with the markers and definitions taken out gives the same content and segments.
usage: python -I -X utf8 -B check_parser_vi.py <copy.md> [<scratch dir for the clean copy>]"""
import contextlib, io, pathlib, re, sys
sys.dont_write_bytecode = True
REPO = pathlib.Path(__file__).resolve().parents[5]
sys.path.insert(0, str(REPO / '4-SYSTEM/scripts/parser-root-text'))
import durchen                                          # noqa: E402
import parser as P                                      # noqa: E402

DEF = re.compile(r'(?m)^\[\^d\d+\]: .*\n?')
MARK = re.compile(r'\[\^d\d+\]')


def parse(path):
    fm, body = P._read_source(pathlib.Path(path))
    body, notes, problems = durchen.split_definitions(body)
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        blocks = P._extract_blocks(body, warn=False)
        content, segs, heads, yig, durch, fns = P._build_content_and_segmentation(blocks, 'verse', notes)
    return content, segs, durch, fns, notes, problems, [l for l in err.getvalue().splitlines() if l.strip()]


src = pathlib.Path(sys.argv[1])
raw = src.read_text(encoding='utf-8')
content, segs, durch, fns, notes, problems, warns = parse(src)
bad = [(d['label'], content[d['start']:d['end']], durchen.lemma_of(d['text'])) for d in durch
       if re.sub(r'\s', '', content[d['start']:d['end']]) != re.sub(r'\s', '', durchen.lemma_of(d['text']))]
print(f'{src.name}: durchens {len(durch)} | definitions {len(DEF.findall(raw))} | markers {len(MARK.findall(DEF.sub("", raw)))} | '
      f'footnotes {len(fns)} | spans not equal to their lemma {len(bad)} {bad[:3]} | warnings {len(problems) + len(warns)} {(problems + warns)[:3]}')
out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else src.parent
clean = out / ('clean-' + src.name)
clean.write_text(re.sub(r'\n{3,}', '\n\n', MARK.sub('', DEF.sub('', raw))), encoding='utf-8', newline='\n')
c2, s2, d2, f2, n2, p2, w2 = parse(clean)
print(f'  without the markers and definitions: content the same {c2 == content} | segments the same {s2 == segs} '
      f'({len(segs)} segments) | notes left {len(d2) + len(f2) + len(n2)}')
for d in sorted(durch, key=lambda d: d['start'])[:3] + sorted(durch, key=lambda d: d['start'])[-2:]:
    print(f'  [{d["label"]}] {d["start"]}-{d["end"]} «{content[d["start"]:d["end"]]}»')
