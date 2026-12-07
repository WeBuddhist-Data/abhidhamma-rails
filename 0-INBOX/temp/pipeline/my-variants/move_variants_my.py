"""Burmese pi-N: the inline notes become durchens and footnotes, following the Pāli root.
(user 2026-12-07; prompt AI_translation/variants-to-durchens-prompt.md; models pi-4-ru-variants/move_variants_ru.py,
pali-footnotes/en_footnotes.py)

Input: inv-pi-N.tsv here (inventory.py, then filled: my_lemma, my_other, same_in_my, reason, my_footnote).
Every Burmese note is one Pāli bracket; the Pāli root now has, at its place, [^dK] and/or [^fN] (or nothing: heading).
Writes
  AI_translation/burmese/pi-N-burmese-plain.md   every note: [^dK] / [^fN] with the Pāli root's numbers; definitions at
                                                 the end, footnotes, a blank line, durchens «lemma ༼editions༽ other»
  3-TRANSFORMATIONS/…/pi-N-burmese-plain.md      the track copy (transclusions, frontmatter, ↩️ kept): the durchens whose
                                                 other reading reads differently in Burmese (same_in_my = no), their tail
                                                 footnotes with them, every other footnote; renumbered in reading order
  3-TRANSFORMATIONS/…/pi-N-burmese-plain-subtitle.md   rebuilt from the track copy if it exists (frontmatter kept)
The chapter files keep the inline notes. Refuses a file that already has [^d / [^f.
A ↩️ inside a note goes right after the note. A note at a line start (pi-5 speaker labels): the marker goes after the
line's first word, as in the Pāli.
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/my-variants/move_variants_my.py N [--write] [--out DIR]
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

N = int(sys.argv[1])
WRITE = "--write" in sys.argv
OUT = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else None
D = "3-TRANSFORMATIONS/Translations/my-Contemporary-Burmese-Abhidhamma/"
A, T, S = f"AI_translation/burmese/pi-{N}-burmese-plain.md", D + f"pi-{N}-burmese-plain.md", D + f"pi-{N}-burmese-plain-subtitle.md"
ROOT, ROOT_SUB = f"1-SOURCES/Text/pi-{N}.md", f"1-SOURCES/Text/pi-{N}-subtitle.md"
M = " ↩️"
ED = {"sī.": "သီရိလင်္ကာမူ", "syā.": "ထိုင်းမူ", "ka.": "ကမ္ဘောဒီးယားမူ", "kaṃ.": "ကမ္ဘောဒီးယားမူ",
      "pī.": "ပါဠိစာပေအသင်းမူ", "bahūsu": "မူအများ", "sabbattha": "မူအားလုံး", "?": "တည်းဖြတ်သူ၏ အကြံပြုချက်"}
NOTE = re.compile(r"\[(?!\[|\^)[^\[\]\n]*\]" + (r"|\{[^{}\n]*\}" if N == 7 else ""))
ID = re.compile(r"\^([0-9A-Za-z][\w-]*)\s*$")
GLUED = re.compile(r"[။၊.,;:?!…”’)»]*")
MARKS = re.compile(r"\[\^([df])(\d+)\]")

rd = lambda p: (R / p).read_bytes().decode("utf-8").replace("\r\n", "\n")
crlf = lambda p: b"\r\n" in (R / p).read_bytes()[:4096]


def split(t):
    m = re.match(r"---\n(.*?\n)---\n(.*)\Z", t, re.S)
    return m.group(1), m.group(2)


# ------------------------------------------------------------------ inputs
rows = list(csv.DictReader(open(H / f"inv-pi-{N}.tsv", encoding="utf-8", newline=""), delimiter="\t",
                           quoting=csv.QUOTE_NONE))
byblock = {}
for r in rows:
    byblock.setdefault(r["block"], []).append(r)
pali = rd(ROOT)
pdef = {m.group(1): m.group(2) for m in re.finditer(r"(?m)^\[\^([df]\d+)\]: (.*)$", pali)}
book, track = rd(A), rd(T)
for f, t in ((A, book), (T, track)):
    if MARKS.search(split(t)[1]):
        raise SystemExit(f"{f} already has durchens/footnotes")

# checks of the filled table
errs = []
for r in rows:
    keys = r["pali_keys"].split() if r["pali_keys"] != "heading" else []
    ds = [k for k in keys if k[0] == "d"]
    fs = [k for k in keys if k[0] == "f"]
    if ds:
        pairs = re.findall(r"༼(.*?)༽ ([^༼]*)", pdef[ds[0]])
        if not r["my_lemma"].strip():
            errs.append((r["block"], ds, "no lemma"))
        if len([x for x in r["my_other"].split(" ; ")]) != len(pairs):
            errs.append((r["block"], ds, "readings", len(pairs), r["my_other"]))
        if r["same_in_my"] not in ("yes", "no"):
            errs.append((r["block"], ds, "same_in_my"))
    if fs and not r["my_footnote"].strip():
        errs.append((r["block"], fs, "no footnote text"))
    if re.search("[—–]", r["my_lemma"] + r["my_other"] + r["my_footnote"]) and not re.search("[—–]", pdef.get((ds or fs or ["x"])[0], "")):
        errs.append((r["block"], keys, "dash"))
if errs:
    for e in errs[:30]:
        print("TABLE:", e)
    raise SystemExit(f"{len(errs)} problems in inv-pi-{N}.tsv")


def readings(d):
    return re.findall(r"༼(.*?)༽ ([^༼]*)", pdef[d])


def ddef(r, d, label, copy):
    eds = [" | ".join(ED.get(s.strip(), s.strip()) for s in g.split("|")) for g, _ in readings(d)]
    others = [x.strip() for x in r["my_other"].split(" ; ")]
    grp = [(e, v) for e, v in zip(eds, others) if not (copy and v == r["my_lemma"].strip())]
    assert grp, (r["block"], d, "every reading is the same as the text")
    return f"[^d{label}]: {r['my_lemma'].strip()} " + " ".join(f"༼{e}༽ {v}" for e, v in grp)


def fdef(r, label):
    return f"[^f{label}]: {r['my_footnote'].strip()}"


# ------------------------------------------------------------------ ↩️ that stand inside a note
def move_cuts(seg, bid, moved):
    """Take each ↩️ out of a note and put it at the nearest word space outside every note, not next to another
    ↩️ and not between a lemma and its note; piece count per segment is kept."""
    while True:
        ms = [m for m in NOTE.finditer(seg) if "↩️" in m.group(0)]
        if not ms:
            return seg
        m = ms[0]
        c = m.group(0).count("↩️")
        inner = m.group(0).replace(M, "").replace("↩️", "")
        seg = seg[:m.start()] + inner + seg[m.end():]
        s, e = m.start(), m.start() + len(inner)
        for _ in range(c):
            spans = [(x.start(), x.end()) for x in NOTE.finditer(seg)]
            cand = []
            for i, ch in enumerate(seg):
                if ch != " " or any(a <= i < b for a, b in spans):
                    continue
                left = seg[:i].split("\n")[-1].rstrip()
                right = seg[i + 1:].split("\n")[0]
                if not left or not right.strip() or left.endswith("↩️") or right.startswith("↩️") \
                        or right.startswith("[") or right.startswith("{") or right.lstrip().startswith("↩️"):
                    continue
                d = 0 if s <= i <= e else min(abs(i - s), abs(i - e))
                cand.append((d, 0 if i >= e else 1, i))
            assert cand, (bid, "no place for a cut")
            _, _, i = min(cand)
            seg = seg[:i] + M + seg[i:]
            if i < s:
                s, e = s + len(M), e + len(M)
        moved.append(bid)


# ------------------------------------------------------------------ conversion of one segment
def convert(seg, bid, label, moved=None):
    """label(key) -> the label to write, or None (left out). Returns the new segment."""
    ms = list(NOTE.finditer(seg))
    mine = sorted(byblock.get(bid, []), key=lambda r: int(r["idx"]))
    assert len(ms) == len(mine), (bid, len(ms), len(mine))
    for m, r in reversed(list(zip(ms, mine))):
        note = m.group(0)
        keys = r["pali_keys"].split() if r["pali_keys"] != "heading" else []
        marks = "".join(f"[^{k[0]}{label(k)}]" for k in keys if label(k) is not None)
        cuts = note.count("↩️")
        note_clean = note.replace(M, "").replace("↩️", "")
        before, after = seg[:m.start()], seg[m.end():]
        if cuts:   # a ↩️ inside the note goes right after it (after punctuation glued to it)
            g = GLUED.match(after).group(0)
            after = g + M * cuts + after[len(g):]
            if moved is not None:
                moved.append((bid, keys))
        before = before.rstrip(" ")
        ds = [k for k in keys if k[0] == "d"]
        if not keys:                                 # heading note: taken out
            seg = before + after
        elif ds:
            lem = r["my_lemma"].strip()
            rx = re.compile(re.escape(lem).replace(r"\ ", r"(?: ↩️)?\ "))
            hits = list(rx.finditer(before))
            assert hits, (bid, ds, lem, before[-60:])
            j = hits[-1].end()
            gap = before[j:]
            assert len(gap) <= 12 and "[" not in gap and "↩️" not in gap, (bid, ds, gap)
            seg = before[:j] + marks + gap + after
        else:
            line_start = before.rfind("\n") + 1
            if before[line_start:].strip() == "":   # the note opens a line: marker after the first word
                a = after.lstrip(" ")
                w = re.match(r"\S+", a).group(0)
                seg = before + w + marks + a[len(w):]
            else:
                seg = before + marks + after
    return seg


def run(text, label, moved=None, keep_transclusions=True):
    fm, body = split(text)
    lines = body.split("\n")
    out, buf = [], []
    for line in lines:
        if not line.strip() or line.startswith("![["):
            if buf:
                out.extend(buf)
                buf = []
            out.append(line)
            continue
        buf.append(line)
        m = ID.search(line)
        if m:
            seg = "\n".join(buf)
            if NOTE.search(seg):
                if moved is not None:
                    seg = move_cuts(seg, m.group(1), moved)
                seg = convert(seg, m.group(1), label, moved)
            out.extend(seg.split("\n"))
            buf = []
    out.extend(buf)
    return fm, "\n".join(out)


# ------------------------------------------------------------------ AI_translation: every note, Pāli numbers
fm, ai_body = run(book, lambda k: int(k[1:]))
fkeys = sorted({k for r in rows for k in r["pali_keys"].split() if k.startswith("f")}, key=lambda k: int(k[1:]))
dkeys = sorted({k for r in rows for k in r["pali_keys"].split() if k.startswith("d")}, key=lambda k: int(k[1:]))
rowof = {k: r for r in rows for k in r["pali_keys"].split()}
defs = []
if fkeys:
    defs.append("\n".join(fdef(rowof[k], int(k[1:])) for k in fkeys))
if dkeys:
    defs.append("\n".join(ddef(rowof[k], k, int(k[1:]), False) for k in dkeys))
aifile = f"---\n{fm}---\n" + ai_body.rstrip("\n") + ("\n\n" + "\n\n".join(defs) if defs else "") + "\n"

# ------------------------------------------------------------------ track copy: kept notes, renumbered
keepd = [k for k in dkeys if rowof[k]["same_in_my"] == "no"]
# a footnote in the same group as a durchen goes with it; a footnote-only reading that reads the same in
# Burmese (same_in_my = yes: bare readings, commentary/grammar readings) is dropped, as English does
keepf = [k for k in fkeys
         if (not any(x.startswith("d") for x in rowof[k]["pali_keys"].split()) and rowof[k]["same_in_my"] != "yes")
         or any(x in keepd for x in rowof[k]["pali_keys"].split())]
order = []
for r in sorted(rows, key=lambda r: list(byblock).index(r["block"]) * 1000 + int(r["idx"])):
    order += [k for k in r["pali_keys"].split() if k in keepd or k in keepf]
newd = {k: i + 1 for i, k in enumerate([k for k in order if k[0] == "d"])}
newf = {k: i + 1 for i, k in enumerate([k for k in order if k[0] == "f"])}
moved = []
tfm, t_body = run(track, lambda k: newd.get(k) if k[0] == "d" else newf.get(k), moved)
tdefs = []
if newf:
    tdefs.append("\n".join(fdef(rowof[k], newf[k]) for k in newf))
if newd:
    tdefs.append("\n".join(ddef(rowof[k], k, newd[k], True) for k in newd))
trackfile = f"---\n{tfm}---\n" + t_body.rstrip("\n") + ("\n\n" + "\n\n".join(tdefs) if tdefs else "") + "\n"

# ------------------------------------------------------------------ checks
def segs(body):
    out, buf = {}, []
    for line in body.split("\n"):
        if not line.strip() or line.startswith("![[") or re.match(r"^\[\^[df]\d+\]:", line):
            continue
        buf.append(line)
        m = ID.search(line)
        if m:
            out[m.group(1)] = "\n".join(buf)
            buf = []
    return out


def norm(s):
    s = s.replace("↩️", "")
    return "\n".join(re.sub(r"\s+", " ", l).replace(" ၊", "၊").replace(" ။", "။").strip() for l in s.split("\n"))


def nonote(s):
    # a note glued to the following word («ဘဝ [..]သည်») closes up: «ဘဝ[^d1]သည်»
    s = re.sub(r" (?:" + NOTE.pattern + r")(?=[^\s↩])", "", s)
    return norm(NOTE.sub("", s))


def nomark(s):
    return norm(MARKS.sub("", s))


ob, nb = segs(split(book)[1]), segs(ai_body)
otb, ntb = segs(split(track)[1]), segs(t_body)
print(f"pi-{N}: notes {len(rows)} | AI_translation durchens {len(dkeys)} footnotes {len(fkeys)} | "
      f"track keeps durchens {len(newd)} footnotes {len(newf)} | ↩️ moved out of notes {len(moved)}")
for name, b, o in (("AI_translation", nb, ob), ("track", ntb, otb)):
    used = MARKS.findall("\n".join(b.values()))
    left = [k for k, v in b.items() if NOTE.search(v) or re.search(r"ပါဌ်ကွဲ|စာလုံးပေါင်းကွဲ|\((?:Sī|Syā|Ka|Pī)\.", v)]
    print(f"  {name}: segments {len(b)} (before {len(o)}) | notes left {len(left)} {left[:3]} | "
          f"text as before without notes/markers {sum(nomark(b[k]) == nonote(o[k]) for k in b)}/{len(b)} | "
          f"lines per segment as before {all(b[k].count(chr(10)) == o[k].count(chr(10)) for k in b)} | "
          f"↩️ per segment as before {all(b[k].count('↩️') == o[k].count('↩️') for k in b)}")
    bad = [k for k in b if nomark(b[k]) != nonote(o[k])]
    for k in bad[:3]:
        print("    differs:", k, "\n     new:", nomark(b[k])[:200], "\n     old:", nonote(o[k])[:200])
for name, t in (("AI_translation", aifile), ("track", trackfile)):
    body = split(t)[1]
    for kind in "df":
        used = [int(x) for k, x in MARKS.findall(re.sub(r"(?m)^\[\^[df]\d+\]: .*$", "", body)) if k == kind]
        dd = [int(x) for x in re.findall(rf"(?m)^\[\^{kind}(\d+)\]: ", body)]
        # AI_translation keeps the Pāli numbers: where Burmese word order differs (^4-107) they are not ascending
        inorder = used == sorted(used) if name == "track" else True
        ok = inorder and len(set(used)) == len(used) and sorted(used) == dd
        print(f"  {name} [^{kind}]: markers {len(used)} definitions {len(dd)} once each, in order: {ok}")

# ------------------------------------------------------------------ write; subtitle copy
def put(path, text, dst):
    data = text.replace("\n", "\r\n") if crlf(path) else text
    dst.write_bytes(data.encode("utf-8"))


with tempfile.TemporaryDirectory() as tmp:
    where = R if WRITE else (OUT or Path(tmp))
    dst = (lambda f: R / f) if WRITE else (lambda f: where / (f.split("/")[0] + "-" + Path(f).name))
    where.mkdir(parents=True, exist_ok=True)
    put(A, aifile, dst(A))
    put(T, trackfile, dst(T))
    if (R / S).exists():
        sfm, sold = split(rd(S))
        lf = Path(tmp) / "track-lf.md"
        lf.write_bytes(trackfile.encode("utf-8"))
        sub = f"---\n{sfm}---\n\n" + subtitle_body(lf, ROOT_SUB)
        so, sn = segs(sold), segs(split(sub)[1])
        print(f"  subtitle copy: blocks {len(sn)} (before {len(so)}) same ids {list(sn) == list(so)} | "
              f"durchens {len(re.findall(r'(?m)^\[\^d\d+\]: ', sub))} footnotes {len(re.findall(r'(?m)^\[\^f\d+\]: ', sub))}")
        put(S, sub, dst(S))
    print("written" if WRITE else f"dry run{': ' + str(where) if OUT else ''}")
for k in (dkeys[:5] + fkeys[:3]):
    print("  ", ddef(rowof[k], k, int(k[1:]), False) if k[0] == "d" else fdef(rowof[k], int(k[1:])))
