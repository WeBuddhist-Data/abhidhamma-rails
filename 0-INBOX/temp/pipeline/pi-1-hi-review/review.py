"""Mechanical review of a Hindi/Marathi plain translation against its Pāli root (2026-12-02).
usage: review.py <translation.md> <pi-N root.md> [termbase.md]"""
import re, sys, collections, pathlib
tr_path, root_path = sys.argv[1], sys.argv[2]
tb_path = sys.argv[3] if len(sys.argv) > 3 else None


def body(p):
    t = pathlib.Path(p).read_text(encoding="utf-8")
    return t[t.index("\n---\n", 4) + 5:]


BID = re.compile(r"\s\^([0-9A-Za-z][\w-]*)\s*$")
BIDM = re.compile(r"\s\^([0-9A-Za-z][\w-]*)\s*$", re.M)
NOTE = re.compile(r"\[((?:वर्तनी-भेद|पाठभेद|लेखनभेद)[^\]]*)\]")


def blocks(t):
    """block id -> all its text (lines since the previous block id), transclusions and definitions left out"""
    out, acc = collections.OrderedDict(), []
    for line in t.split("\n"):
        if line.startswith("![[") or re.match(r"\[\^[fd]\d+\]: ", line):
            continue
        m = BID.search(line)
        if m:
            acc.append(line[:m.start()])
            out[m.group(1)] = "\n".join(x for x in acc if x.strip())
            acc = []
        else:
            acc.append(line)
    return out


tr, rt = body(tr_path), body(root_path)
TB, RB = blocks(tr), blocks(rt)
print(f"blocks: translation {len(TB)}, root {len(RB)}")
miss = [k for k in RB if k not in TB]
extra = [k for k in TB if k not in RB]
print(f"  missing {len(miss)} {miss[:10]}; extra {len(extra)} {extra[:10]}; same order: {list(TB) == [k for k in RB if k in TB]}")
empty = [k for k, v in TB.items() if not v.strip().lstrip('#').strip()]
print(f"  empty blocks {len(empty)} {empty[:10]}")
tc = re.findall(r"!\[\[1-SOURCES/Text/pi-\d\.md#\^([\w-]+)\]\]", tr)
print(f"transclusions {len(tc)}; not matching a block {len(set(tc) - set(TB))}")

# dashes: only where the root has one in the same block
D = re.compile(r"[—–]")
bad = [(k, len(D.findall(v)), len(D.findall(RB.get(k, "")))) for k, v in TB.items()
       if len(D.findall(v)) > len(D.findall(RB.get(k, "")))]
print(f"dashes: blocks with more than the Pāli: {len(bad)} (translation {sum(len(D.findall(v)) for v in TB.values())}, "
      f"root {sum(len(D.findall(v)) for v in RB.values())})")
for k, a, b in bad[:8]:
    print(f"  ^{k}: {a} vs {b}: {TB[k][:140]}")

# footnotes
marks = re.findall(r"\[\^f(\d+)\](?!:)", tr)
defs = dict(re.findall(r"^\[\^f(\d+)\]: (.*)$", tr, re.M))
cnt = collections.Counter(marks)
print(f"footnotes: markers {len(marks)}, distinct {len(cnt)}, definitions {len(defs)}; "
      f"used twice {[k for k, v in cnt.items() if v > 1]}; no definition {[k for k in cnt if k not in defs]}; "
      f"definition unused {[k for k in defs if k not in cnt]}; "
      f"in reading order: {[int(x) for x in dict.fromkeys(marks)] == sorted(int(x) for x in cnt)}")
print(f"  markers in headings: {[k for k, v in TB.items() if v.lstrip().startswith('#') and '[^f' in v]}")
first_def = tr.find("\n[^f1]:")
print(f"  definitions all at the end: {not re.search(r'^\[\^f\d+\]: ', tr[:first_def], re.M)}")
# the footnoted term must not occur in running text (headings and transclusions blanked) before its marker
run = re.sub(r"^#.*$", lambda m: " " * len(m.group(0)), tr, flags=re.M)
run = re.sub(r"!\[\[[^\]]*\]\]", lambda m: " " * len(m.group(0)), run)
early = []
for k, d in defs.items():
    q = re.match(r"यहाँ “([^”]+)”", d)
    if not q:
        continue
    term = q.group(1)
    mpos = tr.find(f"[^f{k}]")
    hit = re.search(r"(?<![ऀ-ॿ])" + re.escape(term), run[:mpos])
    if hit:
        nxt = BIDM.search(tr, hit.start())
        mb = BIDM.search(tr, mpos)
        early.append((f"f{k}", term, "first at ^" + (nxt.group(1) if nxt else "?"), "marker at ^" + (mb.group(1) if mb else "?"),
                      tr[max(0, hit.start() - 25):hit.start() + len(term) + 15].replace("\n", " ")))
print(f"  footnoted term used in running text before its marker: {len(early)}")
for e in early:
    print("    ", e)

# Latin script in the running text, outside variant notes and markers
lat = collections.Counter()
for k, v in TB.items():
    s = re.sub(r"\[\^[fd]\d+\]", "", NOTE.sub("", v))
    for w in re.findall(r"[A-Za-zāīūṃṅñṭḍṇḷ][\wāīūṃṅñṭḍṇḷ.]*", s):
        lat[(k, w)] += 1
print(f"Latin words in running text: {sum(lat.values())} {list(lat)[:15]}")

# variant notes against the root's durchens, per block
vn = [(k, m) for k, v in TB.items() for m in NOTE.findall(v)]
rdefs = re.findall(r"^\[\^d\d+\]: ", rt, re.M)
rb = collections.Counter(k for k, v in RB.items() for _ in re.findall(r"\[\^d\d+\]", v))
tb = collections.Counter(k for k, _ in vn)
print(f"variant notes: translation {len(vn)} {dict(collections.Counter(x.split()[0].rstrip(':') for _, x in vn))}, root durchens {len(rdefs)}")
print(f"  blocks where the counts differ (block, translation, root): {[(k, tb[k], rb[k]) for k in RB if tb[k] != rb[k]]}")
fmt = collections.Counter(re.sub(r"[^\s(:)]+", "w", x)[:30] for _, x in vn)
print(f"  note shapes: {fmt.most_common(6)}")

if tb_path:
    rows = []
    for line in pathlib.Path(tb_path).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^([^:{]+): \{(.*)\}\s*$", line)
        if m:
            for sense in m.group(2).split("; "):
                r = sense.rsplit(": ", 1)[-1].strip()
                if re.search(r"[ऀ-ॿ]", r):
                    rows.append((m.group(1), r))
    unused = [(a, b) for a, b in rows if b not in tr]
    print(f"termbase renderings {len(rows)}; not found anywhere in the text: {len(unused)}")
    for u in unused[:40]:
        print("    ", u)
