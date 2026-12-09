"""Second pass of the approved standard terms on the pi-4 Vietnamese plain rails chapters (2026-12-05).

Brief: ../../vi-standard-terms/second-pass-brief.md (cross-book audit items, the 0-occurrence scan, the wording review (a)
items for pi-4: A8, A10). Edits AI_translation/vietnamese/pi-4-vietnamese-plain-rails_split_chapters/*.md; non-empty line i
of a part is aligned with non-empty line i of AI_translation/pali/pi-4_split_chapters/<part>.md.
- The chapter files are copied ONCE to backup-pre-second-pass/ and every run starts from that backup (rerunnable).
- A rule fires only on a line whose aligned Pāli (variant brackets stripped) matches its Pāli gate; longest old string
  first; text inside [...] (variant readings, notes) and the block ID are never touched.
- Every changed line is asserted: same dash count, block IDs, heading level, brackets, ellipsis count; same line count.
- Logs: second-pass-log.tsv (rule, file, line, old, new, count); before/after lines to the file given by --lines.

usage: python -I -X utf8 -B second_pass_vi.py [--dry] [--lines <file.tsv>]
"""
import os, re, shutil, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
PDIR = os.path.join(ROOT, "AI_translation", "pali", "pi-4_split_chapters")
VDIR = os.path.join(ROOT, "AI_translation", "vietnamese", "pi-4-vietnamese-plain-rails_split_chapters")
BAK = os.path.join(HERE, "backup-pre-second-pass")
PARTS = ["preamble", "1-matika", "2-ekakapuggalapannatti", "3-dukapuggalapannatti", "4-tikapuggalapannatti",
         "5-catukkapuggalapannatti", "6-pancakapuggalapannatti", "7-chakkapuggalapannatti", "8-sattakapuggalapannatti",
         "9-atthakapuggalapannatti", "10-navakapuggalapannatti", "11-dasakapuggalapannatti"]

R = []  # (rid, pali gate regex, old, new, rx)


def r(rid, pali, old, new, rx=False):
    R.append((rid, pali, old, new, rx))


# ------------------------------------------------------------------ cross-book audit items (brief "Apply")
# nimitta «tướng» (nimittaggāhī in the sense-restraint formula)
r("nimitta", r"nimitt", "dấu hiệu tổng quát", "tướng chung")
r("nimitta", r"nimitt", "dấu hiệu", "tướng")
# kammaññatā «thích dụng» (kammaniye in the knowledge formula)
r("kammannata", r"kammaniy|kammañ", "không dễ vận dụng", "không thích dụng")
r("kammannata", r"kammaniy|kammañ", "dễ vận dụng", "thích dụng")
# santuṭṭhitā «tri túc» (as the live pi-1 and pi-2 text of the same clauses: «sự không tri túc», «là tri túc»)
r("santutthita", r"asantuṭṭhit", "sự không biết đủ", "sự không tri túc")
r("santutthita", r"(?<!a)santuṭṭhit", "là sự biết đủ", "là tri túc")
r("santutthita", r"santuṭṭho", "biết đủ", "tri túc")

# ------------------------------------------------------------------ 0-occurrence scan (list lemmas, term absent)
r("gilanapaccayabhesajja", r"gilānap+accayabhesajj", "thuốc men và vật dụng chữa bệnh", "y dược")
r("abyapada", r"abyāpāde", "người khác không có sân độc", "người khác vô sân độc")
r("dhammadesana", r"dhammadesanā", "việc thuyết giảng Giáo Pháp", "việc thuyết pháp")

# ------------------------------------------------------------------ wording review (a) items for pi-4
r("A8-pariyutthana", r"pariyuṭṭhān", r"triền của (dục ái|phẫn nhuế|mạn|kiến|hoài nghi|hữu ái|vô minh)",
  r"\1 triền", True)
for _o, _n in (("bằng nhãn", "bằng mắt"), ("bằng nhĩ", "bằng tai"), ("bằng tỷ", "bằng mũi"), ("bằng thiệt", "bằng lưỡi")):
    r("A10-indriya-plain", r"cakkhunā rūpaṃ disvā", _o, _n)


# ------------------------------------------------------------------ engine (as standard_rules_vi.py)
LOOK = re.compile(r"\(\?<?[=!](?:[^()]|\([^()]*\))*\)")
ID = re.compile(r"\^([0-9A-Za-z-]+)\s*$")
BRK = re.compile(r"(\[[^\]]*\])")
BID = re.compile(r"(\s*\^[\w-]+\s*)$")


def compiled():
    seen, out = set(), []
    for rid, p, o, n, rx in R:
        vs = [(o, n)]
        if o and o[0].islower() and o[0].upper() != o[0] and n[:1].isalpha():
            vs.append((o[0].upper() + o[1:], n[0].upper() + n[1:]))
        for o2, n2 in vs:
            if (p, o2) in seen or o2 == n2:
                continue
            seen.add((p, o2))
            pat = re.compile(r"(?<!\w)(?:" + (o2 if rx else re.escape(o2)) + r")(?!\w)")
            out.append((rid, re.compile(p, re.I), pat, n2, rx, o2))
    out.sort(key=lambda t: -(len(LOOK.sub("", t[5])) if t[4] else len(t[5])))
    return out


