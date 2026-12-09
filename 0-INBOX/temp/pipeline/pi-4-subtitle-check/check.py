"""Read-only check of pi-4 translations (2026-12-08): 1. subtitle markers per block against the Pali,
2. subtitle copy present and equal to a rebuild from the main text, 3. subtitle pieces equal to the Pali subtitle's.
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/pi-4-subtitle-check/check.py"""
import re, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent
R = H.parents[3]
sys.path.insert(0, str(R / "0-INBOX/temp/pipeline/pi-2-subtitle-markers"))
import make_subtitle_copy as MS  # noqa: E402

T = "3-TRANSFORMATIONS/Translations"
NOTES = [f"{T}/en-Contemporary-English-Abhidhamma/pi-4-english-plain.md",
         f"{T}/hi-Contemporary-Hindi-Abhidhamma/pi-4-hindi-plain.md",
         f"{T}/mr-Contemporary-Marathi-Abhidhamma/pi-4-marathi-plain.md",
         f"{T}/my-Contemporary-Burmese-Abhidhamma/pi-4-burmese-plain.md",
         f"{T}/ru-Contemporary-Russian-Abhidhamma/pi-4-russian-plain.md",
         f"{T}/vi-Contemporary-Vietnamese-Abhidhamma/pi-4-vietnamese-plain.md",
         "1-SOURCES/Translations/Thai/th-4-thai_tipitaka.md"]
PALI, PALI_SUB = "1-SOURCES/Text/pi-4.md", "1-SOURCES/Text/pi-4-subtitle.md"
rd = lambda p: (R / p).read_bytes().decode("utf-8").replace("\r\n", "\n")
body_of = lambda t: re.match(r"---\n.*?\n---\n(.*)", t, re.S).group(1)
ID = re.compile(r" \^([A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)\s*$")
sq = lambda s: re.sub(r"\n{2,}", "\n\n", s.strip("\n"))


def blocks(body):
    out = {}
    for p in body.split("\n\n"):
        q = "\n".join(l for l in p.strip("\n").split("\n") if not l.startswith("![["))
        m = ID.search(q)
        if m:
            out[m.group(1)] = q
    return out


def piece_ids(body):
    return [i.lstrip("^") for i, _ in MS.pieces(body)]


pb = blocks(body_of(rd(PALI)))
psub = body_of(rd(PALI_SUB))
pids = piece_ids(psub)
pall = list(blocks(psub))
print(f"Pali pi-4: {len(pb)} blocks, {sum(v.count('↩️') for v in pb.values())} markers; Pali subtitle: {len(pids)} text pieces\n")
for note in NOTES:
    name = Path(note).stem
    print(f"== {name}")
    tb = blocks(body_of(rd(note)))
    miss, extra = [b for b in pb if b not in tb], [b for b in tb if b not in pb]
    mk = [(b, pb[b].count("↩️"), tb[b].count("↩️")) for b in pb if b in tb and pb[b].count("↩️") != tb[b].count("↩️")]
    print(f"  1. markers: {sum(v.count('↩️') for v in tb.values())} (Pali {sum(v.count('↩️') for v in pb.values())});"
          f" blocks with a different count: {len(mk)} {mk[:8]}; ids missing {len(miss)} {miss[:5]}; extra {len(extra)} {extra[:5]}")
    sub = note[:-3] + "-subtitle.md"
    with tempfile.TemporaryDirectory() as tmp:
        lf = Path(tmp) / "main-lf.md"
        lf.write_bytes(rd(note).encode("utf-8"))
        rebuilt = MS.body(lf, PALI_SUB)
    if (R / sub).exists():
        cur = body_of(rd(sub))
        same = sq(cur) == sq(rebuilt)
        diff = sum(a != b for a, b in zip(MS.pieces(cur), MS.pieces(rebuilt)))
        print(f"  2. subtitle copy: present; equal to a rebuild from the main text: {same}; pieces differing {diff}")
        target = cur
    else:
        print("  2. subtitle copy: MISSING (checking a rebuild from the main text instead)")
        target = rebuilt
    tids = piece_ids(target)
    trans = re.findall(r"!\[\[([^#\]]+)#\^([^\]]+)\]\]", target)
    bad_tr = [(f, i) for f, i in trans if f != PALI_SUB or i not in pall]
    # each transclusion must be followed by the piece with the same id
    paras = [p.strip("\n") for p in target.split("\n\n") if p.strip("\n")]
    pairs_bad = [p for k, p in enumerate(paras) if p.startswith("![[")
                 and (k + 1 >= len(paras) or not (ID.search(paras[k + 1]) and ID.search(paras[k + 1]).group(1) == p.split("#^")[1].rstrip("]")))]
    print(f"  3. segmentation: pieces {len(tids)} (Pali subtitle {len(pids)}); same ids in order: {tids == pids};"
          f" missing {[i for i in pids if i not in tids][:5]} extra {[i for i in tids if i not in pids][:5]};"
          f" transclusions {len(trans)}, bad target {len(bad_tr)}, not followed by their piece {len(pairs_bad)}")
    print()
