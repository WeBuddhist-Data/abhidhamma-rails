"""Second pass of the approved standard terms on the pi-2 Vietnamese plain rails chapters (2026-12-05).

Brief: ../../vi-standard-terms/second-pass-brief.md (cross-book audit items, the 0-occurrence scan, the wording review (a)
items for pi-2). Edits AI_translation/vietnamese/pi-2-vietnamese-plain-rails_split_chapters/*.md; non-empty line i of a part
is aligned with non-empty line i of AI_translation/pali/pi-2_split_chapters/<part>.md.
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
PDIR = os.path.join(ROOT, "AI_translation", "pali", "pi-2_split_chapters")
VDIR = os.path.join(ROOT, "AI_translation", "vietnamese", "pi-2-vietnamese-plain-rails_split_chapters")
BAK = os.path.join(HERE, "backup-pre-second-pass")
PARTS = ["preamble", "1-khandhavibhango", "2-ayatanavibhango", "3-dhatuvibhango", "4-saccavibhango",
         "5-indriyavibhango", "6-paticcasamuppadavibhango", "7-satipatthanavibhango", "8-sammappadhanavibhango",
         "9-iddhipadavibhango", "10-bojjhangavibhango", "11-maggangavibhango", "12-jhanavibhango",
         "13-appamannavibhango", "14-sikkhapadavibhango", "15-patisambhidavibhango", "16-nanavibhango",
         "17-khuddakavatthuvibhango", "18-dhammahadayavibhango"]

R = []  # (rid, pali gate regex, old, new, rx)


def r(rid, pali, old, new, rx=False):
    R.append((rid, pali, old, new, rx))


# ------------------------------------------------------------------ cross-book audit items (brief "Apply")
# manasikāra «tác ý», amanasikāra «không tác ý»; the verb manasikaroti «chú tâm (đến)» stays plain
r("manasikara", r"amanasikār", r"(?<=nhờ )không chú tâm|(?<=khi )không chú tâm", "không tác ý", True)  # the verb (na manasi karoti) stays
r("manasikara", r"ayoniso manasikār", "sự chú tâm không khôn ngoan", "tác ý không khôn ngoan")
r("manasikara", r"manasikār", "sự chú tâm", "tác ý")
# anuttara / sauttara
r("anuttara", r"uttar", "không có điều gì cao hơn", "vô thượng")
r("sauttara", r"sauttar", "còn có điều cao hơn", "hữu thượng")
# araṇa / saraṇa
r("arana", r"(?<![a-zāīūṃṅñṭḍṇḷ])s?araṇ", "không có xung đột", "vô tranh")
r("sarana", r"(?<![a-zāīūṃṅñṭḍṇḷ])saraṇ", "có xung đột", "hữu tranh")
# the citta dyads, one family (negatives and compounds built from the members)
r("cittavisamsattha", r"visaṃsaṭṭh", "không hòa lẫn với tâm", "phi hòa với tâm")
r("cittasamsattha", r"saṃsaṭṭh", "hòa lẫn với tâm", "hòa với tâm")
r("cittasahabhu", r"sahabh", "không cùng tồn tại với tâm", "không đồng sinh tồn với tâm")
r("cittasahabhu", r"sahabh", "cùng tồn tại với tâm", "đồng sinh tồn với tâm")
r("cittanuparivatti", r"nuparivatt", "không vận hành theo tâm", "không tùng tâm thông lưu")
r("cittanuparivatti", r"nuparivatt", "vận hành theo tâm", "tùng tâm thông lưu")
r("cittasamutthana", r"cittasamuṭṭhān|saṃsaṭṭhasamuṭṭhān", "không do tâm sinh ra", "không có tâm làm sở sinh")
r("cittasamutthana", r"cittasamuṭṭhān|saṃsaṭṭhasamuṭṭhān", r"do tâm sinh ra|do tâm sinh(?=…)", "có tâm làm sở sinh", True)
r("samutthana", r"taṃsamuṭṭhān", "do chúng sinh ra", "có chúng làm sở sinh")
# nimitta «tướng»
r("nimitta", r"nimitt", "dấu hiệu tổng quát", "tướng chung")
r("nimitta", r"nimitt", "dấu hiệu", "tướng")
# anattā «vô ngã»
r("anatta", r"anatt(?:ā|ani|ānaṃ)", "không phải là tự ngã", "là vô ngã")
r("anatta", r"anatt(?:ā|ani|ānaṃ)", "không phải tự ngã", "vô ngã")
# gihī «cư sĩ» (gahaṭṭha stays «người tại gia»)
r("gihi", r"gihī", "người tại gia", "cư sĩ")
# saṅkhata «hữu vi» (nava saṅkhatāni)
r("sankhata", r"saṅkhat", "điều được tạo tác", "điều hữu vi")
# mixed within / across books
r("nekkhamma", r"nekkhamm", "sự từ bỏ", "ly dục")
r("upakkilesa", r"upakkiles", "sự làm ô uế", "tùy phiền não")
r("kammannata", r"kammañ", "không dễ vận dụng", "không thích dụng")
r("santutthita", r"santuṭṭh", "không biết đủ", "không tri túc")
r("anupassi", r"nupassī", r"(?<!sự )quán sát", "thường quán", True)

# ------------------------------------------------------------------ 0-occurrence scan (list lemmas, term absent)
r("kenaci-vinneyya", r"kenaci na viññeyy", r"(?:mà )?một loại thức nào đó không thể nhận biết", "có tâm không biết được", True)
r("kenaci-vinneyya", r"kenaci viññeyy", r"(?:mà )?một loại thức nào đó có thể nhận biết", "có tâm biết được", True)
r("sarammana", r"sārammaṇ", r"có cảnh(?=[.,;:”…)]| và vô cảnh|\s*\^|$)", "hữu cảnh", True)
r("sarammana", r"sārammaṇārammaṇ", "những gì có cảnh làm cảnh", "những gì hữu cảnh làm cảnh")
r("attanuditthi", r"attānudiṭṭh", "kiến xem có tự ngã", "ngã kiến")
r("bahussuta", r"bahussut", "người học rộng", "người đa văn")
r("orambhagiya", r"orambhāgiy", "kiết sử thuộc phần thấp", "hạ phần kiết sử")
r("uddhambhagiya", r"uddhambhāgiy", "kiết sử thuộc phần cao", "thượng phần kiết sử")
r("pannavimutti", r"paññāvimutt", "giải thoát nhờ tuệ", "tuệ giải thoát")
r("pindapatika", r"piṇḍapātik", "hạnh khất thực", "hạnh thường đi bát")
r("gilanapaccayabhesajja", r"gilānap+accayabhesajj", "thuốc men và vật dụng chữa bệnh", "y dược")
r("tathagatabala", r"tathāgatabal", "lực Như Lai", "Như Lai lực")
r("samangi", r"maggasamaṅg", "người có được đạo", "người tề toàn đạo")
r("samangi", r"phalasamaṅg", "người có được quả", "người tề toàn quả")
r("sutamaya", r"sutamay", "tuệ được tạo nên từ sự lắng nghe", "văn tuệ")
r("cintamaya", r"cintāmay", "tuệ được tạo nên từ sự suy tư", "tư tuệ")          # family of sutamayā (not in the list)
r("bhavanamaya", r"bhāvanāmay", "tuệ được tạo nên từ sự tu tập", "tu tuệ")      # family of sutamayā (not in the list); identical Pāli, so also in the dāna / sīla triad (flag)
r("adhipanna", r"adhipaññ", "tuệ trong tuệ cao thượng", "tuệ trong tăng thượng tuệ")
r("adhisila", r"adhisīl", "tuệ trong giới cao thượng", "tuệ trong tăng thượng giới")  # family of adhipaññā
r("adhicitta", r"adhicitt", "tuệ trong tâm cao thượng", "tuệ trong tăng thượng tâm")  # family of adhipaññā

# ------------------------------------------------------------------ wording review (a) items for pi-2
r("A1-kamaguna", r"kāmaguṇ", "dục lạc lạc", "dục lạc")
r("A2-samapatti", r"samāpatt", "chứng nhập nhập thiền", "nhập thiền")
r("A4-sahagata", r"sahagat", r"Tâm này có (từ|bi|tùy hỷ|xả) này câu hành", r"Tâm này câu hành với \1 này", True)
for _w, _p in (("sắc", "rūpa"), ("thanh", "sadda"), ("hương", "gandha"), ("vị", "rasa"), ("xúc", "phoṭṭhabba"),
               ("pháp", "dhamma")):
    r("A6-taṇhā", _p + r"taṇh", r"ái " + _w + r"(?! giới)(?!\w)", _w + " ái", True)
r("A7-nirodhatanha", r"nirodhataṇh", "ái sự chấm dứt", "ái đối với sự chấm dứt")
r("A8-pariyutthana", r"pariyuṭṭhān", r"triền của (dục ái|phẫn nhuế|mạn|kiến|hoài nghi|hữu ái|vô minh)",
  r"\1 triền", True)
r("A8-pariyutthana", r"kāmarāgapariyuṭṭhān", "Triền của dục ái", "Dục ái triền")  # sentence start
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
