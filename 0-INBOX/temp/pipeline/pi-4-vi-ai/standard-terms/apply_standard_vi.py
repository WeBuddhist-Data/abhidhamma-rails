"""Step B: standard Buddhist terms in the pi-4 Vietnamese plain rails translation (output-level edit, as harmonise_vi.py).

Edits AI_translation/vietnamese/pi-4-vietnamese-plain-rails_split_chapters/*.md (all 16 parts, preamble
included: the standard applies everywhere). Non-empty line i of a part is aligned with non-empty line i of
AI_translation/pali/pi-4_split_chapters/<part>.md.
- The chapter files are copied once to backup-pre-standard/ and the pass always starts from that backup (rerunnable).
- Rules: standard_rules_vi.py, the same rule set that made every Step A termbase change (so termbase and text get
  the same forms); each rule is gated by its Pāli stem on the aligned Pāli line; longest old string first. Text
  inside [...] (variant readings) and the block ID are never touched.
- Step A changes as a check (not as text rules: used blind they undo the deliberate exclusions, e.g. «con đường lệch
  lạc», «chỉ điều này là sự thật», «mùi thơm»): after the pass, every Step A old rendering (no « … » gap) still
  present on a line whose Pāli has that headword is listed in leftovers.tsv, with the old-term word scan (WATCH).
- Every changed line is asserted: same dash count, block IDs, heading level, brackets, ellipsis count; line count.
- Logs: standard-log.tsv (rule, file, line, old, new, count); bracket-lemmas.tsv (variant brackets whose preceding
  Vietnamese words changed); the before/after lines go to the scratch file given by --lines.

usage: python -I -X utf8 -B apply_standard_vi.py [--dry] [--lines <file.tsv>]
"""
import os, re, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import standard_rules_vi as S

ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
PDIR = os.path.join(ROOT, "AI_translation", "pali", "pi-4_split_chapters")
VDIR = os.path.join(ROOT, "AI_translation", "vietnamese", "pi-4-vietnamese-plain-rails_split_chapters")
BAK = os.path.join(HERE, "backup-pre-standard")
PARTS = ["preamble", "1-matika", "2-ekakapuggalapannatti", "3-dukapuggalapannatti", "4-tikapuggalapannatti",
         "5-catukkapuggalapannatti", "6-pancakapuggalapannatti", "7-chakkapuggalapannatti", "8-sattakapuggalapannatti",
         "9-atthakapuggalapannatti", "10-navakapuggalapannatti", "11-dasakapuggalapannatti"]
ID = re.compile(r"\^([0-9A-Za-z-]+)\s*$")
BRK = re.compile(r"\[[^\]]*\]")
SIG = re.compile(r"\[[^\]]*(?:Sī\.|Syā\.|Ka\.|Kaṃ\.|Pī\.|Bahūsu|bahūsu|Sabbattha|nhiều ấn bản|nhiều bản|\?)[^\]]*\]")


def ensure_backup():
    os.makedirs(BAK, exist_ok=True)
    for p in PARTS:
        dst = os.path.join(BAK, p + ".md")
        if not os.path.exists(dst):
            shutil.copyfile(os.path.join(VDIR, p + ".md"), dst)


def write_retry(path, data, tries=20):
    """Windows: a file held open by Obsidian or a sync client can be locked for a moment; retry"""
    import time
    for k in range(tries):
        try:
            with open(path, "w", encoding="utf-8", newline="\n") as fo:
                fo.write(data)
            return
        except PermissionError:
            if k == tries - 1:
                raise
            time.sleep(0.5)


def dashes(t):
    return t.count("—") + t.count("–")


def tb_rules():
    """one check per Step A change: (key, gate, pattern, new, old)"""
    out = []
    if not os.path.exists(os.path.join(HERE, "tb-changes.tsv")):
        return out
    for l in open(os.path.join(HERE, "tb-changes.tsv"), encoding="utf-8").read().splitlines()[1:]:
        hw, i, old, new, _ = l.split("\t")
        if "…" in old or old == new:
            continue
        for o, n in ((old, new), (old[0].upper() + old[1:], new[0].upper() + new[1:])):
            out.append((f"{hw}|{i}", re.compile(re.escape(hw), re.I),
                        re.compile(r"(?<!\w)" + re.escape(o) + r"(?!\w)"), n, o))
    return out


# old-term words looked for on every line after the pass (outside brackets)
WATCH = ["khối", "lĩnh vực", "yếu tố", "năng lực", "gốc rễ", "sự hướng tâm", "sự duy trì tâm", "sự bám víu",
         "vật chất", "hiện tượng", "tri giác", "cảm giác", "ô nhiễm", "xiềng xích", "chướng ngại", "nút thắt",
         "dòng lũ", "tầng thiền", "con đường", "đối tượng", "quan điểm", "sự tiếp xúc", "chủ ý", "sự hân hoan",
         "sự bình thản", "nỗi buồn", "niềm vui", "sự tỉnh thức", "sức mạnh", "hiểu biết", "trí tuệ", "sự tạo tác",
         "đi kèm", "gắn liền", "quả của nghiệp", "chức năng", "vượt thế gian", "điều kiện", "dứt bỏ",
         "sự mắc kẹt", "sự hiểu sai lệch", "ý muốn", "sự tham đắm", "sự sân hận", "sự si mê", "sự tham lam",
         "khao khát", "phái sinh", "không xác định về mặt đạo đức", "thuộc cõi", "thành quả",
         # pi-3
         "gộp vào", "cùng loại", "khác loại", "ma trận", "thảo luận", "bộ đôi", "bộ ba", "sinh khởi", "chi phần",
         "nỗ lực", "tỉnh thức", "sự chú tâm", "hỏi đáp", "sự quyết định", "sự sống", "nam tính", "nữ tính",
         "lão hóa", "sự chết", "kết hợp", "xen giữa", "nhóm", "tạo tác", "thần thông", "giác ngộ"]
