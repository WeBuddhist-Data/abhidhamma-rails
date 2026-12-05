"""Parse block-ID'd vault markdown (root texts and block-aligned translations).

Unit = {"kind": "heading"|"block", "id": str, "text": str (no id, no markers), "raw": str,
        "level": int (headings), "covers": [root ids] (translations: from transclusions)}
"""
import re
import pathlib

MARK = " ↩️"
ID_RE = re.compile(r"\s*\^([A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)\s*$")
TR_RE = re.compile(r"^\s*!\[\[([^#\]]+)#\^([A-Za-z0-9-]+)\]\]\s*$")
HEAD_RE = re.compile(r"^(#{1,6})\s+(.*)$")
FNREF_RE = re.compile(r"\[\^[^\]]+\]")


def split_frontmatter(text):
    if text.startswith("---\n"):
        end = text.index("\n---\n", 4)
        return text[4:end], text[end + 5:]
    return "", text


def clean(s):
    s = s.replace(" ↩️", "").replace("↩️", "")
    s = FNREF_RE.sub("", s)
    return s.strip()


def parse(path):
    fm, body = split_frontmatter(pathlib.Path(path).read_text(encoding="utf-8"))
    units, buf, covers = [], [], []
    for line in body.split("\n"):
        if line.startswith("[^") and "]:" in line[:20]:
            continue  # footnote definition
        m = TR_RE.match(line)
        if m:
            covers.append(m.group(2))
            continue
        if not line.strip():
            buf = [] if not buf else buf  # blank lines inside a block shouldn't occur; keep buffer
            if buf:
                buf = []
            continue
        h = HEAD_RE.match(line)
        if h and not buf:
            mid = ID_RE.search(line)
            if mid:
                units.append({"kind": "heading", "level": len(h.group(1)), "id": mid.group(1),
                              "text": clean(ID_RE.sub("", h.group(2))), "raw": line, "covers": []})
            continue
        buf.append(line)
        mid = ID_RE.search(line)
        if mid:
            raw = "\n".join(buf)
            text = "\n".join(clean(ID_RE.sub("", l) if i == len(buf) - 1 else l)
                             for i, l in enumerate(buf))
            units.append({"kind": "block", "id": mid.group(1), "text": text, "raw": raw,
                          "covers": covers or [mid.group(1)]})
            buf, covers = [], []
    return fm, units


if __name__ == "__main__":
    import sys
    for p in sys.argv[1:]:
        fm, us = parse(p)
        b = [u for u in us if u["kind"] == "block"]
        h = [u for u in us if u["kind"] == "heading"]
        L = sorted(len(u["text"]) for u in b)
        print(p, "blocks", len(b), "headings", len(h), "chars p50/p90/p99/max",
              L[len(L)//2], L[int(len(L)*.9)], L[int(len(L)*.99)], L[-1],
              "total", sum(L), ">2000:", sum(1 for x in L if x > 2000), ">4000:", sum(1 for x in L if x > 4000))
