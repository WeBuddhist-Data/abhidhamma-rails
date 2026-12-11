"""pi-2 Hindi / Marathi, AI_translation ONLY (2026-12-11, user: "Yes, do pi-2"; made from pi-7-hi-mr-variants/
move_variants_himr.py, its track and subtitle parts left out: the pi-2 track copies were built and uploaded with their
8 durchens and stay as they are).
The AI_translation file already had the Pāli's d93 as its [^d1] and the Pāli's f7 and f19 among its footnotes
(inline-notes-fix, 73d911d2 / 9126f925): d1 becomes d93 with its definition kept; f7, f19 stay as they are.
A lemma may stand a few words before its note (Marathi word order): the marker goes right after the lemma's last
occurrence in that block before the note.
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/pi-2-hi-mr-variants/move_ai_only.py 2 hi|mr [--write] [--out DIR]
"""
import csv
import re
import sys
import tempfile
from pathlib import Path

H = Path(__file__).resolve().parent
R = H.parents[3]
sys.path.insert(0, str(H.parent / "pi-2-subtitle-markers"))

N, LG = int(sys.argv[1]), sys.argv[2]
WRITE = "--write" in sys.argv
OUT = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else None
L, D = {"hi": ("hindi", "hi-Contemporary-Hindi-Abhidhamma"), "mr": ("marathi", "mr-Contemporary-Marathi-Abhidhamma")}[LG]
A = f"AI_translation/{L}/pi-{N}-{L}-plain.md"
T = f"3-TRANSFORMATIONS/Translations/{D}/pi-{N}-{L}-plain.md"
S = f"3-TRANSFORMATIONS/Translations/{D}/pi-{N}-{L}-plain-subtitle.md"
ROOT, ROOT_SUB = f"1-SOURCES/Text/pi-{N}.md", f"1-SOURCES/Text/pi-{N}-subtitle.md"
# edition names approved 2026-12-08 (AI_translation/variants-to-durchens-prompt.md)
ED = {"hi": {"sī.": "श्रीलंकाई संस्करण", "syā.": "थाई संस्करण", "ka.": "कंबोडियाई संस्करण", "kaṃ.": "कंबोडियाई संस्करण",
             "pī.": "पालि टेक्स्ट सोसाइटी संस्करण", "bahūsu": "अनेक संस्करण", "sabbattha": "सभी संस्करण",
             "?": "संपादक का सुझाव"},
      "mr": {"sī.": "श्रीलंकन आवृत्ती", "syā.": "थाई आवृत्ती", "ka.": "कंबोडियन आवृत्ती", "kaṃ.": "कंबोडियन आवृत्ती",
             "pī.": "पालि टेक्स्ट सोसायटी आवृत्ती", "bahūsu": "अनेक आवृत्त्या", "sabbattha": "सर्व आवृत्त्या",
             "?": "संपादकाची सूचना"}}[LG]
ED.update({k.rstrip("."): v for k, v in list(ED.items()) if k.endswith(".")})   # the Pāli writes «sī» once without its stop (pi-6 d11)
NOTE = re.compile(r" ?(?<!\[)\[(?!\[|\^|op:)[^\[\]\n]*\](?!\])")   # not the [[…]] of a transclusion
ID = re.compile(r"\^([0-9A-Za-z][\w-]*)\s*$")
FM = re.compile(r"\[\^f(P?\d+)\]")
DM = re.compile(r"\[\^d(\d+)\]")
DEF = re.compile(r"^\[\^([df])(\d+)\]: (.*)$", re.M)
NODEF = lambda t: re.sub(r"(?m)^\[\^[df]\d+\]: .*\n?", "", t)

rd = lambda p: (R / p).read_bytes().decode("utf-8").replace("\r\n", "\n")
crlf = lambda p: b"\r\n" in (R / p).read_bytes()[:4096]


def split(t):
    m = re.match(r"---\n(.*?\n)---\n(.*)\Z", t, re.S)
    return m.group(1), m.group(2)


rows = list(csv.DictReader(open(H / f"inv-pi-{N}-{LG}.tsv", encoding="utf-8", newline=""), delimiter="\t",
                           quoting=csv.QUOTE_NONE))
