"""Read-only check of Hindi pi-3 main + subtitle copy (2026-12-08). Writes only into this folder.
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/hi-upload/pi-3-check/check.py"""
import re, subprocess, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent
R = H.parents[4]
sys.path.insert(0, str(R / "0-INBOX/temp/pipeline/pi-2-subtitle-markers"))
import make_subtitle_copy as MS  # noqa: E402

D = "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma"
M, S = f"{D}/pi-3-hindi-plain.md", f"{D}/pi-3-hindi-plain-subtitle.md"
rd = lambda p: (R / p).read_bytes().decode("utf-8").replace("\r\n", "\n")
head = lambda p: subprocess.run(["git", "show", f"HEAD:{p}"], capture_output=True, cwd=R).stdout.decode("utf-8").replace("\r\n", "\n")
out = open(H / "report.txt", "w", encoding="utf-8")
P = lambda *a: print(*a, file=out)


def split(t):
    m = re.match(r"---\n(.*?\n)---\n", t, re.S)
    return m.group(1), t[m.end():]


def fm(t):
    d = {}
    for l in split(t)[0].split("\n"):
        m = re.match(r"([A-Za-z_]+):\s?(.*)", l)
        if m:
            d[m.group(1)] = m.group(2)
    return d


ID = re.compile(r" \^([A-Za-z0-9]+(?:-[A-Za-z0-9]+)*)\s*$")


def blocks(body):
    """id -> text (paragraph ending with ^id, transclusions removed)."""
    out = {}
    for p in body.split("\n\n"):
        q = "\n".join(l for l in p.strip("\n").split("\n") if not l.startswith("![["))
        m = ID.search(q)
        if m:
            out[m.group(1)] = q
    return out


FN, DN = re.compile(r"\[\^f\d+\]"), re.compile(r"\[\^d\d+\]")
plain = lambda s: re.sub(r"\s+", " ", DN.sub("", FN.sub("", s)).replace("↩️", "")).strip()
old, new = rd_old, rd_new = head(M), rd(M)

# ---------- 1. frontmatter
fo, fn = fm(old), fm(new)
P("== 1. main text vs HEAD")
P("frontmatter fields changed:", [k for k in fn if fo.get(k) != fn[k]], "added:", [k for k in fn if k not in fo], "removed:", [k for k in fo if k not in fn])
for k in fn:
    if fo.get(k) != fn[k] and k != "revised":
        P(f"  {k}: {fo.get(k)!r} -> {fn[k]!r}")
bo, bn = blocks(split(old)[1]), blocks(split(new)[1])
P("blocks HEAD", len(bo), "now", len(bn), "same ids in order", list(bo) == list(bn))
heads = [b for b in bn if bn[b].startswith("#")]
hch = [b for b in heads if bo.get(b) != bn[b]]
P("headings", len(heads), "changed", len(hch))
txt = [b for b in bn if not bn[b].startswith("#")]
ch = [b for b in txt if bo.get(b) != bn[b]]
wch = [b for b in txt if plain(bo.get(b, "")) != plain(bn[b])]
mk = [b for b in txt if bo.get(b, "").count("↩️") != bn[b].count("↩️")]
lines = [b for b in txt if bo.get(b, "").count("\n") != bn[b].count("\n")]
P("text blocks", len(txt), "changed", len(ch), "| wording changed (markers stripped)", len(wch),
  "| unchanged wording", len(txt) - len(wch))
P("↩️ count per block differs:", len(mk), mk[:10], "| total ↩️ HEAD", sum(bo[b].count("↩️") for b in bo), "now", sum(bn[b].count("↩️") for b in bn))
P("line count per block differs:", len(lines), lines[:10])
fnm = sum(len(FN.findall(bn[b])) for b in bn); dnm = sum(len(DN.findall(bn[b])) for b in bn)
P("footnote markers in text: HEAD", sum(len(FN.findall(bo[b])) for b in bo), "now", fnm, "in", len([b for b in bn if FN.search(bn[b])]), "blocks")
P("durchen markers in text: HEAD", sum(len(DN.findall(bo[b])) for b in bo), "now", dnm, [(b, DN.findall(bn[b])) for b in bn if DN.search(bn[b])])
P("footnote definitions now", len(re.findall(r"(?m)^\[\^f\d+\]: ", new)), "HEAD", len(re.findall(r"(?m)^\[\^f\d+\]: ", old)))
P("durchen definitions now", len(re.findall(r"(?m)^\[\^d\d+\]: ", new)), "HEAD", len(re.findall(r"(?m)^\[\^d\d+\]: ", old)))
for l in re.findall(r"(?m)^\[\^d\d+\]: .*$", new):
    P("  ", l)
