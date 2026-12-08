"""Hindi / Marathi pi-3: the inline notes become durchens and the Pāli root's footnote (user 2026-12-08: "start pi-3";
prompt AI_translation/variants-to-durchens-prompt.md; models my-variants/move_variants_my.py, pi-3-vi-ai/variants).

State before: lobsangshakya's plain pi-3 (pi-3-std-terms/plain-out, put in place 2026-12-08). The AI_translation book
file has the 11 notes inline («[पाठभेद (…): …]», «[वर्तनी-भेद / लेखनभेद …]») and the term footnotes [^f1]…; no ↩️.
The track copy has no notes, its own 4 durchens (his पाठभेद split), the term footnotes and the ↩️.
Input: variants-<hi|mr>.tsv here: one row per Pāli durchen dK (lemma, other readings « ; » per ༼…༽ group, same yes/no)
and the Pāli footnote f1 (its text). Note i of the book is the Pāli's d<i>; note 3 also holds f1.
Writes
  AI_translation/<lang>/pi-3-<lang>-plain.md   every note: [^dK] with the Pāli's K right after the lemma (before a term
                                               footnote marker glued to it), the Pāli footnote in the one [^fN] series
                                               with the term footnotes, renumbered in reading order; definitions:
                                               footnotes, a blank line, durchens «lemma ༼editions༽ other»
  3-TRANSFORMATIONS/…/pi-3-<lang>-plain.md     the track copy as it is, its durchens replaced by the ones that read
                                               differently (same = no), renumbered 1…n; a footnote only with a kept
                                               durchen (f1 goes with d3: dropped), so the term footnotes keep their numbers
  …/pi-3-<lang>-plain-subtitle.md              rebuilt from the track copy (pi-2-subtitle-markers/make_subtitle_copy.py),
                                               frontmatter kept
The chapter files keep the inline notes (as English, Burmese, Vietnamese).
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/pi-3-hi-mr-variants/move_variants_himr.py hi|mr [--write] [--out DIR]
"""
import csv
import re
import sys
import tempfile
from pathlib import Path

H = Path(__file__).resolve().parent
R = H.parents[3]
sys.path.insert(0, str(H.parent / "pi-2-subtitle-markers"))
from make_subtitle_copy import body as subtitle_body  # noqa: E402

LG = sys.argv[1]
WRITE = "--write" in sys.argv
OUT = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else None
L, D = {"hi": ("hindi", "hi-Contemporary-Hindi-Abhidhamma"), "mr": ("marathi", "mr-Contemporary-Marathi-Abhidhamma")}[LG]
A = f"AI_translation/{L}/pi-3-{L}-plain.md"
T = f"3-TRANSFORMATIONS/Translations/{D}/pi-3-{L}-plain.md"
S = f"3-TRANSFORMATIONS/Translations/{D}/pi-3-{L}-plain-subtitle.md"
ROOT, ROOT_SUB = "1-SOURCES/Text/pi-3.md", "1-SOURCES/Text/pi-3-subtitle.md"
# edition names: sī./syā./ka. as the pi-1 and pi-2 track copies; pī., bahūsu, ? proposed 2026-12-08
ED = {"hi": {"sī.": "श्रीलंकाई संस्करण", "syā.": "थाई संस्करण", "ka.": "कंबोडियाई संस्करण", "kaṃ.": "कंबोडियाई संस्करण",
             "pī.": "पालि टेक्स्ट सोसाइटी संस्करण", "bahūsu": "अनेक संस्करण", "sabbattha": "सभी संस्करण",
             "?": "संपादक का सुझाव"},
      "mr": {"sī.": "श्रीलंकन आवृत्ती", "syā.": "थाई आवृत्ती", "ka.": "कंबोडियन आवृत्ती", "kaṃ.": "कंबोडियन आवृत्ती",
             "pī.": "पालि टेक्स्ट सोसायटी आवृत्ती", "bahūsu": "अनेक आवृत्त्या", "sabbattha": "सर्व आवृत्त्या",
             "?": "संपादकाची सूचना"}}[LG]
