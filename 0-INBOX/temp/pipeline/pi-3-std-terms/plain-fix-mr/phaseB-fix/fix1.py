"""pi-3 Marathi plain track (inbox copy): ↩️ cuts moved to where the Pāli pieces end (user: "Yes, fix them", 2026-12-07).
Markers only, the words unchanged, the count per segment kept.
  ^3-1: the cuts after (5) (9) (12) inside the item, as the Pāli («asaṅgahitena ↩️ asaṅgahitaṃ» = «…, त्याच्या आधारे ↩️ जे …»);
  ^3-2: the cut after (7) (the whole item, as (13) «पाच बळे; ↩️»);
  ^3-227: pieces 10–11 were one clause off: the cuts after the first and the second «…असमाविष्ट आहेत,» clause and after «?»
  (the answer and the first verse line are one piece, as the Pāli).
usage: fix1.py IN OUT"""
import re, sys
M = " ↩️"
FIX = {
 "3-1": [  # (old, new), each old once in the block
  ("आधारे जे समाविष्ट आहे; ↩️ (5) जे असमाविष्ट आहे, त्याच्या आधारे जे", "आधारे जे समाविष्ट आहे; (5) जे असमाविष्ट आहे, त्याच्या आधारे ↩️ जे"),
  ("आधारे जे जोडलेले आहे; ↩️ (9) जे जोडलेले आहे, त्याच्या आधारे जे", "आधारे जे जोडलेले आहे; (9) जे जोडलेले आहे, त्याच्या आधारे ↩️ जे"),
  ("आणि जे वेगळे आहे; ↩️ (12) जे जोडलेले आहे, त्याच्या आधारे जे", "आणि जे वेगळे आहे; (12) जे जोडलेले आहे, त्याच्या आधारे ↩️ जे"),
 ],
 "3-2": [
  ("प्रतीत्यसमुत्पाद[^f7]; ↩️ (7) चार स्मृतिप्रस्थाने[^f8]; ", "प्रतीत्यसमुत्पाद[^f7]; (7) चार स्मृतिप्रस्थाने[^f8]; ↩️ "),
 ],
 "3-227": [
  ("धातूंच्या दृष्टीने असमाविष्ट आहेत, त्या धम्मांसोबत जे धम्म स्कन्धांच्या दृष्टीने असमाविष्ट आहेत, ↩️ आयतनांच्या दृष्टीने असमाविष्ट आहेत आणि धातूंच्या दृष्टीने असमाविष्ट आहेत, ते धम्म किती",
   "धातूंच्या दृष्टीने असमाविष्ट आहेत, ↩️ त्या धम्मांसोबत जे धम्म स्कन्धांच्या दृष्टीने असमाविष्ट आहेत, आयतनांच्या दृष्टीने असमाविष्ट आहेत आणि धातूंच्या दृष्टीने असमाविष्ट आहेत, ↩️ ते धम्म किती"),
  ("दहा धातूंत असमाविष्ट आहेत. ↩️\nरूप, धम्मांचे", "दहा धातूंत असमाविष्ट आहेत.\nरूप, धम्मांचे"),
 ],
}
src, dst = sys.argv[1:3]
B = re.split(r"(\n\s*\n)", open(src, encoding="utf-8").read())
for k, subs in FIX.items():
    i = [j for j, b in enumerate(B) if re.search(r" \^" + re.escape(k) + r"\s*$", b)]
    assert len(i) == 1, k
    b = B[i[0]]; c, w = b.count(M), b.replace(M, "").split()
    for old, new in subs:
        assert b.count(old) == 1, (k, old[:40], b.count(old)); b = b.replace(old, new)
    assert b.count(M) == c and b.replace(M, "").split() == w, k
    B[i[0]] = b
    print(k, "markers", c, "kept; words unchanged")
open(dst, "w", encoding="utf-8").write("".join(B))
