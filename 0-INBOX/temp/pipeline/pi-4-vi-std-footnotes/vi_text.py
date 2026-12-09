"""Read the Vietnamese pi-4 track copy into running-text lines in reading order.

Skips the frontmatter, headings, transclusions, blank lines and the durchen
definitions at the end. Strips [^dN] and [^fN] markers, the subtitle mark and the block id.
Each item: (pos, block_id, line_no, text).
"""
import re
import unicodedata

TRACK = ("D:/Work/OpenPecha/abhidhamma-rails/3-TRANSFORMATIONS/Translations/"
         "vi-Contemporary-Vietnamese-Abhidhamma/pi-4-vietnamese-plain.md")

BID = re.compile(r"\s\^([0-9A-Za-z-]+)\s*$")


def nfc(s):
    return unicodedata.normalize("NFC", s)


def running_lines(path=TRACK):
    lines = open(path, encoding="utf-8").read().split("\n")
    i = 0
    if lines[0].strip() == "---":
        i = 1
        while lines[i].strip() != "---":
            i += 1
        i += 1
    pending = []  # (line_no, text) of the block being read
    out = []
    for n in range(i, len(lines)):
        raw = lines[n]
        s = raw.strip()
        if not s or s.startswith("![[") or s.startswith("#") or re.match(r"^\[\^[a-z]*\d+\]:", s):
            continue
        m = BID.search(s)
        txt = s[: m.start()] if m else s
        txt = re.sub(r"\[\^[df]\d+\]", "", txt).replace("↩️", "").strip()
        pending.append((n + 1, nfc(txt)))
        if m:
            for ln, t in pending:
                out.append((len(out), m.group(1), ln, t))
            pending = []
    return out


def headings(path=TRACK):
    res = []
    for n, raw in enumerate(open(path, encoding="utf-8").read().split("\n")):
        if raw.startswith("#"):
            res.append((n + 1, nfc(raw)))
    return res


def term_re(term):
    """Whole-syllable, case-insensitive match of a Vietnamese term."""
    t = re.escape(nfc(term)).replace(r"\ ", r"\s+")
    return re.compile(r"(?<![\w-])" + t + r"(?![\w-])", re.IGNORECASE)
