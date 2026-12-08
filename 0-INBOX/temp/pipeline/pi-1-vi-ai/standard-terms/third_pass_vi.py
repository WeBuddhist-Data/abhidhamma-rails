"""Third pass (2026-12-05) of the standard terms in the pi-1 Vietnamese plain rails translation.

Brief: 0-INBOX/temp/pipeline/vi-standard-terms/third-pass-brief.md (the user's decisions A1 to A8 and C chanda of
2026-12-05). Rules: third_pass_rules_vi.py, applied by the engine of standard_rules_vi.py (each rule gated by its Pāli
regex on the aligned Pāli line; longest old string first; text inside [...] and the block ID never touched).
Edits AI_translation/vietnamese/pi-1-vietnamese-plain-rails_split_chapters/*.md; non-empty line i of a part is aligned
with non-empty line i of AI_translation/pali/pi-1_split_chapters/<part>.md.
- The chapter files are copied once to backup-pre-third-pass/ and the pass always starts from that backup (rerunnable).
- Every changed line is asserted: same dash count, block IDs, heading level, brackets, ellipsis count; line count.
- A file held open by another program (Obsidian, a sync client) can fail to open for a moment on Windows, also with
  OSError Errno 22; reads and writes are retried.
- Logs: third-pass-log.tsv (rule, file, line, block, old, new, count); third-pass-leftovers.tsv (an old form of a rule
  still on a line whose Pāli has the rule's gate, plus a word scan of the old forms on every line); with --lines <file>
  the before / after lines go to that file. --dry counts only (nothing written but the --lines file).

usage: python -I -X utf8 -B third_pass_vi.py [--dry] [--lines <file.tsv>]
"""
import os, re, shutil, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import standard_rules_vi as S
import third_pass_rules_vi as R3

BOOK = "1"
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
PDIR = os.path.join(ROOT, "AI_translation", "pali", f"pi-{BOOK}_split_chapters")
VDIR = os.path.join(ROOT, "AI_translation", "vietnamese", f"pi-{BOOK}-vietnamese-plain-rails_split_chapters")
BAK = os.path.join(HERE, "backup-pre-third-pass")
PARTS = ["preamble", "1-matika", "2-01-cittuppadakandam", "2-02-cittuppadakandam", "2-03-cittuppadakandam",
         "2-04-cittuppadakandam", "2-05-cittuppadakandam", "3-01-rupakandam", "3-02-rupakandam", "3-03-rupakandam",
         "4-01-nikkhepakandam", "4-02-nikkhepakandam", "4-03-nikkhepakandam", "5-atthakathakandam"]
ID = re.compile(r"\^([0-9A-Za-z-]+)\s*$")
BRK = re.compile(r"\[[^\]]*\]")
WATCH = ["giải thích", "nêu đề mục", "khái niệm", "định danh", "không gián đoạn", "hành vi tốt", "buông bỏ dục",
         "khởi lên dục", "nằm sẵn", "bát chi đạo", "thánh đạo gồm tám", "Phân loại theo nhóm ba",
         "Phân loại theo nhóm hai", "theo nhóm ba", "theo nhóm hai"]
WRX = re.compile(r"(?<!\w)(" + "|".join(re.escape(w) for w in sorted(WATCH, key=len, reverse=True)) + r")(?!\w)", re.I)


def retry(fn, tries=40):
    """Windows: a file held open by Obsidian or a sync client can be locked for a moment (also OSError Errno 22)"""
    for k in range(tries):
        try:
            return fn()
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(0.5)


def read(path, enc="utf-8"):
    def f():
        with open(path, encoding=enc) as fi:
            return fi.read()
    return retry(f)


def write(path, data):
    def f():
        with open(path, "w", encoding="utf-8", newline="\n") as fo:
            fo.write(data)
    retry(f)


