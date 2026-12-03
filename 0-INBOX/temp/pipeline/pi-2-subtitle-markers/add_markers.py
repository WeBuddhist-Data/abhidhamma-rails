"""Put the ↩️ subtitle markers (commit fc1efdb7, placed on the colleague's older Hindi/Marathi pi-2 upload copies)
onto OUR pi-2 upload copies (the ones on testing and prod, in stash@{0}), segment by segment (user, 2026-12-03).

For each segment (a paragraph ending in " ^id", not a heading or transclusion):
  - the old marked segment, with " ↩️" removed, is compared word by word with our segment
    (footnote/durchen labels [^…] ignored for the comparison);
  - a marker after word k of the old segment goes after the matching word of ours: the same word where the
    text is equal; inside a changed stretch, the word whose ending punctuation matches the old one, nearest
    to the proportional position, else the proportional position;
  - every segment keeps the old marker count (= the Pāli's pieces), markers stay in order, never after the
    segment's last word, and are always " ↩️" followed by the space or newline that was there.
Checks: same segment ids; per-segment marker count equal to the old copy and to the Pāli root (1-SOURCES/Text/pi-2.md
at HEAD); removing " ↩️" gives our copy byte for byte.
usage: add_markers.py <hi|mr> [--write <out.md>]   (review: review-<lang>.md)"""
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


NOTE = re.compile(r" ?\[(?:पाठभेद|वर्तनी-भेद|लेखनभेद)[^\]]*\]")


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
    lang = sys.argv[1]
    old_t = (W / f"marked-old-{lang}.md").read_text(encoding="utf-8")
    new_t = (W / f"ours-{lang}.md").read_text(encoding="utf-8")
    pali_t = (W / "pali-marked.md").read_text(encoding="utf-8")
    _, old_p = split(old_t); head, new_p = split(new_t); _, pali_p = split(pali_t)
    old = {seg_id(p): p for p in old_p if seg_id(p)}
    pali = {seg_id(p): p.count(M) for p in pali_p if seg_id(p)}
    ids_new = [seg_id(p) for p in new_p if seg_id(p)]
    assert set(ids_new) == set(old), (set(ids_new) ^ set(old))
    out, rev, n_same, n_changed, n_marks, hows = [], [], 0, 0, 0, {"same": 0, "punct": 0, "prop": 0}
    for p in new_p:
        i = seg_id(p)
        if not i or M not in old[i]:
            out.append(p); continue
        q, moved = place(old[i], p)
        assert q.count(M) == old[i].count(M) == pali.get(i, -1), (i, q.count(M), old[i].count(M), pali.get(i))
        assert q.replace(M, "") == p
        n_marks += q.count(M)
        for _, _, h in moved:
            hows[h] += 1
        if old[i].replace(M, "") == p:
            n_same += 1
        else:
            n_changed += 1
            if any(h != "same" for _, _, h in moved) or True:
                rev.append(f"## {i}  ({', '.join(h for _, _, h in moved)})\n\nOLD: {old[i]}\n\nNEW: {q}\n")
        out.append(q)
    res = head + "\n\n".join(out)
    assert res.replace(M, "") == new_t
    print(f"{lang}: markers {n_marks} (Pāli {sum(pali.values())}); segments with markers: text same {n_same}, text changed {n_changed}; "
          f"placement: same word {hows['same']}, matching punctuation {hows['punct']}, proportional {hows["prop"]}")
    (W / f"review-{lang}.md").write_text("\n".join(rev), encoding="utf-8")
    if "--write" in sys.argv:
        Path(sys.argv[sys.argv.index("--write") + 1]).write_text(res, encoding="utf-8", newline="")
        print("written", sys.argv[sys.argv.index("--write") + 1])
    else:
        (W / f"marked-new-{lang}.md").write_text(res, encoding="utf-8", newline="")
        print("staged", W / f"marked-new-{lang}.md")


main()
