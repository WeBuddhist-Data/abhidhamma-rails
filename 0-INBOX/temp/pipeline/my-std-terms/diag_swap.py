"""Over-replacement and leftover check for swap_text (dry, one book)."""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swap_text as S
n = sys.argv[1]
f = sys.argv[2] if len(sys.argv) > 2 else f"AI_translation/burmese/pi-{n}-burmese-plain.md"
rules, l2 = S.load_rules()
blocks = S.pali_blocks(n)
text = open(os.path.join(S.ROOT, f), encoding="utf-8").read()
front, body = S.split_front(text)
lines = body.split("\n")
over, left = collections.Counter(), collections.Counter()
ex_over, ex_left = collections.defaultdict(list), collections.defaultdict(list)
buf = []
for i, line in enumerate(lines):
    if line.startswith("![[") or re.match(r"^\[\^\w+\]:", line):
        continue
    buf.append(line)
    m = S.ID_END.search(line)
    if not m:
        continue
    bid = m.group(1); seg = "\n".join(buf); buf = []
    pali = blocks.get(bid, ""); ws = S.words(pali)
    for cid, krx, kex, subs in rules:
        nw = sum(1 for w in ws if krx.search(w) and not (kex and kex.search(w)))
        if not nw:
            continue
        k = sum(len(a.findall(seg)) for a, b in subs)
        if cid != "dhamma" and k > nw:
            over[cid] += 1; ex_over[cid].append((bid, nw, k))
for cid in over:
    print("OVER", cid, over[cid], ex_over[cid][:6])