def ensure_backup():
    os.makedirs(BAK, exist_ok=True)
    for p in PARTS:
        dst = os.path.join(BAK, p + ".md")
        if not os.path.exists(dst):
            retry(lambda: shutil.copyfile(os.path.join(VDIR, p + ".md"), dst))


def dashes(t):
    return t.count("—") + t.count("–")


def main(dry, lines_out):
    ensure_backup()
    comp = R3.compiled()
    log, before_after, left = [], [], []
    tot_lines = tot_rep = 0
    for part in PARTS:
        text = read(os.path.join(BAK, part + ".md"))
        assert "\r" not in text and not text.startswith("﻿"), part
        pl = [l for l in read(os.path.join(PDIR, part + ".md"), "utf-8-sig").splitlines() if l.strip()]
        vl = text.split("\n")
        idx = [k for k, l in enumerate(vl) if l.strip()]
        assert len(idx) == len(pl), (part, len(idx), len(pl))
        nl = nr = 0
        for j, k in enumerate(idx):
            e0 = vl[k]
            lg = []
            e = S.apply(pl[j], e0, comp, lg)
            pg = BRK.sub(" ", pl[j])
            body = BRK.sub(" ", e)
            bid = (ID.findall(pl[j]) or [""])[0]
            for rid, pr, pat, new, rx, old in comp:
                if pr.search(pg) and pat.search(body):
                    left.append((part, k + 1, bid, "rule:" + rid, old, ""))
            for m in WRX.finditer(body):
                left.append((part, k + 1, bid, "word", m.group(1), body[max(0, m.start() - 60): m.end() + 60]))
            if e == e0:
                continue
            assert dashes(e) == dashes(e0), (part, k, "dash count changed", e)
            assert ID.findall(e) == ID.findall(e0), (part, k, "block id")
            assert re.match(r"#*", e).group(0) == re.match(r"#*", e0).group(0), (part, k, "heading")
            assert BRK.findall(e) == BRK.findall(e0), (part, k, "brackets")
            assert e.count("…") == e0.count("…"), (part, k, "ellipsis count")
            assert "—" not in e or "—" in pl[j] or "–" in pl[j], (part, k)
            vl[k] = e
            nl += 1
            nr += sum(x[3] for x in lg)
            for rid, old, new, cnt in lg:
                log.append((rid, part, k + 1, bid, old, new, cnt))
            before_after.append((part, k + 1, bid, e0, e))
        out = "\n".join(vl)
        assert out.count("\n") == text.count("\n"), part
        tot_lines += nl
        tot_rep += nr
        print(f"{part}: lines changed {nl}, replacements {nr}")
        if not dry:
            write(os.path.join(VDIR, part + ".md"), out)
    print(f"total: lines changed {tot_lines}, replacements {tot_rep}")
    per = {}
    for rid, part, ln, bid, old, new, cnt in log:
        a = per.setdefault(rid, [set(), 0])
        a[0].add((part, ln))
        a[1] += cnt
    for rid in sorted(per):
        print(f"  {rid}: lines {len(per[rid][0])}, replacements {per[rid][1]}")
    print("leftovers: rule", sum(1 for x in left if x[3] != "word"), "| words", sum(1 for x in left if x[3] == "word"))
    if lines_out:
        write(lines_out, "".join("\t".join(map(str, x)) + "\n" for x in before_after))
        write(lines_out + ".left.tsv", "".join("\t".join(map(str, x)) + "\n" for x in left))
    if dry:
        return
    write(os.path.join(HERE, "third-pass-log.tsv"),
          "rule\tfile\tline\tblock\told\tnew\tcount\n" + "".join("\t".join(map(str, x)) + "\n" for x in log))
    write(os.path.join(HERE, "third-pass-leftovers.tsv"),
          "file\tline\tid\tkind\told form\tcontext (word)\n" + "".join("\t".join(map(str, x)) + "\n" for x in left))


if __name__ == "__main__":
    a = sys.argv[1:]
    main("--dry" in a, a[a.index("--lines") + 1] if "--lines" in a else None)
