"""Structure check of an English pi-7 chapter against its Pāli.

usage: python -I -X utf8 -B verify_en.py <pali.md> <english.md> [last block ID]
With a last block ID, the English is compared with the Pāli up to that block.

Per block: same ID and order, same number of lines. Per line: same heading level and italics, same number of
dashes, …pe… marks, other … marks, digits, question marks; a {variant} note becomes one [variant: …].
"""
import re
import sys

ID = re.compile(r"\^([0-9A-Za-z-]+)\s*$")


def blocks(path, last=None):
    out, buf = [], []
    for line in open(path, encoding="utf-8-sig").read().splitlines():
        if not line.strip():
            continue
        buf.append(line.replace("↩️", ""))
        m = ID.search(line)
        if m:
            out.append((m[1], buf))
            buf = []
            if m[1] == last:
                break
    return out


def facts(line):
    t = ID.sub("", line)
    var = len(re.findall(r"\{[^}]*\}", t)) + len(re.findall(r"\[variant", t))
    t = re.sub(r"\{[^}]*\}|\[variant[^\]]*\]", "", t)
    pe = len(re.findall(r"…[Pp]e…", t))
    rest = re.sub(r"…[Pp]e…", "", t)
    return {"heading": re.match(r"#*", t)[0], "italic": t.count("*"), "dash": t.count("–") + t.count("—"), "pe": pe,
            "dots": rest.count("…"), "digits": re.findall(r"\d+", t), "?": t.count("?"), "variants": var}


pali, eng, last = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else None)
a, b = blocks(pali, last), blocks(eng)
raw = open(eng, encoding="utf-8-sig").read()
bad = []
if [i for i, _ in a] != [i for i, _ in b]:
    bad.append(f"IDs differ: {[i for i, _ in a if i not in dict(b)][:5]} missing, {[i for i, _ in b if i not in dict(a)][:5]} extra")
for (i, x), (j, y) in zip(a, b):
    if i != j or len(x) != len(y):
        bad.append(f"^{i}: {len(x)} Pāli lines, ^{j}: {len(y)} English lines")
        continue
    for n, (p, e) in enumerate(zip(x, y), 1):
        fp, fe = facts(p), facts(e)
        for k in fp:
            if fp[k] != fe[k]:
                bad.append(f"^{i} line {n}: {k} {fp[k]} in Pāli, {fe[k]} in English")
for what, hit in (("double blank line", "\n\n\n" in raw), ("CR line endings", "\r" in raw), ("curly quotes", re.search("[“”‘’]", raw)),
                  ("double space", re.search(r"\S  \S", raw))):
    if hit:
        bad.append(what)
print(f"{eng}: {len(a)} Pāli blocks, {len(b)} English blocks, {len(bad)} problems")
print("\n".join(bad[:40]))
