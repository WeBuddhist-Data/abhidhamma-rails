"""Checks for the standard-terms pass on pi-4 Vietnamese plain rails (read only; copied from pi-3's).

Per chapter: number of variant-reading brackets (any [...] holding an edition siglum or «?») and of all [...];
then identical Pāli -> identical Vietnamese, with the grouping of ../../pi-2-vi-ai/find_divergences_vi.py (copied
here so that no pi-2 file is imported): a1-a4 inside pi-4 (segments, lines, clauses, items) and, against the live
pi-1, pi-2 and pi-3 text, b1-b4 (pi-4 strings whose Pāli is identical to a pi-1 / pi-2 / pi-3 string but whose
Vietnamese is not one of that book's forms). The pi-1, pi-2 and pi-3 folders are only read.

usage: python -I -X utf8 -B checks_standard_vi.py [vietnamese_split_dir] [--out report.md]
       (default dir: the live pi-4 rails folder)
"""
import collections, difflib, os, re, sys, unicodedata

ROOT = r"D:\Work\OpenPecha\abhidhamma-rails"
AI = os.path.join(ROOT, "AI_translation")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
OUT = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else None
if OUT in args:
    args.remove(OUT)
VDIR4 = args[0] if args else os.path.join(AI, "vietnamese", "pi-4-vietnamese-plain-rails_split_chapters")
PARTS = ["preamble", "1-matika", "2-ekakapuggalapannatti", "3-dukapuggalapannatti", "4-tikapuggalapannatti",
         "5-catukkapuggalapannatti", "6-pancakapuggalapannatti", "7-chakkapuggalapannatti", "8-sattakapuggalapannatti",
         "9-atthakapuggalapannatti", "10-navakapuggalapannatti", "11-dasakapuggalapannatti"]
SIG = re.compile(r"\[[^\]]*(?:Sī\.|Syā\.|Ka\.|Kaṃ\.|Pī\.|Bahūsu|bahūsu|Sabbattha|nhiều ấn bản|nhiều bản|\?)[^\]]*\]")
ALLB = re.compile(r"\[[^\]]*\]")
ID = re.compile(r"\^([0-9A-Za-z-]+)\s*$")
BID = re.compile(r"\s*\^[\w-]+\s*$")
VAR = re.compile(r"\s*\[[^\]]*\]")
SPLIT = re.compile(r"(?<=[?.;:!])\s+")
SPLIT_ITEM_P = re.compile(r"(?<=[?.;:,])\s+|\s+[–—]\s+|…pe…\s*")
SPLIT_ITEM_V = re.compile(r"(?<=[?.;:,])\s+|\s+[–—]\s+|…\s*")


def norm(s):
    s = unicodedata.normalize("NFC", s)
    s = BID.sub("", s)
    s = VAR.sub("", s)
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"\s+([,.;:?!…])", r"\1", s)


def vnorm(s):
    return norm(s).rstrip(".?;:,! ")


def lines(path):
    return [l for l in open(path, encoding="utf-8-sig").read().splitlines() if l.strip()]


def segments(pdir, vdir, part):
    p, v = lines(os.path.join(pdir, part + ".md")), lines(os.path.join(vdir, part + ".md"))
    assert len(p) == len(v), (vdir, part, len(p), len(v))
    out, bp, bv = [], [], []
    for a, b in zip(p, v):
        bp.append(a)
        bv.append(b)
        m = ID.search(a)
        if m:
            out.append((m.group(1), bp, bv))
            bp, bv = [], []
    return out


def collect(book, pdir, vdir, parts):
    seg, line, clause, item = (collections.defaultdict(lambda: collections.defaultdict(list)) for _ in range(4))
    for part in parts:
        for sid, ps, vs in segments(pdir, vdir, part):
            loc = f"{book}:{part.split('-')[0]}:{sid}"
            seg[" / ".join(norm(x) for x in ps)][" / ".join(norm(x) for x in vs)].append(loc)
            for p, v in zip(ps, vs):
                np_, nv = norm(p), norm(v)
                line[np_][nv].append(loc)
                if p.startswith("#"):
                    continue
                cp = [c for c in SPLIT.split(np_) if c]
                cv = [c for c in SPLIT.split(nv) if c]
                if len(cp) == len(cv) and len(cp) > 1:
                    for a, b in zip(cp, cv):
                        clause[a][vnorm(b)].append(loc)
                ip = [c for c in SPLIT_ITEM_P.split(np_) if c]
                iv = [c for c in SPLIT_ITEM_V.split(nv) if c]
                if len(ip) == len(iv) and len(ip) > 1:
                    for a, b in zip(ip, iv):
                        item[a.rstrip(",.;:?")][vnorm(b)].append(loc)
    return seg, line, clause, item


