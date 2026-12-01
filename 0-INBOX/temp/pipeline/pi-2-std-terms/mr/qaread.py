"""qaread.py: the unique sentences of the question-and-answer (pañhāpucchaka) blocks of stage4, numerals masked: the reading list."""
import sys, re, collections, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
Q = set("2-150 2-151 2-152 2-153 2-168 2-169 2-170 2-171 2-186 2-187 2-188 2-215 2-216 2-217 2-218 2-221 2-222 2-223 2-224 2-386 2-387 2-388 2-389 "
        "2-427 2-428 2-429 2-430 2-462 2-463 2-464 2-465 2-482 2-483 2-484 2-485 2-504 2-505 2-506 2-507 2-638 2-639 2-640 2-641 2-699 2-700 2-701 "
        "2-702 2-714 2-715 2-716 2-717 2-747 2-748 2-749 2-750".split())
NUMS = re.compile(r"(?<![ऀ-ॿ])(दोन|तीन|चार|पाच|सहा|सात|आठ|नऊ|दहा|अकरा|बारा|तेरा|चौदा|पंधरा|सोळा|सतरा|अठरा|बावीस)(?![ऀ-ॿ])")
seen = collections.OrderedDict()
for ch, bl, _ in load(HERE / (sys.argv[1] if len(sys.argv) > 1 else "stage4")):
    for b in bl:
        if b[0] not in Q: continue
        t = re.sub(r"\n\[\^\d+\]: .*", "", b[1]); t = re.sub(r"\[\^\d+\]", "", t); t = re.sub(r" \([^)]*\)", "", t); t = re.sub(r"\[[^\]]*\]", "", t)
        for s in re.split(r"(?<=[.?;])\s+", t):
            s = s.strip().replace(" ^" + b[0], "")
            if not s or s.startswith("#"): continue
            k = NUMS.sub("N", s)
            if k not in seen: seen[k] = (b[0], s)
for k, (i, s) in seen.items(): print(i, s)
