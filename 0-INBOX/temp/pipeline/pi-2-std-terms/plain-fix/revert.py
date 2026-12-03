"""Back to the plain profile (2026-12-01), stage 1, on the chapter files as committed in 87079621:
1. remove the footnote markers and definitions (the full plain set is placed later by footnotes.py);
2. remove the first-use Pāli brackets, exactly those logged in <lang>/brackets-placed.tsv;
3. undo the word-stock (loans) stage: each rule of <lang>/loans.py inverted, only in the blocks its log lists, and the
   count must equal the rule's logged count.
Every count is checked; nothing is written if one is off.
pi-2 (2026-12-02): kept, not reverted (the new word is the standard term, as in pi-1): maccharāyanā (मात्सर्य),
paṭibhāna (प्रतिभान). The three rules whose replacement is a function get hand-written inverses (FUNC_INV).
usage: revert.py hi|mr [--write]
"""
import sys, re, csv, types, pathlib
HERE = pathlib.Path(__file__).resolve().parent
STD = HERE.parent
REPO = HERE.parents[4]
lang = sys.argv[1]
NAME = {"hi": "hindi", "mr": "marathi"}[lang]
CH = REPO / f"AI_translation/{NAME}/pi-2-{NAME}-plain-rails_split_chapters"
L = "ऀ-ॣॱ-ॿ"
IDRE = re.compile(r"\s\^([\w-]+)\s*$")

# load the loans RULES with stub modules (their pipeline helpers are not in the repo)
sys.modules["common"] = types.SimpleNamespace(L=L, mask=None)
sys.modules["engine"] = types.SimpleNamespace(Pali=None)
src = (STD / lang / "loans.py").read_text(encoding="utf-8")
ns = {}
exec(compile(src.split("\nLOANS_LEFT")[0], "loans", "exec"), ns)
RULES = ns["RULES"]
LOG = list(csv.DictReader(open(STD / lang / "loans-log.tsv", encoding="utf-8"), delimiter="\t"))
assert len(LOG) == len(RULES), (len(LOG), len(RULES))
W, E = ns["W"], ns["E"]


def inverse(rx, rep):
    """(pattern for the new text, replacement giving the old text)"""
    core = rx
    pre = core.startswith(W); core = core[len(W):] if pre else core
    post = core.endswith(E); core = core[:-len(E)] if post else core
    look = ""
    m = re.match(r"^(.*)\(\?=\[.*\]\)$", core)
    if m:                                   # «आवाजा(?=[L])» → «ध्वनी» before a letter
        core = m.group(1); look = "(?=[" + L + "])"
    if "(" in core:                         # a group: «कंजूसी (करना|से भरा होना)», «याद (न )?रखना»
        g = re.search(r"\((.*?)\)(\??)", core)
        i = rep.index(r"\1")
        new = re.escape(rep[:i]) + "(" + g.group(1) + ")" + g.group(2) + re.escape(rep[i + 2:])
        old = core[:g.start()] + r"\1" + core[g.end():]
        return re.compile((W if pre else "") + new + (E if post else "")), old
    return re.compile((W if pre else "") + re.escape(rep) + (E if post else "") + look), core


files = sorted(CH.glob("*.md"))
text = {f: f.read_text(encoding="utf-8") for f in files}
errors = []

# 1. footnotes
n_mark = n_def = 0
for f in files:
    t = text[f]
    t, k = re.subn(r"\[\^\d+\](?!:)", "", t); n_mark += k
    t, k = re.subn(r"\n\n(?:\[\^\d+\]: [^\n]*\n?)+", "\n", t); n_def += k
    text[f] = t
print("footnote markers removed", n_mark)


def block_lines(t):
    out = {}
    for i, line in enumerate(t.split("\n")):
        m = IDRE.search(line)
        if m and not line.startswith("!"):
            out[m.group(1)] = i
    return out


