"""For each family of the pi-4 Hindi swap (../hi/swap_rules.py): in the Hindi pi-1, pi-2 and pi-3 plain tracks (approved: pi-1 / pi-2
3-TRANSFORMATIONS, pi-3 ../../pi-3-std-terms/plain-out/), in blocks whose Pāli has the term, how many blocks have the std (replacement) wording and how many
the plain (pattern) wording; and the pi-4 plain count. -> famcmp-raw.tsv (verdicts in famcmp.tsv, famcmp_build.py).
Adapted from ../../pi-3-std-terms/plain-fix/famcmp.py (copied, not imported); pi-4 adds pi-3 as a reference.
LANG=mr: the Marathi tracks (used by ../plain-fix-mr/)."""
import sys, re, os, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hi"))
REPO = HERE.parents[4]
LANG = os.environ.get("LANG_", "hi")
TR = REPO / ("3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma" if LANG == "hi"
             else "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma")
NAME = "hindi" if LANG == "hi" else "marathi"
# pi-3 on the plain profile (commit 456eb7f3) lives in the inbox since 42bb536b; 3-TRANSFORMATIONS has the original plain
TR3 = HERE.parents[1] / "pi-3-std-terms/plain-out" / TR.relative_to(REPO)


def track(k):
    return (TR3 if k == "3" else TR) / f"pi-{k}-{NAME}-plain.md"


def segs_track(p):
    t = p.read_text(encoding="utf-8").split("\n---\n", 1)[1]
    d, buf = {}, []
    for l in t.split("\n"):
        if not l.strip() or l.startswith("![[") or l.startswith("[^"):
            continue
        l = l.replace(" ↩️", "").replace("↩️", "")
        m = re.search(r" \^(\S+)$", l)
        if m:
            d[m.group(1)] = "\n".join(buf + [l]); buf = []
        else:
            buf.append(l)          # pi-4 fix: a block's earlier lines (the pi-3 copy kept only the ID line)
    return d


def segs_dir(folder):
    d = {}
    for f in sorted(folder.glob("*.md")):
        for c in re.findall(r".*?\^[0-9A-Za-z-]+[ \t]*(?:\n|$)", f.read_text(encoding="utf-8"), re.S):
            m = re.search(r"\^([0-9A-Za-z-]+)[ \t]*\n?$", c); d[m.group(1)] = c.strip()
    return d


def refs():
    """k -> (Pāli lower-cased bracket-free, track segments) for pi-1, pi-2, pi-3"""
    PP = {}
    for k in ("1", "2", "3"):
        P = {i: re.sub(r"\[[^\]]*\]", " ", p).lower() for i, p in segs_dir(REPO / f"AI_translation/pali/pi-{k}_split_chapters").items()}
        PP[k] = (P, segs_track(track(k)))
    return PP


CTL = re.compile(r"[­⁠-⁯​-‏]")


def cmp(r, P, T):
    reps = [CTL.sub("", x) for _, x in r.subs if isinstance(x, str)]
    reps = [re.sub(r"\\\d", "", x).strip() for x in reps]
    reps = [x for x in reps if x]
    ids = [i for i, p in P.items() if i in T and r.pali.count(p) > 0]
    sh = ph = 0; pex = ""
    for i in ids:
        t = T[i]
        if any(x in t for x in reps): sh += 1
        for rx, _ in r.subs:
            m = rx.search(t)
            if m: ph += 1; pex = pex or m.group(0); break
    return len(ids), sh, ph, pex, reps


if __name__ == "__main__":
    import swap_rules as SR
    from common import load, SRC, pali_index
    PP = refs()
    P4 = pali_index(); D4 = {i: c for _, bl, _ in load(SRC) for i, c in bl}
    out = ["key\tpi4_blocks\tpi4_plain_hits\tpi1_blocks\tpi1_std\tpi1_plain\tpi2_blocks\tpi2_std\tpi2_plain\tpi3_blocks\tpi3_std\tpi3_plain\tstd_words\tplain_ex"]
    for r in SR.RULES:
        if r.kind != "family": continue
        n4, _, p4, ex4, reps = cmp(r, P4, D4)
        a = cmp(r, *PP["1"]); b = cmp(r, *PP["2"]); c = cmp(r, *PP["3"])
        out.append(f"{r.key}\t{n4}\t{p4}\t{a[0]}\t{a[1]}\t{a[2]}\t{b[0]}\t{b[1]}\t{b[2]}\t{c[0]}\t{c[1]}\t{c[2]}\t{' | '.join(sorted(set(reps))[:4])}\t{ex4}")
    (HERE / "famcmp-raw.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(len(out) - 1, "families")
