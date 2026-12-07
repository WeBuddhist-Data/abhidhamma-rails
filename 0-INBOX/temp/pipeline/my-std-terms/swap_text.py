"""Put the standard Buddhist terms into the Burmese translation text.

python -I -X utf8 -B swap_text.py <pi-number> [--write]

Same rules as the termbase (rules_l1.R, then the layer-2 compounds from
l2-ours.tsv). A rule fires on a Burmese line only when the matching Pāli line
(same ^id block in 1-SOURCES/Text/pi-N.md, same line position) has a word
containing the term. Blocks whose line counts differ fall back to the whole
block. Where the Pāli line also has a word that our Burmese renders with the
same string (CLASH, e.g. mūla / hetu both «အမြစ်»), the rule is held back and
the line is listed for review in swap-pi-N-review.tsv.
Files: AI_translation book file, its chapter files, the track copy.
"""
import collections
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, HERE)
from rules_l1 import R  # noqa: E402

ID_END = re.compile(r"\^([0-9A-Za-z][\w-]*)\s*$")
MARK = re.compile(r"\[\^[^\]]*\]| ?↩️")

PROTECT = {
    "jāti": r"(?<!ကောင်းစွာ )",
    "bhāvanā": r"(?<!မ)",
    "bala": r"(?<!ဣဒ္ဓိ )(?<!ဘုရား၏ )(?<!တပည့်၏ )",
}
# Pāli words whose Burmese shares the rule's string: hold the rule back on such lines
CLASH = {
    "hetu": r"mūl(?!ak)",
    "sukha": r"^assād(a|o|aṃ|ad)",
    "cetasika": r"^kāy(a|o|ena|assa)$|kāyapass|kāyalahut|kāyamudut|kāyakammañ|kāyapāguñ|kāyujuk",
    "nimitta": r"lakkhaṇ",
    "middha": r"^tand",
    "appamāṇa": r"appamey|aparimāṇ",
    "cuti": r"maraṇ|^maccu",
    "maraṇa": r"^cut",
    "upādāna": r"^ādān",
    "taṇhā": r"virajj",
    "yoga": r"yott",
}


# hetu on a line that also has mūla "root": «အမြစ်» is mūla after «၏ » or «တူညီသော »,
# before «နှင့် တူညီ» (mūlena ekamūla) or «၏ အမြစ်» (mūlamūla); hetu otherwise
HETU_CLASH = re.compile(r"(?<!၏ )(?<!တူညီသော )အမြစ်(?!နှင့် တူညီ)(?!၏ အမြစ်)")
HETU_SKIP = {"6-1-49"}          # synonym list: mūlaṃ hetu nidānaṃ … (hetu = «အကြောင်း»)
# lines decided by hand: (block, rule) -> [(regex, replacement)]
OVERRIDE = {
    ("2-193", "cuti"): [("စုတေခြင်း", "စုတိ")], ("2-193", "maraṇa"): [("သေခြင်း", "မရဏ")],
    ("2-236", "cuti"): [("စုတေခြင်း", "စုတိ")], ("2-236", "maraṇa"): [("သေခြင်း", "မရဏ")],
    ("4-184", "cuti"): [("သေခြင်းနှင့် ဖြစ်ပေါ်ခြင်း", "စုတိနှင့် ဖြစ်ပေါ်ခြင်း")], ("4-184", "maraṇa"): [],
    ("2-587", "cetasika"): [],   # «စိတ်၏ အဖော်တို့» here is kāya (mental body)
    ("2-830", "cuti"): [("သေခြင်းနှင့် ဖြစ်ပေါ်ခြင်း", "စုတိနှင့် ဖြစ်ပေါ်ခြင်း")], ("2-830", "maraṇa"): [],
    ("5-78", "cuti"): [], ("5-78", "maraṇa"): [("သေခြင်း", "မရဏ")],
    ("5-80", "cuti"): [], ("5-80", "maraṇa"): [("သေခြင်း", "မရဏ")],
    # kāya = the physical body here, so «စိတ်၏ အဖော်» is cetasika
    ("7-1-11", "cetasika"): [("စိတ်၏ အဖော်", "စေတသိက်")],
    ("7-32-133", "cetasika"): [("စိတ်၏ အဖော်", "စေတသိက်")],
    ("7-32-136", "cetasika"): [("စိတ်၏ အဖော်", "စေတသိက်")],
}


def tolerant(rx):
    """Let a ↩️ marker stand at any space or after «၊» inside the phrase."""
    rx = rx.replace(r"[၊ ]\s*", "\x01")
    rx = rx.replace(" ", r"(?: ↩️)? ")
    return rx.replace("\x01", r"[၊ ](?: ↩️|\s)*")


def subst(new):
    return lambda m: new + (" ↩️" if "↩️" in m.group(0) else "")


def load_rules():
    rules = []
    for cid, krx, kex, subs in R:
        pre = PROTECT.get(cid, "")
        krx2 = r"dhamm" if cid == "dhamma" else krx
        clash = re.compile(CLASH[cid]) if cid in CLASH else None
        rules.append((cid, re.compile(krx2), re.compile(kex) if kex else None, clash,
                      [(re.compile(pre + tolerant(a)), b) for a, b in subs]))
    l2 = []
    for line in open(os.path.join(HERE, "l2-ours.tsv"), encoding="utf-8").read().split("\n")[1:]:
        if not line:
            continue
        stem, off, n, ours = line.split("\t")[:4]
        if ours and int(n) > 0:
            l2.append((stem, ours, off))
    l2.sort(key=lambda x: -len(x[0]))
    return rules, l2