# blocks span several lines (the Mātikā); a block = the lines after the previous ID line up to its own ID line
def blocks_of(t):
    lines = t.split("\n"); out = {}; start = 0
    for i, line in enumerate(lines):
        m = IDRE.search(line)
        if m and not line.startswith("!"):
            out[m.group(1)] = (start, i); start = i + 1
    return lines, out


chfile = {f.stem: f for f in files}

# 2. brackets
BR = list(csv.DictReader(open(STD / lang / "brackets-placed.tsv", encoding="utf-8"), delimiter="\t"))
n_br = 0
for r in BR:
    f = chfile[r["chapter"]]; lines, bl = blocks_of(text[f])
    s, e = bl[r["block"]]
    seg = "\n".join(lines[s:e + 1])
    word, br = r["text"].rsplit(" (", 1)
    if r["text"] not in seg:
        errors.append(f"bracket not found: {r['chapter']} {r['block']} {r['text']}"); continue
    seg = seg.replace(r["text"], word, 1); n_br += 1
    lines[s:e + 1] = seg.split("\n"); text[f] = "\n".join(lines)
print("brackets removed", n_br, "of", len(BR))
left = sum(len(re.findall(r" \([^()\[\]]*[ङञणनमयरलवसहकखगघचछजझटठडढतथदधपफबभ][^()\[\]]*\)", t)) for t in text.values())

# 3. loans
KEEP = ("maccharāyanā", "paṭibhāna")
FUNC_INV = {   # rule text start -> [(pattern for the new text, the old text)], longest first
    "sadiso": [(W + "समानता" + E, "बराबरी"), (W + "समान" + E, "बराबर")],
    "चीज़": [(W + "वस्तुएँ" + E, "चीज़ें"), (W + "वस्तुओं" + E, "चीज़ों"), (W + "वस्तु" + E, "चीज़")],
    "parikkhāra": [(W + "की सामग्री" + E, "का सामान"), (W + "सामग्री" + E, "सामान")],
}
for (kind, desc, rx, rep, anchor, exp), lg in zip(RULES, LOG):
    assert int(lg["count"]) == exp
    if any(desc.startswith(k) for k in KEEP):
        print(f"KEEP     {exp:3d}     {desc[:80]}"); continue
    ids = set(lg["blocks"].split())
    if desc.startswith("khippaṃ"):
        # pi-1 keeps «शीघ्र» in the paṭipadā formula (^2-801 stays); only the jhāna entry/exit at ^2-828 goes back
        pairs = [(re.compile(r"शीघ्र (?=(?:प्रवेश करता|बाहर आता))"), "जल्दी ")]; exp = 4
    elif desc.startswith("nemittikatā"):
        # ^2-863 already had one «संकेत करना» (in the list) before the commit: revert only the swapped ones
        pairs = [(re.compile(r"\(46\) संकेत करना"), "(46) इशारेबाज़ी"), (re.compile("यहाँ संकेत करना क्या"), "यहाँ इशारेबाज़ी क्या"),
                 (re.compile("“संकेत करना”"), "“इशारेबाज़ी”")]
    elif callable(rep):
        pairs = [(re.compile(a), b) for a, b in next(v for k, v in FUNC_INV.items() if desc.startswith(k))]
    else:
        crx, old = inverse(rx, rep); pairs = [(crx, old)]
    n = 0
    for f in files:
        lines, bl = blocks_of(text[f])
        for bid, (s, e) in bl.items():
            if bid not in ids: continue
            seg = "\n".join(lines[s:e + 1])
            for crx, old in pairs:
                seg, k = crx.subn(old, seg); n += k
            lines[s:e + 1] = seg.split("\n")
        text[f] = "\n".join(lines)
    flag = "OK " if n == exp else "BAD"
    print(f"{flag} loan {n:3d}/{exp:3d} {desc[:80]}")
    if n != exp: errors.append(f"loan {desc[:50]}: {n} != {exp}")

for e in errors: print("ERR", e)
if "--write" in sys.argv:
    if errors: sys.exit("errors: nothing written")
    for f in files:
        f.write_text(text[f], encoding="utf-8", newline="")
    print("written", CH)
