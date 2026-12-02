"""Marathi pi-1: the fixes made for Hindi pi-1 (user approved for Hindi 2026-12-02; "just as we did on hindi"):
  • footnotes at the term's first use: f43 स्मृती -> ^1-M2-129, f50 समाधी and f51 वीर्य -> their first compound in
    ^1-1, f56 विज्ञान -> ^1-M2-13, f59 ध्यान -> ^1-M2-120; f82 (शील again, same sense as f76) dropped; renumbered;
  • reading variants: the same 8 as Hindi stay पाठभेद; ^1-5, ^1-1024, ^1-1041, ^1-1158, ^1-1464 become लेखनभेद;
  • no bracket in a heading: the note in ^1-1-3-1-0 goes;
  • termbase: the three citta entries चित्त (not मन), as the text; upādāya gets its second sense.
All copies (track, AI_translation full file, split chapters; both termbases). usage: fix_mr.py [--write]"""
import re, sys, pathlib
REPO = pathlib.Path(__file__).resolve().parents[4]
M = REPO / "AI_translation/marathi"
TRACK = REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain.md"
SPLIT = M / "pi-1-marathi-plain-rails_split_chapters"
ORDER = ["preamble", "1-matika"] + [f"2-0{i}-cittuppadakandam" for i in range(1, 6)] + \
        [f"3-0{i}-rupakandam" for i in range(1, 4)] + [f"4-0{i}-nikkhepakandam" for i in range(1, 4)] + ["5-atthakathakandam"]
EDITS = [
    ("1-M2-130", "स्मृतीही[^f43]", "स्मृतीही"), ("1-M2-129", "स्मृती हरवणेही", "स्मृती[^f43] हरवणेही"),
    ("1-1", "सम्यक समाधी[^f50]", "सम्यक समाधी"), ("1-1", "समाधी-इन्द्रिय", "समाधी-इन्द्रिय[^f50]"),
    ("1-1", "वीर्याचे[^f51]", "वीर्याचे"), ("1-1", "वीर्य-इन्द्रिय", "वीर्य-इन्द्रिय[^f51]"),
    ("1-3", "विज्ञानाच्या[^f56]", "विज्ञानाच्या"), ("1-M2-13", "विज्ञानाने जाणता", "विज्ञानाने[^f56] जाणता"),
    ("1-58", "ध्यान[^f59]", "ध्यान"), ("1-M2-120", "ध्यान-प्राप्तीविषयीचे", "ध्यान-प्राप्तीविषयीचे[^f59]"),
    ("1-1219", "शीलव्रतोपादान[^f82]", "शीलव्रतोपादान"),
]
DROP = {"82"}
SUB = [(f"[पाठभेद ({w}): {v}]", f"[लेखनभेद ({w}): {v}]") for w, v in [
    ("Syā.", "sañcetayitattaṃ"), ("Syā.", "uparimaṃ"), ("बहुतेक प्रतींमध्ये", "rūpā"), ("Syā.", "nīvaraṇāni"),
    ("Syā.", "sabbeva")]]
SUB.append(("चार अभौतिक ध्याने [लेखनभेद (Sī., Syā.): arūpajjhānāni], सोळा", "चार अभौतिक ध्याने, सोळा"))
BEND = re.compile(r"\s\^[0-9A-Za-z][\w-]*[ \t]*$", re.M)


def fix(t):
    for a, b in SUB:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    for bid, old, new in EDITS:
        m = re.search(rf"\s\^{re.escape(bid)}[ \t]*$", t, re.M)
        prev = [x.end() for x in BEND.finditer(t, 0, m.start())]
        start = prev[-1] if prev else 0
        seg = t[start:m.start()]
        i = seg.find(old)
        assert i >= 0, (bid, old)
        t = t[:start] + seg[:i] + new + seg[i + len(old):] + t[m.start():]
    defs = dict(re.findall(r"^\[\^f(\d+)\]: (.*)$", t, re.M))
    t = re.sub(r"^\[\^f\d+\]: .*\n?", "", t, flags=re.M)
    new_no = {}
    def num(mm):
        o = mm.group(1)
        if o in DROP:
            return ""
        new_no.setdefault(o, str(len(new_no) + 1))
        return f"[^f{new_no[o]}]"
    t = re.sub(r"\[\^f(\d+)\]", num, t)
    assert len(new_no) == len(defs) - len(DROP)
    deflines = "\n".join(f"[^f{n}]: {defs[o]}" for o, n in sorted(new_no.items(), key=lambda x: int(x[1])))
    return t.rstrip("\n") + "\n\n" + deflines + "\n", new_no


W = "--write" in sys.argv
for P in [TRACK, M / "pi-1-marathi-plain.md"]:
    t2, m = fix(P.read_text(encoding="utf-8"))
    print(f"{P.relative_to(REPO)}: {len(m)} footnotes")
    if W:
        P.write_text(t2, encoding="utf-8", newline="")
SEP = "\n\n<<<SPLIT {}>>>\n\n"
parts = [(n, (SPLIT / f"{n}.md").read_text(encoding="utf-8")) for n in ORDER]
w2, m = fix("".join(SEP.format(n) + b for n, b in parts))
pieces = re.split(r"\n\n<<<SPLIT ([\w-]+)>>>\n\n", w2)[1:]
assert [pieces[i] for i in range(0, len(pieces), 2)] == ORDER
for i in range(0, len(pieces), 2):
    n, body = pieces[i], pieces[i + 1]
    old = dict(parts)[n]
    if n != ORDER[-1]:
        body = body.rstrip("\n") + ("\n" if old.endswith("\n") else "")
    if body != old and W:
        (SPLIT / f"{n}.md").write_text(body, encoding="utf-8", newline="")
print(f"split chapters: {len(m)} footnotes")
# termbase
UPA_OLD = "upādāya: {derived from, depending on the great elements, as in upādāya rūpaṃ (absolutive): उपादाय}"
UPA_NEW = ("upādāya: {derived matter, the category name in upādāya rūpaṃ and upādā dhammā: उपादाय; "
           "derived from, depending on, in catunnaṃ mahābhūtānaṃ upādāya (absolutive): आधारलेला}")
CITTA = ["kiriyā abyākatā", "kiriyābyākataṃ", "avasesaṃ akusalaṃ"]
for P in [M / "pi-1-pali-marathi-termbase-plain.md",
          REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-1-pali-marathi-termbase-plain.md"]:
    out, n = [], 0
    for line in P.read_text(encoding="utf-8").split("\n"):
        mm = re.match(r"^([^:{]+): \{", line)
        if mm and mm.group(1) in CITTA:
            new = re.sub(r"(?<![ऀ-ॿ])मन(?![ऀ-ॿ])", "चित्त", line); n += new != line; line = new
        elif line == UPA_OLD:
            line = UPA_NEW; n += 1
        out.append(line)
    print(f"{P.relative_to(REPO)}: {n} entries")
    if W:
        P.write_text("\n".join(out), encoding="utf-8", newline="")
