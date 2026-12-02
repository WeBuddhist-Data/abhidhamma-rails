"""Hindi pi-1 footnotes at the term's first use (user approved 2026-12-02):
f42 स्मृति -> ^1-M2-129, f49 समाधि and f50 वीर्य -> their first compound in ^1-1, f55 विज्ञान -> ^1-M2-13,
f58 ध्यान -> ^1-M2-120, f77 राग -> ^1-32; f82 (शील again, same sense as f75) dropped. Then every footnote is
renumbered in reading order and the definitions follow that order.
Applies to the track copy, AI_translation/hindi/pi-1-hindi-plain.md and the split chapters (one numbering across
the chapters, definitions in the last one). usage: fix_footnotes.py [--write]"""
import re, sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[4]
H = REPO / "AI_translation/hindi"
TRACK = REPO / "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain.md"
SPLIT = H / "pi-1-hindi-plain-rails_split_chapters"
ORDER = ["preamble", "1-matika", "2-01-cittuppadakandam", "2-02-cittuppadakandam", "2-03-cittuppadakandam",
         "2-04-cittuppadakandam", "2-05-cittuppadakandam", "3-01-rupakandam", "3-02-rupakandam", "3-03-rupakandam",
         "4-01-nikkhepakandam", "4-02-nikkhepakandam", "4-03-nikkhepakandam", "5-atthakathakandam"]
# (block, old, new): the first «old» inside that block becomes «new»
EDITS = [
    ("1-M2-130", "स्मृति[^f42]", "स्मृति"), ("1-M2-129", "स्मृति की कमी", "स्मृति[^f42] की कमी"),
    ("1-1", "सम्यक समाधि[^f49]", "सम्यक समाधि"), ("1-1", "समाधि-इन्द्रिय", "समाधि-इन्द्रिय[^f49]"),
    ("1-1", "वीर्य[^f50]", "वीर्य"), ("1-1", "वीर्य-इन्द्रिय", "वीर्य-इन्द्रिय[^f50]"),
    ("1-3", "विज्ञान[^f55]", "विज्ञान"), ("1-M2-13", "विज्ञान से जाने", "विज्ञान[^f55] से जाने"),
    ("1-58", "ध्यान[^f58]", "ध्यान"), ("1-M2-120", "ध्यान-अवस्थाओं", "ध्यान-अवस्थाओं[^f58]"),
    ("1-1065", "राग[^f77]", "राग"), ("1-32", "प्रबल राग", "प्रबल राग[^f77]"),
    ("1-1219", "शीलव्रतोपादान[^f82]", "शीलव्रतोपादान"),
]
DROP = {"82"}
BEND = re.compile(r"\s\^[0-9A-Za-z][\w-]*[ \t]*$", re.M)


def fix(t):
    for bid, old, new in EDITS:
        m = re.search(rf"\s\^{re.escape(bid)}[ \t]*$", t, re.M)
        assert m, bid
        prev = [x.end() for x in BEND.finditer(t, 0, m.start())]
        start = prev[-1] if prev else 0
        seg = t[start:m.start()]
        i = seg.find(old)
        assert i >= 0, (bid, old)
        t = t[:start] + seg[:i] + new + seg[i + len(old):] + t[m.start():]
    defs = dict(re.findall(r"^\[\^f(\d+)\]: (.*)$", t, re.M))
    t = re.sub(r"^\[\^f\d+\]: .*\n?", "", t, flags=re.M)
    new_no, out = {}, []
    def num(mm):
        o = mm.group(1)
        if o in DROP:
            return ""
        new_no.setdefault(o, str(len(new_no) + 1))
        return f"[^f{new_no[o]}]"
    t = re.sub(r"\[\^f(\d+)\]", num, t)
    assert len(new_no) == len(defs) - len(DROP), (len(new_no), len(defs))
    deflines = "\n".join(f"[^f{n}]: {defs[o]}" for o, n in sorted(new_no.items(), key=lambda x: int(x[1])))
    return t.rstrip("\n") + "\n\n" + deflines + "\n", new_no


FULL = {}
for P in [TRACK, H / "pi-1-hindi-plain.md"]:
    t = P.read_text(encoding="utf-8")
    if "[^f82]" not in t:
        print(f"{P.relative_to(REPO)}: already done"); continue
    t2, m = fix(t)
    moved = {o: n for o, n in m.items() if o != n}; FULL = m
    print(f"{P.relative_to(REPO)}: {len(m)} footnotes; renumbered {moved}")
    if "--write" in sys.argv:
        P.write_text(t2, encoding="utf-8", newline="")
# split chapters: one numbering, definitions in the last chapter
SEP = "\n\n<<<SPLIT {}>>>\n\n"
parts = [(n, (SPLIT / f"{n}.md").read_text(encoding="utf-8")) for n in ORDER]
whole = "".join(SEP.format(n) + body for n, body in parts)
w2, m = fix(whole)
pieces = re.split(r"\n\n<<<SPLIT ([\w-]+)>>>\n\n", w2)[1:]
print(f"split chapters: {len(m)} footnotes; same numbering as the full file: {m == FULL if FULL else 'full file already done'}")
assert [pieces[i] for i in range(0, len(pieces), 2)] == ORDER
for i in range(0, len(pieces), 2):
    n, body = pieces[i], pieces[i + 1]
    old = dict(parts)[n]
    if n != ORDER[-1]:
        body = body.rstrip("\n") + ("\n" if old.endswith("\n") else "")
    if body != old and "--write" in sys.argv:
        (SPLIT / f"{n}.md").write_text(body, encoding="utf-8", newline="")
    print(f"   {n}: {'changed' if body != old else 'same'}")
