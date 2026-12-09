"""Run every pi-1 / pi-2 / pi-3 row (their build_list.R, regex/exclusion, no start block) on the pi-4 running text:
first use, block, count; and check each TSV note text against the notes placed in that book's track copy.
Scratch helper. usage: python -I -X utf8 -B scan_carried.py"""
import csv, importlib.util, re, sys, unicodedata
P = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/"
TR = "D:/Work/OpenPecha/abhidhamma-rails/3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma/"
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
v4 = load("vi4", P + "pi-4-vi-std-footnotes/vi_text.py")
lines = v4.running_lines()
htexts = set()
for _, h in v4.headings():
    t = re.sub(r"^#+\s*", "", h); t = re.sub(r"\s\^[0-9A-Za-z-]+\s*$", "", t).strip().lower(); htexts.add(t)
is_title = lambda t: t.rstrip(".").strip().lower() in htexts
def find(r):
    rx = re.compile(r"(?<![\w-])" + r["rx"] + r"(?![\w-])" if not r["rx"].startswith("(?") else r["rx"], re.I)
    excl = re.compile(r["excl"], re.I) if r["excl"] else None
    hits = []
    for pos, bid, ln, t in lines:
        for m in rx.finditer(t):
            if excl:
                a0 = max(0, m.start() - 20); win = t[a0:m.end() + 20]
                if any(a0 + e.start() < m.end() and a0 + e.end() > m.start() for e in excl.finditer(win)):
                    continue
            hits.append((pos, bid, ln, t, m, is_title(t)))
    return hits
seen = {}
for b in (1, 2, 3):
    mod = load(f"b{b}", P + f"pi-{b}-vi-std-footnotes/build_list.py")
    placed = set()
    for s in open(TR + f"pi-{b}-vietnamese-plain.md", encoding="utf-8"):
        m = re.match(r"^\[\^f\d+\]:\s*(.*)$", s.rstrip("\n"))
        if m: placed.add(unicodedata.normalize("NFC", m.group(1).strip()))
    bad = [r["term"] for r in mod.R if unicodedata.normalize("NFC", r["fn"]) not in placed]
    print(f"### pi-{b}: {len(mod.R)} rows; not among placed notes: {bad}")
    for r in mod.R:
        hits = find(r)
        nt = [h for h in hits if not h[5]]
        key = (r["pali"], r["term"])
        if nt:
            pos, bid, ln, t, m, tl = nt[0]
            a = max(0, m.start() - 40)
            print(f"pi-{b} {bid:9} {len(hits):4}  {r['pali'][:28]:28} {r['term'][:28]:28} | …{t[a:m.start()]}[{m.group(0)}]{t[m.end():m.end()+40]}")
        else:
            print(f"pi-{b} {'-':9} {len(hits):4}  {r['pali'][:28]:28} {r['term'][:28]:28} | {'TITLE ONLY' if hits else 'NOT FOUND'}")