NOTE = re.compile(r" ?\[(?:पाठभेद|वर्तनी-भेद|लेखनभेद)[^\[\]\n]*\]")
ID = re.compile(r"\^([0-9A-Za-z][\w-]*)\s*$")
FM = re.compile(r"\[\^f(\d+)\]")
DM = re.compile(r"\[\^d(\d+)\]")
DEF = re.compile(r"^\[\^([df])(\d+)\]: (.*)$", re.M)
NODEF = lambda t: re.sub(r"(?m)^\[\^[df]\d+\]: .*\n?", "", t)   # definition lines out, with their line breaks

rd = lambda p: (R / p).read_bytes().decode("utf-8").replace("\r\n", "\n")
crlf = lambda p: b"\r\n" in (R / p).read_bytes()[:4096]


def split(t):
    m = re.match(r"---\n(.*?\n)---\n(.*)\Z", t, re.S)
    return m.group(1), m.group(2)


rows = {r["K"]: r for r in csv.DictReader(open(H / f"variants-{LG}.tsv", encoding="utf-8", newline=""),
                                          delimiter="\t", quoting=csv.QUOTE_NONE)}
pdef = {k + n: v for k, n, v in DEF.findall(rd(ROOT))}
dkeys = sorted((k for k in rows if k[0] == "d"), key=lambda k: int(k[1:]))
errs = []
for k in dkeys:
    r = rows[k]
    n = len(re.findall("༼", pdef[k]))
    if len(r["other"].split(" ; ")) != n:
        errs.append((k, "readings", n))
    if r["same"] not in ("yes", "no"):
        errs.append((k, "same"))
    if r["same"] == "yes" and any(x.strip() != r["lemma"] for x in r["other"].split(" ; ")):
        errs.append((k, "same = yes but a reading differs"))
    if re.search("[—–]", r["lemma"] + r["other"] + rows["f1"]["lemma"]):
        errs.append((k, "dash"))
if errs:
    raise SystemExit(f"TABLE: {errs}")
FTEXT = rows["f1"]["lemma"]          # the f1 row holds its footnote text in the lemma column


def readings(k):
    return re.findall(r"༼(.*?)༽ ([^༼]*)", pdef[k])


def ddef(k, label, copy):
    r = rows[k]
    eds = [" | ".join(ED[s.strip()] for s in g.split("|")) for g, _ in readings(k)]
    grp = [(e, v.strip()) for e, v in zip(eds, r["other"].split(" ; ")) if not (copy and v.strip() == r["lemma"])]
    return f"[^d{label}]: {r['lemma']} " + " ".join(f"༼{e}༽ {v}" for e, v in grp)


def lemma_rx(lem):
    """the lemma's words, a ↩️ or a term footnote marker allowed after each word"""
    words = lem.split(" ")
    gap = r"(?:\[\^f\d+\])*(?: ↩️)? "
    return re.compile(gap.join(re.escape(w) for w in words) + r"(?:\[\^f\d+\])*")


def strip(s):
    return re.sub(r" ↩️|↩️", "", FM.sub("", DM.sub("", s)))


# ------------------------------------------------------------------ AI_translation
book = rd(A)
fm, body = split(book)
if DM.search(body):
    raise SystemExit(f"{A} already has durchens")
