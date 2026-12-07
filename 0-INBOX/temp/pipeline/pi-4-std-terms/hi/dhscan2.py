"""(Copied for the Hindi pi-4 from ../../pi-3-std-terms/hi/dhscan2.py, 2026-12-03; the old pi-4 text has «अवस्थाएँ» / «शिक्षाएँ» where pi-1..3 had «परिघटनाएँ».) (Copied for pi-3 from ../../pi-2-std-terms/hi/dhscan2.py, itself from pi-1; default dir: the chapters.) Missed agreement after a direct-case धम्म: in the old text, the stretch after «परिघटनाएँ» (direct case) up to the
first हैं (across commas, not across । ? – ;) and the feminine forms in it; report the same stretch in the new
text if it still has feminine forms. usage: dhscan2.py [DIR]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
o = {b[0]: b[1] for _, bl, _ in load(SRC) for b in bl}
FEM = re.compile(W + r"(?:की|[ऀ-ॿ]*[ीई]|[ऀ-ॿ]+ीं)" + E)
c = collections.Counter(); ids = collections.defaultdict(list)
for ch, bl, _ in load(d):
    for i, t in bl:
        if not re.search("अवस्थाएँ|शिक्षाएँ|परिघटनाएँ", o[i]): continue
        new = IDRE.sub("", t)
        # spans after a direct-case धम्म in the new text, up to the first हैं
        for x in re.finditer(W + r"धम्म(?! (?:का|के|की|से|में|को|पर|तक|द्वारा)" + E + ")" + E + r"([^।?–;\n]*?" + W + "हैं)" + E, new):
            span = x.group(1)
            if FEM.search(span):
                k = "धम्म" + span
                c[k] += 1; ids[k].append(i)
print("total", sum(c.values()), "unique", len(c))
for k, v in c.most_common(): print(v, k[:230], ids[k][:3])