def diff(a, b):
    ta, tb = a.split(), b.split()
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        if op != "equal":
            out.append(f"«{' '.join(ta[i1:i2])}» → «{' '.join(tb[j1:j2])}»")
    return "; ".join(out)


def report(groups, title, minlen=0, cross_only=False):
    out, n = [f"## {title}", ""], 0
    for k, v in sorted(groups.items(), key=lambda kv: -sum(len(x) for x in kv[1].values())):
        if len(v) < 2 or len(k) < minlen or len({vnorm(x) for x in v}) < 2:
            continue
        if cross_only and len({l.split(':')[1] for locs in v.values() for l in locs}) < 2:
            continue
        n += 1
        ranked = sorted(v.items(), key=lambda kv: -len(kv[1]))
        out.append(f"### {k[:300]}")
        for r, locs in ranked:
            d = "" if r == ranked[0][0] else f"  ⟨{diff(ranked[0][0], r)[:300]}⟩"
            out.append(f"- [{len(locs)}] ({', '.join(locs[:4])}) :: {r[:300]}{d}")
        out.append("")
    return out, n


def report_b(g3, g1, title, minlen=0):
    out, n = [f"## {title}", ""], 0
    for k, v in sorted(g3.items(), key=lambda kv: -sum(len(x) for x in kv[1].values())):
        if k not in g1 or len(k) < minlen:
            continue
        forms = {vnorm(x) for x in g1[k]}
        bad = [(r, locs) for r, locs in v.items() if vnorm(r) not in forms]
        if not bad:
            continue
        n += 1
        top = sorted(g1[k].items(), key=lambda kv: -len(kv[1]))[0]
        out.append(f"### {k[:300]}")
        out.append(f"- other [{len(top[1])}] ({', '.join(top[1][:3])}) :: {top[0][:300]}")
        for r, locs in bad:
            out.append(f"- pi-4 [{len(locs)}] ({', '.join(locs[:4])}) :: {r[:300]}  ⟨{diff(top[0], r)[:300]}⟩")
        out.append("")
    return out, n


def book_parts(b):
    pd = os.path.join(AI, "pali", f"pi-{b}_split_chapters")
    vd = os.path.join(AI, "vietnamese", f"pi-{b}-vietnamese-plain-rails_split_chapters")
    parts = sorted(f[:-3] for f in os.listdir(vd) if f.endswith(".md") and os.path.exists(os.path.join(pd, f)))
    return pd, vd, parts


tot = 0
for part in PARTS:
    t = open(os.path.join(VDIR4, part + ".md"), encoding="utf-8-sig").read()
    n = len(SIG.findall(t))
    tot += n
    print(f"brackets {part}: {n} (all [..]: {len(ALLB.findall(t))})")
print("brackets total:", tot)
P4 = os.path.join(AI, "pali", "pi-4_split_chapters")
s3, l3, c3, i3 = collect("p4", P4, VDIR4, PARTS)
rep = []
a = []
for g, t, ml, co in ((s3, "a1 segments", 0, False), (l3, "a2 lines", 12, False), (c3, "a3 clauses", 12, False),
                     (i3, "a4 items", 8, True)):
    o, n = report(g, t, ml, co)
    rep += o
    a.append(n)
res = []
for b in "123":
    pd, vd, parts = book_parts(b)
    s1, l1, c1, i1 = collect(f"p{b}", pd, vd, parts)
    for g3, g1, t, ml in ((s3, s1, f"b1 segments vs pi-{b}", 0), (l3, l1, f"b2 lines vs pi-{b}", 12),
                          (c3, c1, f"b3 clauses vs pi-{b}", 12), (i3, i1, f"b4 items vs pi-{b}", 8)):
        o, n = report_b(g3, g1, t, ml)
        rep += o
        res.append(n)
print("divergence groups inside pi-4: a1 %d, a2 %d, a3 %d, a4 %d" % tuple(a))
print("against pi-1: b1 %d, b2 %d, b3 %d, b4 %d | against pi-2: b1 %d, b2 %d, b3 %d, b4 %d | against pi-3: b1 %d, b2 %d, b3 %d, b4 %d" % tuple(res))
if OUT:
    open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(rep) + "\n")