pdef = {k + n: v for k, n, v in DEF.findall(rd(ROOT))}
rowof = {k: r for r in rows for k in r["pali_keys"].split()}
dkeys = sorted((k for k in rowof if k[0] == "d"), key=lambda k: int(k[1:]))
fkeys = sorted((k for k in rowof if k[0] == "f"), key=lambda k: int(k[1:]))
PRE_D, PRE_F = {"1": "93"}, {"f7", "f19"}     # already converted in the AI_translation file
assert set(dkeys) | {"d93"} == {k for k in pdef if k[0] == "d"} and set(fkeys) | PRE_F == {k for k in pdef if k[0] == "f"}, "not every Pāli note"


def readings(k):
    return re.findall(r"༼(.*?)༽ ([^༼]*)", pdef[k])


def ddef(k, label, copy):
    r = rowof[k]
    eds = [" | ".join(ED[s.strip()] for s in g.split("|")) for g, _ in readings(k)]
    grp = [(e, v.strip()) for e, v in zip(eds, r["other"].split(" ; ")) if not (copy and v.strip() == r["lemma"])]
    assert grp, (k, "every reading the same")
    return f"[^d{label}]: {r['lemma']} " + " ".join(f"༼{e}༽ {v}" for e, v in grp)


def words_rx(text):
    """the words, a ↩️ or a term footnote marker allowed after each word"""
    gap = r"(?:\[\^f\d+\])*(?: ↩️)? "
    # a term footnote marker may also stand before a hyphen inside a word («वीर्य[^f30]-इन्द्रिय», pi-6)
    return re.compile(gap.join(re.escape(w).replace(r"\-", r"(?:\[\^f\d+\])*\-") for w in text.split(" ")) + r"(?:\[\^f\d+\])*")


def strip(s):
    return re.sub(r" ↩️|↩️", "", FM.sub("", DM.sub("", s)))


def anchor(row, before):
    """the words the marker follows: the lemma, or for a footnote-only note the last three words before it"""
    if row["lemma"]:
        return row["lemma"]
    return " ".join(strip(NOTE.sub("", before)).rstrip().split(" ")[-3:])


# ------------------------------------------------------------------ AI_translation
book = rd(A)
fm, body = split(book)
pre_ddef = {PRE_D[n]: v for k, n, v in DEF.findall(body) if k == "d"}
assert set(DM.findall(NODEF(body))) == set(PRE_D) and set(pre_ddef) == set(PRE_D.values()), "unexpected durchens"
defs_old = {n: v for k, n, v in DEF.findall(body) if k == "f"}
body = DM.sub(lambda m: f"[^d{PRE_D[m.group(1)]}]", NODEF(body)).rstrip("\n") + "\n"
notes = list(NOTE.finditer(body))
assert len(notes) == len(rows), (len(notes), len(rows))
moved = []
where = {}                       # Pāli key -> (block, words the marker follows, their occurrence in the block)
out, pos = [], 0
for m, r in zip(notes, rows):
    keys = r["pali_keys"].split()
    before = body[pos:m.start()]
    seg_start = body.rfind("\n\n", 0, m.start()) + 2
    bl = body[m.end():].split("\n\n", 1)[0].split("\n")
    blk = next(ID.search(x).group(1) for x in bl if ID.search(x))
    assert blk == r["block"], (keys, blk, r["block"])
    anc = anchor(r, body[seg_start:m.start()])
    if r["lemma"]:
        lo = max(0, seg_start - pos)                       # only this block
        hits = [h for h in words_rx(anc).finditer(before) if h.start() >= lo]
        assert hits, (keys, anc, before[-80:])
        h = hits[-1]
        if h.end() != len(before.rstrip(" ")):
            moved.append((r["pali_keys"], blk, anc, before[h.end():].strip()[:40]))
        j = h.start() + len(re.sub(r"(?:\[\^f\d+\])+$", "", h.group(0)))
    else:                        # a footnote only: the marker where the note stood (also right after another note)
        j = len(before.rstrip(" "))
    marks = "".join(f"[^d{k[1:]}]" if k[0] == "d" else f"[^fP{k[1:]}]" for k in keys)
    out.append(before[:j] + marks + before[j:].rstrip(" "))
    pos = m.end()
    occ = len(list(words_rx(anc).finditer(strip(NOTE.sub("", body[seg_start:m.start()])))))
    for k in keys:
        where[k] = (blk, anc, occ, bool(r["lemma"]))