defs_old = {n: v for k, n, v in DEF.findall(body) if k == "f"}
body = NODEF(body).rstrip("\n") + "\n"
notes = list(NOTE.finditer(body))
assert len(notes) == len(dkeys) == 11, len(notes)
where = {}                                    # dK -> (block, occurrence of the lemma in the block's text before it)
out, pos = [], 0
for i, m in enumerate(notes):
    k = f"d{i + 1}"
    before = body[pos:m.start()]
    lem = rows[k]["lemma"]
    hits = list(lemma_rx(lem).finditer(before))
    assert hits and hits[-1].end() == len(before), (k, lem, before[-80:])
    h = hits[-1]
    core = re.sub(r"(?:\[\^f\d+\])+$", "", h.group(0))
    j = h.start() + len(core)
    mark = f"[^d{int(k[1:])}]" + ("[^fP1]" if k == "d3" else "")
    out.append(before[:j] + mark + before[j:])
    pos = m.end()
    seg_start = body.rfind("\n\n", 0, m.start()) + 2
    blk = ID.search(body[m.end():body.find("\n", m.end())] if ID.search(body[m.end():body.find("\n", m.end())])
                    else body[m.end():body.find("\n\n", m.end())].split("\n")[-1]).group(1)
    occ = len(list(lemma_rx(lem).finditer(strip(body[seg_start:m.start()]))))
    where[k] = (blk, occ)
    assert blk == rows[k]["block"], (k, blk, rows[k]["block"])
out.append(body[pos:])
ai = "".join(out)
# one footnote series in reading order: term footnotes and the Pāli's f1 (placeholder fP1)
order = re.findall(r"\[\^f(P?\d+)\]", ai)
assert len(order) == len(set(order)) == len(defs_old) + 1
newnum = {o: i + 1 for i, o in enumerate(order)}
ai = re.sub(r"\[\^f(P?\d+)\]", lambda m: f"[^f{newnum[m.group(1)]}]", ai)
ftext = {newnum[o]: (FTEXT if o == "P1" else defs_old[o]) for o in order}
aifile = (f"---\n{fm}---\n" + ai.rstrip("\n") + "\n\n" + "\n".join(f"[^f{n}]: {ftext[n]}" for n in sorted(ftext))
          + "\n\n" + "\n".join(ddef(k, int(k[1:]), False) for k in dkeys) + "\n")

# ------------------------------------------------------------------ track copy
track = rd(T)
tfm, tbody = split(track)
tdefs_f = [(n, v) for k, n, v in DEF.findall(tbody) if k == "f"]
tb = DM.sub("", NODEF(tbody)).rstrip("\n") + "\n"
keep = [k for k in dkeys if rows[k]["same"] == "no"]
newd = {k: i + 1 for i, k in enumerate(keep)}   # notes are in reading order already
segs_t = []                                      # (block id, start, end) of each block in tb
start = 0
for m in re.finditer(r"(?m)^.*\^([0-9A-Za-z][\w-]*)\s*$", tb):
    s = tb.rfind("\n\n", 0, m.start()) + 2 if tb.rfind("\n\n", 0, m.start()) >= start else start
    segs_t.append((m.group(1), max(s, start), m.end()))
    start = m.end()
span = {b: (s, e) for b, s, e in segs_t}
inserts = []
for k in keep:
    blk, occ = where[k]
    s, e = span[blk]
    hits = list(lemma_rx(rows[k]["lemma"]).finditer(tb, s, e))
    assert len(hits) >= occ, (k, blk, occ, len(hits))
    h = hits[occ - 1]
    core = re.sub(r"(?:\[\^f\d+\])+$", "", h.group(0))
    assert "↩️" not in core, (k, "a ↩️ inside the lemma")
    inserts.append((h.start() + len(core), f"[^d{newd[k]}]"))
for j, mk in sorted(inserts, reverse=True):
    tb = tb[:j] + mk + tb[j:]
trackfile = (f"---\n{tfm}---\n" + tb.rstrip("\n") + "\n\n" + "\n".join(f"[^f{n}]: {v}" for n, v in tdefs_f)
             + "\n\n" + "\n".join(ddef(k, newd[k], True) for k in keep) + "\n")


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
ot, nt = segs(split(track)[1]), segs(split(trackfile)[1])
print(f"{L} pi-3: notes {len(notes)} | AI_translation durchens {len(dkeys)}, footnotes {len(ftext)} "
      f"(term {len(defs_old)} + the Pāli's f1 as [^f{newnum['P1']}]) | track keeps durchens {len(keep)} "
      f"{[k for k in keep]}, footnotes {len(tdefs_f)}")
