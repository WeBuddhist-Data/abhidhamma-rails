"""For each family of the pi-3 Hindi swap (../hi/swap_rules.py): in Hindi pi-1 and pi-2 (the approved tracks), in blocks
whose Pāli has the term, how many blocks have the std (replacement) wording and how many the plain (pattern) wording;
and the pi-3 plain count. -> famcmp-raw.tsv (the verdicts are added by hand in famcmp.tsv)"""
import sys, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hi"))
import swap_rules as SR
from common import load, SRC, pali_index
REPO = HERE.parents[4]
TR = REPO / "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma"
def segs_track(p):
    t = p.read_text(encoding="utf-8").split("\n---\n", 1)[1]
    d = {}
    for l in t.split("\n"):
        m = re.search(r" \^(\S+)$", l)
        if m and not l.startswith("![["): d[m.group(1)] = d.get(m.group(1), "") + l
    return d
def segs_dir(folder):
    d = {}
    for f in sorted(folder.glob("*.md")):
        for c in re.findall(r".*?\^[0-9A-Za-z-]+[ \t]*(?:\n|$)", f.read_text(encoding="utf-8"), re.S):
            m = re.search(r"\^([0-9A-Za-z-]+)[ \t]*\n?$", c); d[m.group(1)] = c.strip()
    return d
CTL = re.compile(r"[-⁠-⁯​-‏]")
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
    PP = {}
    for k in ("1", "2"):
        P = {i: re.sub(r"\[[^\]]*\]", " ", p).lower() for i, p in segs_dir(REPO / f"AI_translation/pali/pi-{k}_split_chapters").items()}
        PP[k] = (P, segs_track(TR / f"pi-{k}-hindi-plain.md"))
    P3 = pali_index(); D3 = {i: c for _, bl, _ in load(SRC) for i, c in bl}
    out = ["key\tpi3_blocks\tpi3_plain_hits\tpi1_blocks\tpi1_std\tpi1_plain\tpi2_blocks\tpi2_std\tpi2_plain\tstd_words\tplain_ex"]
    for r in SR.RULES:
        if r.kind != "family": continue
        n3, _, p3, ex3, reps = cmp(r, P3, D3)
        a = cmp(r, *PP["1"]); b = cmp(r, *PP["2"])
        out.append(f"{r.key}\t{n3}\t{p3}\t{a[0]}\t{a[1]}\t{a[2]}\t{b[0]}\t{b[1]}\t{b[2]}\t{' | '.join(sorted(set(reps))[:4])}\t{ex3}")
    (HERE / "famcmp-raw.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(len(out) - 1, "families")