out.append(body[pos:])
ai = "".join(out)
order = FM.findall(ai)
assert len(order) == len(set(order)) == len(defs_old) + len(fkeys), (len(order), len(defs_old), len(fkeys))
newnum = {o: i + 1 for i, o in enumerate(order)}
ai = FM.sub(lambda m: f"[^f{newnum[m.group(1)]}]", ai)
ftext = {newnum[o]: (rowof["f" + o[1:]]["footnote"] if o.startswith("P") else defs_old[o]) for o in order}
aifile = (f"---\n{fm}---\n" + ai.rstrip("\n") + "\n\n" + "\n".join(f"[^f{n}]: {ftext[n]}" for n in sorted(ftext))
          + "\n\n" + "\n".join(sorted([ddef(k, int(k[1:]), False) for k in dkeys] + [f"[^d{k}]: {v}" for k, v in pre_ddef.items()],
                                     key=lambda x: int(re.match(r"\[\^d(\d+)\]", x).group(1)))) + "\n")

# ------------------------------------------------------------------ checks
def segs(b):
    o, buf = {}, []
    for line in b.split("\n"):
        if not line.strip() or line.startswith("![[") or DEF.match(line):
            continue
        buf.append(line)
        m = ID.search(line)
        if m:
            o[m.group(1)] = "\n".join(buf)
            buf = []
    return o


def norm(s):
    return "\n".join(re.sub(r"\s+", " ", x).strip() for x in s.split("\n"))


ob, nb = segs(split(book)[1]), segs(split(aifile)[1])
print(f"{L} pi-{N}: notes {len(rows)} | AI_translation durchens {len(dkeys)} + {len(pre_ddef)} already there, footnotes {len(ftext)} (before {len(defs_old)} + the Pāli's {len(fkeys)})")
print(f"  markers set a few words before their note: {moved}")
a_bad = [b for b in nb if norm(DM.sub("", FM.sub("", nb[b]))) != norm(DM.sub("", FM.sub("", NOTE.sub("", ob[b]))))]
print(f"  AI_translation: segments {len(nb)} (before {len(ob)}) | notes left {sum(bool(NOTE.search(v)) for v in nb.values())}"
      f" | text as before without notes/markers: differs in {a_bad[:5]}")
for b in a_bad[:2]:
    print("     new:", norm(DM.sub("", FM.sub("", nb[b])))[:220], "\n     old:", norm(DM.sub("", FM.sub("", NOTE.sub("", ob[b]))))[:220])
for name, t in (("AI_translation", aifile),):
    b = split(t)[1]
    txt = NODEF(b)
    for kind, rx in (("d", DM), ("f", FM)):
        used = [int(x) for x in rx.findall(txt)]
        dd = [int(n) for k, n, _ in DEF.findall(b) if k == kind]
        print(f"  {name} [^{kind}]: markers {len(used)} definitions {len(dd)} once each: {sorted(used) == dd and len(set(used)) == len(used)}"
              + (f" in order: {used == sorted(used)}" if kind == "f" else f" (Pāli numbers; not ascending at {[(a, b2) for a, b2 in zip(used, used[1:]) if b2 < a]})"))
    print(f"  {name}: footnote definitions, a blank line, durchen definitions: "
          f"{bool(re.search(r'(?m)^\[\^f\d+\]: .*\n\n\[\^d1\]: ', b))} | headings with a marker "
          f"{[l[:40] for l in b.split(chr(10)) if l.startswith('#') and '[^' in l]}")


def put(path, text, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes((text.replace("\n", "\r\n") if crlf(path) else text).encode("utf-8"))


dst = R / A if WRITE else (OUT or H / "dry") / f"{LG}-AI_translation-{Path(A).name}"
put(A, aifile, dst)
print("written" if WRITE else f"dry run: {dst}")