a_ok = [b for b in nb if norm(DM.sub("", FM.sub("", nb[b]))) != norm(FM.sub("", NOTE.sub("", ob[b])))]
print(f"  AI_translation: segments {len(nb)} (before {len(ob)}) | notes left {sum(bool(NOTE.search(v)) for v in nb.values())}"
      f" | text as before without notes/markers: differs in {a_ok}")
t_ok = [b for b in nt if norm(DM.sub("", nt[b])) != norm(DM.sub("", ot[b]))]
print(f"  track: segments {len(nt)} (before {len(ot)}) | text as before without durchen markers: differs in {t_ok} | "
      f"lines and ↩️ per segment as before: {all(nt[b].count(chr(10)) == ot[b].count(chr(10)) and nt[b].count('↩️') == ot[b].count('↩️') for b in nt)}")
for name, t in (("AI_translation", aifile), ("track", trackfile)):
    b = split(t)[1]
    txt = DEF.sub("", b)
    for kind, rx in (("d", DM), ("f", FM)):
        used = [int(x) for x in rx.findall(txt)]
        dd = [int(n) for k, n, _ in DEF.findall(b) if k == kind]
        print(f"  {name} [^{kind}]: markers {len(used)} definitions {len(dd)} once each, in order: "
              f"{used == sorted(used) == dd and len(set(used)) == len(used)}")
    print(f"  {name}: footnote definitions, a blank line, durchen definitions: "
          f"{bool(re.search(r'(?m)^\[\^f\d+\]: .*\n\n\[\^d1\]: ', b))} | headings with a marker "
          f"{[l[:40] for l in b.split(chr(10)) if l.startswith('#') and '[^' in l]}")
for b in sorted({where[k][0] for k in dkeys}, key=lambda x: int(x.split("-")[1])):
    seg = nt.get(b, "")
    if DM.search(seg) or b in [where[k][0] for k in keep]:
        print("  track", b, "|", re.sub(r"\s+", " ", seg)[:0] + " … ".join(
            seg[max(0, m.start() - 50):m.end() + 15].replace("\n", " ") for m in DM.finditer(seg)))


# ------------------------------------------------------------------ write; subtitle copy
def put(path, text, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes((text.replace("\n", "\r\n") if crlf(path) else text).encode("utf-8"))


with tempfile.TemporaryDirectory() as tmp:
    base = R if WRITE else (OUT or Path(tmp))
    dst = (lambda f: R / f) if WRITE else (lambda f: base / f"{LG}-{f.split('/')[0]}-{Path(f).name}")
    put(A, aifile, dst(A))
    put(T, trackfile, dst(T))
    sfm, sold = split(rd(S))
    lf = Path(tmp) / "track-lf.md"
    lf.write_bytes(trackfile.encode("utf-8"))
    sub = f"---\n{sfm}---\n\n" + subtitle_body(lf, ROOT_SUB)
    so, sn = segs(sold), segs(split(sub)[1])
    diff = [b for b in sn if norm(DM.sub("", sn[b])) != norm(DM.sub("", so.get(b, "")))]
    print(f"  subtitle copy: blocks {len(sn)} (before {len(so)}) same ids {list(sn) == list(so)} | text as before "
          f"without durchen markers: differs in {diff[:5]} | durchens {len(re.findall(r'(?m)^\[\^d\d+\]: ', sub))} "
          f"footnotes {len(re.findall(r'(?m)^\[\^f\d+\]: ', sub))}")
    put(S, sub, dst(S))
    print("written" if WRITE else f"dry run{': ' + str(base) if OUT else ''}")
print("  AI_translation footnote", f"[^f{newnum['P1']}]: {FTEXT}")
for k in dkeys:
    print("  ", ddef(k, int(k[1:]), False))
print("  track:")
for k in keep:
    print("  ", ddef(k, newd[k], True))
