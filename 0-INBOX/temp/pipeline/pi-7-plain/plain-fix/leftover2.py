"""Phase B scan (pi-5, 2026-12-07, after the review): any plain wording of a changed family left in out-pi1/ running text,
including emphatic (-च / ही) and truncated («…» / …पे०…) forms. Each family substitution's pattern is relaxed (the leading
boundary and the trailing boundary / lookahead dropped) and searched in every block; a hit is listed with the Pāli count of
the family in that block and the family's res verdict for the block. Same file in ../plain-fix-mr/.
usage: leftover2.py [DIR | TRACK.md TAG] -> leftover2-<lg>[-TAG].txt (pi-6, 2026-12-08: also on the final chapters
or on a track: transclusions, ↩️, [^fN] / [^dN] labels and the definitions removed)"""
import sys, re, pathlib, unicodedata, collections
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import LG, load, pali_index   # noqa
rules = __import__("rules_" + LG)
nfc = lambda s: unicodedata.normalize("NFC", s)
B, N = rules.B, rules.N
LX = getattr(rules, "LX", None)


def relax(p):
    if p.startswith(B):
        p = p[len(B):]
    changed = True
    while changed:
        changed = False
        for s in (N, LX):
            if s and p.endswith(s):
                p = p[:-len(s)]; changed = True
        if p.endswith(")"):                      # a trailing lookahead / lookbehind group
            d, i = 0, len(p) - 1
            while i >= 0:
                d += {")": 1, "(": -1}.get(p[i], 0)
                if d == 0:
                    break
                i -= 1
            if p[i:i + 3] in ("(?=", "(?!"):
                p = p[:i]; changed = True
    if p.startswith(r"(?<"):                     # a leading lookbehind
        d, i = 0, 0
        while i < len(p):
            d += {"(": 1, ")": -1}.get(p[i], 0)
            if d == 0:
                break
            i += 1
        p = p[i + 1:]
    return p


P = pali_index()
ARG = sys.argv[1] if len(sys.argv) > 1 else str(HERE / "out-pi1")
TAG = ("-" + sys.argv[2]) if len(sys.argv) > 2 else ("-" + pathlib.Path(ARG).name if len(sys.argv) > 1 else "")
if pathlib.Path(ARG).is_dir():
    blocks = [(i, t) for _, bl, _ in load(pathlib.Path(ARG)) for i, t in bl]
else:
    _t = pathlib.Path(ARG).read_text(encoding="utf-8").split("\n---\n", 1)[1]
    _t = re.sub(r"(?m)^\[\^[fd]\d+\]: .*$", "", _t); _t = re.sub(r"(?m)^!\[\[.*\]\]$", "", _t)
    _t = re.sub(r"\[\^[fd]\d+\]", "", _t).replace(" ↩️", "").replace("↩️", "")
    blocks = [(m.group(2), m.group(1)) for m in re.finditer(r"(?ms)(?:^|\n\n)((?:(?!\n\n).)*?) \^([\w-]+)[ \t]*$", _t)]
    print("track blocks", len(blocks))
out, tot, kept = [], collections.Counter(), collections.Counter()
for f in rules.FAMILIES:
    if not f.subs:
        continue
    seen = set()
    for rx, rep in f.subs:
        core = relax(rx.pattern)
        if len(nfc(core)) < 3 or core in seen:
            continue
        seen.add(core)
        try:
            c = re.compile(core)
        except re.error:
            continue
        for i, t in blocks:
            pc = f.pali.count(P.get(i, ""))
            if not pc:
                continue
            for m in c.finditer(t):
                if rx.match(t, m.start()):           # the family's own pattern matches here: left by count / verdict
                    kept[f.key] += 1
                    continue
                nxt = nfc(t[m.end():m.end() + 6])
                prv = nfc(t[max(0, m.start() - 1):m.start()])
                v = (f.res or {}).get(i, ("", ""))[0]
                ctx = nfc(t[max(0, m.start() - 40):m.end() + 40]).replace("\n", " ")
                out.append(f"{f.key}\t^{i}\tPāli {pc}\t{v or '-'}\t«{nfc(m.group())}» + «{nxt}»\t…{ctx}…")
                tot[f.key] += 1
hdr = [f"# {sum(tot.values())} hits in {len(tot)} families: relaxed pattern matches where the family's own does not (a boundary: emphatic, truncated, compound), in blocks whose Pāli has the term; {sum(kept.values())} more where the family's own pattern matches but the counts / verdicts left it (read in Phase A)"] + [f"# {k}: {v}" for k, v in tot.most_common()]
(HERE / f"leftover2-{LG}{TAG}.txt").write_text("\n".join(hdr + out) + "\n", encoding="utf-8")
print(hdr[0]); print("\n".join(hdr[1:25]))
