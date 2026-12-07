"""Burmese pi-N: match every inline note of the Burmese to what the Pāli root made of it.

python -I -X utf8 -B inventory.py <N>   ->  inv-pi-N.tsv, prints the counts and the mismatches

The Pāli before the conversion (git b1e81ab6~1) has the notes as inline brackets; the
Burmese was translated from that and keeps the same brackets in the same order. The
Pāli now has, for each such bracket, a group of markers at that place: [^dK] (durchen),
[^fN] (footnote) or both, or nothing (heading note taken out). So the i-th bracket of a
Burmese block = the i-th bracket of the old Pāli block = the i-th marker group of the
current Pāli block (heading brackets have no group).
"""
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
H = Path(__file__).resolve().parent
ID = re.compile(r"\^([0-9A-Za-z][\w-]*)\s*$")
GROUP = re.compile(r"(?:\[\^[df]\d+\])+")


def note_rx(n):
    return re.compile(r"\[(?!\[|\^)[^\[\]\n]*\]" + (r"|\{[^{}\n]*\}" if n == 7 else ""))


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


def main():
    n = int(sys.argv[1])
    NOTE = note_rx(n)
    old = blocks(subprocess.run(["git", "show", f"b1e81ab6~1:1-SOURCES/Text/pi-{n}.md"], cwd=REPO,
                                capture_output=True, encoding="utf-8").stdout)
    curtext = (REPO / f"1-SOURCES/Text/pi-{n}.md").read_text(encoding="utf-8")
    cur, pdefs = blocks(curtext), defs(curtext)
    my = blocks((REPO / f"AI_translation/burmese/pi-{n}-burmese-plain.md").read_text(encoding="utf-8"))
    # English reference: the notes of the same block in the English book file and track copy
    ref = {}
    for tag, path in (("en_ai", f"AI_translation/english/pi-{n}-english-plain.md"),
                      ("en_track", f"3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/pi-{n}-english-plain.md")):
        p = REPO / path
        if not p.exists():
            continue
        t = p.read_text(encoding="utf-8")
        eb, ed = blocks(t), defs(t)
        for b, txt in eb.items():
            ks = re.findall(r"\[\^([df]\d+)\]", txt)
            if ks:
                ref.setdefault(b, {})[tag] = " || ".join(f"{k}: {ed.get(k, '?')}" for k in ks)
    rows, bad = [], []
    for bid, mt in my.items():
        mb = list(NOTE.finditer(mt))
        ob = list(NOTE.finditer(old.get(bid, "")))
        cg = list(GROUP.finditer(cur.get(bid, "")))
        if not mb and not ob and not cg:
            continue
        heading = mt.lstrip().startswith("#")
        want = 0 if heading else len(ob)
        if len(mb) != len(ob) or len(cg) != want:
            bad.append((bid, len(mb), len(ob), len(cg), heading))
            continue
        for i, m in enumerate(mb):
            g = cg[i].group(0) if not heading else ""
            keys = re.findall(r"\[\^([df]\d+)\]", g)
            pc = cur.get(bid, "")
            pbefore = pc[max(0, cg[i].start() - 40):cg[i].start()].split("\n")[-1] if g else ""
            rows.append([bid, i + 1, "heading" if heading else " ".join(keys), ob[i].group(0),
                         " || ".join(f"{k}: {pdefs.get(k, '?')}" for k in keys), pbefore,
                         m.group(0), mt[max(0, m.start() - 80):m.start()].split("\n")[-1],
                         ref.get(bid, {}).get("en_ai", ""), ref.get(bid, {}).get("en_track", ""),
                         "", "", "", "", ""])
    with open(H / f"inv-pi-{n}.tsv", "w", encoding="utf-8") as f:
        f.write("block\tidx\tpali_keys\tpali_old_bracket\tpali_defs\tpali_before\tmy_bracket\tmy_before\t"
                "en_ai_block_notes\ten_track_block_notes\tmy_lemma\tmy_other\tsame_in_my\treason\tmy_footnote\n")
        for r in rows:
            f.write("\t".join(str(x).replace("\t", " ") for x in r) + "\n")
    nd = len({k for r in rows for k in r[2].split() if k.startswith("d")})
    nf = len({k for r in rows for k in r[2].split() if k.startswith("f")})
    print(f"pi-{n}: Burmese notes {len(rows)}; durchens {nd} of {sum(1 for k in pdefs if k[0]=='d')}; "
          f"footnotes {nf} of {sum(1 for k in pdefs if k[0]=='f')}; heading notes {sum(r[2]=='heading' for r in rows)}; "
          f"blocks not matching {len(bad)}")
    for b in bad[:15]:
        print("   mismatch", b)


if __name__ == "__main__":
    main()
