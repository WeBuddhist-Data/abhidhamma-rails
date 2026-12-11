"""(pi-1 copy: the Pāli pi-1 was already in durchens before b1e81ab6, so the i-th note of a block is matched to the
i-th marker group of the current Pāli block; the old-bracket column shows the Pāli definition.)
Hindi or Marathi pi-N: match every inline note of the translation to what the Pāli root made of it
(model: my-variants/inventory.py).

python -I -X utf8 -B inventory.py <N> hi|mr   ->  inv-pi-N-<lang>.tsv here, prints the counts and the mismatches

The Pāli before the conversion (git b1e81ab6~1) has the notes as inline brackets; the translation keeps one note per
variant bracket in the same order. The Pāli now has, for each such bracket, a group of markers at that place: [^dK],
[^fN] or both. So the i-th note of a block = the i-th variant bracket of the old Pāli block = the i-th marker group of
the current Pāli block. The old Pāli's brackets that are not variants (no siglum, e.g. [pisuṇāvāco]) have no note in
the translation: they are listed in the mismatch report if the counts do not agree.
Reference columns: the English AI_translation and track durchens/footnotes of the block, the Russian and Burmese
choices (variants.tsv / inv-pi-N.tsv), lobsangshakya's label (पाठभेद or spelling) and his track durchen if any.
"""
import csv
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
H = Path(__file__).resolve().parent
ID = re.compile(r"\^([0-9A-Za-z][\w-]*)\s*$")
GROUP = re.compile(r"(?:\[\^[df]\d+\])+")
NOTE = re.compile(r"\[(?!\[|\^|op:)[^\[\]\n]*\]")   # every bracket of the translation is a note (pi-4 has no other brackets)
PNOTE = re.compile(r"\[(?!\[|\^)[^\[\]\n]*\]|\{[^{}\n]*\}")   # pi-7: the old Pāli wrote its notes in {braces}


def blocks(text):
    text = text.replace("\r\n", "\n")
    if text.startswith("---"):
        text = text[text.index("\n---\n", 4) + 5:]
    out, buf = {}, []
    for line in text.split("\n"):
        if not line.strip() or line.startswith("![[") or re.match(r"^\[\^[df]?\d+\]:", line):
            continue
        buf.append(line)
        m = ID.search(line)
        if m:
            out[m.group(1)] = "\n".join(buf)
            buf = []
    return out


def defs(text):
    return {m.group(1): m.group(2) for m in re.finditer(r"(?m)^\[\^([df]\d+)\]: (.*)$", text)}


def rd(p):
    return (REPO / p).read_text(encoding="utf-8") if (REPO / p).exists() else ""


def main():
    n, lg = int(sys.argv[1]), sys.argv[2]
    L, D = {"hi": ("hindi", "hi-Contemporary-Hindi-Abhidhamma"), "mr": ("marathi", "mr-Contemporary-Marathi-Abhidhamma")}[lg]
    old = blocks(subprocess.run(["git", "show", f"b1e81ab6~1:1-SOURCES/Text/pi-{n}.md"], cwd=REPO,
                                capture_output=True, encoding="utf-8").stdout)
    curtext = rd(f"1-SOURCES/Text/pi-{n}.md")
    cur, pdefs = blocks(curtext), defs(curtext)
    tr = blocks(rd(f"AI_translation/{L}/pi-{n}-{L}-plain.md"))
    trk_t = rd(f"3-TRANSFORMATIONS/Translations/{D}/pi-{n}-{L}-plain.md")
    trk, trk_d = blocks(trk_t), defs(trk_t)
    ref = {}
    for tag, path in (("en_ai", f"AI_translation/english/pi-{n}-english-plain.md"),
                      ("en_track", f"3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/pi-{n}-english-plain.md")):
        t = rd(path)
        eb, ed = blocks(t), defs(t)
        for b, txt in eb.items():
            ks = re.findall(r"\[\^([df]\d+)\]", txt)
            if ks:
                ref.setdefault(b, {})[tag] = " || ".join(f"{k}: {ed.get(k, '?')}" for k in ks)
    ru = {}
    p = H.parent / f"pi-{n}-ru-variants/variants.tsv"
    if p.exists():
        for r in csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE):
            k = r.get("K") or r.get("key") or ""
            same = r.get("same_in_ru") or r.get("same") or ""
            ru[("d" + k) if k.isdigit() else k] = same
    my = {}
    p = H.parent / f"my-variants/inv-pi-{n}.tsv"
    if p.exists():
        for r in csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE):
            for k in r["pali_keys"].split():
                if k.startswith("d"):
                    my[k] = r["same_in_my"]
    rows, bad = [], []
    for bid, mt in tr.items():
        mb = list(NOTE.finditer(mt))
        ob = list(GROUP.finditer(cur.get(bid, "")))
        cg = list(GROUP.finditer(cur.get(bid, "")))
        if not mb and not ob and not cg:
            continue
        heading = mt.lstrip().startswith("#")
        if len(mb) != len(ob) or len(cg) != (0 if heading else len(ob)):
            bad.append((bid, len(mb), len(ob), len(cg), heading))
            continue
        tds = re.findall(r"\[\^d(\d+)\]", trk.get(bid, ""))
        for i, m in enumerate(mb):
            g = cg[i].group(0) if not heading else ""
            keys = re.findall(r"\[\^([df]\d+)\]", g)
            pc = cur.get(bid, "")
            pbefore = pc[max(0, cg[i].start() - 40):cg[i].start()].split("\n")[-1] if g else ""
            dk = [k for k in keys if k[0] == "d"]
            rows.append([bid, i + 1, "heading" if heading else " ".join(keys), " || ".join(pdefs.get(k, "?") for k in re.findall(r"\[\^([df]\d+)\]", ob[i].group(0))) if i < len(ob) else "",
                         " || ".join(f"{k}: {pdefs.get(k, '?')}" for k in keys), pbefore,
                         m.group(0), mt[max(0, m.start() - 90):m.start()].split("\n")[-1],
                         ref.get(bid, {}).get("en_ai", ""), ref.get(bid, {}).get("en_track", ""),
                         ru.get(dk[0], "") if dk else "", my.get(dk[0], "") if dk else "",
                         "पाठभेद" if m.group(0).startswith("[पाठभेद") else "spelling",
                         " | ".join(f"d{x}: {trk_d.get('d' + x, '')}" for x in tds),
                         "", "", "", "", ""])
    with open(H / f"inv-pi-{n}-{lg}.tsv", "w", encoding="utf-8", newline="") as f:
        f.write("block\tidx\tpali_keys\tpali_old_bracket\tpali_defs\tpali_before\tnote\tbefore\t"
                "en_ai_block_notes\ten_track_block_notes\tsame_in_ru\tsame_in_my\tlabel\tblock_track_durchens\t"
                "lemma\tother\tsame\treason\tfootnote\n")
        for r in rows:
            f.write("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in r) + "\n")
    nd = len({k for r in rows for k in r[2].split() if k.startswith("d")})
    nf = len({k for r in rows for k in r[2].split() if k.startswith("f")})
    print(f"pi-{n} {L}: notes {len(rows)}; durchens {nd} of {sum(1 for k in pdefs if k[0] == 'd')}; "
          f"footnotes {nf} of {sum(1 for k in pdefs if k[0] == 'f')}; heading notes {sum(r[2] == 'heading' for r in rows)}; "
          f"blocks not matching {len(bad)}")
    for b in bad[:15]:
        print("   mismatch (block, notes, old Pāli variant brackets, marker groups now, heading)", b)


if __name__ == "__main__":
    main()
