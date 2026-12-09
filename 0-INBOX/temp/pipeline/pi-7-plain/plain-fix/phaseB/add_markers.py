"""Phase B (pi-7 copy 2026-12-08: NOTE also takes the Marathi {…} notes of the copy in use; pi-6 copy 2026-12-08; run with ../../pali-before.md as the Pāli root. pi-5, 2026-12-07: copied from ../../../pi-4-std-terms/plain-fix/phaseB/add_markers.py, main() without the Pāli
assertion, see there). Phase B (pi-4, 2026-12-07; copied from ../../../pi-3-std-terms/plain-fix/phaseB/, pi-3 paths -> pi-4): copied from ../../../pi-2-subtitle-markers/add_markers.py (the pi-2 method), main() adapted
to pi-3: the ↩️ markers of the track in use (HEAD, the plain pi-4 text, markers of fc1efdb7) are put onto the
rebuilt track (phaseB/track-<lg>-2.md, with durchens), segment by segment.

For each segment (a paragraph ending in " ^id", not a heading or transclusion):
  - the old marked segment, with " ↩️" removed and its inline notes «[पाठभेद …]» taken out, is compared word by word
    with the new one (footnote / durchen labels [^…] ignored);
  - a marker after word k of the old segment goes after the matching word of the new one: the same word where the
    text is equal; inside a changed stretch, the word whose ending punctuation matches the old one, nearest to the
    proportional position, else the proportional position;
  - every segment keeps the old marker count (= the Pāli's pieces).
Checks: same segment ids; per-segment marker count equal to the old copy and to the Pāli root (1-SOURCES/Text/pi-5.md);
removing " ↩️" gives the new copy byte for byte.
usage: add_markers.py <old marked> <new> <pali root> <out> <review.md>"""
import sys, re, difflib
from pathlib import Path
W = Path(__file__).resolve().parent
M = " ↩️"
ID = re.compile(r" (\^[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)$")
LBL = re.compile(r"\[\^[^\]]+\]")
PUNCT = "।॥.,;:?!–”’\"')»"


def split(t):
    head, sep, body = t.partition("\n---\n")
    return head + sep, body.split("\n\n")


def seg_id(p):
    if p.startswith(("#", "![[")) or p.startswith("[^"):
        return None
    m = ID.search(p)
    return m.group(1) if m else None


def tokens(s):
    """(start, end) of each run of non-space characters."""
    return [(m.start(), m.end()) for m in re.finditer(r"[^ \n]+", s)]


def norm(w):
    return LBL.sub("", w)


def end_p(w):
    w = norm(w)
    return w[-1] if w and w[-1] in PUNCT else ""


NOTE = re.compile(r" ?(?:\[(?:पाठभेद|वर्तनी-भेद|लेखनभेद)[^\]]*\]|\{[^}]*\})")   # pi-7: the Marathi copy in use writes its notes as {…}


def out_of_notes(old_m):
    """The old copy still has the inline variant notes «[पाठभेद …]», which ours does not (they became durchens or were
    dropped). A marker inside such a note moves out of it: after the next word if that word ends a clause (its last
    character is punctuation), else to just before the note. Then the notes are taken out, so the comparison sees
    the same words as ours."""
    while True:
        m = next((x for x in NOTE.finditer(old_m) if M in x.group(0)), None)
        if not m:
            break
        k = m.group(0).count(M)
        inner = m.group(0).replace(M, "")
        rest = old_m[m.end():]
        nxt = re.match(r"([^ \n]*)", rest).group(1)
        glued = bool(nxt) and not rest[:1].isspace()      # «मिद्ध [note]…पे०…»: the next word joins the one before
        if nxt and (end_p(nxt) or glued) and not nxt.startswith("["):
            old_m = old_m[:m.start()] + inner + nxt + M + rest[len(nxt):]
        else:
            old_m = old_m[:m.start()] + M + inner + rest
        # a second marker in the same note (the colleague's cut ran through it): the next clause end after the
        # note, or the word before a numbered item «(50)»
        for _ in range(k - 1):
            e = old_m.index(inner) + len(inner)
            s = old_m[e:]
            toks = [(x.start(), x.end()) for x in re.finditer(r"[^ \n]+", s)]
            for n, (a, b) in enumerate(toks):
                w = s[a:b]
                if s[b:b + len(M)] == M:
                    continue
                if re.fullmatch(r"\(\d+\)", w):
                    continue
                if n + 1 < len(toks) and re.fullmatch(r"\(\d+\)", s[toks[n + 1][0]:toks[n + 1][1]]):
                    old_m = old_m[:e + b] + M + old_m[e + b:]
                    break
                if end_p(w) and w[-1] not in "”’\"'":
                    old_m = old_m[:e + b] + M + old_m[e + b:]
                    break
    return NOTE.sub("", old_m)


