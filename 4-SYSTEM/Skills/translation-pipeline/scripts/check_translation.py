"""Check translated chapters against their Pāli chapters, line by line.

usage: python -I -X utf8 -B check_translation.py <pali file or folder> <translation file or folder> --pe MARK
  --pe MARK  how this language writes the Pāli's "…pe…": "…pe…" (English), "…पे०…" (Hindi, Marathi), "…পে…" (Bengali),
             "…" (Russian, Burmese, Vietnamese)
  --notes-moved  the notes are out of the text already: don't compare brackets
Folders: every .md in the translation folder is checked against the file of the same name.

Checks: the same block IDs in the same order; the same number of lines per block; per line the same number of
"…pe…", of other "…", of dashes (— and –) and of "[" / "{" notes, and the same heading level; one blank line
between blocks; Unicode NFC. Exit 1 if anything differs.
"""
import argparse, pathlib, re, sys, unicodedata

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("pali", type=pathlib.Path)
ap.add_argument("translation", type=pathlib.Path)
ap.add_argument("--pe", required=True)
ap.add_argument("--notes-moved", action="store_true")
a = ap.parse_args()

ID = re.compile(r"\^([0-9A-Za-z-]+)\s*$")
PALI_PE = re.compile(r"…\s?pe\s?…", re.I)


def load(path):
    raw = path.read_bytes().decode("utf-8-sig")
    text = raw.replace("\r\n", "\n")
    if text.startswith("---\n"):
        text = text[text.index("\n---", 3) + 4:]
    return text.strip("\n"), [l for l in text.splitlines() if l.strip()]


def blocks(lines):
    out, n = [], 0
    for l in lines:
        n += 1
        m = ID.search(l)
        if m:
            out.append((m.group(1), n)); n = 0
    return out, n


def marks(line, pe):
    """counts of: …pe…, other …, dashes, notes"""
    if pe is None:
        n_pe, rest = len(PALI_PE.findall(line)), PALI_PE.sub("", line)
    elif pe == "…":
        n_pe, rest = 0, line
    else:
        n_pe, rest = line.count(pe), line.replace(pe, "")
    return n_pe, rest.count("…"), line.count("—") + line.count("–"), line.count("[") + line.count("{")


if a.translation.is_dir():
    pairs = [(a.pali / p.name, p) for p in sorted(a.translation.glob("*.md"))]
    for p in sorted(a.pali.glob("*.md")):
        if not (a.translation / p.name).exists():
            print(f"{p.name}: not translated yet")
else:
    pairs = [(a.pali, a.translation)]

failed = 0
for pf, tf in pairs:
    if not pf.exists():
        print(f"{tf.name}: PROBLEM, no Pāli file of this name"); failed += 1; continue
    (_, P), (text, T) = load(pf), load(tf)
    (bp, _), (bt, tail) = blocks(P), blocks(T)
    errs = []
    ip, it = [i for i, _ in bp], [i for i, _ in bt]
    if ip != it:
        missing, extra = [i for i in ip if i not in set(it)], [i for i in it if i not in set(ip)]
        errs.append(f"block IDs differ: {len(ip)} in the Pāli, {len(it)} here; missing {missing[:5]}, extra {extra[:5]}"
                    + ("" if missing or extra else "; same IDs in another order or repeated"))
    else:
        errs += [f"^{i}: {x} lines in the Pāli, {y} here" for (i, x), (_, y) in zip(bp, bt) if x != y]
    if tail:
        errs.append(f"{tail} lines after the last block ID")
    if "\n\n\n" in text:
        errs.append("double blank line")
    if text != unicodedata.normalize("NFC", text):
        errs.append("not Unicode NFC")
    if not errs:  # the lines pair up, so compare them one by one
        block = iter(i for i, n in bp for _ in range(n))
        for x, y in zip(P, T):
            i = next(block)
            mp, mt = list(marks(x, None)), list(marks(y, a.pe))
            if a.pe == "…":
                mp[:2] = [0, mp[0] + mp[1]]
            for name, u, v in zip(("…pe…", "…", "dashes", "notes"), mp, mt):
                if u != v and not (name == "notes" and a.notes_moved):
                    errs.append(f"^{i}: {name}: {u} in the Pāli, {v} here")
            if re.match(r"#*", x).group() != re.match(r"#*", y).group():
                errs.append(f"^{i}: heading level")
    print(f"{tf.name}: " + (f"PROBLEMS {len(errs)}" if errs else f"OK, {len(bt)} blocks, {len(T)} lines"))
    for e in errs[:20]:
        print("   ", e)
    failed += bool(errs)
sys.exit(1 if failed else 0)
