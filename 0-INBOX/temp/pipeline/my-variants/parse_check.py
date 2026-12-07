"""Read-only parser view of a Burmese track/subtitle copy (the parser's own functions, as pi-4-ru-variants/parse_check.py;
nothing written in 4-SYSTEM): segments, each durchen's span = its lemma, footnotes come out as footnotes.
usage: python -I -X utf8 -B parse_check.py <file> [<old file from git, for the segment count>]"""
import contextlib
import io
import pathlib
import re
import subprocess
import sys
import tempfile

H = pathlib.Path(__file__).resolve().parent
R = H.parents[3]
sys.path.insert(0, str(R / "4-SYSTEM/scripts/parser-root-text"))
sys.dont_write_bytecode = True
import durchen  # noqa: E402
import parser as P  # noqa: E402


def parse(path):
    fm, body = P._read_source(pathlib.Path(path))
    body, notes, problems = durchen.split_definitions(body)
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        content, segs, heads, yig, durch, fns = P._build_content_and_segmentation(P._extract_blocks(body, warn=False), "verse", notes)
    return content, segs, durch, fns, problems, [l for l in err.getvalue().splitlines() if l.strip()]


f = pathlib.Path(sys.argv[1])
c, s, d, fn, pr, w = parse(f)
old_n = None
if len(sys.argv) > 2:
    t = subprocess.run(["git", "show", f"HEAD:{sys.argv[2]}"], cwd=R, capture_output=True).stdout
    with tempfile.NamedTemporaryFile(suffix=".md", delete=False) as tmp:
        tmp.write(t)
    old_n = len(parse(tmp.name)[1])
span = lambda x: (x.get("span") or x)
txt = lambda x: x.get("text") or x.get("note") or x.get("content") or ""
bad = [(txt(x)[:50], c[span(x)["start"]:span(x)["end"]]) for x in d
       if not txt(x).startswith(c[span(x)["start"]:span(x)["end"]] + " ༼")]
print(f"{f.name}: segments {len(s)} (HEAD {old_n}) | durchens {len(d)} | span not the lemma {len(bad)} {bad[:3]} | "
      f"footnotes {len(fn)} | problems {pr[:3]} | warnings {w[:3]} | left in content: "
      f"{re.findall(r'↩|\[\^|ပါဌ်ကွဲ|စာလုံးပေါင်းကွဲ|!\[\[', c)[:5]}")
