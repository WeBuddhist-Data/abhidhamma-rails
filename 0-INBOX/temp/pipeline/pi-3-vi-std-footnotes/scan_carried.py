"""Run every pi-2 row (pi-2 build_list.R, its regex/exclusion, no start block) on the pi-3 running text:
first use, block, count. Scratch helper."""
import importlib.util, re, sys
H2 = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-vi-std-footnotes/"
spec = importlib.util.spec_from_file_location("b2", H2 + "build_list.py")
b2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b2)
spec = importlib.util.spec_from_file_location("vi3", "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-vi-std-footnotes/vi_text.py")
vi3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(vi3)
lines = vi3.running_lines()
htexts = set()
for _, h in vi3.headings():
    t = re.sub(r"^#+\s*", "", h); t = re.sub(r"\s\^[0-9A-Za-z-]+\s*$", "", t).strip().lower(); htexts.add(t)
is_title = lambda t: t.rstrip(".").strip().lower() in htexts
order = {}
for pos, bid, ln, t in lines: order.setdefault(bid, pos)
for r in b2.R:
    r = dict(r); r["start"] = None
    hit = b2.find(lines, is_title, order, r)
    rx = re.compile(r"(?<![\w-])" + r["rx"] + r"(?![\w-])" if not r["rx"].startswith("(?") else r["rx"], re.I)
    cnt = sum(len(rx.findall(t)) for _, _, _, t in lines)
    if hit:
        pos, off, bid, ln, t, m = hit
        a = max(0, m.start() - 35)
        print(f"{bid:9} {cnt:5}  {r['term']:30} | …{t[a:m.start()]}[{m.group(0)}]{t[m.end():m.end()+35]}")
    else:
        print(f"{'-':9} {cnt:5}  {r['term']:30} | NOT FOUND")
