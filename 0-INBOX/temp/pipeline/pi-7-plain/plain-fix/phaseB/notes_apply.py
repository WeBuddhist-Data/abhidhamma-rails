"""Phase B (pi-5, 2026-12-07; pi-6 copy 2026-12-08: counts 27 / 14, 41 segments): the approved notes split (plain-approval.md 3) applied to out-pi1-fn/ -> out-pi1-final/, both
languages (usage: notes_apply.py hi|mr [--write]):
  - every variant segment gets the proposed label of ../../notes-split.tsv (92 पाठभेद / 101 वर्तनी-भेद or लेखनभेद, the same
    in both languages; the 3 doubtful ones as proposed);
  - one form: «LABEL (eds): reading», segments joined by «; » (the Hindi grouped «LABEL: r1 (eds), r2 (eds)» and the
    «LABEL (eds): r1, (eds2): r2» / «…; (eds2): r2» forms split into one labelled segment each);
  - the commentary names as the Marathi: अट्ठकथा (aṭṭhakathā) / टीका (ṭīkā): Hindi टीका -> अट्ठकथा, उपटीका -> टीका; the
    Marathi «Aṭṭha.» in an edition list -> अट्ठकथा (the Hindi has the word there);
  - edition abbreviations stay inline as pi-4 kept them (Sī., Syā., Kaṃ., Pī., Ka., ?); the language names go into the
    durchens of the upload copy (build_upload.py), Ka. and «?» unchanged there too.
Only brackets are touched; counts are checked (segments 193, labels as the tsv, brackets unchanged in number)."""
import sys, re, csv, pathlib, unicodedata, collections
HERE = pathlib.Path(__file__).resolve().parent
WORK = HERE.parents[1]
lg = sys.argv[1]; WRITE = "--write" in sys.argv
FIX = WORK / ("plain-fix" if lg == "hi" else "plain-fix-mr")
IN, OUT = FIX / "out-pi1-fn", FIX / "out-pi1-final"
SPL = {"hi": "वर्तनी-भेद", "mr": "लेखनभेद"}[lg]
nfc = lambda s: unicodedata.normalize("NFC", s)
LABS = r"(पाठभेद|वर्तनी-भेद|लेखनभेद)"
BRK = re.compile(r"\[(?!\^)([^\]]*)\]")
BID = re.compile(r"\^([\w-]+)[ \t]*$")


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r"[^a-z ]", "", s)
    s = re.sub(r"([bcdghjklmnprstvy])h?\1", r"\1", s)
    s = re.sub(r"m(?=[kgcjtdpb])|n(?=[kgcjtdpb])", "n", s)
    s = re.sub(r"n?ti\b", "", s); s = re.sub(r"[yv]", "", s)
    return re.sub(r"\s+", " ", s).strip()


PROP = {}
for r in csv.DictReader(open(WORK / "notes-split.tsv", encoding="utf-8"), delimiter="\t"):
    PROP[(r["block"], norm(r["reading"]), int(r["n"]))] = "पाठभेद" if r["proposed"] == "पाठभेद" else SPL


def comm(s):
    if lg == "hi":
        s = re.sub(r"(?<!उप)टीका", "अट्ठकथा", s)
        s = s.replace("उपटीका", "टीका")
    return s.replace("Aṭṭha.", "अट्ठकथा")


def parts_of(part):
    """one ';'-part -> [(eds, reading)] or None (not a variant part); label ignored (the tsv decides)"""
    p = part.strip()
    m1 = re.match(LABS + r" \(([^)]*)\):\s*(.*)$", p)
    if m1:
        bits = re.split(r",\s*\(([^)]*)\):\s*", m1.group(3).strip())
        return [(m1.group(2), bits[0].strip())] + [(bits[k], bits[k + 1].strip()) for k in range(1, len(bits) - 1, 2)]
    m2 = re.match(LABS + r":\s*(.*)$", p)
    if m2:
        xs = list(re.finditer(r"([^,()]+?)\s*\(([^)]*)\)", m2.group(2)))
        return [(x.group(2), x.group(1).strip(" ,")) for x in xs] or [("", m2.group(2))]
    return None


stats = collections.Counter(); missing = []
files = sorted(IN.glob("*.md"))
out_files = {}
for f in files:
    lines = f.read_text(encoding="utf-8").split("\n")
    # block id of each line: the next ID at or after it
    ids, cur = [None] * len(lines), None
    for k in range(len(lines) - 1, -1, -1):
        m = BID.search(lines[k])
        if m: cur = m.group(1)
        ids[k] = cur
    seen = collections.defaultdict(int)
    for k, l in enumerate(lines):
        if "[" not in l or ids[k] is None:
            continue
        bid = ids[k]

        def fix(mb):
            b = mb.group(1)
            parts = re.split(r";\s*", b)
            if not any(re.match(LABS, p.strip()) for p in parts):
                new = comm(b)
                if new != b: stats["commentary (other bracket)"] += 1
                return "[" + new + "]"
            out, last_variant = [], False
            for p in parts:
                pv = parts_of(p)
                m3 = re.match(r"\(([^)]*)\):\s*(.*)$", p.strip())
                if pv is None and last_variant and m3:
                    pv = [(m3.group(1), m3.group(2).strip())]
                if pv is None:
                    out.append(comm(p.strip())); last_variant = False; continue
                for eds, read in pv:
                    key = (bid, norm(nfc(read)))
                    seen[key] += 1
                    lab = PROP.get((bid, key[1], seen[key]))
                    if lab is None:
                        missing.append(f"^{bid} {read}"); lab = "?"
                    stats[lab] += 1
                    out.append(f"{lab} ({comm(eds)}): {read}" if eds else f"{lab}: {read}")
                last_variant = True
            new = "; ".join(out)
            if new != b: stats["brackets rewritten"] += 1
            return "[" + new + "]"
        lines[k] = BRK.sub(fix, l)
    out_files[f.name] = "\n".join(lines)
n_in = sum(len(BRK.findall(f.read_text(encoding="utf-8"))) for f in files)
n_out = sum(len(BRK.findall(t)) for t in out_files.values())
print(lg, dict(stats), "| brackets", n_in, "->", n_out, "| missing", len(missing), missing[:5])
assert n_in == n_out and not missing and stats["पाठभेद"] == 27 and stats[SPL] == 14
if WRITE:
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.md"): f.unlink()
    for name, t in out_files.items(): (OUT / name).write_text(t, encoding="utf-8")
    print("written", OUT)
