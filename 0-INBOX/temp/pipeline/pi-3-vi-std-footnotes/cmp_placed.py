"""Compare the TSV note texts of pi-1/pi-2 with the notes placed in the track copies."""
import csv, re, unicodedata
T = "D:/Work/OpenPecha/abhidhamma-rails/3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma/pi-%d-vietnamese-plain.md"
P = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-%d-vi-std-footnotes/footnotes-vi.tsv"
for b in (1, 2):
    placed = set()
    for s in open(T % b, encoding="utf-8"):
        m = re.match(r"^\[\^f\d+\]:\s*(.*)$", s.rstrip("\n"))
        if m:
            placed.add(unicodedata.normalize("NFC", m.group(1).strip()))
    rows = list(csv.DictReader(open(P % b, encoding="utf-8"), delimiter="\t"))
    miss = [r for r in rows if r["footnote_vi"].strip() not in placed]
    print("pi-%d: %d rows, %d placed defs, %d TSV texts not found placed" % (b, len(rows), len(placed), len(miss)))
    for r in miss:
        print("  ", r["n"], r["term_vi"], "|", r["footnote_vi"][:120])

# pi-3 draft: every row marked carried unchanged must have a placed pi-1 / pi-2 text, verbatim
placed_all = set()
for b in (1, 2):
    for s in open(T % b, encoding="utf-8"):
        m = re.match(r"^\[\^f\d+\]:\s*(.*)$", s.rstrip("\n"))
        if m:
            placed_all.add(unicodedata.normalize("NFC", m.group(1).strip()))
rows3 = list(csv.DictReader(open("D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-vi-std-footnotes/footnotes-vi.tsv", encoding="utf-8"), delimiter="\t"))
bad = [r for r in rows3 if re.match(r"from pi-\d(?!, text adjusted)", r["why"]) and r["footnote_vi"] not in placed_all]
same_adj = [r for r in rows3 if "text adjusted" in r["why"] and r["footnote_vi"] in placed_all]
print("pi-3: carried rows whose text is not a placed pi-1/pi-2 note:", [(r["n"], r["term_vi"]) for r in bad] or 0,
      "; adjusted rows identical to a placed note:", [(r["n"], r["term_vi"]) for r in same_adj] or 0)