def place(old_m, new):
    """old_m: old segment with markers. Returns (new segment with markers, moved: list of (k_old, j_new, how))."""
    old_m = out_of_notes(old_m)
    old = old_m.replace(M, "")
    # marker positions in the clean old text
    pos, i, acc = [], 0, 0
    for part in old_m.split(M)[:-1]:
        acc += len(part); pos.append(acc)
    if not pos:
        return new, []
    ot, nt = tokens(old), tokens(new)
    ow = [norm(old[a:b]) for a, b in ot]; nw = [norm(new[a:b]) for a, b in nt]
    ends = {b: k for k, (a, b) in enumerate(ot)}
    ks = [ends[p] for p in pos]           # marker after old token k
    # the old copy also carries Pāli glosses in brackets «(वीरिय)», which ours dropped: leave them out of the
    # comparison (a marker after one counts as after the word before it), or repeated phrases align to the wrong
    # occurrence
    nwset = set(nw)
    keep = [k for k, w in enumerate(ow) if not (re.fullmatch(r"\([^\d)][^)]*\)", w) and w not in nwset)]
    pos_in = {k: n for n, k in enumerate(keep)}
    ks = [max(n for n, k in enumerate(keep) if k <= kk) for kk in ks]
    ot = [ot[k] for k in keep]; ow = [ow[k] for k in keep]
    sm = difflib.SequenceMatcher(None, ow, nw, autojunk=False)
    ops = sm.get_opcodes()
    js, how = [], []
    for k in ks:
        for tag, i1, i2, j1, j2 in ops:
            if i1 <= k < i2:
                break
        if tag == "equal":
            j, h = j1 + (k - i1), "same"
        else:
            span_o, span_n = i2 - i1, j2 - j1
            est = j1 - 1 + round((k - i1 + 1) * span_n / span_o) if span_o else j1 - 1
            lo, hi = j1 - 1, max(j1 - 1, j2 - 1)
            want = end_p(old[ot[k][0]:ot[k][1]])
            cand = [j for j in range(max(lo, 0), hi + 1) if want and end_p(new[nt[j][0]:nt[j][1]]) == want]
            if cand:
                j, h = min(cand, key=lambda j: abs(j - est)), "punct"
            else:
                j, h = min(max(est, lo), hi), "prop"
        js.append(j); how.append(h)
    last = len(nt) - 2                    # never after the last word (the token before " ^id" ends the segment)
    out = []
    for n, j in enumerate(js):
        j = min(j, last - (len(js) - 1 - n))
        j = max(j, 0)                     # pi-7: a marker after the old first word whose stretch maps before the new first word
        if out and j <= out[-1]:
            j = out[-1] + 1
        out.append(j)
    assert all(0 <= j <= last for j in out) and out == sorted(set(out)), (out, last)
    assert all(0 <= j <= last for j in out) and out == sorted(set(out)), (out, last)
    s = new
    for j in reversed(out):
        e = nt[j][1]
        assert s[e] in " \n", repr(s[e - 5:e + 5])
        s = s[:e] + M + s[e:]
    moved = [(k, j, h) for k, j, h in zip(ks, out, how)]
    return s, moved


def main():
    """pi-5 (no subtitle work, 2026-12-07): the markers are carried as they are; no assertion against the Pāli counts.
    Listed in <review.md>: segments whose count differs from the Pāli root, segments of the old copy missing in the new
    one (markers not carried), and markers that land inside an inline bracket."""
    old_t, new_t, pali_t = (Path(a).read_text(encoding="utf-8") for a in sys.argv[1:4])
    _, old_p = split(old_t); head, new_p = split(new_t); _, pali_p = split(pali_t)
    old = {seg_id(p): p for p in old_p if seg_id(p)}
    pali = {seg_id(p): p.count(M) for p in pali_p if seg_id(p)}
    ids_new = [seg_id(p) for p in new_p if seg_id(p)]
    lost = [(i, old[i].count(M)) for i in old if i not in set(ids_new) and M in old[i]]
    out, rev, diff, inb = [], [], [], []
    n_same, n_changed, n_marks, hows = 0, 0, 0, {"same": 0, "punct": 0, "prop": 0}
    for p in new_p:
        i = seg_id(p)
        if not i or i not in old or M not in old[i]:
            if i and pali.get(i, 0):
                diff.append((i, 0, 0, pali[i]))
            out.append(p); continue
        q, moved = place(old[i], p)
        assert q.count(M) == old[i].count(M), (i, q.count(M), old[i].count(M))
        assert q.replace(M, "") == p
        if q.count(M) != pali.get(i, 0):
            diff.append((i, q.count(M), old[i].count(M), pali.get(i, 0)))
        for b in re.finditer(r"(?<![!\[])\[(?![\^\[])[^\]]*\]", q):
            if M in b.group(0):
                inb.append((i, b.group(0)[:60]))
        n_marks += q.count(M)
        for _, _, h in moved:
            hows[h] += 1
        if NOTE.sub("", old[i].replace(M, "")) == LBL.sub("", p) or old[i].replace(M, "") == p:
            n_same += 1
        else:
            n_changed += 1
            rev.append(f"## {i}  ({', '.join(h for _, _, h in moved)})\n\nOLD: {old[i]}\n\nNEW: {q}\n")
        out.append(q)
    res = head + "\n\n".join(out)
    assert res.replace(M, "") == new_t
    L = [f"# markers carried: {n_marks} (old copy {sum(v.count(M) for v in old.values())}, Pāli {sum(pali.values())})", "",
         "## segments whose marker count differs from the Pāli root (id, new, old, Pāli)", ""]
    L += [f"- {i}: {a} / {b} / {c}" for i, a, b, c in diff] or ["- none"]
    L += ["", "## old segments missing in the new copy (markers not carried)", ""]
    L += [f"- {i}: {c}" for i, c in lost] or ["- none"]
    L += ["", "## markers inside an inline bracket (as in the old copy)", ""]
    L += [f"- {i}: {b}" for i, b in inb] or ["- none"]
    L += ["", "# segments whose text changed", ""] + rev
    print(f"markers {n_marks} (old {sum(v.count(M) for v in old.values())}, Pāli {sum(pali.values())}); "
          f"count differs from the Pāli in {len(diff)} segments; not carried {len(lost)}; inside a bracket {len(inb)}; "
          f"segments with markers: text same {n_same}, changed {n_changed}; placement: same word {hows['same']}, "
          f"matching punctuation {hows['punct']}, proportional {hows['prop']}")
    Path(sys.argv[5]).write_text("\n".join(L), encoding="utf-8")
    Path(sys.argv[4]).write_text(res, encoding="utf-8", newline="")
    print("written", sys.argv[4])


main()
