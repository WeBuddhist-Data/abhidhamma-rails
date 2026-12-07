import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swap_text as S
tot = 0
for n in range(1, 8):
    b = S.pali_blocks(str(n))
    body = S.split_front(open(os.path.join(S.ROOT, f"AI_translation/burmese/pi-{n}-burmese-plain.md"), encoding="utf-8").read())[1]
    buf = []
    for line in body.split("\n"):
        buf.append(line)
        m = S.ID_END.search(line)
        if not m:
            continue
        seg = " ".join(buf); buf = []
        ws = S.words(b.get(m.group(1), ""))
        h = [w for w in ws if re.search(r"het(u|ū)", w)]
        mu = [w for w in ws if "mūl" in w]
        if h and mu and "အမြစ်" in seg:
            tot += 1
            if tot <= 12:
                print(n, m.group(1), "hetu:", h[:3], "mūla:", mu[:3], "| အမြစ် x", seg.count("အမြစ်"))
print("blocks with both:", tot)
