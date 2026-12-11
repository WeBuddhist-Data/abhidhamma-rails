"""pi-1 copy (2026-12-11): writes ONLY the AI_translation book file; the pi-1 track copies were built and uploaded
2026-12-02 with their 8 durchens and stay as they are (the track part below runs as a check only).
Hindi / Marathi pi-N (pi-6; copied from pi-5-hi-mr-variants; pi-5 copied from pi-4-hi-mr-variants, with the ↩️ handling of the leftover track notes and no subtitle copy): the inline notes become durchens and the Pāli root's footnotes (user 2026-12-08:
"start pi-4"; prompt AI_translation/variants-to-durchens-prompt.md; model pi-3-hi-mr-variants/move_variants_himr.py).

State before: lobsangshakya's plain pi-N put in place from the inbox. The AI_translation book file has every note
inline (one bracket per Pāli note) and the term footnotes [^f1]…; the track copy has no notes, his own durchens, the term
footnotes and the ↩️.
Input: inv-pi-N-<hi|mr>.tsv here (inventory.py, then fill.py): one row per note in reading order, its Pāli keys, lemma,
other readings (« ; » per ༼…༽ group), same (yes/no), footnote text.
Writes
  AI_translation/<lang>/pi-N-<lang>-plain.md   every note: [^dK] with the Pāli's K right after the lemma (before a term
                                               footnote marker glued to it), the Pāli's footnotes in the one [^fN]
                                               series with the term footnotes, renumbered in reading order; a note with
                                               only a footnote: the marker where the note stood. Definitions: footnotes,
                                               a blank line, durchens «lemma ༼editions༽ other» in the Pāli's order
  3-TRANSFORMATIONS/…/pi-N-<lang>-plain.md     the track copy as it is, its durchens replaced by the ones that read
                                               differently (same = no), renumbered; a Pāli footnote with a kept durchen,
                                               or standing alone unless same = yes; footnotes renumbered in reading order
  …/pi-N-<lang>-plain-subtitle.md              rebuilt from the track copy (pi-2-subtitle-markers/make_subtitle_copy.py),
                                               frontmatter kept
The chapter files keep the inline notes.
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/pi-4-hi-mr-variants/move_variants_himr.py N hi|mr [--write] [--out DIR]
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
assert len(dkeys) == sum(k[0] == "d" for k in pdef) and len(fkeys) == sum(k[0] == "f" for k in pdef), "not every Pāli note"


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
if DM.search(body):
    raise SystemExit(f"{A} already has durchens")
defs_old = {n: v for k, n, v in DEF.findall(body) if k == "f"}
body = NODEF(body).rstrip("\n") + "\n"
notes = list(NOTE.finditer(body))
assert len(notes) == len(rows), (len(notes), len(rows))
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
        hits = list(words_rx(anc).finditer(before))
        assert hits and hits[-1].end() == len(before.rstrip(" ")), (keys, anc, before[-80:])
        h = hits[-1]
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
          + "\n\n" + "\n".join(ddef(k, int(k[1:]), False) for k in dkeys) + "\n")

# ------------------------------------------------------------------ track copy
track = rd(T)
tfm, tbody = split(track)
tdefs_f = {n: v for k, n, v in DEF.findall(tbody) if k == "f"}
tb = DM.sub("", NODEF(tbody)).rstrip("\n") + "\n"
# lobsangshakya's track copy kept the notes without a पाठभेद / spelling label inline (pi-4: ^4-176 d71, ^4-182 f30)
left_in_track = [(m.group(0).strip()[:50], tb[:m.start()].count("\n")) for m in NOTE.finditer(tb)]
# pi-5: the ↩️ were carried over as they were (no subtitle work yet). A ↩️ inside such a note is kept only where the
# block would otherwise have fewer cuts than the Pāli's, right after the note (after punctuation glued to it); a ↩️
# left just before punctuation by the note's removal goes after that punctuation (never a piece of only «.»).
GLUED = r"[।.,;:?!…”’»)]*"
pcut = {}
_pt, _buf = split(rd(ROOT))[1], []
for line in _pt.split("\n"):
    if not line.strip() or line.startswith("![[") or DEF.match(line):
        continue
    _buf.append(line)
    _m = ID.search(line)
    if _m:
        pcut[_m.group(1)] = "\n".join(_buf).count("↩️")
        _buf = []
tb = NOTE.sub(lambda m: f"\x00{m.group(0).count('↩️')}\x00", tb)
moved_cuts, out_t, start = [], [], 0
for m in re.finditer(r"(?m)^.*\^([0-9A-Za-z][\w-]*)\s*$", tb):
    seg = tb[start:m.end()]
    if "\x00" in seg:
        need = pcut[m.group(1)] - seg.count("↩️")
        def put_cuts(mm):
            global need
            k = min(need, int(mm.group(1)))
            need -= k
            if k:
                moved_cuts.append(m.group(1))
            return f"\x01{k}\x01"
        seg = re.sub(r"\x00(\d+)\x00", put_cuts, seg)
        seg = re.sub(r"\x01(\d+)\x01(" + GLUED + ")", lambda mm: mm.group(2) + " ↩️" * int(mm.group(1)), seg)
        seg = re.sub(r" ↩️([।.,;:?!”’»)]+)", r"\1 ↩️", seg)
        assert seg.count("↩️") == pcut[m.group(1)], (m.group(1), seg.count("↩️"), pcut[m.group(1)])
    out_t.append(seg)
    start = m.end()
out_t.append(tb[start:])
tb = "".join(out_t)
assert "\x00" not in tb and "\x01" not in tb
keepd = [k for k in dkeys if rowof[k]["same"] == "no"]
keepf = [k for k in fkeys if (any(x in keepd for x in rowof[k]["pali_keys"].split()))
         or (not any(x[0] == "d" for x in rowof[k]["pali_keys"].split()) and rowof[k]["same"] != "yes")]
spans, start = {}, 0
for m in re.finditer(r"(?m)^.*\^([0-9A-Za-z][\w-]*)\s*$", tb):
    s = tb.rfind("\n\n", start, m.start())
    spans[m.group(1)] = (s + 2 if s >= 0 else start, m.end())
    start = m.end()
inserts = {}
for k in sorted(keepd + keepf, key=lambda k: (rows.index(rowof[k]), k[0] != "d")):
    blk, anc, occ, is_lemma = where[k]
    s, e = spans[blk]
    hits = list(words_rx(anc).finditer(tb, s, e))
    assert len(hits) >= occ, (k, blk, anc, occ, len(hits))
    h = hits[occ - 1]
    core = re.sub(r"(?:\[\^f\d+\])+$", "", h.group(0)) if is_lemma else h.group(0)
    if is_lemma:
        assert "↩️" not in core, (k, "a ↩️ inside the lemma")
    j = h.start() + len(core)
    inserts.setdefault(j, []).append(k)
for j in sorted(inserts, reverse=True):
    tb = tb[:j] + "".join(f"[^d{k[1:]}]" if k[0] == "d" else f"[^fP{k[1:]}]" for k in inserts[j]) + tb[j:]
dorder = DM.findall(tb)
newd = {"d" + x: i + 1 for i, x in enumerate(dorder)}
tb = DM.sub(lambda m: f"[^d{newd['d' + m.group(1)]}]", tb)
forder = FM.findall(tb)
assert len(forder) == len(set(forder))
newf = {o: i + 1 for i, o in enumerate(forder)}
tb = FM.sub(lambda m: f"[^f{newf[m.group(1)]}]", tb)
tftext = {newf[o]: (rowof["f" + o[1:]]["footnote"] if o.startswith("P") else tdefs_f[o]) for o in forder}
trackfile = (f"---\n{tfm}---\n" + tb.rstrip("\n") + "\n\n" + "\n".join(f"[^f{n}]: {tftext[n]}" for n in sorted(tftext))
             + "\n\n" + "\n".join(ddef(k, newd[k], True) for k in sorted(newd, key=newd.get)) + "\n")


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
print(f"{L} pi-{N}: notes {len(rows)} | AI_translation durchens {len(dkeys)}, footnotes {len(ftext)} (term {len(defs_old)} + "
      f"the Pāli's {len(fkeys)}) | track keeps durchens {len(keepd)} {keepd}, the Pāli's footnotes {keepf}, footnotes {len(tftext)}")
a_bad = [b for b in nb if norm(DM.sub("", FM.sub("", nb[b]))) != norm(FM.sub("", NOTE.sub("", ob[b])))]
print(f"  AI_translation: segments {len(nb)} (before {len(ob)}) | notes left {sum(bool(NOTE.search(v)) for v in nb.values())}"
      f" | text as before without notes/markers: differs in {a_bad[:5]}")
for b in a_bad[:2]:
    print("     new:", norm(DM.sub("", FM.sub("", nb[b])))[:220], "\n     old:", norm(FM.sub("", NOTE.sub("", ob[b])))[:220])
nocut = lambda s: re.sub(r" ?↩️", "", s)
t_bad = [b for b in nt if norm(nocut(DM.sub("", FM.sub("", nt[b])))) != norm(nocut(DM.sub("", FM.sub("", NOTE.sub("", ot[b])))))]
print(f"  track: notes that were still inline, taken out: {len(left_in_track)} | blocks where a ↩️ inside one was kept: {moved_cuts}")
print(f"  track: segments {len(nt)} (before {len(ot)}) | notes left {sum(bool(NOTE.search(v)) for v in nt.values())} | "
      f"text as before without notes/markers: differs in {t_bad[:5]} | "
      f"lines per segment as before: {all(nt[b].count(chr(10)) == ot[b].count(chr(10)) for b in nt)} | ↩️ per segment = the Pāli's: "
      f"{all(nt[b].count('↩️') == pcut[b] for b in nt)} | a ↩️ before lone punctuation: {[b for b in nt if re.search(r'↩️ ?[।.,;:?!]', nt[b])][:5]}")
for name, t in (("AI_translation", aifile), ("track", trackfile)):
    b = split(t)[1]
    txt = NODEF(b)
    for kind, rx in (("d", DM), ("f", FM)):
        used = [int(x) for x in rx.findall(txt)]
        dd = [int(n) for k, n, _ in DEF.findall(b) if k == kind]
        inorder = used == sorted(used) if (name == "track" or kind == "f") else True
        print(f"  {name} [^{kind}]: markers {len(used)} definitions {len(dd)} once each{', in order' if inorder else ''}: "
              f"{inorder and sorted(used) == dd and len(set(used)) == len(used)}"
              + ("" if name == "track" or kind == "f" else f" (Pāli numbers; not ascending at {[(a, b2) for a, b2 in zip(used, used[1:]) if b2 < a]})"))
    print(f"  {name}: footnote definitions, a blank line, durchen definitions: "
          f"{bool(re.search(r'(?m)^\[\^f\d+\]: .*\n\n\[\^d1\]: ', b))} | headings with a marker "
          f"{[l[:40] for l in b.split(chr(10)) if l.startswith('#') and '[^' in l]}")
for k in keepd + keepf:
    seg = nt[where[k][0]]
    print(f"  track {k} ^{where[k][0]}:", " … ".join(seg[max(0, m.start() - 45):m.end() + 12].replace("\n", " ")
                                                for m in re.finditer(r"\[\^[df]\d+\]", seg) if True)[:300])


# ------------------------------------------------------------------ write; subtitle copy
def put(path, text, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes((text.replace("\n", "\r\n") if crlf(path) else text).encode("utf-8"))


with tempfile.TemporaryDirectory() as tmp:
    base = R if WRITE else (OUT or Path(tmp))
    dst = (lambda f: R / f) if WRITE else (lambda f: base / f"{LG}-{f.split('/')[0]}-{Path(f).name}")
    put(A, aifile, dst(A))
    if True:   # pi-1: track and subtitle copies are not written
        cur_t = rd(T)
        print("  track copy NOT written; the rebuilt one would equal it:", trackfile == cur_t,
              "| its durchen definitions equal:", sorted(DEF.findall(trackfile)) == sorted(DEF.findall(cur_t)))
    elif not (R / S).exists():
        print(f"  no subtitle copy (pi-{N} has none)")
    else:
        sfm, sold = split(rd(S))
        lf = Path(tmp) / "track-lf.md"
        lf.write_bytes(trackfile.encode("utf-8"))
        sub = f"---\n{sfm}---\n\n" + subtitle_body(lf, ROOT_SUB)
        so, sn = segs(sold), segs(split(sub)[1])
        diff = [b for b in sn if norm(DM.sub("", FM.sub("", sn[b]))) != norm(DM.sub("", FM.sub("", so.get(b, ""))))]
        print(f"  subtitle copy: blocks {len(sn)} (before {len(so)}) same ids {list(sn) == list(so)} | text as before "
              f"without markers: differs in {diff[:5]} | durchens {len(re.findall(r'(?m)^\[\^d\d+\]: ', sub))} "
              f"footnotes {len(re.findall(r'(?m)^\[\^f\d+\]: ', sub))}")
        put(S, sub, dst(S))   # never reached for pi-1
    print("written" if WRITE else f"dry run{': ' + str(base) if OUT else ''}")
print("  track definitions:")
for k in sorted(newd, key=newd.get):
    print("   ", ddef(k, newd[k], True))
for o in forder:
    if o.startswith("P"):
        print(f"    [^f{newf[o]}]: {tftext[newf[o]]}")
