"""Freeze the expected counts of rework.FIXES, rework.DHATU_EXPECTED and loans.RULES from a run on the swap output (used
after a rule was added; every count was checked before freezing). usage: freeze_rl.py"""
import sys, re, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_std, rework, loans
from common import *
data, rows, mm, errors = make_std.build()
assert not errors, errors[:3]
rlog = []; rework.apply(data, rlog)
llog = []; loans.apply(data, pali_index(), llog)
dh = [x[3] for x in rlog if x[2].startswith("the dhātu")][0]
b6 = [x[3] for x in rlog if x[0] == "15/16/18"]
rc = [x[3] for x in rlog if not x[2].startswith("the dhātu") and x[1] != "raw" and x[0] != "15/16/18"]; lc = [x[3] for x in llog]


def freeze(path, listname, counts):
    s = open(path, encoding="utf-8").read()
    a = s.index(listname + " = ["); b = s.index("\n]\n", a)
    it = iter(counts)
    body = re.sub(r", (None|\d+)(\),?\s*(?:#[^\n]*)?\n)", lambda m: ", " + str(next(it)) + m.group(2), s[a:b] + "\n")
    assert not list(it)
    open(path, "w", encoding="utf-8").write(s[:a] + body.rstrip("\n") + s[b:])


n_main = len([1 for x in rlog if x[1] != "raw" and not x[2].startswith("the dhātu") and x[0] != "15/16/18"]) - len(__import__("rework").FIX6)
freeze("rework.py", "FIXES", rc[:n_main]); freeze("rework.py", "FIX6", rc[n_main:]); freeze("loans.py", "RULES", lc)
s = open("rework.py", encoding="utf-8").read()
a = s.index("BLOCK6 = ["); it = iter(b6)
s = s[:a] + re.sub(r"\}, (None|\d+)\),", lambda m: "}, " + str(next(it)) + "),", s[a:], count=len(b6))
open("rework.py", "w", encoding="utf-8").write(s)
s = open("rework.py", encoding="utf-8").read()
s = re.sub(r"DHATU_EXPECTED = (None|\d+)", f"DHATU_EXPECTED = {dh}", s)
open("rework.py", "w", encoding="utf-8").write(s)
print("frozen", dh, rc, lc)