def apply(pali, vi, rules, log):
    pg = BRK.sub(" ", pali)
    m = BID.search(vi)
    tail = m.group(1) if m else ""
    body = vi[: len(vi) - len(tail)] if tail else vi
    parts = BRK.split(body)
    for rid, pr, pat, new, rx, old in rules:
        if not pr.search(pg):
            continue
        for i in range(0, len(parts), 2):  # even = outside brackets
            s = parts[i]
            if not pat.search(s):
                continue
            s2, k = pat.subn(new if rx else new.replace("\\", "\\\\"), s)
            if k and s2 != s:
                log.append((rid, old, new, k))
                parts[i] = s2
    return "".join(parts) + tail


def ensure_backup():
    os.makedirs(BAK, exist_ok=True)
    for p in PARTS:
        dst = os.path.join(BAK, p + ".md")
        if not os.path.exists(dst):
            shutil.copyfile(os.path.join(VDIR, p + ".md"), dst)


def write_retry(path, data, tries=40):
    """Windows: a file held open by Obsidian or a sync client can be locked for a moment; retry"""
    for k in range(tries):
        try:
            with open(path, "w", encoding="utf-8", newline="\n") as fo:
                fo.write(data)
            return
        except OSError:  # PermissionError, or Errno 22 while another process holds the file
            if k == tries - 1:
                raise
            time.sleep(0.5)


def dashes(t):
    return t.count("—") + t.count("–")


def main(dry, lines_out):
    ensure_backup()
    comp = compiled()
    log, before_after = [], []
    tot_l = tot_r = 0
    for part in PARTS:
        text = open(os.path.join(BAK, part + ".md"), encoding="utf-8").read()
        assert "\r" not in text and not text.startswith("﻿"), part
        pl = [l for l in open(os.path.join(PDIR, part + ".md"), encoding="utf-8-sig").read().splitlines() if l.strip()]
        vl = text.split("\n")
        idx = [k for k, l in enumerate(vl) if l.strip()]
        assert len(idx) == len(pl), (part, len(idx), len(pl))
        nl = nr = 0
        for j, k in enumerate(idx):
            e0 = vl[k]
            lg = []
            e = apply(pl[j], e0, comp, lg)
            if e == e0:
                continue
            assert dashes(e) == dashes(e0), (part, k, "dash count changed", e)
            assert ID.findall(e) == ID.findall(e0), (part, k, "block id")
            assert re.match(r"#*", e).group(0) == re.match(r"#*", e0).group(0), (part, k, "heading")
            assert BRK.findall(e) == BRK.findall(e0), (part, k, "brackets")
            assert e.count("…") == e0.count("…"), (part, k, "ellipsis count")
            vl[k] = e
            nl += 1
            nr += sum(x[3] for x in lg)
            for rid, old, new, cnt in lg:
                log.append((rid, part, k + 1, old, new, cnt))
            before_after.append((part, k + 1, (ID.findall(e0) or [""])[0], e0, e))
        out = "\n".join(vl)
        assert out.count("\n") == text.count("\n"), part
        tot_l += nl
        tot_r += nr
        print(f"{part}: lines changed {nl}, replacements {nr}")
        if not dry:
            write_retry(os.path.join(VDIR, part + ".md"), out)
        elif os.environ.get("SP_OUT"):
            os.makedirs(os.environ["SP_OUT"], exist_ok=True)
            with open(os.path.join(os.environ["SP_OUT"], part + ".md"), "w", encoding="utf-8", newline="\n") as fo:
                fo.write(out)
    print(f"total: lines changed {tot_l}, replacements {tot_r}")
    per = {}
    for rid, part, ln, old, new, cnt in log:
        per.setdefault(rid, [0, 0])
        per[rid][1] += cnt
    for rid in per:
        per[rid][0] = len({(p, l) for (x, p, l, *_ ) in log if x == rid})
    for rid, (a, b) in sorted(per.items()):
        print(f"  {rid}: lines {a}, replacements {b}")
    if lines_out:
        with open(lines_out, "w", encoding="utf-8", newline="\n") as fo:
            for x in before_after:
                fo.write("\t".join(map(str, x)) + "\n")
    if not dry:
        with open(os.path.join(HERE, "second-pass-log.tsv"), "w", encoding="utf-8", newline="\n") as fo:
            fo.write("rule\tfile\tline\told\tnew\tcount\n")
            for x in log:
                fo.write("\t".join(map(str, x)) + "\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    main("--dry" in a, a[a.index("--lines") + 1] if "--lines" in a else None)
