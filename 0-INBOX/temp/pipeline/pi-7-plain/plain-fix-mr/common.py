"""Shared paths and helpers for the Marathi pi-7 (Paṭṭhāna) plain re-run, Phase A. Copied from
../../pi-6-plain/plain-fix/common.py (itself from pi-5) (copied, not imported) and adapted: pi-7 paths, the language set by LG below
(plain-fix-mr/common.py is the same file with LG = "mr").

The source is always the backup of the plain chapters (../backup-<lg>-text/, = HEAD), never the chapters in use.
PI7_DEV=<dir> reads the same files from a fast local copy (<dir>/<lg> = the backup chapters, checked against
../backup-<lg>-text/SHA256SUMS before use; <dir>/pa = the Pāli split chapters; <dir>/pi-7.md = ../pali-before.md).

The Pāli used for the anchors (pali_index, pali_raw) is ../pali-before.md (= 1-SOURCES/Text/pi-7.md at d9dfb515) with its « ↩️» markers and «[^dN]»
markers (and their definitions) removed. The split chapters give the chapter order and the inline variant brackets.
"""
import sys, pathlib, re, os, hashlib

LG = "mr"
LANGNAME = {"hi": "hindi", "mr": "marathi"}[LG]
HERE = pathlib.Path(__file__).resolve().parent          # .../pi-7-plain/plain-fix(-mr)
WORK = HERE.parent                                       # .../pi-7-plain
REPO = HERE.parents[4]
BACKUP = WORK / f"backup-{LG}-text"
SUB = f"pi-7-{LANGNAME}-plain-rails_split_chapters"
SRC = BACKUP / SUB
PALI = REPO / "AI_translation/pali/pi-7_split_chapters"
PALI_SRC = WORK / "pali-before.md"   # git show d9dfb515:1-SOURCES/Text/pi-7.md (before the senior's footnotes)
if os.environ.get("PI7_DEV"):
    _d = pathlib.Path(os.environ["PI7_DEV"])
    SRC, PALI, PALI_SRC = _d / LG, _d / "pa", _d / "pi-7.md"
    # the dev copy must be byte-identical to the backup (SHA256SUMS)
    _sums = BACKUP / "SHA256SUMS"
    if not _sums.exists():          # the backup still copying (iCloud): the HEAD hashes of the dev copy
        print("note: no backup SHA256SUMS yet; checking against", _d / f"{LG}.sha", file=sys.stderr); _sums = _d / f"{LG}.sha"
    for _l in _sums.read_text(encoding="utf-8").splitlines():
        _h, _p = _l.split(None, 1)
        if _p.startswith(SUB + "/"):
            _f = SRC / _p.split("/", 1)[1]
            if hashlib.sha256(_f.read_bytes()).hexdigest() != _h:
                sys.exit(f"PI7_DEV copy differs from the backup: {_f}")
ORDER = ["preamble"] + [p.stem for p in sorted(PALI.glob("*.md"), key=lambda p: tuple(int(x) for x in re.findall(r"\d+", p.stem)[:2]) if p.stem[0].isdigit() else (0,)) if p.stem not in ("preamble", "frontmatter")]
CHUNK = re.compile(r".*?\^[0-9A-Za-z-]+[ \t]*(?:\n|$)", re.S)
IDRE = re.compile(r"\^([0-9A-Za-z-]+)[ \t]*\n?$")
BR = re.compile(r"\[[^\]]*\]|\{[^}]*\}")   # pi-7: the Marathi writes its variant notes in braces, and the Pāli its 5 editor's notes
L = r"ऀ-ॣॱ-ॿ"  # Devanagari letters and signs (not danda, digits)
W = r"(?<![" + L + r"])"
E = r"(?![" + L + r"])"


def chunks(text):
    out, pos = [], 0
    for m in CHUNK.finditer(text):
        out.append(m.group(0)); pos = m.end()
    return out, text[pos:]


def load(folder):
    """-> list of (chapter, [ [id, chunk_text], ... ], tail)"""
    res = []
    for ch in ORDER:
        t = (folder / f"{ch}.md").read_text(encoding="utf-8")
        cs, tail = chunks(t)
        res.append((ch, [[IDRE.search(c).group(1), c] for c in cs], tail))
    return res


def mask(c):
    """mask bracket contents and the ID; -> (masked, restore). The mask uses private-use characters (not digits:
    Kathāvatthu numbers its sections), so a pattern never matches inside a masked note."""
    store = []
    def keep(m):
        store.append(m.group(0)); return chr(0xE000 + len(store) - 1)
    m_ = BR.sub(keep, c)
    m_ = re.sub(r"\^[0-9A-Za-z-]+[ \t]*\n?$", keep, m_)
    def restore(s):
        return re.sub("[-]", lambda m: store[ord(m.group(0)) - 0xE000], s)
    return m_, restore


def save(data, folder):
    folder.mkdir(parents=True, exist_ok=True)
    for ch, bl, tail in data:
        (folder / f"{ch}.md").write_text("".join(c for _, c in bl) + tail, encoding="utf-8", newline="\n")


_SRC_BLOCKS = None


def _source_blocks():
    """id -> the block text of 1-SOURCES/Text/pi-7.md with « ↩️» and the «[^dN]» markers removed (the ID kept)"""
    global _SRC_BLOCKS
    if _SRC_BLOCKS is None:
        t = PALI_SRC.read_text(encoding="utf-8")
        if not t.strip():
            sys.exit(f"{PALI_SRC} read empty (iCloud): run brctl download and retry")
        body = t.split("\n---\n", 1)[1]
        body = re.sub(r"(?m)^\[\^d\d+\]: .*\n?", "", body)
        body = body.replace(" ↩️", "").replace("↩️", "")
        body = re.sub(r"\[\^d\d+\]", "", body)
        _SRC_BLOCKS = {}
        for c in chunks(body)[0]:
            i = IDRE.search(c).group(1)
            if not i.startswith("d"):
                _SRC_BLOCKS[i] = c
    return _SRC_BLOCKS


def pali_index():
    """id -> Pāli text (1-SOURCES pi-7.md), lower-cased (for counting)"""
    return {i: BR.sub(" ", IDRE.sub("", c)).lower() for i, c in _source_blocks().items()}


def pali_raw():
    return {i: IDRE.sub("", c).strip() for i, c in _source_blocks().items()}


def blockmap(data):
    return {b[0]: (ch, b) for ch, bl, _ in data for b in bl}
