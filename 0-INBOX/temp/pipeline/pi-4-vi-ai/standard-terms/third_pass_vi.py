"""Third pass of the standard terms on the pi-4 Vietnamese plain rails chapters: the user's decisions of 2026-12-05
(vi-standard-terms/APPROVED.md, last section; brief ../../vi-standard-terms/third-pass-brief.md).

A1 niddesa «xiển minh» («### Phần xiển minh», closing labels «Xiển minh phân loại theo nhóm …»); A2 uddesa «xiển thuật»
(«Phần xiển thuật theo nhóm …», as pi-6 «Phần xiển thuật»); A4 anuseti «tiềm ẩn» (the anger similes, was «âm ỉ»);
chanda: acchandikā / chandikā «không có ý muốn» / «có ý muốn», as pi-5 and pi-2 (coordinator 2026-12-05).
A3: nothing to change in the text: Ekakaṃ … Dasakaṃ, ekaka … dasaka puggala are the persons' number series and keep
«nhóm một … nhóm mười»; the only mātikā-style duka (khuddakavibhaṅga dukaniddesa) is inside a variant note (variants.tsv d24).
Same engine as ../../pi-2-vi-ai/standard-terms/third_pass_vi.py. Edits
AI_translation/vietnamese/pi-4-vietnamese-plain-rails_split_chapters/*.md; non-empty line i of a part is aligned with
non-empty line i of AI_translation/pali/pi-4_split_chapters/<part>.md.
- The chapter files are copied ONCE to backup-pre-third-pass/ and every run starts from that backup (rerunnable).
- A rule fires only on a line whose aligned Pāli (variant brackets stripped) matches its Pāli gate; longest old string
  first; text inside [...] (variant readings, notes) and the block ID are never touched.
- Every changed line is asserted: same dash count, block IDs, heading level, brackets, ellipsis count; same line count.
- Logs: third-pass-log.tsv (rule, file, line, old, new, count); before/after lines to the file given by --lines.

usage: python -I -X utf8 -B third_pass_vi.py [--dry] [--lines <file.tsv>]
"""
import os, re, shutil, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
PDIR = os.path.join(ROOT, "AI_translation", "pali", "pi-4_split_chapters")
VDIR = os.path.join(ROOT, "AI_translation", "vietnamese", "pi-4-vietnamese-plain-rails_split_chapters")
BAK = os.path.join(HERE, "backup-pre-third-pass")
LOGNAME = "third-pass-log.tsv"
PARTS = ["preamble", "1-matika", "2-ekakapuggalapannatti", "3-dukapuggalapannatti", "4-tikapuggalapannatti",
         "5-catukkapuggalapannatti", "6-pancakapuggalapannatti", "7-chakkapuggalapannatti", "8-sattakapuggalapannatti",
         "9-atthakapuggalapannatti", "10-navakapuggalapannatti", "11-dasakapuggalapannatti"]

R = []  # (rid, pali gate regex, old, new, rx)
BR = []  # (rid, pali gate regex, old bracket, new bracket): none in pi-4


def r(rid, pali, old, new, rx=False):
    R.append((rid, pali, old, new, rx))


# A1 niddesa «xiển minh»: «### Phần giải thích» (Niddeso) and the closing labels «Giải thích phân loại theo nhóm ….»
r("A1-niddesa", r"niddeso", "giải thích", "xiển minh")
# A2 uddesa «xiển thuật»: «#### Phần nêu đề mục theo nhóm …» (Ekakauddeso … Dasakauddeso)
r("A2-uddesa", r"uddeso", "Phần nêu đề mục", "Phần xiển thuật")
# A4 anuseti «tiềm ẩn» (kodho … ciraṃ dīgharattaṃ anuseti)
r("A4-anuseti", r"anuseti", "âm ỉ", "tiềm ẩn")
# acchandikā / chandikā: plain «ý muốn» (as pi-5, pi-2)
r("C-chanda", r"acchandikā", "không có dục", "không có ý muốn")
r("C-chanda", r"(?<![a-zāīū])chandikā", "có dục", "có ý muốn")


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
            for rid, pg, ob, nb in BR:
                if re.search(pg, pl[j]) and ob in e:
                    e = e.replace(ob, nb)
                    lg.append((rid, ob, nb, 1))
            if e == e0:
                continue
            assert dashes(e) == dashes(e0), (part, k, "dash count changed", e)
            assert ID.findall(e) == ID.findall(e0), (part, k, "block id")
            assert re.match(r"#*", e).group(0) == re.match(r"#*", e0).group(0), (part, k, "heading")
            okb = {nb: ob for _, _, ob, nb in BR}
            assert [okb.get(b, b) for b in BRK.findall(e)] == BRK.findall(e0), (part, k, "brackets")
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
        with open(os.path.join(HERE, LOGNAME), "w", encoding="utf-8", newline="\n") as fo:
            fo.write("rule\tfile\tline\told\tnew\tcount\n")
            for x in log:
                fo.write("\t".join(map(str, x)) + "\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    main("--dry" in a, a[a.index("--lines") + 1] if "--lines" in a else None)
