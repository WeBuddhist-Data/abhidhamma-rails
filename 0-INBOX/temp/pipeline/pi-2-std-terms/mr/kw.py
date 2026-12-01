"""usage: kw.py PALI_REGEX [N]  -- the plain Marathi keyword-map renderings of Pāli words matching the regex (counts)"""
import re, sys, pathlib, collections
REPO = pathlib.Path(__file__).resolve().parents[5]
rx = re.compile(sys.argv[1]); c = collections.Counter(); ex = {}
for l in open(REPO / "AI_translation/marathi/pi-2-keywords-by-reference-pali-marathi-plain.md", encoding="utf-8"):
    m = re.match(r"\[(\S+)\] (.*)", l)
    if not m: continue
    for kv in re.split(r", (?=[^=,]+=)", m.group(2)):
        if "=" not in kv: continue
        k, v = kv.split("=", 1)
        if rx.search(k):
            c[(k, v.strip())] += 1; ex.setdefault((k, v.strip()), m.group(1))
for (k, v), n in c.most_common(int(sys.argv[2]) if len(sys.argv) > 2 else 60):
    print(n, ex[(k, v)], k, "=", v)
