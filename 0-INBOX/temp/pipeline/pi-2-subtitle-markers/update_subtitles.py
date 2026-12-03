"""Update a translation's subtitle copy after its ↩️ markers moved: rebuild the pieces with the colleague's
build_subtitle.py and put each piece's text into the existing copy under the same block ID. Frontmatter (library ids),
transclusions, headings and notes of the copy stay as they are; only piece texts change, and the IDs must be the same.
usage: update_subtitles.py <source note> <subtitle copy> [--write]   (first run it on the old source: 0 changes = exact)"""
import re, subprocess, sys, tempfile
from pathlib import Path
REPO = Path(__file__).resolve().parents[4]
BUILD = REPO / "0-INBOX/temp/pipeline/pi-1-subtitle/build_subtitle.py"
ID = re.compile(r" (\^[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)$")


def paras(path):
    t = path.read_bytes().decode("utf-8").replace("\r\n", "\n")
    head, sep, body = t.partition("\n---\n")
    return head + sep, body.split("\n\n")


def text_block(p):
    """(id, index of the first text line) of a paragraph that is a text block, else None. A copy puts the transclusion
    in its own paragraph or on the line above."""
    m = ID.search(p.rstrip("\n"))
    if not m or p.lstrip("\n").startswith("#"):
        return None
    return m.group(1)


def fit_lines(text, n):
    """The piece (with its ID) laid out on n lines: the library can replace a line's text in place but cannot add or
    remove lines without re-segmenting, so a piece keeps the number of lines it has there. Too many lines: joined with a
    space, shortest pair first. Too few: broken at the clause end nearest the middle of the longest line (else at the
    nearest space). Words never change."""
    m = ID.search(text)
    lines = text[:m.start()].split("\n")
    while len(lines) > n:
        k = min(range(len(lines) - 1), key=lambda i: len(lines[i]) + len(lines[i + 1]))
        lines[k:k + 2] = [lines[k].rstrip() + " " + lines[k + 1].lstrip()]
    while len(lines) < n:
        k = max(range(len(lines)), key=lambda i: len(lines[i])); s = lines[k]
        sp = [i for i, ch in enumerate(s) if ch == " " and 0 < i < len(s) - 1]
        assert sp, ("cannot break", s)
        clause = [i for i in sp if s[i - 1] in ",;.?!।–…:”"]
        i = min(clause or sp, key=lambda i: abs(i - len(s) / 2))
        lines[k:k + 1] = [s[:i], s[i + 1:]]
    return "\n".join(lines) + m.group(0)


src, copy = Path(sys.argv[1]), Path(sys.argv[2])
with tempfile.TemporaryDirectory() as d:
    out = Path(d) / "b.md"
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", str(BUILD), str(src), str(out), "--title", "x"], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        sys.exit(r.stdout + r.stderr)
    _, built = paras(out)
emb = lambda p: "\n".join(l for l in p.strip("\n").split("\n") if not l.startswith("![["))
new = {text_block(p): emb(p) for p in built if text_block(p) and emb(p)}
head, cp = paras(copy)
old_ids = [text_block(p) for p in cp if text_block(p) and emb(p)]
assert old_ids == [text_block(p) for p in built if text_block(p) and emb(p)], "piece IDs differ"
changed = refit = 0
for i, p in enumerate(cp):
    u = text_block(p)
    if not u or not emb(p) or emb(p) == new[u]:
        continue
    want = fit_lines(new[u], emb(p).count("\n") + 1)       # as many lines as the library has for this piece
    refit += want != new[u]
    if want == emb(p):
        continue
    cp[i] = p.replace(emb(p), want); changed += 1
    assert emb(cp[i]) == want, u
res = head + "\n\n".join(cp)
norm = lambda ps: re.sub(r"\s+", " ", " ".join(re.sub(r" \^\S+$", "", emb(p)) for p in ps if text_block(p) and emb(p)))
assert norm(cp) == norm(paras(copy)[1]), "the text as a whole must stay the same"
print(f"{copy.name}: {len(old_ids)} pieces, {changed} with other text, {refit} laid out on their old number of lines; IDs and the whole text unchanged")
if "--write" in sys.argv:
    copy.write_text(res, encoding="utf-8", newline="")