def content(line):
    return bool(line.strip()) and not line.startswith("![[") and not re.match(r"^\[\^\w+\]:", line) \
        and not line.startswith("---")


def pali_blocks(n):
    """id -> list of lowercased content lines."""
    blocks, buf = {}, []
    for line in open(os.path.join(ROOT, f"1-SOURCES/Text/pi-{n}.md"), encoding="utf-8"):
        line = line.rstrip("\n")
        if not content(line):
            continue
        buf.append(MARK.sub("", line).lower())
        m = ID_END.search(line)
        if m:
            blocks[m.group(1)] = buf
            buf = []
    return blocks


def words(text):
    return re.findall(r"[a-zāīūṃṅñṭḍṇḷ]+", text)


def has(ws, rx, ex=None):
    return any(rx.search(w) and not (ex and ex.search(w)) for w in ws)


def swap_block(lines, idxs, pali, rules, l2, stats, review, bid, fname):
    plines = pali
    aligned = len(plines) == len(idxs)
    if not aligned:
        stats["_unaligned_blocks"] += 1
    allw = words(" ".join(plines))
    for pos, j in enumerate(idxs):
        ws = words(plines[pos]) if aligned else allw
        s = lines[j]
        for cid, krx, kex, clash, subs in rules:
            if not has(ws, krx, kex):
                continue
            if clash and has(ws, clash):
                if not any(a.search(s) for a, b in subs):
                    continue
                if (bid, cid) in OVERRIDE:
                    for a, b in OVERRIDE[(bid, cid)]:
                        s, k = re.subn(a, b, s)
                        stats[cid] += k
                elif cid == "hetu" and bid not in HETU_SKIP:
                    s, k = HETU_CLASH.subn("ဟိတ်", s)
                    stats[cid] += k
                    stats["_hetu_clash_lines"] += 1
                else:
                    review.append((fname, bid, pos, cid, plines[pos] if aligned else " / ".join(plines), s))
                continue
            for a, b in subs:
                s, k = a.subn(subst(b), s)
                stats[cid] += k
        for stem, ours, off in l2:
            if ours in s and any(stem in w for w in ws):
                stats["L2:" + stem] += s.count(ours)
                s = s.replace(ours, off)
        lines[j] = s


def split_front(text):
    if text.startswith("---\n"):
        end = text.index("\n---\n", 4) + 5
        return text[:end], text[end:]
    return "", text


def process(path, blocks, rules, l2, write, review):
    text = open(path, encoding="utf-8").read()
    front, body = split_front(text)
    lines = body.split("\n")
    old = list(lines)
    stats, unknown, idxs = collections.Counter(), [], []
    fname = os.path.relpath(path, ROOT)
    for i, line in enumerate(lines):
        if not content(line):
            continue
        idxs.append(i)
        m = ID_END.search(line)
        if not m:
            continue
        bid = m.group(1)
        if bid in blocks:
            swap_block(lines, idxs, blocks[bid], rules, l2, stats, review, bid, fname)
        else:
            unknown.append(bid)
        idxs = []
    new = front + "\n".join(lines)
    changed = sum(1 for a, b in zip(old, lines) if a != b)
    if write and new != text:
        open(path, "w", encoding="utf-8", newline="\n").write(new)
    return stats, changed, unknown


def main():
    n = sys.argv[1]
    write = "--write" in sys.argv
    rules, l2 = load_rules()
    blocks = pali_blocks(n)
    book = f"AI_translation/burmese/pi-{n}-burmese-plain.md"
    track = f"3-TRANSFORMATIONS/Translations/my-Contemporary-Burmese-Abhidhamma/pi-{n}-burmese-plain.md"
    chapters = sorted(os.path.relpath(c, ROOT) for c in glob.glob(os.path.join(
        ROOT, f"AI_translation/burmese/pi-{n}-burmese-plain-rails_split_chapters/*.md")))
    report, totals, review = [], {}, []
    for f in [book, track] + chapters:
        rv = [] if f != book else review
        st, ch, unk = process(os.path.join(ROOT, f), blocks, rules, l2, write, rv)
        totals[f] = st
        report.append(f"{f}\tlines changed {ch}\treplacements {sum(v for k, v in st.items() if not k.startswith('_'))}"
                      f"\tunaligned blocks {st['_unaligned_blocks']}\tunknown ids {len(unk)} {unk[:3]}")
    chap = collections.Counter()
    for f in chapters:
        chap.update(totals[f])
    with open(os.path.join(HERE, f"swap-pi-{n}.txt"), "w", encoding="utf-8") as o:
        o.write("\n".join(report) + "\n\nrule\tbook\ttrack\tchapters\n")
        keys = set(totals[book]) | set(totals[track]) | set(chap)
        for k in sorted(keys, key=lambda k: -totals[book].get(k, 0)):
            o.write(f"{k}\t{totals[book].get(k,0)}\t{totals[track].get(k,0)}\t{chap.get(k,0)}\n")
    with open(os.path.join(HERE, f"swap-pi-{n}-review.tsv"), "w", encoding="utf-8") as o:
        o.write("file\tblock\tline\trule\tpali\tburmese\n")
        for r in review:
            o.write("\t".join(map(str, r)) + "\n")
    print("\n".join(report[:2]), f"\nchapter files: {len(chapters)}; review lines: {len(review)}")
    print("written" if write else "dry run")


if __name__ == "__main__":
    main()
