"""Shared paths and helpers for the Marathi pi-2 standard-term revision (steps 2-5), adapted from
../../pi-1-std-terms/hi/common.py and ../../pi-1-hi-practitioners/blocks.py (copied, not imported).

The source is always the backup of the plain chapters (../backup-hi-plain/), never the chapters being written.
"""
import sys, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent          # .../pi-2-std-terms/mr
STD = HERE.parent                                        # .../pi-2-std-terms
REPO = HERE.parents[4]
SRC = STD / "backup-mr-plain/pi-2-marathi-plain-rails_split_chapters"
OUT = REPO / "AI_translation/marathi/pi-2-marathi-plain-rails_split_chapters"
PALI = REPO / "AI_translation/pali/pi-2_split_chapters"
STAGE2 = HERE / "stage2"                                  # after the swap (step 2 + scripted agreement)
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


def pali_index():
    """id -> Pāli text, variant brackets removed, lower-cased (for counting)"""
    return {i: BR.sub(" ", IDRE.sub("", c)).lower() for _, bl, _ in load(PALI) for i, c in bl}


def pali_raw():
    return {i: IDRE.sub("", c).strip() for _, bl, _ in load(PALI) for i, c in bl}


def blockmap(data):
    return {b[0]: (ch, b) for ch, bl, _ in data for b in bl}
