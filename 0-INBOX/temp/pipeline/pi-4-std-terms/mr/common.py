"""Shared paths and helpers for the Marathi pi-4 (Puggalapaññatti) standard-term revision (steps 2-5), copied from
../hi/common.py (the Hindi pi-4, copied, not imported; Marathi paths).

The source is always the backup of the plain chapters (../backup-mr-text/), never the chapters being written.
PI4_DEV=<dir> reads the same files from a fast local copy (<dir>/mr = the backup chapters, checked against
../backup-mr-text/SHA256SUMS before use; <dir>/pa = the Pāli split chapters).

The Pāli used for the anchors (pali_index, pali_raw) is 1-SOURCES/Text/pi-4.md, as the brief asks: its subtitle markers
« ↩️» and its variant-note markers «[^dN]» (and their definition lines) are removed first. Per block it has the same
lines as AI_translation/pali/pi-4_split_chapters/ (checked: 250 blocks, the same IDs, the same line count per block, the
same words), so the line-level anchors stay aligned with the Marathi lines. The split chapters are still used for the
chapter order and the inline variant brackets the Marathi mirrors.
"""
import sys, pathlib, re, os, hashlib

HERE = pathlib.Path(__file__).resolve().parent          # .../pi-4-std-terms/mr
STD = HERE.parent                                        # .../pi-4-std-terms
REPO = HERE.parents[4]
BACKUP = STD / "backup-mr-text"
SRC = BACKUP / "pi-4-marathi-plain-rails_split_chapters"
OUT = REPO / "AI_translation/marathi/pi-4-marathi-plain-rails_split_chapters"
PALI = REPO / "AI_translation/pali/pi-4_split_chapters"
PALI_SRC = REPO / "1-SOURCES/Text/pi-4.md"
if os.environ.get("PI4_DEV"):
    _d = pathlib.Path(os.environ["PI4_DEV"])
    SRC, PALI = _d / "mr", _d / "pa"
    if os.environ.get("PI4_OUT"):
        OUT = pathlib.Path(os.environ["PI4_OUT"])
    # the dev copy must be byte-identical to the backup (SHA256SUMS)
    for _l in (BACKUP / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        _h, _p = _l.split(None, 1)
        if _p.startswith("pi-4-marathi-plain-rails_split_chapters/"):
            _f = SRC / _p.split("/", 1)[1]
            if hashlib.sha256(_f.read_bytes()).hexdigest() != _h:
                sys.exit(f"PI4_DEV copy differs from the backup: {_f}")
STAGE2 = HERE / "stage2"                                  # after the swap (step 2)
ORDER = ["preamble"] + [p.stem for p in sorted(PALI.glob("*.md"), key=lambda p: (int(p.stem.split("-")[0]) if p.stem[0].isdigit() else 0)) if p.stem not in ("preamble", "frontmatter")]
CHUNK = re.compile(r".*?\^[0-9A-Za-z-]+[ \t]*(?:\n|$)", re.S)
IDRE = re.compile(r"\^([0-9A-Za-z-]+)[ \t]*\n?$")
BR = re.compile(r"\[[^\]]*\]")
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
    """mask bracket contents and the ID; -> (masked, restore)"""
    store = []
    def keep(m):
        store.append(m.group(0)); return f"{len(store)-1}"
    m_ = BR.sub(keep, c)
    m_ = re.sub(r"\^[0-9A-Za-z-]+[ \t]*\n?$", keep, m_)
    def restore(s):
        return re.sub("(\\d+)", lambda m: store[int(m.group(1))], s)
    return m_, restore


def save(data, folder):
    folder.mkdir(parents=True, exist_ok=True)
    for ch, bl, tail in data:
        (folder / f"{ch}.md").write_text("".join(c for _, c in bl) + tail, encoding="utf-8", newline="\n")


_SRC_BLOCKS = None


def _source_blocks():
    """id -> the block text of 1-SOURCES/Text/pi-4.md with « ↩️» and the «[^dN]» markers removed (the ID kept)"""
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
    """id -> Pāli text (1-SOURCES pi-4.md), lower-cased (for counting)"""
    return {i: BR.sub(" ", IDRE.sub("", c)).lower() for i, c in _source_blocks().items()}


def pali_raw():
    return {i: IDRE.sub("", c).strip() for i, c in _source_blocks().items()}


def blockmap(data):
    return {b[0]: (ch, b) for ch, bl, _ in data for b in bl}