# «dị thục quả của nghiệp … đã được tạo và tích lũy» keeps «nghiệp» on purpose (kammassa katattā), not a leftover
WRX = re.compile(r"(?<!\w)(?<!dị thục )(" +"|".join(re.escape(w) for w in sorted(WATCH, key=len, reverse=True)) + r")(?!\w)", re.I)


def apply_line(pali, vi, comp, log):
    pg = S.BRK.sub(" ", pali)
    active = [r for r in comp if r[1].search(pg)]
    return S.apply(pali, vi, active, log)


def leftovers(part, ln, bid, pali, vi, tb, out):
    pg = S.BRK.sub(" ", pali)
    body = BRK.sub(" ", vi)
    for key, gate, pat, new, old in tb:
        if old in body and gate.search(pg) and pat.search(body):
            out.append((part, ln, bid, "stepA:" + key, old, new))
    for m in WRX.finditer(body):
        out.append((part, ln, bid, "word", m.group(1).lower(), body[max(0, m.start() - 40): m.end() + 40]))


def tail_words(s, n=3):
    return " ".join(s.split()[-n:])


def main(dry, lines_out):
    ensure_backup()
    comp = S.compiled()
    tb = tb_rules()
    log, brl, before_after, left = [], [], [], []
    tot_lines = tot_rep = 0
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
            e = apply_line(pl[j], e0, comp, lg)
            leftovers(part, k + 1, (ID.findall(pl[j]) or [""])[0], pl[j], e, tb, left)
            if e == e0:
                continue
            assert dashes(e) == dashes(e0), (part, k, "dash count changed", e)
            assert ID.findall(e) == ID.findall(e0), (part, k, "block id")
            assert re.match(r"#*", e).group(0) == re.match(r"#*", e0).group(0), (part, k, "heading")
            assert BRK.findall(e) == BRK.findall(e0), (part, k, "brackets")
            assert e.count("…") == e0.count("…"), (part, k, "ellipsis count")
            assert "—" not in e or "—" in pl[j] or "–" in pl[j], (part, k)
            m = ID.search(pl[j])
            # variant brackets whose preceding Vietnamese words changed
            pa, pb = BRK.split(e0), BRK.split(e)
            for b_i, br in enumerate(BRK.findall(e0)):
                if SIG.fullmatch(br) and tail_words(pa[b_i]) != tail_words(pb[b_i]):
                    brl.append((part, k + 1, br, tail_words(pa[b_i], 5), tail_words(pb[b_i], 5)))
            vl[k] = e
            nl += 1
            nr += sum(x[3] for x in lg)
            for rid, old, new, cnt in lg:
                log.append((rid, part, k + 1, old, new, cnt))
            before_after.append((part, k + 1, ID.findall(e0)[0] if ID.findall(e0) else "", e0, e))
        out = "\n".join(vl)
        assert out.count("\n") == text.count("\n"), part
        tot_lines += nl
        tot_rep += nr
        print(f"{part}: lines changed {nl}, replacements {nr}")
        if not dry:
            write_retry(os.path.join(VDIR, part + ".md"), out)
        elif os.environ.get("STD_OUT"):  # dry run: the result goes to a scratch folder for inspection
            os.makedirs(os.environ["STD_OUT"], exist_ok=True)
            open(os.path.join(os.environ["STD_OUT"], part + ".md"), "w", encoding="utf-8", newline="\n").write(out)
    print(f"total: lines changed {tot_lines}, replacements {tot_rep}; variant brackets with changed lemma {len(brl)}")
    if lines_out:
        with open(lines_out, "w", encoding="utf-8", newline="\n") as fo:
            for x in before_after:
                fo.write("\t".join(map(str, x)) + "\n")
    with open(os.path.join(HERE, "leftovers.tsv"), "w", encoding="utf-8", newline="\n") as fo:
        fo.write("file\tline\tid\tkind\told term\tnew term (stepA) / context (word)\n")
        for x in left:
            fo.write("\t".join(map(str, x)) + "\n")
    print("leftovers: stepA", sum(1 for x in left if x[3] != "word"), "| words", sum(1 for x in left if x[3] == "word"))
    logdir = HERE
    if dry:
        if not os.environ.get("STD_OUT"):
            return
        logdir = os.environ["STD_OUT"]  # dry run: the logs go to the scratch folder
    with open(os.path.join(logdir, "standard-log.tsv"), "w", encoding="utf-8", newline="\n") as fo:
        fo.write("rule\tfile\tline\told\tnew\tcount\n")
        for x in log:
            fo.write("\t".join(map(str, x)) + "\n")
    with open(os.path.join(logdir, "bracket-lemmas.tsv"), "w", encoding="utf-8", newline="\n") as fo:
        fo.write("file\tline\tbracket\tbefore (last words)\tafter (last words)\n")
        for x in brl:
            fo.write("\t".join(map(str, x)) + "\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    main("--dry" in a, a[a.index("--lines") + 1] if "--lines" in a else None)
