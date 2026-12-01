import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on, fn = load(NOW, True)
tsv = [l.rstrip("\n").split("\t") for l in open(STD/"footnotes-hi.tsv", encoding="utf8")][1:]
txt2term = {r[2]: r[1] for r in tsv}
MK = re.compile(r"\[\^(\d+)\]")
prev = 0
for ch in ORDER:
    defs = dict(re.findall(r"^\[\^(\d+)\]: (.*)$", fn[ch], re.M))
    body = [(i, n[i][1]) for i in on if n[i][0] == ch]
    marks = []
    for i, c in body:
        for m in MK.finditer(c):
            marks.append((m.group(1), i, c[max(0, m.start()-30):m.start()]))
    nums = [int(m[0]) for m in marks]
    ok_order = nums == sorted(nums) and (not nums or nums[0] == prev+1) and nums == list(range(nums[0], nums[0]+len(nums))) if nums else True
    if nums: prev = nums[-1]
    unused = set(defs) - {m[0] for m in marks}; undefined = {m[0] for m in marks} - set(defs)
    dup = len(nums) != len(set(nums))
    print(f"== {ch}: {len(marks)} markers, order_ok={ok_order}, unused={unused}, undefined={undefined}, dup={dup}")
    for k, i, ctx in marks:
        d = defs.get(k, "?"); t = txt2term.get(d, "!!NOT IN TSV")
        print(f"  [^{k}] ^{i} …{ctx.strip()[-30:]}  => {t}")
