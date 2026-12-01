"""review6 helpers (own copy; reads only)."""
import re, pathlib, difflib
HERE = pathlib.Path(__file__).resolve().parent
STD = HERE.parents[1]
REPO = HERE.parents[5]
NOW = REPO / "AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters"
BAK = STD / "backup-hi-plain/pi-2-hindi-plain-rails_split_chapters"
PALI = REPO / "AI_translation/pali/pi-2_split_chapters"
ORDER = ["preamble"] + [f"{n}-{s}" for n, s in sorted(((int(p.stem.split('-')[0]), p.stem.split('-',1)[1]) for p in PALI.glob("[0-9]*.md")))]
CHUNK = re.compile(r".*?\^[0-9A-Za-z-]+[ \t]*(?:\n|$)", re.S)
IDRE = re.compile(r"\^([0-9A-Za-z-]+)[ \t]*\n?$")
def load(folder, keepfn=False):
    res = {}
    order = []
    fns = {}
    for ch in ORDER:
        t = (folder / f"{ch}.md").read_text(encoding="utf-8")
        pos = 0
        for m in CHUNK.finditer(t):
            c = m.group(0); i = IDRE.search(c).group(1)
            res[i] = (ch, c); order.append(i); pos = m.end()
        fns[ch] = t[pos:]
    return (res, order, fns) if keepfn else (res, order)
def lines(c):
    c = IDRE.sub("", c)
    return [l for l in c.split("\n") if l.strip()]
