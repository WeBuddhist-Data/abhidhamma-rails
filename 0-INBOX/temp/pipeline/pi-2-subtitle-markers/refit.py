"""Move misplaced ↩️ markers so the pieces follow the Pāli's, moving as little as possible (2026-12-03). Replaces
fix_align.py, which re-cut every marker of a flagged segment and put many of them mid-phrase.

Only segments flagged by align_check.py are touched. The anchors both texts carry (item labels, item numbers, «…pe…»)
divide a segment into matching stretches. A stretch that already holds as many cuts as its Pāli stretch is left
exactly as it is; in the others the cuts are placed again: as many as the Pāli has, in order, each as near as possible
to the matching point of the Pāli stretch (same clause when both have equally many clauses, else by length), at a
clause end unless that is far off.
usage: refit.py <lang> --file <note> --pali <root note> --out <file>"""
import sys, re
from pathlib import Path
W = Path(__file__).resolve().parent
sys.path.insert(0, str(W))
import align_check as A
import fix_align as F
M = A.M
REPO = W.parents[3]
TOL = 25                                              # characters a cut may be from its matching point


def mid_phrase(marked):
    """Cuts that fall neither at a clause end, a line end nor before a numbered item."""
    T = marked.replace(M, ""); n = 0
    for c in cut_positions(marked):
        before = re.sub(r"\[\^[^\]]+\]$", "", T[:c])
        if before[-1:] not in ",;.?!।–”’\"'…:" and T[c] != "\n" and not re.match(r"\s*\(\d+\)", T[c:]):
            n += 1
    return n


def cut_positions(marked):
    out, acc = [], 0
    for part in marked.split(M)[:-1]:
        acc += len(part); out.append(acc)
    return out


def refit(Pm, Tm, lang):
    P, T = Pm.replace(M, ""), Tm.replace(M, "")
    pc, tc = cut_positions(Pm), cut_positions(Tm)
    pairs = F.anchor_pairs(P, T, lang)
    idm = A.ID.search(T)
    limit = idm.start()                                   # no cut at or after the last word's end
    new = []
    for (p0, t0), (p1, t1) in zip(pairs, pairs[1:]):
        last = p1 == len(P)
        want = [c for c in pc if p0 < c <= p1] if not last else [c for c in pc if p0 < c]
        have = [c for c in tc if t0 < c <= t1] if t1 != len(T) else [c for c in tc if t0 < c]
        end = min(t1, limit - 1)
        ends = [e for _, e in F.words(T) if t0 < e <= end and e < limit and T[e] in " \n"]
        clause = set(F.clause_ends(T, t0, end)) | {e for e in ends if T[e] == "\n"}
        pce, tce = F.clause_ends(P, p0, p1), F.clause_ends(T, t0, t1)
        total_p, total_t = F.nonspace(P, p0, p1), F.nonspace(T, t0, t1)
        targets = []
        for c in want:
            if c in pce and len(pce) == len(tce):
                targets.append(F.nonspace(T, t0, tce[pce.index(c)]))
            else:
                targets.append(total_t * F.nonspace(P, p0, c) / max(1, total_p))
        pos = [F.nonspace(T, t0, e) for e in ends]
        if len(have) == len(want) and all(abs(F.nonspace(T, t0, h) - g) <= TOL for h, g in zip(have, targets)):
            new += have; continue                     # right number of cuts, each close to its Pāli cut: leave them
        k, n = len(want), len(ends)
        assert n >= k, ("no room", T[t0:t0 + 40], k, n)
        INF = float("inf")                                # choose k increasing cut points, least total distance
        best = [[INF] * n for _ in range(k)]; back = [[-1] * n for _ in range(k)]
        for i in range(k):
            run, arg = INF, -1
            for j in range(n):
                cost = abs(pos[j] - targets[i]) + (0 if ends[j] in clause else 45)
                if i == 0:
                    best[0][j] = cost
                elif run < INF:
                    best[i][j] = run + cost; back[i][j] = arg
                if i and best[i - 1][j] < run:
                    run, arg = best[i - 1][j], j
        if k:
            j = min(range(n), key=lambda x: best[k - 1][x]); chosen = []
            for i in range(k - 1, -1, -1):
                chosen.append(ends[j]); j = back[i][j]
            new += chosen[::-1]
    assert len(new) == len(pc) and new == sorted(set(new)), (len(new), len(pc))
    s = T
    for e in reversed(new):
        assert s[e] in " \n"
        s = s[:e] + M + s[e:]
    assert s.replace(M, "") == T and s.count(M) == Pm.count(M)
    return s


def main():
    arg = lambda n: sys.argv[sys.argv.index(n) + 1]
    lang, f, out = sys.argv[1], Path(arg("--file")), Path(arg("--out"))
    flagged = {u for _, u, _, _ in A.check(f)[0]}
    pali = {ids[-1]: p for ids, p in A.units(A.PALI)}
    t = f.read_text(encoding="utf-8")
    head, sep, body = t.partition("\n---\n")
    paras = body.split("\n\n"); changed = []; failed = []; kept = []
    for i, p in enumerate(paras):
        m = A.ID.search(p)
        if not m or p.startswith(("#", "![[")) or m.group(1) not in flagged:
            continue
        uid = m.group(1)
        try:
            q = refit(pali[uid], p, lang)
        except AssertionError as e:
            failed.append((uid, str(e)[:80])); continue
        if q != p and mid_phrase(q) > mid_phrase(p):
            kept.append(uid); continue
        if q != p:
            paras[i] = q; changed.append(uid)
    res = head + sep + "\n\n".join(paras)
    assert res.replace(M, "") == t.replace(M, "") and res.count(M) == t.count(M)
    out.write_text(res, encoding="utf-8", newline="")
    print(f"{f.name}: flagged {len(flagged)}, changed {len(changed)}, left as they were (a refit would add mid-phrase cuts) {kept}, failed {failed}")


if __name__ == "__main__":
    main()