# term counts
for w in ["परिघटना", "धम्म", "तत्व", "धातु", "समूह", "स्कन्ध", "इंद्रिय-क्षेत्र", "आयतन", "शामिल", "वर्गीकृत", "बाहर", "अवर्गीकृत",
          "क्षमता", "इन्द्रिय", "मन ", "चित्त", "पूर्ण रूप से जागृत", "सम्यक्सम्बुद्ध", "सूची", "मूल सूची", "कर्म", "कम्म", "—", "–"]:
    P(f"  term {w!r}: HEAD {split(old)[1].count(w)} now {split(new)[1].count(w)}")
# line numbers of a few examples
nl = new.split("\n")
lineno = lambda b: next(i + 1 for i, l in enumerate(nl) if re.search(rf" \^{re.escape(b)}\s*$", l))
P("\nexamples (line in current main file):")
for b in ["T-1", "3-0", "3-1", "3-2", "3-5", "3-1-1-0"] + wch[50:52] + [b for b in bn if DN.search(bn[b])][:2] + ["3-518"]:
    P(f"  L{lineno(b)} ^{b}\n    HEAD: {bo.get(b, '')[:260]}\n    NOW : {bn[b][:260]}")
P("unchanged-wording text blocks:", [b for b in txt if b not in wch][:40])

# ---------- 2. subtitle copy
P("\n== 2. subtitle copy")
with tempfile.TemporaryDirectory() as tmp:
    lf = Path(tmp) / "main-lf.md"
    lf.write_bytes(new.encode("utf-8"))
    rebuilt = MS.body(lf, "1-SOURCES/Text/pi-3-subtitle.md")
(H / "rebuilt-subtitle-body.md").write_text(rebuilt, encoding="utf-8", newline="\n")
scur = rd(S)
sfm, sbody = split(scur)
sq = lambda s: re.sub(r"\n{2,}", "\n\n", s.strip("\n"))
P("body identical (exact, after stripping outer blank lines):", sq(rebuilt) == sq(sbody), "| byte-exact:", rebuilt == sbody.lstrip("\n"))
pr, ps = MS.pieces(rebuilt), MS.pieces(sbody)
P("pieces rebuilt", len(pr), "current", len(ps), "same ids", [i for i, _ in pr] == [i for i, _ in ps])
diff = [(a, b) for a, b in zip(pr, ps) if a != b]
P("pieces differing:", len(diff))
for (i, a), (j, b) in diff[:8]:
    P(f"  {i} / {j}\n    from main: {a[:240]}\n    subtitle : {b[:240]}")
# non-piece parts (headings, footnote defs)
P("footnote defs subtitle", len(re.findall(r"(?m)^\[\^f\d+\]: ", sbody)), "durchen defs", len(re.findall(r"(?m)^\[\^d\d+\]: ", sbody)))
P("transclusion lines rebuilt", rebuilt.count("![["), "subtitle", sbody.count("![["))
ra, sa = sq(rebuilt).split("\n"), sq(sbody).split("\n")
P("lines rebuilt", len(ra), "subtitle", len(sa), "lines differing (zip)", sum(x != y for x, y in zip(ra, sa)))
# subtitle vs its HEAD: was it rebuilt?
sh = head(S)
psh = MS.pieces(split(sh)[1])
P("subtitle HEAD pieces", len(psh), "pieces changed vs HEAD", sum(a != b for a, b in zip(psh, ps)), "ids same", [i for i, _ in psh] == [i for i, _ in ps])
# frontmatter compare
fs, fsh = fm(scur), fm(sh)
P("\nsubtitle frontmatter vs main frontmatter:")
for k in sorted(set(fs) | set(fn)):
    if fs.get(k) != fn.get(k):
        P(f"  {k}: main={fn.get(k, '<absent>')[:200]!r} | subtitle={fs.get(k, '<absent>')[:200]!r}")
P("\nsubtitle frontmatter fields changed vs its HEAD:")
for k in sorted(set(fs) | set(fsh)):
    if fs.get(k) != fsh.get(k):
        P(f"  {k}: HEAD={fsh.get(k, '<absent>')[:200]!r} | now={fs.get(k, '<absent>')[:200]!r}")
out.close()
