"""Third pass of the standard terms on the pi-2 Vietnamese plain rails chapters: the user's decisions of 2026-12-05
(vi-standard-terms/APPROVED.md, last section; brief ../../vi-standard-terms/third-pass-brief.md).

A1 niddesa «xiển minh» (headings and closing labels); A3 «tam đề» for the matrix triads (kusalattika, Tikādidassanavāra)
and «nhóm một … nhóm mười» for the number series (the mātikā headings of the ñāṇa and minor-topics chapters, which read
«Mẫu đề bộ một / nhị đề / tam đề / bộ bốn …»); A4 anuseti «tiềm ẩn»; A5 paññatti «chế định»; A7 ariya aṭṭhaṅgika magga
«bát chi thánh đạo» (the bare aṭṭhaṅgiko maggo keeps «bát chi đạo»); C chanda «ý muốn» in the wording-review B1 lines
(chandaṃ janeti formula and its definition, (an)nikkhittachandatā); the remark bracket at ^2-619 (not a variant).
Same engine as second_pass_vi.py. Edits AI_translation/vietnamese/pi-2-vietnamese-plain-rails_split_chapters/*.md;
non-empty line i of a part is aligned with non-empty line i of AI_translation/pali/pi-2_split_chapters/<part>.md.
- The chapter files are copied ONCE to backup-pre-third-pass/ and every run starts from that backup (rerunnable).
- A rule fires only on a line whose aligned Pāli (variant brackets stripped) matches its Pāli gate; longest old string
  first; text inside [...] (variant readings, notes) and the block ID are never touched, except the brackets listed in BR.
- Every changed line is asserted: same dash count, block IDs, heading level, brackets (BR excepted), ellipsis count.
- Logs: third-pass-log.tsv (rule, file, line, old, new, count); before/after lines to the file given by --lines.

usage: python -I -X utf8 -B third_pass_vi.py [--dry] [--lines <file.tsv>]
"""
import os, re, shutil, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
PDIR = os.path.join(ROOT, "AI_translation", "pali", "pi-2_split_chapters")
VDIR = os.path.join(ROOT, "AI_translation", "vietnamese", "pi-2-vietnamese-plain-rails_split_chapters")
BAK = os.path.join(HERE, "backup-pre-third-pass")
LOGNAME = "third-pass-log.tsv"
PARTS = ["preamble", "1-khandhavibhango", "2-ayatanavibhango", "3-dhatuvibhango", "4-saccavibhango",
         "5-indriyavibhango", "6-paticcasamuppadavibhango", "7-satipatthanavibhango", "8-sammappadhanavibhango",
         "9-iddhipadavibhango", "10-bojjhangavibhango", "11-maggangavibhango", "12-jhanavibhango",
         "13-appamannavibhango", "14-sikkhapadavibhango", "15-patisambhidavibhango", "16-nanavibhango",
         "17-khuddakavatthuvibhango", "18-dhammahadayavibhango"]

R = []  # (rid, pali gate regex, old, new, rx)
BR = []  # (rid, pali gate regex, old bracket, new bracket): non-variant brackets changed whole


def r(rid, pali, old, new, rx=False):
    R.append((rid, pali, old, new, rx))


# A1 niddesa «xiển minh»: headings «Giải thích …» and the closing labels «Giải thích ….» (the Pāli line has niddeso)
r("A1-niddesa", r"niddeso", "giải thích", "xiển minh")
# A3: number series (ekaka … dasaka mātikā of the ñāṇa and minor-topics chapters) «nhóm một … nhóm mười»
for _p, _n in (("Ekaka", "một"), ("Duka", "hai"), ("Tika", "ba"), ("Catukka", "bốn"), ("Pañcaka", "năm"),
               ("Chakka", "sáu"), ("Sattaka", "bảy"), ("Aṭṭhaka", "tám"), ("Navaka", "chín"), ("Dasaka", "mười")):
    r("A3-number-series", r"^#+ " + _p + r"mātikā", r"Mẫu đề (?:bộ " + _n + r"|nhị đề|tam đề)", "Mẫu đề nhóm " + _n, True)
# A3: the matrix triads «tam đề»
r("A3-tika", r"kusalattike", "bộ ba về thiện", "tam đề về thiện")
r("A3-tika", r"sabbepi tikā", "các bộ ba", "các tam đề")
r("A3-tika", r"Tikādidassanavāro", "các bộ ba và các bộ khác", "các tam đề và các đề khác")
# A4 anuseti «tiềm ẩn»
r("A4-anuseti", r"anuseti", "nằm sẵn", "tiềm ẩn")
# A5 paññatti «chế định» (yāya niruttiyā tesaṃ dhammānaṃ paññatti hoti)
r("A5-pannatti", r"paññatti", "sự gọi tên", "sự chế định")
# A7 ariya aṭṭhaṅgika magga «bát chi thánh đạo»
r("A7-atthangika", r"ariyo aṭṭhaṅgiko", "bát chi đạo thánh", "bát chi thánh đạo")
r("A7-atthangika", r"ariyo aṭṭhaṅgiko", "thánh đạo gồm tám chi phần", "bát chi thánh đạo")
# C chanda «ý muốn» in plain narrative (wording-review B1): the sammappadhāna / iddhipāda formula, its definition, and
# (an)nikkhittachandatā; the term «dục» stays (dục định, dục như ý túc, lấy dục làm trưởng, the iddhipāda definitions)
r("C-chanda", r"chandaṃ janet", "khởi lên dục", "khởi lên ý muốn")
r("C-chanda", r"Chandaṃ janetīti", "dục là gì", "ý muốn là gì")
r("C-chanda", r"Chandaṃ janetīti", "Điều mà là dục", "Điều mà là ý muốn")
r("C-chanda", r"Chandaṃ janetīti", "sự khởi dục", "sự khởi ý muốn")
r("C-chanda", r"Chandaṃ janetīti", "dục thiện đối với các pháp", "ý muốn thiện đối với các pháp")
r("C-chanda", r"Chandaṃ janetīti", "được gọi là “dục”", "được gọi là “ý muốn”")
r("C-chanda", r"nikkhittachandatā", "buông bỏ dục", "buông bỏ ý muốn")
# acchandikā / chandikā (beings without / with a wish to act): plain «ý muốn», as pi-5 and pi-4 (coordinator 2026-12-05)
r("C-chanda", r"acchandikā", "không có dục", "không có ý muốn")
r("C-chanda", r"(?<![a-zāīū])chandikā", "có dục", "có ý muốn")
# the editor's remark at ^2-619 (not a variant: it stays inline in the track): mātikā «mẫu đề», niddesa «xiển minh»
BR.append(("A1-remark", r"mātikāyaṃ natthi, niddese pana",
           "[đoạn văn này không có trong ma trận, nhưng ở phần giải thích thì có trong mọi bản]",
           "[đoạn văn này không có trong mẫu đề, nhưng ở phần xiển minh thì có trong mọi bản]"))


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
