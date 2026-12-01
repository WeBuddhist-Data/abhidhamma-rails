"""mixed.py [file]: sentences whose predicate participles (before an auxiliary, a comma, «असेही» or the sentence end) show more
than one gender / number class: the reading list for the question-and-answer and list passages (default: qa-read.txt)."""
import sys, re, collections
f = sys.argv[1] if len(sys.argv) > 1 else "qa-read.txt"
CL = {"ला": "m.sg", "ले": "m.pl|n.sg", "ली": "f.sg|n.pl", "ल्या": "f.pl", "णारा": "m.sg", "णारे": "m.pl|n.sg", "णारी": "f.sg|n.pl", "णाऱ्या": "f.pl",
      "ळा": "m.sg", "ळे": "m.pl|n.sg", "ळी": "f.sg|n.pl", "ळ्या": "f.pl"}
PART = re.compile(r"(?:ले|झा|गे|णा|वेग)(ला|ली|ले|ल्या|णारा|णारी|णारे|णाऱ्या|ळा|ळी|ळे|ळ्या)$|^(?:\S+)(णारा|णारी|णारे|णाऱ्या)$")
NEXT = re.compile(r"^(?:असतो|असते|असतात|नसतो|नसते|नसतात|आहे|आहेत|नाही|नाहीत|असेही|असे)[,.;]?$")
n = 0
for line in open(f, encoding="utf-8"):
    bid, s = line.split(" ", 1)
    for clause in re.split(r"(?<=[;])\s+", s):
        toks = clause.split()
        cls = []
        for i, t in enumerate(toks):
            w = t.strip(",.;“”")
            m = re.search(r"(ला|ली|ले|ल्या|णारा|णारी|णारे|णाऱ्या|ळा|ळी|ळे|ळ्या)$", w)
            if not m or not re.search(r"(?:ले|झा|गे|णा|वेग|ळ)[ा-ॣ]*$|णार|णाऱ", w): continue
            nx = toks[i + 1] if i + 1 < len(toks) else ""
            if t.endswith((",", "”", ".")) or NEXT.match(nx):
                e = m.group(1)
                if e in CL: cls.append(CL[e])
        if len(set(cls)) > 1:
            n += 1; print(bid, " ".join(sorted(set(cls))), "|", clause.strip()[:300])
print(n, file=sys.stderr)
