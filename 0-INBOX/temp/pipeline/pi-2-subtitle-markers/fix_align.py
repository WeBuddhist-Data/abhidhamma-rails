"""Re-place the ↩️ markers of the Hindi / Marathi pi-2 segments that align_check.py flags, so each piece ends where
its Pāli piece ends (user: "Fix Hindi and Marathi", 2026-12-03). Only flagged segments change; the others keep
their markers.

How a cut is placed: the anchors both texts carry (item labels, item numbers «(N)», «…pe…»/«…पे०…»; per kind,
only when the counts are equal) are paired in order and kept monotone; together with the segment start and end
they split both texts into matching stretches. A Pāli cut falls in one stretch:
  - if it ends a clause (its word ends in , ; . ? । – or a closing quote) and both stretches have the same number of
    clause ends, it goes after the clause end with the same number in the translation (lists map item for item);
  - else at the same relative position in the translation stretch (non-space characters), snapped to the nearest
    clause end there (or the nearest word end if the stretch has none).
Cuts stay in order, distinct, after a word and before a space or line break, never after the last word.
Checks: the marker count per segment is unchanged (= the Pāli's); removing " ↩️" gives the same text.
usage: fix_align.py <hi|mr|en> [--file <note> --pali <root note>] [--write]"""
import sys, re
from pathlib import Path
W = Path(__file__).resolve().parent
sys.path.insert(0, str(W))
import align_check as A
REPO = W.parents[3]
FILES = {"hi": REPO / "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-2-hindi-plain.md",
         "mr": REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-2-marathi-plain.md"}
M = A.M
CLAUSE = ",;.?।–”’\"'…"


def words(s):
    return [(m.start(), m.end()) for m in re.finditer(r"[^ \n/]+", s)]


def clause_ends(s, a, b):
    return [e for (x, e) in words(s) if a < e <= b and s[e - 1] in CLAUSE and not re.fullmatch(r"\(\d+\)", s[x:e])]


def nonspace(s, a, b):
    return len(re.sub(r"\s", "", s[a:b]))


MOVES = {(1, 1): 0.0, (1, 2): 0.6, (2, 1): 0.6, (2, 2): 1.0, (1, 3): 1.2, (3, 1): 1.2, (1, 0): 3.0, (0, 1): 3.0}


def align(P, bp, T, bt):
    """Gale-Church-like alignment of the clauses between boundaries bp (Pāli) and bt (translation) by length.
    Returns two lists of boundary indexes that correspond, from (0, 0) to (len-1, len-1)."""
    lp = [nonspace(P, bp[i], bp[i + 1]) for i in range(len(bp) - 1)]
    lt = [nonspace(T, bt[j], bt[j + 1]) for j in range(len(bt) - 1)]
    m, n = len(lp), len(lt)
    r = sum(lt) / max(1, sum(lp))
    sp, st = [0], [0]
    for x in lp: sp.append(sp[-1] + x)
    for x in lt: st.append(st[-1] + x)
    INF = float("inf")
    cost = [[INF] * (n + 1) for _ in range(m + 1)]; back = [[None] * (n + 1) for _ in range(m + 1)]
    cost[0][0] = 0.0
    for i in range(m + 1):
        for j in range(n + 1):
            if cost[i][j] == INF:
                continue
            for (di, dj), pen in MOVES.items():
                ii, jj = i + di, j + dj
                if ii > m or jj > n:
                    continue
                a, b = (sp[ii] - sp[i]) * r, st[jj] - st[j]
                c = cost[i][j] + abs(b - a) / (max(a, b, 1) ** 0.5) + pen
                if c < cost[ii][jj]:
                    cost[ii][jj] = c; back[ii][jj] = (i, j)
    gp, gt, i, j = [m], [n], m, n
    while (i, j) != (0, 0):
        i, j = back[i][j]; gp.append(i); gt.append(j)
    return gp[::-1], gt[::-1]


def anchor_pairs(P, T, lang):
    pa, ta = A.anchors_at(P, "pi"), A.anchors_at(T, lang)
    pairs = []
    for kind in pa:
        if pa[kind] and len(pa[kind]) == len(ta[kind]):
            pairs += list(zip(pa[kind], ta[kind]))
    pairs.sort()
    mono, last = [(0, 0)], 0
    for p, t in pairs:                                 # keep a monotone chain
        if t > last and p > mono[-1][0]:
            mono.append((p, t)); last = t
    mono.append((len(P), len(T)))
    return mono


def place(Pm, Tm, lang):
    P, T = Pm.replace(M, ""), Tm.replace(M, "")
    cuts, acc = [], 0
    for part in Pm.split(M)[:-1]:
        acc += len(part); cuts.append(acc)
    pairs = anchor_pairs(P, T, lang)
    tw = words(T)
    tends = [e for _, e in tw]
    targets, memo = [], {}
    for c in cuts:
        n = max(i for i, (p, _) in enumerate(pairs) if p <= c)
        n = min(n, len(pairs) - 2)
        (p0, t0), (p1, t1) = pairs[n], pairs[n + 1]
        if n not in memo:                               # one alignment per stretch
            bp = sorted(set([p0] + [e for e in clause_ends(P, p0, p1) if e < p1] + [p1]))
            bt = sorted(set([t0] + [e for e in clause_ends(T, t0, t1) if e < t1] + [t1]))
            m_, n_ = len(bp) - 1, len(bt) - 1
            if 0.5 <= n_ / m_ <= 2:
                memo[n] = (bp, bt) + align(P, bp, T, bt)    # matching boundary indexes (path through both)
            else:                                       # punctuated very differently (a Pāli list without
                memo[n] = ([p0, p1], [t0, t1], [0, 1], [0, 1])   # commas): proportion over the whole stretch
        bp, bt, gp, gt = memo[n]
        # the aligned group of Pāli clauses that holds the cut, and its translation range
        g = max(i for i in range(len(gp)) if bp[gp[i]] <= c)
        g = min(g, len(gp) - 2)
        a0, a1, b0, b1 = bp[gp[g]], bp[gp[g + 1]], bt[gt[g]], bt[gt[g + 1]]
        if c == a1 or c == a0:
            targets.append(b1 if c == a1 else b0); continue
        at_clause = c in bp or (P[c - 1] in CLAUSE and len(bp) == 2)
        f = nonspace(P, a0, c) / max(1, nonspace(P, a0, a1))
        goal = nonspace(T, b0, b1) * f
        cand = ([e for e in bt if b0 < e < b1] or clause_ends(T, b0, b1 - 1)) if at_clause else []
        cand = cand or [e for e in tends if b0 < e < b1] or [b1]
        targets.append(min(cand, key=lambda e: abs(nonspace(T, b0, e) - goal)))
    # in order, distinct, never after the last word, and only before a space / line break
    last_ok = tends[-2]
    ok_ends = [e for e in tends if e <= last_ok and T[e] in " \n"]
    out = []
    for i, e in enumerate(targets):
        e = min(e, last_ok)
        if e not in ok_ends:
            e = min(ok_ends, key=lambda x: abs(x - e))
        if out and e <= out[-1]:
            later = [x for x in ok_ends if x > out[-1]]
            e = later[0]
        out.append(e)
    assert len(out) == len(cuts) and out == sorted(set(out)) and out[-1] <= last_ok
    s = T
    for e in reversed(out):
        s = s[:e] + M + s[e:]
    assert s.replace(M, "") == T and s.count(M) == Pm.count(M)
    return s


# Lists that map item for item but whose items differ too much in length for the alignment: the first cuts are set
# by hand to the item that ends each Pāli piece (^2-751: «saṃyojaniyā, | … acetasikā, | … na avitakkavicāramattā, |
# … pahātabbahetukā, | … pariyāpannā,»).
MANUAL = {
    ("hi", "^2-751"): ["संयोजनों का विषय बनने वाले,", "चेतसिक न होने वाले,", "न वितर्क से रहित और केवल विचार वाले,",
                       "छोड़े जाने वाले हेतुओं वाले,", "अस्तित्व के लोकों में समाए हुए,"],
    ("mr", "^2-751"): ["संयोजनांचा विषय होणारी,", "चेतसिक नसलेली,", "पण केवळ विचार असलेल्यांपैकी नसलेली,",
                       "सोडले जाणारे हेतू नसलेली,", "अस्तित्वाच्या लोकांमध्ये मोडणारी,"],
}


def manual(q, anchors):
    """Set the first len(anchors) cuts of segment q at the ends of the given phrases (found in order)."""
    parts = q.split(M)
    keep = M.join(parts[len(anchors):])              # text after the hand-set cuts, with its other markers
    head = "".join(parts[:len(anchors)]) + ""        # text before them, markers removed
    clean = head + keep
    out, at, ends = clean, 0, []
    for a in anchors:
        i = clean.index(a, at); at = i + len(a); ends.append(at)
    assert at <= len(head) + len(keep.split(M)[0])
    for e in reversed(ends):
        out = out[:e] + M + out[e:]
    assert out.replace(M, "") == q.replace(M, "") and out.count(M) == q.count(M)
    return out


def main():
    lang = sys.argv[1]
    f = (REPO / sys.argv[sys.argv.index("--file") + 1]) if "--file" in sys.argv else FILES[lang]
    flagged = {uid for _, uid, _, _ in A.check(f)[0]}
    pali = {ids[-1]: p for ids, p in A.units(A.PALI)}
    t = f.read_text(encoding="utf-8")
    head, sep, body = t.partition("\n---\n")
    paras = body.split("\n\n")
    changed = 0
    for i, p in enumerate(paras):
        m = A.ID.search(p)
        if not m or p.startswith(("#", "![[")) or m.group(1) not in flagged:
            continue
        q = place(pali[m.group(1)], p, lang)
        if (lang, m.group(1)) in MANUAL:
            q = manual(q, MANUAL[(lang, m.group(1))])
        if q != p:
            paras[i] = q; changed += 1
    res = head + sep + "\n\n".join(paras)
    assert res.replace(M, "") == t.replace(M, "") and res.count(M) == t.count(M)
    print(f"{lang}: flagged {len(flagged)}, re-placed {changed}")
    out = f if "--write" in sys.argv else W / f"fixed-{f.stem if '--file' in sys.argv else lang}.md"
    out.write_text(res, encoding="utf-8", newline="")
    print("written" if out == f else "staged", out)


if __name__ == "__main__":
    main()
